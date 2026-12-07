---
id: HU-PAN-014
title: "Especificación Técnica (SDD): Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación"
epic: HL-PAN-003 Consulta Histórica de Bandeja de Validación Técnica de Obras, Niveles de Revisión y Partidas Efectivas
domain: pangeaco
bounded_context: pangeaco
service: ms-pangeaco-query
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-013
  - HU-PAN-010
  - HU-PAN-012
applicable_business_rules:
  - RN-PAN-004
  - RN-PAN-005
  - RN-PAN-006
  - RN-PAN-020
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
last_updated: 2026-12-07
---

# HU-PAN-014 -- Especificación Técnica (SDD): Consulta de Detalle General de Partidas Efectivas/No Efectivas y Observaciones de Validación

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Arquitectos Cloud, DevOps y QA Automation.  
> **Microservicio Responsable:** `ms-pangeaco-query` (Modo estricto Solo Lectura)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** `Validado_Funcional` | **Última Actualización:** `2026-12-07`

---

## 1. Alcance General y Responsabilidades del Microservicio

Esta especificación técnica define los dos subrecursos REST OpenAPI 3.0.3 de solo lectura de `ms-pangeaco-query` que alimentan los modales especializados de auditoría invocados desde la Bandeja de Validación de Obras (`HU-PAN-013`), su persistencia sobre Amazon Aurora PostgreSQL 16 (Read Replica) y los componentes standalone Angular 17+ (`DetallePartidasValidacionModalComponent` y `ObservacionValidacionModalComponent`).

### 1.1 Responsabilidades Principales
1. **Detalle General de Partidas Efectivas / No Efectivas (`GET /api/v1/pangeaco/validaciones-obra/{itemplan}/detalle-partidas`):**
   - Valida máscara de Itemplan `^\d{2}-\d{10}$` (`400 / MSG-PAN-009`), existencia del Itemplan (`404`) y pertenencia multitenant EECC (`403 / MSG-ERR-001` conforme a `RN-GLO-002`).
   - Recupera todas las partidas de Mano de Obra (`op.tipo_area = 'MO'`) asociadas a órdenes de pedido vigentes del Itemplan, excluyendo estrictamente POs cuyo estado sea `CANCELADO` o `ANULADO` (`RN-PAN-006`).
   - Resuelve `cantidadEjecutadaEfectiva = COALESCE(d.cantidad_efectiva_editada, d.cantidad_efectiva_base, 0.00)` y `cantidadEjecutadaNoEfectiva = COALESCE(d.cantidad_no_efectiva, 0.00)` conforme a `RN-PAN-020`.
   - Calcula `montoTotal` por partida con `BigDecimal`: `baremo.multiply(precio).multiply(cantidadFinal).setScale(2, RoundingMode.HALF_UP)` (`RN-PAN-004`), además de `montoTotalGeneral` consolidado.
   - Asigna orden determinístico (`codigo_po ASC, codigo_partida ASC, id_detalle_mo ASC`) con correlativo `nro`, soporta filtrado `search` y paginación opcional (`page`, `size`).
   - Si no existen partidas vigentes $\rightarrow$ `HTTP 200 OK` con `items: []`, `montoTotalGeneral: 0.00` y `metadata.noticeCode = "MSG-PAN-021"`.
2. **Observación Técnica de Validación (`GET /api/v1/pangeaco/validaciones-obra/{itemplan}/observacion`):**
   - Valida máscara `^\d{2}-\d{10}$`, existencia del Itemplan y segregación multitenant EECC (`403 / MSG-ERR-001`).
   - Consulta la observación técnica vigente más reciente en `pangeaco.itemplan_validacion_observacion`.
   - Si no existe registro o `descripcion_observacion` es nula/vacía $\rightarrow$ `HTTP 200 OK` con `tieneObservacion: false`, `descripcionObservacion: null` y `metadata.noticeCode = "MSG-PAN-022"`.
