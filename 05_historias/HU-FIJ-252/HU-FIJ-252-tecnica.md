---
id: "HU-FIJ-252"
title: "Especificación Técnica: Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Generated
priority: High
last_updated: "2026-11-09"
---

# Especificación Técnica: HU-FIJ-252 — Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo de persistencia relacional en Amazon Aurora Serverless v2 (PostgreSQL 15+), y diseño de microservicios en Spring Boot 3 (Java 21 LTS) y Angular 18+ para la consulta, filtrado reactivo y visualización de obras de Planta Interna (PIN) en estado exclusivo `Pre Liquidado` (`/bandejaValidacion`).

Este componente moderniza y reemplaza la implementación monolítica en PHP CodeIgniter 3 (`controllers/cf_plantaInterna/C_bandeja_validacion.php`, funciones `index` y `getBandejaValidacion`), corrigiendo la anomalía estructural que mezclaba obras concluidas (`Terminado`) con obras en revisión. En la solución To-Be, la capa de persistencia y servicios inyecta obligatoriamente la condición de negocio `id_estado_plan = 5`, garantizando una cola de fiscalización limpia y segregada exclusivamente para personal interno de Telefónica / Integratel (TDP).

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`) orquestado con Spring Boot 3.3+.
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+ con replicación multi-AZ).
* **Gestor de Identidad y Seguridad:** AWS Cognito / Spring Security OAuth2 Resource Server (Validación de firmas JWKS).
* **Broker de Mensajería Asíncrona:** Amazon Managed Streaming for Apache Kafka (Amazon MSK).
* **Almacenamiento de Reportes Temporales:** Amazon S3 (`s3://telecom-fija-reportes-temporal/validaciones/`).
* **Observabilidad y Telemetría:** AWS CloudWatch, AWS X-Ray y OpenTelemetry con exportador Micrometer.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    bandeja-validacion:
      estado-objetivo-id: 5 # Pre-Liquidado
      estado-terminado-id: 6 # Terminado
      paginacion:
        default-page-size: 15
        max-page-size: 100
      exportacion:
        max-records: 10000
        timeout-seconds: 30
      cache:
        catalogos-ttl-minutes: 60
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.pin` | `DataSourceHealthIndicator` | `UP` | Pérdida de conectividad o pool HikariCP saturado > 90%. (Severidad: Crítica). | Alertar en CloudWatch y escalar réplicas de lectura en Aurora. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Error de conexión al endpoint JWKS de AWS Cognito. (Severidad: Alta). | Reintentar validación con backoff exponencial y cache de claves. |
| `kafka.msk.validaciones` | `KafkaHealthIndicator` | `UP` | Broker inalcanzable o pérdida de sincronización de réplicas. (Severidad: Media). | Buffer local de auditoría en memoria con retry no bloqueante. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El flujo técnico opera bajo un patrón desacoplado entre el cliente web Angular 18+ y el microservicio backend a través de un API Gateway:

$$\text{Angular 18+ (Filtros / Paginador)} \xrightarrow{\text{GET /preliquidados}} \text{Spring Boot 3 API} \xrightarrow{\text{JPA / SQL con id\_estado\_plan = 5}} \text{Aurora PostgreSQL}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización SoD`: code--> `403`:message->`MSG-FIJ-754: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`
* `Validación Parámetros`: code--> `400`:message->`Parámetros de consulta o paginación inválidos.`
* `Consulta Sin Coincidencias`: code--> `200`:message->`MSG-FIJ-751: No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados.` (Content array vacío).
* `Consulta Conforme`: code--> `200`:message->`Paginación conforme de obras en estado Pre Liquidado (idEstadoPlan = 5).`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Permitidos | Parámetros de Entrada | Respuestas HTTP | Propósito Técnico |
|---|:---:|---|---|---|---|
| `/api/v1/fija/planta-interna/validaciones/preliquidados` | `GET` | `fija:validacion_pin:read` | Query: `itemplan`, `idProyecto`, `idSubproyecto`, `idZonal`, `mesPrevisto`, `busquedaRapida`, `page`, `size`, `sort` | 200 OK, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 500 Internal Error | Consulta paginada con filtrado forzado de obras en estado Pre Liquidado (`idEstadoPlan = 5`). |
| `/api/v1/fija/planta-interna/validaciones/catalogos-filtros` | `GET` | `fija:validacion_pin:read` | Ninguno | 200 OK, 401 Unauthorized, 403 Forbidden | Retorna catálogos activos de Proyectos, Subproyectos, Zonales y Meses para selectores de cabecera. |
| `/api/v1/fija/planta-interna/validaciones/preliquidados/exportar` | `GET` | `fija:validacion_pin:read` | Query: mismos filtros de búsqueda + `formato` (`EXCEL` o `CSV`) | 200 OK (Stream octet-stream), 400 Bad Request, 403 Forbidden | Generación y streaming del reporte de obras preliquidadas para descarga local en cliente. |

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET /preliquidados (Paginado)

