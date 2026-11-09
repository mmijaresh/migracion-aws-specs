---
flow_id: "FL-FIJ-RT-GETKITPLANTAEXTERNA"
name: "Consola de Mantenimiento de Kit de Materiales"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-006"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getKitPlantaExterna"
  permission_db_id: 285
  controller: "controllers/cf_plan_obra/C_kit_planta_externa.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Oficial de Mantenimiento de Kit de Materiales para Planta Externa (`/getKitPlantaExterna`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETKITPLANTAEXTERNA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta HTTP Oficial:** `/getKitPlantaExterna`  
> **Controlador Backend:** `controllers/cf_plan_obra/C_kit_planta_externa.php`  
> **Vista de Interfaz:** `views/vf_plan_obra/v_kit_planta_externa.php`  
> **Modelo de Datos:** `models/mf_plan_obra/m_kit_planta_externa.php`  
> **Permiso RBAC ID:** `151` (Gestión de Kit de Planta Externa)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso
Gobernar de manera estandarizada y auditada el proceso de **asociación y parametrización de materiales a nivel de Subproyecto y Estación Técnica** en el dominio de Red Fija (Planta Externa).

El propósito operacional crítico de este módulo es definir la plantilla o *kit normado* de materiales que una Empresa Colaboradora (contrata / EECC) podrá emplear y cargar posteriormente en las **Órdenes de Compra de Materiales (POs de Materiales / `PO MAT`)** durante la ejecución de las obras. Sin esta configuración previa, el catálogo de materiales queda bloqueado para la contrata en la estación correspondiente.

La plataforma implementa dos modalidades de administración:
1. **Modalidad Individual (Pestaña `INDIVIDUAL`):** Selección guiada, visualización del catálogo maestro de materiales, asignación por partida con definición de cantidad de kit y factor porcentual multiplicador, y gestión de bajas (desasociación).
2. **Modalidad Masiva (Pestaña `MASIVO`):** Carga en lote mediante hoja de cálculo Excel (`.xls` o `.xlsx`) con validación automática y bloqueo estricto de materiales preexistentes.

### 1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red e Infraestructura de Integratel (TDP)**, **Analistas de Materiales y Logística**, y de forma indirecta a las **Empresas Colaboradoras (EECC)** que consumen esta parametrización para cotizar y liquidar materiales en Plan Obra 2.0.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa | Gestor Integratel [Perfiles Administrador / Ingeniero] | Empresa Colaboradora (EECC) | HubLean Core / Backend |
| :--- | :---: | :---: | :---: |
| **1. Selección de Filtros Superiores (Subproyecto + Estación)** | **A / R** | I | **R** (Valida Catálogos) |
| **2. Consulta de Materiales Disponibles y Asociados** | **A / R** | I | **R** (Renderiza Grillas) |
| **3. Asociación Individual con Cantidad y Factor Porcentual** | **A / R** | I | **R** (Calcula Costo Kit y Persiste) |
| **4. Desasociación Individual de Material (Eliminar)** | **A / R** | I | **R** (Remueve Asociación) |
| **5. Carga Masiva Batch mediante Archivo Excel** | **A / R** | I | **R** (Valida Duplicidad y Persiste) |
| **6. Emisión y Carga de PO Materiales en Obra** | I | **A / R** | **C** (Aplica Kit Configurado) |

---

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `/getKitPlantaExterna`, deben cumplirse obligatoriamente las siguientes condiciones previas:

