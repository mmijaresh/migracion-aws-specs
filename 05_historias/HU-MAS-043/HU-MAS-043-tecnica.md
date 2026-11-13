---
id: HU-MAS-043
title: "Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-043 -- Especificación Técnica: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX con Imputación Contable y Gobernanza B2B

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/getBandejaSolOpexRobotDespliegue`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST de consulta analítica y filtrado multicriterio de solicitudes de **Orden de Compra bajo financiamiento OPEX** en estado de quiebre presupuestal (`flg_presupuesto_oc IN (1, 2, 3)`). La arquitectura garantiza alta eficiencia en **Amazon Aurora PostgreSQL** (aprovechando instancias Reader para balanceo de carga), soportando:

1. **Aislamiento Contable Estricto (OPEX vs CAPEX):** Proyección relacional de 26 columnas que integra la estructura contable de gasto operativo (`configuracion_contable_opex`, `linea_opex`) exponiendo Centro de Costos (CECO), Cuenta Contable, Área Funcional y denominación de la Línea OPEX, prohibiendo la mezcla con elementos PEP de inversión (`RN-MAS-010`).
2. **Filtrado Multicriterio Dinámico:** Ejecución de queries parametrizadas mediante Spring Data JPA Specifications o MyBatis/jOOQ con índices B-Tree compuestos sobre `planobra(flg_presupuesto_oc, id_subproyecto, id_promotor)`.
3. **Gobernanza de Datos B2B por Atributos (ABAC):** Inyección de cláusulas `WHERE` automáticas en el backend basadas en el claim `custom:b2b_access` (`VIEW_ONLY_B2B` o `VIEW_ALL_DATA_EXCEPT_B2B`), protegiendo la confidencialidad comercial de clientes corporativos (`RN-GLO-002`).
4. **Paginación y Ordenamiento Eficiente:** Paginación estandarizada por Spring Pageable con tiempos de respuesta sub-segundo ($p95 < 250\text{ ms}$).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(tblSolicitudesQuiebreOpex)"] -->|GET /api/v1/mas-despliegue/opex/quiebres| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Claims ABAC| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph QueryExecution ["Capa de Consulta Optimizada"]
        MS -->|Evaluar Claim custom:b2b_access| FilterLogic["Inyector de Filtros de Gobernanza B2B"]
        FilterLogic -->|SQL Relacional con Índices B-Tree| DBReader[("Amazon Aurora PostgreSQL 15+<br>(Reader Replica Instance)")]
        DBReader -->|JOIN planobra + orden_compra_solicitud + contable_opex| ResultSet["Dataset Paginado (26 Columnas)"]
    end
    
    ResultSet -->|DTO Mappings / Virtual Threads| MS
    MS -->|PageResponse<SolicitudQuiebreOpexDto>| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material Data Tables | Grilla reactiva con Signals, ordenamiento por columnas y filtros reactivos. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y Spring Data JPA. |
| **Persistencia Relacional** | Amazon Aurora PostgreSQL 15+ (Reader Replica) | Consultas analíticas en réplica de lectura para no sobrecargar el nodo Writer de mutaciones. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT, extracción segura de scopes y evaluación dinámica de atributos ABAC. |
| **Caché de Catálogos** | Caffeine / Spring Cache | Almacenamiento en memoria de catálogos estables (Gerencias, Promotores, Responsables) con TTL de 30 minutos. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:read`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Consulta y filtrado operativo.
  * `ROLE_SUPERVISOR_FINANZAS`: Supervisión global y consulta consolidada.
  * `ROLE_GESTOR_INTEGRATEL`: Consulta informativa de solo lectura.
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`
  * `custom:b2b_access`: Control de visibilidad de promotores B2B vs Residencial.
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d
  Accept: application/json
  ```

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Consulta de Quiebres OPEX
  version: 1.0.0
  description: Endpoint de consulta analítica y filtrado multicriterio de solicitudes de compra bajo gasto corriente en quiebre presupuestal.
