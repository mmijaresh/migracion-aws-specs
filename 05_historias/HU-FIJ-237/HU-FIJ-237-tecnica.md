---
id: HU-FIJ-237
title: "Especificación Técnica: Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-237 — Filiación de Proyecto y Selección de ItemPlan Madre en Registro de Obra Pública

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native de los servicios backend y componentes frontend encargados de la inicialización y filiación del proyecto en el formulario de registro de obras públicas (`/getRegItemOp` y `/getRegItemOp?zona=true`) para el dominio **Fija** y bounded context **Obras Públicas** (`HL-133`).

El sistema reemplaza la lógica legacy de carga de catálogos y filtrado de obras madre contenida en `controllers/cf_pqt_plan_obra/C_registro_itemplan_op.php::index`, migrándola hacia **Spring Boot 3 (Java 21 LTS)** y **PostgreSQL 15+ en Amazon Aurora Serverless v2**, asegurando la fijación inmutable del proyecto `OBRAS PUBLICAS` y el filtrado reactivo de expedientes madre elegibles según la regla **`RN-FIJ-OP-05`**.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-obras-publicas-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+).
* **Gestor de Seguridad y JWT:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **Trazabilidad y Métricas:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    registro-itemplan:
      id-proyecto-default: 4
      nombre-proyecto-default: "OBRAS PUBLICAS"
      fase-activa: "2026"
      excluir-estados-madre:
        - "CANCELADO"
        - "Certificado"
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.obras_publicas` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 3000 ms. (Severidad: Crítica). | Alertar en CloudWatch y conmutar a réplica de lectura. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Imposibilidad de validar firma JWKS de Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El componente opera bajo un patrón de selección en cascada reactiva:

$$\text{Cliente Angular 18} \xrightarrow{\text{GET /registro-itemplan/init}} \text{Catálogos Base (Proyecto Fijo 4 + Subproyectos)}$$
$$\text{Selección Subproyecto} \xrightarrow{\text{GET /itemplans-madre?subproyectoId=X}} \text{Aurora DB (Índice Compuesto)} \implies \text{Madres Elegibles (RN-FIJ-OP-05)}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Validación Parámetros`: code--> `400`:message->`Identificador de subproyecto inválido o no numérico.`
* `Consulta Conforme`: code--> `200`:message->`Lista de ItemPlan Madre activos y no certificados del subproyecto.`

---

## 5. Matriz de Endpoints y Parámetros

