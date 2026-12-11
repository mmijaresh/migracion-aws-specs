---
id: "HU-FIJ-218"
title: "Especificación Técnica: Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-217"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
  - "RN-FIJ-025"
  - "RN-FIJ-057"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-218 — Especificación Técnica: Pre-Aprobación Transaccional, Reasignación Automática de PEP 2/Grafo y Habilitación Downstream

> **Módulo:** HubLean → Gestión VR → Bandeja de Pre-Aprobación (`/preAprob`)  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway · SAP ERP Integration  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la pre-aprobación transaccional se implementa bajo un patrón transaccional atómico ACID con orquestación hacia el motor de grafos SAP y persistencia relacional en Amazon Aurora PostgreSQL 16:

```
[ Frontend: Angular 18+ (SweetAlert2 Modal / Signals / Standalone) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                      OAuth2 / JWT Token Validation
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: PreAprobTransaccionalController
              ├── Security: SoDFilter & PreAuthorize (Permiso 12)
              ├── Service: PreAprobacionTransaccionalService
              │     ├── 1. Lock Pesimista: PlanObraPoRepository
              │     ├── 2. Mutación Estado: estado_po = 2 ('PRE-APROBADO')
              │     ├── 3. Cliente SAP: SapGrafoClient (Asignar PEP2/Grafo)
              │     ├── 4. Presupuesto: PresupuestoMaterialesService
              │     └── 5. Bitácora: LogPlanObraPoRepository (Insert Inmutable)
              └── TransactionManager: PlatformTransactionManager (ACID)
                                    │
                   ┌────────────────┴────────────────┐
                   ▼                                 ▼
      [ Amazon Aurora PostgreSQL 16 ]     [ SAP ERP / FastData (RFC) ]
      ├── planobra_po (Writer Instance)   └── getGrafoOnePTR (Asignar Grafo)
      └── log_planobra_po (Auditoría)
```

### Componentes Arquitecturales
- **Backend Runtime:** Java 21 LTS con Spring Boot 3.3.x y Virtual Threads (Project Loom) para ejecución concurrente desacoplada.
- **Gestión Transaccional:** `@Transactional(rollbackFor = Exception.class, isolation = Isolation.READ_COMMITTED)` con bloqueo pesimista `PESSIMISTIC_WRITE` para evitar condiciones de carrera concurrentes sobre la misma orden.
- **Integración ERP SAP:** Cliente REST / RFC resiliente (`SapGrafoClient`) con timeout de conexión de 3.5 segundos y reintentos automáticos (Spring Retry) con fallback transaccional rollback.
- **Persistencia Aurora PostgreSQL:** Instancia Writer de Amazon Aurora Serverless v2 PostgreSQL 16 para actualizaciones atómicas sobre `fija.planobra_po` e inserción directa en `fija.log_planobra_po`.
- **Frontend SPA:** Angular 18+ con modales interactivos en dos fases (Advertencia y Confirmación SweetAlert2), gestión de estado con Signals y remoción reactiva en grilla.

---

## 2. Seguridad, Autenticación y Matriz SoD

### 2.1 Matriz de Control de Acceso (RBAC / ABAC)
La transacción está protegida por el Permiso de Base de Datos ID `12` (`Bandeja Pre Aprob`).

| Perfil / Rol | Scope JWT Requerido | Permiso BD (ID) | Nivel de Atribución |
| :--- | :--- | :---: | :--- |
| `TERRITORIO_INGENIERIA_GESTOR` | `fija:preaprob:execute`, `fija:grafo:reassign` | `12` | Ejecutor Principal (RACI: A/R) |
| `TERRITORIO_INGENIERIA_SOPORTE` | `fija:preaprob:execute`, `fija:grafo:reassign` | `12` | Soporte Operativo Zonal (RACI: S) |
| `DESPLIEGUE_SOPORTE` | `fija:preaprob:execute`, `fija:grafo:reassign` | `12` | Soporte Transversal Despliegue (RACI: S) |
| `GESTOR DE OBRA` | `fija:preaprob:execute` | `12` | Gestor de Proyectos (RACI: A/R) |
| `ADMINISTRADOR` / `TI_SOPORTE` | `fija:admin:global`, `fija:admin:soporte` | `12` | Gobierno y Soporte N2 (RACI: C/S) |
| `CAP` | `fija:presupuesto:read` | `12` | Auditoría Presupuestal (RACI: C) |

