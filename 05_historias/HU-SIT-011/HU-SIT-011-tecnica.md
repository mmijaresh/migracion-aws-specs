---
id: HU-SIT-011-tecnica
title: Especificación Técnica -- Edición Individual de Código Único para Asociación de Reubicación de Sitio
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-072
  - RN-SIT-073
  - RN-SIT-074
  - RN-SIT-075
  - RN-SIT-076
  - RN-SIT-077
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-011 -- Especificación Técnica
## Edición Individual de Código Único para Asociación de Reubicación de Sitio

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la gestión atómica de reubicaciones individuales en el microservicio `ms-sites-inventory`.
El servicio expone endpoints para la búsqueda predictiva de candidatos elegibles (con exclusión de autorreferencia y reubicaciones previas), orquesta la transacción relacional que enlaza el sitio receptor y conmuta el sitio anterior a inactivo e inoperativo, y emite eventos de sincronización a Kafka MSK.

```
            [ Angular 17+ Client (Modal Edición) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── ReubicacionController
              ├── CandidatosReubicacionQueryService
              ├── ReubicacionAtomicValidator
              └── ReubicacionTransactionalService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora ]  [ Kafka MSK Topic ]
         - sitio_codigo_unico    hublean.sites-inventory.
         - sitio_auditoria_log   sitio-reubicado.v1
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/sitios/{idSitio}/reubicar` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scope Requerido** | `SCOPE_sites-inventory:sitio:reubicar` | RBAC para `ROLE_DESPLIEGUE_MOVIL_GESTOR` y `ROLE_REUBICADOR` |
| **Topic Kafka** | `hublean.sites-inventory.sitio-reubicado.v1` | Particionado por `codigoUnicoReceptor`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Rollback total de la reubicación. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de reubicación. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{ReubicacionController}: code--> 200:message->MSG-SIT-SUC-001: El código unico se ha actualizado correctamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece de permisos de reubicación de códigos únicos.`
4. `{ReubicacionAtomicValidator}: code--> 422:message->MSG-SIT-ERR-024: Autorreferencia circular no permitida.`
5. `{ReubicacionAtomicValidator}: code--> 409:message->MSG-SIT-ERR-066: El código seleccionado ya está vinculado a otra reubicación.`
6. `{ReubicacionTransactionalService}: code--> 500:message->MSG-SIT-ERR-067: Error transaccional al actualizar el código anterior.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint 1: Búsqueda Predictiva de Códigos Anteriores Candidatos
* **Ruta:** `GET /api/v1/sites-inventory/sitios/{idSitio}/candidatos-reubicacion?query={q}`
* **Consumes:** `N/A`
* **Produces:** `application/json`

### Endpoint 2: Ejecutar Reubicación de Sitio
* **Ruta:** `POST /api/v1/sites-inventory/sitios/{idSitioReceptor}/reubicar`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Formalizar Reubicación)
```json
{
  "idSitioAnterior": 10451,
  "codigoUnicoAnterior": "UC00253"
}
```

### 6.2 Response 200 OK (Reubicación Atómica Exitosa)
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idSitioReceptor": 10452,
  "codigoUnicoReceptor": "UC00254",
  "idSitioAnterior": 10451,
  "codigoUnicoAnterior": "UC00253",
  "estadoSitioAnterior": {
    "estadoGlobal": "INACTIVO",
    "operatividadGlobal": "INOPERATIVO",
    "aviso": "Codigo único reubicado en: UC00254"
  }
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos** | Tabla `sitio_codigo_unico` (Receptor y Anterior) | Modificación atómica `@Transactional(isolation = READ_COMMITTED)`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_auditoria_log` | Registro histórico con canal `"REUBICACION_INDIVIDUAL"`. | Inmediata |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-reubicado.v1` | Notificación del traslado de infraestructura a sistemas de red. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (Columnas de Reubicación)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

-- Modificaciones a la tabla de Códigos Únicos para reubicaciones cruzadas
ALTER TABLE sites_inventory.sitio_codigo_unico 
    ADD COLUMN IF NOT EXISTS codigo_unico_anterior VARCHAR(30) NULL,
    ADD COLUMN IF NOT EXISTS codigo_unico_reubicado VARCHAR(30) NULL;

CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_codigo_anterior_unique 
    ON sites_inventory.sitio_codigo_unico(codigo_unico_anterior) 
    WHERE codigo_unico_anterior IS NOT NULL;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Reubicación (Frontend)
    participant API as ReubicacionController
    participant Val as ReubicacionAtomicValidator
    participant Svc as ReubicacionTransactionalService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: GET /candidatos-reubicacion?query=UC00253
    API->>DB: SELECT id, codigo FROM sitio_codigo_unico WHERE codigo ILIKE '%UC00253%' AND id != 10452 AND codigo_unico_reubicado IS NULL
    DB-->>API: Lista Candidatos [UC00253]
    API-->>Gestor: 200 OK (Candidatos)

    Gestor->>API: POST /sitios/10452/reubicar {idSitioAnterior: 10451, codigo: 'UC00253'}
    API->>Val: validarIntegridad(10452, 10451)
    Val-->>API: Validación Exitosa

    API->>Svc: ejecutarReubicacionAtómica(10452, 10451)
    rect rgb(245, 243, 255)
        Note over Svc,DB: Transacción Atómica Relacional
        Svc->>DB: UPDATE sitio_codigo_unico SET codigo_unico_anterior = 'UC00253' WHERE id_sitio = 10452
        Svc->>DB: UPDATE sitio_codigo_unico SET codigo_unico_reubicado = 'UC00254', estado_global = 'INACTIVO', operatividad_global = 'INOPERATIVO' WHERE id_sitio = 10451
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'REUBICACION_INDIVIDUAL')
    end

    Svc->>MSK: Publish Event (SITIO_REUBICADO)
    Svc-->>API: DTO Resultado (200 OK, MSG-SIT-SUC-001)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Aislamiento Transaccional y Atomicidad:**
   - La operación exige `@Transactional(propagation = Propagation.REQUIRED, rollbackFor = Exception.class)` para asegurar que ambos sitios se sincronicen de manera atómica sin estados intermedios.
2. **CoE Seguridad y DevSecOps:**
   - Validación cruzada de que el sitio receptor se encuentre en estado `ACTIVO` antes de proceder a la absorción del anterior.
3. **CoE Rendimiento:**
   - Índice parcial único sobre `codigo_unico_anterior` para prevenir que un mismo código sea vinculado simultáneamente por múltiples receptores.

---

## 11. Quality Gates Técnicos

* [x] Restricción DDL que impide duplicidad de reubicaciones anteriores.
* [x] Validación de no-autorreferencia en capa de negocio y base de datos.
* [x] Cascada atómica de inactividad/inoperatividad sobre el sitio origen.
* [x] Notificación de evento estructurado a Kafka MSK.
