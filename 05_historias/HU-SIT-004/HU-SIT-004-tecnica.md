---
id: HU-SIT-004-tecnica
title: Especificación Técnica -- Edición y Actualización de Atributos de Código Único
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2 (con PostGIS)
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-004 -- Especificación Técnica
## Edición y Actualización de Atributos de Código Único

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la modificación atómica, validación de integridad referencial e inmutabilidad condicional de atributos de Códigos Únicos de Sitio existentes en el microservicio `ms-sites-inventory`.
El servicio expone endpoints REST bajo OpenAPI 3.0, gestiona permisos granulares por sección/rol, valida el bloqueo de edición de nombre ante obras activas, audita cada modificación en una bitácora histórica y emite eventos de actualización hacia Kafka MSK.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── SitioEdicionController
              ├── ObraActiveValidator (Consulta estado Plan Obras)
              ├── AtributosGranularesSecurityFilter
              ├── SitioAuditService (Bitácora de cambios)
              └── SitioUpdateService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora PostGIS ] [ Kafka MSK Topic ]
         - sitio_codigo_unico          hublean.sites-inventory.
         - sitio_torre                 sitio-actualizado.v1
         - sitio_propietario
         - sitio_auditoria_log
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/sitios` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma y claims |
| **Scope Requerido** | `SCOPE_sites-inventory:sitio:editar` | RBAC para roles autorizados (`ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANNING`, `ROLE_GESTOR_DESMONTAJE`) |
| **Topic Kafka** | `hublean.sites-inventory.sitio-actualizado.v1` | Particionado por clave `idSitio`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: Rollback transaccional completo. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Falla de publicación: Derivación a Outbox en BD. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{SitioEdicionController}: code--> 200:message->MSG-SIT-SUC-001: El código unico se ha actualizado correctamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece de permisos de edición para los campos solicitados.`
4. `{SitioEdicionController}: code--> 404:message->Sitio no encontrado con el identificador proporcionado.`
5. `{ObraActiveValidator}: code--> 409:message->MSG-SIT-ERR-006: No se puede modificar el nombre de estación porque registra obras activas en ejecución.`
6. `{SitioValidationEngine}: code--> 422:message->MSG-SIT-ERR-003: Atributos de torre inválidos o altura menor o igual a cero.`
7. `{SitioValidationEngine}: code--> 400:message->MSG-SIT-ERR-005: Formulario incompleto o valores fuera de catálogo.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint 1: Actualizar Atributos de Sitio
* **Ruta:** `PUT /api/v1/sites-inventory/sitios/{idSitio}`
* **Consumes:** `application/json`
* **Produces:** `application/json`

### Endpoint 2: Consultar Bitácora Histórica de Auditoría
* **Ruta:** `GET /api/v1/sites-inventory/sitios/{idSitio}/auditoria`
* **Consumes:** `N/A`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body: Actualización de Atributos (PUT)
```json
{
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "medioTx": "FIBRA OPTICA",
  "tipoAdquisicion": "Propio",
  "propietarioServicio": "INTEGRATEL PERU S.A.A.",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "torre": {
    "alturaTorre": 42.0,
    "tipoMimetizado": "PALMERA"
  },
  "propietario": {
    "titularTerreno": "PRIVADO",
    "titularTorre": "INTEGRATEL"
  },
  "justificacionCambio": "Ampliación de altura de torre por adenda técnica de ingeniería."
}
```

### 6.2 Response 200 OK: Actualización Exitosa
```json
{
  "codigo": "MSG-SIT-SUC-001",
  "mensaje": "El código unico se ha actualizado correctamente.",
  "idSitio": 10452,
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "fechaActualizacion": "2026-09-30T16:45:00Z"
}
```

### 6.3 Response 200 OK: Bitácora de Auditoría (GET)
```json
[
  {
    "idAuditoria": 88312,
    "idSitio": 10452,
    "campoModificado": "torre.alturaTorre",
    "valorAnterior": "36.0",
    "valorNuevo": "42.0",
    "justificacion": "Ampliación de altura de torre por adenda técnica de ingeniería.",
    "modificadoPor": "aguerrero@telefonica.com",
    "ipCliente": "10.24.8.15",
    "timestamp": "2026-09-30T16:45:00Z"
  }
]
```

### 6.4 Response 409 Conflict: Nombre Bloqueado por Obras Activas
```json
{
  "timestamp": "2026-09-30T16:45:00Z",
  "status": 409,
  "error": "Conflict",
  "codigo": "MSG-SIT-ERR-006",
  "mensaje": "No se puede modificar el nombre de estación porque registra obras activas en ejecución.",
  "path": "/api/v1/sites-inventory/sitios/10452"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (Aurora)** | Tablas `sitio_codigo_unico`, `sitio_torre`, `sitio_auditoria_log` | Actualización atómica relacional `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-actualizado.v1` | Notificación de actualización con diff de campos modificados. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (con Auditoría)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

-- Modificaciones a tablas existentes y tabla de auditoría atómica
CREATE TABLE IF NOT EXISTS sites_inventory.sitio_auditoria_log (
    id_auditoria BIGSERIAL PRIMARY KEY,
    id_sitio BIGINT NOT NULL REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    campo_modificado VARCHAR(100) NOT NULL,
    valor_anterior TEXT NULL,
    valor_nuevo TEXT NULL,
    justificacion TEXT NULL,
    modificado_por VARCHAR(80) NOT NULL,
    ip_cliente VARCHAR(45) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_sitio_auditoria_sitio 
    ON sites_inventory.sitio_auditoria_log(id_sitio, created_at DESC);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Sitios (Frontend)
    participant API as SitioEdicionController
    participant Svc as SitioUpdateService
    participant Val as ObraActiveValidator
    participant Aud as SitioAuditService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: PUT /api/v1/sites-inventory/sitios/10452 {payloadUpdate}
    API->>Val: verificarObrasActivas(idSitio, nombreNuevo)
    Val->>DB: SELECT COUNT(*) FROM obras_plan WHERE id_sitio = 10452 AND estado = 'EN_EJECUCION'
    DB-->>Val: 0 (No hay obras activas, modificación permitida)

    API->>Svc: actualizarSitio(idSitio, payloadUpdate, usuarioAuth)
    rect rgb(245, 243, 255)
        Note over Svc,DB: Transacción Atómica Relacional
        Svc->>DB: UPDATE sitio_codigo_unico SET medio_tx = ?, ... WHERE id_sitio = 10452
        Svc->>DB: UPDATE sitio_torre SET altura_torre = ?, ... WHERE id_sitio = 10452
        Svc->>Aud: registrarDiff(idSitio, valoresPrevios, valoresNuevos, justificacion)
        Aud->>DB: INSERT INTO sitio_auditoria_log (campo, valor_ant, valor_nuevo, ...)
    end

    Svc->>MSK: Publish Event (SITIO_ACTUALIZADO)
    Svc-->>API: DTO Resultado (200 OK, MSG-SIT-SUC-001)
    API-->>Gestor: 200 OK {MSG-SIT-SUC-001, idSitio: 10452}
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Inmutabilidad y Auditoría:**
   - La tabla `sitio_auditoria_log` es Append-Only; ningún rol posee privilegios `UPDATE` o `DELETE` sobre dicha tabla.
2. **CoE Seguridad y DevSecOps:**
   - Captura de IP origen validando cabecera `X-Forwarded-For` sanitizada desde el ALB.
   - Restricción estricta de edición según roles asignados en el JWT claims (`ROLE_PLANNING`, `ROLE_GESTOR_DESMONTAJE`).
3. **CoE Observabilidad:**
   - Registro de métrica dimensional `sitios_actualizados_total` taggeada por `campo_modificado` y `usuario`.

---

## 11. Quality Gates Técnicos

* [x] Validación de concurrencia optimista (`@Version` o timestamp lock) para prevenir sobreescrituras simultáneas.
* [x] Verificación de bloqueo de nombre cuando el sitio registra obras en curso.
* [x] Bitácora de cambios detallada en tabla `sitio_auditoria_log`.
* [x] Publicación de evento de actualización en Kafka MSK con partición por `idSitio`.
