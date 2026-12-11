---
id: HU-SIT-010
title: "Especificación Técnica: Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-010 -- Especificación Técnica: Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Ingenieros Cloud, DevOps y Arquitectos de Software.  
> **Sistema / Servicio:** `ms-sites-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de edición de códigos únicos similares (`sites:uniquecodes:edit-similar`) de Sites Inventory. Resto de secciones preservadas íntegramente.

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

Esta especificación técnica define la arquitectura e implementación en el microservicio `ms-sites-inventory` para la gestión transaccional de agrupaciones de códigos únicos similares (clusters homónimos). 

### 1.1 Responsabilidades del Componente
1. **Autocompletado Predictivo:** Exponer un endpoint de búsqueda rápida de códigos disponibles, aplicando exclusión automática del código en edición (`RN-SIT-063`) y de aquellos ya vinculados a otros clusters (`RN-SIT-064`).
2. **Persistencia Atómica del Cluster:** Crear o actualizar la estructura del grupo relacional (`sitio_similares_grupo` y `sitio_similares_miembros`), designando al nodo rector con `es_principal = true` (`RN-SIT-065`).
3. **Cascada de Inactividad e Inoperatividad:** Si el código en edición es designado principal, actualizar de forma síncrona dentro de la misma transacción ACID a todos los miembros secundarios a `estado_global = 2` (Inactivo) y `operatividad_global = 2` (Inoperativo) (`RN-SIT-066`).
4. **Desvinculación Atómica (Poka-Yoke):** Permitir la eliminación de un código de su cluster asegurando consistencia de jefatura si el código desvinculado era el principal (`RN-SIT-083`).
5. **Auditoría y Streaming de Eventos:** Registrar bitácora inmutable en `sitios_auditoria_log` (`RN-GLO-002`) y publicar evento `ClusterSimilaresActualizadoEvent` hacia Apache Kafka MSK.

---

## 2. Datos de Conexión e Infraestructura Cloud

| Componente Cloud | Identificador / Recurso AWS | Parámetros Técnicos de Conexión |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites-inventory.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación JWT OAuth2 con Cognito/Auth0. |
| **Microservicio Backend** | `ms-sites-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, HikariCP max 30 conexiones, autoscaling 2-10 tareas. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432/sites_db`, `READ_COMMITTED`. |
| **Caché Distribuida** | Amazon ElastiCache Redis 7.1 | `redis-sitios-similares-prod.cache.amazonaws.com:6379`, TTL 300s para búsqueda predictiva. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | `msk-sitios-prod.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.uniquecodes.eventos.v1`. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Escenario / Causa Raíz | Impacto Operativo | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`AUTOREF-REJECTED`** | Payload incluye el mismo código en edición | Intento de circularidad | Validación en capa DTO con Spring Validator anotado; retorna HTTP 400 y `MSG-SIT-ERR-062`. |
| **`CLUSTER-COLLISION`** | Código seleccionado ya pertenece a otro cluster | Conflicto de pertenencia | Consulta existencial con índice único; aborta con HTTP 409 Conflict y `MSG-SIT-ERR-061`. |
| **`CASCADE-FAIL`** | Falla de concurrencia al actualizar secundarios | Inconsistencia de estado | `@Transactional(rollbackFor = Exception.class)` revierte todo el lote atómicamente. |
| **`DB-DEADLOCK`** | Concurrencia entre edición individual y masiva | Bloqueo pesimista | Ordenamiento determinístico de bloqueos por `codigo_unico ASC` en queries de actualización. |
| **`KAFKA-OUTAGE`** | Cluster MSK no disponible al emitir evento | Retraso en sincronización OSS | Patrón Transactional Outbox en PostgreSQL; un scheduler reintenta con backoff exponencial. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Búsqueda Predictiva de Códigos Disponibles
1. El frontend envía `GET /api/v1/sitios/{codigoUnico}/similares/disponibles?q=LI07`.
2. El servicio valida que `{codigoUnico}` exista en el inventario.
3. Ejecuta una consulta optimizada indexada sobre `sitios`:
   * Excluye a `{codigoUnico}` (`RN-SIT-063`).
   * Excluye aquellos códigos que ya posean un registro activo en `sitio_similares_miembros` (`RN-SIT-064`).
   * Limita el resultado a 20 registros para optimizar latencia ($< 50\text{ ms}$).

### 4.2 Guardado Transaccional de Cluster (Vinculación y Cascada)
1. El frontend envía `PUT /api/v1/sitios/{codigoUnico}/similares` con el payload de agrupación.
2. Spring Security valida el claim `authorities` del JWT exigiendo `sites:uniquecodes:edit-similar` (`RN-SIT-070`).
3. El servicio inicia transacción `@Transactional`:
   * **Verificación de Colisiones:** Valida nuevamente que ninguno de los códigos a vincular haya sido agrupado en una transacción paralela concurrente.
   * **Gestión de Cluster:** Si `{codigoUnico}` no tiene grupo, inserta un nuevo registro en `sitio_similares_grupo`; si ya tenía, reutiliza `id_grupo`.
   * **Sincronización de Miembros:** Limpia membresías previas del grupo e inserta la nueva tupla con la bandera `es_principal` correspondiente (`RN-SIT-065`).
   * **Cascada de Inactividad:** Si `esPrincipal = true`, ejecuta:
     ```sql
     UPDATE sitios 
     SET estado_global = 2, operatividad_global = 2, fecha_modificacion = CURRENT_TIMESTAMP
     WHERE codigo_unico IN (:codigosSecundarios);
     ```
   * **Auditoría:** Registra las modificaciones en `sitios_auditoria_log` (`RN-GLO-002`).
   * **Outbox Event:** Inserta registro de evento para publicación en Kafka.
4. Responde HTTP 200 OK con mensaje de éxito `MSG-SIT-SUC-001` o `MSG-SIT-SUC-004`.

### 4.3 Desvinculación Explícita de Código de un Cluster (RN-SIT-083)
1. El frontend intercepta la acción de apagar el switch en el cliente y muestra el diálogo modal `MSG-SIT-CNF-005`.
2. Al confirmar y presionar "GUARDAR", envía `DELETE /api/v1/sitios/{codigoUnico}/similares`.
3. El servicio elimina la fila de `sitio_similares_miembros` para dicho código.
4. Si el código desvinculado era el principal (`es_principal = true`), el grupo permanece sin principal hasta que un gestor designe uno nuevo o se disuelva si queda solo 1 miembro.
5. Se audita la desvinculación y se emite evento de sincronización.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/sitios/{codigoUnico}/similares/disponibles`
* **Descripción:** Búsqueda predictiva con exclusión de autorreferencia y clusters previos.
* **Headers:** `Authorization: Bearer <JWT>`, `X-Correlation-Id: UUID`.
* **Path Variables:** `codigoUnico` (String, 6-10 chars, regex: `^[A-Z0-9_-]{4,10}$`).
* **Query Params:** `q` (String, obligatorio, min 2 chars, término de búsqueda), `limit` (Integer, opcional, default: 20).

