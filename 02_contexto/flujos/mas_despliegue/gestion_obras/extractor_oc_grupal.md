---
flow_id: "FLUJO-MAS-GES-EXT-OC-GRUPAL"
name: "Flujo de Gestión de Obras: Extractor de Órdenes de Compra Grupales (Bolsas)"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-027"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "reporteOCBolsa"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "generarExcelSolicitudOCbolsa"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_orden_compra/SolicitudBolsa_model.php"
  model_method: "getSolicitudBolsaByFiltros"
target_architecture:
  frontend: "Angular 18+ (LTS / SheetJS / Reactive Data Streams)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-023"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Órdenes de Compra Grupales / Bolsas (`/reporteOCBolsa`)

> **Identificador:** `FLUJO-MAS-GES-EXT-OC-GRUPAL`  
> **Propósito Operativo:** Extraer y consolidar el padrón maestro de Órdenes de Compra emitidas bajo la modalidad de Bolsa o Paquete Grupal (`itemplan_bolsa`) en Más Despliegue. Permite a los gestores de compras corporativas, planificadores de red y empresas contratistas auditar los paquetes contractuales masivos que agrupan múltiples obras unitarias hijas, verificando el costo consolidado de la bolsa, número de cesta, imputaciones presupuestales, relación de Itemplanes individuales vinculados (`#IP INDIVIDUALES`) y contrastación financiera contra SAP ERP.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *OC GRUPAL* (Botón *OC GRUPAL*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer una solución automatizada para la extracción y reconciliación de órdenes de compra grupales:
1. **Control Consolidado de Paquetes Bolsa:**  
   Vincular el Itemplan grupal madre (`itemplan_bolsa`) con el total de obras individuales empaquetadas (`str_hijos`), permitiendo verificar qué proyectos unitarios absorben el presupuesto de la OC.
2. **Ciclo de Vida de Transacciones Grupales:**  
   Registrar las operaciones de Creación de Bolsa, Adición de Presupuesto, Certificación Parcial y Anulación, identificando al gestor solicitante y al validador financiero que autorizó el envío a SAP.
3. **Auditoría de Costos Presupuestados vs SAP:**  
   Comparar el `costo_solicitud` total valorizado por el motor de cálculo de HubLean frente al `costo_sap` devuelto en el pedido formal del ERP.
4. **Renderizado Reactivo mediante SheetJS:**  
   El backend entrega un payload JSON ligero `{ error: 0, data: [...], columns: {...} }` que se transforma en libro Excel XLSX en el navegador del usuario sin sobrecargar el servidor de aplicaciones.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Compras Grupales | Empresa Colaboradora (EECC) | Gestor de Proyecto | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta de Solicitudes Bolsa** | I | I | I | **R** (Ejecuta getSolicitudBolsaByFiltros) |
| **3. Ensamblado de Hijos y Costos** | I | I | I | **R** (Genera Payload JSON) |
| **4. Generación y Descarga XLSX** | **A / R** | **A / R** | R | **S** (SheetJS en Cliente) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte OC Grupal"]
        start_node(["🟢 Inicio: Clic en Tarjeta OC GRUPAL"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta y Agrupación de Bolsas"]
        show_spinner --> invoke_api["⚙️ POST /reporteOCBolsa"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Filtrar Bolsas de la Contrata"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Universo Nacional de Bolsas"]
        filter_eecc --> exec_query["⚙️ Ejecutar SolicitudBolsa_model::getSolicitudBolsaByFiltros"]
        filter_all --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga del Libro Excel"]
        exec_query --> receive_json["📦 Retorno de Payload: data y columns"]
        receive_json --> build_xlsx["📊 Construir Libro ORDEN DE COMPRA GRUPAL vía SheetJS"]
        build_xlsx --> trigger_save["💾 Descarga Automática de Archivo XLSX"]
        trigger_save --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Archivo de OC Grupal Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista de Compras / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as SolicitudBolsa_model
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "OC GRUPAL" (descargarReporteOcBolsa)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /reporteOCBolsa {}
    Core->>Core: 4. Validar sesión e inferir idEECC
    Core->>Model: 5. getSolicitudBolsaByFiltros()
    Model->>DB: 6. SELECT solicitud_orden_compra_bolsa + planobra_bolsa + relación_hijos
    DB-->>Model: 7. Registros de solicitudes de bolsa
    Model-->>Core: 8. Array estructurado con métricas de bolsa
    Core-->>UI: 9. JSON { error: 0, columns: {...}, data: [...] }
    UI->>UI: 10. exportarExcelOcBolsa(data, cols) vía SheetJS
    UI->>UI: 11. Descarga automática ORDEN DE COMPRA GRUPAL YYYY-MM-DD HH.mm.xlsx
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN GRUPAL** | `sb.itemplan_bolsa` | Alfanumérico | Código identificador de la bolsa madre de Más Despliegue. |
| 2 | **CÓDIGO SOLICITUD** | `sb.codigo_solicitud` | Alfanumérico | Identificador oficial de la solicitud de bolsa. |
| 3 | **TIPO PRESUPUESTO** | `sb.tipo_presupuesto` | Texto | Clasificación contable: `CAPEX` o `OPEX`. |
| 4 | **TRANSACCIÓN** | `sb.tipo_sol_desc` | Texto | Naturaleza de la operación: Creación, Adición, Certificación. |
| 5 | **FECHA CREACIÓN** | `sb.fecha_creacion` | Fecha-Hora | Timestamp en que el gestor radicó la bolsa. |
| 6 | **USUARIO VALIDADOR**| `sb.usuario_atencion` | Texto | Nombre del especialista financiero que validó la bolsa. |
| 7 | **FECHA VALIDA** | `sb.fecha_atencion` | Fecha-Hora | Timestamp de aprobación formal para envío a SAP. |
| 8 | **CESTA** | `sb.cesta` | Alfanumérico | Código de cesta logística corporativa asociada. |
| 9 | **ORDEN DE COMPRA** | `sb.orden_compra` | Alfanumérico | Número de Orden de Compra devuelto por el ERP SAP. |
| 10 | **ESTADO** | `sb.estado_solicitud` | Texto | Situación: Pendiente, Validada, Atendida, Rechazada. |
| 11 | **COSTO TOTAL** | `sb.costo_solicitud` | Numérico (14,3) | Importe económico acumulado de la bolsa en HubLean. |
| 12 | **COSTO SAP** | `sb.costo_sap` | Numérico (14,3) | Importe formal registrado en el pedido de compra SAP. |
| 13 | **CÓDIGO SITIO** | `sb.codigo_unico` | Texto | Código de la estación base principal o nodo matriz de la bolsa. |
| 14 | **NOMBRE SITIO** | `sb.nom_estacion_matriz`| Texto | Nombre descriptivo de la estación base central. |
| 15 | **PROVEEDOR** | `sb.proveedor` | Texto | Razón social de la empresa colaboradora (EECC) adjudicataria. |
| 16 | **CONTRATO PADRE** | `sb.contrato_padre` | Alfanumérico | Contrato de obras marco que ampara la bolsa. |
| 17 | **CONTRATO MARCO** | `sb.contrato_marco` | Alfanumérico | Contrato específico marco asociado. |
| 18 | **FECHA PREV. EJECUCIÓN** | `sb.fecha_prev_ejec` | Texto | Mes y año proyectado para la culminación física. |
| 19 | **TIPO MONEDA** | `sb.tipo_moneda` | Texto | Divisa de la transacción: `PEN` (Soles) o `USD` (Dólares). |
| 20 | **#IP INDIVIDUALES** | `sb.str_hijos` | Texto / Lista | Relación o conteo de Itemplanes individuales asociados a la bolsa. |
| 21 | **GESTOR** | `sb.usuario_registro` | Texto | Usuario gestor responsable de la administración de la bolsa. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Órdenes de Compra Grupales Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/ordenes-compra-grupales:
    post:
      summary: Extrae solicitudes y órdenes de compra grupales en modalidad bolsa
      operationId: extraerReporteOrdenesCompraGrupales
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      responses:
        '200':
          description: Payload estructurado de bolsas y columnas operativas
          content:
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: integer
                    example: 0
                  columns:
                    type: object
                  data:
                    type: array
                    items:
                      type: object
        '401':
          description: Sesión expirada o token inválido
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** Requiere credenciales de usuario vigentes.
- **RN-MAS-005 (Aislamiento por Contrata):** Las contratas solo pueden consultar bolsas adjudicadas a su razón social.
- **RN-MAS-023 (Consistencia de Paquetes Bolsa):** Toda solicitud de bolsa debe conservar la relación con sus Itemplanes hijos y garantizar que la suma de sus costos no exceda el techo financiero de la orden de compra aprobada.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::generarExcelSolicitudOCbolsa` y `SolicitudBolsa_model::getSolicitudBolsaByFiltros` con 21 columnas de bolsas grupales y renderizado SheetJS. |