1. **Autenticación y Permisos RBAC:** El usuario debe ser un Gestor de Integratel autenticado con sesión activa y contar con el permiso `ID: 151` asignado en la matriz de seguridad.
2. **Catálogo Maestro de Materiales Activo:** Los materiales deben existir previamente registrados en el maestro general de materiales del sistema con su respectivo código único (`id_material`), descripción, costo unitario vigente y tipología técnica (`Bucle` o `No bucle`).
3. **Catálogo de Subproyectos Fija Vigente:** El subproyecto seleccionado debe pertenecer al catálogo activo de Red Fija.
4. **Catálogo Homologado de Estaciones Técnicas (28 Estaciones Disponibles):** La estación seleccionada debe corresponder a una de las **28 estaciones técnicas oficiales** habilitadas en el sistema para Planta Externa:

   | N° | Estación Técnica | N° | Estación Técnica | N° | Estación Técnica |
   | :-: | :--- | :-: | :--- | :-: | :--- |
   | **01** | `ADICIONALES_EXTRA` | **11** | `INST. TROBA` | **21** | `POSTE` |
   | **02** | `AT. CLIENTE` | **12** | `INTEGRACION TROBA` | **22** | `RETIRO_CABLE` |
   | **03** | `COAXIAL` | **13** | `LICENCIA` | **23** | `RUTA COAX` |
   | **04** | `DISEÑO` | **14** | `MANTENIMIENTO` | **24** | `RUTA FO` |
   | **05** | `ENERGIA` | **15** | `MULTIPAR` | **25** | `SIN TAPA` |
   | **06** | `FO` | **16** | `OC COAXIAL` | **26** | `TAPA DAÑADA` |
   | **07** | `FO_ALIM` | **17** | `OC FO` | **27** | `TRANSPORTE` |
   | **08** | `FO_DIST` | **18** | `ODF` | **28** | `UM` |
   | **09** | `FUENTE` | **19** | `PART. OPTICA` | | |
   | **10** | `INFRAESTRUCTURA` | **20** | `PIN` | | |

---

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Filtros y Criterios de Selección Superiores
En la cabecera del módulo se ubican dos selectores desplegables que gobiernan la contextualización de las consultas y transacciones:

| Filtro Superior | Tipo de Control UI | Comportamiento en Consulta | Comportamiento en Carga / Asociación |
| :--- | :--- | :--- | :--- |
| **Subproyecto** | Menú Desplegable (`#selectSubProy`) | Opcional | **Estrictamente Obligatorio** |
| **Estación** | Menú Desplegable (`#selectEstacion`) | Opcional | **Estrictamente Obligatorio** |

### Regla Operativa de Filtros (`RN-KIT-002`):
* **Modo Consulta:** Si el usuario no selecciona filtros, la pantalla permite visualizar de forma referencial el catálogo global de materiales disponibles.
* **Modo Carga / Asociación (Individual o Masiva):** Es **obligatorio y bloqueante** tener seleccionados simultáneamente tanto el `Subproyecto` como la `Estación`. Si el usuario intenta agregar un material individualmente o procesar un archivo masivo sin definir ambos filtros, el sistema bloquea la acción y emite una alerta de advertencia (`alertErrSubp`).

---

### 3.2 Modalidad Individual (Pestaña INDIVIDUAL)
Esta modalidad permite gestionar materiales uno a uno con control granular sobre las cantidades y factores multiplicadores.

```text
[Inicio] ──> Seleccionar Subproyecto + Estación ──> Pestaña INDIVIDUAL ──> Inspeccionar Tablas
                 │                                                               │
                 ├── [Acción (+)] ──> Ingresar Cantidad + Factor % ──> [Aceptar] ─┴──> Costo Kit Calculado
                 │
                 └── [Acción (Tacho)] ──> Confirmar Desasociación ──> Material Eliminado de la Plantilla
```

### Paso 1: Acceso y Selección de Contexto
1. El gestor de Integratel accede a la URL `/getKitPlantaExterna`.
2. En la sección superior, selecciona el **Subproyecto** objetivo en el desplegable.
3. Selecciona la **Estación** técnica donde se habilitarán las POs de materiales dentro de las 28 opciones disponibles (ej. `FO`, `OC FO`, `COAXIAL`, `POSTE`, `DISEÑO`, `LICENCIA`, etc.).
4. El sistema posiciona al usuario en la pestaña activa **INDIVIDUAL**.

### Paso 2: Despliegue de Tablas Operacionales
La interfaz presenta dos áreas de trabajo claramente diferenciadas:

#### A. Tabla Superior: Catálogo de Materiales Disponibles (`#contTablaMaterial`)
Presenta todos los materiales existentes en el sistema que pueden ser asociados al subproyecto:
* **Número:** Correlativo visual de la fila.
* **Código:** Identificador unívoco del material en catálogo (código SAP / interno).
* **Material:** Descripción técnica detallada del insumo.
* **Costo:** Precio unitario pactado del material (en Soles `S/`).
* **Tipo:** Clasificación de suministro según norma contractual (`RN-KIT-001`):
  - **No bucle:** Materiales provistos directamente por **Integratel (TDP)**.
  - **Bucle:** Materiales que debe suministrar e integrar la propia **Empresa Colaboradora (contrata)**.
