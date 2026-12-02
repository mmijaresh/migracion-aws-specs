---
id: "HU-FIJ-219"
title: "Especificación Técnica: Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETSOLICITUDVR"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-solicitud_gestion_vr.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-212"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-023"
  - "RN-FIJ-074"
  - "RN-FIJ-075"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-219 — Especificación Técnica: Consulta de ItemPlan, Filtrado de PTRs Aprobadas con VR y Autocompletado Logístico con Bloqueo Preventivo

> **Módulo:** HubLean → Gestión VR → Solicitud VR (`/getSolicitudVR`)  
> **Flujo Origen:** `FL-FIJ-RT-GETSOLICITUDVR`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura técnica para la consulta reactiva y autocompletado logístico en la consola de Solicitud VR se implementa bajo un esquema desacoplado y optimizado para operaciones read-only de baja latencia:

```
[ Frontend: Angular 18+ (Signals / Debounce / Reactive Forms) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                    OAuth2 / JWT Token Validation (ABAC)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: SolicitudVrItemplanController
              ├── Security: EeccMultiTenantFilter (RN-GLO-002)
              ├── Service: SolicitudVrItemplanService
              │     ├── 1. Validar Trámite Pendiente (RN-FIJ-074)
              │     ├── 2. Filtrar PTRs Aprobadas con VR (RN-FIJ-023)
              │     └── 3. Resolver Centro PR02 y Almacén (RN-FIJ-075)
              └── Repository: PlanObraPoRepository & AlmacenCentroRepository
                                    │
                        Spring Data JPA / HikariCP
                                    ▼
       [ Amazon Aurora PostgreSQL 16 (Serverless v2 Reader) ]
          ├── planobra_po (Órdenes y Vales de Reserva)
          ├── solicitud_vale_reserva (Control de Concurrencia)
          └── catalogo_almacen_centro (Resolución Logística)
```

### Componentes Arquitecturales
- **Backend Runtime:** Java 21 LTS sobre Spring Boot 3.3.x, aprovechando Virtual Threads (Loom) para despachar concurrentemente las consultas automáticas de ItemPlan sin saturación de I/O.
- **Frontend SPA:** Angular 18+ con Signals reactivos y operador RxJS `debounceTime(400)` sobre el input `txtItemplan`, permitiendo una consulta instantánea y limpia sin botón interactivo de búsqueda.
- **Base de Datos:** Amazon Aurora PostgreSQL 16 Serverless v2 con consultas `@Transactional(readOnly = true)` enrutadas a réplicas de lectura (Reader Endpoint).
- **Seguridad Perimetral:** AWS WAF v2 + AWS API Gateway validando claims JWT (`custom:eecc_id == itemplan.eecc_id`) para aislamiento estricto de contratas colaboradoras.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

### 2.1 Matriz de Control de Acceso (RBAC / ABAC)
El acceso al endpoint está gobernado por el Permiso de Base de Datos ID `125` (`getSolicitudVR`).

| Perfil / Rol | Scope JWT Requerido | Permiso BD (ID) | Nivel de Acceso | Validación de Tenencia (ABAC) |
| :--- | :--- | :---: | :--- | :--- |
| `TERRITORIO_INGENIERIA_CONTRATAS` | `fija:vr:request:create`, `fija:materiales:read` | `125` | Operador Principal | Exclusivo sobre ItemPlans donde `custom:eecc_id == itemplan.eecc_id`. |
| `TERRITORIO_INGENIERIA_GESTOR` | `fija:vr:request:create`, `fija:materiales:read` | `125` | Supervisión TDP | Acceso nacional irrestricto sobre cualquier contrata. |
| `TERRITORIO_PEX_GESTOR` | `fija:materiales:read` | `125` | Consulta PEX | Supervisión técnica de obras de Planta Externa. |
| `Soporte (Zonal / Despliegue)` | `fija:materiales:read` | `125` | Soporte Operativo | Consulta y asistencia ante incidencias en catálogos. |

