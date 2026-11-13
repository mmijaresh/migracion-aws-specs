---
id: HU-MAS-045
title: "Especificación Técnica: Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-045 -- Especificación Técnica: Inspección Modal y Selección Unívoca de Combinatorias de Línea OPEX con Saldos Proyectados

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/openModalLiberarSol`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST de consulta analítica y el subcomponente web interactivo para la inspección y selección unívoca de **combinatorias contables autorizadas** (Centro de Costos / CECO, Cuenta Contable, Área Funcional y Línea OPEX) asociadas a una obra en quiebre presupuestal OPEX. Ejecutado como parte del diálogo modal de liberación (`HU-MAS-044`), el servicio provee:

1. **Aislamiento de la Imputación Contable OPEX:** Proyección relacional de combinaciones autorizadas en `subproyecto_lineaopex_combinatoria` filtrando por el subproyecto y la fase activa de la obra (`RN-MAS-010`), prohibiendo la mezcla con elementos PEP de inversión.
2. **Cálculo de Disponibilidad Proyectada:** Evaluación en tiempo real del saldo disponible proyectado por Línea OPEX frente al costo requerido de la solicitud (`RN-MAS-022`), retornando la bandera booleana `tieneSaldoSuficiente`.
3. **Detección Dinámica de Modalidad:** Evalúa el indicador `sp.flg_reg_item_capex_opex` para instruir al frontend si debe renderizar la grilla de selección regular (`tblCombinatoriasOpex`) o desplegar el formulario de captura libre (`pnlModoManualContable`).
4. **Gobierno de Integridad de Certificación:** Detecta si la solicitud activa es de tipo certificación (`tipo_solicitud == 3`), en cuyo caso retorna `permiteCambioCuenta = false` para forzar en la UI la modalidad "SOLO LIBERAR".

```mermaid
flowchart TD
    Client["Angular 18+ Subcomponent<br>(tblCombinatoriasOpex)"] -->|GET /api/v1/.../{itemplan}/combinatorias| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph QueryLayer ["Capa de Consulta en Aurora PostgreSQL (Reader)"]
        MS -->|JOIN planobra + subproyecto + combinatorias| DBReader[("Amazon Aurora PostgreSQL 15+<br>(Reader Replica Instance)")]
        DBReader -->|Evaluar Fase y Calcular Saldos| ResultSet["Dataset de Combinatorias Contables"]
    end
    
    ResultSet -->|DTO Mapping con Virtual Threads| MS
    MS -->|CombinatoriasOpexResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Reactive Selection Subcomponent | Subcomponente reactivo integrado en MatDialog con selección unívoca y resaltado CSS. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`), arquitectura hexagonal y consultas `@Transactional(readOnly = true)`. |
| **Persistencia Relacional** | Amazon Aurora PostgreSQL 15+ (Reader Replica) | Consultas optimizadas en réplicas de lectura con índices B-Tree sobre subproyectos y fases. |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación de Bearer Token JWT y scope `mas_despliegue:quiebres_opex:read_combinatorias`. |
| **Caché en Memoria** | Caffeine / Spring Cache | Almacenamiento temporal de combinatorias por subproyecto con TTL de 15 minutos. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_opex:read_combinatorias`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Consulta operativa y selección contable.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Supervisión y aprobación presupuestal.
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "OPEX"`
* **Headers HTTP Obligatorios:**
  ```http
  Authorization: Bearer <jwt-token>
  X-Correlation-Id: c3d4e5f6-a7b8-4c9d-0e1f-2a3b4c5d6e7f
  Accept: application/json
  ```

---

## 3. Contratos de API REST (OpenAPI 3.0)

### 3.1 Especificación OpenAPI 3.0 YAML
```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Obras Más Despliegue - Consulta de Combinatorias OPEX
  version: 1.0.0
  description: Endpoint analítico para consultar las combinatorias contables autorizadas y saldos disponibles proyectados para una obra en quiebre OPEX.
