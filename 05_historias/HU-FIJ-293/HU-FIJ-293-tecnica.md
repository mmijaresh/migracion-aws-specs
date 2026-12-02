---
id: "HU-FIJ-293"
title: "Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-CANCELPO"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md"
parent_epic: "HL-133"
shared_dependencies:
  - "usuarios"
prerequisites:
  - "HU-FIJ-028"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-080"
  - "RN-FIJ-081"
  - "RN-FIJ-VR-010"
  - "RN-FIJ-VR-012"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-293 — Especificación Técnica: Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales

> **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`)  
> **Flujo Origen:** `FL-FIJ-RT-CANCELPO`  
> **Épica Relacionada:** `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR)  
> **Target Cloud:** Spring Boot 3.3+ (Java 21 LTS) · Angular 18+ · Amazon Aurora PostgreSQL 16 (Reader) · AWS API Gateway  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-11-30  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La consola `/cancelPO` se implementa bajo un patrón de lectura de alta eficiencia (`@Transactional(readOnly = true)`) sobre el Reader Endpoint de Amazon Aurora PostgreSQL 16, empleando índices parciales exclusivos para órdenes de materiales en estado `PRE_CANCELADO` y streaming de exportaciones `.xlsx` / `.csv` con memoria acotada:

```
[ Frontend: Angular 18+ (Signals / Reactive Forms / PermissionGuard) ]
                                    │
                         HTTPS / TLS 1.3 (REST)
                                    ▼
                 [ AWS API Gateway (Route 53 + WAF v2) ]
                                    │
                  OAuth2 / JWT + SoD Filter (Permiso 149 / No EECC)
                                    ▼
         [ Microservicio Fija: Spring Boot 3.3.x (Java 21 LTS) ]
              ├── Controller: BandejaCancelacionPoController
              ├── Security: GestorCancelPoGuard (SCOPE_fija:po:cancel:read)
              ├── Service: BandejaCancelacionPoQueryService (@Transactional readOnly)
              │     ├── 1. Consultar Catálogos de Filtros (Fase default = año actual)
              │     ├── 2. Ejecutar Proyección Optimizada 13 Columnas (RN-FIJ-080)
              │     └── 3. Resolver Fecha Original de Alta de PO desde LOG PO (RN-FIJ-VR-012)
              ├── Exporter: CancelacionPoStreamingExporter (SXSSFWorkbook / CSV UTF-8)
              └── Repository: BandejaCancelacionPoRepository
                                    │
                         Spring Data JPA / HikariCP
                                    ▼
       [ Amazon Aurora PostgreSQL 16 (Serverless v2 Reader Endpoint) ]
          ├── fija_maestros.planobra_po (Índice parcial MAT + PRE_CANCELADO)
          ├── fija_gestion_vr.po_cancelacion_solicitud (Motivo, Observación, Usuario)
          └── fija_gestion_vr.log_po (Fecha original de alta de PO)
```

### Consideraciones Arquitecturales y Lineamientos CoE
- **Depuración de Contrato TO-BE (`RN-FIJ-080`):** El DTO de grilla y el exportador streaming omiten deliberadamente los campos constantes `tipo` (`MAT`) y `estado` (`Pre-cancelado`), reduciendo el tamaño de payload JSON y estandarizando las 13 columnas operativas.
- **Exportación Streaming Segura (CoE FinOps / Rendimiento):** Las descargas `.xlsx` (Apache POI `SXSSFWorkbook` con ventana de 100 filas) y `.csv` se despachan mediante `StreamingResponseBody` directamente desde cursor paginado de Aurora Reader, evitando picos de heap OOM cuando el gestor elige la vista `Todo`.
- **Seguridad CoE (SoD Strict):** `@PreAuthorize("hasAuthority('SCOPE_fija:po:cancel:read') and !hasRole('EECC')")` con filtro ABAC opcional por `custom:jefatura`.

---

## 2. Seguridad, Autenticación y Matriz SoD / ABAC

| Perfil / Rol | ID Perfil | Scope JWT Requerido | Permiso BD | Regla ABAC / SoD |
| :--- | :---: | :--- | :---: | :--- |
| `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES` | `124`, `150`, `151` | `fija:po:cancel:read` | `149` | `custom:segmento == "FIJA"`; filtro por `custom:jefatura` si aplica |
| `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR` | `106`, `149`, `4` | `fija:po:cancel:read` | `149` | Acceso nacional transversal |
| Contratas EECC (ej. `TERRITORIO_INGENIERIA_CONTRATAS`) | `127` | Bloqueado | N/A | **Bloqueo SoD estricto (`RN-GLO-002`):** HTTP `403 Forbidden` + `MSG-FIJ-602` |