* **Acción (`+`):** Botón interactivo para iniciar la asociación del material al kit.

#### B. Tabla Inferior: Materiales Asociados a la Plantilla (`#contTablaKit`)
Muestra los materiales que ya han sido vinculados a la combinación seleccionada de `Subproyecto` y `Estación`:
* **Nro:** Correlativo de la lista.
* **Código:** Código del material asociado.
* **Material:** Descripción técnica del material.
* **Factor Porcentual:** Porcentaje multiplicador de consumo o merma (definido en la adición).
* **Cantidad Kit:** Cantidad estandarizada del material asignada al kit.
* **Costo Material:** Costo unitario del material.
* **Costo Kit:** Importe total calculado automáticamente por el sistema (`RN-KIT-003`):
  $$\text{Costo Kit} = \text{Cantidad Kit} \times \text{Costo Material}$$
* **Estado:** Condición de la regla (`ACTIVO` / `INACTIVO`).
* **Acción (`Tacho de Basura`):** Botón para desvincular el material del kit.

### Paso 3: Asociación de un Material al Kit
1. El gestor localiza el material deseado en la Tabla Superior y hace clic en el icono de acción **`+`**.
2. El sistema despliega un formulario interactivo / modal modal (`#modalCantValorPorcentual`) con dos campos numéricos obligatorios:
   - **Cantidad Kit:** Ingrese la cantidad requerida del insumo (entero o decimal positivo).
   - **Factor Porcentual:** Ingrese el porcentaje multiplicador del material (ej. factor de consumo/merma).
3. El modal ofrece dos controles:
   - **Botón `Cancelar`:** Cierra el formulario sin aplicar modificaciones.
   - **Botón `Aceptar`:** Envía la petición transaccional al backend (`Enviar Consulta al Sistema`).
4. El backend valida que la cantidad sea mayor a cero, almacena la relación en la tabla `kit_material`, calcula en tiempo real el `Costo Kit` y refresca la vista.
5. El material se incorpora de inmediato a la **Tabla Inferior (Materiales Asociados)** y se muestra una notificación de éxito.

### Paso 4: Desasociación / Eliminación de un Material del Kit
1. Para remover un material previamente configurado, el gestor ubica la fila correspondiente en la Tabla Inferior.
2. Hace clic sobre el icono de acción **Tacho de Basura** (`#btnEliminarMaterial`).
3. El sistema muestra una ventana modal de advertencia y confirmación (`#modalAlertaEliminar`).
4. Al hacer clic en **Aceptar Confirmación**, el backend ejecuta la desasociación (`Enviar Consulta al Sistema`), removiendo el material de la plantilla del subproyecto/estación.
5. La fila desaparece de la Tabla Inferior y la contrata ya no podrá seleccionarlo para futuras POs de materiales.

---

### 3.3 Modalidad Masiva (Pestaña MASIVO)
Diseñada para la ingesta rápida de volúmenes altos de materiales a un subproyecto y estación técnica mediante hojas de cálculo estandarizadas.

```text
[Inicio Masivo] ──> Seleccionar Subproyecto + Estación ──> Pestaña MASIVO
                         │
                         ├── Preparar Excel (id_material, cantidad) [Sin Factor Porcentual]
                         │
                         ├── Clic "Elegir archivo" (.xls / .xlsx) ──> Clic "Aceptar"
                         │
                         └── Validación Backend:
                                 ├── ¿Materiales ya asociados previamente? ──> [BLOQUEO ESTRICTO]
                                 └── Materiales nuevos ─────────────────────> [INSERCIÓN EXITOSA]
```

### Paso 1: Definición Obligatoria de Filtros
1. El gestor **debe seleccionar previamente** el **Subproyecto** y la **Estación** técnica en los filtros superiores. Sin esta selección, el panel masivo permanece deshabilitado.
2. Hace clic en la pestaña de navegación **MASIVO**.

### Paso 2: Preparación del Archivo Excel
1. El gestor prepara una hoja de cálculo en formato Excel (`.xls` o `.xlsx`).
2. **Estructura Estricta del Archivo (`RN-KIT-004`):** El archivo debe contener exactamente **dos columnas** con datos:
   - **Columna A (`id_material`):** Código de identificación del material registrado en el sistema.
   - **Columna B (`cantidad`):** Cantidad normada a asociar en el kit.
   - ⚠️ **Regla de Alcance:** En la modalidad masiva **no se incluye ni se procesa la columna de factor porcentual**.

