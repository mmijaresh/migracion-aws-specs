---
flow_id: "FLUJO-MAS-GES-EXT-LIC-EIA"
name: "Flujo de Gestión de Obras: Extractor de Licencias y Permisos EIA"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-018"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarLicenciaEIA"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarLicenciaEIA"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getLicencia"
target_architecture:
  frontend: "Angular 18+ (Direct File Download / Blob Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming CSV/XLSX)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-013"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Licencias EIA (`/generarLicenciaEIA`)

> **Identificador:** `FLUJO-MAS-GES-EXT-LIC-EIA`  
> **Propósito Operativo:** Extraer y consolidar el estado de tramitación de licencias y permisos municipales, sectoriales y de Evaluación de Impacto Ambiental (EIA tipo 3). Facilita a las áreas legales, regulatorias, de gestión ambiental y contratistas auditar los números de expediente, vigencia de permisos, entidades emisoras (Ministerio de Transportes, Municipalidades, SERFOR), comprobantes de pago de tasas administrativas y estados de aprobación.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *LICENCIA EIA.* (Enlace directo *LICENCIA EIA.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la descarga directa e inmediata del padrón de licencias ambientales y sectoriales asociadas a obras de telecomunicaciones:
1. **Filtro Específico por Categoría de Licencia EIA (`flg_tipo = 3`):**  
   Focaliza la consulta en trámites de certificación ambiental, DIA (Declaración de Impacto Ambiental) y permisos regulatorios exigidos por el MTC y entidades locales.
2. **Segregación Multitenant por Contratista:**  
   Si el usuario autenticado pertenece a una EECC, el sistema restringe los resultados a los expedientes ingresados bajo sus órdenes de trabajo (`idEECC`). Los usuarios centrales de Telefónica visualizan el consolidado nacional.
3. **Descarga Directa mediante Stream HTTP:**  
   El backend transmite el contenido directamente mediante encabezados de archivo adjunto (`Content-disposition: attachment; filename="Licencia_EIA.csv"`), optimizando la entrega sin requerir renderizados intermedios pesados.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista Legal / Ambiental | Empresa Colaboradora (EECC) | Supervisor de Permisos | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Descarga** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Licencias EIA** | I | I | I | **R** (Ejecuta m_extractor::getLicencia(3)) |
| **3. Formateo y Generación Stream** | I | I | I | **R** (Genera Archivo CSV/TSV) |
| **4. Recepción en Navegador** | **A / R** | **A / R** | R | **S** (Descarga Directa en Cliente) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Descarga de Licencias"]
        start_node(["🟢 Inicio: Clic en Enlace LICENCIA EIA."]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> invoke_stream["⚙️ GET /generarLicenciaEIA"]
    end

    subgraph S2 ["2. Consulta y Filtrado por Dominio"]
        invoke_stream --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Filtrar por idEmpresaColab"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Universo Nacional"]
        filter_eecc --> exec_query["⚙️ Ejecutar m_extractor::getLicencia(3, idEECC)"]
        filter_all --> exec_query
    end

    subgraph S3 ["3. Streaming y Entrega de Archivo"]
        exec_query --> stream_csv["📦 Escribir Encabezados y Filas en php://output"]
        stream_csv --> trigger_save["💾 Descarga Inmediata Licencia_EIA.csv"]
        trigger_save --> end_node(["🔴 Fin: Archivo Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista Legal / Contratista
    participant UI as Navegador Web
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en enlace <a href="generarLicenciaEIA">
    UI->>Core: 2. GET /generarLicenciaEIA
    Core->>Core: 3. Validar sesión y establecer headers de adjunto
    Core->>Model: 4. getLicencia(flg_tipo = 3, idEECC)
    Model->>DB: 5. SELECT itemplan_licencias + entidades + comprobantes
    DB-->>Model: 6. Registros de expedientes de licencias EIA
    Model-->>Core: 7. Array de licencias
    Core->>UI: 8. Streaming de contenido delimitado (CSV/TSV)
    UI-->>Usuario: 9. Guardar archivo en disco Licencia_EIA.csv
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Generado
| N° | Nombre de Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN** | `l.itemplan` | Alfanumérico | Identificador único de 13 caracteres de la obra. |
| 2 | **ESTADO PLAN** | `ep.estadoPlanDesc` | Texto | Estado del Itemplan (En Obra, Preliquidado, etc.). |
| 3 | **EE.CC.** | `ec.empresaColabDesc` | Texto | Razón social de la contratista responsable de tramitar la licencia. |
| 4 | **ENTIDAD** | `ent.entidadDesc` | Texto | Nombre de la entidad emisora (MTC, Municipalidad Provincial, etc.). |
| 5 | **COD. EXPEDIENTE** | `l.codigo_expediente` | Alfanumérico | Número oficial del expediente administrativo ante la entidad. |
| 6 | **TIPO** | `l.tipoLicenciaDesc` | Texto | Modalidad de trámite o permiso ambiental (EIA / DIA / Permiso MTC). |
| 7 | **DISTRITO** | `d.distritoDesc` | Texto | Distrito geográfico donde se ubica el sitio de la obra. |
| 8 | **FECHA INICIO** | `l.fecha_inicio` | Fecha | Fecha de ingreso o inicio del trámite ante la entidad. |
| 9 | **FECHA FIN** | `l.fecha_fin` | Fecha | Fecha de otorgamiento o caducidad del permiso concedido. |
| 10 | **USUARIO REG. LIC.**| `u.nombreCompleto` | Texto | Nombre del usuario que registró el trámite en HubLean. |
| 11 | **FECHA REG. LIC.** | `l.fecha_registro` | Fecha-Hora | Timestamp exacto de creación del registro en el sistema. |
| 12 | **ESTADO LIC.** | `el.estadoLicenciaDesc`| Texto | Situación: En Trámite, Aprobada, Observada, Subsanada, Rechazada. |
| 13 | **COMPROBANTE** | `comp.nro_comprobante` | Alfanumérico | Número de comprobante de pago de tasa administrativa / derecho de trámite. |
| 14 | **FECHA EMISION** | `comp.fecha_emision` | Fecha | Fecha de emisión de la factura o recibo de pago de tasa. |
| 15 | **MONTO** | `comp.monto` | Numérico (10,2) | Importe económico pagado a la entidad por la tasa de tramitación. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Licencias Ambientales Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/licencias-eia:
    get:
      summary: Descarga directa de licencias y expedientes EIA
      operationId: extraerReporteLicenciasEia
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo CSV generado en tiempo real
          content:
            text/csv:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token JWT inválido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Rechaza el acceso si el usuario no cuenta con sesión vigente.
- **RN-MAS-005 (Aislamiento por Contrata):** Si el usuario es de contrata, se filtra obligatoriamente por su `idEmpresaColab`.
- **RN-MAS-013 (Restricción por Tipo EIA):** La consulta aplica exclusivamente el discriminador `flg_tipo = 3` para licencias ambientales.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarLicenciaEIA` y `m_extractor::getLicencia(3)`. |