### 2.2 Política de Aislamiento de Contratas (`RN-GLO-002`)
1. El backend extrae el claim `custom:eecc_id` del token JWT verificado.
2. Si el usuario pertenece a una contrata (`TERRITORIO_INGENIERIA_CONTRATAS`), la consulta verifica que el `id_empresa_colab` del ItemPlan coincida exactamente con el de la sesión.
3. Si el usuario intenta consultar un ItemPlan foráneo, el microservicio aborta la petición retornando HTTP `403 Forbidden` (`MSG-GLO-002`), registrando un evento de seguridad en CloudWatch.

---

## 3. Especificación de Contrato OpenAPI 3.0

### Endpoints Oficiales
1. `GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/validacion-previa`  
   *Comprueba si el ItemPlan registra una solicitud previa pendiente en validación (`RN-FIJ-074`).*
2. `GET /api/v1/fija/gestion-vr/itemplans/{itemplan}/ptrs-aprobadas`  
   *Retorna las órdenes de materiales en estado "Aprobado" con VR de 7 dígitos y metadatos logísticos.*

### Definición OpenAPI 3.0 (YAML Contract)

```yaml
openapi: 3.0.3
info:
  title: API Microservicio Fija - Consulta y Autocompletado Solicitud VR
  version: 1.0.0
  description: Servicio de consulta reactiva de ItemPlan, validación de concurrencia y autocompletado logístico para Solicitud de VR.
paths:
  /api/v1/fija/gestion-vr/itemplans/{itemplan}/validacion-previa:
    get:
      summary: Valida si el ItemPlan tiene solicitudes VR pendientes de validación
      operationId: validarSolicitudPendiente
      security:
        - BearerAuth: [fija:vr:request:create]
      parameters:
        - name: itemplan
          in: path
          required: true
          schema:
            type: string
            example: "26-7987999620"
        - name: X-Correlation-Id
          in: header
          required: false
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: Evaluación completada satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ValidacionPreviaResponse'
        '403':
          description: Acceso denegado por violación de tenencia EECC (MSG-GLO-002)
        '404':
          description: ItemPlan no encontrado

  /api/v1/fija/gestion-vr/itemplans/{itemplan}/ptrs-aprobadas:
    get:
      summary: Recupera las PTRs de materiales aprobadas con VR y metadatos logísticos
      operationId: getPtrsAprobadasConVr
      security:
        - BearerAuth: [fija:vr:request:create]
      parameters:
        - name: itemplan
          in: path
          required: true
          schema:
            type: string
            example: "26-7987999620"
      responses:
        '200':
          description: Listado de órdenes elegibles y metadatos logísticos autocompletados
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/InfoItemplanPtrsResponse'
        '404':
          description: No se encontraron órdenes aprobadas con VR (MSG-FIJ-642)

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    ValidacionPreviaResponse:
      type: object
      required:
        - itemplan
        - tieneSolicitudPendiente
        - codigoSolicitudPendiente
      properties:
        itemplan:
          type: string
          example: "26-7987999620"
        tieneSolicitudPendiente:
          type: boolean
          example: false
        codigoSolicitudPendiente:
          type: string
          nullable: true
          example: null
        mensajeBloqueo:
          type: string
          nullable: true
          example: "TIENE SOLICITUD PENDIENTE DE VALIDACIÓN EN \"BANDEJA SOLICITUD VALE RESERVA\"."

    InfoItemplanPtrsResponse:
      type: object
      required:
        - itemplan
        - eecc
        - jefatura
        - centro
        - almacen
        - ptrs
      properties:
        itemplan:
          type: string
          example: "26-7987999620"
        eecc:
          type: string
          example: "DOMINION"
        jefatura:
          type: string
          example: "AREQUIPA"
        centro:
          type: string
          description: Centro logístico fijo determinístico
          example: "PR02"
        almacen:
          type: string
          description: Almacén asignado determinísticamente
          example: "BD30"
        ptrs:
          type: array
          items:
            $ref: '#/components/schemas/PtrAprobadaItem'

    PtrAprobadaItem:
      type: object
      required:
        - ptr
        - vr
        - area
        - etiquetaVisual
      properties:
        ptr:
          type: string
          example: "2026-700100030"
        vr:
          type: string
          description: Código de Vale de Reserva de 7 dígitos numéricos
          example: "6020036"
        area:
          type: string
          example: "FO"
        etiquetaVisual:
          type: string
          example: "2026-700100030 (FO)"
```

