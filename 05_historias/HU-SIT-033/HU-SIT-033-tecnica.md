---
id: HU-SIT-033
title: "Especificación Técnica: Edición Individual de Parámetros de Celda en Cell Inventory"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-033 -- Especificación Técnica: Edición Individual de Parámetros de Celda en Cell Inventory

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Generated (Generado - Pendiente de Validación Técnica)  
> **Última Actualización:** 2026-11-03  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica establece el diseño de arquitectura backend y frontend para la consulta y mutación transaccional individual de parámetros técnicos de celdas en el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API de Consulta de Detalle para Precarga:** Exponer `GET /api/v1/celdas/{codigoCelda}` para suministrar al formulario modal los 26 parámetros vigentes de la celda seleccionada, validando previamente permisos de lectura.
2. **API de Mutación Transaccional Atómica:** Exponer `PUT /api/v1/celdas/{codigoCelda}` aplicando validaciones síncronas de negocio, control de concurrencia optimista (`@Version`) y persistencia relacional atómica bajo `@Transactional(rollbackFor = Exception.class)`.
3. **Seguridad y Autorización RBAC Granular (`RN-SIT-161`, `RN-SIT-005`):** Validar que el token JWT contenga el claim `sites:cells:write` y que el usuario pertenezca estrictamente a personal interno de Telefónica / Integratel, denegando de forma absoluta cualquier intento de mutación proveniente de usuarios con roles de Empresas Colaboradoras (`EECC`).
4. **Validación de Integridad y Catálogos (`RN-SIT-162`, `RN-SIT-163`):** Validar la existencia y estado activo del Código Único en la tabla `sitios`, y la vigencia de los códigos de catálogos foráneos (bandas, portadoras, modelos de antenas y equipos).
5. **Auditoría Inmutable y Event-Driven Architecture (`RN-SIT-167`):** Registrar el delta histórico de campos modificados (valores antiguos vs. valores nuevos) en la tabla `auditoria_celdas` (JSONB) y publicar el evento de integración `CeldaActualizadaEvent` en el clúster Apache Kafka MSK.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db_dev`. Read/Write clúster para mutaciones atómicas. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.eventos.v1`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM roles para ECS task execution. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CELL-RBAC-403`** | Token carece de scope `sites:cells:write` o usuario pertenece a rol EECC | Bloqueo inmediato HTTP 403 Forbidden | Interceptor de seguridad Spring Security con mensaje `MSG-SIT-ERR-114`. |
| **`CELL-NOT-FOUND-404`** | La celda `{codigoCelda}` no existe en la base de datos | Retorno HTTP 404 Not Found | `@RestControllerAdvice` captura `EntityNotFoundException` emitiendo `MSG-SIT-ERR-070`. |
| **`CELL-REF-422`** | El Código Único o catálogo seleccionado no se encuentra activo | Retorno HTTP 422 Unprocessable Entity | Validación preventiva en servicio antes del update emitiendo `MSG-SIT-ERR-117`. |
| **`CELL-AZIMUTH-400`** | Azimuth inferior a 0 o superior a 360 grados | Retorno HTTP 400 Bad Request | Anotación `@Range(min=0, max=360)` en DTO con mensaje `MSG-SIT-ERR-118`. |
| **`CELL-REQUIRED-400`** | Faltan campos obligatorios según la tecnología configurada | Retorno HTTP 400 Bad Request | Validador personalizado `@TecnologiaParametersValid` emitiendo `MSG-SIT-ERR-115`. |
| **`CELL-CONCURRENCY-409`**| Conflicto de bloqueo optimista (`OptimisticLockException`) | Retorno HTTP 409 Conflict | Captura de colisión concurrente invitando al usuario a recargar la celda. |
| **`CELL-DB-TIMEOUT-504`** | Transacción bloqueada en base de datos excede 15s | Retorno HTTP 504 Gateway Timeout | Configuración `@Transactional(timeout = 10)` y rollback automático. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
En cumplimiento de las directivas de observabilidad CoE, toda excepción interceptada en el pipeline se formatea bajo el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-114: No cuenta con los permisos necesarios para modificar esta celda.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-070: La celda con codigo C000193381 no existe o no se encuentra disponible.`
* `ms-cell-inventory: code--> 422:message->MSG-SIT-ERR-117: El codigo unico o catalogo seleccionado no se encuentra activo en el inventario.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-118: El valor de Azimut debe encontrarse en el rango de 0 a 360 grados.`

