---
id: HU-SIT-011
title: "Especificación Técnica: Edición Individual de Código Único para Asociación de Reubicación de Sitio"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-011 -- Especificación Técnica: Edición Individual de Código Único para Asociación de Reubicación de Sitio

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Ingenieros Cloud, DevOps y Arquitectos de Software.  
> **Sistema / Servicio:** `ms-sites-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de reubicación y edición de código anterior (`Edit Codigo anterior` — `RN-SIT-077`) de Sites Inventory. Resto de secciones preservadas íntegramente.

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Conexión e Infraestructura Cloud](#2-datos-de-conexión-e-infraestructura-cloud)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid)](#10-diagrama-de-secuencia-e2e-mermaid)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica define el diseño e implementación del subflujo de reubicación física de sitios dentro del microservicio `ms-sites-inventory`.

### 1.1 Responsabilidades del Microservicio
1. **Búsqueda Predictiva de Sitios Anteriores:** Exponer endpoint de búsqueda sobre el inventario de sitios activos, aplicando filtros estrictos para excluir al código receptor (`RN-SIT-073`) y a códigos ya vinculados como anteriores en reubicaciones preexistentes (`RN-SIT-074`).
2. **Persistencia Transaccional Cruzada (ACID):** Actualizar simultáneamente en una sola transacción:
   * Código Receptor: asignación de `codigo_unico_anterior = :codigoAnterior`, manteniendo estado activo y operativo.
   * Código Anterior: asignación de `codigo_unico_reubicado = :codigoReceptor`, y transición obligatoria a `estado_global = 2` (Inactivo) y `operatividad_global = 2` (Inoperativo) (`RN-SIT-075`).
3. **Manejo de Errores y Rollback Integral:** Si la actualización de cualquiera de los dos sitios falla, se ejecuta rollback completo de la transacción y se emite `MSG-SIT-ERR-067`.
4. **Auditoría y Streaming de Eventos:** Registrar bitácora inmutable en `sitios_auditoria_log` (`RN-GLO-002`) y emitir evento `SitioReubicacionAsociadaEvent` hacia Apache Kafka MSK.

---

## 2. Datos de Conexión e Infraestructura Cloud

| Componente Cloud | Recurso / Endpoint AWS | Configuración Técnica |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites-inventory.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación JWT OAuth2 con roles y scopes. |
| **Microservicio Backend** | `ms-sites-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, HikariCP max 30 conexiones, aislamiento `READ_COMMITTED`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432/sites_db`. |
| **Caché Distribuida** | Amazon ElastiCache Redis 7.1 | `redis-sitios-reubicacion-prod.cache.amazonaws.com:6379`, TTL 180s para búsqueda predictiva. |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | `msk-sitios-prod.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.uniquecodes.eventos.v1`. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`AUTOREF-ERROR`** | Código anterior coincide con el código receptor | Rechazo HTTP 400 Bad Request | Validación `@AssertTrue` en DTO; emite `MSG-SIT-ERR-065`. |
| **`COLLISION-ERROR`** | Código anterior ya fue asociado previamente | Rechazo HTTP 409 Conflict | Constraint UNIQUE en base de datos; aborta con `MSG-SIT-ERR-066`. |
| **`CASCADE-FAILURE`** | Error al inactivar el código anterior | Rollback total de transacción | `@Transactional(rollbackFor = Exception.class)` y reporte con `MSG-SIT-ERR-067`. |
| **`RBAC-DENIED`** | Usuario carece de `sites:uniquecodes:edit-anterior` | Rechazo HTTP 403 Forbidden | Filtro Spring Security intercepta el JWT y retorna `MSG-SIT-ERR-009`. |
| **`KAFKA-DOWN`** | Indisponibilidad de brokers de MSK | Fallo en publicación de evento | Patrón Transactional Outbox; scheduler reintenta publicación asíncrona. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Búsqueda Predictiva de Sitios Anteriores Disponibles
1. El frontend envía `GET /api/v1/sitios/{codigoReceptor}/reubicacion/candidatos-anteriores?q=uc002`.
2. Spring Security verifica el scope `sites:uniquecodes:edit-anterior` (`RN-SIT-077`).
3. El servicio ejecuta consulta sobre `sitios`:
   ```sql
   SELECT codigo_unico, nombre_estacion, estado_global, operatividad_global 
   FROM sitios 
   WHERE codigo_unico != :codigoReceptor 
     AND codigo_unico_reubicado IS NULL 
     AND (UPPER(codigo_unico) LIKE UPPER(:query) OR UPPER(nombre_estacion) LIKE UPPER(:query))
   ORDER BY codigo_unico ASC
   LIMIT 15;
   ```
4. Responde con la lista de candidatos disponibles ($< 60\text{ ms}$).

### 4.2 Guardado Transaccional de la Reubicación (Receptor y Anterior)
1. El usuario pulsa "GUARDAR", confirma el diálogo modal `MSG-SIT-CNF-004` y el cliente envía `PUT /api/v1/sitios/{codigoReceptor}/reubicacion`.
2. El controlador valida el cuerpo con Spring Validator (`@Valid`).
3. El servicio inicia transacción `@Transactional`:
   * **Bloqueo Pesimista Ordenado:** Ejecuta `SELECT FOR UPDATE` ordenado alfabéticamente sobre ambos códigos para prevenir deadlocks en concurrencia:
     ```sql
     SELECT codigo_unico FROM sitios 
     WHERE codigo_unico IN (:codigoReceptor, :codigoAnterior) 
     ORDER BY codigo_unico ASC FOR UPDATE;
     ```
   * **Validación de Integridad:** Confirma que `:codigoAnterior` no haya sido reubicado por otra transacción paralela (`codigo_unico_reubicado IS NULL`).
   * **Actualización del Receptor:**
     ```sql
     UPDATE sitios 
     SET codigo_unico_anterior = :codigoAnterior, 
         fecha_modificacion = CURRENT_TIMESTAMP, 
         usuario_modificacion = :usuarioId
     WHERE codigo_unico = :codigoReceptor;
     ```
   * **Actualización en Cascada del Anterior:**
     ```sql
     UPDATE sitios 
     SET codigo_unico_reubicado = :codigoReceptor, 
         estado_global = 2, -- INACTIVO
         operatividad_global = 2, -- INOPERATIVO
         fecha_modificacion = CURRENT_TIMESTAMP, 
         usuario_modificacion = :usuarioId
     WHERE codigo_unico = :codigoAnterior;
     ```
   * **Auditoría Inmutable:** Inserta 2 registros en `sitios_auditoria_log` reflejando la referencia cruzada y los cambios de estado (`RN-GLO-002`).
   * **Outbox Event:** Inserta registro en la tabla outbox para emitir `SitioReubicacionAsociadaEvent` a Kafka.
4. Responde HTTP 200 OK con mensaje `MSG-SIT-SUC-005`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/sitios/{codigoReceptor}/reubicacion/candidatos-anteriores`
* **Descripción:** Búsqueda predictiva de sitios aptos para ser asociados como anteriores.
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: UUID`.
* **Path Variables:** `codigoReceptor` (String, 6-10 caracteres).
* **Query Params:** `q` (String, obligatorio, min 2 chars), `limit` (Integer, opcional, default: 15).

### 5.2 `PUT /api/v1/sitios/{codigoReceptor}/reubicacion`
* **Descripción:** Asociación atómica de reubicación y transición en cascada del anterior.
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.
* **Path Variables:** `codigoReceptor` (String, código vigente que absorbe la reubicación).
* **Request Body:**

| Campo JSON | Tipo | ¿Obligatorio? | Validaciones / Reglas |
| :--- | :--- | :---: | :--- |
| `reubicacionActiva` | Boolean | Sí | Debe ser `true` para formalizar la asociación (`RN-SIT-072`). |
| `codigoAnterior` | String | Sí | Código único del sitio sustituido. Longitud 4-10. No puede ser igual al receptor (`RN-SIT-073`). |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Estructura / DTO Retornado | Descripción |
| :--- | :---: | :--- | :--- |
| `GET .../candidatos-anteriores` | `200 OK` | `List<SitioCandidatoAnteriorDto>` | Lista de sitios coincidentes con `codigoUnico`, `nombreEstacion`, `estadoGlobal`. |
| `PUT .../reubicacion` | `200 OK` | `RespuestaReubicacionDto` | Confirmación con `codigoReceptor`, `codigoAnterior`, `estadoAnteriorActualizado`, `mensaje`. |
| `PUT .../reubicacion` | `400 Bad Request` | `ApiErrorResponse` | Autorreferencia o campo vacío (`MSG-SIT-ERR-064`, `MSG-SIT-ERR-065`). |
| `PUT .../reubicacion` | `409 Conflict` | `ApiErrorResponse` | Colisión con reubicación previa del código anterior (`MSG-SIT-ERR-066`). |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Solicitud de Asociación de Reubicación (PUT Request)
```json
{
  "reubicacionActiva": true,
  "codigoAnterior": "UC00253"
}
```

### 7.2 Respuesta Exitosa de Asociación (PUT 200 OK)
```json
{
  "codigoEstado": "OK_REUBICACION_ASOCIADA",
  "codigoReceptor": "UC00254",
  "codigoAnterior": "UC00253",
  "nuevoEstadoAnterior": {
    "estadoGlobal": 2,
    "descripcionEstadoGlobal": "INACTIVO",
    "operatividadGlobal": 2,
    "descripcionOperatividadGlobal": "INOPERATIVO"
  },
  "mensaje": "El código único UC00254 ha sido actualizado correctamente y se ha registrado la reubicación del sitio UC00253.",
  "timestamp": "2026-10-02T15:40:00Z"
}
```

### 7.3 Respuesta de Candidatos Disponibles (GET 200 OK)
```json
[
  {
    "codigoUnico": "UC00253",
    "nombreEstacion": "LIMA CENTRO SUR",
    "estadoGlobal": 1,
    "operatividadGlobal": 1,
    "departamento": "LIMA"
  }
]
```

### 7.4 Respuesta de Error por Autorreferencia Circular (400 Bad Request)
```json
{
  "timestamp": "2026-10-02T15:40:05Z",
  "status": 400,
  "error": "Bad Request",
  "code": "MSG-SIT-ERR-065",
  "message": "El código único anterior seleccionado no puede ser igual al código único en edición.",
  "path": "/api/v1/sitios/UC00254/reubicacion"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka)