---

## 4. Modelo de Datos y Esquema DDL Relacional

El modelo relacional en Amazon Aurora PostgreSQL 16 vincula las órdenes de compra con el control de solicitudes y la matriz de almacenes:

```sql
-- ============================================================================
-- ESQUEMA DDL: CONSULTA LOGÍSTICA Y CONTROL DE CONCURRENCIA SOLICITUD VR
-- ============================================================================

-- Tabla de catálogo maestro de almacenes por EECC y Jefatura (Centro PR02)
CREATE TABLE IF NOT EXISTS fija.catalogo_almacen_centro (
    id_catalogo_almacen BIGSERIAL PRIMARY KEY,
    centro              VARCHAR(10) NOT NULL DEFAULT 'PR02',
    id_empresa_colab    INTEGER NOT NULL,
    id_jefatura         INTEGER NOT NULL,
    codigo_almacen      VARCHAR(10) NOT NULL, -- ej. 'BD30'
    descripcion_almacen VARCHAR(100),
    activo              BOOLEAN NOT NULL DEFAULT TRUE,
    
    CONSTRAINT uq_centro_eecc_jefatura UNIQUE (centro, id_empresa_colab, id_jefatura),
    CONSTRAINT fk_cac_eecc FOREIGN KEY (id_empresa_colab) REFERENCES fija.empresa_colab (id_empresa_colab)
);

-- Índices B-Tree optimizados para respuesta P95 < 80ms
CREATE INDEX IF NOT EXISTS idx_po_itemplan_estado_vr 
    ON fija.planobra_po (itemplan, estado_po, vr) 
    WHERE estado_po = 'Aprobado';

CREATE INDEX IF NOT EXISTS idx_svr_itemplan_pendiente 
    ON fija.solicitud_vale_reserva (itemplan, estado_validacion) 
    WHERE estado_validacion = 'PENDIENTE';
```

---

## 5. Diagrama de Secuencia Técnico E2E

