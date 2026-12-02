---
id: "HU-FIJ-217"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-PREAPROB"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_pre_aprobacion.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-005"
  - "RN-FIJ-029"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-217 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja de Pre-Aprobación de Materiales (preAprob)

> **Módulo:** HubLean → Gestión VR → Bandeja de Pre-Aprobación (`/preAprob`)  
> **Flujo Origen:** `FL-FIJ-RT-PREAPROB`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La solución técnica para la consulta y filtrado multicriterio en la Bandeja de Pre-Aprobación se basa en un diseño desacoplado, optimizado para operaciones de lectura concurrente de alto rendimiento:

```
[ Frontend: Angular 18+ (Standalone Components, Signals & Reactive Forms) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                      OAuth2 / JWT Token Validation
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: PreAprobBandejaController
              ├── Security: SoDFilter & PreAuthorize (Permiso 12)
              ├── Service: ConsultaPreAprobacionService
              ├── Specification: PreAprobSpecificationBuilder (JPA)
              └── Repository: PlanObraPoRepository (Read-Only)
                                    │
                        Spring Data JPA / HikariCP
                                    ▼
           [ Amazon Aurora Serverless v2 (PostgreSQL 16 Engine) ]
              ├── Tabla: planobra_po (Cabecera de Órdenes)
              ├── Tabla: subproyecto (Catálogo Técnico)
              ├── Tabla: empresa_colab (Empresas Colaboradoras)
              └── Réplicas de Lectura (Aurora Read Replicas)
```

### Componentes Arquitecturales
- **Backend Runtime:** Java 21 LTS ejecutado en Spring Boot 3.3.x con soporte de Virtual Threads (Project Loom) para atención concurrente de peticiones I/O intensivas sin bloqueo del pool de hilos.
- **Consultas Dinámicas:** Spring Data JPA Specifications combinadas dinámicamente (`Specification.where(...)`) según los 6 filtros superiores activos, proyectando directamente a Java 21 Records inmutables.
- **Base de Datos:** Amazon Aurora Serverless v2 PostgreSQL 16 utilizando conexiones read-only enrutadas al Aurora Read Replica Endpoint mediante `@Transactional(readOnly = true)`.
- **Frontend SPA:** Angular 18+ Standalone Components, Signals para estado reactivo, RxJS con operador `debounceTime(300)` para el buscador en cliente y Tailwind CSS para diseño responsivo.
- **Seguridad Perimetral:** AWS WAF v2 + AWS API Gateway desacoplado, validando JWTs corporativos y scopes OAuth2 (`fija:preaprob:execute`, `fija:materiales:audit`).
- **Observabilidad:** OpenTelemetry (AWS X-Ray), Micrometer Prometheus y logs estructurados JSON enviados a Amazon CloudWatch Logs.

---

## 2. Seguridad, Autenticación y Matriz SoD

### 2.1 Matriz de Control de Acceso (RBAC / ABAC)
El acceso al endpoint está gobernado por el Permiso de Base de Datos ID `12` (`Bandeja Pre Aprob`).

| Perfil / Rol | Scope JWT Requerido | Permiso BD (ID) | Nivel de Acceso | Comportamiento del Sistema |
| :--- | :--- | :---: | :--- | :--- |
| `TERRITORIO_INGENIERIA_GESTOR` | `fija:preaprob:execute` | `12` | Completo (RACI: A/R) | Operador principal: Búsqueda, auditoría y pre-aprobación. |
| `TERRITORIO_INGENIERIA_SOPORTE` | `fija:preaprob:execute` | `12` | Soporte (RACI: S) | Asistencia técnica y resolución de quiebres zonales. |
| `DESPLIEGUE_SOPORTE` | `fija:preaprob:execute` | `12` | Soporte (RACI: S) | Monitoreo transversal de órdenes de despliegue. |
| `GESTOR DE OBRA` | `fija:preaprob:execute` | `12` | Operativo (RACI: A/R) | Revisión de órdenes asociadas a sus proyectos asignados. |
| `TI_SOPORTE` | `fija:admin:soporte` | `12` | Soporte TI (RACI: S) | Soporte a réplicas e inconsistencias técnicas. |
| `ADMINISTRADOR` | `fija:admin:global` | `12` | Gobierno (RACI: C) | Configuración y auditoría global. |
| `CAP` | `fija:presupuesto:read` | `12` | Auditoría (RACI: C) | Control y auditoría presupuestal previa. |

