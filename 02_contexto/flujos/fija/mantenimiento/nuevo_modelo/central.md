---
flow_id: "FL-FIJ-RT-PQTMENATRAL"
name: "Consola de Mantenimiento de Centrales"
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
  labels: ["fija", "mantenimiento", "central"]
  child_stories:
    - "HU-FIJ-CENT-01"
    - "HU-FIJ-CENT-02"
    - "HU-FIJ-CENT-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "pqt_mcentral"
  permission_db_id: 199
  controller: "controllers/cf_pqt_mantenimiento/C_central.php"
  method: "index"
  tables_read:
    - "pqt_central"
    - "tipocentral"
    - "zonal"
    - "empresacolab"
    - "jefatura"
  tables_write:
    - "pqt_central"
    - "log_pqt_central"
  views:
    - "vf_pqt_mantenimiento/v_central"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Centrales (`pqt_mcentral`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQTMENATRAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_mantenimiento/C_central.php`  
> **Vista de Interfaz:** `views/vf_pqt_mantenimiento/v_central.php`  
> **Modelo de Datos:** `models/mf_pqt_mantenimiento/m_pqt_central.php`  
> **Permiso DB:** `199` (`Central`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-CENT-01`, `HU-FIJ-CENT-02`, `HU-FIJ-CENT-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El flujo **Mantenimiento de Centrales** (`pqt_mcentral`) administra el catálogo oficial de centrales de Red Fija (MDF, Nodos, MDU, Headends) en el sistema Plan Obra / HubLean. Esta consola proporciona la administración integral para el alta, validación preventiva de duplicidad de código alfanumérico, actualización de atributos operativos y asignación de Empresa Colaboradora (EECC), Zonal y Jefatura Territorial.

La Central constituye el nodo pivote geográfico, técnico y contractual de la infraestructura de Red Fija: define la demarcación territorial de las obras, la asignación predeterminada de la contrata ejecutora para obras y proyectos paquetizados, la pertenencia a una Jefatura y Región (Lima o Provincias), y la factibilidad técnica en los procesos de cotización y despliegue.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `199` y carga inicial del catálogo maestro de centrales.
- **Fin del Flujo:** Registro o actualización de la central con persistencia en el catálogo oficial, registro de auditoría histórica en bitácora inmutable y refresco automático de la grilla de consulta.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Administrador TDP [ADMINISTRADOR] | Validador Paquetizado [VALIDADOR PQT] | Soporte Operativo [SOPORTE] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Exploración de Catálogo de Centrales** | **A / R** | **R** | **R** | **S** (Valida Sesión y Carga Grilla) |
| **2. Verificación Asíncrona de Unicidad de Código** | **A / R** | **C** | **I** | **R** (Verifica Disponibilidad) |
| **3. Registro y Alta de Nueva Central** | **A / R** | **C** | **I** | **R** (Valida, Persiste y Audita) |
| **4. Consulta de Detalle y Edición de Atributos** | **A / R** | **C** | **I** | **R** (Recupera Parámetros y Actualiza) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `199` (`Central`).
- **Permiso Agrupador Padre:** `241` (`Nuevo Modelo`).
- **Módulo Funcional:** `4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `ADMINISTRADOR` (Perfil Administrador TDP): Control total de consulta, registro y actualización.
  - `VALIDADOR PQT` (Perfil Validador Paquetizado): Consulta y validación técnica de asignaciones territoriales.
  - `SOPORTE` / `TI_SOPORTE` (Perfil Soporte Operativo): Asistencia técnica y verificación de catálogos.
  - `CAP` (Perfil Control y Asignación Presupuestal): Consulta y trazabilidad para imputación de costos.
  - `CONSULTOR COTIZACIONES` (Perfil Consultor Cotizaciones): Verificación de nodos para viabilidad de red.

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `pqt_mcentral`, deben cumplirse obligatoriamente las siguientes precondiciones:

1. **Autenticación y Permiso RBAC:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `199` bajo el módulo de Mantenimiento (`4`).
2. **Unicidad de Código de Central:** El código alfanumérico identificador de la central debe ser estrictamente único en la plataforma, impidiendo registros duplicados.
3. **Selección Obligatoria de Jefatura Territorial:** Todo registro de central requiere la asociación obligatoria a una Jefatura Territorial activa.
4. **Catálogos Maestros de Soporte:** El módulo interactúa con cuatro catálogos de infraestructura:
   - **Catálogo de Tipos de Central:** Clasificación funcional de la infraestructura física (MDF, Nodo, MDU, Headend).
   - **Catálogo de Zonales:** Demarcación geográfica zonal responsable de la central.
   - **Catálogo de Empresas Colaboradoras (EECC):** Contratas homologadas para la ejecución de obras en la demarcación.
   - **Catálogo de Jefaturas Territoriales:** Demarcación administrativa territorial a la que se adscribe la central y su región (Lima / Provincias).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo opera bajo una consola única estructurada en tres modalidades operativas principales:

### 3.1 Consulta y Exploración de Centrales
1. El usuario autenticado ingresa a la consola de administración mediante la ruta `pqt_mcentral`.
2. El sistema valida el Permiso DB `199`. De ser conforme, consulta la nómina completa de centrales registradas asociando su tipo, zonal, contrata predeterminada, jefatura y región, y renderiza la tabla interactiva `#data-table`.
3. El operador puede utilizar el buscador dinámico `#data-table_filter` para filtrar rápidamente por cualquier atributo visible (código, descripción, zonal o contrata).

### 3.2 Modalidad de Alta y Registro de Central
1. El usuario acciona el botón de registro de central (`.btnAgregar`) en la interfaz principal.
2. El sistema realiza la carga asíncrona de jefaturas territoriales y despliega la ventana modal de alta `#modalRegistrarCentral`.
3. El operador selecciona el Tipo de Central (`#selectTipoCentral`), la Zonal (`#selectZonal`), la Empresa Colaboradora (`#selectEECC`), la Jefatura (`#cmbJefatura1`) y la Región (`#inputRegion`), e ingresa la Descripción funcional (`#inputDescripcion`) y el Código alfanumérico (`#inputCodigo`).
4. Durante la captura del código, el sistema ejecuta la validación preventiva de duplicidad.
5. Al pulsar el botón de confirmación `#btnSave`, el sistema valida que los campos obligatorios estén completos y la jefatura seleccionada.
6. Al superar las validaciones, se persiste la nueva central en el catálogo, se asienta la traza en la bitácora de auditoría histórica, se cierra la modal y se refresca automáticamente la grilla `#data-table`.

### 3.3 Modalidad de Edición y Actualización de Atributos
1. El usuario hace clic sobre el icono de edición en la fila correspondiente de la grilla de centrales.
2. El sistema invoca la consulta de detalle recuperando la parametrización completa de la central seleccionada y poblando los campos en la ventana modal `#modalEditarCentral`.
3. El operador modifica los atributos requeridos: Tipo de Central (`#selectTipoCentral2`), Descripción (`#inputDescripcion2`), Código (`#inputCodigo2`), Zonal (`#selectZonal2`), Empresa Colaboradora (`#selectEECC2`), Jefatura (`#cmbJefatura`) y Región (`#inputRegion2`).
4. Al pulsar el botón `#btnEdit`, el sistema valida la consistencia de los datos ingresados, actualiza el registro en base de datos, registra el evento de modificación en la bitácora de auditoría histórica, cierra la modal y actualiza la grilla de consulta visible.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta de Centrales"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento de Centrales"]) --> act_verificar_permiso["🔐 Validar Permiso DB 199 y Sesión Activa"]
        act_verificar_permiso --> gw_perm{"❓ ¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["🔴 Bloqueo: Denegar Acceso y Redirigir a Login"]
        gw_perm -->|Sí| act_load_grid["📊 Recuperar y Desplegar Catálogo de Centrales (#data-table)"]
        act_load_grid --> act_user_choice{"❓ ¿Acción Seleccionada por el Usuario?"}
    end

    subgraph sub_alta ["2. Modalidad de Alta de Central"]
        act_user_choice -->|Registrar Nueva Central| act_open_reg["📝 Desplegar Formulario de Alta (#modalRegistrarCentral)"]
        act_open_reg --> act_input_reg["⌨️ Ingresar Tipo, Descripción, Código, Zonal, EECC y Jefatura"]
        act_input_reg --> act_verificar_cod["🔍 Verificar Disponibilidad de Código Alfanumérico"]
        act_verificar_cod --> gw_cod{"❓ ¿Código Disponible y Único?"}
        gw_cod -->|Duplicado| act_alert_cod["🔔 Notificar Código Preexistente"]
        gw_cod -->|Disponible| act_btn_reg["🖱️ Confirmar Guardado (#btnSave)"]
        act_btn_reg --> gw_val_fields{"❓ ¿Campos Obligatorios y Jefatura Conformes?"}
        gw_val_fields -->|Incompletos| act_err_reg["🔔 Notificar Parámetros Faltantes"]
        gw_val_fields -->|Conforme| act_save_new["💾 Insertar Central en Catálogo y Registrar Bitácora"]
    end

    subgraph sub_edicion ["3. Modalidad de Edición y Actualización"]
        act_user_choice -->|Editar Central Existente| act_click_edit["🖱️ Seleccionar Fila para Modificar"]
        act_click_edit --> act_get_det["📋 Cargar Datos Actuales en Formulario (#modalEditarCentral)"]
        act_get_det --> act_input_edit["✏️ Modificar Atributos Operativos Requeridos"]
        act_input_edit --> act_btn_edit["🖱️ Confirmar Actualización (#btnEdit)"]
        act_btn_edit --> gw_val_edit{"❓ ¿Parámetros Obligatorios Completos?"}
        gw_val_edit -->|Incompletos| act_err_edit["🔔 Notificar Parámetros Faltantes"]
        gw_val_edit -->|Conforme| act_save_upd["💾 Actualizar Catálogo y Asentar Bitácora de Cambios"]
    end

    subgraph sub_cierre ["4. Cierre y Actualización de Vista"]
        act_save_new --> act_refresh["🔄 Actualizar Grilla y Notificar Operación Conforme"]
        act_save_upd --> act_refresh
        act_alert_cod --> act_input_reg
        act_err_reg --> act_input_reg
        act_err_edit --> act_input_edit
        act_refresh --> st_end(["🔴 Fin: Operación Finalizada Conforme"])
        st_denied --> st_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador TDP
    participant UI as Consola Web (v_central)
    participant Core as Núcleo HubLean
    participant Repo as Repositorio de Datos (pqt_central / log_pqt_central)

    Admin->>UI: 1. Accede a la ruta /pqt_mcentral
    UI->>Core: 2. Solicita inicialización de consola con sesión activa
    Core->>Core: 3. Valida Permiso DB 199 en módulo de Mantenimiento
    Core->>Repo: 4. Consulta catálogo completo de centrales, zonales, contratas y tipos
    Repo-->>Core: 5. Retorna listado consolidado de centrales
    Core-->>UI: 6. Renderiza grilla interactiva (#data-table)

    alt Caso A: Alta de Nueva Central
        Admin->>UI: 7a. Pulsa botón 'AGREGAR REGISTRO' (.btnAgregar)
        UI->>Core: 8a. Consulta catálogo de jefaturas territoriales
        Core-->>UI: 9a. Retorna opciones y despliega formulario (#modalRegistrarCentral)
        Admin->>UI: 10a. Ingresa datos y digita código alfanumérico
        UI->>Core: 11a. Consulta disponibilidad preventiva del código
        Core->>Repo: 12a. Verifica existencia previa del código en catálogo
        Repo-->>Core: 13a. Retorna resultado de unicidad
        Core-->>UI: 14a. Habilita confirmación de guardado
        Admin->>UI: 15a. Pulsa botón de guardado (#btnSave)
        UI->>Core: 16a. Envía solicitud de registro con atributos capturados
        Core->>Repo: 17a. Inserta registro en catálogo y traza en log_pqt_central
        Repo-->>Core: 18a. Confirma persistencia exitosa
        Core-->>UI: 19a. Notifica éxito y entrega catálogo actualizado
        UI-->>Admin: 20a. Cierra modal y refresca grilla interactiva
    else Caso B: Modificación de Central Existente
        Admin->>UI: 7b. Selecciona icono de edición en la grilla
        UI->>Core: 8b. Solicita parámetros actuales de la central
        Core->>Repo: 9b. Recupera detalle por identificador de central
        Repo-->>Core: 10b. Retorna atributos y detalle de jefatura
        Core-->>UI: 11b. Despliega modal de edición (#modalEditarCentral) con datos cargados
        Admin->>UI: 12b. Modifica atributos y pulsa botón actualizar (#btnEdit)
        UI->>Core: 13b. Envía solicitud de actualización con nuevos parámetros
        Core->>Repo: 14b. Actualiza catálogo y asienta evento de modificación en log_pqt_central
        Repo-->>Core: 15b. Confirma actualización exitosa
        Core-->>UI: 16b. Notifica confirmación y suministra catálogo actualizado
        UI-->>Admin: 17b. Cierra modal y actualiza fila en grilla interactiva
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Centrales (`#data-table`)

| Columna | Etiqueta UI | Tipo de Dato | Origen y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Descripción** | `Descripcion` | Texto | Denominación o nombre funcional de la central. |
| **Código** | `Codigo` | Alfanumérico | Identificador alfanumérico único oficial de la central. |
| **Tipo Central** | `Tipo` | Texto | Clasificación técnica de la central (MDF, Nodo, MDU, Headend). |
| **Zonal** | `Zonal` | Texto | Demarcación zonal territorial a la que pertenece la central. |
| **Empresa Colaboradora** | `EECC` | Texto | Contrata predeterminada asignada para la ejecución de obras. |
| **Jefatura** | `Jefatura` | Texto | Jefatura territorial operativa responsable de la demarcación. |
| **Región** | `Region` | Texto | Región geográfica asignada (Lima o Provincias). |
| **Acciones** | `Acción` | Control Icono | Disparador para abrir formulario de edición `#modalEditarCentral`. |

### 5.2 Formularios, Controles y Ventanas Modales

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Buscador General** | `#data-table_filter` | Campo de Filtro | Filtra dinámicamente las centrales desplegadas en la grilla. |
| **Botón Agregar Central** | `.btnAgregar` | Botón Primario | Despliega ventana modal `#modalRegistrarCentral` para nueva alta. |
| **Modal Alta Central** | `#modalRegistrarCentral` | Ventana Modal | Contenedor del formulario de captura para nueva central. |
| **Modal Edición Central** | `#modalEditarCentral` | Ventana Modal | Contenedor del formulario de modificación de central existente. |
| **Selector Tipo (Registro)** | `#selectTipoCentral` | Dropdown Select | Selección obligatoria del tipo de infraestructura funcional. |
| **Campo Descripción (Registro)** | `#inputDescripcion` | Campo Texto | Captura el nombre descriptivo de la central. |
| **Campo Código (Registro)** | `#inputCodigo` | Campo Texto | Código alfanumérico único de la central con validación preventiva. |
| **Selector Zonal (Registro)** | `#selectZonal` | Dropdown Select | Asignación obligatoria de la zonal geográfica de pertenencia. |
| **Selector EECC (Registro)** | `#selectEECC` | Dropdown Select | Asignación obligatoria de la empresa colaboradora ejecutora. |
| **Selector Jefatura (Registro)** | `#cmbJefatura1` | Dropdown Select | Selección obligatoria de la jefatura territorial operativa. |
| **Campo Región (Registro)** | `#inputRegion` | Campo Texto | Identificación de región operativa territorial asociada. |
| **Botón Guardar Registro** | `#btnSave` | Botón Primario | Dispara validación y persistencia de la nueva central. |
| **Selector Tipo (Edición)** | `#selectTipoCentral2` | Dropdown Select | Modificación del tipo de infraestructura asignado. |
| **Campo Descripción (Edición)** | `#inputDescripcion2` | Campo Texto | Modificación del nombre descriptivo de la central. |
| **Campo Código (Edición)** | `#inputCodigo2` | Campo Texto | Actualización del código identificador de la central. |
| **Selector Zonal (Edición)** | `#selectZonal2` | Dropdown Select | Modificación de la zonal territorial asociada. |
| **Selector EECC (Edición)** | `#selectEECC2` | Dropdown Select | Actualización de la empresa colaboradora responsable. |
| **Selector Jefatura (Edición)** | `#cmbJefatura` | Dropdown Select | Modificación de la jefatura territorial responsable. |
| **Campo Región (Edición)** | `#inputRegion2` | Campo Texto | Actualización de la región geográfica territorial. |
| **Botón Guardar Edición** | `#btnEdit` | Botón Primario | Dispara validación y actualización de la central existente. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Omisión de jefatura territorial obligatoria en registro | `MSG-FIJ-001` | `ERR_EMPTY_JEFATURA` | Validación Funcional | Bloqueo de guardado en modal manteniendo datos ingresados | "Debe seleccionar una jefatura para registrar!!" |
| Sesión de usuario inactiva o expirada al intentar transaccionar | `MSG-FIJ-002` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Bloqueo de operación y redirección al inicio de sesión | "Su sesion ha expirado, ingrese nuevamente!!" |
| Falla al insertar el registro de la nueva central en base de datos | `MSG-FIJ-003` | `ERR_INSERT_CENTRAL` | Gestión de Datos | Notificación de error y mantenimiento de modal abierta | "Error al Insertar createCentral" |
| Inconsistencia al asentar evento en la bitácora de auditoría | `MSG-FIJ-004` | `ERR_INSERT_LOG` | Gestión de Datos | Reversión de transacción y notificación de observación | "Error al insertar en log central" |
| Código de central alfanumérico preexistente en catálogo | `MSG-FIJ-005` | `ERR_DUPLICATE_CODE` | Validación Funcional | Notificación preventiva impidiendo confirmación de registro | "Código de central ya registrado, ingrese otro por favor." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso al mantenimiento de centrales requiere autenticación activa y asignación del Permiso DB `199` bajo el módulo de Mantenimiento (`4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda creación o actualización de una central debe registrar identificador de usuario, marca de tiempo y tipo de actividad en la bitácora inmutable de auditoría.
- **RN-FIJ-001 (Integridad Territorial del Catálogo):** La central define la demarcación territorial de las obras, la asignación predeterminada de la empresa colaboradora ejecutora y la adscripción a Jefaturas y Regiones operativas de Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración del Catálogo de Centrales [HU-FIJ-CENT-01]
* **Propósito Operativo:** Proveer la consola de visualización interactiva del catálogo maestro de centrales de Red Fija, permitiendo verificar los atributos técnicos, territoriales y contratas asignadas.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `199` en el módulo de Mantenimiento.
* **Lógica de Decisión y Reglas de Negocio:** Consulta el catálogo de centrales asociando tipo, zonal, empresa colaboradora, jefatura y región, y renderiza la grilla interactiva `#data-table` con capacidad de ordenamiento y filtrado por texto.
* **Resultado y Efecto de Negocio:** Despliegue de la nómina completa de centrales disponibles para consulta y selección operativa.
* 📌 *Traza Legacy de Verificación:* Endpoint `pqt_mcentral` en `controllers/cf_pqt_mantenimiento/C_central.php` (`index()`, `makeHTMLTablaCentral()`).

#### Capacidad 2: Registro y Alta de Nueva Central con Validación de Unicidad [HU-FIJ-CENT-02]
* **Propósito Operativo:** Permitir el alta controlada de una nueva central en el sistema con verificación preventiva de disponibilidad de código, asignación territorial obligatoria y auditoría transaccional.
* **Criterios de Entrada:** Formulario modal `#modalRegistrarCentral` con parámetros de Tipo de Central, Descripción, Código alfanumérico, Zonal, Empresa Colaboradora, Jefatura Territorial y Región.
* **Lógica de Decisión y Reglas de Negocio:** Valida obligatoriedad de campos, comprueba que la jefatura esté seleccionada (`MSG-FIJ-001`), verifica de forma asíncrona la unicidad del código alfanumérico (`existeCentral`), almacena el registro en el catálogo oficial (`insertarCentral`) y asienta la traza en la bitácora de auditoría histórica (`insertarLogPqtCentral`).
* **Resultado y Efecto de Negocio:** Nueva central incorporada al catálogo maestro de infraestructura y disponible para la asignación de obras y procesos de factibilidad.
* 📌 *Traza Legacy de Verificación:* Endpoints `existeCodigoCentral`, `getCmbJefaturaReg` y `createCentral` en `controllers/cf_pqt_mantenimiento/C_central.php` (`existeCodigoCentral()`, `getCmbJefaturaReg()`, `createCentral()`).

#### Capacidad 3: Modificación y Actualización de Atributos de Central [HU-FIJ-CENT-03]
* **Propósito Operativo:** Gestionar la actualización de la información técnica, denominación, código, zonal, jefatura territorial y empresa colaboradora predeterminada de una central existente.
* **Criterios de Entrada:** Selección de registro en grilla `#data-table` y formulario modal `#modalEditarCentral` con parámetros actualizados.
* **Lógica de Decisión y Reglas de Negocio:** Recupera parámetros del registro seleccionado (`getInfoCentral`), valida completitud de datos obligatorios, actualiza el registro en el catálogo (`editarCentralModelo`) y asienta el evento de modificación en la bitácora de auditoría histórica (`insertarLogPqtCentral`).
* **Resultado y Efecto de Negocio:** Catálogo de centrales actualizado reflejando cambios en la configuración técnica y en la asignación de contratas territoriales.
* 📌 *Traza Legacy de Verificación:* Endpoints `getInfoCentral` y `editarCentral` en `controllers/cf_pqt_mantenimiento/C_central.php` (`getInfoCentral()`, `editarCentral()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Asignación Automática de Contratas (EECC):** Las obras y proyectos creados en la demarcación de una central heredan automáticamente la empresa colaboradora configurada como predeterminada.
2. **Factibilidad Técnica y Cobertura GIS:** Los procesos de cotización y derivación de expedientes utilizan la central y su ubicación territorial para determinar viabilidad de red.
3. **Consolidación Presupuestal por Jefatura:** Los reportes de gestión agrupan la inversión y avance de obras consolidando las centrales adscritas a cada Jefatura y Región.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Conforme de Catálogo de Centrales (Happy Path)**
  * **Dado que** el Administrador TDP cuenta con sesión activa y Permiso DB `199`,
  * **Cuando** accede a la consola mediante la ruta `pqt_mcentral`,
  * **Entonces** el sistema valida el permiso y despliega en la tabla `#data-table` el listado de centrales con sus columnas de descripción, código, tipo, zonal, contrata, jefatura y región.

* **Escenario 2: Registro Exitoso de Nueva Central**
  * **Dado que** el operador abre el formulario `#modalRegistrarCentral`,
  * **Cuando** completa todos los campos requeridos, selecciona una jefatura territorial válida, ingresa un código no registrado previamente y presiona guardar `#btnSave`,
  * **Entonces** el sistema persiste la nueva central, asienta la traza en la bitácora de auditoría, cierra la modal y actualiza la grilla de consulta.

* **Escenario 3: Bloqueo Preventivo ante Omisión de Jefatura Territorial**
  * **Dado que** el operador intenta registrar una central sin haber seleccionado una jefatura territorial,
  * **Cuando** acciona el botón `#btnSave`,
  * **Entonces** el sistema bloquea la persistencia, mantiene el formulario abierto y notifica la alerta `MSG-FIJ-001`.

* **Escenario 4: Modificación Exitosa de Atributos de Central**
  * **Dado que** el operador selecciona una central en la grilla y abre el formulario `#modalEditarCentral`,
  * **Cuando** actualiza los atributos requeridos y presiona el botón `#btnEdit`,
  * **Entonces** el sistema actualiza el registro en base de datos, registra el evento de auditoría y refresca la fila en la grilla de consulta.
