---
flow_id: "FLUJO-MAS-GES-EXT-PLANOBRA"
name: "Flujo de Gestión de Obras: Extractor de Padrón Maestro PlanObra"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-015"
  parent_flow: "FLUJO-MAS-GES-EXTRACTOR-HUB"
  flow_origin_path: "02_contexto/flujos/mas_despliegue/gestion_obras/extractor.md"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "reportePlanobra1"
  sibling_route: "reportePlanobra"
  permission_db_id: 28
  module_parent_id: 54
  controller: "controllers/cf_extractor/C_extractor.php"
  method: "reportePlanObra"
  legacy_method: "generarExcelPlanobra"
  view: "views/vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
  model_method: "getReportePlanobra"
target_architecture:
  frontend: "Angular 18+ (LTS / SheetJS / Reactive Data Streams)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Streaming Query API)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Extractor de Padrón Maestro PlanObra (`/reportePlanobra1`)

> **Identificador:** `FLUJO-MAS-GES-EXT-PLANOBRA`  
> **Propósito Operativo:** Generar y descargar el padrón maestro consolidado de obras individuales y paquetes en modalidad de bolsa de Más Despliegue. Provee a la gerencia técnica, analistas de control de gestión y contratas (EECC) la radiografía operacional y contable completa de cada Itemplan: estado de obra, contratistas asignados, fechas de ejecución, costos presupuestados vs finales, imputación financiera (PEP2 en CAPEX o CECO/Cuenta/Línea en OPEX), situación de órdenes de compra, coordenadas geográficas y estado de contingencias (quiebres presupuestales).  
> **Ruta Legacy de Acceso:** Consola Extractor (`/extrac`) -> Pestaña Online -> Tarjeta *ITEMPLAN* (Botón *PLANOBRA.*) | Permiso DB: `28` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer la extracción unificada del padrón maestro de obras de telecomunicaciones mediante procesamiento asíncrono y renderizado en cliente:
1. **Extracción Unificada de Obras Individuales y Bolsas (`UNION ALL`):**  
   - Obras Individuales: Cruce de `planobra` con proyectos, subproyectos, contratos, fases, líneas OPEX y vistas de costos activos.
   - Bolsas de Compra: Cruce de `planobra_bolsa` con cálculo dinámico del costo inicial (primera solicitud de creación) y costo final (última solicitud activa).
2. **Segregación Multitenant por Empresa Colaboradora:**  
   Si el usuario en sesión es una contrata (`eeccSessionTransporte`), la consulta se acota estrictamente a sus obras asignadas (`po.idEmpresaColab = idEECC`). Si es usuario interno de Telefónica/Integratel (`idEECC IN (0,6)`), extrae el universo nacional completo.
3. **Formateo y Normalización Reactiva (Angular / SheetJS):**  
   El backend entrega un payload JSON ligero `{ error: 0, data: [...], columns: {...} }` que se transforma en libro Excel XLSX formateando fechas (`DD/MM/YYYY`), importes numéricos a 3 decimales (`0.000`) y autofiltros en cabecera.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Gestión (TDP) | Empresa Colaboradora (EECC) | Auditor Externo | HubLean Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Extracción** | **A / R** | **A / R** | R | **S** (Recibe Petición) |
| **2. Consulta Maestra a Base de Datos** | I | I | I | **R** (Ejecuta Query PlanObra) |
| **3. Ensamblado de Columnas y Payload** | I | I | I | **R** (Retorna JSON) |
| **4. Generación y Descarga XLSX** | **A / R** | **A / R** | R | **S** (SheetJS en Cliente) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Reporte PlanObra"]
        start_node(["🟢 Inicio: Clic en Tarjeta PLANOBRA"]) --> check_session{"❓ ¿Sesión Activa?"}
        check_session -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_session -- "Sí" --> show_spinner["⏳ Activar Spinner Global de Carga"]
    end

    subgraph S2 ["2. Consulta y Discriminación por Perfil"]
        show_spinner --> invoke_api["⚙️ POST /reportePlanobra1"]
        invoke_api --> check_eecc{"❓ ¿Usuario es Contrata (EECC)?"}
        check_eecc -- "Sí" --> filter_eecc["🔒 Filtrar por idEmpresaColab del Usuario"]
        check_eecc -- "No" --> filter_all["🌐 Consultar Universo Completo Nacional"]
        filter_eecc --> exec_query["⚙️ Ejecutar m_extractor::getReportePlanobra"]
        filter_all --> exec_query
    end

    subgraph S3 ["3. Construcción y Descarga del Libro Excel"]
        exec_query --> receive_json["📦 Retorno de Payload: data y columns"]
        receive_json --> normalize_types["📊 Normalizar Fechas (DD/MM/YYYY) y Costos (3 dec)"]
        normalize_types --> generate_xlsx["💾 Generar PLANOBRA YYYY-MM-DD HH.mm.xlsx"]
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

    Usuario->>UI: 1. Clic en botón "PLANOBRA." (descargarPlanobra)
    UI->>UI: 2. showGlobalLoading()
    UI->>Core: 3. POST /reportePlanobra1
    Core->>Core: 4. Validar sesión (idPersonaSession) y contrata (eeccSessionTransporte)
    Core->>Model: 5. getReportePlanobra(idEECC)
    Model->>DB: 6. SELECT planobra + UNION ALL planobra_bolsa
    DB-->>Model: 7. Dataset consolidado (50 columnas operacionales)
    Model-->>Core: 8. Array de objetos de obra
    Core-->>UI: 9. JSON { error: 0, data: [...], columns: {...} }
    UI->>UI: 10. exportarExcelReportePlanobra(data, cols) vía SheetJS
    UI->>UI: 11. Descarga automática PLANOBRA YYYY-MM-DD HH.mm.xlsx
    UI->>UI: 12. destroyGlobalLoading()
