---
flow_id: "FLUJO-MAS-GES-EXT-OC-HUAWEI"
name: "Flujo de Gestión de Obras: Extractor de Certificación y Órdenes de Compra Huawei"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-026"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "reporteOCHuawei"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarExcelOcHuawei"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteOC"
target_architecture:
  frontend: "Angular 18+ (Reactive File Downloader / Stream)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Certificación OC Huawei (`/reporteOCHuawei`)

> **Identificador:** `FLUJO-MAS-GES-EXT-OC-HUAWEI`  
> **Propósito Operativo:** Extraer y conciliar las solicitudes de Órdenes de Compra activas y en fase de certificación económica asociadas al proveedor tecnológico y contratista estratégico Huawei del Perú (`idEECC = 9`). Permite a la gerencia de proyectos móviles, analistas de liquidación de red de acceso RAN y coordinadores de Huawei validar las fechas de preliquidación técnica, posiciones contractuales de SAP, montos unitarios presupuestados frente a los importes registrados en el ERP corporativo.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *OC HUAWEI* (Botón *CERTIFICACION HUAWEI.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer una extracción focalizada y depurada de órdenes de compra ejecutadas bajo la modalidad contractual de Huawei:
1. **Filtro Específico por Proveedor Estratégico (`idEECC = 9`):**  
   Aísla la consulta para la contrata Huawei, predeterminando el filtro en la invocación JavaScript `descargarReporteOCHuawei(9)`.
2. **Focalización en Certificación y Edición Activa (`flgMostrar = 1`):**  
   Aplica la restricción SQL `" AND soc.tipo_solicitud IN (2,3) AND soc.estado = 1"`, descartando solicitudes canceladas o en fase preliminar y concentrándose en aquellas listas para certificación económica y liquidación.
3. **Control de Discrepancias Presupuesto vs SAP:**  
   Permite contrastar el `costo_unitario_mo` calculado en HubLean frente al `costo_sap` retornado por la interfaz contable, garantizando que no se generen diferencias de cambio o de redondeo.
4. **Descarga Automatizada en Cliente:**  
   Genera una planilla Excel formateada (`ORDEN_COMPRA.xlsx`) y la entrega codificada en Base64 para guardado local directo.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Liquidación Móvil | Coordinador Contratista (Huawei) | Auditor SAP | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de OC Huawei Activas** | I | I | I | **R** (Ejecuta getReporteOC(9, 1)) |
| **3. Mapeo de Posiciones y Costos SAP** | I | I | I | **R** (Formatea 11 Columnas Clave) |
| **4. Descarga de Planilla Huawei** | **A / R** | **A / R** | R | **S** (Entrega Archivo Base64) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte Huawei"]
        start_node(["🟢 Inicio: Clic en Tarjeta OC HUAWEI"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta Focalizada Huawei"]
        show_spinner --> invoke_api["⚙️ POST /reporteOCHuawei { idEmpresaColab: 9 }"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata Distinta?"}
        check_eecc -- "Sí" --> forbid["🔴 Denegar si no es Huawei o TDP"]
        check_eecc -- "No" --> exec_query["⚙️ Ejecutar m_extractor::getReporteOC(9, 1)"]
        exec_query --> receive_dataset["📦 Dataset OC Huawei (Tipos 2 y 3, Estado 1)"]
    end

    subgraph S3 ["3. Construcción y Descarga de Planilla"]
        receive_dataset --> build_sheet["📊 Construir Hoja OC HUAWEI (11 Columnas)"]
        build_sheet --> encode_b64["📦 Codificar Libro a Base64 URI"]
        encode_b64 --> trigger_dl["💾 Descarga Automática ORDEN_COMPRA.xlsx"]
        trigger_dl --> hide_spinner["✅ Ocultar Spinner Global"]
        forbid --> hide_spinner
        hide_spinner --> end_node(["🔴 Fin: Reporte Huawei Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista Móvil / Huawei
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "CERTIFICACION HUAWEI." (descargarReporteOCHuawei(9))
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /reporteOCHuawei { idEmpresaColab: 9 }
    Core->>Core: 4. Validar sesión e idEECC == 9
    Core->>Model: 5. getReporteOC(idEECC = 9, flgMostrar = 1)
    Model->>DB: 6. SELECT solicitud_orden_compra WHERE idEECC = 9 AND tipo_solicitud IN (2,3) AND estado = 1
    DB-->>Model: 7. Registros de OC en certificación
    Model-->>Core: 8. Array de órdenes de compra
    Core->>Core: 9. Generar libro Excel PhpSpreadsheet (11 columnas)
    Core-->>UI: 10. JSON { error: 0, archivo: "data:...;base64,..." }
    UI->>UI: 11. Descargar automáticamente ORDEN_COMPRA.xlsx
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN** | `fila.itemplan` | Alfanumérico | Código identificador de la obra móvil asignada a Huawei. |
| 2 | **FEC. PRELIQUIDADO** | `fila.fechaPreliquidacion`| Fecha | Fecha en que Huawei dio por terminada la labor en terreno. |
| 3 | **CÓDIGO SOLICITUD** | `fila.codigo_solicitud` | Alfanumérico | Identificador oficial de la solicitud de OC. |
| 4 | **PRESUPUESTO** | `fila.tipo_obra` | Texto | Modalidad de presupuesto: `CAPEX` u `OPEX`. |
| 5 | **TIPO DE OC** | `fila.tipo_oc` | Texto | Transacción: `EDICIÓN` (2) o `CERTIFICACIÓN` (3). |
| 6 | **FECHA DE CREACIÓN** | `fila.fecha_creacion` | Fecha-Hora | Timestamp de radicación de la solicitud. |
| 7 | **ORDEN COMPRA** | `fila.orden_compra` | Alfanumérico | Número de Orden de Compra emitido por SAP. |
| 8 | **POSICIÓN** | `fila.posicion` | Texto | Posición contractual asignada en el pedido SAP. |
| 9 | **COSTO** | `fila.costo_unitario_mo` | Numérico (12,3) | Monto monetario valorizado en HubLean. |
| 10 | **COSTO SAP** | `fila.costo_sap` | Numérico (12,3) | Importe económico formalmente registrado en SAP ERP. |
| 11 | **TIPO MONEDA** | `fila.tipo_moneda` | Texto | Moneda del contrato: `PEN` (Soles) o `USD` (Dólares). |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Órdenes de Compra Huawei
  version: 1.0.0
paths:
  /api/v1/extractores/ordenes-compra-huawei:
    post:
      summary: Extrae solicitudes de OC Huawei en fase de certificación
      operationId: extraerReporteOcHuawei
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Archivo binario Excel con las OC Huawei
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token inválido
        '403':
          description: Acceso no autorizado para proveedores ajenos a Huawei
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere sesión corporativa autenticada.
- **RN-MAS-005 (Restricción por Proveedor Huawei):** La consulta se acota al proveedor tecnológico Huawei (`idEmpresaColab = 9`).
- **RN-MAS-022 (Filtro de Certificación Activa):** Solo se incluyen solicitudes de edición y certificación (`tipo_solicitud IN (2,3)`) con estado activo (`estado = 1`).

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarExcelOcHuawei` y `m_extractor::getReporteOC(9, 1)`. |