### 2.2 Política SoD de Bloqueo a Contratas EECC (`SOD-FIJ-001`)
En estricto cumplimiento de `RN-GLO-002`:
1. El backend evalúa los roles contenidos en el token JWT.
2. Si el usuario pertenece a contratas (`JEFE DE OBRA EECC`, `TECNICO EECC`, `CONSULTOR COTIZACIONES` o claim `id_empresa_colab != null`), el filtro `SoDSecurityFilter` intercepta la petición.
3. El sistema aborta la ejecución retornando HTTP `403 Forbidden` (`MSG-FIJ-632`), impidiendo cualquier invocación a base de datos y registrando una alerta en CloudWatch.

---

## 3. Especificación de Contrato OpenAPI 3.0

### Endpoint Oficial
`GET /api/v1/fija/gestion-vr/pre-aprob/ordenes`

### Parámetros de Consulta (Query Parameters)
- `idSubProyecto` *(integer, opcional)*: Identificador del subproyecto técnico.
- `idEmpresaColab` *(integer, opcional)*: Identificador de la Empresa Colaboradora.
- `fase` *(integer, opcional, por defecto: `2026`)*: Año presupuestal / fase de la obra.
- `idZonal` *(integer, opcional)*: Identificador territorial de la zonal.
- `mesPrevisto` *(string, opcional, enum: `[ENE, FEB, MAR, ABR, MAY, JUN, JUL, AGO, SET, OCT, NOV, DIC]`)*: Mes programado de ejecución.
- `anio` *(integer, opcional)*: Año de registro del Itemplan.
- `page` *(integer, opcional, por defecto: `0`)*: Índice de página base 0.
- `size` *(integer, opcional, por defecto: `15`)*: Cantidad de filas por página (`15`, `30`, `45`, `1000`).
- `sortBy` *(string, opcional, por defecto: `fechaRegistro`)*: Campo de ordenamiento.
- `sortDir` *(string, opcional, por defecto: `DESC`)*: Dirección (`ASC`, `DESC`).

### Definición OpenAPI 3.0 (YAML Contract)

```yaml
openapi: 3.0.3
info:
  title: API Microservicio Fija - Bandeja de Pre-Aprobación de Materiales
  version: 1.0.0
  description: Servicio de consulta y filtrado multicriterio de órdenes de trabajo de materiales pendientes de pre-aprobación.
paths:
  /api/v1/fija/gestion-vr/pre-aprob/ordenes:
    get:
      summary: Consulta multicriterio de órdenes de materiales pendientes
      operationId: getOrdenesPreAprobacion
      security:
        - BearerAuth: [fija:preaprob:execute]
      parameters:
        - name: idSubProyecto
          in: query
          required: false
          schema:
            type: integer
            example: 105
        - name: idEmpresaColab
          in: query
          required: false
          schema:
            type: integer
            example: 2
        - name: fase
          in: query
          required: false
          schema:
            type: integer
            default: 2026
            example: 2026
        - name: idZonal
          in: query
          required: false
          schema:
            type: integer
            example: 8
        - name: mesPrevisto
          in: query
          required: false
          schema:
            type: string
            enum: [ENE, FEB, MAR, ABR, MAY, JUN, JUL, AGO, SET, OCT, NOV, DIC]
            example: "ENE"
        - name: anio
          in: query
          required: false
          schema:
            type: integer
            example: 2020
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
            default: 15
        - name: sortBy
          in: query
          required: false
          schema:
            type: string
            default: "fechaRegistro"
        - name: sortDir
          in: query
          required: false
          schema:
            type: string
            enum: [ASC, DESC]
            default: "DESC"
        - name: X-Correlation-Id
          in: header
          required: false
          schema:
            type: string
            format: uuid
      responses:
        '200':
          description: Consulta exitosa retornando órdenes paginadas
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PagedOrdenesPreAprobResponse'
        '400':
          description: Parámetros de consulta inválidos
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '401':
          description: Token no provisto o expirado (MSG-FIJ-631)
        '403':
          description: Acceso denegado por violación de SoD o falta de permisos (MSG-FIJ-632)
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
    PagedOrdenesPreAprobResponse:
      type: object
      required:
        - content
        - totalElements
        - totalPages
        - size
        - number
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/OrdenPreAprobItem'
        totalElements:
          type: integer
          example: 48
        totalPages:
          type: integer
          example: 4
        size:
          type: integer
          example: 15
        number:
          type: integer
          example: 0

    OrdenPreAprobItem:
      type: object
      required:
        - po
        - itemplan
        - montoMat
        - subProy
        - zonal
        - eecc
        - fase
        - fecSol
        - mesPrevisto
        - anioPrevisto
        - area
        - estado
      properties:
        po:
          type: string
          description: Código identificador de la orden de compra/materiales
          example: "2020-011301193"
        itemplan:
          type: string
          description: Código único de obra (13 caracteres)
          example: "19-0111100492"
        montoMat:
          type: number
          format: double
          description: Importe acumulado valorizado de materiales
          example: 1675.51
        subProy:
          type: string
          example: "PARTICIONES SATURACION"
        zonal:
          type: string
          example: "LIMA OESTE"
        eecc:
          type: string
          example: "COBRA"
        fase:
          type: integer
          example: 2026
        fecSol:
          type: string
          format: date-time
          example: "2020-02-10T12:05:43Z"
        tpoEsp:
          type: string
          nullable: true
          example: "838:59"
        mesPrevisto:
          type: string
          example: "ENE"
        anioPrevisto:
          type: integer
          example: 2026
        area:
          type: string
          example: "MAT_COAX"
        estado:
          type: string
          example: "Pendiente"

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
          example: "MSG-FIJ-632"
```

