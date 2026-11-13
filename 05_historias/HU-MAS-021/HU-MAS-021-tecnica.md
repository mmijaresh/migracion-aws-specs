---
id: HU-MAS-021
title: "Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-021 -- Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX con Gobernanza RBAC B2B

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa la solución Cloud-Native para la consola centralizada de consulta, filtrado multicriterio, paginación optimizada y gobierno de acceso a datos para solicitudes de **Orden de Compra (OC)** con financiamiento de capital (**CAPEX**) en Más Despliegue, asegurando la segregación estricta de cuentas corporativas **B2B** en capa backend mediante atributos ABAC.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Reactive Signals / DataTables)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / Read Replica| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|OpenTelemetry / Traces & Logs| OpenSearch[("Amazon OpenSearch / CloudWatch")]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Standalone Components, Reactive Forms, Signals reactivos y Guards de autorización por scope. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo Genesis, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Alta disponibilidad Multi-AZ con réplicas de lectura dedicadas a consultas analíticas (`@Transactional(readOnly = true)`). |
| **Paginación y Filtrado** | Spring Data JPA / Querydsl | Construcción dinámica y tipada de predicados de búsqueda con prevención de inyección SQL. |
| **Seguridad ABAC** | Spring Security 6 / JWT Decoders | Extracción e inyección automática de claims de segregación B2B (`custom:b2b_access`). |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`
  * `custom:b2b_access in ["ALL_EXCEPT_B2B", "ONLY_B2B", "UNRESTRICTED"]`

### 2.2 Inyección Automática de Filtro B2B en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read')")
@PostMapping("/api/v1/mas-despliegue/orden-compra/capex/consultar")
public ResponseEntity<Page<SolicitudOcCapexResumenDTO>> consultarBandejaCapex(
        @AuthenticationPrincipal Jwt jwt,
        @Valid @RequestBody CriteriosConsultaOcCapexDTO criterios,
        Pageable pageable) {
    String b2bAccess = jwt.getClaimAsString("custom:b2b_access");
    return ResponseEntity.ok(bandejaOcCapexService.consultarSolicitudes(criterios, b2bAccess, pageable));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos Aurora** | `db` | Conectividad JDBC HikariCP | Query `SELECT 1` responde en $< 100\text{ ms}$ | Alerta PagerDuty crítica; rechaza peticiones con HTTP 503 Service Unavailable. |
| **Pool de Conexiones** | `hikariPool` | Métricas de saturación Hikari | Conexiones activas $< 80\%$ del pool máximo (30) | Incremento dinámico de conexiones o alertas de degradación. |
| **Memoria Heap JVM** | `jvm.memory` | Porcentaje de uso heap G1GC | Uso de memoria heap $< 75\%$ | Alerta preventiva ante posibles leaks en paginaciones profundas. |

---

## 4. Matriz de Endpoints y Contratos de Integración (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API Bandeja de Gestión de Órdenes de Compra CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio encargado de la consulta, catalogación y filtrado multicriterio de solicitudes de OC CAPEX con gobernanza de datos B2B.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/catalogos:
    get:
      summary: Obtener catálogos maestros para los filtros de la bandeja
      description: Retorna listas desplegables de estados, gerencias y promotores, aplicando el filtro de visibilidad B2B según el token JWT del usuario.
      operationId: obtenerCatalogosBandejaCapex
      responses:
        '200':
          description: Catálogos recuperados satisfactoriamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CatalogosFiltrosCapexDTO'
        '403':
          description: Scope insuficiente o perfil no autorizado.

  /api/v1/mas-despliegue/orden-compra/capex/consultar:
    post:
      summary: Consultar solicitudes de Orden de Compra CAPEX con paginación
      description: Recupera solicitudes que cumplen los criterios de búsqueda relacionales y respeta la segregación B2B.
      operationId: consultarSolicitudesCapex
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CriteriosConsultaOcCapexDTO'
      responses:
        '200':
          description: Consulta ejecutada satisfactoriamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginaSolicitudOcCapexDTO'
        '400':
          description: Formato erróneo de parámetros de búsqueda.
        '403':
          description: Token no autorizado o claims ausentes.

components:
  schemas:
    CatalogosFiltrosCapexDTO:
      type: object
      properties:
        estados:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        gerencias:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        promotores:
          type: array
          items:
            $ref: '#/components/schemas/PromotorCatalogoDTO'

    ItemCatalogoDTO:
      type: object
      properties:
        id:
          type: integer
          example: 1
        descripcion:
          type: string
          example: "PENDIENTE"

    PromotorCatalogoDTO:
      type: object
      properties:
        id:
          type: integer
          example: 10
        nombre:
          type: string
          example: "PROMOTOR_B2B_CORPORATIVO"
        esB2b:
          type: boolean
          example: true

    CriteriosConsultaOcCapexDTO:
      type: object
      properties:
        estado:
          type: integer
          nullable: true
          example: 1
        idsPromotor:
          type: array
          items:
            type: integer
          example: [10, 12]
        idGerencia:
          type: integer
          nullable: true
          example: 3
        codigoSolicitud:
          type: string
          nullable: true
          example: "2026-03-00012"
        itemplan:
          type: string
          nullable: true
          example: "26-4220000002"

    PaginaSolicitudOcCapexDTO:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SolicitudOcCapexResumenDTO'
        totalElements:
          type: integer
          example: 1450
        totalPages:
          type: integer
          example: 73
        size:
          type: integer
          example: 20
        number:
          type: integer
          example: 0

    SolicitudOcCapexResumenDTO:
      type: object
      properties:
        codigoSolicitud:
          type: string
          example: "2026-03-00012"
        fechaCreacion:
          type: string
          format: date-time
          example: "2026-03-10T14:30:00Z"
        itemplan:
          type: string
          example: "26-4220000002"
        tipoTransaccion:
          type: string
          example: "CREACION OC"
        estadoTransaccion:
          type: string
          example: "PENDIENTE"
        promotor:
          type: string
          example: "PROMOTOR LIMA NORTE"
        gerencia:
          type: string
          example: "GERENCIA DE DESPLIEGUE"
        proyecto:
          type: string
          example: "MOVIL 2026"
        subproyecto:
          type: string
          example: "DESPLIEGUE 5G"
        empresaColaboradora:
          type: string
          example: "COBRA PERU S.A."
        contratoPadre:
          type: string
          example: "CONTRATO-MARCO-01"
        pep2:
          type: string
          example: "P-00123-01-02"
        cesta:
          type: string
          example: "CEST-998811"
        ordenCompra:
          type: string
          example: "4500123456"
        importeTotal:
          type: number
          example: 12500.00
        importeSap:
          type: number
          example: 12500.00
        nroCertificacion:
          type: string
          nullable: true
          example: "CERT-2026-001"
        gestor:
          type: string
          example: "CARLOS ALVARADO"
        usuarioValidador:
          type: string
          nullable: true
          example: "falvarado"
        fechaValidacion:
          type: string
          format: date-time
          nullable: true
          example: "2026-03-12T10:00:00Z"
        accionesHabilitadas:
          type: array
          items:
            type: string
          example: ["VER_DETALLE", "VALIDAR_EDICION", "DESCAGAR_ACTA"]
```