### 8.1 Publicación de Eventos en Amazon MSK
* **Tópico:** `telecom.sites.uniquecodes.eventos.v1`
* **Tipo de Evento:** `SitioReubicacionAsociadaEvent`
* **Clave del Mensaje (Partition Key):** `codigoReceptor`
* **Configuración del Productor:** `acks = all`, `retries = 5`, `compression.type = zstd`.

```json
{
  "eventId": "evt-55a4b3c2-d1e0-9876-5432-10fedcba9876",
  "eventType": "SitioReubicacionAsociadaEvent",
  "version": "1.0",
  "timestamp": "2026-10-02T15:40:00Z",
  "codigoReceptor": "UC00254",
  "codigoAnterior": "UC00253",
  "datosReceptor": {
    "estadoGlobal": 1,
    "operatividadGlobal": 1
  },
  "datosAnterior": {
    "estadoGlobal": 2,
    "operatividadGlobal": 2,
    "trazabilidadReubicacion": "Codigo único reubicado en: UC00254"
  },
  "usuarioId": "usr_calvarado",
  "origen": "EDICION_INDIVIDUAL_REUBICACION"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (Aurora PostgreSQL 16)
```sql
-- 1. Incorporación de Columnas de Reubicación en Tabla Sitios (si no existen)
ALTER TABLE sitios 
ADD COLUMN IF NOT EXISTS codigo_unico_anterior VARCHAR(10) REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
ADD COLUMN IF NOT EXISTS codigo_unico_reubicado VARCHAR(10) REFERENCES sitios(codigo_unico) ON DELETE RESTRICT;

