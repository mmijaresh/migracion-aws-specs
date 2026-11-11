---
flow_id: "FLUJO-MAS-GES-EXT-MOVIMIENTOS-IP"
name: "Flujo de Gestión de Obras: Extractor de Movimientos y Línea de Vida de Itemplan"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-025"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "get-data-movimientos-itemplan"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "getDataMovimientosIp"
  service_library: "libraries/reports/MovimientosipReportService.php"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteMovimientosIp"
target_architecture:
  frontend: "Angular 18+ (Direct File Download / Blob Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Movimientos y Línea de Vida Itemplan (`/get-data-movimientos-itemplan`)

> **Identificador:** `FLUJO-MAS-GES-EXT-MOVIMIENTOS-IP`  
> **Propósito Operativo:** Extraer la bitácora completa de tiempos y transiciones de estado (Lead Time / Time to Market) experimentadas por cada Itemplan a lo largo de su ciclo de vida operacional y de gobernanza financiera. Registra la marca de tiempo exacta de hitos clave: registro inicial, pase a aprobación, generación de OC, inicio de obra, preliquidación, liquidación final, firmas digitales jerárquicas (Jefe EECC, Supervisor, Jefe TDP, Gerente) y certificación final ante el ERP contable.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *MOVIMIENTOS ITEMPLAN* (Botón *MOVIMIENTOS ITEMPLAN*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer a la gerencia técnica, control de gestión y analistas de eficiencia operativa la trazabilidad milimétrica de los tiempos de atención:
1. **Auditoría de Hitos Temporales (Línea de Vida):**  
   Poblar en columnas independientes cada una de las 12 etapas secuenciales de una obra, permitiendo calcular cuellos de botella operacionales (duración en días entre fases).
2. **Restricción de Acceso Exclusivo a Telefónica (`$this->isTdp`):**  
   Este extractor contiene métricas estratégicas y confidenciales de gestión de contratistas, por lo que su consumo está estrictamente vedado a contratas externas, admitiendo únicamente identidades con correo o perfil corporativo interno de Telefónica / Integratel.
3. **Soporte Dual (JSON y Excel Streaming):**  
   El endpoint soporta tanto invocación por parámetros de consulta (`?tipo=excel` para descarga directa en ventana emergente vía streaming) como payload estructurado (`?tipo=json` para integración con tableros de BI o microservicios analíticos).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gerente de Despliegue (TDP) | Analista de Procesos / Eficiencia | Empresa Colaboradora (EECC) | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | - *(Bloqueado)* | **S** (Recibe Petición) |
| **2. Validación de Acceso TDP** | I | I | - | **R** (Verifica $this->isTdp) |
| **3. Consulta de Línea de Vida** | I | I | - | **R** (Ejecuta m_extractor::getReporteMovimientosIp) |
| **4. Entrega de Archivo Streaming** | **A / R** | **A / R** | - | **S** (Stream Directo al Navegador) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte Movimientos Itemplan"]
        start_node(["🟢 Inicio: Clic en Tarjeta MOVIMIENTOS ITEMPLAN"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> check_tdp{"❓ ¿Usuario es TDP Interno (isTdp)?"}
        check_tdp -- "No" --> forbid_access["🔴 Acceso Denegado (403)"]
        check_tdp -- "Sí" --> open_window["⚙️ Abrir Ventana: get-data-movimientos-itemplan?tipo=excel"]
    end

    subgraph S2 ["2. Procesamiento en Servicio de Reporte"]
        open_window --> init_service["⚙️ Instanciar MovimientosipReportService"]
        init_service --> exec_query["⚙️ Ejecutar m_extractor::getReporteMovimientosIp"]
        exec_query --> receive_timeline["📦 Timeline de Estados y Firmas de Itemplan"]
    end

    subgraph S3 ["3. Generación y Streaming de Excel"]
        receive_timeline --> build_stream["📊 Formatear 18 Columnas de Hitos"]
        build_stream --> stream_download["💾 Descarga Directa MOVIMIENTOS-ITEMPLAN.xlsx"]
        stream_download --> end_node(["🔴 Fin: Archivo Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista Interno TDP
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Service as MovimientosipReportService
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "MOVIMIENTOS ITEMPLAN" (descargarReporteMovimientosIp)
    UI->>Core: 2. GET /get-data-movimientos-itemplan?tipo=excel (_blank)
    Core->>Core: 3. Validar sesión e isTdp == true
    Core->>Service: 4. exportExcel()
    Service->>Model: 5. getReporteMovimientosIp()
    Model->>DB: 6. SELECT planobra + log_planobra + firma_digital (GROUP BY Itemplan)
    DB-->>Model: 7. Registros con marcas temporales de cada estado
    Model-->>Service: 8. Dataset de línea de vida
    Service->>Core: 9. Generar libro Excel con 18 columnas de hitos
    Core-->>UI: 10. Streaming HTTP con Content-Disposition: attachment
    UI-->>Usuario: 11. Guardar archivo MOVIMIENTOS-ITEMPLAN.xlsx
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN** | `po.itemplan` | Alfanumérico | Código unívoco de 13 caracteres de la obra. |
| 2 | **SITUACION** | `po.situacion` | Texto | Situación de obra: Normal, Paralizada, Cancelada, Contingencia. |
| 3 | **ESTADO PLAN** | `ep.estadoPlanDesc` | Texto | Estado operacional vigente del Itemplan. |
| 4 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Subproyecto específico móvil o de transporte. |
| 5 | **PROYECTO** | `p.proyectoDesc` | Texto | Denominación del proyecto corporativo. |
| 6 | **EECC** | `ec.empresaColabDesc` | Texto | Razón social de la contratista asignada. |
| 7 | **REGISTRADO** | `log.fec_registro` | Fecha-Hora | Timestamp en que la obra fue dada de alta en el sistema. |
| 8 | **EN APROBACION** | `log.fec_en_aprobacion`| Fecha-Hora | Timestamp de pase a validación técnica de diseño. |
| 9 | **PDT. OC** | `log.fec_pdt_oc` | Fecha-Hora | Timestamp en que el expediente quedó listo para emitir OC. |
| 10 | **EN OBRA** | `log.fec_en_obra` | Fecha-Hora | Timestamp de inicio de los trabajos físicos en campo. |
| 11 | **PRELIQUIDADO** | `log.fec_preliquidado`| Fecha-Hora | Timestamp en que la EECC reportó el fin de obra física. |
| 12 | **TERMINADO** | `log.fec_terminado` | Fecha-Hora | Timestamp de aprobación técnica de liquidación. |
| 13 | **FIRMA JEFE EECC** | `f.fec_firma_eecc` | Fecha-Hora | Timestamp de firma digital del jefe de cuadrilla de la contrata. |
| 14 | **FIRMA SUPERVISOR** | `f.fec_firma_sup` | Fecha-Hora | Timestamp de firma digital del supervisor de obra de campo. |
| 15 | **FIRMA JEFE TDP** | `f.fec_firma_jefe` | Fecha-Hora | Timestamp de firma digital del jefe de proyecto de Telefónica. |
| 16 | **FIRMA GERENTE** | `f.fec_firma_gerente`| Fecha-Hora | Timestamp de firma digital del gerente responsable del área. |
| 17 | **EN CERTIFICACION**| `log.fec_en_certi` | Fecha-Hora | Timestamp en que la solicitud de pago ingresó al proceso SAP. |
| 18 | **CERTIFICADO** | `log.fec_certificado` | Fecha-Hora | Timestamp final de certificación contable y pago emitido. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Movimientos y Línea de Vida Itemplan
  version: 1.0.0
paths:
  /api/v1/extractores/movimientos-itemplan:
    get:
      summary: Extrae la línea de vida y marcas temporales de cada Itemplan
      operationId: extraerReporteMovimientosItemplan
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      parameters:
        - name: formato
          in: query
          required: false
          schema:
            type: string
            enum: [excel, json]
            default: excel
      responses:
        '200':
          description: Archivo binario Excel transmitido por stream o JSON analítico
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: integer
                    example: 0
                  data:
                    type: array
                    items:
                      type: object
        '401':
          description: Sesión expirada o token inválido
        '403':
          description: Acceso prohibido (restringido a colaboradores internos TDP)
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Rechaza solicitudes sin credenciales corporativas.
- **RN-MAS-020 (Acceso Restringido a Personal Telefónica):** El reporte requiere `$this->isTdp == true`; bloquea cualquier petición proveniente de contratas o perfiles externos.
- **RN-MAS-021 (Integridad Cronológica de Hitos):** Los estados registran el primer timestamp efectivo de ocurrencia; no se sobreescriben ante retrabajos o reaperturas.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::getDataMovimientosIp` y `MovimientosipReportService` con 18 hitos cronológicos. |