### 4.2 Pipeline de Actualización Individual (`PUT /api/v1/celdas/{codigoCelda}`)
1. **Autenticación e Inspección JWT:**  
   El filtro `JwtAuthenticationFilter` valida el token Bearer:
   - Extrae los scopes y valida la presencia de `sites:cells:write`.
   - Extrae el claim `user_type` / `empresa_id`. Si el usuario pertenece a una Empresa Colaboradora (`EECC`), la petición se cancela inmediatamente con HTTP 403 (`RN-SIT-005`, `RN-SIT-161`).
2. **Validación de Formato de Payload (`@Valid`):**  
   Spring Boot valida sintácticamente el `CeldaEdicionRequestDto`:
   - Valida rangos numéricos: `azimuth` entre 0 y 360, `tiltMecanico`, `tiltElectrico`, `potencia` en `[-999.99, 999.99]`, `alturaAntena > 0`.
   - Valida la obligatoriedad condicionada según el campo `tecnologia` (`RN-SIT-165`).
   - Verifica que `fechaCreacion` tenga formato `DD/MM/YYYY` y no sea posterior a la fecha actual.
3. **Bloqueo y Consulta de Estado Actual:**  
   Se consulta la entidad `CeldaEntity` por `codigoCelda`:
   - Si no existe, se lanza `EntityNotFoundException` (HTTP 404).
   - Se crea una instantánea JSON de los valores actuales para la auditoría delta.
4. **Validación de Integridad Referencial:**  
   - Se valida que `codigoUnico` exista y su estado sea `'ACTIVO'` en `sitios` (`RN-SIT-162`).
   - Se validan los identificadores foráneos de catálogos (`bandaFrecuenciaId`, `modeloAntenaId`, `modeloEquipoId`, etc.) (`RN-SIT-163`).
   - Si `controladorId` viene nulo o vacío, se permite la asignación nula (`RN-SIT-165`).
5. **Persistencia Atómica Relacional (`@Transactional`):**  
   - Se mapean los nuevos valores sobre la entidad `CeldaEntity`.
   - Se actualizan los metadatos de auditoría: `updated_by = jwtUsername`, `updated_at = OffsetDateTime.now()`.
   - Se persiste la entidad disparando la verificación de `@Version`.
6. **Inserción de Auditoría Histórica:**  
   - Se inserta un registro en la tabla `auditoria_celdas` conteniendo: `codigo_celda`, `usuario_modificador`, `tipo_evento: 'ACTUALIZACION'`, `valores_anteriores: JSONB`, `valores_nuevos: JSONB`, `fecha_modificacion: CURRENT_TIMESTAMP`.
7. **Emisión de Evento Kafka MSK:**  
   - Tras el commit exitoso de la transacción de base de datos (`@TransactionalEventListener(phase = AFTER_COMMIT)`), se despacha de forma asíncrona el evento `CeldaActualizadaEvent` al tópico `telecom.sites.cellinventory.eventos.v1`.