3. **Inmutabilidad Garantizada (`RN-PAN-005`):**
   - Ninguno de los controladores expone verbos de mutación (`POST`, `PUT`, `PATCH`, `DELETE`). Todas las consultas se ejecutan bajo `@Transactional(readOnly = true)` contra el Reader Endpoint de Aurora con rol `pangea_readonly`.

### 1.2 Estructura de Paquetes del Arquetipo (`ms-pangeaco-query`)

```text
com.telecom.pangeaco.query/
├── controller/
│   └── ValidacionObraDetalleController.java
├── service/
│   ├── DetallePartidasValidacionQueryService.java
│   └── ObservacionValidacionQueryService.java
├── repository/
│   ├── OrdenPedidoDetalleMoReadRepository.java
│   └── ItemplanValidacionObservacionReadRepository.java
├── model/
│   ├── OrdenPedidoDetalleMoReadEntity.java
│   └── ItemplanValidacionObservacionReadEntity.java
├── dto/
│   └── response/
│       ├── DetallePartidasValidacionResponseDTO.java
│       ├── PartidaEfectivaItemDTO.java
│       └── ObservacionValidacionResponseDTO.java
└── exception/
    └── GlobalExceptionHandler.java
```

---

## 2. Datos de Infraestructura Cloud Target (AWS)

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-pangeaco.telecom.internal` | HTTPS TLS 1.3, validación JWT OIDC/JWKS, timeout preventivo **10,000 ms** (`MSG-PAN-005`), propagación `X-Correlation-Id`. |
| **Microservicio Backend** | `ms-pangeaco-query` (Amazon EKS) | Java 21 LTS (Virtual Threads), Spring Boot 3.3.x, imagen Eclipse Temurin 21 distroless. |
| **Base de Datos Relacional** | `aurora-pangeaco-ro.cluster-ro.telecom.internal:5432/pangea_db` | Amazon Aurora PostgreSQL 16.x **Reader Endpoint**, rol `pangea_readonly` (`SELECT`), HikariCP `read-only: true`, `statement_timeout: 9000ms`. |
| **Almacenamiento de Objetos** | N/A | No requerido en `HU-PAN-014` (sin binarios adjuntos). |
| **Frontend Microfrontend** | Angular 17+ (`DetallePartidasValidacionModalComponent`, `ObservacionValidacionModalComponent`) | Standalone Components con Signals, textarea `readonly`, tabla con búsqueda y paginación interna, cero formularios de edición. |
| **Observabilidad** | OpenTelemetry + Micrometer + CloudWatch | Logs JSON estructurados, trazas E2E en Aurora y métricas de latencia por subrecurso. |

---

## 3. Tabla de Errores de Conectividad, Resiliencia y Salud (`/actuator/health`)

### 3.1 Endpoints de Salud y Observabilidad (Spring Boot Actuator)
* `GET /actuator/health/liveness` — Estado vital del contenedor JVM.
* `GET /actuator/health/readiness` — Verifica pool HikariCP contra Aurora Read Replica.
* `GET /actuator/prometheus` — Expone métricas de latencia de `/detalle-partidas` y `/observacion` y contadores de `MSG-PAN-021` / `MSG-PAN-022`.

### 3.2 Matriz de Errores Técnicos y Estrategias de Resiliencia

| Código Interno | HTTP Status | Causa Raíz / Condición | Mensaje Oficial | Estrategia de Mitigación / Resiliencia |
| :--- | :---: | :--- | :--- | :--- |
| **`PAN-AUTH-401`** | `401` | Token JWT ausente, malformado o expirado | `MSG-ERR-001` | Interceptor Angular redirige al login (`HU-USR-001`). |
| **`PAN-RBAC-403`** | `403` | Token sin scope `pangeaco:validaciones:read` o usuario `ROLE_EECC` consulta obra de otra contrata | `MSG-ERR-001` | `@PreAuthorize` + `TenantSecurityContextExtractor` + log de seguridad. |
| **`PAN-MASK-400`** | `400` | `itemplan` incumple `^\d{2}-\d{10}$` o parámetros de paginación fuera de rango | `MSG-PAN-009` | Bean Validation en Controller antes de acceder a Aurora. |
| **`PAN-RES-404`** | `404` | `itemplan` inexistente en `pangeaco.itemplan` | Recurso no encontrado | Respuesta 404 sanitizada (prevención de enumeración). |
| **`PAN-TIMEOUT-504`** | `504` | Excede `statement_timeout` (9s) o API Gateway (10s) | `MSG-PAN-005` | Cancelación segura de consulta y alerta amigable al usuario. |
| **`PAN-INT-500`** | `500` | Error inesperado de conectividad o infraestructura | Error interno controlado | Registro con `correlationId` y respuesta sanitizada sin stack traces. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato Estándar de Traza de Excepciones (CoE Observabilidad)
Patrón corporativo obligatorio: `{Servicio}: code--> {code}:message->{message}`

* `ms-pangeaco-query: code--> 400:message->MSG-PAN-009: El código de Itemplan '22-213' no cumple el patrón requerido de 13 caracteres (^\d{2}-\d{10}$).`
* `ms-pangeaco-query: code--> 403:message->MSG-ERR-001: Acceso multitenant denegado en detalle-partidas del Itemplan 22-3211100075 para usuario EECC.`
* `ms-pangeaco-query: code--> 504:message->MSG-PAN-005: Tiempo de espera excedido al consultar detalle-partidas del Itemplan 22-2130726983.`
* `ms-pangeaco-query: code--> 500:message->PAN-INT-500: Error inesperado al consultar observación de validación del Itemplan 22-2130726983.`

### 4.2 Flujo Técnico de Ejecución
1. **Validación Común de Seguridad e Integridad:**
   - Ambos endpoints invocan primero `ItemplanAccessGuard.verifyReadAccess(itemplan, jwtContext)` sobre la Read Replica, verificando existencia del Itemplan y cumplimiento estricto de `RN-GLO-002` (`idEmpresaColab` coincidente para `ROLE_EECC`).
2. **Consulta de Detalle General de Partidas (`DetallePartidasValidacionQueryService`):**
   - Ejecuta `SELECT` sobre `pangeaco.orden_pedido_detalle_mo d` unido a `pangeaco.orden_pedido op` y `pangeaco.estado_po ep`, filtrando `op.itemplan = :itemplan`, `op.tipo_area = 'MO'` y `ep.codigo NOT IN ('CANCELADO', 'ANULADO')` (`RN-PAN-006`).
   - Aplica filtro opcional `search` sanitizado (`ILIKE`) sobre `codigo_po`, `codigo_partida` y `descripcion`.
   - Evalúa `cantidadEjecutadaEfectiva` priorizando `cantidad_efectiva_editada` sobre `cantidad_efectiva_base` (`RN-PAN-020`), y calcula `montoTotal` en Java con `BigDecimal` (`HALF_UP`, `RN-PAN-004`) evitando errores de coma flotante.
   - Retorna `MSG-PAN-021` cuando no existan filas vigentes.
3. **Consulta de Observación (`ObservacionValidacionQueryService`):**
   - Consulta `pangeaco.itemplan_validacion_observacion` ordenado por `fecha_registro DESC LIMIT 1`.
   - Escapa/sanitiza en Frontend (binding de texto Angular sin `innerHTML`) para prevenir XSS almacenado si hubiera caracteres especiales en el histórico legacy.
   - Retorna `MSG-PAN-022` si no existe observación registrada o el texto está en blanco.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Contrato OpenAPI 3.0.3

| Método | Ruta Endpoint | Scope OAuth2 Requerido | Descripción |
| :---: | :--- | :--- | :--- |
| `GET` | `/api/v1/pangeaco/validaciones-obra/{itemplan}/detalle-partidas` | `pangeaco:validaciones:read` | Desglose consolidado de partidas `MO` vigentes con cantidades efectivas/no efectivas y valorización (`MSG-PAN-021` si vacío). |
| `GET` | `/api/v1/pangeaco/validaciones-obra/{itemplan}/observacion` | `pangeaco:validaciones:read` | Consulta en solo lectura de la observación técnica registrada en bandeja (`MSG-PAN-022` si no existe). |

### 5.2 Parámetros de Entrada

| Endpoint | Parámetro | Ubicación | Tipo | Oblig. | Validación / Descripción |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Ambos | `Authorization` | Header | `string` | **Sí** | `Bearer <JWT>` válido. |
| Ambos | `X-Correlation-Id` | Header | `UUID` | No | Trazabilidad distribuida E2E. |
| Ambos | `itemplan` | Path | `string` | **Sí** | `@Pattern(regexp = "^\\d{2}-\\d{10}$", message = "MSG-PAN-009")`. |
| `/detalle-partidas` | `search` | Query | `string` | No | Filtro libre por `codigoPo`, `codigoPartida` o `descripcionPartida` (`max=100`). |
| `/detalle-partidas` | `page` / `size` | Query | `integer` | No | `page >= 0` (default `0`), `size` entre `10` y `100` (default `20`). |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Detalle General de Partidas (`/detalle-partidas`)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplan` | `string` | `"22-2130726983"` | Código de la obra consultada. |
| `moneda` | `string` | `"PEN"` | Moneda corporativa. |
| `items[].nro` | `integer` | `1` | Correlativo secuencial en la grilla. |
| `items[].itemplan` | `string` | `"22-2130726983"` | Código de obra hija. |
| `items[].codigoPo` | `string` | `"2022-211300233"` | Código de Orden de Pedido de Mano de Obra vigente. |
| `items[].codigoPartida` | `string` | `"PQT-INTEGRAL-12"` | Código técnico de partida. |
| `items[].descripcionPartida` | `string` | `"CABLEADO DE EDIFICIOS TIMBRADO"` | Descripción formal de la actividad. |
| `items[].baremo` | `number` | `1.00` | Factor de baremo (`BigDecimal` escala 2). |
| `items[].precio` | `number` | `115.00` | Precio unitario contractual (`BigDecimal` escala 2). |
| `items[].cantidadFinal` | `number` | `15.00` | Volumen planificado / final (`BigDecimal` escala 2). |
| `items[].cantidadEjecutadaEfectiva` | `number` | `15.00` | Volumen efectivo reconocido (`COALESCE(editada, base, 0.00)`). |
| `items[].cantidadEjecutadaNoEfectiva` | `number` | `0.00` | Volumen ejecutado no computable. |
| `items[].montoTotal` | `number` | `1725.00` | `ROUND(baremo * precio * cantidadFinal, 2)` (`RN-PAN-004`). |
| `montoTotalGeneral` | `number` | `2939.43` | Sumatoria consolidada de partidas vigentes en Soles. |
| `page` / `size` / `totalElements` / `totalPages` | `integer` | `0` / `20` / `2` / `1` | Metadatos de paginación interna del modal. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-021"` / `null` | Código de estado vacío cuando `items` está vacío. |