### Paso 3: Carga y Procesamiento del Archivo
1. En el panel masivo, el usuario hace clic sobre el botón **“Elegir archivo”** y selecciona el documento Excel desde su explorador local.
2. Una vez cargado el archivo en el control, presiona el botón **“Aceptar”**.
3. El sistema transmite el archivo al servidor (`Enviar Consulta al Sistema`) iniciando la validación sintáctica y de integridad.

### Paso 4: Validación de Duplicidad y Regla Bloqueante (`RN-KIT-005`)
Antes de persistir los registros, el motor de validaciones ejecuta una consulta cruzada contra la base de datos:
* **Escenario de Conflicto (Material Preexistente):** Si el archivo Excel incluye uno o más códigos de materiales que **ya se encuentran asociados previamente** a la combinación seleccionada de `Subproyecto` y `Estación`:
  - El sistema **bloquea y rechaza el registro de esos materiales específicos**.
  - No sobrescribe silenciosamente la parametrización preexistente.
  - Notifica al gestor una alerta informativa detallando los códigos de materiales duplicados rechazados.
* **Escenario Exitoso (Materiales Nuevos):** Aquellos materiales válidos no repetidos son insertados de manera atómica en la tabla `kit_material`.
4. El sistema refresca la sesión y actualiza la matriz en la Tabla Inferior.

---

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 6.1 Diagrama de Flujo de Negocio Completo (Flowchart TD)

```mermaid
flowchart TD
    subgraph sub_filtros ["1. Contextualización y Filtros Superiores"]
        start_node(["🟢 Inicio: Acceso a /getKitPlantaExterna"])
        act_sel_subp["📋 Seleccionar Subproyecto (Todos los subproyectos FIJA)"]
        act_sel_est["🏢 Seleccionar Estación Técnica<br>(28 opciones: FO, OC FO, COAXIAL, POSTE, etc.)"]
        gw_check_filtros{"❓ ¿Filtros Completos<br>para Operar?"}
        act_tab_choice{"❓ ¿Pestaña de Operación?"}
    end

    subgraph sub_individual ["2. Modalidad Individual (Pestaña INDIVIDUAL)"]
        act_load_tables["📊 Desplegar Tablas:<br>• Superior: Catálogo de Materiales<br>• Inferior: Materiales Asociados"]
        gw_ind_action{"❓ ¿Acción Individual?"}
        
        %% Rama Agregar
        act_click_add["🖱️ Clic en Acción (+)<br>en Fila de Catálogo"]
        modal_inputs["📝 Modal Parámetros:<br>• Cantidad Kit<br>• Factor Porcentual (%)"]
        gw_modal_btn{"❓ ¿Decisión Modal?"}
        act_cancel_add["❌ Clic en Cancelar (Aborta)"]
        act_save_add["💾 Clic en Aceptar"]
        calc_costo_kit["⚙️ Calcular Costo Kit:<br>Cantidad Kit * Costo Material"]
        act_reg_material_ind["💾 Registrar Material Individual"]

        %% Rama Eliminar
        act_click_del["🗑️ Clic en Tacho de Basura<br>(Tabla Inferior)"]
        modal_del_conf["⚠️ Modal de Confirmación"]
        act_conf_del["⚡ Clic en Aceptar Confirmación"]
        del_db_ind["💾 Desasociar Material de la Plantilla"]
    end

    subgraph sub_masivo ["3. Modalidad Masiva (Pestaña MASIVO)"]
        act_select_file["📁 Clic en 'Elegir archivo'<br>Subir Excel (.xls / .xlsx)"]
        act_verify_struct["📋 Estructura Requerida:<br>Columnas: id_material, cantidad<br>(Sin Factor Porcentual)"]
        act_click_proc["📤 Clic en Botón 'Aceptar'"]
        gw_check_dupl{"❓ ¿Contiene Materiales<br>ya asociados al Subproyecto/Estación?"}
        act_block_dupl["🚫 Bloqueo Específico:<br>Rechazar inserción de materiales repetidos"]
        act_reg_material_lote["💾 Registrar Materiales en Lote"]
    end

    subgraph sub_fin ["4. Cierre y Actualización"]
        act_refresh_view["🔄 Actualizar Grilla Inferior de Materiales Asociados"]
        end_node(["🔴 Fin: Matriz de Kit Actualizada para PO Materiales"])
    end

    start_node --> act_sel_subp
    act_sel_subp --> act_sel_est
    act_sel_est --> gw_check_filtros

    gw_check_filtros -->|"No (Solo Consulta)"| act_load_tables
    gw_check_filtros -->|"Sí (Operación Habilitada)"| act_tab_choice

    act_tab_choice -->|"INDIVIDUAL"| act_load_tables
    act_tab_choice -->|"MASIVO"| act_select_file

    %% Conexiones Individual
    act_load_tables --> gw_ind_action
    gw_ind_action -->|"Agregar (+)"| act_click_add
    gw_ind_action -->|"Eliminar (Tacho)"| act_click_del

    act_click_add --> modal_inputs
    modal_inputs --> gw_modal_btn
    gw_modal_btn -->|"Cancelar"| act_cancel_add
    gw_modal_btn -->|"Aceptar"| act_save_add
    act_save_add --> calc_costo_kit
    calc_costo_kit --> act_reg_material_ind
    act_reg_material_ind --> act_refresh_view

    act_click_del --> modal_del_conf
    modal_del_conf --> act_conf_del
    act_conf_del --> del_db_ind
    del_db_ind --> act_refresh_view

    %% Conexiones Masivo
    act_select_file --> act_verify_struct
    act_verify_struct --> act_click_proc
    act_click_proc --> gw_check_dupl

    gw_check_dupl -->|"Sí (Repetidos)"| act_block_dupl
    act_block_dupl --> act_reg_material_lote
    gw_check_dupl -->|"No (Todos Nuevos)"| act_reg_material_lote
    act_reg_material_lote --> act_refresh_view

    act_refresh_view --> end_node
```

