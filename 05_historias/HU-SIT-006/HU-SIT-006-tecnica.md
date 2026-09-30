---
id: HU-SIT-006-tecnica
title: Especificación Técnica -- Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios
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
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-006 -- Especificación Técnica
## Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la lógica de validación semántica especializada de ciclo de vida en el microservicio `ms-sites-inventory`.
El componente evalúa reglas de incompatibilidad entre estado y operatividad, orquesta la cascada transaccional de baja, aplica desduplicación en memoria de fechas de tráfico, verifica integridad topológica de reubicaciones y valida unicidad de nombres de estación.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT Multi-Scope)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── CicloVidaValidationController
              ├── MultiRoleAuthorizationFilter
              ├── CicloVidaSemanticEngine
              │    ├── EstadoOperatividadValidator (RN-SIT-037)
              │    ├── CascadaBajaHandler (RN-SIT-038)
              │    ├── TraficoDeduplicationStrategy (RN-SIT-039)
              │    └── ReubicacionTopologyValidator (RN-SIT-040)
              └── CicloVidaBatchUpdateService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora ]  [ Kafka MSK Topic ]
         - sitio_codigo_unico    hublean.sites-inventory.
         - sitio_auditoria_log   sitio-ciclo-vida-actualizado.v1
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/importador-masivo` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Soporte de claims multi-rol acumulativos |
| **Scopes Requeridos** | `sites-inventory:masivo:[estado|baja|trafico|reubicacion|masterplan|nombre]` | Validación granular por casuística |
| **Topic Kafka** | `hublean.sites-inventory.sitio-ciclo-vida-actualizado.v1` | Particionado por `codigoUnico`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: No se aplican mutaciones de estado. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de ciclo de vida. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{CicloVidaValidationController}: code--> 200:message->Validación semántica completada exitosamente.`
2. `{MultiRoleAuthorizationFilter}: code--> 403:message->El usuario carece del permiso o rol requerido para la casuística seleccionada.`
3. `{EstadoOperatividadValidator}: code--> 422:message->MSG-SIT-ERR-019: Inconsistencia: Un sitio con estado INACTIVO debe registrar operatividad INOPERATIVO y fecha de baja obligatoria.`
4. `{CascadaBajaHandler}: code--> 422:message->MSG-SIT-ERR-020: La reversión de baja solo está permitida para el nodo principal de la estación.`
5. `{ReubicacionTopologyValidator}: code--> 422:message->MSG-SIT-ERR-024: Autorreferencia no permitida en código anterior.`
6. `{ReubicacionTopologyValidator}: code--> 422:message->MSG-SIT-ERR-025: El código reubicado ya está registrado en otra estación.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Validar Semántica de Ciclo de Vida
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-semantica`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Validación Semántica)
```json
{
  "casuistica": "ESTADO_OPERATIVIDAD",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estadoGlobal": "INACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "fechaBaja": null
    }
  ]
}
```

### 6.2 Response 200 OK (Detalle de Errores)
```json
{
  "idSesionCarga": "a91b2c34-88f1-419b-a719-f9c109283741",
  "total": 1,
  "conformes": 0,
  "errores": 1,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "ERROR",
      "observacion": "Inconsistencia: Un sitio con estado INACTIVO debe registrar operatividad INOPERATIVO y fecha de baja obligatoria."
    }
  ]
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos** | Tabla `sitio_codigo_unico` | Actualización de columnas de estado y ciclo de vida en lote `@Transactional`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_auditoria_log` | Inserción atómica de cambios etiquetados con `"IMPORTACIÓN MASIVA"`. | Inmediata |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-ciclo-vida-actualizado.v1` | Emisión del evento de mutación para sincronizar con Plan de Obras y BSS. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL

```sql
-- Índices para optimizar validación de unicidad de nombre y reubicaciones
CREATE UNIQUE INDEX IF NOT EXISTS idx_sitio_nombre_estacion_upper 
    ON sites_inventory.sitio_codigo_unico (UPPER(nombre_estacion));

CREATE INDEX IF NOT EXISTS idx_sitio_codigo_reubicado 
    ON sites_inventory.sitio_codigo_unico (codigo_reubicado) 
    WHERE codigo_reubicado IS NOT NULL;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Sitios (Frontend)
    participant API as CicloVidaValidationController
    participant Auth as MultiRoleAuthorizationFilter
    participant Eng as CicloVidaSemanticEngine
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /{idSesion}/validar-semantica {casuistica, filas}
    API->>Auth: verificarPermisos(usuarioClaims, casuistica)
    Auth-->>API: Autorizado (Multi-Rol OK)

    API->>Eng: validarReglasSemanticas(filas, casuistica)
    alt Casuística: Tráfico
        Eng->>Eng: desduplicarPorFechaMasReciente(filas)
    else Casuística: Estado vs Operatividad
        Eng->>Eng: validarIncompatibilidad(Inactivo, Operativo)
    else Casuística: Reubicación
        Eng->>DB: verificarTopologiaSinBucles(codigoAnterior, codigoReubicado)
    end
    Eng-->>API: Lista Resultados (OK / ERROR)
    API-->>Gestor: 200 OK (Detalle de Errores)

    Gestor->>API: POST /{idSesion}/confirmar
    rect rgb(245, 243, 255)
        Note over API,DB: Transacción en Lote (Filas OK)
        API->>DB: UPDATE sitio_codigo_unico (Cascada de Baja / Fechas)
        API->>DB: INSERT INTO sitio_auditoria_log (canal = 'IMPORTACIÓN MASIVA')
    end
    API->>MSK: Publish Event (CICLO_VIDA_ACTUALIZADO)
    API-->>Gestor: 200 OK (Culminación)
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Autorización Granular Multi-Rol:**
   - Implementación de un `SecurityExpressionRoot` personalizado que procesa la agregación de claims en el JWT para permitir roles concurrentes.
2. **CoE Seguridad y DevSecOps:**
   - Las reglas de reversión de baja validan estrictamente la jerarquía del nodo en base de datos para impedir reactivaciones no autorizadas.
3. **CoE Rendimiento:**
   - Desduplicación en memoria utilizando `TreeSet` con comparador de fecha descendente para garantizar complejidad $O(N \log N)$.

---

## 11. Quality Gates Técnicos

* [x] Validación de no-incompatibilidad entre estado y operatividad en capas de servicio.
* [x] Algoritmo de desduplicación de fechas de tráfico verificado con pruebas unitarias.
* [x] Control topológico anti-bucles en reubicaciones.
* [x] Registro inmutable en bitácora histórica bajo canal `"IMPORTACIÓN MASIVA"`.
