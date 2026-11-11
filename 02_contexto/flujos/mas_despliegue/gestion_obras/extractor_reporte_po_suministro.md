---
flow_id: "FLUJO-MAS-GES-EXT-PO-SUMINISTRO"
name: "Flujo de Gestión de Obras: Extractor de PO de Suministro y Materiales"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-024"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarReporteEquipo"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "getReporteEquipos"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteEquipos"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-019"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de PO de Suministro (`/generarReporteEquipo`)

> **Identificador:** `FLUJO-MAS-GES-EXT-PO-SUMINISTRO`  
> **Propósito Operativo:** Extraer y consolidar el padrón de Purchase Orders (PO) de suministro de equipos, kits y materiales de red móvil (antenas, RRU, BBU, gabinetes, herrajes y cables). Permite a los gestores logísticos, almacenes centrales, analistas de compras y contratas auditar la entrega de equipamiento, cotejando vales de reserva (VR), grafos de proyecto, elementos PEP1/PEP2 y las variaciones entre cantidades iniciales solicitadas versus cantidades finales consumidas.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *REPORTE PO SUMINISTRO* (Botón *Po Suministro*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la extracción analítica y técnica de materiales y equipamiento asignados a las obras de telecomunicaciones:
1. **Control de Equipos y Kits por Itemplan:**  
   Detallar cada ítem suministrado con su código de material SAP, descripción técnica, cantidad asignada por kit y costo unitario.
2. **Seguimiento Logístico y Contable:**  
   Vincular el suministro con el Vale de Reserva (`VR`), número de `GRAFO`, y cuentas de imputación `PEP1`/`PEP2` de la obra.
3. **Control de Mermas y Conciliación Final:**  
   Contrastar las unidades y costos iniciales despachados (`cantidad_inicial` y `costo_total_equipo`) con los efectivamente instalados y liquidados en campo (`cantidad_final` y `costo_total_final`).
4. **Descarga Automatizada en Cliente:**  
   Genera una hoja de cálculo Excel (`LISTA_PO_EQUIPO_<timestamp>.xlsx`) transmitida en formato Base64 para guardado local directo.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor Logístico / Materiales | Empresa Colaboradora (EECC) | Supervisor de Almacén | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de POs de Suministro** | I | I | I | **R** (Ejecuta m_extractor::getReporteEquipos) |
| **3. Cruce de Vales de Reserva y Grafos** | I | I | I | **R** (Calcula Metrados y Costos Finales) |
| **4. Descarga de Planilla de Equipos** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte PO Suministro"]
        start_node(["🟢 Inicio: Clic en Tarjeta REPORTE PO SUMINISTRO"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta Logística de Equipamiento"]
        show_spinner --> invoke_api["⚙️ POST /generarReporteEquipo"]
        invoke_api --> exec_query["⚙️ Ejecutar m_extractor::getReporteEquipos"]
        exec_query --> check_records{"❓ ¿Existen Registros de Equipos?"}
        check_records -- "No" --> error_msg["⚠️ Notificar: No hay equipos configurados"]
        check_records -- "Sí" --> receive_dataset["📦 Dataset de PO Suministro y Kits"]
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        receive_dataset --> build_sheet["📊 Construir Hoja DETALLE EQUIPO"]
        build_sheet --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_dl["💾 Descarga Automática LISTA_PO_EQUIPO.xlsx"]
        trigger_dl --> hide_spinner["✅ Ocultar Spinner Global"]
        error_msg --> hide_spinner
        hide_spinner --> end_node(["🔴 Fin: Reporte de Suministros Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor Logístico / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "Po Suministro" (generarReporteEquipo)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarReporteEquipo {}
    Core->>Core: 4. Validar sesión de usuario
    Core->>Model: 5. getReporteEquipos()
    Model->>DB: 6. SELECT ptr_equipo + detalle_materiales + vales_reserva
    DB-->>Model: 7. Registros de equipamiento y suministro
    Model-->>Core: 8. Array de equipos
    Core->>Core: 9. Construir libro Excel con 21 columnas operativas
    Core-->>UI: 10. JSON { error: 0, archivo: "data:...;base64,...", nombreArchivo: "LISTA_PO_EQUIPO_..." }
    UI->>UI: 11. Descargar archivo en cliente
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN** | `fila.itemplan` | Alfanumérico | Código identificador de 13 caracteres de la obra. |
| 2 | **PO SUMINISTRO** | `fila.ptr_equipo` | Alfanumérico | Código de la PO o PTR de materiales de suministro. |
| 3 | **ESTADO** | `fila.estado` | Texto | Estado de la PO de suministro (Generada, Atendida, Liquidada). |
| 4 | **ESTACION** | `fila.estacionDesc` | Texto | Nombre descriptivo de la estación base o sitio móvil. |
| 5 | **AREA** | `fila.areaDesc` | Texto | Especialidad técnica (Equipos, Energía, Transmisión, Clima). |
| 6 | **PEP1** | `fila.pep1` | Texto | Código de elemento PEP Nivel 1. |
| 7 | **PEP2** | `fila.pep2` | Texto | Código de elemento PEP Nivel 2 para imputación contable. |
| 8 | **GRAFO** | `fila.grafo` | Alfanumérico | Código del grafo de la actividad en SAP PS. |
| 9 | **VR** | `fila.vale_reserva` | Alfanumérico | Número oficial del Vale de Reserva de material en almacén. |
| 10 | **COSTO TOTAL** | `fila.costo_total` | Numérico (12,2) | Costo acumulado del suministro. |
| 11 | **USU. REG.** | `fila.usuario_registro` | Texto | Usuario que dio de alta la asignación de materiales. |
| 12 | **FEC. REG.** | `fila.fecha_registro` | Fecha-Hora | Timestamp de radicación de la orden de suministro. |
| 13 | **CODIGO EQUIPO** | `fila.codigo_equipo` | Alfanumérico | Código de catálogo del equipo o material suministrado. |
| 14 | **NOMBRE EQUIPO** | `fila.nombre_equipo` | Texto | Denominación técnica completa del equipo/accesorio. |
| 15 | **CANTIDAD KIT** | `fila.cantidad_kit` | Numérico (8,2) | Cantidad de unidades estándar por kit. |
| 16 | **COSTO EQUIPO** | `fila.costo_equipo` | Numérico (10,2) | Precio unitario del material en catálogo. |
| 17 | **CANTIDAD INICIAL** | `fila.cantidad_inicial`| Numérico (10,2) | Metrado de unidades inicialmente despachadas. |
| 18 | **CANTIDAD FINAL** | `fila.cantidad_final` | Numérico (10,2) | Metrado de unidades realmente instaladas y validadas. |
| 19 | **COSTO TOTAL EQUIPO**| `fila.costo_total_equipo`| Numérico (12,2)| Importe inicial presupuestado (Cantidad Inicial x Costo Unitario). |
| 20 | **COSTO TOTAL FINAL** | `fila.costo_total_final` | Numérico (12,2)| Importe final liquidado (Cantidad Final x Costo Unitario). |
| 21 | **OBSERVACION** | `fila.observacion` | Texto | Comentarios o incidencias de entrega de almacén. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor PO Suministro y Equipos Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/po-suministro:
    post:
      summary: Extrae consolidado de POs de suministro y materiales
      operationId: extraerReportePoSuministro
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con el padrón de PO suministro
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token inválido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión corporativa autenticada.
- **RN-MAS-005 (Aislamiento por Contrata):** Si el usuario es de contrata, solo se extraen los suministros asignados a sus proyectos.
- **RN-MAS-019 (Integridad de Vales de Reserva):** Toda PO de suministro debe asociar un Vale de Reserva (`VR`) válido generado contra el inventario central.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::getReporteEquipos` y `m_extractor::getReporteEquipos` con 21 columnas logísticas. |

