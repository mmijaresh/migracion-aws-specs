---
flow_id: "FL-FIJ-RT-EDITSUBPROCV"
name: "Flujo Oficial de Reasignación de EECC y Subproyecto CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 134
permission_parent_id: 233
module_id: 2
route: "/editSubproCV"
legacy_controller: "cf_crecimiento_vertical/C_edit_subproyecto_cv"
legacy_view: "vf_crecimiento_vertical/v_edit_subproyecto_cv"
legacy_model: "mf_crecimiento_vertical/m_bandeja_edit_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-060"
participants:
  - "GESTOR DE OBRA (Gestor de Obra / Redes PEX)"
  - "ADMINISTRADOR (Administrador de Seguridad & SoD)"
  - "JEFE DE OBRA EECC (Contratista / EECC)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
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
  route: "/editSubproCV"
  controller: "{'name': 'C_edit_subproyecto_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_edit_subproyecto_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_edit_subproyecto_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['filtrarTabla', 'index', 'makeHTLMTablaConsulta', 'updateSubProyecto', 'verificaPTRCVByItemplan'], 'post_inputs': ['idEmpresaColab', 'idEmpresaColabCV', 'idEstadoPlan', 'idSubProyecto', 'itemplan'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['ITEMPLAN', 'SUBPROYECTO', 'PROYECTO', 'MDF/NODO', 'ZONAL', 'EECC', '% AVANCE', 'ESTADO', 'ACCIÓN'], 'dynamic_onclick_events': ['openModalDetItemplan'], 'dynamic_data_attributes': ['data-estado', 'data-ideecc', 'data-ideeccv', 'data-idsuproyect', 'data-itemplan', 'data-subproyec']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 23:04:34'}"
  method: "editSubproCV"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_edit_subproyecto_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_edit_subproyecto_cv.php', 'encoding': 'UTF-8', 'modals': ['modalAlertValidacion', 'modalDetItemplan'], 'forms': ['formPlanobra'], 'tables': ['data-table'], 'inputs': ['btnSave', 'inputIDEstado', 'inputItemPlan', 'newSubproyect', 'subproyecAnterior', 'txtItemPlan'], 'ajax_endpoints': ['getItemplanCV', 'updateSubproCV', 'verificaPTRCV'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_edit_subproyecto_cv.md', 'updated_at': '2026-10-19 23:04:35'}]
---

# Flujo Oficial de Reasignación de EECC y Subproyecto CV (`/editSubproCV`)