---

## 3. Especificación de Endpoints REST (Contratos OpenAPI 3.0)

### 3.1 Catálogos de Filtros Iniciales
- **Método y Ruta:** `GET /api/v1/fija/po/bandeja-cancelacion/filtros`
- **Descripción:** Retorna catálogos de Subproyectos, EECC, Fases (con `fase_default` fijada al año calendario actual, ej. `2026`) y Zonales.

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T20:02:00Z",
  "status": 200,
  "data": {
    "fase_default": 2026,
    "subproyectos": [
      { "id": 102, "nombre": "FTTH BARRANCA" },
      { "id": 108, "nombre": "FTTH AREQUIPA EXPANSION" }
    ],
    "contratas": [
      { "id": 5, "nombre": "COBRA" },
      { "id": 8, "nombre": "DOMINION" }
    ],
    "fases": [2023, 2024, 2025, 2026],
    "zonales": [
      { "id": 1, "descripcion": "LIMA" },
      { "id": 3, "descripcion": "ZONAL NORTE" }
    ]
  }
}
```

---

### 3.2 Consultar Bandeja Cancelación PO (13 Columnas TO-BE)
- **Método y Ruta:** `GET /api/v1/fija/po/bandeja-cancelacion`
- **Parámetros Query:** `subproyectoId`, `eeccId`, `fase` (defecto año actual `2026`), `zonalId`, `page` (defecto `0`), `size` (`15` defecto, `30`, `45`, `-1` para Todo con tope de seguridad), `sort`.

#### Respuesta Exitosa (`200 OK`)
```json
{
  "timestamp": "2026-11-30T20:02:10Z",
  "status": 200,
  "data": {
    "content": [
      {
        "codigo_po": "2026-101360387",
        "itemplan": "26-9938563197",
        "motivo": "SIN NECESIDAD DE MATERIAL",
        "observacion": "No se requiere material por rediseño de ruta aprobada",
        "usuario_precancelacion": "CARLOS MENDOZA",
        "fecha_registro_po": "2026-01-15T10:30:00Z",
        "subproyecto": "FTTH BARRANCA",
        "zonal": "LIMA",
        "eecc": "COBRA",
        "fase": 2026,
        "area": "MAT_FO",
        "valor_material": 14850.75
      }
    ],
    "page_number": 0,
    "page_size": 15,
    "total_elements": 1,
    "total_pages": 1
  }
}
```

---

### 3.3 Exportar Bandeja en Streaming (`.xlsx` / `.csv` — 13 Columnas TO-BE)
- **Método y Ruta:** `GET /api/v1/fija/po/bandeja-cancelacion/export?format=XLSX|CSV&fase=2026&...`
- **Cabeceras de Respuesta:**
  - `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` (o `text/csv; charset=UTF-8`)
  - `Content-Disposition: attachment; filename="bandeja_cancelacion_po_20261130.xlsx"`
- **Columnas Exportadas (12 de datos operativas excluyendo el botón UI `ACCIÓN` y las columnas depuradas `TIPO`/`ESTADO`):** `PO`, `ITEMPLAN`, `MOTIVO`, `OBSERVACIÓN`, `USU. PRECAN.`, `FECHA DE REGISTRO`, `SUB PROY`, `ZONAL`, `EECC`, `FASE`, `ÁREA`, `VALOR MAT.`.

---

## 4. Esquema Relacional de Base de Datos (DDL PostgreSQL 16)

```sql
-- Esquema: fija_gestion_vr
CREATE SCHEMA IF NOT EXISTS fija_gestion_vr;

-- Índice parcial exclusivo para POs de materiales en estado Pre-cancelado (RN-FIJ-VR-010)
CREATE INDEX IF NOT EXISTS idx_po_precancelado_mat_fase
    ON fija_maestros.planobra_po (fase, id_subproyecto, id_empresa_colab, id_zonal)
    WHERE tipo_po = 'MAT' AND estado_po = 'PRE_CANCELADO';