```

---

## 3. Catálogo de Insumos y Estructura del Reporte

### 3.1 Diccionario de Columnas del Archivo Excel Generado
| N° | Nombre de Columna | Campo Origen BD | Tipo de Dato | Descripción de Negocio |
|:---:|---|---|---|---|
| 1 | **AÑO** | `f.faseDesc` | Texto | Año de fase de inversión de la obra (ej. 2024, 2025, 2026). |
| 2 | **CAPA** | `tt.tipoPlantaDesc` | Texto | Capa de red / tipología de planta (Móvil, Acceso, Transporte). |
| 3 | **GESTOR** | `u.nombre` | Texto | Nombre del gestor de despliegue responsable del registro. |
| 4 | **FECHA CREACION** | `po.fecha_creacion` | Fecha-Hora | Timestamp exacto de creación del Itemplan en HubLean. |
| 5 | **FECHA CANCELACION** | `po.fechaCancelacion`| Fecha | Fecha de cancelación técnica o administrativa si aplica. |
| 6 | **TIPO PRESUP** | `po.flg_opex` | Texto | Imputación financiera: `CAPEX` (inversión) u `OPEX` (gasto). |
| 7 | **ITEMPLAN** | `po.itemplan` | Alfanumérico | Identificador único de 13 caracteres de la obra o bolsa. |
| 8 | **SISEGO** | `po.indicador` | Texto | Código de solicitud SISEGO / GICS para clientes B2B. |
| 9 | **ESTADO PLAN** | `ep.estadoPlanDesc` | Texto | Estado operativo de la obra (Pre-Diseño, En Aprobación, En Obra, Terminado, etc.). |
| 10 | **ESTADO CERT** | `v3.estado_sol` | Texto | Estado de la solicitud de certificación ante SAP. |
| 11 | **PROYECTO** | `p.proyectoDesc` | Texto | Proyecto corporativo de inversión. |
| 12 | **SUBPROYECTO** | `sp.subProyectoDesc` | Texto | Subproyecto específico móvil o de planta interna. |
| 13 | **PEP2** | `po.pep2` | Texto | Elemento PEP 2 de imputación SAP en obras CAPEX. |
| 14 | **OC** | `po.orden_compra` | Texto | Número de Orden de Compra oficial emitida por SAP ERP. |
| 15 | **DESCRIPCION OBRA**| `po.nombreProyecto` | Texto | Glosa o descripción técnica del alcance de la obra. |
| 16 | **MON** | `con.tipo_moneda` | Texto | Moneda del contrato: `PEN` (Soles) o `USD` (Dólares). |
| 17 | **IMPORTE INICIAL** | `po.costo_unitario_mo_crea_oc` | Moneda (3 dec) | Costo presupuestado inicial cotizado de Mano de Obra. |
| 18 | **IMPORTE FINAL** | `costo_final_mo` | Moneda (3 dec) | Costo liquidado final validado por la supervisión. |
| 19 | **IMPORTE SAP** | `po.costo_sap` | Moneda (3 dec) | Monto formalizado en el pedido de compra en SAP. |
| 20 | **C.PADRE** | `con.alias` | Texto | Nombre del Contrato Marco Padre regulador de la tarifa. |
| 21 | **CM** | `con.contrato_marco`| Texto | Código formal del contrato marco suscrito con la EECC. |
| 22 | **PROVEEDOR** | `ec.empresaColabDesc`| Texto | Razón social de la Empresa Colaboradora asignada. |
| 23 | **CUENTA** | `po.cuenta` | Texto | Cuenta contable imputada en obras OPEX. |
| 24 | **CECO** | `po.ceco` | Texto | Centro de Costos financiero en obras OPEX. |
| 25 | **AF** | `po.area_funcional` | Texto | Área Funcional asignada en obras OPEX. |
| 26 | **LINEA OPEX** | `lio.descripcion` | Texto | Línea presupuestaria operativa de gasto. |
| 27 | **FECHA LIQUIDACION**| `po.fechaEjecucion` | Fecha | Fecha de conclusión de trabajos en campo. |
| 28 | **NRO CERT** | `po.codigo_certificacion` | Texto | Código de hoja de entrada de servicios / certificación SAP. |
| 29 | **ZONA** | `z.nombre` | Texto | Zona operativa geográfica (Lima, Norte, Sur, Centro). |
| 30 | **CODIGO** | `po.codigo_unico` | Texto | Código único de sitio / estación base celular. |
| 31 | **SITIO** | `po.nom_estacion_matriz` | Texto | Nombre de la estación o nodo de telecomunicaciones. |
| 32 | **DPTO / PROV / DIST**| `po.departamento_matriz` | Texto | Ubicación política departamental, provincial y distrital. |
| 33 | **DIRECCIÓN** | `po.direccion` | Texto | Dirección física del emplazamiento de la estación. |
| 34 | **COORD X / COORD Y**| `po.coordX`, `po.coordY`| Numérico | Coordenadas geográficas (Latitud y Longitud WGS84). |
| 35 | **QUIEBRES** | `tiene_quiebre` | Texto | Banderín indicador de retención presupuestal (`SI` / `NO`). |
| 36 | **MOTIVO QUIEBRE** | `po.motivoDescQuiebre` | Texto | Causal tipificada de retención en quiebre presupuestal. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico Legacy | Comportamiento del Sistema | Mensaje de Negocio en Pantalla |
|---|---|---|---|---|
| Sesión inactiva al disparar reporte | `MSG-MAS-EXT-001` | `$idUsuario == null` | Bloqueo y redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Falla al consultar base de datos | `MSG-MAS-EXT-004` | `Exception en catch` | Retorno `error: 1` y notificación toast | "Ocurrió un error al generar el reporte de orden de compra." |
| Sin registros para la contrata | `MSG-MAS-EXT-003` | `data.length === 0` | Muestra notificación informativa | "No se encontraron registros para los criterios del reporte." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad y Coherencia Maestra de PlanObra):** La extracción no aplica filtros de exclusión arbitrarios; expone el estado operativo real y fidedigno de cada obra.
* **`RN-MAS-010` (Bifurcación Presupuestal CAPEX vs OPEX):** El padrón reporta con precisión si la obra opera bajo fondos de capital (PEP 2) o fondos de gasto (CECO/Cuenta/Línea OPEX).
* **`RN-MAS-011` (Integración Jerárquica de Bolsas de Compra):** Las obras individuales y bolsas se unifican mediante `UNION ALL` garantizando que los totales consolidados cuadren con la reportería financiera.
* **`RN-GLO-001` (Auditoría Inmutable):** Las descargas de padrón quedan registradas con la identidad del usuario y timestamp.
* **`RN-GLO-002` (Restricción Multitenant RBAC):** Los contratistas solo pueden visualizar las obras adjudicadas a su RUC (`idEmpresaColab`).

---

## 6. Criterios de Aceptación (BDD Gherkin)

```gherkin
@FLUJO-MAS-GES-EXT-PLANOBRA @smoke @happy_path
Escenario: Extracción exitosa del Padrón Maestro PlanObra
  Dado que un Analista de Gestión con rol "ROLE_ANALISTA_GESTION" y permiso DB 28 tiene sesión activa
  Cuando hace clic en la tarjeta "PLANOBRA." de la consola de extractores
  Entonces el sistema activa el spinner global de carga
  Y ejecuta la consulta asíncrona "POST /reportePlanobra1" recuperando las obras individuales y bolsas
  Y genera dinámicamente el archivo Excel "PLANOBRA YYYY-MM-DD HH.mm.xlsx" con 36 columnas estandarizadas
  Y aplica formato numérico de 3 decimales a los importes y fecha DD/MM/YYYY
  Y desactiva el spinner completando la descarga en el navegador

@FLUJO-MAS-GES-EXT-PLANOBRA @negative @security
Escenario: Restricción multitenant para Empresas Colaboradoras (EECC)
  Dado que un usuario perteneciente a la contrata con idEmpresaColab = 5 solicita el reporte
  Cuando se procesa la consulta en backend
  Entonces el sistema acota estrictamente el WHERE con "po.idEmpresaColab = 5"
  Y el archivo resultante contiene única y exclusivamente obras asignadas a dicha empresa
```