paths:
  /api/v1/mas-despliegue/opex/quiebres/{itemplan}/combinatorias:
    get:
      summary: Consulta de combinatorias autorizadas por subproyecto y fase
      operationId: getCombinatoriasOpex
      security:
        - BearerAuth:
            - mas_despliegue:quiebres_opex:read_combinatorias
      parameters:
        - name: itemplan
          in: path
          required: true
          schema:
            type: string
            pattern: '^[0-9]{2}-[0-9]{10}$'
          example: "26-0003322114"
        - name: X-Correlation-Id
          in: header
          required: true
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: Combinatorias consultadas exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CombinatoriasOpexResponse'
        '403':
          description: Privilegios insuficientes (MSG-MAS-QBO-002)
        '404':
          description: Obra no encontrada (MSG-MAS-QBO-008)
        '500':
          description: Error interno del servidor
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    CombinatoriasOpexResponse:
      type: object
      properties:
        itemplan:
          type: string
          example: "26-0003322114"
        subproyecto:
          type: string
          example: "MANTENIMIENTO FO PLANTA EXTERNA"
        faseActiva:
          type: integer
          example: 2026
        modoManual:
          type: boolean
          example: false
        permiteCambioCuenta:
          type: boolean
          example: true
        combinatorias:
          type: array
          items:
            $ref: '#/components/schemas/CombinatoriaContableDto'
    CombinatoriaContableDto:
      type: object
      properties:
        idCombinatoria:
          type: integer
          example: 104
        ceco:
          type: string
          example: "PE102030"
        cuentaContable:
          type: string
          example: "6220101000"
        areaFuncional:
          type: string
          example: "1001"
        fase:
          type: integer
          example: 2026
        presupuesto:
          type: number
          format: double
          example: 150000.00
        disponibleProyectado:
          type: number
          format: double
          example: 45800.50
        idLineaOpex:
          type: integer
          example: 14
        denominacionLinea:
          type: string
          example: "MANTENIMIENTO_FO"
        tieneSaldoSuficiente:
          type: boolean
          example: true
```

### 3.2 DTOs de Backend (Java 21 Records)

```java
package com.telefonica.masdespliegue.adapter.in.web.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import java.util.List;

public final class CombinatoriasOpexDto {

    private CombinatoriasOpexDto() {}

    @Schema(description = "Detalle de una combinatoria contable autorizada")
    public record Item(
        Integer idCombinatoria,
        String ceco,
        String cuentaContable,
        String areaFuncional,
        Integer fase,
        Double presupuesto,
        Double disponibleProyectado,
        Integer idLineaOpex,
        String denominacionLinea,
        Boolean tieneSaldoSuficiente
    ) {}

    @Schema(description = "Respuesta del subcomponente de combinatorias para un Itemplan")
    public record Response(
        String itemplan,
        String subproyecto,
        Integer faseActiva,
        Boolean modoManual,
        Boolean permiteCambioCuenta,
        List<Item> combinatorias
    ) {}
}
```

---

## 4. Lógica de Dominio y Consulta en Aurora PostgreSQL

### 4.1 Servicio de Dominio (Spring Boot 3 / Java 21)

```java
package com.telefonica.masdespliegue.application.service;

import com.telefonica.masdespliegue.adapter.in.web.dto.CombinatoriasOpexDto;
import com.telefonica.masdespliegue.domain.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.domain.port.out.CombinatoriasOpexRepositoryPort;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Slf4j
@Service
@RequiredArgsConstructor
public class CombinatoriasOpexService {

    private final CombinatoriasOpexRepositoryPort combinatoriasRepositoryPort;

    @Transactional(readOnly = true)
    @Cacheable(value = "combinatoriasOpex", key = "#itemplan")
    public CombinatoriasOpexDto.Response consultarCombinatoriasPorItemplan(String itemplan) {
        log.info("Consultando combinatorias contables autorizadas para Itemplan: {}", itemplan);

        return combinatoriasRepositoryPort.obtenerCombinatoriasPorItemplan(itemplan)
                .orElseThrow(() -> new ResourceNotFoundException("MSG-MAS-QBO-008", "No se encontró el Itemplan: " + itemplan));
    }
}
```

---

## 5. Modelo de Datos Físico (DDL PostgreSQL)

```sql
-- =============================================================================
-- DDL TARGET: Amazon Aurora PostgreSQL 15+ (Esquema: obras_mas_despliegue)
-- Catálogo de Combinatorias Contables de Gasto Corriente por Subproyecto y Fase
-- =============================================================================

CREATE TABLE IF NOT EXISTS obras_mas_despliegue.subproyecto_lineaopex_combinatoria (
    id_combinatoria              SERIAL PRIMARY KEY,
    id_subproyecto               INTEGER NOT NULL,
    id_fase                      INTEGER NOT NULL,
    ceco                         VARCHAR(10) NOT NULL,
    cuenta_contable              VARCHAR(20) NOT NULL,
    area_funcional               VARCHAR(10) NOT NULL,
    id_linea_opex                INTEGER NOT NULL,
    fase                         INTEGER NOT NULL,
    monto_presupuesto            NUMERIC(15,2) NOT NULL DEFAULT 0.00,
    monto_disponible_proyectado  NUMERIC(15,2) NOT NULL DEFAULT 0.00,
    estado_activo                BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion               TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_combinatoria_subproyecto FOREIGN KEY (id_subproyecto)
        REFERENCES obras_mas_despliegue.subproyecto (id_subproyecto) ON DELETE RESTRICT,
    CONSTRAINT fk_combinatoria_lineaopex FOREIGN KEY (id_linea_opex)
        REFERENCES obras_mas_despliegue.linea_opex (id_linea_opex) ON DELETE RESTRICT
);

