---
id: HU-SIT-004
title: "Especificación Técnica: Edición y Actualización de Atributos de Código Único"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: sites_inventory
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-004 -- Especificación Técnica: Edición y Actualización de Atributos de Código Único

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Homologación de roles de usuario en correlación con claims de token JWT y reglas de autorización RBAC (`ROLE_ADMIN`, `ROLE_OPERACIONES`, `ROLE_CONTRATOS`, `ROLE_REGULATORIO`, `ROLE_REUBICADOR`, `ROLE_DESMONTADOR`, `ROLE_PLANNING`) según `RN-SIT-027`. Resto de contratos técnicos, DDL y diagramas de secuencia preservados íntegramente.  

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Legado / Conexión / Infraestructura](#2-datos-de-legado--conexión--infraestructura)
- [3. Tabla de Errores de Conectividad y Salud](#3-tabla-de-errores-de-conectividad-y-salud)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Sincronización entre Servicios y Kafka](#8-matriz-de-mapeo-y-sincronización-entre-servicios-y-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql)
- [10. Diagrama de Secuencia E2E](#10-diagrama-de-secuencia-e2e)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica diseña el contrato de actualización, las validaciones de gobernanza RBAC por sección y atributo sensible, la persistencia transaccional de estados en Amazon Aurora PostgreSQL y la generación inmutable de la bitácora de auditoría comparativa (valores anteriores vs. valores nuevos) para la modificación de sitios existentes.

El microservicio responsable es:
`ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto / Gradle 8.x)

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Valor de Conexión / Configuración |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Host / Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` (con bloqueo pesimista en fila del sitio `PESSIMISTIC_WRITE`) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 25`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Integración Asíncrona / Kafka
* **Definición de Alcance:** De acuerdo con la directiva funcional, los cambios de atributos, bajas y ceses operativos no se publican en Apache Kafka hacia sistemas externos (SAP PM, Remedy/Ticketera); su impacto es estrictamente interno dentro de `ms-sites-inventory`.
* **Observabilidad Interna:** Métricas de actualización registradas mediante Micrometer y exportadas a CloudWatch Logs / Prometheus.

---

## 3. Tabla de Errores de Conectividad y Salud

| Código Error | Origen / Causa | Impacto en Operación | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP Aurora | Falla en actualización del sitio | Circuit Breaker Resilience4j (umbral 50% fallas, wait 10s). Reintentos 3 veces antes de 503. |
| **`AUDIT-LOG-FAIL`** | Error en persistencia de tabla de auditoría | Bloqueo estricto de guardado | Rollback transaccional de toda la operación (`@Transactional(rollbackFor = Exception.class)`) y emisión de `MSG-SIT-ERR-013`. |
| **`SITE-NOT-FOUND`** | Código único inexistente en base de datos | No se puede ejecutar actualización | Retorna `404 Not Found` con mensaje controlado `MSG-SIT-ERR-004`. |
| **`RBAC-FORBIDDEN`** | Token JWT sin atribución para campo editado | Intento de alteración no autorizada | Filtro de seguridad intercepta payload y retorna `403 Forbidden` (`MSG-SIT-ERR-009`). |

---

## 4. Narrativa Técnica del Proceso

El flujo de actualización se procesa mediante las siguientes etapas transaccionales:

1. **Autenticación e Intercepción de Claims RBAC:**  
   El API Gateway extrae el token JWT y valida el scope base `sites_inventory:sites:update`.  
   En la capa de servicio (`SitioUpdateService`), se inspecciona el payload contra los scopes granulares del usuario:
   - Si el payload contiene cambios en `fechaBajaSitio` y el token carece de `sites_inventory:sites:edit_baja`, lanza `AccessDeniedException` (`MSG-SIT-ERR-009`).
   - Si contiene cambios en `ubicacion` y carece de `sites_inventory:sites:edit_ubicacion`, lanza `AccessDeniedException`.
   - Si contiene cambios en `torre` y carece de `sites_inventory:sites:edit_torre`, lanza `AccessDeniedException`.
   - Si contiene cambios en `nombreEstacion` y carece de `sites_inventory:sites:edit_nombre`, lanza `AccessDeniedException`.
2. **Validación de Bloqueo Pesimista y Existencia:**  
   Ejecuta `sitioRepository.findByCodigoUnicoWithLock(codigoUnico)`. Si no existe, retorna `404 Not Found` (`MSG-SIT-ERR-004`).
3. **Validación de Unicidad de Nombre (`RN-SIT-006`):**  
   Si `nombreEstacion` fue modificado, valida `sitioRepository.existsByNombreEstacionAndCodigoUnicoNot(nuevoNombre, codigoUnico)`. Si colisiona, retorna `409 Conflict` con `MSG-SIT-ERR-007`.
4. **Regla Reactiva de Cierre Operativo por Fecha de Baja (`RN-SIT-028`):**  
   - Si `request.getFechaBajaSitio() != null`: fuerza `sitio.setEstadoGlobal(EstadoSitio.INACTIVO)` y `sitio.setOperatividadGlobal(OperatividadSitio.INOPERATIVO)`.
   - Si `request.getFechaBajaSitio() == null` y anteriormente tenía fecha de baja: permite la asignación manual de los valores provistos en el request.
5. **Cálculo de Vigencia de Tráfico Móvil (`RN-SIT-029`):**  
   Si se modifica `fechaUltimoTrafico`: calcula `ChronoUnit.DAYS.between(fechaUltimoTrafico, LocalDate.now())`. Si es $\le 90$, asigna indicador activo; si es $> 90$ o nula, asigna inactivo.
6. **Comparación y Generación de Bitácora de Auditoría (`RN-SIT-031`):**  
   El interceptor `AuditEntityDiffService` compara reflexivamente cada campo modificado del DTO contra el estado actual de la entidad en base de datos. Para cada discrepancia genera un registro en memoria de `SitioAuditoriaLogEntity` con `(campo, valorAnterior, valorNuevo, usuarioId, nombreUsuario, timestamp)`.
7. **Persistencia Transaccional Atómica:**  
   En la misma transacción:
   - Se actualizan las tablas `sitios`, `ubicaciones_sitio`, `torres_sitio`, `estaciones_moviles`, `propietarios_sitio`.
   - Se ejecuta `sitioAuditoriaLogRepository.saveAll(auditLogs)`.
   - Si cualquiera de las dos operaciones falla, se dispara un `ROLLBACK` total impidiendo inconsistencias.
8. **Respuesta HTTP:** Retorna `200 OK` con `SitioActualizadoResponseDTO` conteniendo el resumen del sitio y mensaje `MSG-SIT-SUC-002`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint de Actualización de Sitio
* **Método:** `PUT`
* **Ruta:** `/api/v1/sitios/{codigoUnico}`
* **Content-Type:** `application/json`
* **Seguridad:** Bearer Token JWT (`scope: sites_inventory:sites:update`)

| Atributo en Request | Tipo | Mandatorio | Regla Técnica / Permiso Requerido |
| :--- | :---: | :---: | :--- |
| **`codigoUnico` (Path)** | String | Sí | Llave primaria inmutable (ej: `PI00901`). Valida existencia (`RN-SIT-009`). |
| **`resumen.nombreEstacion`** | String | Sí | Requiere `sites_inventory:sites:edit_nombre`. Unicidad contra otros sitios (`RN-SIT-006`). |
| **`resumen.estadoGlobal`** | String | Sí | `ACTIVO` o `INACTIVO`. Forzado a `INACTIVO` si existe fecha de baja (`RN-SIT-028`). |
| **`resumen.operatividadGlobal`** | String | Sí | `OPERATIVO` o `INOPERATIVO`. Forzado a `INOPERATIVO` si existe fecha de baja (`RN-SIT-028`). |
| **`resumen.tipoEstacion`** | String | Sí | Recategorizable (9 tipos). Condiciona estación móvil (`RN-SIT-024`). |
| **`resumen.medioTx`** | String | Sí | `FIBRA_OPTICA, SATELITAL, MICROONDAS, SIN_PLAN`. |
| **`resumen.fechaBajaSitio`** | LocalDate | No | **Requiere `sites_inventory:sites:edit_baja`.** Fecha ISO `YYYY-MM-DD` (`RN-SIT-028`). |
| **`resumen.fechaUltimoTrafico`**| LocalDate | No | Fecha ISO `YYYY-MM-DD`. Dispara recálculo dinámico de tráfico (`RN-SIT-029`). |
| **`resumen.switches`** | Object | No | Banderas: `codigoSimilar`, `reubicacion`, `ranSharing`. |
| **`resumen.ubicacion`** | Object | Condicional | **Requiere `sites_inventory:sites:edit_ubicacion`.** Coordenadas decimales con punto (`RN-SIT-013`). |
| **`torre`** | Object | Condicional | **Requiere `sites_inventory:sites:edit_torre`.** Tipos, alturas y mimetizado (`RN-SIT-025`, `026`). |
| **`propietario`** | Object | Sí | Términos y matriz de componentes patrimoniales (`RN-SIT-017`). |

### 5.2 Endpoint de Consulta de Bitácora de Auditoría
* **Método:** `GET`
* **Ruta:** `/api/v1/sitios/{codigoUnico}/auditoria`
* **Parámetros Query:** `page` (default 0), `size` (default 20), `sort` (default `fechaHora,desc`)
* **Seguridad:** Bearer Token JWT (`scope: sites_inventory:sites:read`)

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuesta de Actualización Exitosa (`200 OK`)
| Atributo en Response | Tipo | Descripción |
| :--- | :---: | :--- |
| **`codigoUnico`** | String | Identificador inmutable del sitio (ej. `PI00901`). |
| **`nombreEstacion`** | String | Nombre de estación resultante. |
| **`estadoGlobal`** | String | `ACTIVO` o `INACTIVO` resultante tras reglas reactivas. |
| **`operatividadGlobal`** | String | `OPERATIVO` o `INOPERATIVO` resultante. |
| **`fechaBajaSitio`** | LocalDate | Fecha de baja registrada o nulo. |
| **`traficoActivo`** | Boolean | Indicador recalculado de tráfico móvil vigente. |
| **`totalCambiosAuditados`**| Integer | Número de atributos alterados y guardados en la bitácora. |
| **`mensaje`** | String | Texto confirmatorio oficial: `MSG-SIT-SUC-002`. |
| **`actualizadoEn`** | OffsetDateTime | Timestamp ISO-8601 UTC de la transacción. |

### 6.2 Respuesta de Bitácora de Auditoría (`200 OK`)
| Atributo en Response | Tipo | Descripción |
| :--- | :---: | :--- |
| **`content`** | List | Lista de eventos de auditoría (`AuditoriaItemDTO`). |
| **`content[].id`** | Long | Identificador secuencial del registro de log. |
| **`content[].fechaHora`** | OffsetDateTime | Timestamp exacto de la modificación. |
| **`content[].usuario`** | String | Identificador y nombre del usuario responsable. |
| **`content[].campoModificado`** | String | Nombre representativo del campo alterado. |
| **`content[].valorAnterior`** | String | Valor previo antes de la persistencia. |
| **`content[].valorNuevo`** | String | Nuevo valor persistido. |
| **`pageable`** | Object | Metadata estándar de paginación de Spring Data. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Ejemplo Request JSON (`PUT /api/v1/sitios/PI00901`)
```json
{
  "resumen": {
    "nombreEstacion": "PIURA_CENTRO_1",
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "tipoEstacion": "EBC",
    "medioTx": "MICROONDAS",
    "fechaBajaSitio": "2026-09-10",
    "fechaUltimoTrafico": "2026-09-08",
    "tipoAdquisicion": "PROPIO",
    "propietarioServicio": "INTEGRATEL PERU S.A.A.",
    "switches": {
      "codigoSimilar": false,
      "reubicacion": false,
      "ranSharing": false
    },
    "ubicacion": {
      "direccion": "Av. Grau 450",
      "latitud": -5.194490,
      "longitud": -80.632820,
      "departamentoId": "20",
      "provinciaId": "2001",
      "distritoId": "200101",
      "centroPobladoId": "2001010001",
      "msnm": 36
    }
  },
  "torre": {
    "ubicacionTorre": "OUTDOOR",
    "clasificacionTorre": "GREENFIELD",
    "tipoTorre": "Autosoportada",
    "alturaTorre": 30.00,
    "alturaEdificio": null,
    "mimetizadoTipo": "NO_REQUIERE",
    "mimetizado": "NO APLICA"
  },
  "propietario": {
    "infraestructura": {
      "indicativoRenta": "CON_RENTA",
      "tipoAdquisicion": "TERCERO",
      "clasificacionTercero": "PERSONA_JURIDICA",
      "razonSocial": "INMOBILIARIA NORTE S.A."
    },
    "piso": {
      "indicativoRenta": "CON_RENTA",
      "tipoAdquisicion": "TERCERO",
      "clasificacionTercero": "PERSONA_JURIDICA",
      "razonSocial": "INMOBILIARIA NORTE S.A.",
      "subarrendamiento": false
    }
  }
}
```

### 7.2 Ejemplo Response JSON (`200 OK`)
```json
{
  "codigoUnico": "PI00901",
  "nombreEstacion": "PIURA_CENTRO_1",
  "estadoGlobal": "INACTIVO",
  "operatividadGlobal": "INOPERATIVO",
  "fechaBajaSitio": "2026-09-10",
  "traficoActivo": true,
  "totalCambiosAuditados": 4,
  "mensaje": "Los datos han sido guardados satisfactoriamente.",
  "actualizadoEn": "2026-10-02T17:42:00.456Z"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

* **Directiva Funcional:** No se publican eventos en Apache Kafka hacia sistemas externos (SAP PM, Remedy, BSS). La operación de modificación de atributos tiene alcance exclusivamente local en `ms-sites-inventory`.
* **Auditoría Interna:** Persistida transaccionalmente en la tabla `sites_inventory.sitios_auditoria_log`.
* **Métricas y Telemetría:**  
  * `sites.update.count`: Contador Micrometer incrementado por cada actualización exitosa etiquetado por `resultado=SUCCESS` o `resultado=FAILED`.
  * `sites.update.latency`: Timer Micrometer para medir latencia de la transacción de actualización.

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

### 9.1 Script DDL SQL (Tabla de Auditoría Inmutable)
```sql
-- Esquema: bd_sitios_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

-- 1. Tabla de Auditoría Inmutable de Sitios (Append-Only)
CREATE TABLE sites_inventory.sitios_auditoria_log (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL,
    codigo_unico VARCHAR(10) NOT NULL,
    usuario_id VARCHAR(50) NOT NULL,
    nombre_usuario VARCHAR(100) NOT NULL,
    campo_modificado VARCHAR(100) NOT NULL,
    valor_anterior TEXT,
    valor_nuevo TEXT,
    fecha_hora TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    direccion_ip VARCHAR(45),
    CONSTRAINT fk_auditoria_sitio FOREIGN KEY (sitio_id) 
        REFERENCES sites_inventory.sitios(id) ON DELETE CASCADE
);

-- Índices de Rendimiento para Pantalla de Log Details
CREATE INDEX idx_sitios_auditoria_codigo_fecha 
    ON sites_inventory.sitios_auditoria_log(codigo_unico, fecha_hora DESC);

CREATE INDEX idx_sitios_auditoria_sitio_id 
    ON sites_inventory.sitios_auditoria_log(sitio_id);
```

### 9.2 Diagrama Entidad-Relación (ERD)
```mermaid
erDiagram
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "registra cambios (inmutable)"
    SITIOS ||--o| ESTACIONES_MOVILES : "posee (condicional)"
    SITIOS ||--|| UBICACIONES_SITIO : "localizado en"
    SITIOS ||--|| TORRES_SITIO : "soporte estructural"
    SITIOS ||--o{ PROPIETARIOS_SITIO : "desglose tenencia"

    SITIOS {
        bigint id PK
        string codigo_unico UK
        string nombre_estacion UK
        string estado_global
        string operatividad_global
        date fecha_baja_sitio
        date fecha_ultimo_trafico
        string actualizado_por
        timestamp actualizado_en
    }

    SITIOS_AUDITORIA_LOG {
        bigint id PK
        bigint sitio_id FK
        string codigo_unico
        string usuario_id
        string nombre_usuario
        string campo_modificado
        text valor_anterior
        text valor_nuevo
        timestamp fecha_hora
    }

    UBICACIONES_SITIO {
        bigint id PK
        bigint sitio_id FK
        string direccion
        numeric latitud
        numeric longitud
        string ubigeo
    }

    TORRES_SITIO {
        bigint id PK
        bigint sitio_id FK
        string ubicacion_torre
        string clasificacion_torre
        numeric altura_torre
        numeric altura_edificio
    }

    PROPIETARIOS_SITIO {
        bigint id PK
        bigint sitio_id FK
        string componente
        string tipo_adquisicion
        string clasificacion_tercero
        string razon_social
    }
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Autorizado
    participant Web as Angular 17 SPA
    participant GW as Spring Cloud Gateway
    participant API as ms-sites-inventory
    participant Val as Domain & RBAC Validator
    participant Diff as Audit Diff Engine
    participant DB as Aurora PostgreSQL

    Gestor->>Web: Modifica atributos en modal y pulsa "GUARDAR"
    Web->>Web: Valida campos mandatorios en secciones editadas (RN-SIT-018)
    Web->>GW: PUT /api/v1/sitios/PI00901 (Bearer JWT + Payload)
    GW->>GW: Valida token JWT y scope base sites_inventory:sites:update
    GW->>API: Rutea petición autorizada
    
    API->>Val: Valida scopes granulares (edit_baja, edit_torre, edit_ubicacion)
    alt Token carece de permiso para sección modificada
        Val-->>API: Permiso insuficiente
        API-->>GW: HTTP 403 Forbidden (MSG-SIT-ERR-009)
        GW-->>Web: Error 403
        Web-->>Gestor: Muestra alerta de permisos insuficientes
    else Scopes Validados
        API->>DB: SELECT * FROM sitios WHERE codigo_unico = 'PI00901' FOR UPDATE
        DB-->>API: Entidad actual recuperada
        
        API->>API: Evalúa reactividad: si hay fecha_baja fuerza Estado Inactivo (RN-SIT-028)
        API->>Diff: Compara entidad actual vs DTO entrante
        Diff-->>API: Lista de diferencias (campo, valor_anterior, valor_nuevo)
        
        API->>DB: BEGIN TRANSACTION
        API->>DB: UPDATE sitios, ubicaciones, torres, propietarios
        API->>DB: INSERT INTO sitios_auditoria_log (audit_records)
        alt Falla en escritura de bitácora
            DB-->>API: Error en log
            API->>DB: ROLLBACK
            API-->>GW: HTTP 500 Internal Server Error (MSG-SIT-ERR-013)
            GW-->>Web: Error de auditoría
            Web-->>Gestor: Error: Guardado cancelado por falla de auditoría
        else Persistencia y Log Exitosos
            API->>DB: COMMIT
            API-->>GW: HTTP 200 OK (SitioActualizadoResponseDTO con MSG-SIT-SUC-002)
            GW-->>Web: 200 OK
            Web-->>Gestor: Despliega Modal Informativo MSG-SIT-SUC-002
            Gestor->>Web: Pulsa "Aceptar"
            Web->>Web: Cierra modal y refresca fila en grilla principal
        end
    end
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR) Técnico
- [x] Contrato OpenAPI 3.0 para `PUT /api/v1/sitios/{codigoUnico}` estructurado con DTOs camelCase.
- [x] DDL SQL de tabla `sitios_auditoria_log` definido con índices para optimización de log details.
- [x] Mecanismo de validación granular RBAC en anotaciones Spring Security y filtros de servicio especificado.
- [x] Lógica de comparación reflexiva (Diff Engine) para auditoría inmutable diseñada.
- [x] Casuística de rollback transaccional ante fallo de log formalizada.

### Definition of Done (DoD) Técnico
- [ ] Implementación de `SitioUpdateController`, `SitioUpdateService` y `AuditEntityDiffService`.
- [ ] Pruebas unitarias de validación granular RBAC con Mockito y `@WithMockUser` ($\ge 85\%$).
- [ ] Pruebas transaccionales con rollback verificado ante fallo de auditoría.
- [ ] Endpoint `GET /api/v1/sitios/{codigoUnico}/auditoria` probado con paginación en Testcontainers.
- [ ] Métricas Micrometer de actualización expuestas y verificadas en Actuator.
- [ ] Escaneo de SonarQube sin deuda técnica crítica y despliegue a Staging.