> **Identificador del Flujo:** `FL-FIJ-RT-EDITSUBPROCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_edit_subproyecto_cv.php`  
> **Permiso ID:** `134` (`Re-asignacion EE.CC. CV`, Padre `233` - `Crecimiento Vertical`, Módulo: `2`) | **Ruta:** `/editSubproCV`  
> **Perfiles Autorizados (SSOT):** `GESTOR DE OBRA`, `ADMINISTRADOR`, `JEFE DE OBRA EECC`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-060`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-037`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y especifica la conmutación bidireccional de modalidad operativa entre **Bucle** e **Integral** y la re-adjudicación de Empresa Colaboradora (EECC) para obras activas del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/editSubproCV`, el Gestor de Obra y el Administrador evalúan expedientes que presentan un avance operativo igual o superior al 50% (`avance >= 50`), verificando que no existan Órdenes de Trabajo / Peticiones de Trabajo (PTR) activas que comprometan fondos ejecutados, conmutando el estado del Itemplan entre **Diseño** (`Parámetro de Catálogo`) y **En Obra** (`Parámetro de Catálogo (En Obra)`), recalculando las estaciones de pre-diseño requeridas en `pre_diseno` y registrando la auditoría delta inmutable en `log_planobra`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra (GESTOR DE OBRA) | Administrador (ADMINISTRADOR) | Jefe de Obra EECC (JEFE DE OBRA EECC) | HubLean Core (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Reasignación** | **A / R** | C | I | **S** (Valida Permiso DB 134, Padre 233, Módulo 2) |
| **2. Búsqueda y Filtrado de Obra** | **A / R** | C | I | **S** (Filtra subproyectos CV elegibles y valida avance físico mayor o igual al 50%) |
| **3. Validación Previa de PTRs** | **A / R** | C | I | **S** (Comprueba ausencia de peticiones de trabajo activas en la obra) |
| **4. Conmutación de Subproyecto y Reasignación** | **A / R** | C | I | **S** (Actualiza modalidad, contratista responsable, estado y pre-diseño) |
| **5. Registro de Auditoría y Trazabilidad Delta** | I | **A** | I | **S** (Inserta log en `log_planobra` con valores anteriores y nuevos) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer sesión activa y contar con el **Permiso DB ID: 134** (`Re-asignacion EE.CC. CV`), dependiente de Crecimiento Vertical (**Nodo Padre DB: 233**), dentro del Módulo Paquetizado (`2`). Perfiles autorizados: `GESTOR DE OBRA`, `ADMINISTRADOR`, `JEFE DE OBRA EECC`.
2. El Itemplan consultado debe pertenecer al proyecto Cableado de Edificios (Proyecto ID: 21) y estar adscrito a uno de los 8 subproyectos parametrizados de Crecimiento Vertical:
   - **Subproyectos Bucle:** `96` (Crecimiento Vertical Residencial - Bucle), `99` (Crecimiento Vertical Negocio 1 - Bucle), `395` (Crecimiento Vertical Negocio 2 - Bucle), `464` (Crecimiento Vertical Residencial Overlay - Bucle).
   - **Subproyectos Integrales:** `97` (Crecimiento Vertical Residencial - Integral), `98` (Crecimiento Vertical Negocio 1 - Integral), `396` (Crecimiento Vertical Negocio 2 - Integral), `463` (Crecimiento Vertical Residencial Overlay - Integral).
3. El Itemplan no debe encontrarse en estados terminales o cancelados (`idEstadoPlan NOT IN (4, 5, 6, 8, 9)`: Terminado, Cerrado, Cancelado, Pre Registro, Pre Liquidado).
4. El porcentaje de avance físico reportado en `planobra_detalle_cv.avance` debe ser mayor o igual al **50%** para habilitar el control de edición en la grilla.
5. Para autorizar la conmutación de subproyecto, el Itemplan debe contar con cero PTRs registradas en `detalleplan` (`conteo == 0`). De existir PTRs, el sistema bloquea la operación hasta su desvinculación o liquidación total.

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Matriz de Conmutación de Subproyectos CV
| Subproyecto Origen | Modalidad Origen | Subproyecto Destino | Modalidad Destino | EECC Asignada Resultante | Estado Plan Resultante |
|:---|:---:|:---|:---:|:---|:---:|
| **96** (CV Residencial - Bucle) | Bucle | **97** (CV Residencial - Integral) | Integral | `idEmpresaColabCV` (Contrata CV) | **En Obra [3]** |
| **97** (CV Residencial - Integral) | Integral | **96** (CV Residencial - Bucle) | Bucle | `idEmpresaColab` (Contrata Natural) | **Diseño [2]** |
| **99** (CV Negocio 1 - Bucle) | Bucle | **98** (CV Negocio 1 - Integral) | Integral | `idEmpresaColabCV` (Contrata CV) | **En Obra [3]** |
| **98** (CV Negocio 1 - Integral) | Integral | **99** (CV Negocio 1 - Bucle) | Bucle | `idEmpresaColab` (Contrata Natural) | **Diseño [2]** |
| **395** (CV Negocio 2 - Bucle) | Bucle | **396** (CV Negocio 2 - Integral) | Integral | `idEmpresaColabCV` (Contrata CV) | **En Obra [3]** |
| **396** (CV Negocio 2 - Integral) | Integral | **395** (CV Negocio 2 - Bucle) | Bucle | `idEmpresaColab` (Contrata Natural) | **Diseño [2]** |
| **464** (CV Res. Overlay - Bucle) | Bucle | **463** (CV Res. Overlay - Integral) | Integral | `idEmpresaColabCV` (Contrata CV) | **En Obra [3]** |
| **463** (CV Res. Overlay - Integral) | Integral | **464** (CV Res. Overlay - Bucle) | Bucle | `idEmpresaColab` (Contrata Natural) | **Diseño [2]** |

#### Catálogo de Estados Operativos del Plan
| ID Estado Plan | Denominación del Estado | Rol en la Conmutación de Subproyecto |
|:---:|---|---|
| **2** | **Diseño** | Estado asignado automáticamente cuando la obra conmuta de Integral a Bucle, requiriendo validación de pre-diseño. |
| **3** | **En Obra** | Estado asignado automáticamente cuando la obra conmuta de Bucle a Integral, habilitando la ejecución directa de campo. |
| **10** | **Trunco** | Estado de excepción; si una obra en Bucle se encuentra en Trunco [10], el botón de edición se deshabilita preventivamente. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Filtrado de Obra por Itemplan
1. **Acceso Inicial:** El gestor ingresa a la consola de reasignación. El sistema valida los permisos RBAC e inicializa la vista correspondiente.
2. **Ingreso de Criterio de Búsqueda:** El operador digita el código de Itemplan en el control `#txtItemPlan` y presiona el botón *"Buscar"*.
3. **Consulta de Datos de Obra:**
   - El servidor recupera la información de central, zonal, subproyecto, contratista natural (`idEmpresaColab`), contratista de crecimiento vertical (`idEmpresaColabCV`), estado del plan y porcentaje de avance físico.
