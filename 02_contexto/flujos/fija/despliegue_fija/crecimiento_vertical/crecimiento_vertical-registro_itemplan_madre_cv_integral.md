---
flow_id: "FL-FIJ-RT-REGIPMCVINTEGRAL"
name: "Flujo Oficial de Registro ItemPlan Madre CV Integral"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 347
permission_parent_id: 233
module_id: 2
route: "/regIPMCVIntegral"
legacy_controller: "cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral"
legacy_view: "vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral"
legacy_model: "mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-064"
participants:
  - "GESTOR PROYECTOS CV / PLANIFICADOR RED (ID: 92 / 129)"
  - "VALIDADOR PRESUPUESTAL / VALIDADOR PQT (ID: 51)"
  - "ADMINISTRADOR / SOPORTE TI (ID: 4 / 101)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-008"
  - "RN-FIJ-016"
  - "RN-FIJ-037"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/regIPMCVIntegral"
  controller: "{'name': 'C_reg_itemplan_madre_cv_integral.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_reg_itemplan_madre_cv_integral_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['fechaActual', 'getPepItemplanMadre', 'getSubProyectoItemMadre', 'getTbItemsMadre', 'index', 'regItemPlanMadre'], 'post_inputs': ['cmbSubProyecto', 'idProyecto', 'idSubProyecto', 'idpep', 'inputCoordX', 'inputCoordY', 'nomMadre', 'selectEmpresaColab', 'selectPrioridad', 'textMonto'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession', 'zonasSession'], 'libraries_loaded': ['lib_utils', 'map_utils/coordenadas_utils', 'upload'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['NRO', 'NOMBRE', 'PROYECTO', 'SUBPROYECTO', 'ITEMPLAN MADRE', 'FECHA REGISTRO'], 'dynamic_onclick_events': [], 'dynamic_data_attributes': []}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 23:13:25'}"
  method: "regIPMCVIntegral"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral.php', 'encoding': 'UTF-8', 'modals': ['modalAlerta'], 'forms': [], 'tables': ['data-table'], 'inputs': ['btnSaveAll', 'cmbSubProyecto', 'fecRecepcion', 'fileuploadOP', 'idpep', 'inputCoordX', 'inputCoordY', 'inputNomCli', 'inputNumCar', 'itemplan', 'pac-input', 'presupuesto_pep', 'selectAno', 'selectCentral', 'selectEmpresaColab', 'selectPrioridad', 'textMonto', 'textNombreMadre', 'txt_departamento', 'txt_distrito', 'txt_provincia'], 'ajax_endpoints': ['getPepItemplanMadre', 'getSubProyectoIPMCVIntegral', 'insertIPMCVIntegral', 'lstItemplanHijo', 'pqt_getZonalPO', 'pqt_obtCentralPorCodigo'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_reg_itemplan_madre_cv_integral.md', 'updated_at': '2026-10-19 23:13:26'}]
---

# Flujo Oficial de Registro ItemPlan Madre CV Integral (`/regIPMCVIntegral`)

