---
id: "HU-FIJ-216"
title: "Especificación Técnica: Consulta de Materiales por Solicitud de Vale de Reserva (Modal de Detalle)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_atencion_solicitud.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-215"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-026"
  - "RN-FIJ-027"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-216 — Especificación Técnica: Consulta de Materiales por Solicitud de Vale de Reserva (Modal de Detalle)

> **Módulo:** HubLean → Gestión VR → Atención de Solicitudes VR (`/getBandejaAtencionSolicitud` / Modal Consulta)  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAATENCIONSOLICITUD`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La solución técnica para la consulta granular de materiales asociados a una solicitud de Vale de Reserva (VR) se implementa bajo un arquetipo desacoplado, transaccionalmente seguro y optimizado para operaciones analíticas de solo lectura en alta concurrencia:

```
[ Frontend: Angular 18+ (Standalone Components & Signals) ]
                           │
                 HTTPS / TLS 1.3 (REST)
                           ▼
          [ AWS API Gateway (Route 53 + WAF) ]
                           │
             OAuth2 / JWT Bearer Token Validation
                           ▼
    [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
         ├── Controller: AtencionSolicitudMaterialesController
         ├── Service: ConsultaMaterialesVrService
         ├── Repository: SolicitudValeReservaDetalleRepository
         └── Security: Multi-tenant Data Isolation Filter
                           │
               Spring Data JPA / HikariCP
                           ▼
      [ Amazon Aurora Serverless v2 (PostgreSQL 16 Engine) ]
         ├── Tabla: solicitud_vale_reserva (Cabecera)
         └── Tabla: solicitud_vale_reserva_detalle (Detalle Materiales)
```

### Componentes de la Arquitectura Target
- **Runtime Backend:** Java 21 LTS con Spring Boot 3.3.x, haciendo uso de Virtual Threads (Project Loom) para atender concurrentemente solicitudes de auditoría I/O-bound sin saturación del pool de ejecución.
- **Capa de Persistencia:** Spring Data JPA sobre Amazon Aurora Serverless v2 PostgreSQL 16 con proyecciones inmutables en DTOs (Java Records) para eliminar sobrecargas de entidades gestionadas por Hibernate en consultas de solo lectura.
- **Frontend SPA:** Angular 18+ con Standalone Components, arquitectura basada en Signals para reactividad declarativa y Tailwind CSS para renderizado responsivo del modal modalizado accesible (ARIA compliant).
- **Seguridad Perimetral:** AWS WAF v2 + AWS API Gateway desacoplado validando tokens JWT emitidos por AWS Cognito / Keycloak corporativo con scopes finos (`fija:materiales:read`).
- **Observabilidad:** Tracing distribuido con OpenTelemetry (AWS X-Ray), métricas con Micrometer/Prometheus y logs estructurados JSON enviados a Amazon CloudWatch Logs.

---

## 2. Seguridad, Autenticación y Autorización

### 2.1. Matriz de Autorización y Scopes JWT
El acceso al endpoint de detalle de materiales se valida mediante un filtro de seguridad Spring Security OAuth2 Resource Server.

| Rol Funcional | Scope JWT Requerido | Permiso BD (ID) | Nivel de Acceso | Restricción de Tenencia |
| :--- | :--- | :--- | :--- | :--- |
| `ADMIN_FIJA` | `fija:materiales:read` | `129` | Lectura Total | Global (Acceso irrestricto) |
| `SUPERVISOR_CALIDAD` | `fija:materiales:read` | `129` | Lectura Total | Global (Auditoría transversal) |
| `GESTOR_OBRA` | `fija:materiales:read` | `129` | Lectura Total | Global / Macro-zonas asignadas |
| `INGENIERO_RESIDENTE_EECC` | `fija:materiales:read` | `129` | Lectura Acotada | Aislado estrictamente por su `id_empresa_colab` |

### 2.2. Política de Aislamiento Multi-Tenant (Segregación de Tenencia EECC)
En cumplimiento de la regla `RN-GLO-002`:
1. El backend extrae el claim `id_empresa_colab` del token JWT verificado.
2. Si el claim contiene un identificador numérico de EECC (`idEmpresaColabSession != null`), la consulta efectúa un JOIN de verificación con la cabecera `solicitud_vale_reserva` para corroborar que la solicitud pertenezca a la contrata autenticada.
3. Si el usuario intenta consultar un código de solicitud perteneciente a otra EECC, el microservicio aborta la transacción retornando un código de error HTTP `403 Forbidden` (`MSG-FIJ-602`), registrando un evento de seguridad de auditoría en CloudWatch.

---

## 3. Especificación de Contrato OpenAPI 3.0

### Endpoint Oficial
`GET /api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales`

### Parámetros de Solicitud (Path & Headers)
- **Path Parameter:**
  - `codigo_solicitud` *(string, obligatorio, pattern: `^[0-9]{8,15}$`)*: Identificador único correlativo de la solicitud de Vale de Reserva (ej. `201936016`).
- **Headers Requeridos:**
  - `Authorization`: `Bearer <token_jwt>` *(obligatorio)*.
  - `X-Correlation-Id`: `UUID` *(opcional, autogenerado si no se envía para observabilidad E2E)*.
  - `Accept`: `application/json`.

### Definición OpenAPI 3.0 (YAML Contract)

```yaml
openapi: 3.0.3
info:
  title: API Microservicio Fija - Consulta de Materiales por Solicitud VR
  version: 1.0.0
  description: Servicio de consulta granular de partidas de materiales asociados a solicitudes de Vale de Reserva.
paths:
  /api/v1/fija/gestion-vr/atencion-solicitudes/{codigo_solicitud}/materiales:
    get:
      summary: Obtiene el desglose de materiales y estados de validación de una solicitud VR
      operationId: getMaterialesBySolicitudVr
      security:
        - BearerAuth: [fija:materiales:read]
      parameters:
        - name: codigo_solicitud
          in: path
          required: true
          description: Código correlativo de la solicitud de Vale de Reserva
          schema:
            type: string
            example: "201936016"
        - name: X-Correlation-Id
          in: header
          required: false
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: Desglose de materiales retornado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ConsultaMaterialesResponse'
        '400':
          description: Identificador de solicitud inválido o malformado
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Token no provisto o expirado
        '403':
          description: Acceso denegado por violación de tenencia EECC o falta de permisos
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '404':
          description: Solicitud de Vale de Reserva no encontrada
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
    ConsultaMaterialesResponse:
      type: object
      required:
        - itemplan
        - codigoSolicitud
        - ptr
        - totalPartidas
        - materiales
      properties:
        itemplan:
          type: string
          example: "26-9425212545"
        codigoSolicitud:
          type: string
          example: "201936016"
        ptr:
          type: string
          example: "2026-1951300004"
        totalPartidas:
          type: integer
          example: 1
        materiales:
          type: array
          items:
            $ref: '#/components/schemas/MaterialDetalleItem'

    MaterialDetalleItem:
      type: object
      required:
        - ptr
        - codigo
        - codigoMaterial
        - material
        - cantidadSolicitud
        - cantidadFinal
        - tipoSolicitud
        - validado
      properties:
        ptr:
          type: string
          example: "2026-1951300004"
        codigo:
          type: string
          description: Código correlativo de la solicitud vinculada
          example: "201936016"
        codigoMaterial:
          type: string
          description: Código SAP de 11 dígitos normalizado
          example: "10402530107"
        material:
          type: string
          description: Denominación técnica oficial del material
          example: "cable f.opt.monomodo kp 32 fibras"
        cantidadSolicitud:
          type: number
          format: double
          example: 450.00
        cantidadFinal:
          type: number
          format: double
          example: 1200.00
        tipoSolicitud:
          type: string
          enum: [ADICIONAR, DEVOLUCION, MODIFICAR]
          example: "ADICIONAR"
        descripcion:
          type: string
          nullable: true
          description: Sustento técnico del analista validador (obligatorio si es RECHAZADO)
          example: "Sustento técnico de validación conforme a metrado en campo"
        validado:
          type: string
          enum: [VALIDADO, PENDIENTE, RECHAZADO]
          example: "VALIDADO"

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
          example: "MSG-FIJ-626"
```

---

## 4. Modelo de Datos y Esquema DDL Relacional

El modelo relacional en Amazon Aurora PostgreSQL 16 desacopla la cabecera de la solicitud de sus ítems asociados mediante la tabla `solicitud_vale_reserva_detalle`.

```sql
-- ============================================================================
-- ESQUEMA DDL: DETALLE DE MATERIALES DE SOLICITUD DE VALE DE RESERVA
-- ============================================================================

CREATE TABLE IF NOT EXISTS fija.solicitud_vale_reserva_detalle (
    id_solicitud_detalle    BIGSERIAL PRIMARY KEY,
    codigo_solicitud        VARCHAR(20) NOT NULL,
    ptr                     VARCHAR(25) NOT NULL,
    itemplan                VARCHAR(20) NOT NULL,
    codigo_material         VARCHAR(20) NOT NULL,
    descripcion_material    VARCHAR(255) NOT NULL,
    cantidad_solicitud      NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    cantidad_final          NUMERIC(12, 2) NOT NULL DEFAULT 0.00,
    tipo_solicitud          VARCHAR(20) NOT NULL,
    descripcion_sustento    TEXT,
    estado_validacion       VARCHAR(20) NOT NULL DEFAULT 'PENDIENTE',
    fecha_registro          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_registro        VARCHAR(50) NOT NULL,
    fecha_modificacion      TIMESTAMP WITH TIME ZONE,
    usuario_modificacion    VARCHAR(50),
    
    CONSTRAINT chk_svrd_tipo_solicitud 
        CHECK (tipo_solicitud IN ('ADICIONAR', 'DEVOLUCION', 'MODIFICAR')),
        
    CONSTRAINT chk_svrd_estado_val 
        CHECK (estado_validacion IN ('VALIDADO', 'PENDIENTE', 'RECHAZADO')),
        
    CONSTRAINT chk_svrd_cantidades_positivas 
        CHECK (cantidad_solicitud >= 0 AND cantidad_final >= 0),
        
    CONSTRAINT fk_svrd_cabecera 
        FOREIGN KEY (codigo_solicitud) 
        REFERENCES fija.solicitud_vale_reserva (codigo_solicitud)
        ON DELETE RESTRICT
);

-- Comentarios documentales de columnas
COMMENT ON TABLE fija.solicitud_vale_reserva_detalle IS 'Tabla de auditoría y partidas de materiales formulados en solicitudes de Vale de Reserva.';
COMMENT ON COLUMN fija.solicitud_vale_reserva_detalle.codigo_solicitud IS 'Código único correlativo de la solicitud cabecera vinculada.';
COMMENT ON COLUMN fija.solicitud_vale_reserva_detalle.codigo_material IS 'Código numérico de inventario SAP oficial (11 dígitos).';
COMMENT ON COLUMN fija.solicitud_vale_reserva_detalle.descripcion_sustento IS 'Justificación técnica del validador (obligatoria en estado RECHAZADO según RN-FIJ-027).';
COMMENT ON COLUMN fija.solicitud_vale_reserva_detalle.estado_validacion IS 'Veredicto individual del material según RN-FIJ-026: VALIDADO, PENDIENTE o RECHAZADO.';

-- Índices B-Tree optimizados para consultas P95 < 80ms
CREATE INDEX IF NOT EXISTS idx_svrd_codigo_solicitud 
    ON fija.solicitud_vale_reserva_detalle (codigo_solicitud);

CREATE INDEX IF NOT EXISTS idx_svrd_itemplan 
    ON fija.solicitud_vale_reserva_detalle (itemplan);

CREATE INDEX IF NOT EXISTS idx_svrd_cod_material 
    ON fija.solicitud_vale_reserva_detalle (codigo_material);
```

---

## 5. Diagrama de Secuencia Técnico E2E

El siguiente diagrama detalla la interacción técnica entre el navegador del usuario, la capa de Gateway/Seguridad, el microservicio Spring Boot y la base de datos PostgreSQL:

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario (Analista / EECC)
    participant UI as Angular SPA (Modal Consulta)
    participant APIGW as AWS API Gateway / WAF
    participant Controller as AtencionSolicitudMaterialesController
    participant SecFilter as MultiTenantSecurityFilter
    participant Service as ConsultaMaterialesVrService
    participant Repo as SolicitudValeReservaDetalleRepository
    participant DB as Amazon Aurora PostgreSQL

    User->>UI: Clic en ícono lupa (Bandeja Atención VR)
    UI->>UI: Abre modal en estado 'Cargando...'
    UI->>APIGW: GET /api/v1/fija/gestion-vr/atencion-solicitudes/201936016/materiales<br/>[Header: Authorization Bearer JWT]
    APIGW->>APIGW: Valida WAF, Rate Limits y Signature JWT
    APIGW->>Controller: Forward Request con Claims (Roles, EECC Tenant)
    
    Controller->>SecFilter: Validar Scope 'fija:materiales:read' & Permiso 129
    alt Scope o Rol Inválido
        SecFilter-->>Controller: SecurityContextException (Access Denied)
        Controller-->>UI: 403 Forbidden (MSG-FIJ-602)
        UI-->>User: Muestra alerta de acceso no autorizado
    end

    Controller->>Service: getMaterialesBySolicitud("201936016", sessionContext)
    
    Service->>Repo: findCabeceraByCodigo("201936016")
    Repo->>DB: SELECT codigo_solicitud, itemplan, ptr, id_empresa_colab FROM fija.solicitud_vale_reserva WHERE codigo_solicitud = '201936016'
    DB-->>Repo: Registro Cabecera (ItemPlan: 26-9425212545, EECC: 102)
    
    alt Solicitud no existe
        Service-->>Controller: SolicitudNotFoundException
        Controller-->>UI: 404 Not Found (MSG-FIJ-626)
        UI-->>User: Mensaje: "Solicitud de Vale de Reserva no encontrada"
    end

    alt Tenant EECC no coincide (RN-GLO-002)
        Service-->>Controller: TenantAccessViolationException
        Controller-->>UI: 403 Forbidden (MSG-FIJ-602)
        UI-->>User: Mensaje: "No tiene permisos para auditar solicitudes de otra contrata"
    end

    Service->>Repo: findMaterialesByCodigoSolicitud("201936016")
    Repo->>DB: SELECT ptr, codigo_solicitud, codigo_material, descripcion_material, cantidad_solicitud, cantidad_final, tipo_solicitud, descripcion_sustento, estado_validacion FROM fija.solicitud_vale_reserva_detalle WHERE codigo_solicitud = '201936016' ORDER BY id_solicitud_detalle ASC
    DB-->>Repo: List<MaterialDetalleProjection> (1..N registros)
    
    Service->>Service: Mapear a ConsultaMaterialesResponse (Java 21 Record)
    Service-->>Controller: ConsultaMaterialesResponse
    Controller-->>APIGW: HTTP 200 OK + JSON Payload
    APIGW-->>UI: HTTP 200 OK + JSON Payload
    UI->>UI: Renderiza grilla con 9 columnas y subtítulo 'Itemplan: 26-9425212545'
    UI-->>User: Visualiza modal de Consulta con partidas y veredictos
```

---

## 6. DTOs y Entidades (Java 21 Records & TypeScript Interfaces)

### 6.1. DTOs en Backend (Java 21 Inmutable Records)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.util.List;

public final class MaterialesVrDto {

    private MaterialesVrDto() {}

    public record ConsultaMaterialesResponse(
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("codigoSolicitud") String codigoSolicitud,
            @JsonProperty("ptr") String ptr,
            @JsonProperty("totalPartidas") int totalPartidas,
            @JsonProperty("materiales") List<MaterialDetalleItemDto> materiales
    ) {}

    public record MaterialDetalleItemDto(
            @JsonProperty("ptr") String ptr,
            @JsonProperty("codigo") String codigo,
            @JsonProperty("codigoMaterial") String codigoMaterial,
            @JsonProperty("material") String material,
            @JsonProperty("cantidadSolicitud") BigDecimal cantidadSolicitud,
            @JsonProperty("cantidadFinal") BigDecimal cantidadFinal,
            @JsonProperty("tipoSolicitud") String tipoSolicitud,
            @JsonProperty("descripcion") String descripcion,
            @JsonProperty("validado") String validado
    ) {}
}
```

### 6.2. Interfaces en Frontend (TypeScript 5.x)

```typescript
export interface ConsultaMaterialesResponse {
  itemplan: string;
  codigoSolicitud: string;
  ptr: string;
  totalPartidas: number;
  materiales: MaterialDetalleItem[];
}

export interface MaterialDetalleItem {
  ptr: string;
  codigo: string;
  codigoMaterial: string;
  material: string;
  cantidadSolicitud: number;
  cantidadFinal: number;
  tipoSolicitud: 'ADICIONAR' | 'DEVOLUCION' | 'MODIFICAR';
  descripcion: string | null;
  validado: 'VALIDADO' | 'PENDIENTE' | 'RECHAZADO';
}
```

---

## 7. Estrategia de Manejo de Errores y Excepciones

Las fallas técnicas y de negocio se gestionan centralizadamente mediante `@RestControllerAdvice` conforme al estándar **RFC 7807 (Problem Details)**:

```java
package com.telefonica.fija.gestionvr.infrastructure.rest.advice;

import com.telefonica.fija.gestionvr.domain.exception.SolicitudNotFoundException;
import com.telefonica.fija.gestionvr.domain.exception.TenantAccessViolationException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import java.net.URI;
import java.time.Instant;

@RestControllerAdvice
public class GestionVrExceptionHandler {

    @ExceptionHandler(SolicitudNotFoundException.class)
    public ProblemDetail handleSolicitudNotFound(SolicitudNotFoundException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/not-found"));
        problem.setTitle("Solicitud VR no Encontrada");
        problem.setProperty("codigoError", "MSG-FIJ-626");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(TenantAccessViolationException.class)
    public ProblemDetail handleTenantViolation(TenantAccessViolationException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.FORBIDDEN, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/tenant-violation"));
        problem.setTitle("Violación de Tenencia Multi-Empresa");
        problem.setProperty("codigoError", "MSG-FIJ-602");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 8. Rendimiento, Caching y Optimización de Consultas

1. **Proyecciones Directas JPQL:** La consulta no recupera entidades completas de Hibernate, sino que proyecta directamente a DTOs `Record` mediante constructor expression (`SELECT new ...`), eliminando el costo de asignación en memoria y tracking de estado en el `EntityManager`.
2. **Consultas de Solo Lectura:** El método del servicio está anotado con `@Transactional(readOnly = true)`, permitiendo que la conexión JDBC configure el driver de PostgreSQL en modo solo lectura, optimizando el ruteo a las réplicas de lectura de Amazon Aurora (Aurora Read Replicas).
3. **Latencia P95 Target:** El tiempo total de procesamiento en base de datos para la recuperación de las partidas indexadas por `codigo_solicitud` es menor a **15 ms**, asegurando una respuesta E2E en API Gateway inferior a **100 ms**.

---

## 9. Observabilidad, Métricas y Trazabilidad

- **Correlation ID:** El header `X-Correlation-Id` se propaga en el `MDC` (Mapped Diagnostic Context) de SLF4J / Logback para correlacionar los logs estructurados con AWS CloudWatch y OpenTelemetry traces.
- **Métricas Micrometer:**
  - `fija.gestion_vr.materiales_modal.requests`: Contador de consultas por estado HTTP y tenant.
  - `fija.gestion_vr.materiales_modal.duration`: Temporizador (Timer) con percentiles P50, P90 y P99.
- **Auditoría de Acceso:** En cumplimiento de `RN-GLO-001`, cada visualización de materiales queda registrada con el identificador del usuario, rol, IP origen y timestamp.

---

## 10. Estrategia de Pruebas Automatizadas

| Tipo de Prueba | Framework / Herramienta | Alcance / Validación |
| :--- | :--- | :--- |
| **Unitaria (Backend)** | JUnit 5 + Mockito | Validación del servicio `ConsultaMaterialesVrService` ante solicitudes existentes, no encontradas y control de tenencia EECC. |
| **Integración (Backend)** | Testcontainers + PostgreSQL | Verificación de queries JPQL con índices reales, validación de constraints DDL y verificación de proyecciones DTO. |
| **Seguridad (Backend)** | Spring Security Test | Verificación de que peticiones sin JWT o sin scope `fija:materiales:read` retornan `401` y `403`. |
| **Componente (Frontend)** | Jasmine + Karma / Jest | Renderizado de las 9 columnas de la grilla en el modal, formateo de números, aplicación de badges de colores según estado `validado`. |
| **E2E (End-to-End)** | Playwright | Flujo completo: Clic en ícono lupa en grilla principal, apertura fluida del modal, visualización de datos y cierre con tecla ESC / botón Cerrar. |

---

## 11. Implementación Frontend (Angular 18+)

### 11.1. Servicio Angular (`gestion-vr-materiales.service.ts`)

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { ConsultaMaterialesResponse } from '../models/consulta-materiales.interface';

@Injectable({
  providedIn: 'root'
})
export class GestionVrMaterialesService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = `${environment.apiUrl}/api/v1/fija/gestion-vr/atencion-solicitudes`;

  public getMaterialesBySolicitud(codigoSolicitud: string): Observable<ConsultaMaterialesResponse> {
    return this.http.get<ConsultaMaterialesResponse>(`${this.baseUrl}/${codigoSolicitud}/materiales`);
  }
}
```

### 11.2. Componente Standalone Modal (`consulta-materiales-modal.component.ts`)

```typescript
import { Component, EventEmitter, Input, Output, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { GestionVrMaterialesService } from '../services/gestion-vr-materiales.service';
import { ConsultaMaterialesResponse, MaterialDetalleItem } from '../models/consulta-materiales.interface';

@Component({
  selector: 'app-consulta-materiales-modal',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './consulta-materiales-modal.component.html'
})
export class ConsultaMaterialesModalComponent implements OnInit {
  @Input({ required: true }) codigoSolicitud!: string;
  @Output() close = new EventEmitter<void>();

  private readonly materialesService = inject(GestionVrMaterialesService);

  public readonly data = signal<ConsultaMaterialesResponse | null>(null);
  public readonly isLoading = signal<boolean>(true);
  public readonly errorMessage = signal<string | null>(null);

  ngOnInit(): void {
    this.cargarDetalleMateriales();
  }

  private cargarDetalleMateriales(): void {
    this.isLoading.set(true);
    this.errorMessage.set(null);

    this.materialesService.getMaterialesBySolicitud(this.codigoSolicitud).subscribe({
      next: (response) => {
        this.data.set(response);
        this.isLoading.set(false);
      },
      error: (err) => {
        this.isLoading.set(false);
        this.errorMessage.set(err.error?.detail || 'Error al recuperar los materiales de la solicitud.');
      }
    });
  }

  public cerrarModal(): void {
    this.close.emit();
  }

  public getBadgeClass(estado: string): string {
    switch (estado) {
      case 'VALIDADO':
        return 'bg-emerald-100 text-emerald-800 border-emerald-300';
      case 'PENDIENTE':
        return 'bg-amber-100 text-amber-800 border-amber-300';
      case 'RECHAZADO':
        return 'bg-rose-100 text-rose-800 border-rose-300';
      default:
        return 'bg-slate-100 text-slate-800 border-slate-300';
    }
  }
}
```