-- Índices de consulta y rendimiento
CREATE INDEX IF NOT EXISTS idx_subproyecto_fase_combinatoria 
    ON obras_mas_despliegue.subproyecto_lineaopex_combinatoria (id_subproyecto, id_fase, estado_activo);

CREATE INDEX IF NOT EXISTS idx_combinatoria_linea_saldo 
    ON obras_mas_despliegue.subproyecto_lineaopex_combinatoria (id_linea_opex, monto_disponible_proyectado);

COMMENT ON TABLE obras_mas_despliegue.subproyecto_lineaopex_combinatoria IS 
'Catálogo autorizado de combinaciones contables y saldos proyectados de gasto corriente por subproyecto y fase (RN-MAS-010, RN-MAS-022)';
```

---

## 6. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as "Analista GETEC / Finanzas"
    participant Modal as "Modal Liberar (Angular 18+)"
    participant SubComponent as "Subcomponente Combinatorias"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Analista->>Modal: "1. Abre modal de liberación para Itemplan"
    Modal->>SubComponent: "2. Inicializa subcomponente con Itemplan"
    SubComponent->>Gateway: "3. GET /api/v1/.../{itemplan}/combinatorias (Bearer JWT)"
    Gateway->>Gateway: "4. Valida JWT & scope 'mas_despliegue:quiebres_opex:read_combinatorias'"
    Gateway->>MS: "5. Reenvía petición"
    activate MS
    MS->>DB: "6. Consulta combinatorias autorizadas y saldos proyectados de la fase"
    DB-->>MS: "7. Dataset de combinatorias contables"
    MS-->>Gateway: "8. HTTP 200 OK (CombinatoriasOpexResponse)"
    deactivate MS
    Gateway-->>SubComponent: "9. HTTP 200 OK JSON"
    SubComponent->>SubComponent: "10. Renderiza tblCombinatoriasOpex con semáforo de saldos"
    Analista->>SubComponent: "11. Marca checkbox de combinatoria con saldo"
    SubComponent->>SubComponent: "12. Resalta fila en verde y desmarca las demás"
    SubComponent-->>Modal: "13. Emite evento con CECO, Cuenta, AF e idLineaOpex"
    Modal-->>Analista: "14. Formulario listo para confirmar liberación"
```

---

## 7. Observabilidad, Métricas y Trazabilidad

### 7.1 Métricas Prometeus / Micrometer
* `mas_despliegue_quiebre_combinatorias_query_duration_seconds`: Histograma de tiempo de respuesta de la consulta analítica ($p95 < 150\text{ ms}$).
* `mas_despliegue_quiebre_combinatorias_cache_hits_total`: Contador de aciertos en caché para catálogos de combinatorias por subproyecto.

### 7.2 Structured Logging y Correlación
```json
{
  "timestamp": "2026-11-11T15:20:00.089Z",
  "level": "INFO",
  "logger": "com.telefonica.masdespliegue.application.service.CombinatoriasOpexService",
  "correlationId": "c3d4e5f6-a7b8-4c9d-0e1f-2a3b4c5d6e7f",
  "userId": "ANALISTA_GETEC_03",
  "itemplan": "26-0003322114",
  "combinatoriasEncontradas": 4,
  "modoManual": false,
  "permiteCambioCuenta": true,
  "executionTimeMs": 42
}
```

---

## 8. Estrategia de Resiliencia y Caching

1. **Caché en Memoria con Caffeine:** Los catálogos de combinatorias por subproyecto y fase se almacenan en memoria con un TTL de 15 minutos, reduciendo en un 80% las lecturas sobre Aurora Reader.
2. **Fallback Reactivo en UI:** Si la llamada al servicio de combinatorias falla, el subcomponente expone un botón de reintento local sin forzar el cierre del modal de liberación principal.

---

## 9. Lineamientos DevSecOps y Gobernanza CoE

1. **Seguridad y Cifrado:**
   - La comunicación cliente-servidor está forzada a **TLS 1.3**.
   - Datos cifrados en reposo en Aurora PostgreSQL mediante **AWS KMS** (CMK administrada).
2. **Gestión de Secretos:**
   - Conexiones y parámetros inyectados mediante **AWS Secrets Manager**.
3. **Pipelines CI/CD:**
   - Análisis de seguridad estático SAST con SonarQube (Quality Gate estricto: Cobertura > 85%, 0 vulnerabilidades bloqueantes).
   - Escaneo de contenedor en AWS ECR antes del despliegue en Amazon EKS.

---

## 10. Trazabilidad Técnica e Integración Continua

* **Microservicio:** `ms-obras-mas-despliegue`
* **Rama Git:** `feature/HI-mas-despliegue`
* **Entregables:**
  - Código unificado: [`HU-MAS-045.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045.md)
  - Especificación funcional: [`HU-MAS-045-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045-funcional.md)
  - Visor funcional HTML: [`HU-MAS-045-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045-funcional.html)
  - Visor técnico HTML: [`HU-MAS-045-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-045/HU-MAS-045-tecnica.html)