### 5.2 `PUT /api/v1/sitios/{codigoUnico}/similares`
* **Descripción:** Persistencia transaccional de cluster, designación de nodo principal y cascada de secundarios.
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.
* **Path Variables:** `codigoUnico` (String, código base en edición).
* **Request Body:**

| Campo JSON | Tipo | ¿Obligatorio? | Validaciones / Reglas |
| :--- | :--- | :---: | :--- |
| `esPrincipal` | Boolean | Sí | Define si el código en edición es el nodo rector (`RN-SIT-065`). |
| `codigosSimilares` | List&lt;String&gt; | Sí | Lista de códigos asociados. Min 1 elemento (`RN-SIT-071`). No puede incluir al código en edición (`RN-SIT-063`). |

### 5.3 `DELETE /api/v1/sitios/{codigoUnico}/similares`
* **Descripción:** Desvinculación atómica del código respecto al cluster asociado (`RN-SIT-083`).
* **Headers:** `Authorization: Bearer <JWT>`.
* **Path Variables:** `codigoUnico` (String, código a desvincular).

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Estructura / DTO Retornado | Descripción |
| :--- | :---: | :--- | :--- |
| `GET .../disponibles` | `200 OK` | `List<SitioSimilarSugerenciaDto>` | Lista de sugerencias con `codigoUnico`, `nombreEstacion`, `estadoGlobal`, `operatividadGlobal`. |
| `PUT .../similares` | `200 OK` | `RespuestaVinculacionSimilaresDto` | Confirmación con `idGrupo`, `codigoPrincipal`, `totalSecundariosInactivados`, `mensaje`. |
| `PUT .../similares` | `400 Bad Request` | `ApiErrorResponse` | Errores de validación sintáctica (`MSG-SIT-ERR-062`, `MSG-SIT-ERR-063`). |
| `PUT .../similares` | `409 Conflict` | `ApiErrorResponse` | Colisión con cluster preexistente (`MSG-SIT-ERR-061`). |
| `DELETE .../similares` | `200 OK` | `RespuestaBaseDto` | Confirmación con mensaje `MSG-SIT-SUC-001`. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Solicitud de Guardado de Cluster (PUT Request)
```json
{
  "esPrincipal": true,
  "codigosSimilares": [
    "LI07399"
  ]
}
```