---

## 4. Modelo de Datos y Esquema DDL Relacional

El modelo relacional en Amazon Aurora PostgreSQL 16 desacopla la cabecera de las órdenes de trabajo (`planobra_po`) de los catálogos normalizados:

```sql
-- ============================================================================
-- ESQUEMA DDL: BANDEJA DE PRE-APROBACIÓN DE MATERIALES (PLANTA FIJA)
-- ============================================================================

CREATE TABLE IF NOT EXISTS fija.planobra_po (
    id_po               BIGSERIAL PRIMARY KEY,
    codigo_po           VARCHAR(25) NOT NULL UNIQUE,
    itemplan            VARCHAR(20) NOT NULL,
    id_subproyecto      INTEGER NOT NULL,
    id_empresa_colab    INTEGER NOT NULL,
    id_zonal            INTEGER NOT NULL,
    fase                INTEGER NOT NULL DEFAULT 2026,
    monto_material      NUMERIC(14, 2) NOT NULL DEFAULT 0.00,
    area_material       VARCHAR(20) NOT NULL, -- 'MAT_COAX', 'MAT_FO', etc.
    tipo_recurso        VARCHAR(10) NOT NULL DEFAULT 'MAT', -- Exclusivo MAT
    estado_po           VARCHAR(20) NOT NULL DEFAULT 'Pendiente',
    mes_previsto        VARCHAR(10),
    anio_previsto       INTEGER,
    fecha_solicitud     TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tiempo_espera_horas NUMERIC(8, 2),
    usuario_registro    VARCHAR(50) NOT NULL,
    fecha_modificacion  TIMESTAMP WITH TIME ZONE,
    usuario_modificacion VARCHAR(50),

    CONSTRAINT chk_po_tipo_recurso CHECK (tipo_recurso = 'MAT'),
    CONSTRAINT chk_po_monto_positivo CHECK (monto_material >= 0),
    CONSTRAINT fk_po_subproyecto FOREIGN KEY (id_subproyecto) REFERENCES fija.subproyecto (id_subproyecto),
    CONSTRAINT fk_po_empresa_colab FOREIGN KEY (id_empresa_colab) REFERENCES fija.empresa_colab (id_empresa_colab),
    CONSTRAINT fk_po_zonal FOREIGN KEY (id_zonal) REFERENCES fija.zonal (id_zonal)
);

-- Índices B-Tree compuestos para optimizar consultas multicriterio (P95 < 90ms)
CREATE INDEX IF NOT EXISTS idx_po_preaprob_filtros 
    ON fija.planobra_po (fase, estado_po, tipo_recurso, id_subproyecto, id_empresa_colab, id_zonal);

CREATE INDEX IF NOT EXISTS idx_po_itemplan 
    ON fija.planobra_po (itemplan);

CREATE INDEX IF NOT EXISTS idx_po_codigo 
    ON fija.planobra_po (codigo_po);
```

