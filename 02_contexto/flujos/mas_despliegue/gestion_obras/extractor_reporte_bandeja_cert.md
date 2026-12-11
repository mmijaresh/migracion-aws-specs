---
flow_id: "FLUJO-MAS-GES-EXT-BANDEJA-CERT"
name: "Flujo de Gestión de Obras: Extractor de Bandeja de Certificación Presupuestal Fija y Más Despliegue"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-022"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "generarExcelCertiPresupuestal"
  sibling_route: "generarExcelSolOcFijaMasDep"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarExcelCertiPresupuestal"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteSolCertiPresupuestal"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-017"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Bandeja de Certificación Presupuestal (`/generarExcelCertiPresupuestal`)

> **Identificador:** `FLUJO-MAS-GES-EXT-BANDEJA-CERT`  
> **Propósito Operativo:** Extraer y consolidar la bandeja transversal de solicitudes de certificación presupuestal y órdenes de compra emitidas tanto en Planta Fija como en Más Despliegue (Móvil). Provee a los controllers financieros, analistas de presupuesto de Capex/Opex y jefaturas de gestión de red la radiografía consolidada de compromisos de pago pendientes, aprobados o trabados por quiebres presupuestales ante los sistemas corporativos (SAP).  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *REPORTE BANDEJA CERT.* (Botón *Sol. OC Fija / Mas desp.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir a los analistas de finanzas y control de gestión monitorear de forma integral las solicitudes de certificación presupuestal:
1. **Consolidación Bi-Dominio (Fija y Más Despliegue):**  
   Unificar en una única vista analítica las solicitudes de OC y certificación generadas a lo largo de las distintas capas de infraestructura de telecomunicaciones (Acceso, Red Fija, Móvil, Transporte).
2. **Monitoreo de Quiebres y Bloqueos:**  
   Identificar explícitamente las solicitudes que presentan contingencias financieras o técnicas (`quiebres` y `motivo_quiebre`), posibilitando la pronta intervención antes de la fecha de cierre contable mensual.
3. **Generación Automatizada:**  
   El backend ensambla la planilla Excel con estilo corporativo y entrega el binario codificado en Base64 para guardado local inmediato en el cliente.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Certificación Presupuestal | Controller Financiero | Promotor Comercial | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Bandeja de Certificación** | I | I | I | **R** (Ejecuta m_extractor::getReporteSolCertiPresupuestal) |
| **3. Cruce de Quiebres e Importes** | I | I | I | **R** (Mapea Capa, Quiebres y Promotores) |
| **4. Descarga del Reporte de Certificación** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte Bandeja Cert."]
        start_node(["🟢 Inicio: Clic en Tarjeta REPORTE BANDEJA CERT."]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta Consolidada de Certificación"]
        show_spinner --> invoke_api["⚙️ POST /generarExcelCertiPresupuestal"]
        invoke_api --> exec_query["⚙️ Ejecutar m_extractor::getReporteSolCertiPresupuestal"]
        exec_query --> receive_dataset["📦 Dataset Fija y Móvil con Quiebres"]
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        receive_dataset --> build_sheet["📊 Construir Hoja DETALLE"]
        build_sheet --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_dl["💾 Descarga Automática de Certificación"]
        trigger_dl --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Reporte de Certificación Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista de Presupuesto / Controller
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "Sol. OC Fija / Mas desp." (generarExcelCertiPresupuestal)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /generarExcelCertiPresupuestal {}
    Core->>Core: 4. Validar sesión activa
    Core->>Model: 5. getReporteSolCertiPresupuestal()
    Model->>DB: 6. SELECT solicitud_certificacion + planobra + quiebres
    DB-->>Model: 7. Registros de solicitudes consolidadas
    Model-->>Core: 8. Array de solicitudes
    Core->>Core: 9. Generar libro Excel con PhpSpreadsheet
    Core-->>UI: 10. JSON { error: 0, archivo: "data:application/vnd.ms-excel;base64,..." }
    UI->>UI: 11. Descargar automáticamente archivo Excel en cliente
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **CAPA** | `fila.capa` | Texto | Tipología o red de infraestructura (Fija, Móvil, Transporte). |
| 2 | **FECHA SOLICITUD** | `fila.fecha_creacion` | Fecha-Hora | Timestamp de radicación de la solicitud de certificación. |
| 3 | **CODIGO SOLICITUD** | `fila.codigo_solicitud` | Alfanumérico | Identificador único de la solicitud de certificación presupuestal. |
| 4 | **IMPORTE** | `fila.importe` | Numérico (12,2) | Monto monetario sujeto a certificación presupuestal. |
| 5 | **ITEMPLAN** | `fila.itemplan` | Alfanumérico | Identificador único de 13 caracteres de la obra asociada. |
| 6 | **ORDEN DE COMPRA** | `fila.orden_compra` | Alfanumérico | Número oficial de la OC expedida por SAP. |
| 7 | **PEP1** | `fila.pep1` | Texto | Elemento PEP Nivel 1 asignado al proyecto. |
| 8 | **PROYECTO** | `fila.proyectoDesc` | Texto | Nombre descriptivo del proyecto de inversión corporativo. |
| 9 | **TIPO MONEDA** | `fila.tipo_moneda` | Texto | Divisa de la solicitud: `PEN` (Soles) o `USD` (Dólares). |
| 10 | **ESTADO SOLICITUD** | `fila.estado_solicitud` | Texto | Estado del trámite: Pendiente, En Aprobación, Atendida, Rechazada. |
| 11 | **QUIEBRES** | `fila.quiebres` | Texto | Indicador o estado de quiebre presupuestal si existe contingencia. |
| 12 | **MOTIVO QUIEBRE** | `fila.motivo_quiebre` | Texto | Detalle descriptivo de la causa del quiebre presupuestal. |
| 13 | **PROMOTOR** | `fila.promotor` | Texto | Nombre del promotor o gestor comercial que originó el requerimiento. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor Bandeja Certificación Presupuestal
  version: 1.0.0
paths:
  /api/v1/extractores/certificaciones-presupuestales:
    post:
      summary: Extrae consolidado de solicitudes de certificación presupuestal Fija y Más Despliegue
      operationId: extraerReporteCertificacionesPresupuestales
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con la bandeja de certificación
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token JWT no válido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión autenticada vigente.
- **RN-MAS-010 (Estados de Certificación):** Refleja fielmente el estado de tramitación de la certificación ante el ERP corporativo.
- **RN-MAS-017 (Trazabilidad de Quiebres Presupuestales):** Toda solicitud con insuficiencia de saldo PEP debe reflejar el código de quiebre y justificación correspondiente.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarExcelCertiPresupuestal` y `m_extractor::getReporteSolCertiPresupuestal`. |

