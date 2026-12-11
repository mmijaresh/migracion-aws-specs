---
id: HU-SIT-008
title: "Especificación Técnica: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-008 -- Especificación Técnica: Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud, Gestores de Base de Datos y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de actualización masiva de términos de renta, régimen de propiedad y contratos inmobiliarios de Sites Inventory. Resto de secciones preservadas íntegramente.

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Conexión e Infraestructura](#2-datos-de-conexión-e-infraestructura)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid)](#10-diagrama-de-secuencia-e2e-mermaid)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica diseña la arquitectura, contratos OpenAPI, componentes Spring Boot 3 y persistencia en Amazon Aurora PostgreSQL para soportar las 10 casuísticas contractuales e inmobiliarias del importador masivo en `ms-sites-inventory`:
* **Validación de reglas financieras y cronológicas:** Cánones con renta $> 0.00$, monedas homologadas (`PEN`/`USD`), fechas $\ge 01/01/1990$, fin posterior a inicio, plazos y preavisos numéricos enteros (`RN-SIT-049`, `RN-SIT-050`, `RN-SIT-051`).
* **Gobierno de catálogos corporativos:** Razón social contra empresas homologadas, clasificaciones jurídicas y términos de disolución (`RN-SIT-052`, `RN-SIT-053`).
* **Dominio público y vía pública:** Coherencia de ocupación municipal sin canon privado a terceros (`RN-SIT-054`).
* **Seguridad granular y segregación RBAC:** Control de acceso mediante roles `Operaciones` y `Contratos` con denegación reactiva en frontend y validación en API Gateway / Spring Security (`RN-SIT-055`, `RN-SIT-005`).
* **Tolerancia a fallos y auditoría atómica:** Persistencia por lotes (chunks de 100 registros) exclusiva para registros conformes y bitácora con origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-035`, `RN-SIT-036`, `RN-SIT-031`).

---

## 2. Datos de Conexión e Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Configuración / Valor |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` con procesamiento por bloques (`hibernate.jdbc.batch_size: 100`) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Caché de Catálogos Corporativos (Amazon ElastiCache Redis)
* **Cluster:** `redis-sitios-catalogos-prod.cache.amazonaws.com:6379`
* **Propósito:** Almacenamiento en memoria de razones sociales de torreras homologadas, divisas, tipos de adquisición y regímenes de penalidad para validación ultrarrápida en memoria en el Paso 2 ($< 15\text{ ms}$).

### 2.3 Event Streaming Asíncrono (Amazon Managed Streaming for Apache Kafka - MSK)
* **Cluster:** `msk-sitios-prod.kafka.us-east-1.amazonaws.com:9092`
* **Tópico Kafka:** `telecom.sites.contratos.eventos.v1`
* **Evento Emitido:** `ImportacionMasivaContratosCompletadaEvent`
* **Propósito:** Sincronización con el ERP SAP Inmobiliario (Módulo RE-FX) y Cuentas por Pagar.

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa / Origen | Impacto en la Operación | Mitigación / Estrategia de Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP en guardado masivo | Falla de conexión a base de datos | Reintentos exponenciales con Spring Retry (3x con backoff 500ms). Si persiste, rollback del chunk y error 503. |
| **`AUDIT-LOG-FAIL`** | Falla al insertar en bitácora histórica | Violación de integridad transaccional | Rollback atómico de la transacción del registro según `RN-SIT-036` y reporte de `MSG-SIT-ERR-013`. |
| **`INVALID-AMOUNT-CURRENCY`** | Monto $\le 0$ o moneda ajena a PEN/USD | Inconsistencia financiera | Marcación de fila como `ERROR` en Paso 2 con `MSG-SIT-ERR-042` o `MSG-SIT-ERR-043`. |
| **`INVALID-DATE-RANGE`** | Fecha fin $\le$ inicio o fecha $< 1990$ | Inconsistencia cronológica | Marcación de fila como `ERROR` en Paso 2 con `MSG-SIT-ERR-044` o `MSG-SIT-ERR-045`. |
| **`COMPANY-NOT-FOUND`** | Razón social no homologada en catálogo | Discrepancia con maestro corporativo | Marcación de fila como `ERROR` con `MSG-SIT-ERR-046`. |
| **`RBAC-FORBIDDEN`** | Intento de procesar opción ajena al rol | Intento de ejecución no autorizado | Rechazo inmediato con HTTP 403 Forbidden (`MSG-SIT-ERR-049`). |

---

## 4. Narrativa Técnica del Proceso

1. **Filtro de Seguridad y Control RBAC (`RN-SIT-055`, `RN-SIT-005`):**
   - El interceptor `ContractSecurityInterceptor` extrae los claims del JWT:
     - Casuística 10 (`terminos-contractuales`): Exige rol `CONTRATOS`.
     - Casuísticas 1 a 9 (`propietario-*`, `servidumbre-paso`): Exigen rol `OPERACIONES`.
     - Si el rol es insuficiente, deniega la petición con `HTTP 403 Forbidden` (`MSG-SIT-ERR-049`).
2. **Validación Sintáctica y Semántica en Paso 2:**
   - El servicio `ContractImportValidationEngine` procesa el stream del archivo (`.xlsx` o `.csv`):
     - **Existencia de Código Único (`RN-SIT-032`):** Verifica existencia en inventario activo y exclusión de BYS (`MSG-SIT-ERR-041`, `MSG-SIT-ERR-014`).
     - **Reglas Económicas (`RN-SIT-050`):** Para esquemas con renta, comprueba que el monto sea un decimal mayor a cero (`MSG-SIT-ERR-042`) y que la divisa sea `PEN` o `USD` (`MSG-SIT-ERR-043`). En esquemas sin renta, fija condición no onerosa.
     - **Reglas Cronológicas (`RN-SIT-049`):** Comprueba que las fechas sean $\ge 01/01/1990$ (`MSG-SIT-ERR-045`) y que la fecha de fin sea estrictamente mayor a la fecha de inicio (`MSG-SIT-ERR-044`).
     - **Reglas Numéricas de Plazo (`RN-SIT-051`):** Valida enteros no negativos para plazo en años y preaviso en días.
     - **Catálogos Homologados (`RN-SIT-052`, `RN-SIT-053`):** Valida razón social contra el Set en Redis de empresas autorizadas (`MSG-SIT-ERR-046`), clasificación del tercero (`MSG-SIT-ERR-048`) y términos de disolución contractual (`MSG-SIT-ERR-047`).
     - **Vía Pública (`RN-SIT-054`):** Si es 'Sí', comprueba régimen de dominio público sin canon privado.
   - Los resultados se persisten temporalmente en `sitio_importacion_filas` bajo un `sessionImportId`.
3. **Persistencia Parcial Segura en Paso 3 (`RN-SIT-035`):**
   - Al recibir la confirmación con `sessionImportId`, el servicio recupera **exclusivamente las filas con estado OK**.
   - Procesa en chunks de 100 registros:
     - Actualiza o inserta en `sitio_contrato`, `sitio_piso`, `sitio_espacio_adicional` o `sitio_servidumbre_paso` según la casuística seleccionada.
     - Inserta los registros comparativos (valor anterior vs. nuevo) en `sitios_auditoria_log` con origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-031`).
4. **Publicación Asíncrona en Kafka y Respuesta:**
   - Publica el evento `ImportacionMasivaContratosCompletadaEvent` en Kafka MSK.
   - Retorna `200 OK` con el conteo de actualizados y `MSG-SIT-SUC-003`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Endpoint | Parámetros / Body | Descripción |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/sitios/importacion-masiva/contratos/validar` | Multipart (`file`: archivo binario, `casuistica`: string, `mapping`: JSON string) | Valida el archivo cargado y retorna la grilla preliminar con badges OK/ERROR. |
| `POST` | `/api/v1/sitios/importacion-masiva/contratos/ejecutar` | JSON Body (`sessionImportId`: UUID) | Ejecuta la persistencia exclusiva de registros válidos y registra auditoría. |
| `GET` | `/api/v1/sitios/importacion-masiva/plantillas/{casuistica}` | Path Variable (`casuistica`: string) | Descarga la plantilla Excel (.xlsx) preformateada según la opción seleccionada. |
| `GET` | `/api/v1/sitios/importacion-masiva/catalogos/{casuistica}` | Path Variable (`casuistica`: string) | Descarga el archivo Excel con las listas maestras homologadas. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Estructura Response | Descripción |
| :--- | :---: | :--- | :--- |
| `/contratos/validar` | `200 OK` | `sessionImportId`, `totalRegistros`, `totalValidos`, `totalErrores`, `filas[]` | Detalle fila por fila con badge y observaciones. |
| `/contratos/validar` | `400 Bad Request` | `codigoError`, `mensaje` (`MSG-SIT-ERR-017` o `018`) | Archivo no soportado o vacío. |
| `/contratos/validar` | `403 Forbidden` | `codigoError`, `mensaje` (`MSG-SIT-ERR-049`) | Rol insuficiente para la casuística. |
| `/contratos/ejecutar` | `200 OK` | `sessionImportId`, `totalActualizados`, `estado`, `mensaje` (`MSG-SIT-SUC-003`) | Resumen de ejecución y confirmación de persistencia. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Response de Validación (`POST /contratos/validar`)
```json
{
  "sessionImportId": "f7a3b1c2-9012-4def-a1b2-c3d4e5f60808",
  "casuistica": "propietario-infraestructura-renta",
  "totalRegistros": 30,
  "totalValidos": 28,
  "totalErrores": 2,
  "filas": [
    {
      "filaNumero": 2,
      "codigoUnico": "LI00001",
      "estado": "OK",
      "observacion": null,
      "payloadValidado": {
        "tipoAdquisicion": "Torrero",
        "razonSocial": "AMERICAN TOWER DEL PERU S.R.L.",
        "clasificacionTercero": "Persona Jurídica",
        "montoRenta": 2500.00,
        "tipoMoneda": "USD",
        "fechaInicio": "2026-01-01",
        "fechaFin": "2036-01-01",
        "tipoPlazo": "Plazo forzoso con penalidad"
      }
    },
    {
      "filaNumero": 3,
      "codigoUnico": "LI00002",
      "estado": "ERROR",
      "observacion": "Monto de renta inválido: Para contratos con renta, el monto debe ser un valor numérico mayor a cero.",
      "codigoMensaje": "MSG-SIT-ERR-042",
      "payloadValidado": null
    }
  ]
}
```

### 7.2 Request y Response de Ejecución (`POST /contratos/ejecutar`)
```json
// Request
{
  "sessionImportId": "f7a3b1c2-9012-4def-a1b2-c3d4e5f60808"
}

// Response
{
  "sessionImportId": "f7a3b1c2-9012-4def-a1b2-c3d4e5f60808",
  "totalActualizados": 28,
  "totalOmitidos": 2,
  "estado": "COMPLETADO",
  "mensaje": "Importación masiva completada exitosamente. Se actualizaron 28 registros.",
  "timestamp": "2026-10-02T14:35:00Z"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka)

### 8.1 Contrato del Evento Kafka
* **Tópico:** `telecom.sites.contratos.eventos.v1`
* **Clave del Mensaje (Key):** `sessionImportId`
* **Payload Avro / JSON Schema:**
```json
{
  "eventId": "evt-77a8b9c0-1122-3344-5566-778899aabbcc",
  "eventType": "ImportacionMasivaContratosCompletadaEvent",
  "version": "1.0",
  "timestamp": "2026-10-02T14:35:01Z",
  "sessionImportId": "f7a3b1c2-9012-4def-a1b2-c3d4e5f60808",
  "casuistica": "propietario-infraestructura-renta",
  "usuarioId": "usr_calvarado",
  "totalSitiosActualizados": 28,
  "sitiosActualizados": ["LI00001", "LI00003", "LI00004"]
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Diagrama de Entidad-Relación (Mermaid)

```mermaid
erDiagram
    SITIOS ||--o{ SITIO_CONTRATO : "posee"
    SITIOS ||--o{ SITIO_PISO : "registra tenencia de"
    SITIOS ||--o{ SITIO_SERVIDUMBRE_PASO : "posee derecho de"
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "genera traza"
    SITIO_IMPORTACION_SESION ||--o{ SITIO_IMPORTACION_FILAS : "contiene"

    SITIOS {
        varchar(10) codigo_unico PK
        varchar(150) nombre_estacion
        integer estado_global
        integer operatividad_global
        date fecha_baja_sitio
    }

    SITIO_CONTRATO {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) tipo_adquisicion
        varchar(150) razon_social
        varchar(80) clasificacion_tercero
        varchar(150) titular_nombre
        numeric(12_2) monto_renta
        varchar(3) tipo_moneda
        date fecha_inicio
        date fecha_fin
        varchar(80) tipo_plazo
        integer plazo_anios
        integer preaviso_dias
        boolean instalacion_via_publica
        timestamp fecha_actualizacion
        varchar(50) usuario_actualizacion
    }

    SITIO_PISO {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(150) propietario_piso
        varchar(20) condicion_renta
        numeric(12_2) monto_renta
        varchar(3) tipo_moneda
        varchar(150) subarrendador
        date fecha_inicio
        date fecha_fin
    }

    SITIO_SERVIDUMBRE_PASO {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) tipo_adquisicion
        varchar(150) titular_paso
        varchar(150) otorgante
        varchar(20) condicion_renta
        numeric(12_2) monto_renta
        varchar(3) tipo_moneda
    }

    SITIOS_AUDITORIA_LOG {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) usuario_id
        varchar(100) usuario_nombre
        varchar(50) accion
        varchar(50) campo_modificado
        text valor_anterior
        text valor_nuevo
        timestamp fecha_creacion
        varchar(50) origen
    }

    SITIO_IMPORTACION_SESION {
        uuid id PK
        varchar(80) casuistica
        varchar(50) usuario_id
        integer total_registros
        integer total_validos
        integer total_errores
        timestamp fecha_creacion
    }

    SITIO_IMPORTACION_FILAS {
        bigserial id PK
        uuid sesion_id FK
        integer fila_numero
        varchar(10) codigo_unico
        varchar(10) estado
        text observacion
        jsonb payload_validado
    }
```

### 9.2 Script DDL de Persistencia (PostgreSQL 16)

```sql
-- Esquema relacional para gestión contractual masiva en Sites Inventory
CREATE TABLE IF NOT EXISTS sitio_contrato (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    tipo_adquisicion VARCHAR(50) NOT NULL,
    razon_social VARCHAR(150) NOT NULL,
    clasificacion_tercero VARCHAR(80) NOT NULL,
    titular_nombre VARCHAR(150),
    monto_renta NUMERIC(12,2) CHECK (monto_renta >= 0),
    tipo_moneda VARCHAR(3) CHECK (tipo_moneda IN ('PEN', 'USD')),
    fecha_inicio DATE,
    fecha_fin DATE,
    tipo_plazo VARCHAR(80),
    plazo_anios INTEGER CHECK (plazo_anios >= 0),
    preaviso_dias INTEGER CHECK (preaviso_dias >= 0),
    instalacion_via_publica BOOLEAN DEFAULT FALSE NOT NULL,
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_actualizacion VARCHAR(50) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sitio_contrato_codigo ON sitio_contrato(codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitio_contrato_razon_social ON sitio_contrato(razon_social);

CREATE TABLE IF NOT EXISTS sitio_piso (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    propietario_piso VARCHAR(150) NOT NULL,
    condicion_renta VARCHAR(20) NOT NULL CHECK (condicion_renta IN ('Con Renta', 'Sin Renta')),
    monto_renta NUMERIC(12,2) CHECK (monto_renta >= 0),
    tipo_moneda VARCHAR(3) CHECK (tipo_moneda IN ('PEN', 'USD')),
    subarrendador VARCHAR(150),
    fecha_inicio DATE,
    fecha_fin DATE,
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_actualizacion VARCHAR(50) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sitio_piso_codigo ON sitio_piso(codigo_unico);

CREATE TABLE IF NOT EXISTS sitio_servidumbre_paso (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    tipo_adquisicion VARCHAR(50) NOT NULL,
    titular_paso VARCHAR(150) NOT NULL,
    otorgante VARCHAR(150),
    condicion_renta VARCHAR(20) NOT NULL CHECK (condicion_renta IN ('Con Renta', 'Sin Renta')),
    monto_renta NUMERIC(12,2) CHECK (monto_renta >= 0),
    tipo_moneda VARCHAR(3) CHECK (tipo_moneda IN ('PEN', 'USD')),
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_actualizacion VARCHAR(50) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sitio_servidumbre_codigo ON sitio_servidumbre_paso(codigo_unico);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor (Operaciones / Contratos)
    participant UI as Angular 17 Frontend
    participant GW as API Gateway (Ocelot / Spring Cloud)
    participant Auth as Security Filter (JWT / RBAC)
    participant Service as ms-sites-inventory (Validation / Batch)
    participant Redis as ElastiCache Redis (Catálogos)
    participant DB as Aurora PostgreSQL 16
    participant Kafka as Amazon MSK (Eventos)

    Note over Gestor,UI: Paso 1: Selección y Carga
    Gestor->>UI: Selecciona opción contractual y adjunta archivo
    UI->>GW: POST /contratos/validar (Multipart + Mapping)
    GW->>Auth: Valida Token y Permisos RBAC (RN-SIT-055)
    Auth-->>GW: Autorizado (Claims Validados)
    GW->>Service: Valida lote de contratos

    Note over Service,Redis: Paso 2: Validación Sintáctica y Semántica
    loop Por cada fila del archivo
        Service->>DB: Valida existencia de Código Único (RN-SIT-032)
        Service->>Redis: Valida Razón Social contra catálogo oficial (RN-SIT-052)
        Service->>Service: Valida montos > 0, PEN/USD (RN-SIT-050) y fin > inicio (RN-SIT-049)
    end
    Service->>DB: Guarda resultados en tabla temporal de sesión
    Service-->>UI: Retorna sessionImportId, totales y grilla de validación
    UI-->>Gestor: Despliega badges OK / ERROR y observaciones

    Note over Gestor,DB: Paso 3: Confirmación y Persistencia
    Gestor->>UI: Pulsa CONFIRMAR Y COMENZAR IMPORTACIÓN
    UI->>UI: Abre modal de confirmación MSG-SIT-CNF-002
    Gestor->>UI: Acepta modal
    UI->>Service: POST /contratos/ejecutar (sessionImportId)
    Service->>DB: Inicia transacción: recupera filas con estado OK (RN-SIT-035)
    loop En chunks de 100 registros
        Service->>DB: Persiste en sitio_contrato / sitio_piso / servidumbre
        Service->>DB: Inserta bitácora histórica origen IMPORTACIÓN MASIVA (RN-SIT-036)
    end
    Service->>Kafka: Emite ImportacionMasivaContratosCompletadaEvent
    Service-->>UI: Retorna 200 OK con total de actualizados (MSG-SIT-SUC-003)
    UI-->>Gestor: Muestra badges verde ACTUALIZADO CORRECTAMENTE y botón EXPORTAR
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### 11.1 Definition of Ready (DoR Técnico)
- [x] Contratos OpenAPI formalizados para `/validar` y `/ejecutar`.
- [x] Reglas de validación financiera, vigencia y catálogos (`RN-SIT-049` a `RN-SIT-055`) especificadas.
- [x] Control de acceso RBAC implementado con `@PreAuthorize("hasAnyRole('OPERACIONES', 'CONTRATOS')")`.
- [x] Esquema DDL en PostgreSQL Aurora con claves foráneas e índices de rendimiento.
- [x] Evento Kafka estructurado en Avro/JSON Schema para integración downstream.

### 11.2 Definition of Done (DoD Técnico)
- [ ] Cobertura de pruebas unitarias $> 85\%$ con JUnit 5 y Mockito para `ContractImportValidationEngine`.
- [ ] Pruebas de integración con Testcontainers (`PostgreSQL 16` y `Kafka`) para validación de transaccionalidad atómica y rollback ante fallos de auditoría (`MSG-SIT-ERR-013`).
- [ ] Prueba de rendimiento validada para archivos de 15,000 registros procesados en menos de 10 segundos en AWS Fargate.
- [ ] Análisis estático de código sin vulnerabilidades críticas en SonarQube / Snyk.