paths:
  /api/v1/mas-despliegue/opex/quiebres:
    get:
      summary: Consulta paginada y filtrado de solicitudes en quiebre OPEX
      operationId: getBandejaQuiebresOpex
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_opex:read
      parameters:
        - name: X-Correlation-Id
          in: header
          required: true
          schema:
            type: string
            format: uuid
        - name: idGerencia
          in: query
          required: false
          schema:
            type: integer
        - name: idPromotor
          in: query
          required: false
          schema:
            type: integer
        - name: idResponsable
          in: query
          required: false
          schema:
            type: integer
        - name: page
          in: query
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          required: false
          schema:
            type: integer
            default: 25
        - name: sort
          in: query
          required: false
          schema:
            type: string
            default: "fechaQuiebre,desc"
      responses:
        '200':
          description: Consulta ejecutada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageResponseSolicitudQuiebreOpex'
        '401':
          description: Sesión expirada o token ausente (MSG-MAS-QBO-001)
        '403':
          description: Privilegios insuficientes (MSG-MAS-QBO-002)
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    PageResponseSolicitudQuiebreOpex:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SolicitudQuiebreOpexDto'
        page:
          type: integer
          example: 0
        size:
          type: integer
          example: 25
        totalElements:
          type: integer
          example: 142
        totalPages:
          type: integer
          example: 6
        last:
          type: boolean
          example: false
    SolicitudQuiebreOpexDto:
      type: object
      properties:
        itemplan:
          type: string
          example: "26-0009988112"
        codigoSolicitud:
          type: string
          example: "SOL-OPX-2026-00192"
        fechaQuiebre:
          type: string
          format: date-time
        gestor:
          type: string
          example: "INTEGRATEL"
        responsable:
          type: string
          example: "ALVARADO, CARLOS"
        usuarioQuiebre:
          type: string
          example: "SISTEMA_ROBOT"
        tipoTransaccion:
          type: string
          example: "CREACION_OC"
        estadoSolicitud:
          type: string
          example: "PENDIENTE_OC"
        gerencia:
          type: string
          example: "GERENCIA DESPLIEGUE MOVIL"
        promotor:
          type: string
          example: "PROMOTOR_B2B_LIMA"
        proyecto:
          type: string
          example: "PROYECTO FIBRA EMPRESARIAL"
        subproyecto:
          type: string
          example: "FTTH B2B URBANO"
        cm:
          type: string
          example: "CM-SUR-01"
        eecc:
          type: string
          example: "COBRA PERU S.A."
        ordenCompra:
          type: string
          nullable: true
          example: "4500098765"
        importeOc:
          type: number
          format: double
          example: 15420.50
        importeFinal:
          type: number
          format: double
          example: 15420.50
        lineaOpex:
          type: string
          example: "L-OPX-FTTH-2026"
        ceco:
          type: string
          example: "PE100458"
        cuentaContable:
          type: string
          example: "63110020"
        areaFuncional:
          type: string
          example: "AF_OPERACIONAL"
        motivoQuiebre:
          type: string
          example: "SIN SALDO LINEA OPEX"
        comentario:
          type: string
          example: "Costo de solicitud supera saldo disponible proyectado"
        ultimaFechaRegistroRobot:
          type: string
          format: date-time
        motivoRobot:
          type: string
          example: "DEFICIT_PRESUPUESTAL_OPEX"
        tieneActaPdf:
          type: boolean
          example: false
        flgPresupuestoOc:
          type: integer
          example: 1
```

### 3.2 DTOs de Backend (Java 21 Records)

```java
package com.telefonica.masdespliegue.adapter.in.web.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import java.time.Instant;
import java.util.List;

public final class SolicitudQuiebreOpexDto {

    private SolicitudQuiebreOpexDto() {}

    @Schema(description = "Detalle analítico de una solicitud de compra en quiebre OPEX")
    public record Response(
        String itemplan,
        String codigoSolicitud,
        Instant fechaQuiebre,
        String gestor,
        String responsable,
        String usuarioQuiebre,
        String tipoTransaccion,
        String estadoSolicitud,
        String gerencia,
        String promotor,
        String proyecto,
        String subproyecto,
        String cm,
        String eecc,
        String ordenCompra,
        Double importeOc,
        Double importeFinal,
        String lineaOpex,
        String ceco,
        String cuentaContable,
        String areaFuncional,
        String motivoQuiebre,
        String comentario,
        Instant ultimaFechaRegistroRobot,
        String motivoRobot,
        Boolean tieneActaPdf,
        Integer flgPresupuestoOc
    ) {}

    @Schema(description = "Contenedor de respuesta paginada")
    public record PageResponse<T>(
        List<T> content,
        int page,
        int size,
        long totalElements,
        int totalPages,
        boolean last
    ) {}
}
```

---

## 4. Lógica de Dominio y Query Optimizada en Aurora PostgreSQL

### 4.1 Servicio de Consulta y Filtros ABAC (Spring Boot 3 / Java 21)

```java
package com.telefonica.masdespliegue.application.service;