> **Identificador del Flujo:** `FL-FIJ-RT-REGIPMCVINTEGRAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php`  
> **Permiso ID:** `347` (`Registro ItemPlan Madre CV Integral`, Padre `233` - `Crecimiento Vertical`, Módulo Paquetizado: `2`) | **Ruta:** `/regIPMCVIntegral`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-064`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-008`, `RN-FIJ-016`, `RN-FIJ-037`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna la creación, inicialización jerárquica y vinculación presupuestal del **ItemPlan Madre para Crecimiento Vertical Integral** (`/regIPMCVIntegral`). Esta capacidad permite a los Gestores de Proyectos y Planificadores de Red Fija registrar la cabecera macro-estructural de un complejo habitacional, condominio o predio multifamiliar (MDU) bajo la modalidad **Crecimiento Vertical Integral (Proyecto ID: 21)**. A través de este flujo se capturan el nombre del predio madre, el subproyecto especializado (`Parámetro de Catálogo`), la Empresa Colaboradora especializada (EECC), las coordenadas geográficas centrales WGS84 mediante visor GIS interactivo, y la fase anual en curso (`faseDesc = YEAR(NOW())`). El sistema genera un código unívoco de obra madre mediante `generarIPMCVIntegral()`, persistiéndolo en la entidad `itemplan_madre_cv` con estado **12 (Activo / En Proceso)**, sirviendo como paraguas administrativo y financiero que posteriormente consolidará y agrupará a los Itemplans Hijas correspondientes a cada edificio, torre o bloque individual.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Proyectos CV / Planificador Red (ID: 92 / 129) | Validador Presupuestal / Validador PQT (ID: 51) | Administrador / Soporte TI (ID: 4 / 101) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Registro Madre (`/regIPMCVIntegral`)** | **A / R** | C | I | **S** (Valida Permiso DB 347, Padre 233, Módulo 2) |
| **2. Carga GIS y Captura de Coordenadas de Predio** | **A / R** | I | I | **S** (Renderiza mapa con `getJsonCoordenadas`) |
| **3. Carga Dinámica de Subproyectos CV Integral** | **A / R** | I | I | **S** (Filtra subproyectos CV Integral: 21, 686) |
| **4. Validación de Elemento PEP y Saldo Temporal** | C | **A** | I | **S** (Consulta `bolsa_pep` y `sap_detalle`) |
| **5. Persistencia Transaccional de ItemPlan Madre** | **A / R** | C | **A** | **S** (Ejecuta `generarIPMCVIntegral` e inserta en `itemplan_madre_cv`) |
| **6. Actualización y Renderizado de Grilla Madre** | I | I | **A** | **S** (Ejecuta `getDataTablaItemMadre` y refresca `#data-table`) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Sesión válida en el sistema con Permiso DB `347` (`Registro ItemPlan Madre CV Integral`), vinculado al permiso padre `233` (`Crecimiento Vertical`, Módulo `2`).
2. **Denominación Formal del Predio:** Nombre alfanumérico que identifique de forma unívoca al condominio o complejo vertical (ej. *"CONDOMINIO LOS CIPRECES - TORRES A-D"*).
3. **Subproyecto CV Integral Válido:** Pertenencia al proyecto Cableado de Edificios (CV, Proyecto ID: 21) adscrito a subproyectos paquetizados de tipo integral (`Parámetro de Catálogo`).
4. **Georreferenciación Válida:** Coordenadas latitud y longitud WGS84 dentro del ámbito territorial nacional de la operadora capturadas mediante Google Maps.
5. **Empresa Colaboradora Seleccionada:** Contratista asignada con contrato marco de Crecimiento Vertical vigente.

### 2.2 Catálogos de Dominio Asociados

#### 2.2.1 Proyectos y Subproyectos Jerárquicos CV Integral
| ID Proyecto | Nombre de Proyecto | ID Subproyecto | Nombre de Subproyecto | Tipología Operativa |
|:---:|---|:---:|---|---|
| `21` | CABLEADO DE EDIFICIOS (CV) | `686` | CV INTEGRAL - MADRE CONDOMINIOS | Agrupador jerárquico de condominios y predios verticales múltiples |

#### 2.2.2 Estados del ItemPlan Madre
| ID Estado | Denominación Estado | Significado en Negocio | Rol en Jerarquía |
|:---:|---|---|---|
| `12` | `ACTIVO / EN GESTIÓN` | Expediente Madre inicializado y disponible | Permite vincular N Itemplans Hijas correspondientes a torres o edificios |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Creación e Inicialización de ItemPlan Madre CV