### 6.2 Observación de Validación (`/observacion`)

| Campo JSON (`camelCase`) | Tipo | Ejemplo | Descripción |
| :--- | :---: | :--- | :--- |
| `itemplan` | `string` | `"22-2130726983"` | Código de obra mostrado en la cabecera del modal (`OBSERVACIÓN {itemplan}`). |
| `tieneObservacion` | `boolean` | `true` | Indica si existe comentario técnico registrado. |
| `descripcionObservacion` | `string` | `"Se verifican pruebas..."` / `null` | Texto íntegro de la observación en solo lectura. |
| `fechaRegistro` | `string` | `"2025-04-12T15:10:00Z"` / `null` | Fecha ISO-8601 UTC de registro histórico. |
| `usuarioRegistro` | `string` | `"CARLOS MENDOZA"` / `null` | Usuario registrador. |
| `metadata.noticeCode` | `string` | `"MSG-PAN-022"` / `null` | Código oficial cuando no existen observaciones registradas. |

---

## 7. Estructuras de Request y Responses (Payloads JSON)

### 7.1 Detalle General de Partidas Exitoso (`HTTP 200 OK`)

```json
{
  "itemplan": "22-2130726983",
  "moneda": "PEN",
  "items": [
    {
      "nro": 1,
      "itemplan": "22-2130726983",
      "codigoPo": "2022-211300233",
      "codigoPartida": "PQT-INTEGRAL-12",
      "descripcionPartida": "CABLEADO DE EDIFICIOS TIMBRADO",
      "baremo": 1.00,
      "precio": 115.00,
      "cantidadFinal": 15.00,
      "cantidadEjecutadaEfectiva": 15.00,
      "cantidadEjecutadaNoEfectiva": 0.00,
      "montoTotal": 1725.00
    },
    {
      "nro": 2,
      "itemplan": "22-2130726983",
      "codigoPo": "2022-211300233",
      "codigoPartida": "PQT-INTEGRAL-18",
      "descripcionPartida": "INSTALACIÓN DE CAJA TERMINACIÓN ÓPTICA",
      "baremo": 1.50,
      "precio": 161.92,
      "cantidadFinal": 5.00,
      "cantidadEjecutadaEfectiva": 4.00,
      "cantidadEjecutadaNoEfectiva": 1.00,
      "montoTotal": 1214.43
    }
  ],
  "montoTotalGeneral": 2939.43,
  "page": 0,
  "size": 20,
  "totalElements": 2,
  "totalPages": 1,
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

### 7.2 Obra Sin Partidas de Mano de Obra (`HTTP 200 OK` — `MSG-PAN-021`)

```json
{
  "itemplan": "22-3211100075",
  "moneda": "PEN",
  "items": [],
  "montoTotalGeneral": 0.00,
  "page": 0,
  "size": 20,
  "totalElements": 0,
  "totalPages": 0,
  "metadata": {
    "noticeCode": "MSG-PAN-021",
    "noticeMessage": "La obra seleccionada no registra órdenes de pedido ni partidas de mano de obra en el repositorio histórico."
  }
}
```

### 7.3 Observación Registrada (`HTTP 200 OK`) y Estado Vacío (`MSG-PAN-022`)

```json
{
  "itemplan": "22-2130726983",
  "tieneObservacion": true,
  "descripcionObservacion": "Se verifican pruebas reflectométricas conformes para 15 departamentos; pendiente revisión documental del plano As-Built en Nivel 2.",
  "fechaRegistro": "2025-04-12T15:10:00Z",
  "usuarioRegistro": "CARLOS MENDOZA",
  "metadata": {
    "noticeCode": null,
    "noticeMessage": null
  }
}
```

```json
{
  "itemplan": "22-3211100075",
  "tieneObservacion": false,
  "descripcionObservacion": null,
  "fechaRegistro": null,
  "usuarioRegistro": null,
  "metadata": {
    "noticeCode": "MSG-PAN-022",
    "noticeMessage": "La obra seleccionada no registra observaciones técnicas de validación en el repositorio histórico."
  }
}
```

### 7.4 Error de Acceso Multitenant (`HTTP 403 Forbidden` — `MSG-ERR-001`)

```json
{
  "timestamp": "2026-12-07T06:05:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-ERR-001",
  "message": "No cuenta con los permisos necesarios para consultar el detalle de esta obra.",
  "correlationId": "c3d4e5f6-3456-7890-bcde-f01234567890",
  "path": "/api/v1/pangeaco/validaciones-obra/22-3211100075/detalle-partidas"
}
```

---

## 8. Matriz de Sincronización y Mapeo S3 / Kafka / BD

| Componente / Flujo | Fuente | Destino | Modo | Regla de Arquitectura |
| :--- | :--- | :--- | :---: | :--- |
| **Detalle General de Partidas (`MO`)** | Aurora PG Read Replica (`orden_pedido`, `estado_po`, `orden_pedido_detalle_mo`) | REST JSON hacia Angular | `READ-ONLY` | Exclusión de POs canceladas (`RN-PAN-006`), `COALESCE` de cantidad efectiva (`RN-PAN-020`) y precisión `BigDecimal` (`RN-PAN-004`). |
| **Observación de Validación** | Aurora PG Read Replica (`itemplan_validacion_observacion`) | REST JSON hacia Angular | `READ-ONLY` | Lectura inmutable con escape seguro en UI y rol `pangea_readonly`. |
| **Almacenamiento S3** | N/A | N/A | `NONE` | Sin descarga ni almacenamiento de objetos binarios. |
| **Eventos Kafka** | N/A | N/A | `NONE` | Consulta histórica 100% pasiva sin publicación de eventos (`RN-PAN-005`). |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 DDL Referencial e Índices de Lectura

```sql
-- Extensión de columnas efectivas/no efectivas sobre orden_pedido_detalle_mo (creada en HU-PAN-009)
ALTER TABLE pangeaco.orden_pedido_detalle_mo
    ADD COLUMN IF NOT EXISTS cantidad_efectiva_base      NUMERIC(12,2) NOT NULL DEFAULT 0.00,
    ADD COLUMN IF NOT EXISTS cantidad_efectiva_editada   NUMERIC(12,2),
    ADD COLUMN IF NOT EXISTS cantidad_no_efectiva        NUMERIC(12,2) NOT NULL DEFAULT 0.00;