---

## 5. Modelo Físico de Base de Datos (DDL PostgreSQL 15+)

```sql
-- Índices de alto rendimiento para optimización de consultas de la Bandeja OC CAPEX
-- Esquema: operaciones_mas_despliegue

-- 1. Índice compuesto para filtrado multicriterio con ordenamiento temporal
CREATE INDEX IF NOT EXISTS idx_sol_oc_capex_filtro 
ON operaciones_mas_despliegue.solicitud_orden_compra (tipo_presupuesto, estado, fecha_creacion DESC);

-- 2. Índice para búsquedas directas por correlativo de solicitud
CREATE INDEX IF NOT EXISTS idx_sol_oc_codigo_solicitud 
ON operaciones_mas_despliegue.solicitud_orden_compra (codigo_solicitud);

-- 3. Índice para búsquedas directas por Itemplan en relación
CREATE INDEX IF NOT EXISTS idx_sol_oc_itemplan_rel 
ON operaciones_mas_despliegue.solicitud_orden_compra_itemplan (itemplan);

-- 4. Índice de filtrado por promotor para segregación B2B
CREATE INDEX IF NOT EXISTS idx_planobra_promotor_capex 
ON operaciones_mas_despliegue.planobra (id_promotor, tipo_presupuesto);
```

---

## 6. Arquitectura Orientada a Eventos y Observabilidad

Al ser una operación de consulta analítica, no muta el estado de las entidades ni dispara eventos Kafka de dominio. En su lugar, implementa observabilidad integral:
* **Trazabilidad Distribuida OpenTelemetry:** Cada petición HTTP genera un span de lectura con atributos semánticos (`db.system=postgresql`, `user.name`, `b2b.filter.applied`).
* **Auditoría Estructurada JSON:**
```json
{
  "timestamp": "2026-11-11T12:30:00.100Z",
  "level": "INFO",
  "logger": "pe.com.telefonica.mas.ordencompra.BandejaOcCapexService",
  "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
  "spanId": "00f067aa0ba902b7",
  "action": "CONSULTA_BANDEJA_OC_CAPEX",
  "user": "calvarado",
  "b2bAccess": "ALL_EXCEPT_B2B",
  "filtros": {
    "estado": 1,
    "idGerencia": 3
  },
  "totalResultados": 45,
  "tiempoEjecucionMs": 142
}
```

---

## 7. Diagramas de Arquitectura y Secuencia Técnica