### 2.2 Política SoD de Bloqueo a Contratas EECC (`SOD-FIJ-001`)
Conforme a `RN-GLO-002`:
- Perfiles de contratas colaboradoras (`JEFE DE OBRA EECC`, `TECNICO EECC`, `CONSULTOR COTIZACIONES` o claim `id_empresa_colab != null`) son interceptados perimetralmente en el API Gateway.
- El servidor emite un rechazo inmediato HTTP `403 Forbidden` (`MSG-FIJ-632`), impidiendo cualquier mutación de base de datos o llamada a SAP.

---

## 3. Especificación de Contrato OpenAPI 3.0

### Endpoint Oficial
`POST /api/v1/fija/gestion-vr/pre-aprobar`

### Definición OpenAPI 3.0 (YAML Contract)

```yaml
openapi: 3.0.3
info:
  title: API Microservicio Fija - Pre-Aprobación Transaccional de Materiales
  version: 1.0.0
  description: Servicio transaccional que eleva la PO a estado PRE-APROBADO, reasigna PEP 2 y Grafo SAP y asienta en bitácora.
paths:
  /api/v1/fija/gestion-vr/pre-aprobar:
    post:
      summary: Ejecuta la pre-aprobación atómica de una orden de materiales
      operationId: ejecutarPreAprobacion
      security:
        - BearerAuth: [fija:preaprob:execute, fija:grafo:reassign]
      parameters:
        - name: X-Correlation-Id
          in: header
          required: false
          schema:
            type: string
            format: uuid
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PreAprobacionRequest'
      responses:
        '200':
          description: Pre-aprobación completada satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PreAprobacionResponse'
        '400':
          description: Parámetros de petición malformados o inválidos
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Token no provisto o expirado (MSG-FIJ-631)
        '403':
          description: Acceso denegado por violación de SoD (MSG-FIJ-632)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '409':
          description: Conflicto de estado operativo (orden ya procesada o bloqueada)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '502':
          description: Error de integración con motor de grafos SAP (MSG-FIJ-634)
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '500':
          description: Error interno del servidor
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    PreAprobacionRequest:
      type: object
      required:
        - codigoPo
        - itemplan
      properties:
        codigoPo:
          type: string
          description: Código identificador de la orden de materiales
          example: "2020-011301193"
        itemplan:
          type: string
          description: Código único de obra (13 caracteres)
          example: "19-0111100492"

    PreAprobacionResponse:
      type: object
      required:
        - codigoPo
        - itemplan
        - estadoPo
        - pep2
        - grafo
        - mensaje
        - fechaTransaccion
      properties:
        codigoPo:
          type: string
          example: "2020-011301193"
        itemplan:
          type: string
          example: "19-0111100492"
        estadoPo:
          type: string
          example: "PRE-APROBADO"
        pep2:
          type: string
          example: "P-2020-0113-02"
        grafo:
          type: string
          example: "GR-994821"
        mensaje:
          type: string
          example: "Operacion Exitosa."
        fechaTransaccion:
          type: string
          format: date-time
          example: "2026-11-30T17:41:25Z"

    ProblemDetail:
      type: object
      required:
        - type
        - title
        - status
        - detail
      properties:
        type:
          type: string
          format: uri
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        instance:
          type: string
        codigoError:
          type: string
          example: "MSG-FIJ-634"
```

---

## 4. Modelo de Datos y Esquema DDL Relacional

El modelo relacional soporta la mutación de la orden y la bitácora inmutable en Amazon Aurora PostgreSQL 16:

