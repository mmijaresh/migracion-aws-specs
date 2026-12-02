---
id: "HU-FIJ-293"
title: "Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales"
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
technical_stack:
  frontend: "Angular 18+ (Standalone Components / Signals / Reactive Forms / Tailwind CSS)"
  backend: "Spring Boot 3.3.x (Java 21 LTS / JPA Reader / Streaming Export)"
  database: "Amazon Aurora PostgreSQL 16 (Serverless v2 Reader)"
last_updated: "2026-12-02"
---

# HU-FIJ-293 — Consulta y Filtrado Multicriterio en Bandeja Cancelación PO de Materiales

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor Oficial |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-293` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos - Gestión VR) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `gestion_vr` (Gestión de Vales de Reserva y Materiales) |
| **Flujo Asociado** | `FL-FIJ-RT-CANCELPO` |
| **Ruta del Flujo** | [gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md) |
| **Historia Precedente** | `HU-FIJ-028` (Solicitud de Pre-Cancelación de PO de Materiales desde Detalle del ItemPlan) |
| **Historia Consecuente** | `HU-FIJ-294` (Aprobación Transaccional de Cancelación Definitiva de PO con Asiento en `LOG PO`) |
| **Estado Actual** | `Generated` |
| **Prioridad** | Alta |

### Narrativa de la Historia de Usuario
**COMO** Gestor de Integratel (TDP) autorizado con Permiso `149`,  
**QUIERO** acceder a la consola `/cancelPO`, filtrar por `Subproyecto`, `EECC`, `Fase` (con preselección automática del año en curso `2026`) y `Zonal`, y visualizar la grilla interactiva optimizada TO-BE de 13 columnas operativas (depurando formalmente las columnas redundantes `TIPO` y `ESTADO` conforme a `RN-FIJ-080`) con las órdenes de materiales en estado `Pre-cancelado`, examinando `Motivo`, `Observación`, `Usuario de Pre-cancelación`, `Fecha de Registro` original de la PO (`RN-FIJ-VR-012`) y `Valor Material` acumulado,  
**PARA** auditar, fiscalizar y justificar técnicamente la procedencia de cada anulación de materiales antes de autorizar su cancelación definitiva (`HU-FIJ-294`), con una interfaz limpia y libre de intervención de contratistas.

### Alcance de la Historia
- **Dentro del Alcance:**
  - Acceso exclusivo para los 6 perfiles TDP autorizados con Permiso `149` (`124`, `150`, `151`, `106`, `149`, `4`) y bloqueo perimetral SoD a contratistas EECC (`MSG-FIJ-602`).
  - Panel de filtros `pnlFiltrosCancelacion` con `cboSubProyecto`, `cboEecc`, `cboFase` (preselecciona automáticamente `2026`), `cboZonal` y botón `btnBuscar`.
  - Barra utilitaria: `cboPaginacion` (`15` por defecto, `30`, `45`, `Todo`), `btnPrint`, `btnFullScreen`, `btnExportExcel` (`.xlsx`), `btnExportCsv` (`.csv`) y buscador dinámico en memoria `txtBuscarRegistros` (debounce 300 ms).
  - Grilla TO-BE de **13 columnas operativas** (`RN-FIJ-080`), eliminando en pantalla y exportables las columnas invariantes del AS-IS `TIPO` (`MAT`) y `ESTADO` (`Pre-cancelado`).
  - Exposición estricta de la fecha original de alta de la PO desde su historial en `FECHA DE REGISTRO` (`RN-FIJ-VR-012`).
  - Botón `btnAccionCancelar` en columna `ACCIÓN` que abre el modal confirmatorio hacia `HU-FIJ-294`.
- **Fuera del Alcance:**
  - Solicitud inicial de pre-cancelación desde el Detalle del ItemPlan (`HU-FIJ-028`).
  - Confirmación y ejecución transaccional de cancelación definitiva y asiento en `LOG PO` (`HU-FIJ-294`).
  - Órdenes de mano de obra (`MO`).

### Flujo Operativo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario accede a /cancelPO"]) --> CheckPerm{"¿Permiso 149 y<br/>no EECC? (RN-GLO-002)"}
    CheckPerm -- No --> Deny["🔴 Bloqueo: MSG-FIJ-602"]
    CheckPerm -- Sí --> Init["Preseleccionar cboFase = 2026<br/>Consultar POs MAT en Pre-cancelado"]
    Init --> HasRows{"¿Coincidencias?"}
    HasRows -- No --> Empty["Mostrar MSG-FIJ-603"]
    HasRows -- Sí --> Render["Renderizar 13 columnas TO-BE (RN-FIJ-080)<br/>Fecha original de PO (RN-FIJ-VR-012)"]
    Render --> Action{"Acción Gestor"}
    Action -- Exportar XLSX / CSV --> Export["MSG-FIJ-610 + Streaming 13 columnas"]
    Action -- Clic en btnAccionCancelar --> Next294["Abrir modal confirmación (HU-FIJ-294)"]
    Next294 --> EndFlow(["🟢 Fin de Consulta"])
```