---

### 6.2 Diagrama de Secuencia de Interacción E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Interfaz Consola (/getKitPlantaExterna)
    participant Core as Backend Controller (C_kit_planta_externa)
    participant DB as Base de Datos (mf_plan_obra)

    Note over Gestor,UI: 1. Configuración de Filtros Superiores
    Gestor->>UI: 1. Selecciona Subproyecto y Estación Técnica
    UI->>Core: 2. Enviar Consulta al Sistema (idSubProyecto, idEstacion)
    Core->>DB: 3. Consulta catálogo disponible y partidas ya asociadas
    DB-->>Core: 4. Retorna dataset de materiales
    Core-->>UI: 5. Renderiza Tabla Superior (Catálogo) y Tabla Inferior (Asociados)

    alt Caso A: Adición Individual con Cantidad y Factor Porcentual
        Gestor->>UI: 6a. Clic en icono (+) de la fila del material
        UI-->>Gestor: 7a. Despliega modal de parámetros (Cantidad Kit + Factor %)
        Gestor->>UI: 8a. Ingresa valores numéricos y presiona "Aceptar"
        UI->>Core: 9a. Enviar Consulta al Sistema (idSubProyecto, idEstacion, idMaterial, cantidad, factorPorcentual)
        Core->>Core: 10a. Calcula Costo Kit = Cantidad Kit * Costo Material
        Core->>DB: 11a. Registrar Nueva Asociación de Material en Base de Datos
        DB-->>Core: 12a. Confirmación de inserción exitosa
        Core-->>UI: 13a. Retorna estado OK y dataset actualizado
        UI-->>Gestor: 14a. Muestra material en Tabla Inferior con Costo Kit calculado

    else Caso B: Desasociación Individual (Eliminar)
        Gestor->>UI: 6b. Clic en icono "Tacho de Basura" en Tabla Inferior
        UI-->>Gestor: 7b. Despliega modal de confirmación
        Gestor->>UI: 8b. Presiona "Aceptar" confirmando eliminación
        UI->>Core: 9b. Enviar Consulta al Sistema (idSubProyecto, idEstacion, idMaterial)
        Core->>DB: 10b. Eliminar Registro de Material de Kit
        DB-->>Core: 11b. Confirmación de registro eliminado
        Core-->>UI: 12b. Retorna estado OK
        UI-->>Gestor: 13b. Remueve la fila de la Tabla Inferior

    else Caso C: Carga Masiva Batch (Excel)
        Gestor->>UI: 6c. Navega a pestaña MASIVO y carga archivo Excel (.xls/.xlsx)
        Note over Gestor,UI: Archivo contiene 2 columnas: id_material y cantidad (Sin factor %)
        Gestor->>UI: 7c. Presiona botón "Aceptar"
        UI->>Core: 8c. Enviar Consulta al Sistema (archivo, idSubProyecto, idEstacion)
        Core->>DB: 9c. Verifica si existen materiales del Excel ya asociados previamente
        alt Detección de Duplicados
            DB-->>Core: 10c. Retorna lista de materiales preexistentes
            Core->>Core: 11c. Bloquea el registro de materiales duplicados específicos
        end
        Core->>DB: 12c. INSERT BATCH de materiales nuevos válidos
        DB-->>Core: 13c. Confirmación de transacción batch
        Core-->>UI: 14c. Respuesta con alerta de éxito y resumen de omitidos por duplicidad
        UI-->>Gestor: 15c. Actualiza Tabla Inferior de materiales asociados
    end