```sql
-- ============================================================================
-- ESQUEMA DDL: MUTACIÓN Y AUDITORÍA DE PRE-APROBACIÓN
-- ============================================================================

-- Tabla de órdenes de trabajo (Cabecera)
ALTER TABLE fija.planobra_po 
    ADD COLUMN IF NOT EXISTS pep2 VARCHAR(30),
    ADD COLUMN IF NOT EXISTS grafo VARCHAR(30);

-- Tabla de historial inmutable de estados de la orden (Bitácora de Auditoría)
CREATE TABLE IF NOT EXISTS fija.log_planobra_po (
    id_log_po           BIGSERIAL PRIMARY KEY,
    codigo_po           VARCHAR(25) NOT NULL,
    itemplan            VARCHAR(20) NOT NULL,
    id_estado_po        INTEGER NOT NULL, -- Código 2: 'PRE-APROBADO'
    estado_descripcion  VARCHAR(50) NOT NULL DEFAULT 'PRE-APROBADO',
    id_usuario          VARCHAR(50) NOT NULL,
    nombre_usuario      VARCHAR(100) NOT NULL,
    fecha_registro      TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    controlador_origen  VARCHAR(50) NOT NULL DEFAULT 'BANDEJA PRE APROB',
    observacion         TEXT,
    
    CONSTRAINT fk_log_po_codigo FOREIGN KEY (codigo_po) REFERENCES fija.planobra_po (codigo_po)
);

-- Índices B-Tree optimizados para consultas de auditoría
CREATE INDEX IF NOT EXISTS idx_log_po_codigo_fecha 
    ON fija.log_planobra_po (codigo_po, fecha_registro DESC);

CREATE INDEX IF NOT EXISTS idx_log_po_itemplan 
    ON fija.log_planobra_po (itemplan);
```

---

## 5. Diagrama de Secuencia Técnico E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Angular SPA (SweetAlert Modal)
    participant APIGW as AWS API Gateway / WAF
    participant SecFilter as SoDSecurityFilter
    participant Controller as PreAprobTransaccionalController
    participant Service as PreAprobacionTransaccionalService
    participant RepoPo as PlanObraPoRepository
    participant SapClient as SapGrafoClient (ERP)
    participant RepoLog as LogPlanObraPoRepository
    participant DB as Amazon Aurora PostgreSQL (Writer)

    Gestor->>UI: Clic en 'Si, actualizar estado!' en mdlConfirmacionPreAprob
    UI->>UI: Activa spinner spnPreAprobacion y bloquea botones
    UI->>APIGW: POST /api/v1/fija/gestion-vr/pre-aprobar<br/>{ "codigoPo": "2020-011301193", "itemplan": "19-0111100492" }
    APIGW->>APIGW: Valida Token JWT y Scope 'fija:preaprob:execute'
    APIGW->>SecFilter: Inspección de claims SoD

    alt Intento de Acceso Contratista EECC (SOD-FIJ-001)
        SecFilter-->>APIGW: HTTP 403 Forbidden (MSG-FIJ-632)
        APIGW-->>UI: HTTP 403 Forbidden
        UI-->>Gestor: Despliega alerta de acceso no autorizado
    end

    SecFilter->>Controller: Forward Request Autorizada
    Controller->>Service: ejecutarPreAprobacion(request, userContext)
    
    rect rgb(240, 248, 255)
        Note over Service,DB: Transacción ACID (@Transactional rollbackFor=Exception)
        Service->>RepoPo: findByCodigoPoWithLock("2020-011301193")
        RepoPo->>DB: SELECT * FROM fija.planobra_po WHERE codigo_po = '2020-011301193' FOR UPDATE
        DB-->>RepoPo: PlanObraPoEntity (Lock Pesimista Adquirido)
        
        Service->>SapClient: reasignarPep2YGrafo("2020-011301193", "19-0111100492")
        alt Fallo en Motor SAP de Grafos
            SapClient-->>Service: GrafoAssociationException
            Service-->>Controller: Rollback Automático de Transacción
            Controller-->>APIGW: HTTP 502 Bad Gateway (MSG-FIJ-634)
            APIGW-->>UI: HTTP 502 Bad Gateway
            UI-->>Gestor: Notificación flotante: "Error al asociar Grafo"
        end
        SapClient-->>Service: SapGrafoResultDto (PEP2: "P-2020-0113-02", Grafo: "GR-994821")

        Service->>RepoPo: updateEstadoAndGrafo("2020-011301193", 2, "P-2020-0113-02", "GR-994821")
        RepoPo->>DB: UPDATE fija.planobra_po SET estado_po = 'Pre', pep2 = ..., grafo = ...
        
        Service->>RepoLog: insertLog(codigoPo, itemplan, 2, 'PRE-APROBADO', userId, userName)
        RepoLog->>DB: INSERT INTO fija.log_planobra_po ...
    end

    Service-->>Controller: PreAprobacionResponse ("Operacion Exitosa.")
    Controller-->>APIGW: HTTP 200 OK + JSON Payload
    APIGW-->>UI: HTTP 200 OK + JSON Payload
    
    UI->>UI: Cierra modal advertencia y abre mdlExitoPreAprob (Check Verde, "Operacion Exitosa.")
    Gestor->>UI: Presiona botón 'OK'
    UI->>UI: Remueve reactivamente la fila de la grilla /preAprob
    UI-->>Gestor: Vista actualizada y orden lista en Bandeja CAPEX (/liqui)