```mermaid
flowchart TD
    subgraph UI_Fase1["Fase 1: Entrada de Datos y Georreferenciación"]
        A1["Acceso a /regIPMCVIntegral (Permiso 347)"] --> A2["Ingresar Nombre del Condominio (#nomMadre)"]
        A2 --> A3["Cargar Subproyectos CV Integral"]
        A3 --> A4["Seleccionar Subproyecto (#cmbSubproyecto = 686)"]
        A4 --> A5["Seleccionar Empresa Colaboradora (#selectEmpresaColab)"]
        A5 --> A6["Ubicar Predio en Google Maps y Capturar Lat/Lng (#inputCoordX, #inputCoordY)"]
    end

    subgraph BE_Fase2["Fase 2: Validación Presupuestal Opcional"]
        A6 --> B1{"¿Se asocia PEP previa?"}
        B1 -- "Sí" --> B2["Consultar PEP y validar saldo presupuestal"]
        B2 --> B3["Validar Saldo Temporal en sap_detalle (monto_temporal > textMonto)"]
        B3 --> B4["Poblar PEP Seleccionada (#idpep)"]
        B1 -- "No" --> C1["Continuar con registro sin PEP inmediata"]
        B4 --> C1
    end

    subgraph BE_Fase3["Fase 3: Persistencia e Inicialización Jerárquica"]
        C1 --> C2["Clic en Botón [Guardar ItemPlan Madre]"]
        C2 --> C3["Solicitar Registro de ItemPlan Madre"]
        C3 --> C4["Validar Sesión Activa de Usuario"]
        C4 --> C5["Generar Código Madre Único de Obra"]
        C5 --> C6["Obtener Fase Anual Activa del Sistema"]
        C6 --> C7["INSERT en itemplan_madre_cv (itemplan_m_cv, estado=12, coordX, coordY, ...)"]
        C7 --> C8["Consultar Historial de Obras Madre"]
        C8 --> C9["Retornar JSON con Código Madre y HTML de Grilla Actualizada"]
        C9 --> C10["Refrescar Grilla #data-table y Notificar Éxito al Usuario"]
    end
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    nodo_inicio["🟢 Inicio: Planificador accede a registro de ItemPlan Madre"] --> nodo_sesion{"¿Sesión activa y Permiso DB 347 válido?"}
    
    nodo_sesion -- "No" --> nodo_err_login["🔴 Redirigir a Pantalla de Autenticación"]
    
    nodo_sesion -- "Sí" --> nodo_load_ui["Cargar Consola de Registro ItemPlan Madre"]
    nodo_load_ui --> nodo_load_map["Renderizar Visor de Mapa con coordenadas base"]
    nodo_load_ui --> nodo_cons_subp["Solicitar catálogo de Subproyectos CV Integral"]
    nodo_cons_subp --> nodo_fill_subp["Poblar Selector con Subproyecto CV Integral (686)"]
    
    nodo_fill_subp --> nodo_user_input["Planificador ingresa Nombre de Condominio y EECC"]
    nodo_user_input --> nodo_user_pin["Marca ubicación central en el mapa para capturar X / Y"]
    
    nodo_user_pin --> nodo_click_save["Clic en Botón Guardar ItemPlan Madre"]
    nodo_click_save --> nodo_trans_save["Transmitir solicitud de registro de ItemPlan Madre"]
    
    nodo_trans_save --> nodo_eval_server{"¿Sesión y parámetros obligatorios válidos?"}
    nodo_eval_server -- "No" --> nodo_err_save["Retornar error y mostrar alerta en pantalla"]
    nodo_err_save --> nodo_end_err["🟡 Corrección de datos por el usuario"]
    
    nodo_eval_server -- "Sí" --> nodo_gen_ipm["Generar Código ItemPlan Madre unívoco"]
    nodo_gen_ipm --> nodo_get_fase["Consultar Identificador de Fase Anual Actual"]
    nodo_get_fase --> nodo_guarda_db["Insertar registro en itemplan_madre_cv con estado Activo [12]"]
    
    nodo_guarda_db --> nodo_eval_ins{"¿Inserción exitosa?"}
    nodo_eval_ins -- "No" --> nodo_err_db["Lanzar alerta: Error al Insertar itemplan madre cv"]
    nodo_err_db --> nodo_end_err
    
    nodo_eval_ins -- "Sí" --> nodo_reload_grid["Obtener tabla actualizada de Obras Madre"]
    nodo_reload_grid --> nodo_res_ok["Retornar respuesta con código madre y datos de tabla"]
    nodo_res_ok --> nodo_show_alert["Desplegar confirmación modal y código de Itemplan Madre generado"]
    nodo_show_alert --> nodo_end_ok["🔴 Fin del Proceso: ItemPlan Madre CV Inicializado"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor P as Gestor Proyectos CV / Planificador (ID: 92 / 129)
    participant UI as Consola Web de ItemPlan Madre
    participant BE as Orquestador Backend CV
    participant MMCV as Gestor de ItemPlan Madre
    participant DB as Base de Datos

    P->>UI: 1. Abre pantalla de Registro ItemPlan Madre
    UI->>BE: 2. Solicitar opciones de subproyecto CV Integral
    BE->>DB: 3. Consultar subproyectos autorizados
    DB-->>BE: 4. Retorna subproyectos de modalidad integral
    BE-->>UI: 5. Retorna opciones de subproyecto
    
    P->>UI: 6. Ingresa nombre, selecciona EECC y fija punto en mapa
    P->>UI: 7. Clic en botón Guardar ItemPlan Madre
    UI->>BE: 8. Transmitir formulario de registro
    
    BE->>BE: 9. Valida sesión activa de usuario
    BE->>MMCV: 10. Solicitar generación de correlativo unívoco
    MMCV->>DB: 11. Consultar y generar secuencia única de obra madre
    DB-->>MMCV: 12. Retorna código de obra madre (ej. "IPM-CV-2026-0042")
    
    BE->>MMCV: 13. Consultar fase anual activa
    MMCV->>DB: 14. Consultar identificador de fase actual
    DB-->>MMCV: 15. Retorna identificador de fase
    
    BE->>MMCV: 16. Solicitar persistencia de la nueva obra madre
    MMCV->>DB: 17. Insertar registro en itemplan_madre_cv con estado Activo [12]
    DB-->>MMCV: 18. Inserción confirmada
    
    BE->>MMCV: 19. Consultar listado actualizado de obras madre
    MMCV->>DB: 20. Consultar histórico de obras madre
    DB-->>MMCV: 21. Retorna histórico de obras madre
    
    BE-->>UI: 22. Confirma creación exitosa y envía tabla actualizada
    UI-->>P: 23. Despliega confirmación de creación exitosa y refresca grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola de ItemPlan Madre CV
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#nomMadre` | Input Text (Alfanumérico) | `Nombre ItemPlan Madre` | Nombre representativo del condominio o predio multifamiliar. |
| `#cmbProyecto` | Dropdown Select | `Proyecto` | Proyecto corporativo (`Crecimiento Vertical`, Proyecto ID: 21). |
| `#cmbSubproyecto` | Dropdown Select (Dinámico) | `Subproyecto` | Subproyecto cargado vía AJAX (`CV Integral - Madre Condominios`, ID: 686). |
| `#selectEmpresaColab` | Dropdown Select | `Empresa Colaboradora (EECC)` | Contrata responsable de la obra integral del complejo. |
| `#inputCoordX` / `#inputCoordY` | Input Text (Coordenadas) | `Coordenadas Latitud / Longitud` | Ubicación central del condominio obtenida interactivamente desde el mapa. |
| `#map` | Visor GIS (Google Maps) | `Localizador Satelital de Complejo` | Cartografía para fijar el pin geográfico del condominio. |
| `#idpep` | Input Text / Hidden | `Elemento PEP Presupuestal` | Código PEP asociado para respaldo financiero de la obra madre. |
| `#textMonto` | Input Numérico | `Monto Estimado de Inversión` | Presupuesto preliminar a comprometer en el saldo de la PEP. |
| `#btnSaveAll` | Botón Acción (Primario) | `Guardar ItemPlan Madre` | Valida y transmite el formulario para registrar la nueva obra madre en base de datos. |
| `#data-table` | Grilla Dinámica / DataTable | `Historial de Itemplans Madre` | Tabla con columnas de Nro, Nombre, Proyecto, Subproyecto, Itemplan Madre y Fecha Registro. |
| `#modalAlerta` | Ventana Modal Dinámica | `Confirmación y Mensajería` | Modal emergente para confirmaciones operativas y feedback del sistema. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sin sesión activa` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión ha expirado, ingrese nuevamente!! |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |
| **Falla en inserción de registro** | `MSG-FIJ-064A` | `data['error'] == EXIT_ERROR` | Transaccionalidad / BD | Cancelación de operación | Error al Insertar itemplan madre cv!! |
| **Sin disponibilidad de PEP** | `MSG-FIJ-064B` | `count($result) === 0` | Control Presupuestal | Excepción en búsqueda | No encontro ninguna PEP |
| **Saldo insuficiente en PEP** | `MSG-FIJ-064C` | `monto_temporal <= textMonto` | Control de Fondos SAP | Advertencia operativa | La PEP seleccionada no cuenta con saldo temporal suficiente |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** El ItemPlan Madre se inicializa en estado **12 (Activo / En Proceso)**, manteniéndose abierto durante todo el ciclo de ejecución y liquidación de sus obras hijas asociadas.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** El acceso a `/regIPMCVIntegral` y sus endpoints AJAX asociados exige sesión activa y Permiso DB `347` (Padre `233`, Módulo `2`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica restrictivamente al proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**.
* **`RN-FIJ-008` (Consolidación Jerárquica de Itemplan Madre e Hijas MDU):** Todo ItemPlan Madre de CV Integral constituye una entidad de agrupación obligatoria para proyectos de condominios y edificios múltiples, centralizando la asignación de EECC y geolocalización de cluster.
* **`RN-FIJ-016` (Parametrización y Trazabilidad de Obras CV):** El registro debe almacenar las coordenadas geográficas centrales y la fase presupuestal anual vigente para permitir la posterior vinculación de las torres hijas.
* **`RN-FIJ-037` (Asignación y Restricción de Empresa Colaboradora):** La EECC seleccionada para el ItemPlan Madre rige de manera predeterminada para todos los Itemplans Hijas que se creen bajo su jerarquía en la modalidad integral.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Georreferenciación GIS, Carga Paramétrica y Alta Transaccional de ItemPlan Madre CV Integral [HU-FIJ-064]
* **Propósito Operativo:** Proveer una plataforma unificada para capturar la ficha macro-estructural de un condominio o complejo habitacional del proyecto Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), geolocalizar el centroide del predio mediante visor Google Maps, validar la disponibilidad de elementos PEP presupuestales y generar de forma atómica el código unívoco de ItemPlan Madre en estado 12 (Activo / En Proceso) para la posterior agrupación jerárquica de obras hijas.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Proyectos CV o Planificador de Red con Permiso DB `347`. Denominación del condominio en `#nomMadre`, subproyecto CV Integral (`Parámetro de Catálogo`), Empresa Colaboradora (`selectEmpresaColab`), coordenadas WGS84 (`inputCoordX`, `inputCoordY`) capturadas desde `#map`, y parámetro presupuestal opcional (`idpep`, `textMonto`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Carga Paramétrica, Subproyecto CV Integral y Georreferenciación GIS:** Carga dinámicamente los subproyectos del Proyecto 21 autorizados para la modalidad integral (`__buildComboSubProyIPMCVIntegral(21, 686)`). Inicializa la cartografía con las coordenadas base del servidor (`coordenadas_utils::getJsonCoordenadas()`) permitiendo interactividad de marcado y captura bidireccional en `#inputCoordX` e `#inputCoordY`.
  - **Eje 2: Validación Presupuestal y Consulta de Saldo Temporal PEP:** Consulta las PEP disponibles en `bolsa_pep` (`tipo_pep = 2`, `idEstacion = 1`, `estado = 1`) para el subproyecto seleccionado. Cruza contra `sap_detalle` verificando que el saldo temporal sea mayor al monto planificado (`monto_temporal > textMonto`). Si no hay elementos retorna `MSG-FIJ-064B`.
  - **Eje 3: Generación Unívoca de Código Madre y Persistencia Transaccional:** Valida la presencia de sesión de usuario (`idPersonaSession`). Genera el correlativo oficial unívoco de obra madre mediante `el generador de correlativos de obras madre`. Consulta la fase anual activa en `fase` (`YEAR(NOW())`) mediante `getIDFaseActual()`. Inserta el registro en la entidad `itemplan_madre_cv` (`itemplan_m_cv`, `idProyecto`, `idSubProyecto`, `nombre`, `coordenadaX`, `coordenadaY`, `idEmpresaColab`, `idEstado = 12`, `idFase`). Si la inserción falla, arroja `MSG-FIJ-064A`. Consulta el histórico actualizado mediante `getDataTablaItemMadre()` y retorna el JSON con el nuevo código y el HTML de la grilla `#data-table` actualizado.
