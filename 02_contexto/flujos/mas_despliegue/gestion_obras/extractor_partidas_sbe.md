---
flow_id: "FLUJO-MAS-GES-EXT-PARTIDAS-SBE"
name: "Flujo de Gestión de Obras: Extractor de Catálogo y Tarifario de Partidas SBE"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-021"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarPartidaSBE"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarPartidaSBE"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReportePartidaSBE"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Partidas SBE (`/generarPartidaSBE`)

> **Identificador:** `FLUJO-MAS-GES-EXT-PARTIDAS-SBE`  
> **Propósito Operativo:** Extraer y consolidar la matriz tarifaria de partidas asociadas al esquema SBE (Small Business Enterprise / Subproyectos Especiales) de Más Despliegue. Permite a los analistas de baremos y contratas contrastar las tarifas unitarias vigentes por subproyecto, zona geográfica y empresa colaboradora, garantizando la transparencia en las cotizaciones y liquidaciones contractuales.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *PARTIDAS SBE* (Botón *Partidas SBE*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la consulta y extracción ágil del catálogo de baremos especiales SBE:
1. **Mapeo Integral de Tarifas por Zona y Subproyecto:**  
   Relacionar cada código de partida técnica con su costo asociado, diferenciado por ámbito zonal (Lima vs Provincias) y tipología de subproyecto móvil.
2. **Segregación Multitenant:**  
   Las contratas acceden únicamente a los precios de baremo convenidos en sus acuerdos marcos (`idEECC`), mientras que la jefatura de costes de Telefónica accede al tarifario integral multiproveedor.
3. **Descarga Directa mediante Hoja de Cálculo:**  
   El backend ensambla y retorna la planilla Excel codificada en Base64 para guardado local en el equipo del analista.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Baremos / Tarifas | Empresa Colaboradora (EECC) | Supervisor de Costos | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Tarifario SBE** | I | I | I | **R** (Ejecuta m_extractor::getReportePartidaSBE) |
| **3. Ensamblado de Columnas y Costos** | I | I | I | **R** (Formatea Partidas y Zonas) |
| **4. Descarga del Catálogo SBE** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte Partidas SBE"]
        start_node(["🟢 Inicio: Clic en Tarjeta PARTIDAS SBE"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta de Tarifas SBE"]
        show_spinner --> invoke_api["⚙️ POST /generarPartidaSBE"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata?"}
        check_eecc -- "Sí" --> set_eecc["🔒 Restringir por idEECC"]
        check_eecc -- "No" --> set_all["🌐 Consultar Matriz Completa"]
        set_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReportePartidaSBE"]
        set_all --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        exec_query --> build_sheet["📊 Construir Hoja con Tarifas SBE"]
        build_sheet --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_dl["💾 Descarga Automática PARTIDAS_SBE.xls"]
        trigger_dl --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Catálogo SBE Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista de Baremos / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "Partidas SBE" (generarPartidaSBE)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarPartidaSBE {}
    Core->>Core: 4. Validar sesión e inferir idEECC
    Core->>Model: 5. getReportePartidaSBE(idEECC, idUsuario)
    Model->>DB: 6. SELECT partidas + subproyecto + empresa_colab + costos_sbe
    DB-->>Model: 7. Registros tarifarios SBE
    Model-->>Core: 8. Dataset de partidas SBE
    Core->>Core: 9. Generar libro Excel con PhpSpreadsheet
    Core-->>UI: 10. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 11. Descargar archivo en navegador PARTIDAS_SBE.xls
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **CODIGO** | `par.codigo` | Alfanumérico | Código oficial de catálogo de la partida técnica. |
| 2 | **PARTIDA** | `par.descPartida` | Texto | Descripción detallada de la labor técnica baremada. |
| 3 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Nombre descriptivo del subproyecto aplicable. |
| 4 | **EECC** | `ec.empresaColabDesc` | Texto | Contratista vinculada a la escala de costes. |
| 5 | **ZONA** | `z.zona` | Texto | Región tarifaria (Lima Metropolitana, Provincias Costa, Sierra, Selva). |
| 6 | **COSTO** | `par.costo` | Numérico (10,2) | Tarifa pactada por unidad de medida del baremo. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Partidas SBE Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/partidas-sbe:
    post:
      summary: Extrae tarifario y catálogo de partidas SBE
      operationId: extraerReportePartidasSbe
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con la matriz de partidas SBE
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token no proporcionado
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión de usuario válida.
- **RN-MAS-005 (Aislamiento por Contrata):** Si el solicitante pertenece a una EECC, el tarifario se limita estrictamente a sus tarifas acordadas.
- **RN-MAS-016 (Vigencia de Tarifas SBE):** Solo se extraen partidas activas configuradas bajo la modalidad SBE.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarPartidaSBE` y `m_extractor::getReportePartidaSBE`. |