```mermaid
sequenceDiagram
    autonumber
    actor EECC as Usuario EECC (Contrata)
    participant UI as Angular SPA (/getSolicitudVR)
    participant APIGW as AWS API Gateway / WAF
    participant SecFilter as EeccMultiTenantFilter
    participant Controller as SolicitudVrItemplanController
    participant Service as SolicitudVrItemplanService
    participant RepoPo as PlanObraPoRepository
    participant RepoSvr as SolicitudValeReservaRepository
    participant DB as Amazon Aurora PostgreSQL (Reader)

    EECC->>UI: Digita ItemPlan "26-7987999620" en txtItemplan (Sin botón de búsqueda)
    UI->>UI: debounceTime(400ms) tras completar longitud
    UI->>APIGW: GET /api/v1/fija/gestion-vr/itemplans/26-7987999620/validacion-previa
    APIGW->>SecFilter: Validar Scope 'fija:vr:request:create' y Tenencia EECC

    alt Violación de Tenencia EECC (RN-GLO-002)
        SecFilter-->>APIGW: HTTP 403 Forbidden (MSG-GLO-002)
        APIGW-->>UI: HTTP 403 Forbidden
        UI-->>EECC: Alerta: "Acceso no autorizado sobre este ItemPlan"
    end

    SecFilter->>Controller: Forward Request
    Controller->>Service: validarSolicitudPendiente("26-7987999620")
    Service->>RepoSvr: existsPendienteByItemplan("26-7987999620")
    RepoSvr->>DB: SELECT COUNT(1) FROM fija.solicitud_vale_reserva WHERE itemplan = '26-7987999620' AND estado_validacion = 'PENDIENTE'
    DB-->>RepoSvr: Conteo = 1 (Tiene solicitud previa en trámite)

    alt Solicitud VR Pendiente Detectada (RN-FIJ-074)
        Service-->>Controller: ValidacionPreviaResponse (tieneSolicitudPendiente = true)
        Controller-->>UI: HTTP 200 OK (tieneSolicitudPendiente = true, MSG-FIJ-641)
        UI->>UI: Despliega SweetAlert mdlAlertaBloqueoVr con MSG-FIJ-641
        UI-->>EECC: Muestra modal bloqueante con botón 'OK'
    end

    Note over Service,DB: Si no tiene pendientes, consulta PTRs y metadatos logísticos
    UI->>APIGW: GET /api/v1/fija/gestion-vr/itemplans/26-7987999620/ptrs-aprobadas
    Controller->>Service: getPtrsAprobadasConVr("26-7987999620")
    Service->>RepoPo: findPtrsAprobadasConVr("26-7987999620")
    RepoPo->>DB: SELECT po.codigo_po, po.vr, po.area_material, ec.razon_social, j.nombre FROM fija.planobra_po po ... WHERE po.itemplan = '26-7987999620' AND po.estado_po = 'Aprobado' AND po.vr ~ '^[0-9]{7}$'
    DB-->>RepoPo: List<PtrAprobadaProjection>
    Service->>DB: SELECT codigo_almacen FROM fija.catalogo_almacen_centro WHERE centro = 'PR02' AND id_empresa_colab = :eecc AND id_jefatura = :jefatura
    DB-->>Service: Almacén = "BD30"

    Service-->>Controller: InfoItemplanPtrsResponse
    Controller-->>UI: HTTP 200 OK + JSON Payload
    UI->>UI: Habilita cboPtr con "2026-700100030 (FO)"
    EECC->>UI: Selecciona la orden en cboPtr
    UI->>UI: Autocompleta lblVr (6020036), lblEecc (DOMINION), lblJefatura (AREQUIPA), lblCentro (PR02), lblAlmacen (BD30)
    UI->>UI: Despliega grilla inferior de materiales para la obra (HU-FIJ-220)
    UI-->>EECC: Vista lista para formulación de materiales
```

---

## 6. DTOs y Entidades (Java 21 Records & TypeScript Interfaces)

### 6.1 Backend DTOs (Java 21 Inmutable Records)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.util.List;

public final class SolicitudVrItemplanDto {

    private SolicitudVrItemplanDto() {}

    public record ValidacionPreviaResponse(
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("tieneSolicitudPendiente") boolean tieneSolicitudPendiente,
            @JsonProperty("codigoSolicitudPendiente") String codigoSolicitudPendiente,
            @JsonProperty("mensajeBloqueo") String mensajeBloqueo
    ) {}

    public record InfoItemplanPtrsResponse(
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("eecc") String eecc,
            @JsonProperty("jefatura") String jefatura,
            @JsonProperty("centro") String centro,
            @JsonProperty("almacen") String almacen,
            @JsonProperty("ptrs") List<PtrAprobadaItemDto> ptrs
    ) {}

    public record PtrAprobadaItemDto(
            @JsonProperty("ptr") String ptr,
            @JsonProperty("vr") String vr,
            @JsonProperty("area") String area,
            @JsonProperty("etiquetaVisual") String etiquetaVisual
    ) {}
}
```

### 6.2 Frontend Interfaces (TypeScript 5.x)

```typescript
export interface ValidacionPreviaResponse {
  itemplan: string;
  tieneSolicitudPendiente: boolean;
  codigoSolicitudPendiente: string | null;
  mensajeBloqueo: string | null;
}

export interface InfoItemplanPtrsResponse {
  itemplan: string;
  eecc: string;
  jefatura: string;
  centro: string;
  almacen: string;
  ptrs: PtrAprobadaItem[];
}

export interface PtrAprobadaItem {
  ptr: string;
  vr: string;
  area: string;
  etiquetaVisual: string;
}
```

---

## 7. Estrategia de Manejo de Errores y Excepciones

Conforme al estándar **RFC 7807 (Problem Details)**:

```java
package com.telefonica.fija.gestionvr.infrastructure.rest.advice;

