---
flow_id: "FL-FIJ-RT-GETPLANIFICACIONADMIN"
name: "Flujo Oficial de Gestionar Planificación CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 274
permission_parent_id: 233
module_id: 2
route: "/getPlanificacionAdmin"
legacy_controller: "cf_planificacion/C_plan_admin"
legacy_view: "vf_planificacion/v_plan_admin"
legacy_model: "mf_planificacion/m_plan_admin"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-058"
participants:
  - "PLANIFICADOR DE RED FIJA (ID: 92)"
  - "SUPERVISOR DE INVERSIONES TDP (ID: 94)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-008"
  - "RN-FIJ-016"
  - "RN-FIJ-023"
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
  route: "/getPlanificacionAdmin"
  controller: "{'name': 'C_plan_admin.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_planificacion_C_plan_admin_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_planificacion/C_plan_admin.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['actualizarPlanAsig', 'asignarItemPlani', 'generarOcByPlan', 'getDataCuotasPlan', 'getDataTablaPlanificacion', 'getItemplanAllBySubPlan', 'getObrasPlanificacion', 'getTablaItemByPlan', 'getTablaObraAll', 'index', 'insertPlanifica'], 'post_inputs': ['arrayData', 'cantidad', 'cantidadCuotas', 'cantidad_plan', 'faseDesc', 'idFase', 'idMes', 'idSubProyecto', 'id_plan', 'nomPlan', 'nom_plan'], 'get_inputs': [], 'session_vars': ['idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils', 'zip'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table', 'data-table2', 'data-table4'], 'dynamic_table_columns': ['NOMPRE PLAN', 'ITEMPLAN', 'SUBPROYECTO', 'EECC', 'COD. SOLICITUD', 'ORDEN COMPRA', 'ABRE PUERTA/PORCENTAJE', 'FECHA CREACION', 'ACCIÓN', 'NOMBRE PLAN', 'MES', 'CANTIDAD'], 'dynamic_onclick_events': ['abrirModalEliminar', 'openModalEditPlan'], 'dynamic_data_attributes': ['data-accion', 'data-cantidad_plan', 'data-id_plan', 'data-itemplan', 'data-nom_plan']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:59:31'}"
  method: "getPlanificacionAdmin"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_planificacion/v_plan_admin', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_planificacion/v_plan_admin.php', 'encoding': 'UTF-8', 'modals': ['modalAsigItem', 'modalEditPlan'], 'forms': [], 'tables': ['data-table', 'data-table2', 'data-table4'], 'inputs': ['cantidadCuotas', 'cantidadPlan', 'cmbFase', 'cmbMes', 'cmbPlan', 'cmbSub', 'edit_cantidad', 'edit_nom_plan', 'nomPlan'], 'ajax_endpoints': ['actualizarPlanAsig', 'asignarItemPlani', 'generarOcByPlan', 'getDataCuotasPlan', 'getItemplanAllBySubPlan', 'getObrasPlanificacion', 'insertPlanifica'], 'doc_md_path': 'views/view_vf_planificacion_v_plan_admin.md', 'updated_at': '2026-10-19 22:59:32'}]
---

# Flujo Oficial de Gestionar Planificación CV (`/getPlanificacionAdmin`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETPLANIFICACIONADMIN`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_planificacion/C_plan_admin.php`  
> **Permiso ID:** `274` (`Gestionar Planificacion`, Padre: `233` - `C. Vertical`, Módulo: `2`; RBAC Interno: `200` / Padre: `223`) | **Ruta:** `/getPlanificacionAdmin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-058`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-008`, `RN-FIJ-016`, `RN-FIJ-023`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la administración de planes maestros, la asignación controlada de obras y la generación en lote de Solicitudes de Orden de Compra (OC CAPEX en SAP ERP) para el despliegue del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/getPlanificacionAdmin`, los Planificadores de Red, Gestores de Obra y Supervisores de Inversiones TDP gobiernan el ciclo de vida de los planes masivos divididos en dos pestañas operativas:

1. **Pestaña REGISTRO (`#registro`):** Permite configurar planes de planificación masiva (`subproyecto_fases_cant_item_planificacion`), validando en tiempo real que la cantidad total planificada no supere las cuotas anuales configuradas para el Subproyecto y Fase (`subproyecto_fases_cant_itemplan`). Asimismo, permite editar la cantidad y nombre del plan mediante la ventana modal `#modalEditPlan` (con regla estricta de prohibición de disminución de cupo).
2. **Pestaña ASIGNACIÓN (`#asigna`):** Permite vincular obras individuales (Itemplans huérfanos sin plan asignado) a un plan determinado mediante la ventana modal `#modalAsigItem`, controlando que la cantidad de obras seleccionadas no exceda el tope planificado (`flg_top_cantidad`). Desde esta consola se dispara la **Generación de Solicitud OC CAPEX**, la cual exige condición de completitud al 100% y que todos los predios hayan sido aprobados en la validación técnica de abrelatas/porcentaje (`cv.estado_aprob = 1` en `planobra_detalle_cv`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Planificador de Red (ID: 92) | Supervisor Inversiones TDP (ID: 94) | Jefe de Obra EECC (ID: 91) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Planificación** | **A / R** | C | I | **S** (Valida Permiso DB 274/200 y renderiza pestañas) |
| **2. Creación y Edición de Planes** | **A / R** | C | I | **S** (Controla cupos anuales y persiste planes de despliegue) |
| **3. Asignación de Obras a Plan** | **A / R** | C | I | **S** (Valida tope de cupo y vincula obras huérfanas en el plan) |
| **4. Generación en Lote de Solicitudes OC** | **A / R** | **A** | I | **S** (Valida aprobación técnica al 100% y genera solicitud OC en SAP) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer sesión activa y contar con el **Permiso DB ID: 274** (`Gestionar Planificacion`, menú `C. Vertical` / Padre DB `233`, Módulo `2`) y autorización RBAC interna `200` (`ID_PERMISO_HIJO_PQT_REGIND_OBRA`).
2. Para crear planes en `#registro`, el subproyecto seleccionado debe contar con cuotas configuradas en `subproyecto_fases_cant_itemplan` para la Fase activa (`faseDesc`), impidiendo registros si la cuota es 0 o inexistente.
3. Para asignar Itemplans en `#asigna`, las obras deben pertenecer al mismo Subproyecto del plan y encontrarse sin plan asociado (`po.id_plan IS NULL`).
4. Para generar la solicitud OC CAPEX, el plan debe alcanzar exactamente la cantidad planificada y el 100% de sus obras debe contar con aprobación en campo (`cv.estado_aprob = 1` en `planobra_detalle_cv`).

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Proceso de Planificación |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CV)** | Núcleo de despliegue de infraestructura vertical interna de fibra óptica en condominios y edificios. |

#### Catálogo de Subproyectos Críticos de Crecimiento Vertical
| ID Subproyecto | Nombre del Subproyecto | Modalidad de Planificación |
|---|---|---|
| **283** | **RUTAS EDIFICIOS CAPEX** | Despliegue de acometidas exteriores hacia predios verticales con imputación CAPEX. |
| **693** | **CTO EXPRESS** | Habilitación rápida de cajas de distribución óptica en edificios pre-cableados. |
| **702** | **RUTAS EDIFICIOS OPEX** | Mantenimiento y adecuación de rutas existentes en inmuebles bajo imputación de gasto operativo. |
| **703** | **CTO EXPRESS - 2 CTO** | Instalación ampliada de dobles terminales de red en edificios de alta densidad. |
| **707** | **CTO ADICIONAL** | Ampliación de puertos ópticos por copamiento de demanda en edificios existentes. |

