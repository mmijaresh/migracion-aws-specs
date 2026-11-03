---
flow_id: "FL-FIJ-RT-GETMANTENIMIENTOMOTIVOSIOM"
name: "Consola de Mantenimiento de Motivos de Quiebre y Rechazo SIOM"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Mantenimiento y Configuracion de Red Fija"
  priority: "Medium"
  labels: ["fija", "mantenimiento", "siom", "quiebres"]
  child_stories:
    - "HU-FIJ-MANT-SIOM-01"
    - "HU-FIJ-MANT-SIOM-02"
    - "HU-FIJ-MANT-SIOM-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getMantenimientoMotivoSiom"
  permission_db_id: 225
  controller: "controllers/cf_mantenimiento/c_mantenimiento_motivo_siom.php"
  method: "index"
  tables_read:
    - "motivo_observacion_validacion"
    - "tipo_motivo_siom"
  tables_write:
    - "motivo_observacion_validacion"
  views:
    - "vf_mantenimiento/v_mantenimiento_motivo_siom"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Motivos SIOM (`getMantenimientoMotivoSiom`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETMANTENIMIENTOMOTIVOSIOM`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Ruta HTTP Oficial:** `getMantenimientoMotivoSiom`  
> **Controlador Backend:** `controllers/cf_mantenimiento/c_mantenimiento_motivo_siom.php`  
> **Vista de Interfaz:** `views/vf_mantenimiento/v_mantenimiento_motivo_siom.php`  
> **Permiso DB:** `225` (`Mantenimiento Motivo Siom`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-MANT-SIOM-01`, `HU-FIJ-MANT-SIOM-02`, `HU-FIJ-MANT-SIOM-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El flujo **Mantenimiento de Motivos SIOM** (`getMantenimientoMotivoSiom`) administra el catálogo maestro de motivos de observación, quiebre operativo y rechazo de validación vinculados a las órdenes de trabajo e intervenciones en planta externa reportadas ante la plataforma SIOM.

Esta consola provee la gestión centralizada para el alta de nuevas causales de observación, la categorización de los motivos por tipo operativo y la actualización o inactivación controlada de motivos existentes, asegurando la consistencia de las justificaciones en los ciclos de diseño, licencias y ejecución de obra.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `225` y carga del catálogo de motivos de observación y validación SIOM.
- **Fin del Flujo:** Inserción o actualización confirmada del motivo SIOM en el catálogo con actualización en pantalla de la grilla de consulta.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor SIOM / Administrador [ADMINISTRADOR] | Gestor de Quiebres [GESTOR QUIEBRES] | Jefatura de Obra EECC [EECC] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Exploración de Motivos SIOM** | **A / R** | **C** | **I** | **S** (Valida Sesión y Carga Grilla) |
| **2. Registro de Nuevo Motivo de Observación** | **A / R** | **C** | **I** | **R** (Valida Parámetros y Persiste) |
| **3. Modificación de Descripción, Tipo y Estado** | **A / R** | **C** | **I** | **R** (Actualiza Catálogo y Parámetros) |
| **4. Consulta de Detalle para Edición** | **A / R** | **C** | **I** | **S** (Recupera Parámetros) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 225` (`Mantenimiento Motivo Siom`).
- **Permiso Agrupador Padre:** `ID: 241` (`Nuevo Modelo`).
- **Módulo Funcional:** `ID: 4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `ADMINISTRADOR` / `VALI_PQT`: Control total de catalogación, creación y edición de motivos.
  - `GESTOR DE QUIEBRES`: Consulta y auditoría de causales aplicables a suspensiones.
  - `JEFE DE OBRA EECC`: Consulta de causales de observación autorizadas.

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `getMantenimientoMotivoSiom`, deben cumplirse obligatoriamente las siguientes precondiciones:

1. **Autenticación y Permiso RBAC:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `225` en el módulo de Mantenimiento (`ID_MODULO: 4`).
2. **Catálogo de Tipos de Motivo SIOM:** Los motivos se categorizan mediante el catálogo de tipos (`tipo_motivo_siom`), permitiendo asociar causales a diferentes fases operativas (Liquidación, Quiebre, Validación Técnica).
3. **Catálogo de Estados Operativos:** Cada motivo se gobierna bajo dos estados operativos binarios:
   - `ACTIVO` (Valor `1`): Habilitado para su selección en liquidaciones y quiebres.
   - `DESACTIVADO` (Valor `0`): Deshabilitado lógicamente para nuevas asignaciones, conservando trazabilidad histórica.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo opera bajo una consola única centralizada estructurada en tres fases operativas principales:

### 3.1 Consulta de Catálogo de Motivos SIOM
1. El usuario autenticado ingresa a la consola mediante la ruta `getMantenimientoMotivoSiom`.
2. El sistema valida el Permiso DB `225`. De ser conforme, consulta la nómina consolidada de motivos de observación y tipos asociados y renderiza la tabla interactiva `#data-table`.
3. Cada fila presenta la opción de edición, la denominación del motivo, el tipo o clasificación asignada, el estado operativo (`ACTIVO` o `DESACTIVADO`) y la fecha de registro.

### 3.2 Registro de Nuevo Motivo de Observación SIOM
1. El usuario acciona el botón de registro de nuevo motivo en la consola.
2. El sistema despliega la ventana modal de alta `#modalIngresar`.
3. El operador ingresa la denominación descriptiva en `#motivo` y selecciona uno o más tipos de clasificación en `#cmbTipo`.
4. Al accionar el botón de confirmación, el sistema valida que la descripción y el tipo estén presentes.
5. Al superar las validaciones, se persiste el registro en el catálogo asignando estado activo y fecha de registro actual, se cierra la modal y se refresca automáticamente la grilla `#data-table`.

### 3.3 Modificación y Actualización de Estado de Motivo SIOM
1. El usuario hace clic sobre el icono de edición en la fila correspondiente de la grilla de motivos.
2. El sistema recupera los parámetros actuales del registro mediante el identificador del motivo y puebla el formulario en la ventana modal `#modalEditar`.
3. El operador actualiza la descripción en `#motivo`, los tipos asignados en `#cmbTipoEdit` o el estado en `#cmbStatusEdit`.
4. Al accionar el botón de actualización, el sistema valida los parámetros, actualiza el registro en base de datos y refresca la grilla visible.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta de Motivos SIOM"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Motivo SIOM"]) --> act_verificar_permiso["🔐 Validar Permiso DB 225 y Sesión Activa"]
        act_verificar_permiso --> gw_perm{"❓ ¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["🔴 Bloqueo: Denegar Acceso y Redirigir a Login"]
        gw_perm -->|Sí| act_load_grid["📊 Recuperar y Desplegar Grilla de Motivos SIOM (#data-table)"]
        act_load_grid --> act_user_choice{"❓ ¿Acción Seleccionada por el Usuario?"}
    end

    subgraph sub_alta ["2. Modalidad de Alta de Motivo SIOM"]
        act_user_choice -->|Registrar Nuevo Motivo| act_open_reg["📝 Desplegar Formulario de Alta (#modalIngresar)"]
        act_open_reg --> act_input_reg["⌨️ Ingresar Denominación (#motivo) y Seleccionar Tipo (#cmbTipo)"]
        act_input_reg --> act_btn_reg["🖱️ Confirmar Guardado de Motivo"]
        act_btn_reg --> gw_val_reg{"❓ ¿Parámetros Obligatorios Completos?"}
        gw_val_reg -->|Incompletos| act_err_reg["🔔 Notificar Parámetros Faltantes"]
        gw_val_reg -->|Conforme| act_save_new["💾 Insertar Registro en Catálogo y Actualizar Grilla"]
    end

    subgraph sub_edicion ["3. Modalidad de Edición y Actualización"]
        act_user_choice -->|Editar Motivo Existente| act_click_edit["🖱️ Seleccionar Fila para Modificar"]
        act_click_edit --> act_get_det["📋 Cargar Datos Actuales en Formulario (#modalEditar)"]
        act_get_det --> act_input_edit["✏️ Modificar Denominación (#motivo), Tipo (#cmbTipoEdit) o Estado (#cmbStatusEdit)"]
        act_input_edit --> act_btn_edit["🖱️ Confirmar Actualización de Motivo"]
        act_btn_edit --> gw_val_edit{"❓ ¿Parámetros Obligatorios Completos?"}
        gw_val_edit -->|Incompletos| act_err_edit["🔔 Notificar Parámetros Faltantes"]
        gw_val_edit -->|Conforme| act_save_upd["💾 Actualizar Catálogo y Parámetros Operativos"]
    end

    subgraph sub_cierre ["4. Cierre y Actualización de Vista"]
        act_save_new --> act_refresh["🔄 Actualizar Grilla y Notificar Operación Conforme"]
        act_save_upd --> act_refresh
        act_err_reg --> act_open_reg
        act_err_edit --> act_get_det
        act_refresh --> st_end(["🔴 Fin: Operación Finalizada Conforme"])
        st_denied --> st_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Gestor SIOM / Administrador
    participant UI as Consola Web (v_mantenimiento_motivo_siom)
    participant Core as Núcleo HubLean
    participant Repo as Repositorio de Datos (motivo_observacion_validacion)

    Admin->>UI: 1. Accede a getMantenimientoMotivoSiom
    UI->>Core: 2. Solicita inicialización de consola con credenciales
    Core->>Core: 3. Evalúa Permiso DB 225 en módulo de Mantenimiento
    Core->>Repo: 4. Consulta nómina de motivos de observación y validación
    Repo-->>Core: 5. Retorna listado de motivos activos y desactivados con tipos
    Core-->>UI: 6. Renderiza consola y tabla interactiva (#data-table)

    alt Caso A: Alta de Nuevo Motivo SIOM
        Admin->>UI: 7a. Pulsa botón de nuevo motivo
        UI-->>Admin: 8a. Despliega modal de registro (#modalIngresar)
        Admin->>UI: 9a. Ingresa nombre (#motivo), selecciona tipo (#cmbTipo) y confirma
        UI->>Core: 10a. Envía solicitud de registro con datos capturados (registrarMotivo)
        Core->>Core: 11a. Valida sesión activa y obligatoriedad de campos
        Core->>Repo: 12a. Inserta nuevo registro en catálogo con estado activo
        Repo-->>Core: 13a. Confirma persistencia exitosa
        Core-->>UI: 14a. Notifica confirmación y suministra grilla actualizada
        UI-->>Admin: 15a. Cierra modal y refresca tabla interactiva
    else Caso B: Modificación de Motivo SIOM Existente
        Admin->>UI: 7b. Selecciona icono de edición en la grilla
        UI->>Core: 8b. Solicita parámetros actuales del motivo (getEditMotivoSiom)
        Core->>Repo: 9b. Recupera detalle por identificador de motivo
        Repo-->>Core: 10b. Retorna descripción, tipos y estado actual
        Core-->>UI: 11b. Despliega formulario de edición (#modalEditar) con datos cargados
        Admin->>UI: 12b. Modifica parámetros (#motivo, #cmbTipoEdit, #cmbStatusEdit) y confirma
        UI->>Core: 13b. Envía solicitud de actualización (actualizarMotivoSiom)
        Core->>Repo: 14b. Actualiza catálogo con nuevos valores y fecha de modificación
        Repo-->>Core: 15b. Confirma actualización exitosa
        Core-->>UI: 16b. Notifica confirmación y suministra grilla actualizada
        UI-->>Admin: 17b. Cierra modal y actualiza fila en tabla interactiva
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Tabla Principal de Motivos SIOM (`#data-table`)

| Columna | Etiqueta UI | Tipo de Dato | Origen y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Acción** | `ACCIÓN` | Control Icono | Disparador para abrir formulario de edición `#modalEditar`. |
| **Motivo** | `MOTIVO` | Texto | Descripción oficial del motivo de observación o quiebre SIOM. |
| **Tipo** | `TIPO` | Texto | Denominación del tipo o clasificación asociada al motivo. |
| **Estado** | `ESTADO` | Texto | Condición de vigencia operativa: `ACTIVO` o `DESACTIVADO`. |
| **Fecha Registro** | `FECHA REGISTRO` | Fecha / Hora | Marca temporal en la que se dio de alta el motivo. |

### 5.2 Formularios, Controles y Ventanas Modales

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Modal Alta Motivo** | `#modalIngresar` | Ventana Modal | Contenedor del formulario de registro de nuevo motivo SIOM. |
| **Modal Edición Motivo** | `#modalEditar` | Ventana Modal | Contenedor del formulario de modificación de motivo SIOM. |
| **Input Descripción Registro** | `#motivo` | Campo Texto | Captura el texto descriptivo del nuevo motivo SIOM. |
| **Selector Tipo Registro** | `#cmbTipo` | Dropdown Múltiple | Selección obligatoria de uno o más tipos de clasificación. |
| **Selector Tipo Edición** | `#cmbTipoEdit` | Dropdown Múltiple | Permite reasignar los tipos asociados al motivo editado. |
| **Selector Estado Edición** | `#cmbStatusEdit` | Dropdown Select | Selección de estado de vigencia: `1` (ACTIVO) o `0` (DESACTIVADO). |
| **Botón Confirmar Registro** | `onclick='registrarMotivo()'` | Botón Primario | Dispara la validación y persistencia del nuevo motivo. |
| **Botón Confirmar Edición** | `onclick='actualizarMotivoSiom()'` | Botón Primario | Dispara la validación y actualización del motivo existente. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o expirada al intentar transaccionar | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Bloqueo de operación y redirección al inicio de sesión | "La sesión expiró, recargue la página." |
| Intento de acceso sin Permiso DB 225 asignado | `MSG-FIJ-002` | `ERR_UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Denegación de acceso y redirección a módulo principal | "No cuenta con los permisos necesarios para acceder a este módulo." |
| Parámetros requeridos incompletos al registrar motivo | `MSG-FIJ-003` | `ERR_EMPTY_FIELDS_REG` | Validación Funcional | Notificación preventiva impidiendo el envío de datos incompletos | "Debe completar la descripción y seleccionar al menos un tipo de motivo." |
| Parámetros requeridos incompletos al actualizar motivo | `MSG-FIJ-004` | `ERR_EMPTY_FIELDS_UPD` | Validación Funcional | Notificación preventiva impidiendo la actualización de datos vacíos | "Debe ingresar una descripción válida y seleccionar el estado operativo." |
| Inconsistencia o error técnico al recuperar datos del motivo | `MSG-FIJ-005` | `ERR_FETCH_MOTIVO_DETAIL` | Gestión de Datos | Notificación de error manteniendo la grilla interactiva activa | "Hubo un error al recuperar los datos del motivo seleccionado." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso al mantenimiento de motivos SIOM requiere autenticación activa y asignación del Permiso DB `225` bajo el módulo de Mantenimiento (`ID_MODULO: 4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda creación o modificación de un motivo SIOM debe registrar usuario responsable y marca temporal de auditoría.
- **RN-FIJ-001 (Homologación de Causales SIOM):** Todo reporte de observación o quiebre operativo en el flujo de obras de Red Fija debe asociarse a una causal homologada en estado `ACTIVO`.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración de Motivos SIOM [HU-FIJ-MANT-SIOM-01]
* **Propósito Operativo:** Proveer la consola de visualización interactiva del catálogo maestro de motivos de observación y validación SIOM en Red Fija, facilitando la auditoría de causales y vigencia.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `225` en el módulo de Mantenimiento.
* **Lógica de Decisión y Reglas de Negocio:** Consulta el catálogo de motivos y sus tipos asociados, evalúa la condición de vigencia (`ACTIVO` / `DESACTIVADO`) y renderiza la tabla interactiva `#data-table` con ordenamiento por descripción y fecha.
* **Resultado y Efecto de Negocio:** Despliegue de la nómina completa de motivos de observación con su estado operativo y acceso a modificación.
* 📌 *Traza Legacy de Verificación:* Endpoint `getMantenimientoMotivoSiom` en `controllers/cf_mantenimiento/c_mantenimiento_motivo_siom.php` (`index()`).

#### Capacidad 2: Registro de Nuevo Motivo de Observación SIOM [HU-FIJ-MANT-SIOM-02]
* **Propósito Operativo:** Permitir el alta controlada de una nueva causal de observación o quiebre SIOM con asignación de tipos operativos y registro de auditoría.
* **Criterios de Entrada:** Formulario `#modalIngresar` con campos de descripción `#motivo` y selección múltiple de tipos `#cmbTipo`.
* **Lógica de Decisión y Reglas de Negocio:** Valida obligatoriedad de la descripción y tipos seleccionados, inserta el registro con estado activo por defecto (`estado = 1`), asienta el identificador de usuario y fecha de registro, y recarga la grilla interactiva.
* **Resultado y Efecto de Negocio:** Causal de observación homologada disponible inmediatamente en los módulos operativos de liquidación y quiebre de Red Fija.
* 📌 *Traza Legacy de Verificación:* Endpoint `registrarMotivo` en `controllers/cf_mantenimiento/c_mantenimiento_motivo_siom.php` (`registrarMotivo()`).

#### Capacidad 3: Modificación y Actualización de Estado de Motivo SIOM [HU-FIJ-MANT-SIOM-03]
* **Propósito Operativo:** Gestionar la actualización de la descripción, la reclasificación de tipos y la alternancia de vigencia operativa (`ACTIVO` / `DESACTIVADO`) de un motivo existente.
* **Criterios de Entrada:** Selección de registro en grilla `#data-table` y formulario modal `#modalEditar` con campos `#motivo`, `#cmbTipoEdit` y `#cmbStatusEdit`.
* **Lógica de Decisión y Reglas de Negocio:** Recupera parámetros del registro seleccionado, valida completitud de datos obligatorios, actualiza el registro en el catálogo con el usuario y fecha de edición, y refresca la grilla visible.
* **Resultado y Efecto de Negocio:** Catálogo de motivos actualizado reflejando cambios de denominación o suspensión de vigencia para nuevas obras sin alterar el histórico.
* 📌 *Traza Legacy de Verificación:* Endpoints `getEditMotivoSiom` y `actualizarMotivoSiom` en `controllers/cf_mantenimiento/c_mantenimiento_motivo_siom.php` (`getEditMotivoSiom()`, `actualizarMotivoSiom()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Quiebres y Suspensiones de Obra:** Las causales homologadas en esta consola determinan los motivos válidos que una contratista o gestor puede elegir al reportar una paralización en SIOM.
2. **Validación y Liquidación Técnica de Obras:** Los revisores técnicos de Telefónica emplean este catálogo para justificar observaciones en los expedientes antes de la liquidación económica.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Conforme de Motivos SIOM (Happy Path)**
  * **Dado que** el Gestor SIOM o Administrador cuenta con sesión activa y Permiso DB `225`,
  * **Cuando** accede a la consola mediante la ruta `getMantenimientoMotivoSiom`,
  * **Entonces** el sistema valida el permiso y despliega en la tabla `#data-table` el listado de motivos con su tipo, estado operativo y fecha de registro.

* **Escenario 2: Registro Exitoso de Nuevo Motivo de Observación**
  * **Dado que** el operador abre el formulario `#modalIngresar`,
  * **Cuando** ingresa una descripción en `#motivo`, selecciona uno o más tipos en `#cmbTipo` y confirma el guardado,
  * **Entonces** el sistema persiste el nuevo motivo en el catálogo con estado activo, asienta la auditoría, refresca la grilla interactiva y cierra la ventana modal.

* **Escenario 3: Bloqueo Preventivo ante Omisión de Campos Requeridos**
  * **Dado que** el operador intenta registrar un motivo sin ingresar descripción o sin seleccionar tipos,
  * **Cuando** acciona el botón de confirmación,
  * **Entonces** el sistema bloquea el guardado, mantiene el formulario abierto y notifica la alerta `MSG-FIJ-003`.

* **Escenario 4: Modificación Exitosa de Motivo y Estado Operativo**
  * **Dado que** el operador selecciona un motivo en la grilla y abre `#modalEditar`,
  * **Cuando** actualiza los parámetros en `#motivo`, `#cmbTipoEdit` o `#cmbStatusEdit` y pulsa actualizar,
  * **Entonces** el sistema actualiza el registro en base de datos, registra el usuario y fecha de modificación, refresca la grilla y cierra la ventana modal.
