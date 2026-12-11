---
flow_id: "FL-FIJ-RT-MANTJEFATURA"
name: "Consola de Mantenimiento de Jefaturas Territoriales"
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
  labels: ["fija", "mantenimiento", "jefatura"]
  child_stories:
    - "HU-FIJ-MANT-01"
    - "HU-FIJ-MANT-02"
    - "HU-FIJ-MANT-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantJefatura"
  permission_db_id: 179
  controller: "controllers/cf_mantenimiento/C_bandeja_jefatura.php"
  method: "index"
  tables_read:
    - "jefatura"
    - "subproyecto"
  tables_write:
    - "jefatura"
    - "log_jefatura"
  views:
    - "vf_mantenimiento/v_bandeja_jefatura"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Jefaturas Territoriales (`mantJefatura`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTJEFATURA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Ruta HTTP Oficial:** `mantJefatura`  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_bandeja_jefatura.php`  
> **Vista de Interfaz:** `views/vf_mantenimiento/v_bandeja_jefatura.php`  
> **Permiso DB:** `179` (`Mantenimiento Jefatura`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-MANT-01`, `HU-FIJ-MANT-02`, `HU-FIJ-MANT-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El flujo **Mantenimiento de Jefaturas Territoriales** (`mantJefatura`) administra el catálogo oficial de jefaturas geográficas de Red Fija en el sistema Plan Obra / HubLean. Esta consola proporciona la administración centralizada para el alta, actualización de denominación y activación o desactivación operativa de cada jefatura territorial (por ejemplo, Lima Norte, Lima Sur, Centro, Arequipa).

La estructura de jefaturas constituye el nodo organizativo intermedio entre las regiones y las zonales de despliegue, siendo requerida para la asignación y liquidación de obras por contrata (EECC) y la consolidación de presupuestos.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `179` y carga de la nómina de jefaturas vigentes.
- **Fin del Flujo:** Registro o modificación persistida de la jefatura con asentamiento de auditoría en bitácora histórica y actualización de la grilla de consulta.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Administrador TDP [ADMINISTRADOR] | Soporte Operativo [SOPORTE] | Analista CAP [CAP] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Exploración de Jefaturas** | **A / R** | **R** | **I** | **S** (Valida Sesión y Carga Grilla) |
| **2. Registro de Nueva Jefatura Territorial** | **A / R** | **C** | **I** | **R** (Valida Unicidad y Persiste) |
| **3. Modificación de Denominación y Estado Operativo** | **A / R** | **C** | **I** | **R** (Audita y Actualiza) |
| **4. Consulta de Detalle para Edición** | **A / R** | **R** | **I** | **S** (Recupera Parámetros) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 179` (`Mantenimiento Jefatura`).
- **Permiso Agrupador Padre:** `ID: 241` (`Nuevo Modelo`).
- **Módulo Funcional:** `ID: 4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `ADMINISTRADOR` (Perfil Administrador TDP): Control total de creación y edición.
  - `SOPORTE` (Perfil Soporte Operativo): Consulta y asistencia operativa.
  - `CAP` (Perfil Control y Asignación Presupuestal): Consulta de catálogo territorial.

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `mantJefatura`, deben cumplirse obligatoriamente las siguientes precondiciones:

1. **Autenticación y Permiso RBAC:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `179` en el módulo de Mantenimiento (`ID_MODULO: 4`).
2. **Unicidad de Denominación:** El nombre descriptivo de la jefatura territorial debe ser único en el sistema, impidiendo registros redundantes o duplicados.
3. **Catálogo de Estados Operativos:** La jefatura territorial se gestiona bajo dos estados operativos binarios:
   - `ACTIVO` (Valor `1`): Habilitada para asignación de obras, proyectos y liquidaciones.
   - `INACTIVO` (Valor `0`): Deshabilitada lógicamente para nuevas asignaciones, preservando histórico.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo opera bajo una consola única centralizada estructurada en tres fases operativas principales:

### 3.1 Consulta de Jefaturas Territoriales
1. El usuario autenticado ingresa a la consola de administración territorial mediante la ruta `mantJefatura`.
2. El sistema valida el Permiso DB `179`. De ser conforme, consulta la nómina completa de jefaturas registradas y renderiza la tabla interactiva `#data-table`.
3. Cada fila presenta el correlativo numérico, la denominación de la jefatura, el estado operativo (`ACTIVO` o `INACTIVO`) y la acción de edición.

### 3.2 Registro de Nueva Jefatura Territorial
1. El usuario acciona el botón de registro de jefatura en la interfaz principal.
2. El sistema despliega la ventana modal de alta `#modalRegJefatura`.
3. El operador ingresa la denominación requerida en el campo `#jefatura` y selecciona el estado en `#estado`.
4. Al pulsar el botón de confirmación `#btnSaveJefa`, el sistema valida que el nombre no esté vacío y que no exista una jefatura previa con el mismo nombre.
5. Al superar las validaciones, se persiste el registro en el catálogo de jefaturas, se asienta la traza en la bitácora de auditoría, se cierra la modal y se refresca automáticamente la grilla `#data-table`.

### 3.3 Modificación y Actualización de Estado
1. El usuario hace clic sobre el icono de edición en la fila correspondiente de la grilla de jefaturas.
2. El sistema recupera los parámetros actuales del registro mediante el identificador seleccionado y puebla el formulario en la ventana modal `#modalEditJefatura`.
3. El operador actualiza la descripción en `#jefatura2` o modifica el estado en `#estado`.
4. Al accionar el botón `#btnSaveEdit`, el sistema valida los parámetros obligatorios, actualiza el registro en base de datos, genera la entrada en la bitácora de auditoría histórica con el tipo de acción y refresca la grilla visible.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta de Jefaturas"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento Jefatura"]) --> act_verificar_permiso["🔐 Validar Permiso DB 179 y Sesión Activa"]
        act_verificar_permiso --> gw_perm{"❓ ¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["🔴 Bloqueo: Denegar Acceso y Redirigir a Login"]
        gw_perm -->|Sí| act_load_grid["📊 Recuperar y Desplegar Grilla de Jefaturas (#data-table)"]
        act_load_grid --> act_user_choice{"❓ ¿Acción Seleccionada por el Usuario?"}
    end

    subgraph sub_alta ["2. Modalidad de Alta de Jefatura"]
        act_user_choice -->|Registrar Nueva Jefatura| act_open_reg["📝 Desplegar Formulario de Alta (#modalRegJefatura)"]
        act_open_reg --> act_input_reg["⌨️ Ingresar Denominación (#jefatura) y Estado (#estado)"]
        act_input_reg --> act_btn_reg["🖱️ Confirmar Guardado (#btnSaveJefa)"]
        act_btn_reg --> gw_val_reg{"❓ ¿Denominación Válida y No Duplicada?"}
        gw_val_reg -->|No Válida| act_err_reg["🔔 Notificar Observación en Formulario"]
        gw_val_reg -->|Conforme| act_save_new["💾 Insertar Registro en Catálogo y Registrar Bitácora"]
    end

    subgraph sub_edicion ["3. Modalidad de Edición y Actualización"]
        act_user_choice -->|Editar Jefatura Existente| act_click_edit["🖱️ Seleccionar Fila para Modificar"]
        act_click_edit --> act_get_det["📋 Cargar Datos Actuales en Formulario (#modalEditJefatura)"]
        act_get_det --> act_input_edit["✏️ Modificar Denominación (#jefatura2) o Estado (#estado)"]
        act_input_edit --> act_btn_edit["🖱️ Confirmar Actualización (#btnSaveEdit)"]
        act_btn_edit --> gw_val_edit{"❓ ¿Parámetros Obligatorios Completos?"}
        gw_val_edit -->|Incompletos| act_err_edit["🔔 Notificar Parámetros Faltantes"]
        gw_val_edit -->|Conforme| act_save_upd["💾 Actualizar Catálogo y Asentar Bitácora de Cambios"]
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
    actor Admin as Administrador TDP
    participant UI as Consola Web (v_bandeja_jefatura)
    participant Core as Núcleo HubLean
    participant Repo as Repositorio de Datos (jefatura / log_jefatura)

    Admin->>UI: 1. Accede a mantJefatura
    UI->>Core: 2. Solicita inicialización de bandeja con credenciales
    Core->>Core: 3. Evalúa Permiso DB 179 en módulo de Mantenimiento
    Core->>Repo: 4. Consulta nómina de jefaturas registradas
    Repo-->>Core: 5. Retorna listado de jefaturas activas e inactivas
    Core-->>UI: 6. Renderiza consola y tabla interactiva (#data-table)

    alt Caso A: Alta de Nueva Jefatura Territorial
        Admin->>UI: 7a. Pulsa botón de nueva jefatura
        UI-->>Admin: 8a. Despliega modal de registro (#modalRegJefatura)
        Admin->>UI: 9a. Ingresa nombre (#jefatura), estado (#estado) y pulsa guardar (#btnSaveJefa)
        UI->>Core: 10a. Envía solicitud de registro con datos capturados
        Core->>Repo: 11a. Verifica si existe jefatura previa con idéntica descripción
        alt Validación Conforme (No Duplicada)
            Core->>Repo: 12a. Inserta nuevo registro en catálogo y registra traza en log_jefatura
            Repo-->>Core: 13a. Confirma persistencia exitosa
            Core-->>UI: 14a. Notifica confirmación y suministra grilla actualizada
            UI-->>Admin: 15a. Cierra modal y refresca tabla interactiva
        else Denominación Preexistente
            Core-->>UI: 12a_alt. Retorna notificación de nombre duplicado (MSG-FIJ-002)
            UI-->>Admin: 13a_alt. Mantiene modal abierta para corrección
        end
    else Caso B: Modificación de Jefatura Existente
        Admin->>UI: 7b. Selecciona icono de edición en la grilla
        UI->>Core: 8b. Solicita parámetros actuales del registro
        Core->>Repo: 9b. Recupera detalle por identificador de jefatura
        Repo-->>Core: 10b. Retorna descripción y estado actual
        Core-->>UI: 11b. Despliega formulario de edición (#modalEditJefatura) con datos cargados
        Admin->>UI: 12b. Modifica parámetros (#jefatura2, #estado) y pulsa actualizar (#btnSaveEdit)
        UI->>Core: 13b. Envía solicitud de actualización con nuevos valores
        Core->>Repo: 14b. Actualiza catálogo y registra evento update en log_jefatura
        Repo-->>Core: 15b. Confirma actualización exitosa
        Core-->>UI: 16b. Notifica confirmación y suministra grilla actualizada
        UI-->>Admin: 17b. Cierra modal y actualiza fila en tabla interactiva
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Tabla Principal de Jefaturas (`#data-table`)

| Columna | Etiqueta UI | Tipo de Dato | Origen y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Correlativo** | `#` | Numérico | Contador secuencial de filas desplegadas en la grilla. |
| **Denominación** | `JEFATURA` | Texto | Nombre descriptivo oficial de la jefatura territorial. |
| **Estado Operativo** | `ESTADO` | Texto | Condición de vigencia: `ACTIVO` o `INACTIVO`. |
| **Acciones** | `ACCIÓN` | Control Icono | Disparador para abrir formulario de edición `#modalEditJefatura`. |

### 5.2 Formularios, Controles y Ventanas Modales

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Modal Alta Jefatura** | `#modalRegJefatura` | Ventana Modal | Contenedor del formulario de registro de nueva jefatura. |
| **Modal Edición Jefatura** | `#modalEditJefatura` | Ventana Modal | Contenedor del formulario de modificación de jefatura existente. |
| **Input Nombre Registro** | `#jefatura` | Campo Texto | Captura el nombre de la nueva jefatura (conversión automática a mayúsculas). |
| **Input Nombre Edición** | `#jefatura2` | Campo Texto | Permite modificar la descripción de la jefatura seleccionada. |
| **Selector Estado Operativo** | `#estado` | Dropdown Select | Selección obligatoria de vigencia: `1` (ACTIVO) o `0` (INACTIVO). |
| **Botón Guardar Registro** | `#btnSaveJefa` | Botón Primario | Dispara la validación y persistencia de la nueva jefatura. |
| **Botón Guardar Edición** | `#btnSaveEdit` | Botón Primario | Dispara la validación y actualización de la jefatura existente. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o expirada al intentar transaccionar | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Bloqueo de operación y redirección al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente." |
| Nombre de jefatura territorial ya registrado previamente | `MSG-FIJ-002` | `ERR_DUPLICATE_NAME` | Gestión de Operaciones | Bloqueo de guardado en modal manteniendo datos ingresados | "Ya existe esta jefatura, ingrese otra por favor." |
| Omisión de denominación obligatoria en formulario de alta | `MSG-FIJ-003` | `ERR_EMPTY_NAME_REG` | Validación Funcional | Alerta en formulario impidiendo la persistencia | "Debe ingresar la jefatura para poder registrar." |
| Omisión de denominación obligatoria en formulario de edición | `MSG-FIJ-004` | `ERR_EMPTY_NAME_UPD` | Validación Funcional | Alerta en formulario impidiendo la actualización | "Debe ingresar la jefatura para poder actualizar." |
| Falla o inconsistencia al consultar registro para edición | `MSG-FIJ-005` | `ERR_FETCH_DETAIL` | Gestión de Datos | Notificación de error y mantenimiento de grilla activa | "Hubo un error al traer la jefatura." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso al mantenimiento de jefaturas requiere autenticación activa y asignación del Permiso DB `179` bajo el módulo de Mantenimiento (`ID_MODULO: 4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda creación o modificación de una jefatura territorial debe registrar usuario, marca de tiempo y tipo de actividad en la bitácora inmutable de auditoría.
- **RN-FIJ-001 (Integridad Territorial del Catálogo):** Las jefaturas territoriales gestionadas gobiernan la asignación de zonales y demarcaciones de Red Fija para el ruteo de obras y contratas.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración de Jefaturas Territoriales [HU-FIJ-MANT-01]
* **Propósito Operativo:** Proveer la consola de visualización interactiva del catálogo maestro de jefaturas territoriales de Red Fija, permitiendo verificar su vigencia operativa y estado.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `179` en el módulo de Mantenimiento.
* **Lógica de Decisión y Reglas de Negocio:** Consulta el catálogo de jefaturas territoriales, valida el estado de cada registro y renderiza la tabla interactiva `#data-table` con ordenamiento por descripción.
* **Resultado y Efecto de Negocio:** Despliegue de la nómina de jefaturas con su identificador, nombre descriptivo, estado y opciones de mantenimiento.
* 📌 *Traza Legacy de Verificación:* Endpoint `mantJefatura` en `controllers/cf_mantenimiento/C_bandeja_jefatura.php` (`index()`).

#### Capacidad 2: Registro de Nueva Jefatura Territorial [HU-FIJ-MANT-02]
* **Propósito Operativo:** Permitir el alta controlada de una nueva jefatura territorial con validación preventiva de duplicidad y auditoría transaccional.
* **Criterios de Entrada:** Formulario `#modalRegJefatura` con campo de nombre descriptivo `#jefatura` y estado operativo `#estado`.
* **Lógica de Decisión y Reglas de Negocio:** Valida obligatoriedad del nombre, normaliza el texto a mayúsculas, verifica que no exista un registro previo con idéntica descripción (`RN-FIJ-001`), almacena el registro en el catálogo y asienta la traza en la bitácora (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Nueva jefatura territorial disponible en el sistema para asignación geográfica y consolidación operativa.
* 📌 *Traza Legacy de Verificación:* Endpoint `regJefatura` en `controllers/cf_mantenimiento/C_bandeja_jefatura.php` (`registrarJefatura()`).

#### Capacidad 3: Modificación y Actualización de Estado de Jefatura [HU-FIJ-MANT-03]
* **Propósito Operativo:** Gestionar la actualización de la denominación descriptiva y la alternancia de vigencia operativa (`ACTIVO` / `INACTIVO`) de una jefatura existente.
* **Criterios de Entrada:** Selección de registro en grilla `#data-table` y formulario modal `#modalEditJefatura` con campos `#jefatura2` y `#estado`.
* **Lógica de Decisión y Reglas de Negocio:** Recupera parámetros del registro seleccionado, valida completitud de datos obligatorios, actualiza el registro en el catálogo y asienta el evento en la bitácora de auditoría histórica.
* **Resultado y Efecto de Negocio:** Catálogo territorial actualizado reflejando cambios en denominación y disponibilidad para nuevas asignaciones.
* 📌 *Traza Legacy de Verificación:* Endpoints `getDetJefaturaEdit` y `updateJefatura` en `controllers/cf_mantenimiento/C_bandeja_jefatura.php` (`getDetalleJefatura()`, `updateJefatura()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Asignación Territorial de Obras:** Los expedientes y proyectos de Red Fija utilizan la jefatura territorial para determinar las empresas colaboradoras habilitadas en la demarcación.
2. **Consolidación Presupuestal y Reportería:** Los dashboards de gestión agrupan los costos de obra por jefatura territorial para el seguimiento gerencial.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Conforme de Jefaturas Territoriales (Happy Path)**
  * **Dado que** el Administrador TDP cuenta con sesión activa y Permiso DB `179`,
  * **Cuando** accede a la consola mediante la ruta `mantJefatura`,
  * **Entonces** el sistema valida el permiso y despliega en la tabla `#data-table` el listado de jefaturas con su nombre y estado operativo.

* **Escenario 2: Registro Exitoso de Nueva Jefatura Territorial**
  * **Dado que** el operador abre el formulario `#modalRegJefatura`,
  * **Cuando** ingresa una denominación no existente en `#jefatura`, selecciona estado en `#estado` y confirma el guardado `#btnSaveJefa`,
  * **Entonces** el sistema persiste la nueva jefatura, registra la auditoría, refresca la grilla y muestra la confirmación de operación exitosa.

* **Escenario 3: Bloqueo Preventivo ante Denominación Duplicada**
  * **Dado que** el operador intenta registrar una jefatura con un nombre ya existente en el catálogo,
  * **Cuando** acciona el botón `#btnSaveJefa`,
  * **Entonces** el sistema bloquea la persistencia, mantiene el formulario abierto y notifica la alerta `MSG-FIJ-002`.

* **Escenario 4: Modificación Exitosa de Denominación y Estado**
  * **Dado que** el operador selecciona una jefatura en la grilla y abre `#modalEditJefatura`,
  * **Cuando** modifica la descripción en `#jefatura2` o el estado en `#estado` y pulsa `#btnSaveEdit`,
  * **Entonces** el sistema actualiza el registro en base de datos, asienta el evento de auditoría y refresca la fila en la grilla de consulta.