-- Registro de solicitud de pre-cancelación originada desde HU-FIJ-028 (RN-FIJ-081)
CREATE TABLE IF NOT EXISTS fija_gestion_vr.po_cancelacion_solicitud (
    id_cancelacion_sol      BIGSERIAL PRIMARY KEY,
    codigo_po               VARCHAR(30) NOT NULL UNIQUE,
    itemplan                VARCHAR(30) NOT NULL,
    id_motivo               INTEGER NOT NULL,
    motivo_descripcion      VARCHAR(150) NOT NULL,
    observacion             TEXT NOT NULL,
    usuario_precancelacion  VARCHAR(100) NOT NULL,
    fecha_precancelacion    TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    estado_tramite          VARCHAR(25) NOT NULL DEFAULT 'PRE_CANCELADO',
    CONSTRAINT chk_obs_no_vacia CHECK (LENGTH(TRIM(observacion)) > 0)
);

-- Vista de lectura optimizada de 13 columnas TO-BE (RN-FIJ-080 / RN-FIJ-VR-012)
CREATE OR REPLACE VIEW fija_gestion_vr.vw_bandeja_cancelacion_po AS
SELECT
    po.codigo_po,
    po.itemplan,
    cs.motivo_descripcion       AS motivo,
    cs.observacion,
    cs.usuario_precancelacion,
    (
        SELECT MIN(lp.fecha_registro)
        FROM fija_gestion_vr.log_po lp
        WHERE lp.codigo_po = po.codigo_po
    )                           AS fecha_registro_po,
    po.id_subproyecto,
    sp.nombre                   AS subproyecto,
    po.id_zonal,
    z.descripcion               AS zonal,
    po.id_empresa_colab         AS id_eecc,
    ec.nombre                   AS eecc,
    po.fase,
    a.codigo                    AS area,
    po.valor_material
FROM fija_maestros.planobra_po po
JOIN fija_gestion_vr.po_cancelacion_solicitud cs
    ON cs.codigo_po = po.codigo_po
LEFT JOIN fija_maestros.subproyecto sp ON sp.id_subproyecto = po.id_subproyecto
LEFT JOIN fija_maestros.zonal z ON z.id_zonal = po.id_zonal
LEFT JOIN fija_maestros.empresa_colab ec ON ec.id_empresa_colab = po.id_empresa_colab
LEFT JOIN fija_maestros.area a ON a.id_area = po.id_area
WHERE po.tipo_po = 'MAT'
  AND po.estado_po = 'PRE_CANCELADO'
  AND po.estado_obra <> 'LIQUIDADO';
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Permiso 149)
    participant Angular as SPA Angular 18+ (Signals)
    participant APIGW as AWS API Gateway (WAF + JWT)
    participant Backend as Microservicio Fija (Spring Boot 3.3)
    participant Aurora as Aurora PostgreSQL 16 (Reader)

    Note over Gestor, Aurora: 1. Inicialización con Fase Actual 2026 Preseleccionada
    Gestor->>Angular: Navega a /cancelPO
    Angular->>Angular: PermissionGuard valida scope 'fija:po:cancel:read' (bloquea EECC)
    Angular->>APIGW: GET /api/v1/fija/po/bandeja-cancelacion/filtros
    APIGW->>Backend: Validar JWT + SoD
    Backend-->>Angular: 200 OK (Catálogos + fase_default: 2026)
    Angular-->>Gestor: Preselecciona cboFase = 2026

    Note over Gestor, Aurora: 2. Consulta Multicriterio (13 Columnas TO-BE)
    Gestor->>Angular: Selecciona filtros y pulsa "Buscar"
    Angular->>APIGW: GET /api/v1/fija/po/bandeja-cancelacion?fase=2026&page=0&size=15
    APIGW->>Backend: Validar JWT + ABAC Zonal
    Backend->>Aurora: SELECT * FROM vw_bandeja_cancelacion_po WHERE fase = 2026 LIMIT 15
    Aurora-->>Backend: Proyección con fecha_registro_po original (RN-FIJ-VR-012)
    Backend-->>Angular: 200 OK (13 columnas operativas TO-BE sin TIPO ni ESTADO)
    Angular-->>Gestor: Renderiza tblBandejaCancelacionPo

    alt Exportación Excel / CSV
        Gestor->>Angular: Clic en btnExportExcel o btnExportCsv
        Angular-->>Gestor: Notifica MSG-FIJ-610
        Angular->>APIGW: GET /bandeja-cancelacion/export?format=XLSX&fase=2026
        Backend->>Aurora: Cursor streaming
        Backend-->>Angular: 200 OK (application/vnd.openxmlformats... 13 columnas)
    else Clic en btnAccionCancelar (Columna 1)
        Gestor->>Angular: Selecciona orden a cancelar
        Angular-->>Gestor: Captura codigo_po y abre modal de confirmación HU-FIJ-294
    end