CREATE TABLE IF NOT EXISTS pangeaco.itemplan_validacion_observacion (
    id_observacion            BIGSERIAL PRIMARY KEY,
    itemplan                  VARCHAR(13) NOT NULL REFERENCES pangeaco.itemplan(itemplan),
    descripcion_observacion   TEXT NOT NULL,
    fecha_registro            TIMESTAMPTZ NOT NULL,
    usuario_registro          VARCHAR(150) NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_op_detalle_mo_codigo_po_partida
    ON pangeaco.orden_pedido_detalle_mo (codigo_po, codigo_partida, id_detalle_mo ASC);

CREATE INDEX IF NOT EXISTS idx_val_obs_itemplan_fecha_desc
    ON pangeaco.itemplan_validacion_observacion (itemplan, fecha_registro DESC, id_observacion DESC);
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    ITEMPLAN ||--o{ ORDEN_PEDIDO : "contiene_pos (RN-PAN-006)"
    ESTADO_PO ||--o{ ORDEN_PEDIDO : "excluye_canceladas"
    ORDEN_PEDIDO ||--o{ ORDEN_PEDIDO_DETALLE_MO : "detalla_partidas_mo (RN-PAN-020)"
    ITEMPLAN ||--o{ ITEMPLAN_VALIDACION_OBSERVACION : "registra_observaciones"

    ORDEN_PEDIDO {
        varchar codigo_po PK
        varchar itemplan FK
        varchar tipo_area
        int id_estado_po FK
        numeric monto_total
    }
    ORDEN_PEDIDO_DETALLE_MO {
        bigint id_detalle_mo PK
        varchar codigo_po FK
        varchar codigo_partida
        varchar descripcion
        numeric baremo
        numeric precio
        numeric cantidad_final
        numeric cantidad_efectiva_base
        numeric cantidad_efectiva_editada
        numeric cantidad_no_efectiva
    }
    ITEMPLAN_VALIDACION_OBSERVACION {
        bigint id_observacion PK
        varchar itemplan FK
        text descripcion_observacion
        timestamptz fecha_registro
        varchar usuario_registro
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario (Validador / EECC / Auditor)
    participant UI as Angular 17+ (Modales Validación)
    participant GW as AWS API Gateway (Timeout 10s)
    participant Auth as Spring Security (OAuth2 / JWT)
    participant Svc as DetallePartidas / ObservacionQueryService
    participant DB as Aurora PG (Read Replica)

    Note over Usuario, DB: 1. Modal Detalle General de Partidas Efectivas y No Efectivas
    Usuario->>UI: Pulsa "Ver Detalle de Partidas" en fila (22-2130726983)
    UI->>GW: GET /api/v1/pangeaco/validaciones-obra/22-2130726983/detalle-partidas?page=0&size=20
    GW->>Auth: Valida JWT y scope pangeaco:validaciones:read
    Auth->>Svc: Contexto autenticado (roles, empresaColabId)
    Svc->>DB: Valida EECC (RN-GLO-002) y SELECT partidas MO de POs vigentes (RN-PAN-006)
    alt Sin partidas vigentes
        DB-->>Svc: Lista vacía
        Svc-->>UI: HTTP 200 OK (items: [], noticeCode: MSG-PAN-021)
    else Con partidas
        DB-->>Svc: Partidas con cantidades efectivas/no efectivas
        Svc->>Svc: Calcula montoTotal en BigDecimal (RN-PAN-004)
        Svc-->>UI: HTTP 200 OK (items + montoTotalGeneral)
    end

    Note over Usuario, DB: 2. Modal Observación de Validación (Solo Lectura)
    Usuario->>UI: Pulsa "Ver Observación" en fila (22-2130726983)
    UI->>GW: GET /api/v1/pangeaco/validaciones-obra/22-2130726983/observacion
    GW->>Svc: Revalida scope y pertenencia EECC (RN-GLO-002)
    Svc->>DB: SELECT última observación de itemplan_validacion_observacion
    alt Sin observación registrada
        DB-->>Svc: Vacío
        Svc-->>UI: HTTP 200 OK (tieneObservacion: false, noticeCode: MSG-PAN-022)
    else Observación disponible
        DB-->>Svc: Registro de observación
        Svc-->>UI: HTTP 200 OK (descripcionObservacion solo lectura)
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Alineación con Lineamientos CoE (`02_contexto/lineamientos_coe/`)
* **CoE Seguridad (`CoE Seguridad` / `Seguridad Corporativa`):** Segregación multitenant estricta por `empresaColabId` (`RN-GLO-002`), rol Aurora `pangea_readonly` exclusivo `SELECT`, prevención de XSS en el despliegue de texto libre de observaciones y ausencia total de endpoints mutativos (`RN-PAN-005`).
* **Gobierno de API (`Gobierno de API`):** Subrecursos RESTful bajo `/api/v1/pangeaco/validaciones-obra/{itemplan}/...`, JSON `camelCase`, fechas ISO-8601 UTC y códigos de negocio consistentes (`MSG-PAN-021`, `MSG-PAN-022`, `MSG-ERR-001`).
* **CoE FinOps / Arquitectura (`CoE FinOps` / `CoE Arquitectura`):** Índices específicos `(codigo_po, codigo_partida, id_detalle_mo)` e `(itemplan, fecha_registro DESC)` aseguran respuestas sub-250 ms sobre Read Replica sin afectar el clúster primario.
* **CoE Observabilidad (`CoE Observabilidad`):** Trazas OpenTelemetry, propagación `X-Correlation-Id` y patrón obligatorio `{Servicio}: code--> {code}:message->{message}`.

### 11.2 Checklist DoR / DoD Técnico
- [x] Contratos OpenAPI 3.0.3 (`/detalle-partidas`, `/observacion`), evolución DDL e índices, reglas de cálculo `BigDecimal` (`RN-PAN-004`, `RN-PAN-020`) y mensajes `MSG-PAN-021`, `MSG-PAN-022`, `MSG-PAN-005`, `MSG-ERR-001` definidos.
- [ ] Pruebas unitarias e integración (JUnit 5 + Testcontainers PostgreSQL) verificando exclusión de POs canceladas (`RN-PAN-006`), `COALESCE` de cantidad efectiva ajustada vs. base, redondeo `BigDecimal HALF_UP`, estados vacíos (`MSG-PAN-021`, `MSG-PAN-022`) y aislamiento EECC (`RN-GLO-002`) con cobertura $\ge 85\%$.
- [ ] Escaneo SAST/DAST y SonarQube Quality Gate Passed sin vulnerabilidades críticas ni altas.
- [ ] Despliegue verificado en Staging con `/actuator/health/readiness` (`UP`) y latencia $p95 < 250\text{ ms}$.