4. **Evaluación de Reglas de Despliegue en Grilla:**
   - La columna de acción evalúa si `avance >= 50`.
   - Si el subproyecto es Bucle y el estado es diferente de Trunco (`idEstadoPlan != 10`), renderiza el icono de edición (`openModalDetItemplan`).
   - Si el subproyecto es Integral y el estado es En Obra (`idEstadoPlan == 3`), renderiza el icono de edición (`openModalDetItemplan`).
   - En cualquier otro escenario, la columna de acción permanece vacía impidiendo alteraciones no reglamentadas.

### 3.2 Validación Previa de PTRs y Apertura del Modal de Conmutación
1. **Disparo de Edición:** El operador hace clic en el icono de edición de la fila correspondiente.
2. **Validación Preventiva de Órdenes de Trabajo:**
   - Se evalúa si el código de obra cuenta con peticiones de trabajo (PTR) activas en el detalle del plan.
   - **Caso de Bloqueo:** Si existen PTRs activas (`conteo > 0`), el sistema bloquea la operación informando: `¿IP cuenta con PTR, debe liberar el itemplan de todas sus PTR para poder cambiar de subproyecto!!`.
   - **Caso Favorable:** Si la obra no registra PTRs activas (`conteo == 0`), confirma la liberación financiera, determina la modalidad alterna (Bucle o Integral) y abre la ventana modal `#modalDetItemplan`.

