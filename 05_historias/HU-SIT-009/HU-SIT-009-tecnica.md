---
id: HU-SIT-009-tecnica
title: Especificación Técnica -- Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-056
  - RN-SIT-057
  - RN-SIT-058
  - RN-SIT-059
  - RN-SIT-060
  - RN-SIT-061
  - RN-SIT-062
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-009 -- Especificación Técnica
## Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para el control y persistencia masiva de hitos constructivos y de encendido de radio (Puesta en Servicio - PES, proyectos truncos y requerimientos de obra) en el microservicio `ms-sites-inventory`.
El componente valida la existencia de estaciones físicas en inventario, ejecuta la máquina de estados de despliegue, persiste atómicamente en PostgreSQL Aurora y notifica eventos a Kafka MSK.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── EstacionMasivaController
              ├── DespliegueStateMachineEngine
              │    ├── EstacionFisicaValidator (Precondición EBC)
              │    ├── PESConflictValidator (PES vs Trunco)
              │    └── InspeccionTecnicaService
              └── DespliegueBatchUpdateService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora ]  [ Kafka MSK Topic ]
         - sitio_codigo_unico    hublean.sites-inventory.
         - sitio_estacion_celular sitio-despliegue-actualizado.v1
         - sitio_inspeccion
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/importador-masivo` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma y claims |
| **Scope Requerido** | `SCOPE_sites-inventory:masivo:estacion` | RBAC para `ROLE_DESPLIEGUE` y `ROLE_ADMIN` |
| **Topic Kafka** | `hublean.sites-inventory.sitio-despliegue-actualizado.v1` | Particionado por `codigoUnico`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: No se registran hitos de despliegue. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de despliegue. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{EstacionMasivaController}: code--> 200:message->Validación de leyenda de estación completada exitosamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece del rol Despliegue para modificar hitos de obra.`
4. `{EstacionFisicaValidator}: code--> 422:message->MSG-SIT-ERR-050: El sitio no cuenta con ninguna estación física celular asociada en inventario.`
5. `{PESConflictValidator}: code--> 422:message->MSG-SIT-ERR-051: El estado Finalizado Implementación requiere obligatoriamente una Fecha Puesta en Servicio (PES).`
6. `{PESConflictValidator}: code--> 422:message->MSG-SIT-ERR-055: No se puede marcar trunco un sitio que ya registra Puesta en Servicio (PES) previa.`
7. `{PESConflictValidator}: code--> 422:message->MSG-SIT-ERR-056: No se puede marcar trunco un sitio que ya registra Fecha de Baja Global.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Validar y Procesar Leyenda de Estación
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-estacion`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Leyenda de Estación)
```json
{
  "casuistica": "LEYENDA_ESTACION",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estadoRequerimientoAlta": "Finalizado Implementación",
      "fechaPes": "2026-07-15",
      "fechaTrunco": null,
      "tipoInspeccion": "PUESTA EN SERVICIO",
      "fechaInspeccion": "2026-07-15"
    }
  ]
}
```

### 6.2 Response 200 OK (Conforme)
```json
{
  "idSesionCarga": "c39d8e12-44a1-4781-9b22-817290184c71",
  "total": 1,
  "conformes": 1,
  "errores": 0,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "observacion": null
    }
  ]
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos** | Tablas `sitio_codigo_unico`, `sitio_inspeccion` | Actualización de fechas PES/Trunco e inserción de inspección técnica `@Transactional`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_auditoria_log` | Inserción atómica con canal `"IMPORTACIÓN MASIVA"`. | Inmediata |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-despliegue-actualizado.v1` | Emisión del evento para activación de mantenimiento en BSS. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (Hitos de Estación)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

-- Columnas de despliegue y estado de requerimiento en sitio_codigo_unico
ALTER TABLE sites_inventory.sitio_codigo_unico 
    ADD COLUMN IF NOT EXISTS fecha_pes DATE NULL,
    ADD COLUMN IF NOT EXISTS fecha_trunco DATE NULL,
    ADD COLUMN IF NOT EXISTS estado_requerimiento_alta VARCHAR(60) NULL;

-- Tabla de estaciones celulares vinculadas (EBC / HBTS)
CREATE TABLE IF NOT EXISTS sites_inventory.sitio_estacion_celular (
    id_estacion BIGSERIAL PRIMARY KEY,
    id_sitio BIGINT NOT NULL REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    codigo_estacion VARCHAR(50) NOT NULL,
    tipo_tecnologia VARCHAR(20) NOT NULL, -- 3G, 4G, 5G
    estado_estacion VARCHAR(30) NOT NULL DEFAULT 'ACTIVO',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_estacion_sitio 
    ON sites_inventory.sitio_estacion_celular(id_sitio, estado_estacion);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Despliegue (Frontend)
    participant API as EstacionMasivaController
    participant Val as DespliegueStateMachineEngine
    participant Svc as DespliegueBatchUpdateService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /validar-estacion {casuistica, filas}
    API->>Val: verificarPrecondicionEBC(codigoUnico)
    Val->>DB: SELECT COUNT(*) FROM sitio_estacion_celular WHERE id_sitio = ? AND estado = 'ACTIVO'
    DB-->>Val: 1 (Estación física EBC activa encontrada)

    API->>Val: validarReglasPESyTrunco(estadoReq, fechaPes, fechaTrunco)
    Val-->>API: Transición Conforme (Finalizado Implementación con PES)

    API-->>Gestor: 200 OK (Detalle con estado OK)

    Gestor->>API: POST /confirmar
    rect rgb(245, 243, 255)
        Note over Svc,DB: Batch Persist Atómico
        Svc->>DB: UPDATE sitio_codigo_unico SET estado_requerimiento = ?, fecha_pes = ?
        Svc->>DB: INSERT INTO sitio_inspeccion (tipo, fecha, usuario, origen)
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'IMPORTACIÓN MASIVA')
    end

    Svc->>MSK: Publish Event (DESPLIEGUE_ACTUALIZADO)
    Svc-->>API: 200 OK (MSG-SIT-SUC-003)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Gobernanza de Estados y Máquina de Transiciones:**
   - La lógica encapsula la máquina de estados en un componente desacoplado (`DespliegueStateMachineEngine`) para prevenir transiciones ilegales entre obras en curso y puestas en marcha.
2. **CoE Seguridad y DevSecOps:**
   - Autorización estricta por rol `ROLE_DESPLIEGUE`; ningún otro perfil operativo puede alterar hitos de entrada en servicio comercial.
3. **CoE Observabilidad:**
   - Métricas de conteo de estaciones puestas en servicio (`sitios_pes_total`) y truncos formalizados.

---

## 11. Quality Gates Técnicos

* [x] Verificación de precondición de estación física EBC activa antes de autorizar PES.
* [x] Bloqueo transaccional de estados truncos sobre sitios con radiación comercial previa.
* [x] Persistencia atómica de inspecciones técnicas de puesta en servicio.
* [x] Emisión de evento consolidado hacia Kafka MSK.