#### Catálogo de Estados del Plan de Obra (`estados_plan`)
| ID Estado | Denominación Oficial | Rol en el Ciclo de Vida |
|---|---|---|
| **1** | **Pre Diseño** | Obra registrada en catastro pendiente de asignación a plan o contratista. |
| **2** | **Diseño** | Obra asignada con plan de ingeniería y generación de cotización preliminar. |
| **3** | **En Obra** | Obra con Orden de Compra aprobada en ejecución física por la contrata. |
| **19** | **En Licencia** | Obra retenida en gestión de permisos municipales o acceso edilicio. |
| **20** | **En Aprobación** | Obra pendiente de validación técnica de abrelatas o reserva de materiales. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Configuración y Gobernanza de Planes (`#registro`)
1. **Acceso a la Pestaña:** El operador visualiza la pestaña activa `REGISTRO`. La Fase se carga fijada/deshabilitada (`#cmbFase`) según la vigencia operativa anual.
2. **Consulta de Cuotas Disponibles:** Al seleccionar un Subproyecto (`#cmbSub`), el sistema consulta los cupos configurados. Si no cuenta con cuotas, el sistema notifica y bloquea la operación. Si existen cuotas, despliega la cantidad disponible en `#cantidadCuotas` y renderiza el historial de planes en `#contTablaPlanifica` (`#data-table4`).
3. **Registro de Plan:** El usuario ingresa Nombre del Plan (`#nomPlan`), Cantidad a planificar (`#cantidadPlan`) y Mes programado (`#cmbMes`). Al presionar *"Aceptar"*, el sistema verifica que la cantidad sea menor o igual a las cuotas disponibles y persiste el registro en el catálogo de planes de despliegue.
4. **Edición de Cupos (`#modalEditPlan`):** Desde la grilla `#data-table4`, el usuario puede presionar el icono de edición para modificar el nombre o ampliar la cantidad. El sistema prohíbe explícitamente disminuir el cupo planificado previamente.