```

---

## 6. Contratos de Datos y DTOs (Java 21 Records / TypeScript Interfaces)

### 6.1 DTOs en Java 21 Records (Spring Boot 3.3.x)

```java
package com.telefonica.fija.gestionvr.application.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.List;

public final class BandejaCancelacionPoDtos {

    public record BandejaCancelacionFiltro(
        Integer subproyectoId,
        Integer eeccId,
        Integer fase,
        Integer zonalId
    ) {}

    public record PoPrecanceladaItemResponse(
        @JsonProperty("codigo_po") String codigoPo,
        @JsonProperty("itemplan") String itemplan,
        @JsonProperty("motivo") String motivo,
        @JsonProperty("observacion") String observacion,
        @JsonProperty("usuario_precancelacion") String usuarioPrecancelacion,
        @JsonProperty("fecha_registro_po") OffsetDateTime fechaRegistroPo,
        @JsonProperty("subproyecto") String subproyecto,
        @JsonProperty("zonal") String zonal,
        @JsonProperty("eecc") String eecc,
        @JsonProperty("fase") Integer fase,
        @JsonProperty("area") String area,
        @JsonProperty("valor_material") BigDecimal valorMaterial
    ) {}

    public record BandejaCancelacionPageResponse(
        @JsonProperty("content") List<PoPrecanceladaItemResponse> content,
        @JsonProperty("page_number") int pageNumber,
        @JsonProperty("page_size") int pageSize,
        @JsonProperty("total_elements") long totalElements,
        @JsonProperty("total_pages") int totalPages
    ) {}
}
```

### 6.2 Interfaces TypeScript (Angular 18+)

```typescript
export interface BandejaCancelacionFiltro {
  subproyectoId?: number | null;
  eeccId?: number | null;
  fase?: number | null;
  zonalId?: number | null;
}