```

---

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 8.1 Tabla Superior: Catálogo de Materiales Disponibles (`#contTablaMaterial`)

| Columna | Etiqueta UI | Tipo de Dato | Origen / Regla |
| :--- | :--- | :--- | :--- |
| **Número** | `NÚMERO` | Numérico | Correlativo de visualización en la grilla. |
| **Código** | `CÓDIGO` | Alfanumérico | Identificador único del material en SAP / catálogo maestro. |
| **Material** | `MATERIAL` | Texto | Descripción técnica homologada del material. |
| **Costo** | `COSTO` | Moneda (`S/`) | Precio unitario vigente del preciario maestro. |
| **Tipo** | `TIPO` | Texto | Clasificación contractual: `No bucle` (TDP) o `Bucle` (Contrata). |
| **Acción** | `ACCIÓN` | Botón Icono (`+`) | Abre el modal de parámetros (`#modalCantValorPorcentual`) para ingresar cantidad y factor %. |

### 8.2 Tabla Inferior: Materiales Asociados a la Plantilla (`#contTablaKit`)

| Columna | Etiqueta UI | Tipo de Dato | Origen / Regla |
| :--- | :--- | :--- | :--- |
| **Nro** | `NRO` | Numérico | Contador correlativo de registros asociados. |
| **Código** | `CÓDIGO` | Alfanumérico | Código del material asociado al subproyecto. |
| **Material** | `MATERIAL` | Texto | Descripción del insumo. |
| **Factor Porcentual** | `FACTOR PORCENTUAL` | Porcentaje (`%`) | Porcentaje multiplicador parametrizado (modal individual). |
| **Cantidad Kit** | `CANTIDAD KIT` | Decimal | Cantidad normada por unidad de kit. |
| **Costo Material** | `COSTO MATERIAL` | Moneda (`S/`) | Costo unitario base del material. |
| **Costo Kit** | `COSTO KIT` | Moneda (`S/`) | Calculado automáticamente: `Cantidad Kit * Costo Material`. |
| **Estado** | `ESTADO` | Texto | Condición operacional (`ACTIVO` / `INACTIVO`). |
| **Acción** | `ACCIÓN` | Botón Icono (Tacho) | Dispara la modal de confirmación de desasociación (`#modalAlertaEliminar`). |

### 8.3 Panel de Carga Masiva (Pestaña `MASIVO`)