---

## 5. Diagrama de Secuencia Técnico E2E

El siguiente diagrama detalla la interacción técnica entre Angular SPA, API Gateway con validación SoD, el microservicio Spring Boot y Aurora PostgreSQL:

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Territorio e Ingeniería)
    participant UI as Angular SPA (/preAprob)
    participant APIGW as AWS API Gateway / WAF
    participant SecFilter as SoDSecurityFilter
    participant Controller as PreAprobBandejaController
    participant Service as ConsultaPreAprobacionService
    participant SpecBuilder as PreAprobSpecificationBuilder
    participant Repo as PlanObraPoRepository
    participant DB as Amazon Aurora PostgreSQL (Read Replica)

    Gestor->>UI: Accede a /preAprob
    UI->>UI: Preselecciona Fase = 2026 en cboFase
    Gestor->>UI: Selecciona filtros y presiona 'Buscar'
    UI->>UI: Activa spinner spnCargaGrilla
    
    UI->>APIGW: GET /api/v1/fija/gestion-vr/pre-aprob/ordenes?fase=2026&idSubProyecto=105<br/>[Header: Authorization Bearer JWT]
    APIGW->>APIGW: Valida WAF v2, Rate Limits y Signature JWT
    APIGW->>SecFilter: Forward con Claims (roles, segmento)

    alt Intento de Acceso de Contratista EECC (SOD-FIJ-001 / RN-GLO-002)
        SecFilter-->>APIGW: HTTP 403 Forbidden (MSG-FIJ-632)
        APIGW-->>UI: HTTP 403 Forbidden
        UI-->>Gestor: Despliega alerta de acceso denegado SoD
    end

    SecFilter->>Controller: Forward Petición Autorizada (Permiso 12)
    Controller->>Service: getOrdenesPreAprobacion(filtroDto, pageable)
    Service->>SpecBuilder: buildSpecification(filtroDto)
    SpecBuilder-->>Service: Specification<PlanObraPoEntity>
    
    Service->>Repo: findAll(specification, pageable)
    Repo->>DB: SELECT po.codigo_po, po.itemplan, po.monto_material, sp.nombre, z.nombre, ec.razon_social, po.fase, po.fecha_solicitud, po.tiempo_espera_horas, po.mes_previsto, po.anio_previsto, po.area_material, po.estado_po FROM fija.planobra_po po ... WHERE po.tipo_recurso = 'MAT' AND po.fase = 2026 AND po.estado_po = 'Pendiente' ...
    DB-->>Repo: Page<PlanObraPoEntity>
    
    Service->>Service: Mapear a PagedOrdenesPreAprobResponse (Java 21 Records)
    Service-->>Controller: PagedOrdenesPreAprobResponse
    Controller-->>APIGW: HTTP 200 OK + JSON Payload
    APIGW-->>UI: HTTP 200 OK + JSON Payload
    
    UI->>UI: Renderiza tblBandejaPreAprob (14 Columnas TO BE)
    UI->>UI: Oculta spinner spnCargaGrilla
    UI-->>Gestor: Visualiza grilla interactiva con botón circular de pre-aprobación
```

---

## 6. DTOs y Entidades (Java 21 Records & TypeScript Interfaces)

### 6.1 Backend DTOs (Java 21 Records Inmutables)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

public final class PreAprobDto {

    private PreAprobDto() {}

    public record PagedOrdenesPreAprobResponse(
            @JsonProperty("content") List<OrdenPreAprobItemDto> content,
            @JsonProperty("totalElements") long totalElements,
            @JsonProperty("totalPages") int totalPages,
            @JsonProperty("size") int size,
            @JsonProperty("number") int number
    ) {}

    public record OrdenPreAprobItemDto(
            @JsonProperty("po") String po,
            @JsonProperty("itemplan") String itemplan,
            @JsonProperty("montoMat") BigDecimal montoMat,
            @JsonProperty("subProy") String subProy,
            @JsonProperty("zonal") String zonal,
            @JsonProperty("eecc") String eecc,
            @JsonProperty("fase") Integer fase,
            @JsonProperty("fecSol") LocalDateTime fecSol,
            @JsonProperty("tpoEsp") String tpoEsp,
            @JsonProperty("mesPrevisto") String mesPrevisto,
            @JsonProperty("anioPrevisto") Integer anioPrevisto,
            @JsonProperty("area") String area,
            @JsonProperty("estado") String estado
    ) {}

    public record FiltroPreAprobRequest(
            Integer idSubProyecto,
            Integer idEmpresaColab,
            Integer fase,
            Integer idZonal,
            String mesPrevisto,
            Integer anio
    ) {}
}
```