---

## Sección 2: Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Inicialización con fase `2026` preseleccionada y grilla de 13 columnas (Happy Path)
- **Dado que** un Gestor TDP con Permiso `149` accede a `/cancelPO`,
- **Cuando** finaliza la carga y pulsa `btnBuscar`,
- **Entonces** `cboFase` muestra `2026` preseleccionado y `tblBandejaCancelacionPo` lista únicamente POs de materiales en estado `Pre-cancelado` con 15 registros por defecto y exactamente 13 columnas operativas TO-BE.

### Escenario 2: Depuración formal de `TIPO` y `ESTADO` (`RN-FIJ-080`)
- **Dado que** el gestor visualiza o exporta la grilla (`.xlsx` / `.csv`),
- **Entonces** verifica las 13 columnas TO-BE y constata la eliminación de `TIPO` y `ESTADO`.

### Escenario 3: Filtrado por subproyecto y búsqueda dinámica en caliente
- **Dado que** el gestor filtra por `"FTTH BARRANCA"` y escribe `"SIN NECESIDAD"` en `txtBuscarRegistros`,
- **Entonces** la tabla filtra instantáneamente en memoria cliente sin recargar la página.

### Escenario 4: Verificación semántica de `FECHA DE REGISTRO` (`RN-FIJ-VR-012`)
- **Dado que** una PO fue creada el `"2026-01-15 10:30:00"` y pre-cancelada el `"2026-02-14 18:45:00"`,
- **Entonces** `lblFechaRegistro` muestra `"2026-01-15 10:30:00"`.

### Escenario 5: Bloqueo perimetral a Empresas Colaboradoras (`RN-GLO-002`)
- **Dado que** un usuario de contrata intenta acceder a `/cancelPO`,
- **Entonces** el backend retorna HTTP `403 Forbidden` y se despliega `MSG-FIJ-602`.

---

## Sección 3: Reglas de Negocio Oficiales y Catálogo de Mensajes

### 3.1 Reglas de Negocio Oficiales

| Código Regla | Nombre Oficial | Condición Operativa |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría e Inmutabilidad | Códigos de PO, ItemPlan y montos son de solo lectura. |
| `RN-GLO-002` | Autenticación y SoD | Acceso exclusivo Permiso `149`; bloqueo total a EECC. |
| `RN-FIJ-001` | Consistencia de Obras en Curso | Solo órdenes de obras activas (no liquidadas). |
| `RN-FIJ-080` | Depuración de Columnas Redundantes | Supresión de `TIPO` y `ESTADO` en pantalla y exportables `.xlsx`/`.csv` (13 columnas TO-BE). |
| `RN-FIJ-081` | Encolamiento de PO Materiales en `Pre-cancelado` | Anulaciones de PO materiales desde `HU-FIJ-028` transicionan a `Pre-cancelado` con motivo y observación obligatorios. |
| `RN-FIJ-VR-010` | Criterio de Visibilidad | Solo POs `MAT` en estado `Pre-cancelado`. |
| `RN-FIJ-VR-012` | Semántica de `FECHA DE REGISTRO` | Fecha de alta original de la PO en su log histórico. |

### 3.2 Catálogo Oficial de Mensajes