export interface PoPrecanceladaItem {
  codigoPo: string;
  itemplan: string;
  motivo: string;
  observacion: string;
  usuarioPrecancelacion: string;
  fechaRegistroPo: string;
  subproyecto: string;
  zonal: string;
  eecc: string;
  fase: number;
  area: string;
  valorMaterial: number;
}
```

---

## 7. Manejo de Errores y Excepciones (RFC 7807 Problem Details)

| Código Error | HTTP Status | Mensaje / Regla | Causa y Resolución |
| :--- | :---: | :--- | :--- |
| `ERR_TOKEN_EXPIRED` | `401 Unauthorized` | `MSG-FIJ-601` | Sesión caducada; redirigir al flujo de autenticación. |
| `ERR_ACCESS_DENIED_CANCEL_PO` | `403 Forbidden` | `MSG-FIJ-602` (`RN-GLO-002`) | Usuario sin Permiso `149` o perfil EECC. |
| `ERR_EXPORT_LIMIT_EXCEEDED` | `422 Unprocessable Entity` | Protección FinOps | Exportación supera tope máximo configurado (50,000 filas); acotar por Fase o Subproyecto. |

---

## 8. Métricas, Logging Estructurado y Trazabilidad (OpenTelemetry / CloudWatch)

### 8.1 Métricas Micrometer
- `fija.po.cancelacion.consultas.total`: Contador de consultas ejecutadas por fase y zonal.
- `fija.po.cancelacion.exportaciones.total`: Contador etiquetado por formato (`XLSX`, `CSV`).
- `fija.po.cancelacion.query.latency_ms`: Histograma de latencia sobre Aurora Reader (SLO P95 < 200 ms).

### 8.2 Formato de Log Estructurado JSON
```json
{
  "timestamp": "2026-11-30T20:02:10.089Z",
  "level": "INFO",
  "service": "ms-fija-gestion-vr",
  "trace_id": "9a1b2c3d4e5f6071",
  "span_id": "1020304050607080",
  "event": "BANDEJA_CANCELACION_PO_CONSULTADA",
  "usuario_id": "GESTOR_PEX_118",
  "fase": 2026,
  "resultados": 12,
  "duracion_ms": 48
}
```

---

## 9. Componente Frontend Angular 18+ (Clean TypeScript)

```typescript
import { Component, OnInit, computed, signal } from '@angular/core';
import { FormBuilder, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { PoPrecanceladaItem } from './bandeja-cancelacion-po.models';
import { BandejaCancelacionPoService } from './bandeja-cancelacion-po.service';

@Component({
  selector: 'app-bandeja-cancelacion-po',
  standalone: true,
  imports: [ReactiveFormsModule],
  templateUrl: './bandeja-cancelacion-po.component.html',
  styleUrls: ['./bandeja-cancelacion-po.component.scss']
})
export class BandejaCancelacionPoComponent implements OnInit {

  readonly filtroForm: FormGroup;
  readonly registros = signal<PoPrecanceladaItem[]>([]);
  readonly busquedaRapida = signal<string>('');
  readonly pageSize = signal<number>(15);
  readonly pantallaCompleta = signal<boolean>(false);
  readonly cargando = signal<boolean>(false);
  readonly mensajeSistema = signal<string | null>(null);

  // Filtrado en caliente sobre las 13 columnas operativas TO-BE
  readonly registrosFiltrados = computed<PoPrecanceladaItem[]>(() => {
    const q = this.busquedaRapida().trim().toLowerCase();
    const list = this.registros();
    if (!q) return list;
    return list.filter(r =>
      Object.values(r).some(v => v !== null && v !== undefined && String(v).toLowerCase().includes(q))
    );
  });

  constructor(
    private readonly fb: FormBuilder,
    private readonly service: BandejaCancelacionPoService
  ) {
    this.filtroForm = this.fb.group({
      subproyectoId: [null],
      eeccId: [null],
      fase: [new Date().getFullYear()], // Preselección automática fase en curso (2026)
      zonalId: [null]
    });
  }

  ngOnInit(): void {
    this.service.obtenerFiltros().subscribe(resp => {
      this.filtroForm.patchValue({ fase: resp.faseDefault });
      this.onBuscar();
    });
  }

  onBuscar(): void {
    this.cargando.set(true);
    this.mensajeSistema.set(null);
    this.service.consultarBandeja(this.filtroForm.getRawValue(), 0, this.pageSize()).subscribe({
      next: (page) => {
        this.registros.set(page.content);
        if (page.content.length === 0) {
          this.mensajeSistema.set('No se encontraron registros coincidentes con los filtros aplicados.'); // MSG-FIJ-603
        }
        this.cargando.set(false);
      },
      error: () => this.cargando.set(false)
    });
  }

  onExportar(formato: 'XLSX' | 'CSV'): void {
    const total = this.registrosFiltrados().length;
    this.mensajeSistema.set(`Generando archivo de exportación con ${total} registros coincidentes.`); // MSG-FIJ-610
    this.service.exportarBandeja(formato, this.filtroForm.getRawValue());
  }

  togglePantallaCompleta(): void {
    this.pantallaCompleta.update(v => !v);
  }
}
```

---

## 10. Estrategia de Pruebas Automatizadas (TDD)

### 10.1 Pruebas Unitarias e Integración Backend (JUnit 5 + MockMvc)
- **`debeRetornarExclusivamentePoMaterialesPrecanceladas`:** Comprueba que órdenes de mano de obra (`MO`) u otros estados (`APROBADO`, `CANCELADO`) queden excluidos (`RN-FIJ-VR-010`).
- **`debeOmitirColumnasTipoYEstadoEnJsonYExportacion`:** Valida cumplimiento estricto de `RN-FIJ-080` en payload y archivo Excel/CSV.
- **`debeResolverFechaRegistroDesdeLogPoOriginal`:** Verifica `RN-FIJ-VR-012` contrastando fecha de creación de PO vs. fecha de pre-cancelación.
- **`debeRetornar403AContrataEecc`:** Verifica bloqueo perimetral SoD (`MSG-FIJ-602`).

### 10.2 Pruebas de Frontend (Jasmine / Karma)
- **`should default fase filter to 2026 on initialization`:** Verifica preselección automática del año en curso.
- **`should filter table in memory across visible columns`:** Valida `registrosFiltrados()` al digitar `"SIN NECESIDAD"`.