-- 2. Restricción de Unicidad Anti-Colisión (RN-SIT-074)
-- Un sitio anterior solo puede ser reubicado hacia un único receptor en el inventario
CREATE UNIQUE INDEX IF NOT EXISTS uq_sitios_codigo_anterior 
ON sitios (codigo_unico_anterior) 
WHERE codigo_unico_anterior IS NOT NULL;

-- 3. Restricción CHECK Anti-Autorreferencia Circular (RN-SIT-073)
ALTER TABLE sitios 
ADD CONSTRAINT chk_sitios_no_autoreubicacion 
CHECK (codigo_unico != codigo_unico_anterior);

-- 4. Índices para Búsqueda y Navegación Cruzada
CREATE INDEX IF NOT EXISTS idx_sitios_reubicado ON sitios (codigo_unico_reubicado) WHERE codigo_unico_reubicado IS NOT NULL;
```

### 9.2 Diagrama Entidad-Relación (Mermaid ERD)
```mermaid
erDiagram
    SITIOS ||--o| SITIOS : "reemplaza a (codigo_unico_anterior)"
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "genera traza"

    SITIOS {
        varchar(10) codigo_unico PK
        varchar(150) nombre_estacion
        integer estado_global
        integer operatividad_global
        varchar(10) codigo_unico_anterior FK
        varchar(10) codigo_unico_reubicado FK
        timestamp fecha_modificacion
        varchar(50) usuario_modificacion
    }

    SITIOS_AUDITORIA_LOG {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) usuario_id
        varchar(50) accion
        text valor_anterior
        text valor_nuevo
        timestamp fecha_creacion
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Despliegue Móvil
    participant UI as Angular 17 Frontend
    participant GW as Spring Cloud Gateway
    participant Auth as Security Filter (JWT / RBAC)
    participant Service as ms-sites-inventory
    participant DB as Aurora PostgreSQL 16
    participant Kafka as Amazon MSK

    Note over Gestor,UI: 1. Activación y Búsqueda Predictiva
    Gestor->>UI: Enciende switch Reubicación (ON) y tipea "uc00253"
    UI->>GW: GET /sitios/UC00254/reubicacion/candidatos-anteriores?q=uc00253
    GW->>Auth: Valida Token y scope sites:uniquecodes:edit-anterior
    Auth-->>GW: Autorizado
    GW->>Service: Consulta candidatos
    Service->>DB: SELECT sitios WHERE codigo != 'UC00254' AND reubicado IS NULL
    DB-->>Service: Retorna UC00253
    Service-->>UI: 200 OK [ { codigoUnico: "UC00253", ... } ]
    UI-->>Gestor: Despliega sugerencias y usuario selecciona UC00253

    Note over Gestor,UI: 2. Advertencia y Confirmación Modal
    Gestor->>UI: Clic en "GUARDAR"
    UI->>UI: Dispara modal MSG-SIT-CNF-004 (Impacto en cascada)
    Gestor->>UI: Clic en "Confirmar"

    Note over UI,DB: 3. Transacción ACID y Cascada
    UI->>GW: PUT /sitios/UC00254/reubicacion { reubicacionActiva: true, codigoAnterior: "UC00253" }
    GW->>Service: Procesa reubicación
    Service->>DB: Inicia Transacción ACID (READ_COMMITTED)
    Service->>DB: UPDATE sitios SET codigo_unico_anterior='UC00253' WHERE codigo_unico='UC00254'
    Service->>DB: UPDATE sitios SET codigo_unico_reubicado='UC00254', estado_global=2, operatividad_global=2 WHERE codigo_unico='UC00253'
    Service->>DB: Inserta bitácoras en sitios_auditoria_log (RN-GLO-002)
    Service->>DB: Inserta outbox event
    Service->>DB: COMMIT Transaccional
    Service->>Kafka: Emite SitioReubicacionAsociadaEvent
    Service-->>UI: 200 OK con MSG-SIT-SUC-005
    UI-->>Gestor: Emite Toast de éxito, cierra modal y refresca grilla con UC00253 en Inactivo
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

| Quality Gate | Criterio de Aceptación | Estado |
| :--- | :--- | :---: |
| **DoR Técnico** | Contratos OpenAPI 3.0 para búsqueda y asociación de reubicación aprobados. | ✅ Cumplido |
| **DoR Técnico** | DDL con restricción UNIQUE parcial `uq_sitios_codigo_anterior` y CHECK anti-autorreferencia. | ✅ Cumplido |
| **DoR Técnico** | Control de acceso RBAC con permisos `sites:uniquecodes:edit-anterior` y `write`. | ✅ Cumplido |
| **DoD Técnico** | Cobertura de pruebas unitarias $> 85\%$ en servicios transaccionales. | ⬜ En proceso |
| **DoD Técnico** | Pruebas de integración con Testcontainers verificando rollback integral ante fallas en cascada. | ⬜ En proceso |
| **DoD Técnico** | Evento Kafka `SitioReubicacionAsociadaEvent` validado contra Schema Registry corporativo. | ⬜ En proceso |
| **DoD Técnico** | SonarQube Quality Gate en estado PASSED (0 vulnerabilidades críticas/bloqueantes). | ⬜ En proceso |