| Control UI | Tipo de Elemento | Regla y Comportamiento |
| :--- | :--- | :--- |
| **Botón “Elegir archivo”** | Selector de Archivo (`input[type="file"]`) | Admite extensiones `.xls` y `.xlsx`. Valida contenido de 2 columnas (`id_material`, `cantidad`). |
| **Botón “Aceptar”** | Botón de Acción (`#btnProcesarMasivo`) | Procesa la ingesta masiva en backend con validación bloqueante de duplicados (`RN-KIT-005`). |
| **Plantilla Descargable** | Enlace / Botón | Descarga el formato base referencial con cabeceras `id_material` y `cantidad`. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Formato de archivo Excel inválido en carga masiva | `MSG-FIJ-063` | `ERR_INVALID_FILE` | Operaciones | Rechazo de archivo y bloqueo | `"El archivo seleccionado no tiene el formato oficial requerido."` |
| Registro duplicado de material en estación | `MSG-FIJ-064` | `ERR_DUPLICATE_MATERIAL` | Calidad y Datos | Notificación de alerta | `"El material ya se encuentra asociado a la estación y subproyecto."` |
| Sesión inactiva durante la configuración | `MSG-FIJ-065` | `ERR_AUTH_TIMEOUT` | Seguridad RBAC | Redirección forzada | `"Su sesión ha expirado. Inicie sesión nuevamente."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código | Nombre de la Regla | Tipo | Descripción Operativa y Criterio de Aceptación |
| :--- | :--- | :---: | :--- |
| **`RN-KIT-001`** | **Tipología de Suministro de Material (Bucle vs. No Bucle)** | Clasificación / Gobernanza | Define la procedencia y responsabilidad de provisión del insumo:<br>• **No bucle:** Materiales adquiridos y provistos directamente por **Integratel (TDP)**.<br>• **Bucle:** Materiales que debe abastecer y colocar la propia **Empresa Colaboradora (contrata)**. Esta clasificación es de solo lectura y proviene del catálogo maestro. |
| **`RN-KIT-002`** | **Obligatoriedad Condicional de Filtros Superiores** | Control de Interfaz / Validación | Para navegar y consultar de forma referencial, los filtros de `Subproyecto` y `Estación` son opcionales. Para ejecutar cualquier operación de escritura (adición individual, eliminación o carga masiva), ambos filtros son **estrictamente obligatorios y bloqueantes**. |
| **`RN-KIT-003`** | **Cálculo Automático de Costo Kit** | Motor de Cálculo / Integridad | El sistema calcula de forma desatendida el costo total del kit en la grilla inferior:<br>$$\text{Costo Kit} = \text{Cantidad Kit} \times \text{Costo Material}$$<br>Este importe no es editable manualmente por el usuario. |
| **`RN-KIT-004`** | **Estructura Estricta de Plantilla Masiva Excel** | Formato / Interoperabilidad | La plantilla Excel para carga batch exige exactamente dos columnas: `id_material` y `cantidad`. En esta modalidad **no se utiliza ni se procesa el factor porcentual**. Archivos con columnas faltantes o sobrantes son rechazados. |
| **`RN-KIT-005`** | **Regla Bloqueante de Duplicidad en Carga Masiva** | Integridad Referencial / Bloqueante | Si el archivo Excel contiene códigos de materiales que ya fueron asociados previamente al `Subproyecto` y `Estación` seleccionados, el sistema **bloquea y rechaza la inserción de esos materiales específicos**, evitando la sobreescritura accidental y reportando la lista de items duplicados. |
| **`RN-KIT-006`** | **Habilitación Mandatoria de PO de Materiales (`PO MAT`)** | Continuidad de Negocio / Enlace | Las empresas colaboradoras únicamente podrán cargar y cotizar en sus POs de materiales aquellos ítems que se encuentren activamente asociados en la matriz de kit del subproyecto y estación correspondiente. Si un material no figura en la Tabla Inferior, la contrata no podrá seleccionarlo. |

---

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Kit de Materiales [HU-FIJ-006]
* **Propósito Operativo:** Administrar la parametrización, consulta, asignación individual y carga masiva de kits de materiales por subproyecto y estación técnica en Red Fija.
* **Criterios de Entrada (Filtros / Datos):** Sesión válida con Permiso DB `285` (Kit Planta Externa).
* **Lógica de Decisión y Reglas de Negocio:** Verificación de subproyecto y estación, validación de factores de porcentaje y costo, prevención de duplicidades y auditoría transaccional.
* **Resultado y Efecto de Negocio:** Padrón normado de kits de materiales actualizado para cálculo automatizado de requerimientos y reservas.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_plan_obra/C_kit_planta_externa.php` (`getKitPlantaExterna`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
* **Gestión de Materiales y VR:** Generación de reservas y órdenes de compra con cantidades estándar.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario: Registro Exitoso de Material en Kit**
  - *Dado* que el gestor selecciona subproyecto y estación técnica válidos.
  - *Cuando* asigna un material del catálogo y define la cantidad y factor.
  - *Entonces* el sistema valida la combinación y registra el material en el kit oficial.