### 7.1 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Administrador OC
    participant UI as Angular 18 Frontend
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Read Replica)

    Note over Gestor,UI: Fase 1: Carga de Catálogos y Filtros
    Gestor->>UI: 1. Ingresa a /bandeja-oc-capex
    UI->>GW: 2. GET /api/v1/.../catalogos (Bearer JWT)
    GW->>MS: 3. Valida JWT y enruta a microservicio
    MS->>MS: 4. Extrae claim custom:b2b_access
    MS->>DB: 5. SELECT catalogo promotores, estados, gerencias
    DB-->>MS: 6. Datasets maestros
    MS->>MS: 7. Filtra promotores B2B según perfil ABAC (RN-GLO-003)
    MS-->>GW: 8. 200 OK con CatalogosFiltrosCapexDTO
    GW-->>UI: 9. JSON de catálogos
    UI-->>Gestor: 10. Renderiza filtros adaptativos

    Note over Gestor,UI: Fase 2: Ejecución de Consulta Multicriterio
    Gestor->>UI: 11. Selecciona filtros y pulsa "btnConsultar"
    UI->>GW: 12. POST /api/v1/.../consultar (Criterios + Pageable)
    GW->>MS: 13. Forward a ms-obras-mas-despliegue
    MS->>MS: 14. Construye Predicate Querydsl inyectando cláusula B2B
    MS->>DB: 15. SELECT ... FROM solicitud_orden_compra JOIN planobra WHERE ... ORDER BY ... LIMIT 20 OFFSET 0
    DB-->>MS: 16. Filas y totalElements
    MS->>MS: 17. Mapea a SolicitudOcCapexResumenDTO y calcula botones contextuales
    MS-->>GW: 18. 200 OK con PaginaSolicitudOcCapexDTO
    GW-->>UI: 19. Página JSON de solicitudes
    UI-->>Gestor: 20. Renderiza grilla con paginador y badges semánticos
```

---

## 8. Estrategia de Testing y Calidad

### 8.1 Cobertura de Pruebas Unitarias e Integración
* **Pruebas Unitarias (JUnit 5 + Mockito):**
  * Validación de la construcción de predicados Querydsl ante diversas combinaciones de filtros.
  * Verificación estricta de la cláusula de exclusión B2B para usuarios `ALL_EXCEPT_B2B`.
  * Verificación del bloqueo de promotor único para usuarios `ONLY_B2B`.
* **Pruebas de Integración (Testcontainers + PostgreSQL):**
  * Comprobación del rendimiento del índice compuesto sobre un dataset simulado de $100,000$ filas.
  * Verificación de la paginación con `Pageable` y ordenamiento por fecha y estado.
* **Pruebas de Seguridad (Spring Security Test):**
  * Verificación de respuesta HTTP 403 Forbidden cuando el token no tiene el scope `mas_despliegue:orden_compra_capex:read`.

---

## 9. Consideraciones de DevSecOps, Observabilidad y Despliegue

* **Contenerización:** Imagen Docker distroless (`gcr.io/distroless/java21-debian12`) sin shell interactiva.
* **Réplica de Lectura:** La consulta utiliza `@Transactional(readOnly = true)`, permitiendo que el pool de conexiones enrute el tráfico hacia la réplica de lectura de Amazon Aurora, preservando la instancia primaria para mutaciones transaccionales.
* **Auditoría de Acceso:** Cumplimiento de políticas de gobernanza de datos mediante logs estructurados en OpenSearch.

---

## 10. Matriz de Riesgos Técnicos y Mitigaciones

| Riesgo Técnico | Impacto | Probabilidad | Estrategia de Mitigación |
|---|:---:|:---:|---|
| **Fuga de datos B2B por bypass en frontend** | Crítico | Baja | Inyección mandatoria del predicado B2B en capa backend (Spring Security + JPA Specification); el cliente no puede eludir la restricción. |
| **Degradación por consultas complejas con comodines** | Medio | Media | Restricción de longitud mínima en campos de texto (Itemplan $\ge 8$ caracteres) e índices B-Tree específicos. |
| **Saturación de conexiones por ráfagas de consulta** | Medio | Baja | Enrutamiento exclusivo hacia réplicas de lectura de Aurora PostgreSQL con pool dedicado HikariCP. |

---

## 11. Matriz de Trazabilidad Técnica (Legacy vs. To-Be)

| Componente Legacy (CodeIgniter PHP) | Microservicio To-Be (Spring Boot 3) | Capa Arquitectónica |
|---|---|---|
| `controllers/cf_certificacion/C_creacion_oc.php` | `BandejaOcCapexController.java` | Controlador REST |
| Método `filtrarTabaCOC()` | `POST /api/v1/.../consultar` | Servicio de Consulta Paginada |
| `M_creacion_oc::getBandejaSolOC()` | `SolicitudOcCapexRepositoryCustomImpl.java` | Repositorio Spring Data JPA / Querydsl |
| Vista PHP `v_creacion_oc.php` | `bandeja-oc-capex.component.ts` | Angular 18+ Standalone Component |
| Archivo JS `public/js/.../jsCreacionOC.js` | `BandejaOcCapexStore` | Gestión reactiva de estado (Signals) |