```json
{
  "content": [
    {
      "itemplan": "26-3797494852",
      "subproyecto": "APAGADO CERCADO",
      "idSubproyecto": 142,
      "indicador": "LINCE",
      "estado": "Pre Liquidado",
      "idEstadoPlan": 5,
      "central": "LINCE",
      "idCentral": 18,
      "fechaPreliquidacion": "2026-11-05",
      "fechaValidacion": null,
      "fechaFinPrev": "2026-11-23",
      "compromiso": "1970-01-30",
      "fechaInicioPrev": "2026-08-25",
      "empresaColaboradora": "DOMINION PERU SOLUCIONES Y SERVICIOS S.A.C.",
      "idEmpresaColab": 8,
      "jefatura": "JEFATURA LIMA CENTRO",
      "idJefatura": 3,
      "accionesPermitidas": {
        "auditarPartidas": true,
        "consultarEvidencias": true,
        "aprobar": true,
        "rechazar": true
      }
    }
  ],
  "pageable": {
    "pageNumber": 0,
    "pageSize": 15,
    "sort": {
      "empty": false,
      "sorted": true,
      "unsorted": false
    },
    "offset": 0,
    "paged": true,
    "unpaged": false
  },
  "totalElements": 48,
  "totalPages": 4,
  "last": false,
  "size": 15,
  "number": 0,
  "numberOfElements": 15,
  "first": true,
  "empty": false
}
```

### 6.2 Response 200 OK: GET /catalogos-filtros

```json
{
  "proyectos": [
    { "idProyecto": 12, "codigo": "PIN_DESPLIEGUE", "descripcion": "PLANTA INTERNA DESPLIEGUE" }
  ],
  "subproyectos": [
    { "idSubproyecto": 142, "idProyecto": 12, "codigo": "APAGADO_CERCADO", "descripcion": "APAGADO CERCADO" },
    { "idSubproyecto": 148, "idProyecto": 12, "codigo": "CAPACIDAD_OLT", "descripcion": "CAPACIDAD OLT 6111826" }
  ],
  "zonales": [
    { "idZonal": 1, "nombre": "LIMA" },
    { "idZonal": 2, "nombre": "AREQUIPA" },
    { "idZonal": 3, "nombre": "TRUJILLO" }
  ],
  "meses": [
    { "numero": 1, "nombre": "ENERO" },
    { "numero": 2, "nombre": "FEBRERO" },
    { "numero": 11, "nombre": "NOVIEMBRE" },
    { "numero": 12, "nombre": "DICIEMBRE" }
  ]
}
```

### 6.3 Response 403 Forbidden: Denegación SoD (`MSG-FIJ-754`)