### 7.2 Respuesta Exitosa de Guardado (PUT 200 OK)
```json
{
  "codigoEstado": "OK_SIMILARES_GUARDADOS",
  "idGrupo": "grp-9a8b7c6d-5432-10fe-dcba-0123456789ab",
  "codigoPrincipal": "LI07400",
  "codigosSecundariosInactivados": [
    "LI07399"
  ],
  "mensaje": "El código unico se ha actualizado correctamente.",
  "timestamp": "2026-10-02T15:30:00Z"
}
```

### 7.3 Respuesta de Sugerencias Disponibles (GET 200 OK)
```json
[
  {
    "codigoUnico": "LI07399",
    "nombreEstacion": "SAN ISIDRO CENTRO II",
    "estadoGlobal": 1,
    "operatividadGlobal": 1,
    "tipoEstacion": "TORRE AUTOSOPORTADA"
  },
  {
    "codigoUnico": "LI07401",
    "nombreEstacion": "SAN ISIDRO CENTRO III",
    "estadoGlobal": 1,
    "operatividadGlobal": 1,
    "tipoEstacion": "MICROCELDA"
  }
]
```

### 7.4 Respuesta de Error por Colisión de Cluster (409 Conflict)
```json
{
  "timestamp": "2026-10-02T15:30:05Z",
  "status": 409,
  "error": "Conflict",
  "code": "MSG-SIT-ERR-061",
  "message": "El código único LI00010 ya pertenece a otro grupo de códigos similares y no puede ser seleccionado.",
  "path": "/api/v1/sitios/LI07400/similares"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka)

### 8.1 Publicación de Eventos en Amazon MSK
* **Tópico:** `telecom.sites.uniquecodes.eventos.v1`
* **Tipo de Evento:** `ClusterSimilaresActualizadoEvent`
* **Clave del Mensaje (Partition Key):** `codigoPrincipal` (garantiza orden determinístico por cluster).
* **Garantía de Entrega:** `acks = all`, idempotencia activada (`enable.idempotence = true`).

```json
{
  "eventId": "evt-77f6e5d4-c3b2-a109-8765-43210fedcba9",
  "eventType": "ClusterSimilaresActualizadoEvent",
  "version": "1.0",
  "timestamp": "2026-10-02T15:30:00Z",
  "idGrupo": "grp-9a8b7c6d-5432-10fe-dcba-0123456789ab",
  "codigoPrincipal": "LI07400",
  "miembros": [
    {
      "codigoUnico": "LI07400",
      "esPrincipal": true,
      "estadoGlobal": 1,
      "operatividadGlobal": 1
    },
    {
      "codigoUnico": "LI07399",
      "esPrincipal": false,
      "estadoGlobal": 2,
      "operatividadGlobal": 2
    }
  ],
  "usuarioId": "usr_calvarado",
  "origen": "EDICION_INDIVIDUAL_SIMILARES"
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (Aurora PostgreSQL 16)
```sql
-- 1. Tabla Maestra de Clusters de Similares
CREATE TABLE IF NOT EXISTS sitio_similares_grupo (
    id_grupo UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    descripcion VARCHAR(200),
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_creacion VARCHAR(50) NOT NULL
);

-- 2. Tabla de Membresía del Cluster (Relación M:N normalizada)
CREATE TABLE IF NOT EXISTS sitio_similares_miembros (
    id BIGSERIAL PRIMARY KEY,
    id_grupo UUID NOT NULL REFERENCES sitio_similares_grupo(id_grupo) ON DELETE CASCADE,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    es_principal BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_vinculacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_vinculacion VARCHAR(50) NOT NULL,
    CONSTRAINT uq_similares_codigo UNIQUE (codigo_unico) -- Garantiza RN-SIT-064 (un código en un único cluster)
);

-- 3. Índices de Búsqueda y Cobertura
CREATE INDEX IF NOT EXISTS idx_similares_grupo ON sitio_similares_miembros (id_grupo);
CREATE INDEX IF NOT EXISTS idx_similares_principal ON sitio_similares_miembros (id_grupo, es_principal) WHERE es_principal = TRUE;

-- 4. Restricción Parcial: Solo un código principal por grupo (RN-SIT-065)
CREATE UNIQUE INDEX IF NOT EXISTS uq_similares_un_solo_principal 
ON sitio_similares_miembros (id_grupo) 
WHERE es_principal = TRUE;
```

### 9.2 Diagrama Entidad-Relación (Mermaid ERD)
```mermaid
erDiagram
    SITIOS ||--o| SITIO_SIMILARES_MIEMBROS : "pertenece a"
    SITIO_SIMILARES_GRUPO ||--o{ SITIO_SIMILARES_MIEMBROS : "agrupa a"
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "genera traza"

    SITIOS {
        varchar(10) codigo_unico PK
        varchar(150) nombre_estacion
        integer estado_global
        integer operatividad_global
        date fecha_baja_sitio
    }

    SITIO_SIMILARES_GRUPO {
        uuid id_grupo PK
        varchar(200) descripcion
        timestamp fecha_creacion
        varchar(50) usuario_creacion
    }

    SITIO_SIMILARES_MIEMBROS {
        bigserial id PK
        uuid id_grupo FK
        varchar(10) codigo_unico FK,UK
        boolean es_principal
        timestamp fecha_vinculacion
        varchar(50) usuario_vinculacion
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

    Note over Gestor,UI: 1. Búsqueda de Códigos Similares
    Gestor->>UI: Escribe "LI07" en selector múltiple
    UI->>GW: GET /sitios/LI07400/similares/disponibles?q=LI07
    GW->>Auth: Valida Token y scope sites:uniquecodes:edit-similar
    Auth-->>GW: Autorizado
    GW->>Service: Consulta sugerencias
    Service->>DB: SELECT sitios WHERE codigo != 'LI07400' AND NOT IN (miembros)
    DB-->>Service: Retorna LI07399
    Service-->>UI: 200 OK [ { codigoUnico: "LI07399", ... } ]
    UI-->>Gestor: Muestra sugerencia y agrega chip "LI07399"

    Note over Gestor,UI: 2. Confirmación Previa a Guardar
    Gestor->>UI: Activa switch Principal (ON) y pulsa "GUARDAR"
    UI->>UI: Dispara modal MSG-SIT-CNF-003 (Advertencia cascada)
    Gestor->>UI: Pulsa "Aceptar"

    Note over UI,DB: 3. Persistencia Transaccional y Cascada
    UI->>GW: PUT /sitios/LI07400/similares { esPrincipal: true, codigosSimilares: ["LI07399"] }
    GW->>Service: Ejecuta vinculación transaccional
    Service->>DB: Inicia Transacción ACID
    Service->>DB: Inserta/Actualiza sitio_similares_grupo y sitio_similares_miembros
    Service->>DB: UPDATE sitios SET estado_global=2, operatividad_global=2 WHERE codigo_unico='LI07399'
    Service->>DB: Inserta bitácora en sitios_auditoria_log (RN-GLO-002)
    Service->>DB: Inserta evento outbox
    Service->>DB: COMMIT Transaccional
    Service->>Kafka: Emite ClusterSimilaresActualizadoEvent
    Service-->>UI: 200 OK con MSG-SIT-SUC-001
    UI-->>Gestor: Cierra modal, emite Toast de éxito y actualiza badges en grilla
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

| Quality Gate | Criterio de Aceptación | Estado |
| :--- | :--- | :---: |
| **DoR Técnico** | Contratos OpenAPI 3.0 validados y revisados con gobierno de APIs. | ✅ Cumplido |
| **DoR Técnico** | Script DDL de PostgreSQL con constraints de unicidad y FK revisado. | ✅ Cumplido |
| **DoR Técnico** | Reglas anti-autorreferencia y colisión validadas en lógica de negocio. | ✅ Cumplido |
| **DoD Técnico** | Cobertura de pruebas unitarias $> 85\%$ en servicios y controladores. | ⬜ En proceso |
| **DoD Técnico** | Pruebas de integración con Testcontainers verificando rollback en cascada. | ⬜ En proceso |
| **DoD Técnico** | Validación de contrato de eventos en Schema Registry de Kafka. | ⬜ En proceso |
| **DoD Técnico** | SonarQube Quality Gate en estado PASSED (0 vulnerabilidades críticas). | ⬜ En proceso |