* **Resultado y Efecto de Negocio:** Formalización del expediente macro en el portafolio corporativo, dejando la estructura lista para que los bloques y torres se vinculen de forma masiva o individual como obras hijas.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `getSubProyectoItemMadre()`, `getPepItemplanMadre()`, `regItemPlanMadre()` y `getTbItemsMadre()` en `controllers/cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php`, vista `views/vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral.php`, script `public/js/js_planobra/js_reg_ipm_cv_integral.js`, y modelos `models/mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral.php`, `models/mf_plan_obra/m_reg_itemplan_madre.php` y `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Registro Masivo de Itemplans CV (`/getregcvmasivo`):** Permite vincular las obras hijas de cada torre al ItemPlan Madre previamente registrado.
2. **Bandeja de Aprobación de CV (`/getBandejaAprobCv`):** Muestra el agrupador madre en la consola de validación jerárquica.
3. **Control Presupuestal y Certificación SAP:** El ItemPlan Madre canaliza la imputación financiera consolidada de los fondos de inversión del condominio.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Creación Exitosa de ItemPlan Madre CV Integral (Happy Path)
* **Dado que** un Planificador de Red con Permiso DB `347` accede a `/regIPMCVIntegral`,
* **Cuando** ingresa el nombre `"CONDOMINIO ALTO SUR"`, selecciona el subproyecto `"CV INTEGRAL - MADRE CONDOMINIOS (686)"`, asigna una EECC válida y marca las coordenadas geográficas en el mapa,
* **Entonces** el sistema genera un nuevo código unívoco de ItemPlan Madre (ej. `"IPM-CV-2026-0042"`), inserta el registro en `itemplan_madre_cv` con estado `"12"` y la fase actual, refresca la grilla `#data-table` mostrando la nueva fila y despliega la alerta modal de éxito.

#### Escenario 2: Rechazo por Sesión Expirada
* **Dado que** la sesión de usuario caducó mientras se completaba el formulario,
* **Cuando** el usuario pulsa en `"Guardar ItemPlan Madre"`,
* **Entonces** el backend intercepta la llamada, verifica `Sin sesión activa`, cancela la persistencia y emite el mensaje: `"Su sesión ha expirado, ingrese nuevamente!!"`.

#### Escenario 3: Consulta y Filtrado de PEP con Saldo Disponible
* **Dado que** el gestor requiere vincular un saldo presupuestal previo y digita un monto estimado en `#textMonto`,
* **Cuando** se ejecuta la búsqueda de PEP para el subproyecto seleccionado,
* **Entonces** el sistema consulta `bolsa_pep` y `sap_detalle`, filtrando y autopoblando únicamente aquellos elementos PEP que posean un saldo temporal mayor al monto solicitado (`monto_temporal > textMonto`).

---