```

---

## 6. DTOs y Entidades (Java 21 Records & TypeScript Interfaces)

### 6.1 Backend DTOs (Java 21 Inmutable Records)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import jakarta.validation.constraints.NotBlank;
import java.time.LocalDateTime;

public final class PreAprobTransaccionalDto {

    private PreAprobTransaccionalDto() {}

    public record PreAprobacionRequest(
            @NotBlank(message = "El código de PO es obligatorio")
            @JsonProperty("codigoPo") String codigoPo,

            @NotBlank(message = "El ItemPlan es obligatorio")
            @JsonProperty("itemplan") String itemplan
    ) {}

    public record PreAprobacionResponse(
            @JsonProperty("codigoPo") String codigoPo,
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("estadoPo") String estadoPo,
            @JsonProperty("pep2") String pep2,
            @JsonProperty("grafo") String grafo,
            @JsonProperty("mensaje") String mensaje,
            @JsonProperty("fechaTransaccion") LocalDateTime fechaTransaccion
    ) {}
}
```

### 6.2 Frontend Interfaces (TypeScript 5.x)

```typescript
export interface PreAprobacionRequest {
  codigoPo: string;
  itemplan: string;
}

export interface PreAprobacionResponse {
  codigoPo: string;
  itemplan: string;
  estadoPo: string;
  pep2: string;
  grafo: string;
  mensaje: string;
  fechaTransaccion: string;
}
```

---

## 7. Estrategia de Manejo de Errores y Excepciones

Las excepciones técnicas y de negocio se normalizan conforme al estándar **RFC 7807 (Problem Details)**:

```java
package com.telefonica.fija.gestionvr.infrastructure.rest.advice;

import com.telefonica.fija.gestionvr.domain.exception.GrafoAssociationException;
import com.telefonica.fija.gestionvr.domain.exception.PoAlreadyProcessedException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import java.net.URI;
import java.time.Instant;

@RestControllerAdvice
public class PreAprobTransaccionalExceptionHandler {

    @ExceptionHandler(GrafoAssociationException.class)
    public ProblemDetail handleGrafoAssociation(GrafoAssociationException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.BAD_GATEWAY, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/grafo-association-failed"));
        problem.setTitle("Fallo de Reasignación de Grafo SAP");
        problem.setProperty("codigoError", "MSG-FIJ-634");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(PoAlreadyProcessedException.class)
    public ProblemDetail handlePoAlreadyProcessed(PoAlreadyProcessedException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/po-conflict"));
        problem.setTitle("Orden Ya Pre-Aprobada o Bloqueada");
        problem.setProperty("codigoError", "MSG-FIJ-601");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 8. Rendimiento, Concurrencia y Optimización Transaccional

1. **Bloqueo Pesimista Controlado (`PESSIMISTIC_WRITE`):** Previene que dos operadores pre-aprueben simultáneamente la misma PO de materiales en entornos de alta concurrencia.
2. **Timeout Estricto en Integración SAP:** La invocación hacia `SapGrafoClient` está limitada a 3.5 segundos con Circuit Breaker Resilience4j para evitar el agotamiento de conexiones JDBC HikariCP ante degradación del ERP central.
3. **Idempotencia Transaccional:** Si la orden ya posee `estado_po = 2` y cuenta con `pep2` y `grafo`, la transacción detecta el estado y responde exitosamente sin disparar nuevas llamadas redundantes a SAP.

---

## 9. Observabilidad, Métricas y Trazabilidad

- **Correlation ID:** Propagación de `X-Correlation-Id` en encabezados hacia SAP y logs estructurados JSON (`MDC` de Logback).
- **Métricas Prometheus / Micrometer:**
  - `fija_preaprob_tx_success_total`: Contador de pre-aprobaciones confirmadas con éxito.
  - `fija_preaprob_tx_failed_total`: Contador de fallas discriminadas por causa (`sap_error`, `db_error`).
  - `fija_preaprob_sap_duration_seconds`: Temporizador de latencia en la llamada a SAP.

---

## 10. Estrategia de Pruebas Automatizadas

| Tipo de Prueba | Framework / Herramienta | Alcance / Cobertura |
| :--- | :--- | :--- |
| **Unitaria (Backend)** | JUnit 5 + Mockito | Validación del servicio transaccional ante respuesta exitosa y fallas en SAP, asegurando rollback y propagación de excepciones. |
| **Integración (Backend)** | Testcontainers + WireMock | Prueba transaccional atómica real contra PostgreSQL 16 simulando el servicio SAP con WireMock para verificar inserción en `log_planobra_po`. |
| **Seguridad (Backend)** | Spring Security Test | Comprobación de rechazo perimetral HTTP 403 Forbidden para usuarios de contratas EECC. |
| **Componente (Frontend)** | Jasmine + Karma | Apertura y cierre de modales de advertencia y éxito, bloqueo de botones con spinner y remoción de fila reactiva. |
| **E2E (End-to-End)** | Playwright | Flujo completo: Clic en botón circular de la grilla, confirmación en modal SweetAlert, recepción de respuesta y verificación de desaparición de la fila. |

---

## 11. Implementación Frontend (Angular 18+)

### 11.1 Servicio Angular (`pre-aprob-transaccional.service.ts`)

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { PreAprobacionRequest, PreAprobacionResponse } from '../models/pre-aprob.interface';

@Injectable({
  providedIn: 'root'
})
export class PreAprobTransaccionalService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = `${environment.apiUrl}/api/v1/fija/gestion-vr/pre-aprobar`;

  public ejecutarPreAprobacion(payload: PreAprobacionRequest): Observable<PreAprobacionResponse> {
    return this.http.post<PreAprobacionResponse>(this.baseUrl, payload);
  }
}
```

### 11.2 Componente Standalone Modal SweetAlert2 (`modal-pre-aprob.component.ts`)

```typescript
import { Component, EventEmitter, Output, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { PreAprobTransaccionalService } from '../services/pre-aprob-transaccional.service';
import { PreAprobacionResponse } from '../models/pre-aprob.interface';

@Component({
  selector: 'app-modal-pre-aprob',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './modal-pre-aprob.component.html'
})
export class ModalPreAprobComponent {
  @Output() confirmSuccess = new EventEmitter<string>();
  @Output() closeModal = new EventEmitter<void>();

  private readonly service = inject(PreAprobTransaccionalService);

  public readonly isProcessing = signal<boolean>(false);
  public readonly showSuccessModal = signal<boolean>(false);
  public readonly currentPo = signal<string>('');
  public readonly currentItemplan = signal<string>('');

  public abrirAdvertencia(codigoPo: string, itemplan: string): void {
    this.currentPo.set(codigoPo);
    this.currentItemplan.set(itemplan);
    this.showSuccessModal.set(false);
  }

  public confirmarPreAprobacion(): void {
    this.isProcessing.set(true);

    this.service.ejecutarPreAprobacion({
      codigoPo: this.currentPo(),
      itemplan: this.currentItemplan()
    }).subscribe({
      next: (response: PreAprobacionResponse) => {
        this.isProcessing.set(false);
        this.showSuccessModal.set(true);
      },
      error: () => {
        this.isProcessing.set(false);
      }
    });
  }

  public onCerrarExito(): void {
    this.showSuccessModal.set(false);
    this.confirmSuccess.emit(this.currentPo());
  }

  public cancelar(): void {
    this.closeModal.emit();
  }
}
```