import com.telefonica.fija.gestionvr.domain.exception.PendingVrException;
import com.telefonica.fija.gestionvr.domain.exception.NoPtrsAprobadasException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import java.net.URI;
import java.time.Instant;

@RestControllerAdvice
public class SolicitudVrExceptionHandler {

    @ExceptionHandler(PendingVrException.class)
    public ProblemDetail handlePendingVr(PendingVrException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/pending-vr-conflict"));
        problem.setTitle("Solicitud VR Previa en Validación");
        problem.setProperty("codigoError", "MSG-FIJ-641");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(NoPtrsAprobadasException.class)
    public ProblemDetail handleNoPtrs(NoPtrsAprobadasException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/no-ptrs-aprobadas"));
        problem.setTitle("Sin Órdenes Elegibles con VR");
        problem.setProperty("codigoError", "MSG-FIJ-642");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 8. Rendimiento, Caching y Optimización de Consultas

1. **Debounce en Cliente:** Angular aplica un operador `debounceTime(400)` sobre el control reactivo `txtItemplan`, evitando consultas prematuras mientras el usuario escribe o copia el código.
2. **Caché en Memoria para Almacén/Centro:** El catálogo `catalogo_almacen_centro` se almacena en caché Redis/Caffeine con TTL de 24 horas, ya que la relación EECC x Jefatura $\rightarrow$ Almacén en PR02 es determinística y de baja volatilidad.
3. **Índices Parciales B-Tree:** La consulta en `planobra_po` se encuentra indexada con predicados parciales (`WHERE estado_po = 'Aprobado'`), asegurando que la búsqueda ejecute en menos de 10 ms en PostgreSQL Aurora.

---

## 9. Observabilidad, Métricas y Trazabilidad

- **Correlation ID:** Encabezado `X-Correlation-Id` inyectado en el MDC para trazas homogéneas en CloudWatch Logs y OpenTelemetry.
- **Métricas Micrometer:**
  - `fija_solicitud_vr_itemplan_queries_total`: Contador de consultas automáticas por contrata.
  - `fija_solicitud_vr_locks_total`: Contador de bloqueos preventivos por solicitud pendiente (`MSG-FIJ-641`).
  - `fija_solicitud_vr_no_ptrs_total`: Contador de ItemPlans sin PTRs aprobadas.

---

## 10. Estrategia de Pruebas Automatizadas

| Tipo de Prueba | Framework / Herramienta | Alcance / Cobertura |
| :--- | :--- | :--- |
| **Unitaria (Backend)** | JUnit 5 + Mockito | Validación del servicio ante ItemPlan con solicitudes pendientes, sin PTRs aprobadas y resolución correcta de Centro PR02 / Almacén. |
| **Integración (Backend)** | Testcontainers + PostgreSQL | Verificación de queries con índices parciales y filtrado estricto por formato de VR de 7 dígitos (`^[0-9]{7}$`). |
| **Seguridad (Backend)** | Spring Security Test | Comprobación de que contratas no pueden consultar ItemPlans ajenos (HTTP 403 Forbidden). |
| **Componente (Frontend)** | Jasmine + Karma | Prueba del debounce en `txtItemplan`, autocompletado en solo lectura y apertura de modal bloqueante. |
| **E2E (End-to-End)** | Playwright | Flujo completo: Ingreso de ItemPlan, verificación de ausencia de botón de búsqueda, selección de orden y verificación de campos autocompletados. |

---

## 11. Implementación Frontend (Angular 18+)

### 11.1 Servicio Angular (`solicitud-vr-itemplan.service.ts`)

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { ValidacionPreviaResponse, InfoItemplanPtrsResponse } from '../models/solicitud-vr.interface';

@Injectable({
  providedIn: 'root'
})
export class SolicitudVrItemplanService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = `${environment.apiUrl}/api/v1/fija/gestion-vr/itemplans`;

  public validarSolicitudPendiente(itemplan: string): Observable<ValidacionPreviaResponse> {
    return this.http.get<ValidacionPreviaResponse>(`${this.baseUrl}/${itemplan}/validacion-previa`);
  }

  public getPtrsAprobadas(itemplan: string): Observable<InfoItemplanPtrsResponse> {
    return this.http.get<InfoItemplanPtrsResponse>(`${this.baseUrl}/${itemplan}/ptrs-aprobadas`);
  }
}
```

### 11.2 Componente Standalone Angular (`cabecera-solicitud-vr.component.ts`)

```typescript
import { Component, OnInit, inject, signal, effect } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup, Validators } from '@angular/forms';
import { debounceTime, distinctUntilChanged, filter, switchMap } from 'rxjs/operators';
import { SolicitudVrItemplanService } from '../services/solicitud-vr-itemplan.service';
import { PtrAprobadaItem, InfoItemplanPtrsResponse } from '../models/solicitud-vr.interface';

@Component({
  selector: 'app-cabecera-solicitud-vr',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './cabecera-solicitud-vr.component.html'
})
export class CabeceraSolicitudVrComponent implements OnInit {
  private readonly fb = inject(FormBuilder);
  private readonly service = inject(SolicitudVrItemplanService);