### 3.3 Confirmación Transaccional del Cambio
1. **Confirmación en Modal:** El operador revisa la nueva modalidad sugerida y la contrata que asumirá la responsabilidad y presiona el botón `#btnSave`.
2. **Conmutación Transaccional y Consolidación:**
   - **Paso 1:** Resuelve el nuevo subproyecto, la nueva contrata responsable y el nuevo estado operativo según la Matriz de Conmutación.
   - **Paso 2:** Actualiza el plan de obras (`planobra`) con el nuevo subproyecto, empresa colaboradora y estado del plan.
   - **Paso 3:** Actualiza los atributos de detalle en `planobra_detalle_cv`.
   - **Paso 4 (Ajuste de Pre-diseño según Modalidad Destino):**
     - *Si pasa de Integral a Bucle:* Evalúa si existen estaciones de pre-diseño registradas. Si no existen registros, genera e inserta pre-diseño para las estaciones Coaxial y FO con SLA de 7 días. Si ya existían, actualiza la fecha de adjudicación o completa la estación faltante.
     - *Si pasa de Bucle a Integral:* Purga las tareas de pre-diseño coaxial no aplicables a obras integrales.
   - **Paso 5:** Registra la traza inmutable en la bitácora histórica `log_planobra` asociando los parámetros del nuevo subproyecto.
   - **Paso 6:** Consolida definitivamente los cambios en base de datos y retorna la grilla actualizada.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Acceso y Consulta de Obra (/editSubproCV)"]
        A["🟢 Inicio: Acceso a Reasignación de EECC y Subproyecto"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Ingresar Código Itemplan en Campo de Búsqueda (#txtItemPlan)"]
        C --> D["Consultar Atributos de Obra y Avance Físico"]
        D --> E{"❓ ¿Cumple Criterios de Edición?<br>(Avance >= 50% y Estado Válido)"}
        E -- "NO Cumple" --> F["Renderizar Grilla sin Opción de Edición"]
        E -- "SÍ Cumple" --> G["Habilitar Control de Edición en Grilla (#data-table)"]
    end

    subgraph SUB_VALIDACION["Fase 2: Control Preventivo de PTRs"]
        G --> H["Clic en Icono Editar Fila de Obra"]
        H --> I["Verificar Peticiones de Trabajo Activas (PTR) en la Obra"]
        I --> J{"❓ ¿Obra cuenta con PTRs activas?"}
        J -- "SÍ, Hay PTRs" --> K["🔴 Bloqueo Operativo: Rechazar Cambio (MSG-FIJ-060A)"]
        J -- "NO, Sin PTRs" --> L["Desplegar Ventana Modal #modalDetItemplan con Nueva Modalidad y EECC"]
    end

    subgraph SUB_TRANSACCION["Fase 3: Conmutación Transaccional y Auditoría"]
        L --> M["Clic en Botón Guardar Cambios (#btnSave)"]
        M --> N["Iniciar Persistencia de Conmutación de Modalidad"]
        N --> O["Conmutar Modalidad: Bucle a Integral o Integral a Bucle"]
        O --> P["Actualizar Subproyecto, Contratista y Estado en planobra"]
        P --> Q{"❓ ¿Modalidad Destino Seleccionada?"}
        Q -- "Pasa a Bucle" --> R["Crear o Actualizar Pre-diseño (Coaxial y FO con SLA 7 días)"]
        Q -- "Pasa a Integral" --> S["Purgar Pre-diseño Coaxial no Aplicable"]
        R --> T["Insertar Traza Histórica en Bitácora de Auditoría"]
        S --> T
        T --> U["Consolidar Cambios en Base de Datos y Refrescar Grilla"]
    end

    F --> V["🔴 Fin del Proceso"]
    K --> V
    U --> V
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra (GESTOR DE OBRA)
    participant UI as Consola Web (/editSubproCV)
    participant Ctr as Controlador de Reasignación CV
    participant ModCV as Gestor de Datos y Edición CV
    participant DB as Base de Datos

    Gestor->>UI: 1. Ingresa a la consola de reasignación
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr->>Ctr: 3. Valida permisos RBAC y sesión activa
    Ctr-->>UI: 4. Carga vista interactiva de gestión de subproyecto
    Gestor->>UI: 5. Ingresa Itemplan y pulsa "Buscar"
    UI->>Ctr: 6. Solicitar información de la obra
    Ctr->>ModCV: 7. Consultar datos de obra, contratistas y avance físico
    ModCV->>DB: 8. Recuperar obra, central, subproyecto y avance
    DB-->>ModCV: 9. Retorna datos de la obra
    Ctr-->>UI: 10. Renderiza grilla evaluando avance mayor o igual a 50%

    Gestor->>UI: 11. Clic en icono de edición de obra
    UI->>Ctr: 12. Solicitar verificación de PTRs activas
    Ctr->>ModCV: 13. Consultar peticiones de trabajo en detalle de plan
    ModCV->>DB: 14. Contabilizar PTRs vinculadas a la obra
    DB-->>ModCV: 15. Retorna cantidad de PTRs
    alt Obra cuenta con PTRs activas
        Ctr-->>UI: 16. Retorna error: Obra cuenta con PTRs activas
        UI-->>Gestor: 17. Muestra alerta bloqueante en pantalla
    else Obra liberada sin PTRs
        Ctr-->>UI: 18. Confirma liberación y entrega parámetros de conmutación
        UI-->>Gestor: 19. Abre ventana modal con nueva modalidad y contrata
    end

    Gestor->>UI: 20. Confirma cambio y pulsa "Guardar Cambios"
    UI->>Ctr: 21. Transmitir conmutación de subproyecto y contratista
    Ctr->>DB: 22. Iniciar persistencia atómica de cambios
    Ctr->>ModCV: 23. Actualizar subproyecto, contrata y estado de plan
    alt Pasa a Bucle
        Ctr->>ModCV: 24. Generar tareas de pre-diseño para estaciones Coaxial y FO
    else Pasa a Integral
        Ctr->>ModCV: 25. Purgar pre-diseño coaxial no aplicable
    end
    Ctr->>ModCV: 26. Registrar auditoría delta en bitácora de obra
    Ctr->>DB: 27. Consolidar cambios de forma definitiva en base de datos
    Ctr->>ModCV: 28. Consultar datos actualizados de la obra
    Ctr-->>UI: 29. Retorna datos actualizados y confirmación de éxito
    UI-->>Gestor: 30. Despliega confirmación y refresca la tabla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Criterio Itemplan** | `#txtItemPlan` | Input Text | Formato Itemplan (13 caracteres) | Campo para búsqueda de la obra a reasignar. |
| **Botón Buscar** | `button[onclick='filtrarTabla()']` | Botón Acción | Evento de búsqueda | Ejecuta la búsqueda de la obra y evalúa su avance físico para habilitar la edición. |
| **Grilla de Consulta** | `#data-table` | DataTables | Dataset de obra consultada | Muestra 9 columnas con atributos de la obra y acción condicionada. |
| **Icono Editar Grilla** | `a[onclick='openModalDetItemplan(this)']` | Botón Dinámico | Atributos `data-*` | Visible solo si `avance >= 50%` y estado operativo permitido. |
| **Modal Detalle Obra** | `#modalDetItemplan` | Modal Dialog | Bootstrap Modal | Despliega el resumen de conmutación de subproyecto y EECC. |
| **Modal Alerta Validación** | `#modalAlertValidacion` | Modal Dialog | Bootstrap Modal | Ventana emergente para advertencias de reglas y bloqueos. |
| **Subproyecto Anterior** | `#subproyecAnterior` | Input Readonly | Catálogo Subproyectos | Muestra la modalidad actual de la obra. |
| **Nuevo Subproyecto** | `#newSubproyect` | Input Readonly | Matriz de Conmutación | Muestra la modalidad y subproyecto destino calculado. |
| **Botón Guardar Cambios** | `#btnSave` | Botón Submit | Formulario `#formPlanobra` | Aplica la conmutación de modalidad y contratista consolidando los cambios en base de datos. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión ha expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `Acceso no autorizado` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a `/login` |
| **Parámetros no seleccionados** | `MSG-FIJ-060B` | `Identificador de obra ausente` | Validación de Entrada / UI | Excepción en servidor | Hubo un error al seleccionar el itemplan!! |
| **Obra con PTRs activas** | `MSG-FIJ-060A` | `Compromiso financiero pendiente` | Control de Compromiso Financiero | Bloqueo de cambio | ¿IP cuenta con PTR, debe liberar el itemplan de todas sus PTR para poder cambiar de subproyecto!! |
| **Avance menor al umbral (50%)** | `MSG-FIJ-060C` | `Avance insuficiente` | Regla Operativa de Negocio | Ocultamiento de acción | No se habilita la opción de edición en la grilla |
| **Obra Bucle en Trunco** | `MSG-FIJ-060D` | `Estado terminal restrictivo` | Ciclo de Vida del Plan | Bloqueo de acción | No se habilita la edición para obras en estado Trunco |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** La conmutación de subproyecto respeta la máquina de estados oficial, conmutando la obra a **En Obra [3]** cuando pasa a modalidad Integral, o a **Diseño [2]** cuando pasa a modalidad Bucle.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda operación de consulta o actualización exige la validación de la sesión activa y la posesión del Permiso DB `134` (Padre `233`, Módulo `2`).
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica a obras del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)** adscritas a subproyectos paquetizados.
* **`RN-FIJ-010` (Hitos Secuenciales Obligatorios de Planta Externa):** Si una obra conmuta a Bucle, el sistema inyecta automáticamente los registros de pre-diseño en las estaciones Coaxial (`2`) y FO (`5`) con SLA de 7 días, garantizando que transite los hitos mandatorios de diseño.
* **`RN-FIJ-037` (Asignación, Restricción y Flexibilidad de Empresa Colaboradora):** La conmutación reasigna determinísticamente la Empresa Colaboradora entre la contrata natural de la central (`idEmpresaColab`) para modalidad Bucle y la contrata especializada de Crecimiento Vertical (`idEmpresaColabCV`) para modalidad Integral.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta de Elegibilidad, Control de PTRs y Conmutación Transaccional de Subproyecto CV [HU-FIJ-060]
* **Propósito Operativo:** Proveer una consola centralizada de gestión para evaluar y conmutar la modalidad operativa de obras de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21) entre esquemas Bucle e Integral, garantizando el control de avance físico ($\ge 50\%$), la verificación preventiva de no afectación de PTRs activas, la reasignación automática de contrata responsable y el recálculo dinámico de pre-diseño técnico con auditoría delta inmutable.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obra o Administrador con Permiso DB `134` (`GESTOR DE OBRA`, `ADMINISTRADOR`, `JEFE DE OBRA EECC`). Código de Itemplan (13 caracteres alfanuméricos) en `#txtItemPlan`. Confirmación de cambio en modal `#modalDetItemplan`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Evaluación Condicionada de Elegibilidad:** Valida la sesión activa y el permiso RBAC `134`. Realiza búsqueda del Itemplan restringiendo a los 8 subproyectos CV elegibles (`96, 97, 98, 99, 395, 396, 463, 464`) y descartando estados terminales (`4, 5, 6, 8, 9`). Evalúa el porcentaje de avance físico en `planobra_detalle_cv`: si `avance >= 50%` y el estado operativo lo permite (en Bucle si `idEstadoPlan != 10`; en Integral si `idEstadoPlan == 3`), renderiza el control de edición (`openModalDetItemplan`) con atributos `data-*` en `#data-table`. En cualquier otro caso, oculta la acción.
  - **Eje 2: Validación Preventiva de PTRs y Verificación de Compromiso Financiero:** Al presionar el botón de edición, consulta peticiones de trabajo activas en `detalleplan`. Si existen PTRs activas (`conteo > 0`), cancela la operación y dispara excepción bloqueante (`¿IP cuenta con PTR, debe liberar el itemplan de todas sus PTR para poder cambiar de subproyecto!!`). Si no existen PTRs activas (`conteo == 0`), resuelve la modalidad alterna y despliega el modal `#modalDetItemplan`.
  - **Eje 3: Conmutación Transaccional Atómica, Ajuste de Pre-diseño y Trazabilidad Delta:** Conmuta el subproyecto según la Matriz de Conmutación oficial: de Bucle a Integral asigna `idEmpresaColabCV` y estado **En Obra [3]**; de Integral a Bucle asigna `idEmpresaColab` y estado **Diseño [2]**. Actualiza `planobra` y `planobra_detalle_cv`. Gestiona la tabla `pre_diseno`: al pasar a Bucle, evalúa si existen estaciones registradas; si no existen, inserta registros para Coaxial (2) y FO (5) con SLA de 7 días; si faltaba una estación, la inserta; al pasar a Integral, purga la estación coaxial. Registra la traza inmutable en `log_planobra`. Consolida la transacción y refresca la grilla `#data-table`.