### Modalidad 2: Asignación de Obras y Generación de OC CAPEX (`#asigna`)
1. **Selección del Plan Maestro:** El usuario cambia a la pestaña `ASIGNACIÓN` y selecciona el plan en el combo `#cmbPlan`. El sistema recupera y despliega en `#data-table` las obras ya vinculadas al plan con 8 columnas de auditoría.
2. **Apertura de Modal de Asignación (`#modalAsigItem`):** Al presionar *"Asignar"*, se abre la ventana `#modalAsigItem` solicitando las obras del mismo subproyecto que se encuentran huérfanas (sin plan asignado), renderizándolas en la tabla `#data-table2`.
3. **Marcado y Vinculación en Lote:** El operador marca las casillas de las obras (`checkListItem`) y presiona *"Aceptar"*. El servidor verifica que la suma de obras preexistentes más las seleccionadas no sobrepase la cantidad planificada. Si es conforme, actualiza la vinculación de las obras y registra la trazabilidad histórica.
4. **Disparo de Generación de OC:** Al presionar el botón *"Generar OC"*, el sistema valida que el plan haya alcanzado el cupo total y evalúa la aprobación técnica en campo. Si todas las obras cuentan con situación de abrelatas aprobada, delega la transacción al módulo de gestión de solicitudes de inversión creando la Solicitud de Orden de Compra CAPEX en SAP ERP.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_REGISTRO["Fase 1: Configuración de Planes de Despliegue (#registro)"]
        A["🟢 Inicio: Acceso a Consola de Planificación CV"] --> B["Cargar Filtros: Subproyectos, Meses y Fases Anuales"]
        B --> C["Seleccionar Subproyecto (#cmbSub) en Formulario"]
        C --> D_cuotas["Consultar Cuotas Anuales Disponibles en la Fase"]
        D_cuotas --> D{"❓ ¿Cuenta con Cuotas Configuradas en la Fase?"}
        D -- No --> E["⚠️ Alerta: Sin cuotas disponibles en la Fase"]
        D -- Sí --> F["Desplegar Cuotas (#cantidadCuotas) y Grilla Planes #data-table4"]
        F --> G["Ingresar Nombre Plan, Cantidad y Mes -> Clic en Aceptar"]
        G --> H["Validar Consistencia de Capacidad contra Cuotas"]
        H --> I{"❓ ¿Cantidad Planificada <= Cuotas Disponibles?"}
        I -- No --> J["⚠️ Bloqueo: Límite de cuota superado"]
        I -- Sí --> K["Persistir Plan Maestro en Base de Datos"]
        K --> F
    end

    subgraph SUB_ASIGNACION["Fase 2: Asignación Masiva de Obras (#asigna)"]
        F --> L["Cambiar a Pestaña ASIGNACIÓN (#asigna)"]
        L --> M["Seleccionar Plan Maestro en Dropdown #cmbPlan"]
        M --> N["Consultar Obras Asignadas y Renderizar Grilla #data-table"]
        N --> O["Clic en Botón Asignar para Vincular Obras Huérfanas"]
        O --> P["Abrir Modal #modalAsigItem con Obras Huérfanas (#data-table2)"]
        P --> Q["Marcar Casillas de Obras y Presionar Aceptar"]
        Q --> R["Validar Capacidad Remanente del Plan Seleccionado"]
        R --> S{"❓ ¿Total de Obras <= Tope Máximo del Plan?"}
        S -- No --> T["⚠️ Bloqueo: Plan llegó al límite de capacidad"]
        S -- Sí --> U["Actualizar Vinculación de Obras y Registrar Bitácora de Auditoría"]
        U --> N
    end

    subgraph SUB_ORDEN_COMPRA["Fase 3: Generación de Solicitud OC CAPEX en SAP"]
        N --> V["Clic en Botón Generar OC"]
        V --> W["Confirmar Diálogo de Aprobación en Ventana Emergente"]
        W --> X["Validar Aprobación Técnica de Abrelatas en Obras del Plan"]
        X --> Y{"❓ ¿100% de Obras Cuentan con Abrelatas Aprobado?"}
        Y -- No --> Z["⚠️ Bloqueo: Existen obras sin validación técnica aprobada"]
        Y -- Sí --> AA["Emitir Solicitud de Orden de Compra CAPEX en SAP ERP"]
        AA --> AB{"❓ ¿Respuesta de Validación Presupuestal en SAP?"}
        AB -- "Sin Presupuesto" --> AC["⚠️ Error: Sin presupuesto disponible en bolsa PEP"]
        AB -- "Sin PEP" --> AD["⚠️ Error: Subproyecto sin estructura PEP configurada"]
        AB -- "Conforme" --> AE["✅ Solicitud OC CAPEX Creada Exitosamente en SAP ERP"]
    end

    E --> AF["🔴 Fin del Proceso"]
    AE --> AF
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Planificador as Planificador de Red Fija (ID: 92)
    participant UI as Consola Web (/getPlanificacionAdmin)
    participant Ctr as Controlador de Planificación CV
    participant ModPlan as Gestor de Planes de Despliegue
    participant ModUtils as Utilidades de Validación Técnica
    participant ModCapex as Gestor de Solicitudes OC CAPEX
    participant DB as Base de Datos / SAP ERP

    Planificador->>UI: 1. Ingresa a la consola de gestión de planificación
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr->>Ctr: 3. Valida sesión activa y permisos RBAC de planificación
    Ctr->>ModPlan: 4. Consultar planes de despliegue configurados
    Ctr-->>UI: 5. Renderiza consola con pestañas de Registro y Asignación

    alt Configuración de Plan Maestro
        Planificador->>UI: 6. Selecciona Subproyecto en formulario
        UI->>Ctr: 7. Solicitar cuotas configuradas para el subproyecto
        Ctr->>ModUtils: 8. Obtener balance de cuotas anuales
        Ctr-->>UI: 9. Retorna cuotas disponibles y grilla de planes
        Planificador->>UI: 10. Registra plan (Nombre, Cantidad, Mes)
        UI->>Ctr: 11. Solicitar creación de nuevo plan maestro
        Ctr->>ModPlan: 12. Validar tope de cuota y persistir plan
        Ctr-->>UI: 13. Notifica registro exitoso y refresca grilla de planes
    else Asignación de Obras y Solicitud OC
        Planificador->>UI: 14. Selecciona Plan en combo y pulsa "Asignar"
        UI->>Ctr: 15. Solicitar obras huérfanas elegibles para el plan
        Ctr->>ModPlan: 16. Recuperar obras sin plan del mismo subproyecto
        Ctr-->>UI: 17. Despliega modal de asignación con grilla de obras
        Planificador->>UI: 18. Marca obras huérfanas y confirma asignación
        UI->>Ctr: 19. Solicitar vinculación de obras al plan maestro
        Ctr->>ModPlan: 20. Validar capacidad del plan y actualizar obras
        ModPlan->>DB: 21. Actualizar plan en obras y registrar bitácora de auditoría
        Ctr-->>UI: 22. Notifica asignación exitosa y actualiza grilla del plan
        Planificador->>UI: 23. Pulsa "Generar OC" y confirma operación
        UI->>Ctr: 24. Solicitar emisión de orden de compra para el plan
        Ctr->>ModUtils: 25. Validar que el 100% de obras tengan abrelatas aprobado
        Ctr->>ModCapex: 26. Gestionar creación de solicitud OC en SAP ERP
        ModCapex->>DB: 27. Validar saldo en bolsa PEP y generar solicitud en SAP
        Ctr-->>UI: 28. Confirma creación exitosa de la Solicitud OC CAPEX
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Pestaña Registro** | `a[href='#registro']` | Tab Selector | Navegación Bootstrap | Conmuta a la vista de creación y parametrización de planes. |
| **Pestaña Asignación**| `a[href='#asigna']` | Tab Selector | Navegación Bootstrap | Conmuta a la vista de asignación de obras y solicitud de OC. |
| **Combo Fase** | `#cmbFase` | Dropdown Select2 | Catálogo `fase` | Presenta la fase operativa anual (modo disabled/lectura). |
| **Combo Subproyecto** | `#cmbSub` | Dropdown Select2 | Catálogo `subproyecto` | Dispara verificación de cuotas disponibles en la Fase. |
| **Cantidad Cuotas** | `#cantidadCuotas` | Input Texto | Numérico de solo lectura | Muestra el cupo total de obras asignado al subproyecto. |
| **Nombre Plan** | `#nomPlan` | Input Texto | Alfanumérico obligatorio | Denominación comercial del plan masivo. |
| **Cantidad Plan** | `#cantidadPlan` | Input Numérico | Entero positivo | Cantidad de obras del plan; validado contra `#cantidadCuotas`. |
| **Combo Mes** | `#cmbMes` | Dropdown Select2 | Catálogo 12 meses | Mes proyectado de ejecución de la obra. |
| **Grilla Planes** | `#data-table4` | DataTables | Tabla de Planes | Despliega planes configurados con acción para editar cupo. |
| **Combo Plan Asignación**| `#cmbPlan` | Dropdown Select2 | Planes activos | Carga las obras asignadas al plan en `#data-table`. |
| **Botón Asignar** | `button[onclick='openModalItemplan()']`| Botón Acción | Invocación Modal | Abre `#modalAsigItem` para vincular obras huérfanas. |
| **Botón Generar OC** | `button[onclick='generarOcPlan()']` | Botón Transaccional | Disparo SAP ERP | Valida abrelatas al 100% y genera la solicitud de orden de compra CAPEX. |
| **Grilla Obras Plan** | `#data-table` | DataTables | Obras del Plan | Grilla de 8 columnas con estado, EECC, OC y situación abrelatas. |
| **Modal Asignación** | `#modalAsigItem` | Ventana Modal | Bootstrap Modal | Grilla `#data-table2` con selección múltiple de Itemplans. |
| **Modal Edición Plan** | `#modalEditPlan` | Ventana Modal | Bootstrap Modal | Permite modificar nombre y ampliar cupos del plan. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Redirección obligatoria | Se finalizo la sesion, recargue la pagina. |
| **Permiso RBAC denegado** | `MSG-GLO-001` | `Acceso no autorizado` | Seguridad / Autorización | Bloqueo de acceso | Redirige a inicio de sesión sin renderizar la consola |
| **Subproyecto sin cuotas en Fase** | `MSG-FIJ-058A` | `Sin cuotas disponibles` | Planificación / Inversiones | Alerta preventiva | No cuenta con cuotas configuradas. |
| **Plan supera cuota disponible** | `MSG-FIJ-058B` | `Capacidad excedida` | Planificación / Control Cupos | Bloqueo funcional | La cantidad de plan debe ser menor a la cantidad de cuotas. |
| **Límite máximo de planificaciones**| `MSG-FIJ-058C`| `Límite de planes alcanzado` | Planificación / Capacidad | Bloqueo funcional | Llego al maximo de planificaciones permitidas, ingresar el plan en otro subproyecto. |
| **Reducción de cupo en edición** | `MSG-FIJ-058D` | `Reducción de cupo prohibida` | Gestión de Planes / Integridad | Bloqueo transaccional | No esta permitido disminuir la cantidad del plan. |
| **Exceso de obras asignadas al plan**| `MSG-FIJ-058E`| `Plan copado` | Asignación de Obras / Tope | Bloqueo transaccional | El plan ya llego al limite, seleccionar otra planificación. |
| **Obras sin aprobación de abrelatas**| `MSG-FIJ-058F`| `Abrelatas incompleto` | Calidad CV / Validación Técnica | Bloqueo de solicitud OC | Tiene itemplans que no paso por el abrepuerta o porcentaje. |
| **Bolsa PEP sin saldo presupuestal**| `MSG-FIJ-058G`| `Sin saldo presupuestal PEP` | Control Financiero / CAPEX | Bloqueo SAP | NO TIENE PRESUPUESTO PARA CREAR UNA SOLICITUD OC. |
| **Subproyecto sin configuración PEP**| `MSG-FIJ-058H`| `Estructura PEP ausente` | Configuración / Estructura SAP | Bloqueo SAP | NO TIENE PEP CONFIGURADA. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la consola de planificación y a sus operaciones transaccionales exige contar con el Permiso DB `274` (`Gestionar Planificacion`, menú `C. Vertical` / Padre `233`, Módulo `2`) y validación RBAC interna `200`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Se valida la sesión activa (`usernameSession`, `idPersonaSession`) en cada petición asíncrona hacia el controlador.
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica a obras de **Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)**.
* **`RN-FIJ-008` (Consolidación y Jerarquía de Predios MDU en Crecimiento Vertical):** La planificación masiva gobierna la vinculación agrupada de obras hijas por montante o edificio bajo un mismo plan maestro.
* **`RN-FIJ-016` (Parámetros y Control de Gestión en Cableado de Edificios):** La generación en lote de Solicitudes de OC CAPEX requiere que todas las obras del plan cuenten con verificación técnica conforme de porcentaje de factibilidad y situación de abrelatas (`cv.estado_aprob = 1`).
* **`RN-FIJ-023` (Control Bloqueante de Cupos de Obra por Fase Anual):** La creación de nuevos planes está estrictamente acotada a las cuotas anuales configuradas por Subproyecto y Fase, impidiendo la emisión de órdenes si se sobrepasa el cupo presupuestado.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Gestión Integral de Planificación, Asignación de Obras y Solicitud de OC CAPEX CV [HU-FIJ-058]
* **Propósito Operativo:** Proveer una plataforma unificada para gobernar el ciclo integral de planificación masiva en proyectos de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), permitiendo la parametrización de planes maestros acotados a cuotas anuales por subproyecto y fase, la asignación masiva controlada de obras huérfanas validando la capacidad máxima del plan, y la emisión en lote de Solicitudes de Orden de Compra CAPEX hacia SAP ERP condicionada a la aprobación del 100% de expedientes en abrelatas/porcentaje.
* **Criterios de Entrada:** Usuario autenticado con rol de Planificador de Red Fija o Supervisor de Inversiones TDP con Permiso DB `274`/`200`. Selección de Subproyecto (`#cmbSub`), datos del plan (`#nomPlan`, `#cantidadPlan`, `#cmbMes`), selección múltiple de obras huérfanas (`checkListItem`), o identificador de plan (`#cmbPlan`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Configuración, Parametrización y Cuotas de Planes Maestros:** Valida la sesión activa y el permiso RBAC `274`. Consulta cuotas disponibles en `subproyecto_fases_cant_itemplan`; si no existen cupos, notifica `MSG-FIJ-058A`. Verifica que la cantidad planificada no supere las cuotas remanentes; en caso de exceso, bloquea con `MSG-FIJ-058B`. Al editar cupos (`#modalEditPlan`), prohíbe terminantemente la reducción de la cantidad previamente asignada (`MSG-FIJ-058D`).
  - **Eje 2: Asignación y Vinculación Masiva de Itemplans Huérfanos a Plan:** Carga las obras vinculadas al plan en `#data-table`. Abre `#modalAsigItem` invocando obras del mismo subproyecto sin plan (`po.id_plan IS NULL`). Al confirmar la vinculación, verifica que la sumatoria de obras no sobrepase la capacidad planificada; si sobrepasa, interrumpe con `MSG-FIJ-058E`. En caso conforme, actualiza `planobra.id_plan` y registra la auditoría en `log_planificacion_asig`.
  - **Eje 3: Validación Técnica de Abrelatas y Generación en Lote de Solicitud de OC CAPEX en SAP:** Al presionar *"Generar OC"*, valida que el plan alcance su cupo total y evalúa la aprobación técnica en campo. Si existen obras no aprobadas (`cv.estado_aprob = 0`), cancela la operación con `MSG-FIJ-058F`. Si todas están aprobadas, emite la solicitud de orden de compra validando saldo presupuestal en la bolsa PEP (`MSG-FIJ-058G`, `MSG-FIJ-058H`), generando la Solicitud de OC CAPEX en SAP ERP.
* **Resultado y Efecto de Negocio:** Habilitación presupuestal y operativa expedita para el inicio del despliegue físico de fibra vertical en predios aprobados, garantizando la paridad entre las cuotas de inversión anuales y las órdenes emitidas a contratistas.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /getPlanificacionAdmin`, `POST /getDataCuotasPlan`, `POST /insertPlanifica`, `POST /actualizarPlanAsig`, `POST /getObrasPlanificacion`, `POST /getItemplanAllBySubPlan`, `POST /asignarItemPlani` y `POST /generarOcByPlan` en `controllers/cf_planificacion/C_plan_admin.php`, vista `views/vf_planificacion/v_plan_admin.php`, scripts `public/js/js_planificacion/js_plan_admin.js` y modelos `mf_planificacion/m_plan_admin.php`, `mf_certificacion/m_solicitud_oc_capex.php` y `mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema SAP MM / ERP Corporativo:** Recibe la Solicitud de Orden de Compra CAPEX para imputación presupuestal y generación de la OC oficial.
2. **Consola de Edición de Edificios (`/editCV2`):** Permite acceder directamente al detalle técnico del predio mediante el enlace en la grilla (`zmdi-eye`).
3. **Módulo de Adjudicación de Contratistas:** Habilita el inicio de diseño y obras civiles para las EECC asignadas al plan.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Creación Exitosa de Plan dentro de la Cuota Anual (Happy Path)
* **Dado que** un Planificador de Red con Permiso DB `274`/`200` accede a la pestaña `REGISTRO` de la consola de planificación,
* **Cuando** selecciona el Subproyecto `"RUTAS EDIFICIOS CAPEX"` con cuota disponible de `"50"`, ingresa `"PLAN VERTICAL MARZO"`, cantidad `"20"` y mes `"Marzo"`, y pulsa *"Aceptar"*,
* **Entonces** el sistema valida que `20 <= 50`, registra el plan en el maestro de planificaciones y actualiza la tabla `#data-table4` mostrando el nuevo plan listo para asignación.

#### Escenario 2: Asignación Masiva de Obras sin Exceder el Cupo
* **Dado que** el plan `"PLAN VERTICAL MARZO"` tiene una capacidad de `"20"` obras y cuenta actualmente con `"15"` asignadas,
* **Cuando** el usuario pulsa *"Asignar"*, selecciona `"5"` obras huérfanas en el modal `#modalAsigItem` y presiona *"Aceptar"*,
* **Entonces** el sistema valida que `15 + 5 <= 20`, vincula las obras en el plan de obra, registra la trazabilidad de auditoría y refresca la grilla `#data-table`.

#### Escenario 3: Bloqueo de Generación de OC por Obras Pendientes de Abrelatas
* **Dado que** un plan con `"20"` obras completas contiene `"2"` obras cuyo abrelatas no ha sido aprobado (`cv.estado_aprob = 0`),
* **Cuando** el planificador presiona *"Generar OC"*,
* **Entonces** el sistema detecta expedientes pendientes de aprobación técnica, cancela la transacción e informa el mensaje: `"Tiene itemplans que no paso por el abrepuerta o porcentaje."`

#### Escenario 4: Bloqueo por Sesión Expirada
* **Dado que** la sesión del operador ha caducado por inactividad,
* **Cuando** intenta realizar una acción o cambiar de pestaña en la consola,
* **Entonces** el sistema bloquea el procesamiento y notifica: `"Se finalizo la sesion, recargue la pagina."`

---