### 6.2 Frontend Interfaces (TypeScript 5.x)

```typescript
export interface PagedOrdenesPreAprobResponse {
  content: OrdenPreAprobItem[];
  totalElements: number;
  totalPages: number;
  size: number;
  number: number;
}

export interface OrdenPreAprobItem {
  po: string;
  itemplan: string;
  montoMat: number;
  subProy: string;
  zonal: string;
  eecc: string;
  fase: number;
  fecSol: string;
  tpoEsp: string | null;
  mesPrevisto: string;
  anioPrevisto: number;
  area: string;
  estado: string;
}

export interface FiltroPreAprobRequest {
  idSubProyecto?: number;
  idEmpresaColab?: number;
  fase?: number;
  idZonal?: number;
  mesPrevisto?: string;
  anio?: number;
  page?: number;
  size?: number;
  sortBy?: string;
  sortDir?: 'ASC' | 'DESC';
}
```

---

## 7. Estrategia de Manejo de Errores y Excepciones

Las excepciones se canalizan centralizadamente con `@RestControllerAdvice` bajo el estándar **RFC 7807 (Problem Details)**:

```java
package com.telefonica.fija.gestionvr.infrastructure.rest.advice;

import com.telefonica.fija.gestionvr.domain.exception.SoDAccessDeniedException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import java.net.URI;
import java.time.Instant;

@RestControllerAdvice
public class PreAprobExceptionHandler {

    @ExceptionHandler(SoDAccessDeniedException.class)
    public ProblemDetail handleSoDAccessDenied(SoDAccessDeniedException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(HttpStatus.FORBIDDEN, ex.getMessage());
        problem.setType(URI.create("https://api.telefonica.com/errors/sod-denied"));
        problem.setTitle("Acceso Denegado por Segregación de Funciones (SoD)");
        problem.setProperty("codigoError", "MSG-FIJ-632");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 8. Rendimiento, Caching y Optimización de Consultas

1. **Inmutabilidad y Cero Overhead:** Uso de proyecciones directas en Java 21 Records mediante queries JPQL / Constructor Expressions, evitando el coste de Hibernate Dirty Checking y EntityManager en transacciones de solo lectura.
2. **Consultas a Réplicas de Lectura:** El método `getOrdenesPreAprobacion` está decorado con `@Transactional(readOnly = true)`, permitiendo que Aurora enrute las peticiones al Aurora Reader Endpoint, reduciendo la carga sobre la instancia Writer.
3. **Paginación Eficiente:** Limitación de tamaño máximo de página a 100 registros en peticiones con paginación activa y generación de streaming directo para exportaciones a Excel.
4. **Debounce en Búsqueda Cliente:** El buscador en tiempo real de Angular aplica un `debounceTime(300)` sobre el input `txtBuscarRegistros` para evitar repintados excesivos del DOM.

---

## 9. Observabilidad, Métricas y Trazabilidad

- **Correlation ID:** El header `X-Correlation-Id` se propaga en cada llamada HTTP hacia los logs estructurados JSON (`MDC` de Logback) para rastreo extremo a extremo en CloudWatch y OpenTelemetry.
- **Métricas Prometheus / Micrometer:**
  - `fija_preaprob_query_total`: Contador de búsquedas ejecutadas por subproyecto y fase.
  - `fija_preaprob_query_latency_seconds`: Temporizador percentil (P50, P90, P99).
  - `fija_preaprob_sod_blocks_total`: Contador de intentos de acceso bloqueados por regla SoD.

---

## 10. Estrategia de Pruebas Automatizadas

| Tipo de Prueba | Framework / Herramienta | Alcance / Cobertura |
| :--- | :--- | :--- |
| **Unitaria (Backend)** | JUnit 5 + Mockito | Validación del servicio `ConsultaPreAprobacionService`, construcción de `Specification` y mapeo a DTOs Records. |
| **Integración (Backend)** | Testcontainers + PostgreSQL | Verificación de queries dinámicas contra PostgreSQL 16 con índices compuestos reales y validación de constraints. |
| **Seguridad (Backend)** | Spring Security Test | Validación de que perfiles sin permiso 12 o con roles contratistas reciben HTTP 403 Forbidden. |
| **Componente (Frontend)** | Jasmine + Karma / Jest | Renderizado de las 14 columnas, selección de fase por defecto en 2026, debounce en buscador en cliente. |
| **E2E (End-to-End)** | Playwright | Flujo completo: Inicio de sesión como gestor TDP, consulta con filtros, filtrado en tabla y clic en botón de pre-aprobación. |

---

## 11. Implementación Frontend (Angular 18+)

### 11.1 Servicio Angular (`pre-aprob.service.ts`)

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../environments/environment';
import { PagedOrdenesPreAprobResponse, FiltroPreAprobRequest } from '../models/pre-aprob.interface';

@Injectable({
  providedIn: 'root'
})
export class PreAprobService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = `${environment.apiUrl}/api/v1/fija/gestion-vr/pre-aprob/ordenes`;

  public getOrdenes(filtros: FiltroPreAprobRequest): Observable<PagedOrdenesPreAprobResponse> {
    let params = new HttpParams();

    if (filtros.idSubProyecto) params = params.set('idSubProyecto', filtros.idSubProyecto.toString());
    if (filtros.idEmpresaColab) params = params.set('idEmpresaColab', filtros.idEmpresaColab.toString());
    if (filtros.fase) params = params.set('fase', filtros.fase.toString());
    if (filtros.idZonal) params = params.set('idZonal', filtros.idZonal.toString());
    if (filtros.mesPrevisto) params = params.set('mesPrevisto', filtros.mesPrevisto);
    if (filtros.anio) params = params.set('anio', filtros.anio.toString());
    if (filtros.page !== undefined) params = params.set('page', filtros.page.toString());
    if (filtros.size !== undefined) params = params.set('size', filtros.size.toString());
    if (filtros.sortBy) params = params.set('sortBy', filtros.sortBy);
    if (filtros.sortDir) params = params.set('sortDir', filtros.sortDir);

    return this.http.get<PagedOrdenesPreAprobResponse>(this.baseUrl, { params });
  }
}
```