* **Resultado y Efecto de Negocio:** Flexibilidad operativa para corregir la modalidad de ejecución de predios verticales sin riesgo de doble facturación ni compromisos financieros cruzados, manteniendo alineadas las contratas y los requerimientos de ingeniería.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `filtrarTabla()`, `makeHTLMTablaConsulta()`, `verificaPTRCVByItemplan()` y `updateSubProyecto()` en `controllers/cf_crecimiento_vertical/C_edit_subproyecto_cv.php`, vista `views/vf_crecimiento_vertical/v_edit_subproyecto_cv.php` y modelo `mf_crecimiento_vertical/m_bandeja_edit_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola Detalle de Obra (`/detalleObra`):** Refleja de inmediato el nuevo subproyecto y la contrata responsable, habilitando las opciones correspondientes a su modalidad.
2. **Bandeja Pre-diseño / Diseño (`/preAprobdi`):** Si la obra conmutó a Bucle, se activan las tareas de diseño para las estaciones adjudicadas.
3. **Gestión de Órdenes de Compra (SAP ERP / HubLean):** La reasignación de contrata condiciona el destino de las futuras solicitudes de OC de Mano de Obra y Materiales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Conmutación Exitosa de Obra Bucle a Modalidad Integral (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `134` busca el Itemplan `"20-01102000001"` con subproyecto `"96"` (CV Residencial - Bucle) y avance del `"65%"`,
* **Cuando** hace clic en el icono de edición, el sistema valida que no posee PTRs en `detalleplan` y el gestor confirma el cambio en el modal,
* **Entonces** el sistema conmuta el subproyecto a `"97"` (CV Residencial - Integral), reasigna la contrata a la EECC especializada de CV, actualiza el estado a **En Obra [3]**, purga el pre-diseño coaxial y registra la traza en la bitácora histórica, refrescando la grilla con éxito.

#### Escenario 2: Conmutación Exitosa de Obra Integral a Modalidad Bucle
* **Dado que** una obra con subproyecto `"97"` (CV Residencial - Integral) en estado **En Obra [3]** y avance del `"55%"` requiere pasar a Bucle,
* **Cuando** el gestor confirma la conmutación tras verificar ausencia de PTRs,
* **Entonces** el sistema actualiza el subproyecto a `"96"`, reasigna la contrata natural (`idEmpresaColab`), actualiza el estado a **Diseño [2]**, genera los registros de pre-diseño para estaciones Coaxial y FO con SLA de 7 días y emite la confirmación visual.

#### Escenario 3: Bloqueo de Conmutación por Existencia de PTRs Activas
* **Dado que** una obra cuenta con `"2"` PTRs registradas en `detalleplan`,
* **Cuando** el operador intenta iniciar el cambio de subproyecto haciendo clic en el icono de edición,
* **Entonces** el sistema detecta peticiones de trabajo activas, cancela la apertura del modal y emite el mensaje de bloqueo: `"¿IP cuenta con PTR, debe liberar el itemplan de todas sus PTR para poder cambiar de subproyecto!!"`.

#### Escenario 4: Inhabilitación de Edición por Avance Inferior al 50%
* **Dado que** una obra de Crecimiento Vertical registra un avance físico del `"35%"`,
* **Cuando** el gestor visualiza los resultados de búsqueda en la grilla `#data-table`,
* **Entonces** el sistema omite el renderizado del enlace/icono de edición en la columna de acción, imposibilitando la conmutación hasta que se alcance el hito del 50%.

---