| Endpoint | Método | Scopes Permitidos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/obras-publicas/registro-itemplan/init` | `GET` | `fija:registro_itemplan_op:read`<br>`fija:registro_itemplan_op:unrestricted_zone` | Inicializa el formulario retornando proyecto fijo (`OBRAS PUBLICAS`), lista de subproyectos y fase activa. |
| `/api/v1/obras-publicas/registro-itemplan/itemplans-madre` | `GET` | `fija:registro_itemplan_op:read`<br>`fija:registro_itemplan_op:unrestricted_zone` | Retorna los ItemPlan Madre elegibles aplicando las 3 condiciones de `RN-FIJ-OP-05`. |

### Parámetros de Query: GET /itemplans-madre

| Parámetro | Tipo | ¿Obligatorio? | Descripción |
|---|---|:---:|---|
| `subproyectoId` | `Integer` | Sí | Identificador único del subproyecto seleccionado en el combo superior. |

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET /registro-itemplan/init

```json
{
  "proyecto": {
    "id": 4,
    "nombre": "OBRAS PUBLICAS",
    "bloqueado": true
  },
  "subproyectos": [
    { "id": 101, "nombre": "MTC" },
    { "id": 102, "nombre": "ATU" },
    { "id": 103, "nombre": "SEDECOS/EDOS" },
    { "id": 104, "nombre": "PROYECTOS ESPECIALES MTC" }
  ],
  "modalidadSinRestriccion": false,
  "fase": "2026"
}
```

### 6.2 Response 200 OK: GET /itemplans-madre?subproyectoId=101 (`RN-FIJ-OP-05`)

```json
[
  {
    "itemplanMadre": "M-26-10-016",
    "nombre": "REUBICACION LINEAS MTC TRAMO 01",
    "idEmpresaColab": 8,
    "empresaColab": "DOMINION",
    "estado": "Diseño",
    "cui": "2498112"
  },
  {
    "itemplanMadre": "M-26-10-022",
    "nombre": "INTERFERENCIA ELECTRICA MTC",
    "idEmpresaColab": 14,
    "empresaColab": "TECHTRONIC",
    "estado": "Registrado",
    "cui": "2501099"
  }
]
```

### 6.3 Response 403 Forbidden: Invocación no Autorizada (`RN-FIJ-001`)

```json
{
  "timestamp": "2026-10-19T23:50:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-692",
  "message": "Acceso denegado: No cuenta con el permiso requerido para esta acción.",
  "path": "/api/v1/obras-publicas/registro-itemplan/init"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Modo | Protocolo | Propósito |
|---|:---:|:---:|---|
| `subproyecto` | Síncrono | JDBC / PostgreSQL | Catálogo de subproyectos de red fija. |
| `itemplan_madre` | Síncrono | JDBC / PostgreSQL | Consulta indexada de obras madre filtradas por subproyecto y estado. |
| `empresa_colaboradora` | Síncrono | JDBC / PostgreSQL | Resolución de la razón social de la contrata asignada a la madre. |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Índice Compuesto para optimizar el filtrado de ItemPlan Madre en Registro (RN-FIJ-OP-05)
CREATE INDEX IF NOT EXISTS idx_ipm_subproyecto_estado 
ON fija_obras_publicas.itemplan_madre (id_subproyecto, estado)
WHERE estado NOT IN ('CANCELADO', 'Certificado');

-- Consulta de Resolución de Madres Elegibles
-- SELECT ipm.itemplan_madre, ipm.nombre, ipm.id_empresa_colab, ec.empresa_colab_desc, ipm.estado, ipm.cui
-- FROM fija_obras_publicas.itemplan_madre ipm
-- JOIN fija_catalogo.empresa_colaboradora ec ON ipm.id_empresa_colab = ec.id_empresa_colab
-- WHERE ipm.id_subproyecto = :subproyectoId
--   AND ipm.estado NOT IN ('CANCELADO', 'Certificado')
-- ORDER BY ipm.fecha_registro DESC;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Formulario Angular 18+
    participant Gateway as API Gateway (Kong / AWS)
    participant Backend as Backend Spring Boot 3
    participant DB as Aurora PostgreSQL

    Note over Gestor,DB: Fase 1: Inicialización del Formulario
    Gestor->>UI: Accede a /getRegItemOp
    UI->>Gateway: GET /api/v1/obras-publicas/registro-itemplan/init?zona=false
    Gateway->>Backend: Validar token JWT y scope fija:registro_itemplan_op:read
    Backend->>DB: Consultar catálogo de subproyectos activos
    DB-->>Backend: Dataset de subproyectos
    Backend-->>Gateway: HTTP 200 OK (Proyecto 4 + Subproyectos + Fase 2026)
    Gateway-->>UI: HTTP 200 OK
    UI->>UI: Renderiza vista: txtProyecto fijado en "OBRAS PUBLICAS" (bloqueado)

    Note over Gestor,DB: Fase 2: Cascada Reactiva de ItemPlan Madre (RN-FIJ-OP-05)
    Gestor->>UI: Selecciona Subproyecto (ej: MTC, id=101)
    UI->>Gateway: GET /api/v1/obras-publicas/registro-itemplan/itemplans-madre?subproyectoId=101
    Gateway->>Backend: Enrutar petición autenticada
    Backend->>DB: SELECT ipm.* WHERE id_subproyecto = 101 AND estado NOT IN ('CANCELADO', 'Certificado')
    DB-->>Backend: Lista de ItemPlan Madre elegibles
    Backend-->>Gateway: HTTP 200 OK (Lista DTO Madres)
    Gateway-->>UI: HTTP 200 OK
    UI->>UI: Habilita y puebla cboItemplanMadre

    Gestor->>UI: Selecciona ItemPlan Madre "M-26-10-016"
    UI->>UI: Autocompletar txtIndicador con "M-26-10-016" (bloqueado)
    UI->>UI: Almacena idEmpresaColab en estado reactivo para HU-FIJ-238
    UI-->>Gestor: Desbloquea sección cartográfica de Google Maps
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:** Endpoint RESTful tipado en singular kebab-case, DTOs normalizados en camelCase y respuestas HTTP estándar RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & DevSecOps:**
  * Control SoD: perfiles externos (`TERRITORIO_INGENIERIA_CONTRATAS`) no poseen los scopes autorizados (`284` ni `423`), bloqueando el acceso en Gateway y en Spring Security mediante `@PreAuthorize`.
  * Parámetros fuertemente tipados (`Integer subproyectoId`) para mitigar ataques de inyección SQL.
* **CoE Observabilidad:**
  * Trazabilidad distribuida mediante OpenTelemetry propagando `traceId` en las respuestas.
  * Métricas Micrometer para conteo de invocaciones y latencia de consulta de madres.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contratos OpenAPI definidos para inicialización y consulta de madres en cascada.
  - [x] Índice compuesto DDL PostgreSQL diseñado con cláusula `WHERE` para filtrado ultrarrápido.
  - [x] Diagrama de secuencia E2E estructurado sin sintaxis léxica ambigua.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias (JUnit 5 + Mockito) $\ge 85\%$.
  - [ ] Prueba de rendimiento: tiempo de respuesta $< 200\text{ ms}$ en la consulta de madres.
  - [ ] Análisis SonarQube con 0 vulnerabilidades bloqueantes o críticas.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
