---
flow_id: "FL-FIJ-RT-MANTMATERIAL"
name: "Consola de Mantenimiento de Materiales SAP"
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
  labels: ["fija", "mantenimiento", "materiales", "sap"]
  child_stories:
    - "HU-FIJ-MANT-MAT-01"
    - "HU-FIJ-MANT-MAT-02"
    - "HU-FIJ-MANT-MAT-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mantMaterial"
  permission_db_id: 153
  controller: "controllers/cf_mantenimiento/C_bandeja_material.php"
  method: "index"
  tables_read:
    - "material"
    - "subproyecto"
    - "unidad_medida_material"
  tables_write:
    - "material"
    - "log_mantenimiento_material"
  views:
    - "vf_mantenimiento/v_bandeja_material"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Materiales SAP (`mantMaterial`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTMATERIAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Ruta HTTP Oficial:** `mantMaterial`  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_bandeja_material.php`  
> **Vista de Interfaz:** `views/vf_mantenimiento/v_bandeja_material.php`  
> **Permiso DB:** `153` (`Materiales`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-MANT-MAT-01`, `HU-FIJ-MANT-MAT-02`, `HU-FIJ-MANT-MAT-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El flujo **Mantenimiento de Materiales SAP** (`mantMaterial`) administra el catálogo oficial de materiales e insumos de infraestructura de Planta Externa e Interna en el sistema Plan Obra / HubLean para Red Fija. Esta consola centraliza la administración maestra de códigos de material SAP (`codigoMaterial`), descripciones estandarizadas de insumos, costos unitarios en moneda nacional (`costoMat`), unidades de medida oficiales (`descUDM`), estados de operabilidad (`ACTIVO`, `INACTIVO`, `PHASE OUT`) y clasificación de topología de red (`BUCLE` o `NO BUCLE`).

Este catálogo constituye el insumo fundamental para la valorización, liquidación y ajuste de materiales en órdenes de pedido (PO) e Itemplans, asegurando concordancia estricta con SAP MM para control de consumos y conciliación de inventarios de obra.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `153` y visualización de la grilla de materiales vigentes.
- **Fin del Flujo:** Persistencia del nuevo material o actualización de costos/unidades de medida con registro de bitácora histórica y actualización de la grilla de consulta.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Jefe de Despliegue Redes [DESPLIEGUE_REDES_JEFE] | Soporte de Despliegue [DESPLIEGUE_SOPORTE] | Soporte TI [TI_SOPORTE] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Exploración del Catálogo de Materiales** | **A / R** | **R** | **R** | **S** (Valida Sesión y Carga Grilla) |
| **2. Registro y Alta de Nuevo Material SAP** | **A / R** | **C** | **I** | **R** (Valida Unicidad y Persiste) |
| **3. Actualización de Costos Unitarios y Parámetros** | **A / R** | **C** | **I** | **R** (Audita y Actualiza) |
| **4. Consulta de Detalle para Edición de Insumo** | **A / R** | **R** | **R** | **S** (Recupera Parámetros y Catálogos) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 153` (`Materiales`).
- **Permiso Agrupador Padre:** `ID: 241` (`Nuevo Modelo`).
- **Módulo Funcional:** `ID: 4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `DESPLIEGUE_REDES_JEFE` (Jefe de Despliegue de Redes): Aprobación y gobierno maestro de costos y materiales.
  - `DESPLIEGUE_SOPORTE` (Soporte Operativo de Despliegue): Gestión operativa del catálogo e ingreso de insumos.
  - `TI_SOPORTE` (Soporte TI / Sistemas): Soporte técnico e inspección del catálogo.

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `mantMaterial`, deben cumplirse obligatoriamente las siguientes precondiciones:

1. **Autenticación y Permiso RBAC:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `153` en el módulo de Mantenimiento (`ID_MODULO: 4`).
2. **Unicidad de Código SAP:** El código de material SAP ingresado debe ser único en el sistema, impidiendo registros duplicados del mismo insumo.
3. **Catálogo de Unidades de Medida Oficiales (UDM):** La asignación de unidad de medida se realiza sobre el catálogo homologado de SAP MM (`unidad_medida_material`):

| N° | Unidad de Medida (UDM) | Descripción / Alcance Operativo |
|:---:|:---|:---|
| 01 | `UN` | Unidad (piezas, postes, cajas de empalme, terminales ópticos) |
| 02 | `METRO` | Metraje lineal (cables de fibra óptica, tuberías, cordones) |
| 03 | `JUEGO` | Juego / Kit de accesorios e insumos compuestos |

4. **Catálogo de Tipología de Red:** Clasificación técnica del material según su rol de arquitectura:
   - `BUCLE` (Valor `1`): Insumos aplicados al bucle de abonado y última milla.
   - `NO BUCLE` (Valor `0`): Insumos de distribución troncal, transporte o infraestructura general.

5. **Catálogo de Estados Operativos:**
   - `ACTIVO` (Valor `1`): Habilitado para liquidación, consumo y reserva de obra.
   - `INACTIVO` (Valor `2`): Inhabilitado temporalmente para nuevos despachos.
   - `PHASE OUT` (Valor `3`): En proceso de obsolescencia técnica o reemplazo por nueva partida.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo opera bajo una consola única estructurada en tres fases operativas principales:

### 3.1 Consulta y Filtrado del Catálogo de Materiales
1. El usuario autenticado ingresa a la consola de administración de materiales mediante la ruta `mantMaterial`.
2. El sistema valida el Permiso DB `153`. De ser conforme, consulta la nómina completa de materiales registrados y renderiza la tabla interactiva `#data-table`.
3. El operador puede filtrar registros en tiempo real mediante el campo de búsqueda global o revisar la paginación.
4. Cada fila despliega el correlativo numérico, el código de material SAP, la descripción del insumo, el costo unitario en Soles, el estado operativo, el tipo de material (`BUCLE` / `NO BUCLE`), la unidad de medida y el control de edición.

### 3.2 Registro y Alta de Nuevo Material SAP
1. El operador pulsa el botón de registro de nuevo material en la cabecera de la interfaz principal.
2. El sistema despliega la ventana modal de alta `#modalRegMaterial` y realiza la carga asíncrona del catálogo de unidades de medida en `#descUDM`.
3. El operador completa los parámetros requeridos: código SAP en `#descripCod`, descripción del insumo en `#descripMat`, costo unitario en `#costoMat`, tipo en `#idTipoMat` y unidad de medida en `#descUDM`.
4. Al pulsar el botón de confirmación `#btnSaveMat`, el sistema valida que todos los campos requeridos estén completos, que el costo sea numérico positivo y verifica preventivamente que el código SAP no se encuentre registrado.
5. De ser conforme, el sistema almacena el material en el catálogo maestro, registra la transacción en la bitácora de auditoría inmutable, cierra la ventana modal y refresca automáticamente la grilla `#data-table`.

### 3.3 Modificación de Parámetros y Actualización de Costos
1. El usuario presiona el icono de edición correspondiente a la fila del material en la grilla principal.
2. El sistema recupera los valores actuales del material seleccionado junto con el catálogo de unidades de medida y puebla los campos del formulario en la ventana modal `#modalEditMaterial`.
3. El operador visualiza el código SAP en modo bloqueado `#descCodEdit` y puede actualizar la descripción en `#descMatEdit`, el costo unitario en `#costoMatEdit`, el estado operativo en `#idEstadoMatEdit`, el tipo en `#idTipoMatEdit` y la unidad de medida en `#descUDMEdit`.
4. Al accionar el botón de guardado `#btnSaveEdit`, el sistema valida la consistencia de los datos, actualiza el registro en la base de datos y genera una nueva traza de auditoría con marca de tiempo y usuario en la bitácora histórica.
5. El sistema notifica la actualización conforme, cierra la ventana modal y actualiza los valores visibles en la grilla `#data-table`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta de Materiales"]
        st_start(["Inicio: Acceso a Mantenimiento de Materiales"]) --> act_verificar_permiso["Validar Permiso DB 153 y Sesion Activa"]
        act_verificar_permiso --> gw_perm{"¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["Bloqueo: Denegar Acceso y Redirigir a Login"]
        gw_perm -->|Sí| act_load_grid["Recuperar y Desplegar Grilla de Materiales en data-table"]
        act_load_grid --> act_user_choice{"¿Accion Seleccionada por el Gestor?"}
    end

    subgraph sub_alta ["2. Modalidad de Alta de Material SAP"]
        act_user_choice -->|Registrar Nuevo Material| act_open_reg["Desplegar Formulario de Alta en modalRegMaterial"]
        act_open_reg --> act_load_udm["Cargar Catalogo de Unidades de Medida en descUDM"]
        act_load_udm --> act_input_reg["Ingresar Codigo SAP, Descripcion, Costo, Tipo y UDM"]
        act_input_reg --> act_btn_reg["Confirmar Guardado con btnSaveMat"]
        act_btn_reg --> gw_val_reg{"¿Parametros Completos y Codigo No Duplicado?"}
        gw_val_reg -->|No Conforme| act_err_reg["Notificar Observacion de Validacion"]
        gw_val_reg -->|Conforme| act_save_new["Insertar Material en Catalogo y Registrar Bitacora"]
    end

    subgraph sub_edicion ["3. Modalidad de Edicion y Actualizacion"]
        act_user_choice -->|Editar Material Existente| act_click_edit["Seleccionar Fila de Material en Grilla"]
        act_click_edit --> act_get_det["Cargar Parametros Actuales en modalEditMaterial"]
        act_get_det --> act_input_edit["Modificar Costo, Descripcion, Tipo, Estado o UDM"]
        act_input_edit --> act_btn_edit["Confirmar Actualizacion con btnSaveEdit"]
        act_btn_edit --> gw_val_edit{"¿Parametros Obligatorios Conformes?"}
        gw_val_edit -->|Incompletos| act_err_edit["Notificar Inconsistencia en Formulario"]
        gw_val_edit -->|Conforme| act_save_upd["Actualizar Registro y Asentar Bitacora de Cambios"]
    end

    subgraph sub_cierre ["4. Cierre y Actualizacion de Vista"]
        act_save_new --> act_refresh["Actualizar Grilla y Notificar Operacion Conforme"]
        act_save_upd --> act_refresh
        act_err_reg --> act_open_reg
        act_err_edit --> act_get_det
        act_refresh --> st_end(["Fin: Operacion Finalizada Conforme"])
        st_denied --> st_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Materiales / Administrador
    participant UI as Consola Web (v_bandeja_material)
    participant Core as Nucleo HubLean
    participant Repo as Repositorio de Datos (material / log_mantenimiento_material)

    Gestor->>UI: 1. Accede a mantMaterial
    UI->>Core: 2. Solicita inicializacion de bandeja con credenciales
    Core->>Core: 3. Evalua Permiso DB 153 en modulo de Mantenimiento
    Core->>Repo: 4. Consulta catalogo maestro de materiales
    Repo-->>Core: 5. Retorna listado de materiales vigentes
    Core-->>UI: 6. Renderiza consola y tabla interactiva (#data-table)

    alt Caso A: Alta de Nuevo Material SAP
        Gestor->>UI: 7a. Pulsa boton de nuevo material
        UI->>Core: 8a. Solicita catalogo de unidades de medida
        Core->>Repo: 9a. Consulta unidades de medida de material
        Repo-->>Core: 10a. Retorna catalogo de UDM
        Core-->>UI: 11a. Despliega modal de registro (#modalRegMaterial) con combo poblado
        Gestor->>UI: 12a. Completa codigo, descripcion, costo, tipo y UDM y pulsa guardar (#btnSaveMat)
        UI->>Core: 13a. Envia solicitud de registro con datos capturados
        Core->>Repo: 14a. Verifica si existe material previo con identico codigo SAP
        alt Validacion Conforme (No Duplicado)
            Core->>Repo: 15a. Inserta nuevo material y genera registro en log_mantenimiento_material
            Repo-->>Core: 16a. Confirma persistencia exitosa
            Core-->>UI: 17a. Notifica confirmacion y suministra grilla actualizada
            UI-->>Gestor: 18a. Cierra modal y refresca tabla interactiva
        else Codigo SAP Preexistente
            Core-->>UI: 15a_alt. Retorna notificacion de material duplicado (MSG-FIJ-002)
            UI-->>Gestor: 16a_alt. Mantiene modal abierta para correccion
        end
    else Caso B: Modificacion de Material Existente
        Gestor->>UI: 7b. Selecciona icono de edicion en la grilla
        UI->>Core: 8b. Solicita parametros actuales del material por codigo
        Core->>Repo: 9b. Recupera detalle de material y catalogo de UDM
        Repo-->>Core: 10b. Retorna detalle de parametros y lista UDM
        Core-->>UI: 11b. Despliega formulario de edicion (#modalEditMaterial) con datos cargados
        Gestor->>UI: 12b. Modifica costo, descripcion, estado o UDM y pulsa guardar (#btnSaveEdit)
        UI->>Core: 13b. Envia solicitud de actualizacion con nuevos valores
        Core->>Repo: 14b. Actualiza catalogo y registra evento en log_mantenimiento_material
        Repo-->>Core: 15b. Confirma actualizacion exitosa
        Core-->>UI: 16b. Notifica confirmacion y suministra grilla actualizada
        UI-->>Gestor: 17b. Cierra modal y actualiza fila en tabla interactiva
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Tabla Principal de Materiales (`#data-table`)

| Columna | Etiqueta UI | Tipo de Control | Origen de Datos y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Correlativo** | `#` | Texto Numérico | Índice secuencial de filas desplegadas en la grilla. |
| **Código SAP** | `CODIGO` | Texto Alfanumérico | Identificador oficial del material en SAP MM (`codigo_material`). |
| **Descripción Insumo** | `MATERIAL` | Texto Descriptivo | Denominación técnica y comercial del material (`descrip_material`). |
| **Costo Unitario** | `COSTO` | Numérico Decimal | Costo valorizado en Soles con dos decimales (`costo_material`). |
| **Estado** | `ESTADO` | Texto Descriptivo | Condición de vigencia operativa: `Activo`, `Inactivo` o `Phase Out`. |
| **Tipología de Red** | `TIPO` | Texto Descriptivo | Clasificación de red: `BUCLE` o `NO BUCLE`. |
| **Unidad de Medida** | `UDM` | Texto Corto | Símbolo de unidad de medida homologada (`unidad_medida`: UN, METRO, JUEGO). |
| **Acciones** | `ACCIÓN` | Control Botón Icono | Disparador para abrir formulario de edición `#modalEditMaterial`. |

### 5.2 Formularios, Controles y Ventanas Modales

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Modal Alta Material** | `#modalRegMaterial` | Ventana Modal | Contenedor del formulario de registro de nuevo material. |
| **Modal Edición Material** | `#modalEditMaterial` | Ventana Modal | Contenedor del formulario de modificación de material existente. |
| **Input Código Registro** | `#descripCod` | Campo Texto | Captura el código oficial SAP del material (numérico/alfanumérico obligatorio). |
| **Input Código Edición** | `#descCodEdit` | Campo Texto | Despliega el código SAP en modo solo lectura / inmutable. |
| **Input Descripción Registro** | `#descripMat` | Campo Texto | Captura la descripción detallada del insumo en altas. |
| **Input Descripción Edición** | `#descMatEdit` | Campo Texto | Permite actualizar la descripción técnica del insumo. |
| **Input Costo Registro** | `#costoMat` | Campo Numérico Decimal | Captura el costo unitario en Soles para liquidación. |
| **Input Costo Edición** | `#costoMatEdit` | Campo Numérico Decimal | Permite actualizar el costo monetario del material. |
| **Selector Tipo Registro** | `#idTipoMat` | Dropdown Select | Clasifica el insumo como Bucle (`1`) o No Bucle (`0`). |
| **Selector Tipo Edición** | `#idTipoMatEdit` | Dropdown Select | Permite alternar la clasificación de tipología de red. |
| **Selector Estado Edición** | `#idEstadoMatEdit` | Dropdown Select | Define la vigencia operativa: Activo (`1`), Inactivo (`2`) o Phase Out (`3`). |
| **Selector UDM Registro** | `#descUDM` | Dropdown Select | Selección obligatoria de unidad de medida poblada desde catálogo. |
| **Selector UDM Edición** | `#descUDMEdit` | Dropdown Select | Permite actualizar la unidad de medida asociada al insumo. |
| **Botón Guardar Registro** | `#btnSaveMat` | Botón Primario | Dispara la validación y persistencia del nuevo material. |
| **Botón Guardar Edición** | `#btnSaveEdit` | Botón Primario | Dispara la validación y actualización del material editado. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o expirada al intentar transaccionar | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Bloqueo de operación y redirección al inicio de sesión | "Su sesión ha expirado, ingrese nuevamente!!" |
| Código de material SAP ya registrado en el catálogo | `MSG-FIJ-002` | `ERR_DUPLICATE_MATERIAL` | Gestión de Operaciones | Bloqueo de guardado en modal manteniendo datos ingresados | "Ya existe este material, ingrese otro por favor!!" |
| Incompletitud de campos obligatorios en formulario de alta o edición | `MSG-FIJ-003` | `ERR_INCOMPLETE_FIELDS` | Validación Funcional | Alerta en formulario impidiendo la persistencia | "Hubo un error al traer los datos a registrar, intentelo de nuevo!!" |
| Falla o inconsistencia al consultar detalle de material para edición | `MSG-FIJ-004` | `ERR_FETCH_MATERIAL_DETAIL` | Gestión de Datos | Notificación de error y mantenimiento de grilla activa | "Hubo un error al traer el material!!" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso al mantenimiento de materiales exige autenticación activa y asignación del Permiso DB `153` bajo el módulo de Mantenimiento (`ID_MODULO: 4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda creación o modificación de un material o sus costos unitarios debe registrar usuario, marca de tiempo y parámetros modificados en la bitácora inmutable de auditoría (`log_mantenimiento_material`).
- **RN-FIJ-001 (Conciliación y Homologación de Materiales con SAP MM):** Todo material gestionado en Red Fija debe corresponder a un código SAP válido con unidad de medida oficial homologada para la valorización y liquidación de órdenes de compra de materiales (PO).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración del Catálogo de Materiales SAP [HU-FIJ-MANT-MAT-01]
* **Propósito Operativo:** Proveer la consola de visualización y filtrado interactivo del catálogo maestro de materiales e insumos de Red Fija para auditoría de partidas y costos unitarios.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `153` en el módulo de Mantenimiento.
* **Lógica de Decisión y Reglas de Negocio:** Consulta el catálogo de materiales, traduce el tipo de red (`BUCLE` / `NO BUCLE`), formatea el costo monetario en Soles y renderiza la tabla interactiva `#data-table`.
* **Resultado y Efecto de Negocio:** Despliegue de la nómina de materiales con código SAP, descripción, costo, estado, tipo, unidad de medida y opción de edición.
* 📌 *Traza Legacy de Verificación:* Endpoint `mantMaterial` en `controllers/cf_mantenimiento/C_bandeja_material.php` (`index()`).

#### Capacidad 2: Registro y Alta de Nuevo Material SAP [HU-FIJ-MANT-MAT-02]
* **Propósito Operativo:** Permitir el alta controlada de un nuevo material o insumo de Red Fija con validación preventiva de duplicidad de código SAP y registro de auditoría.
* **Criterios de Entrada:** Formulario `#modalRegMaterial` con código SAP `#descripCod`, descripción `#descripMat`, costo unitario `#costoMat`, tipo de red `#idTipoMat` y unidad de medida `#descUDM`.
* **Lógica de Decisión y Reglas de Negocio:** Valida obligatoriedad de campos, formato numérico de costo, verifica que no exista un material previo con idéntico código SAP (`countMaterial`), inserta el registro en el catálogo y asienta la traza en la bitácora (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Nuevo material incorporado y disponible para asignación y consumo en órdenes de pedido de obra.
* 📌 *Traza Legacy de Verificación:* Endpoints `getCmbUdm` y `regMaterial` en `controllers/cf_mantenimiento/C_bandeja_material.php` (`getComboUDM()`, `registrarMaterial()`).

#### Capacidad 3: Modificación y Actualización de Parámetros de Material [HU-FIJ-MANT-MAT-03]
* **Propósito Operativo:** Gestionar la actualización de descripción, costos unitarios, estado de operabilidad y unidad de medida de un material existente.
* **Criterios de Entrada:** Selección de registro en grilla `#data-table` y formulario modal `#modalEditMaterial` con campos `#descMatEdit`, `#costoMatEdit`, `#idEstadoMatEdit`, `#idTipoMatEdit` y `#descUDMEdit`.
* **Lógica de Decisión y Reglas de Negocio:** Recupera parámetros vigentes del material por código SAP, valida completitud de datos modificados, persiste la actualización en base de datos y asienta el evento en la bitácora histórica de mantenimiento.
* **Resultado y Efecto de Negocio:** Catálogo de materiales actualizado reflejando nuevos valores unitarios y vigencia operativa para procesos de valorización.
* 📌 *Traza Legacy de Verificación:* Endpoints `getDetMatEdit` y `updateMaterial` en `controllers/cf_mantenimiento/C_bandeja_material.php` (`getDetalleMaterial()`, `updateMaterial()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Órdenes de Pedido de Materiales (PO):** La selección de insumos en la creación de órdenes de compra se alimenta directamente del catálogo de materiales activos y sus costos homologados.
2. **Liquidación y Ajuste de Obra:** Las desviaciones y consumos de materiales reportados por las contratas se valorizan contra los costos unitarios vigentes registrados en esta consola.
3. **Sincronización con SAP MM:** La coherencia de códigos y unidades de medida asegura la interoperabilidad sin discrepancias contables con el ERP corporativo.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Conforme del Catálogo de Materiales (Happy Path)**
  * **Dado que** el usuario con Permiso DB `153` cuenta con sesión activa,
  * **Cuando** accede a la consola mediante la ruta `mantMaterial`,
  * **Entonces** el sistema valida las credenciales y despliega en la tabla `#data-table` el listado de materiales con sus costos unitarios, estados y unidades de medida.

* **Escenario 2: Alta Exitosa de Nuevo Material SAP**
  * **Dado que** el operador abre el formulario de registro `#modalRegMaterial`,
  * **Cuando** ingresa un código SAP no registrado previamente en `#descripCod`, completa descripción, costo numérico válido, tipo y selecciona una unidad de medida en `#descUDM`, y pulsa guardar `#btnSaveMat`,
  * **Entonces** el sistema persiste el nuevo material, asienta la traza en la bitácora de auditoría, refresca la grilla `#data-table` y notifica la operación conforme.

* **Escenario 3: Bloqueo Preventivo ante Código SAP Duplicado**
  * **Dado que** el operador intenta registrar un material cuyo código SAP ya existe en el catálogo maestro,
  * **Cuando** confirma el formulario con `#btnSaveMat`,
  * **Entonces** el sistema bloquea la persistencia, mantiene los datos capturados en el formulario modal y despliega la notificación `MSG-FIJ-002`.

* **Escenario 4: Modificación Conforme de Costo Unitario y Parámetros**
  * **Dado que** el operador selecciona un material en la grilla y abre `#modalEditMaterial`,
  * **Cuando** actualiza el valor en `#costoMatEdit` o la vigencia en `#idEstadoMatEdit` y pulsa `#btnSaveEdit`,
  * **Entonces** el sistema valida los parámetros, actualiza el registro en base de datos, genera la entrada en la bitácora de auditoría y refresca la fila en la tabla de materiales.
