---
flow_id: "FLUJO-MAS-GES-EXT-OC"
name: "Flujo de Gestión de Obras: Extractor de Órdenes de Compra CAPEX y OPEX"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-016"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "reporteOC1"
  sibling_route: "generarExcelOrdenCompra"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "nuevoReporteOrdenCompra"
  legacy_method: "generarExcelOrdenCompra"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReporteOC"
target_architecture:
  frontend: "Angular 18+ (LTS / SheetJS / Reactive Data Streams)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-005"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Órdenes de Compra CAPEX y OPEX (`/reporteOC1`)

> **Identificador:** `FLUJO-MAS-GES-EXT-OC`  
> **Propósito Operativo:** Extraer y consolidar el padrón histórico y activo de solicitudes de Órdenes de Compra (OC) vinculadas a obras unitarias y paquetes grupales (bolsas) en Más Despliegue. Permite auditar el ciclo de vida contractual con SAP (Creación, Edición, Certificación y Anulación), contrastando costos autorizados, números de cesta, códigos PEP1/PEP2, imputaciones financieras OPEX (CECO/Cuenta/AF) y tiempos de validación técnica.  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *OC CAPEX/OPEX* (Botón *ORDEN DE COMPRA.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer una solución automatizada para la descarga y análisis de solicitudes y órdenes de compra generadas tanto para inversiones de capital (CAPEX) como para gastos operativos (OPEX):
1. **Consolidación Integral de Solicitudes OC:**  
   Recopilar solicitudes en sus 4 modalidades operativas:
   - Tipo 1: Creación de OC inicial.
   - Tipo 2: Edición / Modificación de OC (ampliación de presupuesto o cambios de alcance).
   - Tipo 3: Certificación de OC para liquidación ante SAP.
   - Tipo 4: Anulación de OC por cancelación de obra o desestimación presupuestal.
2. **Segregación Multitenant por Perfil Contratista:**  
   Los usuarios pertenecientes a Empresas Colaboradoras (EECC) solo visualizan las órdenes de compra asignadas contractualmente a su razón social (`po.idEmpresaColab = idEECC`). Los analistas de Telefónica / Integratel (`idEECC IN (0,6)`) disponen de visibilidad irrestricta a nivel nacional.
3. **Optimización de Procesamiento en Frontend (SheetJS):**  
   El backend entrega un payload JSON estructurado `{ error: 0, data: [...], columns: {...} }`, permitiendo que el cliente genere dinámicamente el libro Excel XLSX sin saturar la memoria del servidor de aplicaciones.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Gestión (TDP) | Empresa Colaboradora (EECC) | Auditor Externo | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Filtrado y Consulta de Solicitudes OC** | I | I | I | **R** (Ejecuta m_extractor::getReporteOC) |
| **3. Mapeo de Imputaciones Financieras** | I | I | I | **R** (Calcula PEP, CECO, Cuenta, Mes Prev) |
| **4. Generación y Descarga XLSX** | **A / R** | **A / R** | R | **S** (SheetJS en Cliente) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Extracción de OC"]
        start_node(["🟢 Inicio: Clic en Tarjeta ORDEN DE COMPRA"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta y Discriminación de Órdenes"]
        show_spinner --> invoke_api["⚙️ POST /reporteOC1"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Filtrar por idEmpresaColab del Usuario"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Universo Completo Nacional"]
        filter_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReporteOC"]
        filter_all --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga del Libro Excel"]
        exec_query --> receive_json["📦 Retorno de Payload: data y columns"]
        receive_json --> normalize_types["📊 Normalizar Fechas y Moneda"]
        normalize_types --> generate_xlsx["💾 Generar ORDEN DE COMPRA YYYY-MM-DD HH.mm.xlsx"]
        generate_xlsx --> hide_spinner["✅ Ocultar Spinner Global"]
        hide_spinner --> end_node(["🔴 Fin: Archivo Descargado"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Analista / Contratista
    participant UI as Consola Extractor (v_extractor.php)
    participant Core as Backend HubLean (C_extractor)
    participant Model as m_extractor
    participant DB as Aurora PostgreSQL (DB)

    Usuario->>UI: 1. Clic en botón "ORDEN DE COMPRA." (descargarReporteOC)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /reporteOC1 { idEmpresaColab: null }
    Core->>Core: 4. Validar sesión e inferir idEECC de transporte
    Core->>Model: 5. getReporteOC(idEECC)
    Model->>DB: 6. SELECT solicitud_orden_compra + planobra + contratos
    DB-->>Model: 7. Retorno de registros de OC vinculadas
    Model-->>Core: 8. Array estructurado de solicitudes OC
    Core-->>UI: 9. JSON { error: 0, message: "Datos Obtenidos", columns: {...}, data: [...] }
    UI->>UI: 10. exportarExcelReporteOc(data, cols) vía SheetJS
    UI->>UI: 11. Descarga automática ORDEN DE COMPRA YYYY-MM-DD HH.mm.xlsx
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Nombre de Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **ITEMPLAN GRUPAL** | `ixs.itemplan_bolsa` | Alfanumérico | Código de bolsa o paquete grupal (si la OC pertenece a una bolsa). |
| 2 | **ITEMPLAN** | `ixs.itemplan` | Alfanumérico | Identificador único de 13 caracteres de la obra individual. |
| 3 | **TIPO DE OBRA** | `po.tipo_obra_servicio` | Texto | Clasificación técnica: Obra Civil, Enlace Fibra, Adecuación Móvil, etc. |
| 4 | **CÓDIGO SOLICITUD** | `soc.codigo_solicitud` | Alfanumérico | Identificador unívoco de la solicitud de OC (`SOC-XXXXX`). |
| 5 | **PRESUPUESTO** | `po.tipo_obra` | Texto | Tipo de presupuesto: `CAPEX` o `OPEX`. |
| 6 | **TIPO DE OC** | `tipo_oc` (Calculado) | Texto | Transacción: `CREACIÓN` (1), `EDICIÓN` (2), `CERTIFICACIÓN` (3), `ANULACIÓN` (4). |
| 7 | **FECHA DE CREACIÓN** | `soc.fecha_creacion` | Fecha-Hora | Timestamp en que el gestor generó la solicitud de OC. |
| 8 | **FECHA DE VALIDACIÓN** | `soc.fecha_valida` | Fecha-Hora | Timestamp en que el validador aprobó y envió la solicitud a SAP. |
| 9 | **PEP1** | `soc.pep1` | Texto | Código de elemento PEP Nivel 1 en SAP. |
| 10 | **PEP2** | `soc.pep2` | Texto | Código de elemento PEP Nivel 2 para imputación directa de costos. |
| 11 | **CESTA** | `soc.cesta` | Alfanumérico | Número de cesta de compra generada en sistema logístico corporativo. |
| 12 | **ORDEN COMPRA** | `soc.orden_compra` | Alfanumérico | Número oficial de la Orden de Compra devuelto por SAP. |
| 13 | **CÓDIGO CERTIFICACIÓN** | `soc.codigo_certificacion` | Alfanumérico | Identificador de hoja de entrada de servicio (HES) en SAP. |
| 14 | **ESTADO SOLICITUD** | `estado_sol` | Texto | Estado del flujo: Pendiente, Validado, Enviado SAP, Atendido, Rechazado. |
| 15 | **POSICIÓN** | `soc.posicion` | Texto | Número de posición contractual en la OC de SAP. |
| 16 | **COSTO** | `soc.costo_unitario_mo` | Numérico (12,3) | Importe económico de la solicitud de OC (en moneda pactada). |
| 17 | **PROYECTO** | `p.proyectoDesc` | Texto | Nombre descriptivo del proyecto corporativo. |
| 18 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Nombre descriptivo del subproyecto de Más Despliegue. |
| 19 | **CÓDIGO SITIO** | `c.codigoSitio` | Texto | Código único asignado a la estación base o nodo central. |
| 20 | **NOMBRE SITIO** | `c.nombre_sitio` | Texto | Nombre comercial o toponímico del sitio. |
| 21 | **EE.CC.** | `ec.empresaColabDesc` | Texto | Razón social de la contrata ejecutora responsable. |
| 22 | **CONTRATO PADRE** | `con.contrato_padre` | Alfanumérico | Número del contrato de obras marco suscrito con Telefónica. |
| 23 | **CM** | `con.contrato_marco` | Alfanumérico | Identificador del contrato marco específico. |
| 24 | **LINEA OPEX** | `linea_opex` (Calculado) | Texto | Glosa de la línea presupuestaria de gasto en obras OPEX. |
| 25 | **CECO** | `po.ceco` | Texto | Centro de Costo contable de imputación. |
| 26 | **CUENTA** | `po.cuenta` | Texto | Cuenta contable de mayor en SAP ERP. |
| 27 | **AF** | `po.area_funcional` | Texto | Área funcional presupuestal. |
| 28 | **Mes Prev. Ejecucion** | `fechaPrevEjec` (Calculado)| Texto | Mes y año proyectado de ejecución (ej. "Noviembre-2024"). |
| 29 | **TIPO MONEDA** | `con.tipo_moneda` | Texto | Moneda de contratación: Soles (`PEN`) o Dólares (`USD`). |
| 30 | **PROMOTOR** | `u.nom_promotor` | Texto | Promotor comercial o gestor que impulsó la solicitud. |
| 31 | **CAPA** | `tt.capaDesc` | Texto | Clasificación de red (Móvil, Acceso, Transporte). |
| 32 | **GESTOR** | `u.gestor` | Texto | Usuario asignado a la gestión operativa del Itemplan. |

---

## 4. Especificaciones Técnicas de Migración

### 4.1 Contrato de Endpoint API (Target OpenAPI 3.0)
```yaml
openapi: 3.0.3
info:
  title: API Extractor de Órdenes de Compra Más Despliegue
  version: 1.0.0
paths:
  /api/v1/extractores/ordenes-compra:
    post:
      summary: Extrae solicitudes y órdenes de compra CAPEX y OPEX
      operationId: extraerReporteOrdenesCompra
      tags:
        - Extractores Gestion Obras
      security:
        - BearerAuth: []
      requestBody:
        required: false
        content:
          application/json:
            schema:
              type: object
              properties:
                idEmpresaColab:
                  type: integer
                  description: Identificador de contrata opcional (solo interno)
                  example: 9
      responses:
        '200':
          description: Dataset de órdenes de compra retornado exitosamente
          content:
            application/json:
              schema:
                type: object
                properties:
                  error:
                    type: integer
                    example: 0
                  message:
                    type: string
                    example: "Datos Obtenidos"
                  columns:
                    type: object
                  data:
                    type: array
                    items:
                      type: object
        '401':
          description: Sesión expirada o token JWT inválido
        '403':
          description: Acceso no autorizado para el perfil del usuario
```

---

## 5. Reglas de Negocio Aplicables y Validaciones

- **RN-MAS-001 (Validación de Sesión Activa):** El servicio requiere autenticación obligatoria; rechaza solicitudes sin contexto de usuario válido.
- **RN-MAS-005 (Control Multitenant de Contratas):** Si el usuario en sesión pertenece a una EECC, la consulta se circunscribe estrictamente a su `idEmpresaColab`.
- **RN-MAS-010 (Mapeo de Tipos de OC):** El tipo de solicitud se mapea unívocamente: 1=CREACIÓN, 2=EDICIÓN, 3=CERTIFICACIÓN, 4=ANULACIÓN.
- **RN-MAS-011 (Integridad Financiera CAPEX/OPEX):** Si el proyecto es OPEX, se debe priorizar la línea OPEX configurada; si es CAPEX, el PEP2 es el dato maestro de imputación.

---

## 6. Trazabilidad y Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificación |
|---|:---:|---|---|
| **v1.0.0** | 2026-11-04 | Arquitecto de Procesos Antigravity | Creación del flujo formal derivado de `C_extractor::nuevoReporteOrdenCompra` y `m_extractor::getReporteOC` con 32 columnas operacionales y renderizado SheetJS. |