import com.telefonica.masdespliegue.adapter.in.web.dto.SolicitudQuiebreOpexDto;
import com.telefonica.masdespliegue.domain.port.out.QuiebreOpexQueryRepositoryPort;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class QuiebreOpexQueryService {

    private final QuiebreOpexQueryRepositoryPort queryRepositoryPort;

    @Transactional(readOnly = true)
    public SolicitudQuiebreOpexDto.PageResponse<SolicitudQuiebreOpexDto.Response> consultarQuiebresOpex(
            Integer idGerencia,
            Integer idPromotor,
            Integer idResponsable,
            String b2bAccessClaim,
            Pageable pageable) {

        log.info("Ejecutando consulta de quiebres OPEX con filtros - Gerencia: {}, Promotor: {}, Responsable: {}, B2B: {}",
                idGerencia, idPromotor, idResponsable, b2bAccessClaim);

        return queryRepositoryPort.buscarQuiebresOpex(idGerencia, idPromotor, idResponsable, b2bAccessClaim, pageable);
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Índices para Optimización de Consulta de Quiebres OPEX
-- =============================================================================

-- Índice compuesto para filtrado de quiebres por financiamiento OPEX
CREATE INDEX IF NOT EXISTS idx_planobra_quiebre_opex 
    ON obras_mas_despliegue.planobra (flg_presupuesto_oc, id_subproyecto, id_promotor)
 WHERE flg_presupuesto_oc IN (1, 2, 3);

-- Índice para acelerar los cruces de solicitudes de OC activas
CREATE INDEX IF NOT EXISTS idx_oc_solicitud_quiebre 
    ON obras_mas_despliegue.orden_compra_solicitud (itemplan, estado, fecha_quiebre DESC);

-- Índice sobre la tabla de imputaciones contables OPEX
CREATE INDEX IF NOT EXISTS idx_config_contable_subproyecto 
    ON obras_mas_despliegue.configuracion_contable_opex (id_subproyecto, id_linea_opex);
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as "Analista GETEC / Supervisor Finanzas"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Analista->>UI: "1. Accede a Bandeja Quiebres OPEX (/quiebres-opex)"
    UI->>Gateway: "2. GET /api/v1/mas-despliegue/catalogos/quiebres-opex (Bearer JWT)"
    Gateway->>Gateway: "3. Valida JWT & scope 'mas_despliegue:quiebres_opex:read'"
    Gateway->>MS: "4. Solicita catálogos con claims ABAC del usuario"
    MS->>DB: "5. Carga Gerencias, Promotores y Responsables"
    DB-->>MS: "6. Retorna catálogos"
    MS-->>UI: "7. Catálogos cargados (Aplica filtro B2B si corresponde)"
    
    Analista->>UI: "8. Selecciona filtros y pulsa 'Mostrar Bandeja'"
    UI->>UI: "9. Activa spinner de carga spnCargandoBandejaOpex"
    UI->>Gateway: "10. GET /api/v1/mas-despliegue/opex/quiebres?params... (Bearer JWT)"
    Gateway->>MS: "11. Reenvía consulta parametrizada"
    MS->>DB: "12. Consulta solicitudes en quiebre OPEX con 26 columnas contables"
    DB-->>MS: "13. Dataset relacional paginado"
    MS-->>Gateway: "14. HTTP 200 OK (PageResponse<SolicitudQuiebreOpexDto>)"
    Gateway-->>UI: "15. HTTP 200 OK JSON"
    UI->>UI: "16. Renderiza grilla tblSolicitudesQuiebreOpex y desactiva spinner"
    UI-->>Analista: "17. Muestra resultados y toast MSG-MAS-SUC-043"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebres_opex_query_duration_seconds`: Histograma de tiempo de respuesta de la consulta analítica ($p95 < 250\text{ ms}$).
* `mas_despliegue_quiebres_opex_records_returned`: Contador de registros de obras en quiebre retornados en cada petición.

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:12:00.104Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.QuiebreOpexQueryService",
  "correlationId": "a1b2c3d4-e5f6-4a5b-8c9d-0e1f2a3b4c5d",
  "userId": "ANALISTA_GETEC_03",
  "action": "QUERY_QUIEBRES_OPEX",
  "recordsFound": 142,
  "pageSize": 25,
  "pageNumber": 0,
  "executionTimeMs": 145
}
```

---

## 8. Estrategia de Resiliencia y Performance

1. **Balanceo de Carga a Réplicas de Lectura:** El microservicio utiliza un `RoutingDataSource` que direcciona todas las transacciones `@Transactional(readOnly = true)` hacia las instancias Aurora Reader, preservando la capacidad de escritura del nodo Writer.
2. **Paginación Controlada:** Tamaño máximo de página fijado en 100 registros (`@Max(100)`), impidiendo ataques de denegación de servicio por consultas masivas no controladas.
3. **Caché en Memoria de Catálogos:** Las entidades estables (Gerencias, Promotores y Estados) se almacenan en caché local Caffeine con refresco programado cada 30 minutos.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Datos cifrados en reposo en Aurora PostgreSQL mediante **AWS KMS** (CMK administrada).
2. **Gestión de Secretos:**
   - Credenciales administradas exclusivamente por **AWS Secrets Manager** con rotación automática cada 30 días.
3. **Pipelines CI/CD:**
   - Escaneo de seguridad estático SAST con SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Verificación de imagen OCI en AWS ECR antes del despliegue en Amazon EKS.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-043.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md)
  - Especificación funcional: [`HU-MAS-043-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043-funcional.md)
  - Visor funcional HTML: [`HU-MAS-043-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043-funcional.html)
  - Visor técnico HTML: [`HU-MAS-043-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043-tecnica.html)