### 11.2 Componente Standalone Angular (`bandeja-pre-aprob.component.ts`)

```typescript
import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ReactiveFormsModule, FormBuilder, FormGroup } from '@angular/forms';
import { PreAprobService } from '../services/pre-aprob.service';
import { OrdenPreAprobItem, PagedOrdenesPreAprobResponse } from '../models/pre-aprob.interface';

@Component({
  selector: 'app-bandeja-pre-aprob',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './bandeja-pre-aprob.component.html'
})
export class BandejaPreAprobComponent implements OnInit {
  private readonly fb = inject(FormBuilder);
  private readonly preAprobService = inject(PreAprobService);

  public filtroForm!: FormGroup;
  public readonly ordenes = signal<OrdenPreAprobItem[]>([]);
  public readonly totalElements = signal<number>(0);
  public readonly isLoading = signal<boolean>(false);
  public readonly errorMessage = signal<string | null>(null);

  ngOnInit(): void {
    this.initForm();
    this.consultarOrdenes();
  }

  private initForm(): void {
    this.filtroForm = this.fb.group({
      idSubProyecto: [null],
      idEmpresaColab: [null],
      fase: [2026], // Preselección obligatoria fase en curso
      idZonal: [null],
      mesPrevisto: [null],
      anio: [null],
      page: [0],
      size: [15]
    });
  }

  public consultarOrdenes(): void {
    this.isLoading.set(true);
    this.errorMessage.set(null);

    this.preAprobService.getOrdenes(this.filtroForm.value).subscribe({
      next: (response: PagedOrdenesPreAprobResponse) => {
        this.ordenes.set(response.content);
        this.totalElements.set(response.totalElements);
        this.isLoading.set(false);
      },
      error: (err) => {
        this.isLoading.set(false);
        this.errorMessage.set(err.error?.detail || 'Error al recuperar las órdenes de pre-aprobación.');
      }
    });
  }

  public onPreAprobar(orden: OrdenPreAprobItem): void {
    // Emisión de evento para HU-FIJ-218 (Apertura de modal de confirmación)
    console.log('Pre-aprobar orden seleccionada:', orden.po, orden.itemplan);
  }
}
```