```json
{
  "timestamp": "2026-11-09T23:05:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-754",
  "message": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "details": {
    "motivo": "Segregación de Funciones (SoD) - Perfil de contratista excluido de validación",
    "regla": "RN-GLO-001",
    "permisoRequerido": 99
  },
  "path": "/api/v1/fija/planta-interna/validaciones/preliquidados"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Modo | Protocolo | Propósito Técnico |
|---|:---:|:---:|---|
| `planobra` | Síncrono | JPA / JDBC (PostgreSQL) | Consulta principal de expedientes forzando `id_estado_plan = 5`. |
| `catalogo.*` | Síncrono | Cache Redis / JDBC | Tablas maestras de subproyecto, zonal, central, jefatura y contrata. |
| `fija.planta_interna.validaciones.v1` | Asíncrono | Apache Kafka MSK | Evento de auditoría pasiva de consultas y exportaciones (`RN-GLO-002`). |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Esquema de Planta Interna y Auditoría
CREATE SCHEMA IF NOT EXISTS fija_planta_interna;
CREATE SCHEMA IF NOT EXISTS fija_catalogo;

-- Tabla de Obras (Fragmento relevante para Validación PIN)
CREATE TABLE IF NOT EXISTS fija_planta_interna.planobra (
    itemplan VARCHAR(10) PRIMARY KEY,
    id_subproyecto INT NOT NULL REFERENCES fija_catalogo.subproyecto(id_subproyecto),
    id_central INT NOT NULL REFERENCES fija_catalogo.central(id_central),
    id_zonal INT NOT NULL REFERENCES fija_catalogo.zonal(id_zonal),
    id_empresa_colab INT NOT NULL REFERENCES fija_catalogo.empresa_colaboradora(id_empresa_colab),
    id_jefatura INT NOT NULL REFERENCES fija_catalogo.jefatura(id_jefatura),
    id_estado_plan INT NOT NULL REFERENCES fija_catalogo.estado_plan(id_estado_plan),
    indicador VARCHAR(100),
    fecha_preliquidacion DATE,
    fecha_validacion DATE,
    fecha_prev_inicio DATE,
    fecha_prev_fin DATE,
    fecha_compromiso DATE,
    id_tipo_planta INT DEFAULT 1, -- 1 = Planta Interna (PIN)
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_registro VARCHAR(50)
);

-- Índices B-Tree Optimizados para la Bandeja de Validación PIN
-- Índice Parcial para acelerar la consulta forzada por id_estado_plan = 5 (Pre-Liquidado)
CREATE INDEX IF NOT EXISTS idx_planobra_preliquidados_pin
ON fija_planta_interna.planobra (id_subproyecto, id_zonal, fecha_preliquidacion DESC)
WHERE id_estado_plan = 5 AND id_tipo_planta = 1;

-- Índice para búsqueda unívoca por Itemplan
CREATE INDEX IF NOT EXISTS idx_planobra_itemplan_estado
ON fija_planta_interna.planobra (itemplan, id_estado_plan);

-- Consulta SQL Oficial Optimizada (Spring Data JPA Native Query)
-- SELECT po.itemplan, sp.subproyecto_desc, po.indicador, ep.estado_plan_desc,
--        c.central_desc, po.fecha_preliquidacion, po.fecha_validacion,
--        po.fecha_prev_fin, po.fecha_compromiso, po.fecha_prev_inicio,
--        ec.empresa_colab_desc, j.jefatura_desc
-- FROM fija_planta_interna.planobra po
-- JOIN fija_catalogo.subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
-- JOIN fija_catalogo.central c ON po.id_central = c.id_central
-- JOIN fija_catalogo.jefatura j ON po.id_jefatura = j.id_jefatura
-- JOIN fija_catalogo.empresa_colaboradora ec ON po.id_empresa_colab = ec.id_empresa_colab
-- JOIN fija_catalogo.estado_plan ep ON po.id_estado_plan = ep.id_estado_plan
-- WHERE po.id_estado_plan = 5
--   AND po.id_tipo_planta = 1
--   AND (:itemplan IS NULL OR po.itemplan = :itemplan)
--   AND (:idSubproyecto IS NULL OR po.id_subproyecto = :idSubproyecto)
--   AND (:idZonal IS NULL OR po.id_zonal = :idZonal)
-- ORDER BY po.fecha_preliquidacion DESC
-- LIMIT :limit OFFSET :offset;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular 18+ (/bandejaValidacion)
    participant Gateway as API Gateway (Kong / AWS)
    participant Auth as Spring Security OAuth2 (Cognito)
    participant Service as ValidacionPinService (Spring Boot 3)
    participant DB as Aurora PostgreSQL Serverless v2
    participant MSK as Apache Kafka (Audit Log)

    Note over Gestor,MSK: Fase 1: Autenticación y Verificación SoD
    Gestor->>UI: Accede a la bandeja de validación PIN
    UI->>Gateway: GET /api/v1/fija/planta-interna/validaciones/catalogos-filtros
    Gateway->>Auth: Validar JWT Bearer Token
    alt Usuario con perfil de contrata (IDs 127 o 107)
        Auth-->>Gateway: 403 Forbidden (RN-GLO-001)
        Gateway-->>UI: HTTP 403 Forbidden (MSG-FIJ-754)
        UI-->>Gestor: Despliega bloqueo de acceso por falta de permisos SoD
    else Usuario Gestor TDP autorizado con Permiso DB ID 99
        Auth-->>Gateway: Token validado con scope fija:validacion_pin:read
        Gateway->>Service: GET /catalogos-filtros
        Service->>DB: Consultar proyectos, subproyectos, zonales y meses activos
        DB-->>Service: Retorna listas maestras
        Service-->>Gateway: HTTP 200 OK (Catalogos)
        Gateway-->>UI: HTTP 200 OK
        UI-->>Gestor: Renderiza filtros de cabecera y grilla vacía
    end

    Note over Gestor,MSK: Fase 2: Consulta y Filtrado Exclusivo de Pre-Liquidados
    Gestor->>UI: Selecciona Subproyecto y pulsa "btnFiltrar"
    UI->>Gateway: GET /api/v1/fija/planta-interna/validaciones/preliquidados?idSubproyecto=142&page=0&size=15
    Gateway->>Service: Ejecutar consulta paginada
    Note over Service,DB: El backend inyecta mandatoriamente id_estado_plan = 5 (RN-FIJ-001)
    Service->>DB: SELECT ... WHERE id_estado_plan = 5 AND id_subproyecto = 142 ORDER BY fecha_preliquidacion DESC LIMIT 15 OFFSET 0
    DB-->>Service: Retorna 15 registros en estado Pre-Liquidado
    Service->>MSK: Publicar evento fija.pin.validacion.bandeja_consultada
    Service-->>Gateway: HTTP 200 OK (Pageable Response)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Despliega tabla tblValidacionPin (13 columnas) con columna ACCIÓN en cuadrícula 2x2
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:**
  * Contrato REST alineado estrictamente a OpenAPI 3.0.
  * Formato de error estandarizado según RFC 7807 (`ProblemDetail`) para códigos 400, 401, 403 y 500.
  * Paginación Spring estándar indexada en base cero (`page`, `size`, `sort`).
* **CoE Seguridad & DevSecOps:**
  * Control de acceso estricto mediante anotación `@PreAuthorize("hasAuthority('fija:validacion_pin:read')")`.
  * Filtro de seguridad que intercepta y bloquea peticiones de perfiles de contratistas (`TERRITORIO_INGENIERIA_CONTRATAS`), garantizando cumplimiento SoD.
  * Análisis estático de código (SonarQube) exigiendo 0 vulnerabilidades de inyección SQL (uso de parámetros bindeados JPA).
* **CoE Observabilidad:**
  * Métricas Micrometer de latencia de consulta: `timer("fija.pin.validacion.query.time")`.
  * Rastreabilidad distribuida de transacciones mediante AWS X-Ray Trace IDs propagados en los headers HTTP.
  * Logs estructurados en formato JSON para ingestión automatizada en Amazon CloudWatch Logs.

---

## 11. Quality Gates Técnicos

* **DoR Técnico (Definition of Ready):**
  - [x] Contratos OpenAPI 3.0 documentados para `/preliquidados`, `/catalogos-filtros` y `/exportar`.
  - [x] Modelo relacional PostgreSQL DDL definido con índices parciales B-Tree para `id_estado_plan = 5`.
  - [x] Diagrama de secuencia E2E estructurado en sintaxis Mermaid nativa con numeración de pasos.
  - [x] Criterios de error y mitigación `/actuator/health` formalizados.

* **DoD Técnico (Definition of Done):**
  - [ ] Cobertura de pruebas unitarias y de integración (JUnit 5 + Testcontainers PostgreSQL) $\ge 85\%$.
  - [ ] Prueba de rendimiento: respuesta del endpoint `/preliquidados` $< 300\text{ ms}$ en $p95$ con 5,000 registros.
  - [ ] Análisis de seguridad SonarQube con 0 fallos de seguridad o bugs bloqueantes.
  - [ ] Pipeline CI/CD ejecutado exitosamente con artefacto Docker desplegado en cluster ECS Fargate.