  public cabeceraForm!: FormGroup;
  public readonly ptrsList = signal<PtrAprobadaItem[]>([]);
  public readonly showLockModal = signal<boolean>(false);
  public readonly isSearching = signal<boolean>(false);
  public readonly infoLoaded = signal<boolean>(false);

  ngOnInit(): void {
    this.initForm();
    this.setupAutoSearch();
  }

  private initForm(): void {
    this.cabeceraForm = this.fb.group({
      itemplan: ['', [Validators.required, Validators.pattern(/^[0-9]{2}-[0-9]{10}$/)]],
      ptr: [{ value: '', disabled: true }, Validators.required],
      vr: [{ value: '', disabled: true }],
      eecc: [{ value: '', disabled: true }],
      jefatura: [{ value: '', disabled: true }],
      centro: [{ value: 'PR02', disabled: true }],
      almacen: [{ value: '', disabled: true }]
    });
  }

  private setupAutoSearch(): void {
    this.cabeceraForm.get('itemplan')?.valueChanges.pipe(
      debounceTime(400),
      distinctUntilChanged(),
      filter((val: string) => val && val.length >= 13),
      switchMap((itemplan: string) => {
        this.isSearching.set(true);
        return this.service.validarSolicitudPendiente(itemplan);
      })
    ).subscribe({
      next: (valRes) => {
        if (valRes.tieneSolicitudPendiente) {
          this.isSearching.set(false);
          this.showLockModal.set(true);
          this.resetDatos();
        } else {
          this.cargarPtrsYLogistica(this.cabeceraForm.get('itemplan')?.value);
        }
      },
      error: () => this.isSearching.set(false)
    });
  }

  private cargarPtrsYLogistica(itemplan: string): void {
    this.service.getPtrsAprobadas(itemplan).subscribe({
      next: (res: InfoItemplanPtrsResponse) => {
        this.isSearching.set(false);
        this.ptrsList.set(res.ptrs);
        this.cabeceraForm.patchValue({
          eecc: res.eecc,
          jefatura: res.jefatura,
          centro: res.centro,
          almacen: res.almacen
        });
        this.cabeceraForm.get('ptr')?.enable();
        this.infoLoaded.set(true);
      },
      error: () => {
        this.isSearching.set(false);
        this.resetDatos();
      }
    });
  }

  public onSelectPtr(selectedPtrCode: string): void {
    const selected = this.ptrsList().find(p => p.ptr === selectedPtrCode);
    if (selected) {
      this.cabeceraForm.patchValue({ vr: selected.vr });
    }
  }

  public cerrarModalAlerta(): void {
    this.showLockModal.set(false);
    this.cabeceraForm.get('itemplan')?.setValue('');
  }

  private resetDatos(): void {
    this.ptrsList.set([]);
    this.infoLoaded.set(false);
    this.cabeceraForm.patchValue({ ptr: '', vr: '', eecc: '', jefatura: '', almacen: '' });
    this.cabeceraForm.get('ptr')?.disable();
  }
}
```