8. **Respuesta al Cliente:**  
   - Se retorna `HTTP 200 OK` con el DTO `CeldaEdicionResponseDto` conteniendo la celda actualizada y el timestamp de operación.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/celdas/{codigoCelda}` (Detalle de Celda para Modal)

| Parámetro | Tipo | Ubicación | Obligatorio | Validación / Formato |
| :--- | :---: | :---: | :---: | :--- |
| `codigoCelda` | String | Path | Sí | Patrón alfanumérico (ej: `C000193381`). Expresión regular `^C[0-9]{9}$`. |

### 5.2 `PUT /api/v1/celdas/{codigoCelda}` (Actualización Individual de Celda)

| Campo Body (camelCase) | Tipo | Obligatorio | Validación / Rango | Descripción Funcional |
| :--- | :---: | :---: | :--- | :--- |
| `codigoUnico` | String | Sí | No vacío, longitud máx. 30 | Código del sitio físico activo (`RN-SIT-162`). |
| `estadoServicio` | String | Sí | `'En Servicio'` \| `'Fuera de Servicio'` | Estado operativo de la celda. |
| `nombreNodo` | String | No | Máx. 127 caracteres | Nombre descriptivo del nodo de red. |
| `codigoCruce` | String | Sí | Máx. 31 caracteres | Código de cruce técnico. |
| `sectorFisico` | Integer | Sí | Entero $\ge 1$ | Posición física en torre. |
| `sectorLogico` | Integer | No | Entero $\ge 0$ o nulo | Sector lógico en BBU (**opcional**). |
| `bandaFrecuencia` | String | Sí | Catálogo Bandas (ej: `'850'`) | Rango de frecuencia en MHz. |
| `tecnologia` | String | Sí | `'1X'`, `'GSM'`, `'UMTS'`, `'LTE'`, `'CAMBIUM'`, `'NR'` | Estándar de tecnología celular. |
| `numeroPortadora` | String | Sí | Catálogo Portadoras (ej: `'L1'`) | Portadora radio asignada. |
| `eutran` | String | Condicional | Requerido para LTE/NR | Identificador E-UTRAN. |
| `cellId` | Integer | Sí | Entero positivo | Identificador local de celda. |
| `lacTac` | Integer | Condicional | Requerido GSM/UMTS/LTE `[-32768, 32767]` | Local / Tracking Area Code. |
| `enodeB` | Integer | Condicional | Requerido para LTE | Identificador de estación base eNodeB. |
| `controlador` | String | No | Catálogo Controladores o nulo | Identificador BSC/RNC (**opcional**). |
| `arfcn` | String | Sí | Máx. 200 caracteres | Canalización de frecuencia absoluta. |
| `subtipoEbc` | String | Sí | Catálogo Subtipos EBC | Clasificación de estación base. |
| `modeloEquipo` | String | Sí | Catálogo Modelos BBU | Unidad base de procesamiento. |
| `tiltMecanico` | BigDecimal | Sí | Rango `[-999.99, 999.99]` | Inclinación mecánica del soporte (°). |
| `tiltElectrico` | BigDecimal | Sí | Rango `[-999.99, 999.99]` | Inclinación eléctrica del haz (°). |
| `azimuth` | BigDecimal | Sí | Rango estricto `[0.00, 360.00]` | Orientación angular respecto al norte (°). |
| `alturaAntena` | BigDecimal | Sí | Valor $> 0.00$ | Altura sobre el terreno (m). |
| `potencia` | BigDecimal | Sí | Rango `[-999.99, 999.99]` | Potencia de transmisión (W / dBm). |
| `modeloAntena` | String | Sí | Catálogo Modelos Antena | Modelo técnico homologado. |
| `perdidaConector` | BigDecimal | Sí | Rango `[-999.99, 999.99]` | Atenuación en conectores (dB). |
| `modeloJumper` | String | Sí | Catálogo Jumpers | Modelo de cable coaxial flexible. |
| `longitudJumper` | Integer | Sí | Entero $\ge 0$ | Longitud física en metros. |
| `fechaCreacion` | String | Sí | Formato `DD/MM/YYYY` | Fecha de registro inicial válida. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 DTO de Salida `CeldaEdicionResponseDto` (HTTP 200 OK)

| Atributo | Tipo | Descripción |
| :--- | :---: | :--- |
| `codigoCelda` | String | Identificador unívoco de la celda actualizada (ej: `C000193381`). |
| `codigoUnico` | String | Código del sitio físico portante asociado. |
| `estadoServicio` | String | Estado operativo resultante (`'En Servicio'`). |
| `azimuth` | BigDecimal | Azimuth persistido (`225.00`). |
| `potencia` | BigDecimal | Potencia persistida (`45.00`). |
| `mensaje` | String | Mensaje oficial: `"La celda se ha actualizado correctamente."` (`MSG-SIT-SUC-012`). |
| `updatedAt` | OffsetDateTime | Marca temporal ISO-8601 de la persistencia atómica. |
| `updatedBy` | String | Username del usuario autenticado que ejecutó la mutación. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Request Body (`PUT /api/v1/celdas/C000193381`)
```json
{
  "codigoUnico": "PI00399",
  "estadoServicio": "En Servicio",
  "nombreNodo": "PI00399_MISKIMAYO",
  "codigoCruce": "CRU-PI-399",
  "sectorFisico": 3,
  "sectorLogico": null,
  "bandaFrecuencia": "850",
  "tecnologia": "GSM",
  "numeroPortadora": "L1",
  "eutran": null,
  "cellId": 14506,
  "lacTac": 7308,
  "enodeB": null,
  "controlador": null,
  "arfcn": "185",
  "subtipoEbc": "MACRO-CELDA",
  "modeloEquipo": "BBU5900",
  "tiltMecanico": 0.00,
  "tiltElectrico": 6.70,
  "azimuth": 225.00,
  "alturaAntena": 45.00,
  "potencia": 45.00,
  "modeloAntena": "ESBANT2R4Y65M",
  "perdidaConector": 0.10,
  "modeloJumper": "FSJ4-50B",
  "longitudJumper": 3,
  "fechaCreacion": "15/09/2026"
}
```

### 7.2 Response 200 OK (Persistencia Exitosa)
```json
{
  "status": "SUCCESS",
  "code": 200,
  "message": "La celda se ha actualizado correctamente.",
  "data": {
    "codigoCelda": "C000193381",
    "codigoUnico": "PI00399",
    "estadoServicio": "En Servicio",
    "tecnologia": "GSM",
    "bandaFrecuencia": "850",
    "azimuth": 225.00,
    "potencia": 45.00,
    "controlador": null,
    "sectorLogico": null,
    "updatedAt": "2026-11-03T14:35:10-05:00",
    "updatedBy": "operador_rf_integratel"
  }
}
```

### 7.3 Response 400 Bad Request (Azimuth Inválido)
```json
{
  "status": "ERROR",
  "code": 400,
  "error": "BAD_REQUEST",
  "message": "El valor de Azimut debe encontrarse en el rango de 0 a 360 grados.",
  "codeRef": "MSG-SIT-ERR-118",
  "fieldErrors": [
    {
      "field": "azimuth",
      "rejectedValue": 365.00,
      "message": "El valor de Azimut debe encontrarse en el rango de 0 a 360 grados."
    }
  ],
  "timestamp": "2026-11-03T14:35:12-05:00"
}
```

### 7.4 Response 403 Forbidden (Acceso Denegado a Contratista EECC)
```json
{
  "status": "ERROR",
  "code": 403,
  "error": "FORBIDDEN",
  "message": "No cuenta con los permisos necesarios para modificar esta celda.",
  "codeRef": "MSG-SIT-ERR-114",
  "timestamp": "2026-11-03T14:35:15-05:00"
}
```

### 7.5 Response 404 Not Found (Celda Inexistente)
```json
{
  "status": "ERROR",
  "code": 404,
  "error": "NOT_FOUND",
  "message": "La celda con código C000999999 no existe o no se encuentra disponible.",
  "codeRef": "MSG-SIT-ERR-070",
  "timestamp": "2026-11-03T14:35:18-05:00"
}
```

### 7.6 Response 422 Unprocessable Entity (Código Único Inactivo)
```json
{
  "status": "ERROR",
  "code": 422,
  "error": "UNPROCESSABLE_ENTITY",
  "message": "El código único o catálogo seleccionado no se encuentra activo en el inventario.",
  "codeRef": "MSG-SIT-ERR-117",
  "details": "El Código Único PI99999 no existe o se encuentra en estado INACTIVO.",
  "timestamp": "2026-11-03T14:35:20-05:00"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Especificación del Productor Kafka
* **Clúster Kafka:** AWS MSK Clúster Principal (`msk-cluster.kafka.us-east-1.amazonaws.com:9092`).
* **Tópico de Eventos:** `telecom.sites.cellinventory.eventos.v1`
* **Semántica de Entrega:** *At-least-once* con clave de partición por `codigo_celda` para garantizar ordenamiento cronológico.

### 8.2 Estructura del Evento `com.telecom.sites.CeldaActualizadaEvent`
```json
{
  "eventId": "a7b3c2d1-9f4e-4b2a-8c1d-6e5f4a3b2c1d",
  "eventType": "com.telecom.sites.CeldaActualizadaEvent",
  "timestamp": "2026-11-03T14:35:10Z",
  "originService": "ms-cell-inventory",
  "payload": {
    "codigoCelda": "C000193381",
    "codigoUnico": "PI00399",
    "tecnologia": "GSM",
    "estadoServicio": "En Servicio",
    "modificadoPor": "operador_rf_integratel",
    "camposModificados": [
      {
        "campo": "azimuth",
        "valorAnterior": 220.00,
        "valorNuevo": 225.00
      },
      {
        "campo": "potencia",
        "valorAnterior": 40.00,
        "valorNuevo": 45.00
      }
    ]
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

```mermaid
erDiagram
    sitios ||--o{ celdas : "aloja físicamente"
    modelo_antenas ||--o{ celdas : "equipa RF"
    controladores ||--o{ celdas : "controla lógicamente"
    celdas ||--o{ auditoria_celdas : "registra historial"

    sitios {
        varchar codigo_unico PK
        varchar nombre_estacion
        varchar estado
        timestamp created_at
    }

    celdas {
        varchar codigo_celda PK
        varchar codigo_unico FK
        varchar estado_servicio
        varchar nombre_nodo
        varchar codigo_cruce
        integer sector_fisico
        integer sector_logico
        varchar banda_frecuencia
        varchar tecnologia
        varchar numero_portadora
        varchar eutran
        integer cell_id
        integer lac_tac
        integer enode_b
        varchar controlador FK
        varchar arfcn
        varchar subtipo_ebc
        varchar modelo_equipo
        numeric tilt_mecanico
        numeric tilt_electrico
        numeric azimuth
        numeric altura_antena
        numeric potencia
        varchar modelo_antena FK
        numeric perdida_conector
        varchar modelo_jumper
        integer longitud_jumper
        date fecha_creacion
        bigint version
        varchar updated_by
        timestamp updated_at
    }

    auditoria_celdas {
        bigserial id_auditoria PK
        varchar codigo_celda FK
        varchar usuario_modificador
        varchar tipo_evento
        jsonb valores_anteriores
        jsonb valores_nuevos
        timestamp fecha_modificacion
    }
```

### 9.1 Script DDL (PostgreSQL 16)
```sql
-- Tabla principal de inventario de celdas
CREATE TABLE IF NOT EXISTS celdas (
    codigo_celda VARCHAR(20) PRIMARY KEY,
    codigo_unico VARCHAR(30) NOT NULL,
    estado_servicio VARCHAR(30) NOT NULL DEFAULT 'En Servicio',
    nombre_nodo VARCHAR(127),
    codigo_cruce VARCHAR(31) NOT NULL,
    sector_fisico INTEGER NOT NULL,
    sector_logico INTEGER,
    banda_frecuencia VARCHAR(30) NOT NULL,
    tecnologia VARCHAR(20) NOT NULL,
    numero_portadora VARCHAR(20) NOT NULL,
    eutran VARCHAR(50),
    cell_id INTEGER NOT NULL,
    lac_tac INTEGER,
    enode_b INTEGER,
    controlador VARCHAR(50),
    arfcn VARCHAR(200) NOT NULL,
    subtipo_ebc VARCHAR(50) NOT NULL,
    modelo_equipo VARCHAR(50) NOT NULL,
    tilt_mecanico NUMERIC(5,2) NOT NULL,
    tilt_electrico NUMERIC(5,2) NOT NULL,
    azimuth NUMERIC(5,2) NOT NULL,
    altura_antena NUMERIC(6,2) NOT NULL,
    potencia NUMERIC(6,2) NOT NULL,
    modelo_antena VARCHAR(100) NOT NULL,
    perdida_conector NUMERIC(5,2) NOT NULL,
    modelo_jumper VARCHAR(50) NOT NULL,
    longitud_jumper INTEGER NOT NULL,
    fecha_creacion DATE NOT NULL,
    version BIGINT NOT NULL DEFAULT 0,
    created_by VARCHAR(100) NOT NULL DEFAULT 'SYSTEM',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_celdas_sitios FOREIGN KEY (codigo_unico) REFERENCES sitios (codigo_unico),
    CONSTRAINT fk_celdas_antenas FOREIGN KEY (modelo_antena) REFERENCES modelo_antenas (nombre),
    CONSTRAINT fk_celdas_controladores FOREIGN KEY (controlador) REFERENCES controladores (nombre),
    CONSTRAINT chk_azimuth_rango CHECK (azimuth >= 0.00 AND azimuth <= 360.00),
    CONSTRAINT chk_altura_positiva CHECK (altura_antena > 0.00)
);

-- Índices B-Tree optimizados para consultas de inventario
CREATE INDEX IF NOT EXISTS idx_celdas_codigo_unico ON celdas (codigo_unico);
CREATE INDEX IF NOT EXISTS idx_celdas_tecnologia_banda ON celdas (tecnologia, banda_frecuencia);
CREATE INDEX IF NOT EXISTS idx_celdas_controlador ON celdas (controlador);

-- Tabla de auditoría inmutable
CREATE TABLE IF NOT EXISTS auditoria_celdas (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(20) NOT NULL,
    usuario_modificador VARCHAR(100) NOT NULL,
    tipo_evento VARCHAR(30) NOT NULL DEFAULT 'ACTUALIZACION',
    valores_anteriores JSONB NOT NULL,
    valores_nuevos JSONB NOT NULL,
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_auditoria_celda FOREIGN KEY (codigo_celda) REFERENCES celdas (codigo_celda) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_auditoria_celda_fecha ON auditoria_celdas (codigo_celda, fecha_modificacion DESC);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as "Usuario Operativo RF"
    participant UI as "Angular SPA (Cell Inventory)"
    participant APIGW as "API Gateway (AWS)"
    participant MS as "ms-cell-inventory (Spring Boot)"
    participant DB as "Aurora PostgreSQL 16"
    participant KFK as "Apache Kafka (MSK)"

    U->>UI: Clic en Acción (⋮) de fila > 'Editar celda'
    UI->>APIGW: GET /api/v1/celdas/C000193381 (Bearer JWT)
    APIGW->>MS: Valida JWT y enruta a ms-cell-inventory
    MS->>DB: SELECT * FROM celdas WHERE codigo_celda = 'C000193381'
    DB-->>MS: Retorna registro actual de celda
    MS-->>APIGW: CeldaDetalleResponseDto (HTTP 200)
    APIGW-->>UI: Payload con 26 campos
    UI-->>U: Renderiza modal con valores precargados

    Note over U,UI: Edita parámetros técnicos (Azimuth=225, Potencia=45)
    U->>UI: Clic en 'GUARDAR'
    UI->>UI: Valida campos en cliente (Azimuth 0-360)
    UI-->>U: Despliega Diálogo Modal MSG-SIT-CNF-011
    U->>UI: Clic en 'Aceptar'

    UI->>APIGW: PUT /api/v1/celdas/C000193381 (Body JSON)
    APIGW->>MS: Enruta petición autorizada
    Note over MS: Valida claims JWT (exclusión EECC RN-SIT-005)
    
    rect rgb(240, 255, 240)
        Note over MS,DB: Transacción Atómica @Transactional
        MS->>DB: Valida Código Único activo y catálogos (RN-SIT-162 / 163)
        MS->>DB: UPDATE celdas SET azimuth=225, potencia=45, version=version+1 WHERE codigo_celda='C000193381'
        MS->>DB: INSERT INTO auditoria_celdas (valores_anteriores, valores_nuevos, updated_by)
        DB-->>MS: Commit transaccional exitoso
    end

    MS--)KFK: Publica evento CeldaActualizadaEvent (Asíncrono)
    MS-->>APIGW: CeldaEdicionResponseDto (HTTP 200 OK, MSG-SIT-SUC-012)
    APIGW-->>UI: Respuesta 200 OK
    UI-->>U: Despliega Toast superior verde 'La celda se ha actualizado correctamente.'
    UI->>UI: Cierra automáticamente la modal
    UI->>UI: Actualiza fila intervenida en grilla sin recargar página
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 CoE Gobierno API & Arquitectura
* **Contrato OpenAPI 3.0:** Nomenclatura camelCase para atributos JSON y kebab-case en paths REST.
* **Códigos de Estado Canónicos:** HTTP 200 para actualizaciones atómicas, HTTP 400 para fallos de validación, HTTP 403 para denegaciones RBAC, HTTP 404 para entidades inexistentes y HTTP 422 para inconsistencias de catálogo.

### 11.2 CoE Seguridad & DevSecOps
* **Validación de Claims en Backend:** Verificación de scope `sites:cells:write` y filtro estricto contra usuarios de contratistas externos (`EECC`).
* **Prevención de Inyección:** Parametrización estricta de consultas vía Spring Data JPA y Hibernate Criteria.
* **Auditoría Integral:** Trazabilidad inmutable de todas las mutaciones en `auditoria_celdas` con valores delta.

### 11.3 CoE Observabilidad & Resiliencia
* **Health Checks Actuator:** Endpoints `/actuator/health` con probes `liveness` y `readiness` para Kubernetes/ECS.
* **Trazabilidad Distribuida:** Propagación de cabecera `X-Correlation-Id` en logs y eventos de Kafka.
* **Control de Concurrencia:** Bloqueo optimista `@Version` para evitar sobrescrituras ciegas concurrentes.

