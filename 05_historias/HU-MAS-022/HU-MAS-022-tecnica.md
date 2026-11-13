---
id: HU-MAS-022
title: "Especificación Técnica: Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-022 -- Especificación Técnica: Auditoría e Inspección Modal de Detalle de Obra y Purchase Orders (POs) en OC CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa el servicio Cloud-Native de consulta agregada para la inspección modal del expediente técnico y el desglose de partidas de mano de obra (Purchase Orders - POs) asociadas a solicitudes de **Orden de Compra (OC)** financiadas con **CAPEX** en Más Despliegue.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(MatDialog / Reactive Signals)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Hikari / Read Replica| Aurora[("Amazon Aurora PostgreSQL 15+<br>(Cluster Multi-AZ)")]
    MS -->|OpenTelemetry / Traces & Logs| OpenSearch[("Amazon OpenSearch / CloudWatch")]
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Componente Standalone Modal (`MatDialog`), pestañas asíncronas (`MatTabsModule`) y Signals reactivos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo Genesis, soporte para Virtual Threads (Project Loom) y Spring Security 6. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Réplicas de lectura optimizadas para consultas analíticas (`@Transactional(readOnly = true)`). |
| **Mapeo Relacional** | Spring Data JPA / Hibernate 6.5 | Mapeo DTO proyectado y carga eficiente mediante EntityGraph para mitigar el problema N+1. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con inyección de cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read')")
@GetMapping("/api/v1/mas-despliegue/orden-compra/capex/solicitudes/{codigoSolicitud}/detalle")
public ResponseEntity<DetalleSolicitudOcCapexDTO> obtenerDetalleSolicitud(
        @PathVariable String codigoSolicitud) {
    return ResponseEntity.ok(detalleSolicitudService.obtenerDetalleSolicitud(codigoSolicitud));
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos Aurora** | `db` | Conectividad JDBC HikariCP | Query `SELECT 1` responde en $< 100\text{ ms}$ | Alerta PagerDuty crítica; rechaza peticiones con HTTP 503. |
| **Pool de Conexiones** | `hikariPool` | Conexiones activas réplica | Conexiones activas $< 80\%$ del pool máximo | Incremento de réplicas de lectura automáticas en Aurora. |
| **Memoria Heap JVM** | `jvm.memory` | Porcentaje de uso heap G1GC | Uso de memoria heap $< 75\%$ | Alerta preventiva ante payloads voluminosos de POs. |

---

## 4. Matriz de Endpoints y Contratos de Integración (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API Detalle de Solicitud de Orden de Compra CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio encargado de la recuperación de metadatos de obra y desglose de partidas de POs para auditoría técnica.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/solicitudes/{codigoSolicitud}/detalle:
    get:
      summary: Obtener detalle técnico de obra y partidas de POs para una solicitud
      description: Retorna los metadatos estructurales de la obra y el array pormenorizado de partidas valorizadas asociadas.
      operationId: obtenerDetalleSolicitudCapex
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código identificador de la solicitud de OC (ej. 2026-03-00012).
          schema:
            type: string
            example: "2026-03-00012"
      responses:
        '200':
          description: Detalle técnico recuperado satisfactoriamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DetalleSolicitudOcCapexDTO'
        '400':
          description: Formato de código de solicitud no válido.
        '403':
          description: Scope insuficiente o perfil no autorizado.
        '404':
          description: Solicitud de orden de compra no encontrada.

components:
  schemas:
    DetalleSolicitudOcCapexDTO:
      type: object
      properties:
        metadatosObra:
          $ref: '#/components/schemas/MetadatosObraDetalleDTO'
        partidasPo:
          type: array
          items:
            $ref: '#/components/schemas/DetallePartidaPoDTO'

    MetadatosObraDetalleDTO:
      type: object
      properties:
        itemplan:
          type: string
          example: "26-4220000002"
        nombreObra:
          type: string
          example: "AMPLIACION NODO SUR 5G"
        subproyecto:
          type: string
          example: "DESPLIEGUE 5G"
        estacion:
          type: string
          example: "EST-4021 - SURCO CENTRO"
        wbsPep2:
          type: string
          example: "P-00123-01-02"
        contratista:
          type: string
          example: "COBRA PERU S.A."
        costoTotalWebPo:
          type: number
          example: 12500.00
        costoSapConciliado:
          type: number
          example: 12500.00
        estadoSolicitud:
          type: string
          example: "PENDIENTE"

    DetallePartidaPoDTO:
      type: object
      properties:
        codigoPo:
          type: string
          example: "PO-2026-00014"
        codigoPartida:
          type: string
          example: "MO-00123"
        descripcionPartida:
          type: string
          example: "TENDIDO DE CABLE DE FIBRA OPTICA ADSS"
        unidadMedida:
          type: string
          example: "METRO"
        precioBaremo:
          type: number
          example: 15.50
        cantidadInicial:
          type: number
          example: 500.00
        cantidadFinal:
          type: number
          example: 520.00
        subtotalPartida:
          type: number
          example: 8060.00
        estadoPartida:
          type: string
          example: "ACTIVA"
        motivoCancelacion:
          type: string
          nullable: true
          example: null
```

---

## 5. Modelo Físico de Base de Datos (DDL PostgreSQL 15+)

```sql
-- Consultas y vistas de alto rendimiento para el detalle de solicitud y POs
-- Esquema: operaciones_mas_despliegue

-- 1. Consulta optimizada para la recuperación de metadatos de obra
SELECT 
    s.codigo_solicitud,
    p.itemplan,
    p.nombre_proyecto AS nombre_obra,
    sp.subproyecto_desc,
    e.estacion_desc,
    p.pep2,
    ec.razon_social AS contratista,
    s.costo_total AS costo_total_web_po,
    p.costo_sap AS costo_sap_conciliado,
    es.descripcion AS estado_solicitud
FROM operaciones_mas_despliegue.solicitud_orden_compra s
JOIN operaciones_mas_despliegue.solicitud_orden_compra_itemplan si ON s.codigo_solicitud = si.codigo_solicitud
JOIN operaciones_mas_despliegue.planobra p ON si.itemplan = p.itemplan
JOIN operaciones_mas_despliegue.subproyecto sp ON p.id_subproyecto = sp.id_subproyecto
JOIN operaciones_mas_despliegue.estacion e ON p.id_estacion = e.id_estacion
JOIN operaciones_mas_despliegue.empresa_colaboradora ec ON p.id_empresa_colab = ec.id_empresa_colab
JOIN operaciones_mas_despliegue.estado_solicitud es ON s.estado = es.id_estado
WHERE s.codigo_solicitud = :codigoSolicitud;

-- 2. Consulta optimizada para el desglose de partidas de mano de obra (POs)
SELECT 
    po.codigo_po,
    b.codigo_partida,
    b.descripcion_partida,
    b.unidad_medida,
    pz.precio_baremo,
    pz.cantidad_inicial,
    pz.cantidad_final,
    (pz.cantidad_final * pz.precio_baremo) AS subtotal_partida,
    pz.estado_partida,
    pz.motivo_cancelacion
FROM operaciones_mas_despliegue.solicitud_orden_compra_itemplan si
JOIN operaciones_mas_despliegue.ptr_x_actividades_x_zonal pz ON si.itemplan = pz.itemplan
JOIN operaciones_mas_despliegue.po_orden_pedido po ON pz.id_po = po.id_po
JOIN operaciones_mas_despliegue.partidas_baremo b ON pz.id_partida = b.id_partida
WHERE si.codigo_solicitud = :codigoSolicitud
ORDER BY po.codigo_po, b.codigo_partida;
```

---

## 6. Arquitectura Orientada a Eventos y Observabilidad

Al ser un servicio de consulta de solo lectura, no emite eventos asíncronos en Apache Kafka. La observabilidad se rige por:
* **Trazabilidad OpenTelemetry:** Propagación de contexto distribuido W3C (`traceparent`).
* **Logs Estructurados JSON:**
```json
{
  "timestamp": "2026-11-11T12:35:00.080Z",
  "level": "INFO",
  "logger": "pe.com.telefonica.mas.ordencompra.DetalleSolicitudService",
  "traceId": "9a12e34588b34da6a3ce929d0e0e9999",
  "action": "CONSULTA_DETALLE_SOLICITUD_OC",
  "codigoSolicitud": "2026-03-00012",
  "totalPartidasPo": 18,
  "tiempoRespuestaMs": 85
}
```

---

## 7. Diagramas de Arquitectura y Secuencia Técnica

### 7.1 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Administrador OC
    participant UI as Angular 18 Modal Component
    participant GW as API Gateway / Traefik
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Read Replica)

    Gestor->>UI: 1. Clic en "icnVerDetalleSolicitud"
    UI->>UI: 2. Abre mdlDetalleSolicitud y activa spnCargaDetalle
    UI->>GW: 3. GET /api/v1/.../solicitudes/{codigoSolicitud}/detalle (Bearer JWT)
    GW->>MS: 4. Valida scope mas_despliegue:orden_compra_capex:read
    MS->>DB: 5. Ejecuta SELECT metadatos de obra y WBS PEP 2
    DB-->>MS: 6. Dataset de obra
    MS->>DB: 7. Ejecuta SELECT desglose de partidas de POs
    DB-->>MS: 8. Dataset de partidas valorizadas
    MS->>MS: 9. Consolida objeto DetalleSolicitudOcCapexDTO
    MS-->>GW: 10. 200 OK con JSON de detalle
    GW-->>UI: 11. Respuesta con datos
    UI->>UI: 12. Oculta spinner y renderiza tabDetalleObra y tabDetallePO
    UI-->>Gestor: 13. Presenta modal listo para auditoría
```

---

## 8. Estrategia de Testing y Calidad

### 8.1 Cobertura de Pruebas Unitarias e Integración
* **Pruebas Unitarias (JUnit 5 + Mockito):**
  * Validación del ensamblaje del DTO compuesto ante solicitudes con y sin partidas canceladas.
  * Manejo de excepciones ante solicitudes inexistentes (lanzamiento de `ResourceNotFoundException`).
* **Pruebas de Integración (Testcontainers + PostgreSQL):**
  * Verificación de la integridad de los joins relacionales sobre un esquema réplica.
  * Medición de latencia para solicitudes complejas con más de 150 partidas de POs ($< 150\text{ ms}$).
* **Pruebas de Frontend (Jasmine / Karma):**
  * Verificación del comportamiento del componente `DetalleSolicitudModalComponent` al cambiar de pestaña.
  * Renderizado correcto de badges semánticos en partidas canceladas.

---

## 9. Consideraciones de DevSecOps, Observabilidad y Despliegue

* **Contenerización:** Imagen Docker distroless (`gcr.io/distroless/java21-debian12`).
* **Aislamiento de Carga:** El enrutamiento de lectura se delega a las instancias réplica de Aurora PostgreSQL mediante configuración de DataSource Spring Boot (`readOnly = true`).
* **Manejo Seguro de Excepciones:** Prevención de exposición de stacktraces internos en las respuestas HTTP de error.

---

## 10. Matriz de Riesgos Técnicos y Mitigaciones

| Riesgo Técnico | Impacto | Probabilidad | Estrategia de Mitigación |
|---|:---:|:---:|---|
| **Latencia elevada por volumen masivo de partidas de POs** | Medio | Baja | Proyección DTO directa en JPA sin instanciar grafos pesados de entidades Hibernate. |
| **Petición concurrente con solicitud inexistente** | Bajo | Baja | Manejo estricto de HTTP 404 Not Found con mensaje tipificado `MSG-MAS-ADM-009`. |
| **Saturación de memoria por modales concurrentes** | Bajo | Baja | Cierre y destrucción reactiva del componente `MatDialog` liberando memoria DOM y Signals. |

---

## 11. Matriz de Trazabilidad Técnica (Legacy vs. To-Be)

| Componente Legacy (CodeIgniter PHP) | Microservicio To-Be (Spring Boot 3) | Capa Arquitectónica |
|---|---|---|
| `controllers/cf_certificacion/C_creacion_oc.php` | `DetalleSolicitudOcController.java` | Controlador REST |
| Método `getPtrsByHojaGestion()` | `GET /api/v1/.../solicitudes/{id}/detalle` | Endpoint Agregado |
| `M_creacion_oc::getPtrsByHojaGestion()` | `DetalleSolicitudRepository.java` | Consulta JPA Optimizada |
| Modal `#modalCertificarHG` | `DetalleSolicitudModalComponent` | Angular 18+ Standalone Dialog |
| Pestañas `#contTablaSiom` y `#tb_detalle_po` | `MatTabsModule` (`tabDetalleObra`, `tabDetallePO`) | Componentes UI Material |