| Código | Texto Oficial | Contexto |
| :---: | :--- | :--- |
| `MSG-FIJ-601` | `"Su sesión ha expirado, ingrese nuevamente."` | Caducidad de token/sesión. |
| `MSG-FIJ-602` | `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Cancelación PO."` | Usuario sin Permiso `149` o rol EECC. |
| `MSG-FIJ-603` | `"No se encontraron registros coincidentes con los filtros aplicados."` | Consulta sin filas. |
| `MSG-FIJ-610` | `"Generando archivo de exportación con [CANTIDAD] registros coincidentes."` | Exportación `.xlsx` / `.csv`. |

---

## Sección 4: Especificación Técnica y Contratos OpenAPI

### 4.1 Contratos REST (OpenAPI 3.0)
- `GET /api/v1/fija/po/bandeja-cancelacion/filtros`: Catálogos iniciales y `fase_default: 2026`.
- `GET /api/v1/fija/po/bandeja-cancelacion`: Proyección paginada de 13 columnas TO-BE (`SCOPE_fija:po:cancel:read`, Aurora Reader).
- `GET /api/v1/fija/po/bandeja-cancelacion/export`: Descarga streaming `.xlsx` (SXSSFWorkbook) o `.csv` con 13 columnas TO-BE.

### 4.2 Modelo de Datos (PostgreSQL 16 Aurora)
- Índice parcial `idx_po_precancelado_mat_fase` (`WHERE tipo_po = 'MAT' AND estado_po = 'PRE_CANCELADO'`) y vista `fija_gestion_vr.vw_bandeja_cancelacion_po` resolviendo `MIN(log_po.fecha_registro)`.

### 4.3 Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Permiso 149)
    participant Angular as SPA Angular 18+
    participant Backend as Spring Boot 3.3
    participant Aurora as Aurora PostgreSQL 16 (Reader)

    Gestor->>Angular: Accede a /cancelPO
    Angular->>Backend: GET /bandeja-cancelacion/filtros
    Backend-->>Angular: 200 OK (fase_default: 2026)
    Angular->>Backend: GET /bandeja-cancelacion?fase=2026&page=0&size=15
    Backend->>Aurora: SELECT vw_bandeja_cancelacion_po
    Aurora-->>Backend: Proyección 13 columnas + fecha original PO
    Backend-->>Angular: 200 OK (PageResponse TO-BE)
    Angular-->>Gestor: Renderiza grilla optimizada y utilidades
```

---

## Sección 5: Trazabilidad, Dependencias y Evidencias Visuales

### 5.1 Matriz de Trazabilidad
- **Módulo:** HubLean → Gestión VR → Bandeja Cancelación PO (`/cancelPO`).
- **Flujo Madre:** `FL-FIJ-RT-CANCELPO` ([gestion_vr-bandeja_cancelacion_po.md](../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_cancelacion_po.md)).
- **Permiso:** ID `149` (`SCOPE_fija:po:cancel:read`, 6 perfiles TDP).
- **Predecesora:** `HU-FIJ-028` | **Sucesora:** `HU-FIJ-294`.

### 5.2 Evidencia Visual Local

![Filtros y Grilla Principal](assets/Filtros%20y%20Grilla%20principal.png)
*Figura 1: Panel de filtros (Fase 2026 preseleccionada), barra utilitaria y grilla AS-IS que respalda la depuración TO-BE de las columnas `TIPO` y `ESTADO` (`RN-FIJ-080`).*

### 5.3 Enlaces a Entregables Hermanos en el Repositorio
- [HU-FIJ-293-funcional.md](HU-FIJ-293-funcional.md) — Especificación Funcional Detallada (10 Secciones).
- [HU-FIJ-293-funcional.html](HU-FIJ-293-funcional.html) — Visor Interactivo Funcional (Tailwind + Mermaid Pan & Zoom).
- [HU-FIJ-293-tecnica.md](HU-FIJ-293-tecnica.md) — Especificación Técnica SDD (Spring Boot 3 + Aurora Reader + Streaming Export).
- [HU-FIJ-293-tecnica.html](HU-FIJ-293-tecnica.html) — Visor Interactivo Técnico en Dark Mode.
