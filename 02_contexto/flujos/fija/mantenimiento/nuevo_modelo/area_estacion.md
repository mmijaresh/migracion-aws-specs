---
flow_id: "FL-FIJ-MANT-AREA_ESTACION"
name: "Consola de Mantenimiento de Estación y Área"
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
  labels: ["fija", "mantenimiento", "area_estacion"]
  child_stories:
    - "HU-FIJ-EST-01"
    - "HU-FIJ-EST-02"
    - "HU-FIJ-EST-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "EstacionArea"
  permission_db_id: 51
  controller: "controllers/cf_areaEstacion/C_areaEstacion.php"
  method: "index"
  tables_read:
    - "estacionarea"
    - "estacion"
    - "area"
  tables_write:
    - "estacionarea"
    - "estacion"
    - "area"
  views:
    - "vf_areaEstacion/v_areaEstacion"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Estación y Área (`EstacionArea`)

> **Identificador del Flujo:** `FL-FIJ-MANT-AREA_ESTACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Ruta HTTP Oficial:** `EstacionArea`  
> **Controlador Backend:** `controllers/cf_areaEstacion/C_areaEstacion.php`  
> **Vista de Interfaz:** `views/vf_areaEstacion/v_areaEstacion.php`  
> **Modelo SQL:** `models/mf_areaEstacion/M_areaEstacion.php`  
> **Permiso DB:** `51` (`Area & Estación`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-EST-01`, `HU-FIJ-EST-02`, `HU-FIJ-EST-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El flujo de **Mantenimiento de Estación y Área** (`EstacionArea`) administra el modelo tripartito de parametrización operativa y presupuestal para el despliegue de infraestructura en Red Fija:
1. **Vinculación Estación & Área:** Relaciona las estaciones técnicas operativas con las áreas presupuestales habilitadas para la liquidación y valorización de mano de obra y materiales.
2. **Catálogo Maestro de Estaciones:** Gobierna la tipología estandarizada de estaciones operativas de red (ej. Coaxial, Diseño, Fibra Óptica, Planta Externa, Planta Interna).
3. **Catálogo Maestro de Áreas Técnicas:** Administra las especialidades funcionales y categorías de liquidación técnica presupuestal (ej. Mano de Obra, Materiales, Diseños, Calibración).

Su propósito de negocio es normar la matriz de vinculación técnica y las tipificaciones maestras que sustentan la emisión de Órdenes de Servicio (PO) y expedientes técnicos en Red Fija, garantizando la consistencia contable en la imputación de costos en los contratos de ejecución.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `51` y renderizado de las tres grillas maestras en sus correspondientes pestañas funcionales.
- **Fin del Flujo:** Confirmación y persistencia atómica de una nueva estación, área o vinculación operativa, con actualización reactiva de las grillas de consulta.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Administrador TDP [ADMINISTRADOR] | Soporte Operativo [SOPORTE] | Gestor de Red Fija [GESTOR] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de Catálogos y Vinculaciones** | **A / R** | **R** | **R** | **S** (Valida Sesión y Carga Grillas) |
| **2. Alta y Modificación de Vinculación Estación-Área** | **A / R** | **C** | **I** | **R** (Valida Parámetros y Persiste) |
| **3. Alta y Actualización de Estación Operativa** | **A / R** | **C** | **I** | **R** (Verifica Unicidad y Guarda) |
| **4. Alta y Actualización de Área Técnica y Tipo** | **A / R** | **C** | **I** | **R** (Verifica Unicidad y Guarda) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 51` (`Area & Estación`).
- **Permiso Agrupador Padre:** `ID: 241` (`Nuevo Modelo`).
- **Módulo Funcional:** `ID: 4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `ADMINISTRADOR` (Perfil Administrador TDP): Control integral de administración de catálogos y vinculaciones.
  - `TI_SOPORTE` (Perfil Soporte Operativo): Verificación técnica y asistencia operativa.
  - `GESTOR` (Perfil Gestor de Red Fija): Consulta de parámetros para homologación de partidas y liquidación.

---

## 2. Precondiciones y Catálogos de Dominio

Para operar satisfactoriamente en el módulo `EstacionArea`, deben cumplirse obligatoriamente las siguientes precondiciones:

1. **Autenticación y Permiso RBAC:** El usuario debe poseer sesión activa y contar con el Permiso DB `51` habilitado en el módulo de Mantenimiento (`ID_MODULO: 4`).
2. **Unicidad de Nomenclatura:** Tanto las estaciones como las áreas técnicas deben poseer descripciones unívocas en el sistema, impidiendo denominaciones duplicadas.
3. **Catálogo Maestro de Estaciones Técnicas:**

| N° | Estación Operativa | Alcance y Descripción Funcional |
|:---:|:---|:---|
| 01 | `COAXIAL` | Red de distribución y acometida HFC tradicional. |
| 02 | `FO` / `FIBRA OPTICA` | Tendido, conectorización y empalmes de redes ópticas FTTH/FTTO. |
| 03 | `DISENO` | Elaboración de planos técnicos, ingeniería de detalle y factibilidad de red. |
| 04 | `PLANTA EXTERNA` | Obra civil, canalizaciones, postes, cámaras y tendido de cableado exterior. |
| 05 | `PLANTA INTERNA` | Equipamiento central, racks, ODFs y adecuaciones de sala técnica. |
| 06 | `PERMISOS` / `LICENCIAS` | Gestiones administrativas ante municipalidades y entidades públicas. |
| 07 | `ENERGIA` | Sistemas de respaldo, rectificadores, tableros y acometidas eléctricas. |

4. **Catálogo Maestro de Áreas y Tipologías Funcionales:**

| N° | Área Técnica | Tipo de Área | Alcance Funcional |
|:---:|:---|:---|:---|
| 01 | `MANO DE OBRA (MO)` | `MO` | Cuadrillas técnicas de instalación, tendido y fusión de red. |
| 02 | `MATERIALES (MAT)` | `MAT` | Suministro de cables, ferretería, conectores y elementos pasivos. |
| 03 | `INGENIERIA Y DISENO` | `DIS` | Valorización de servicios de cálculo y planos constructivos. |
| 04 | `CALIBRACION / CERTIFICACION` | `MO` | Pruebas de reflectometría OTDR y certificación de enlaces. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola organiza su operatoria mediante tres pestañas funcionales independientes:

### 3.1 Pestaña 1: Operativa de Vinculación Estación & Área (`#estacionArea`)
1. **Acceso y Renderizado:** Al activar la pestaña `ESTACION & AREA`, el sistema despliega la grilla `#data-table` con las duplas vigentes de Estación y Área técnica.
2. **Asociación de Nueva Vinculación:** El operador acciona el botón `.btnAgregarEstacionArea`, desplegando el diálogo modal `#modalRegistrarEstacionArea`. Selecciona la estación en `#selectEstacion` y el área técnica en `#selectArea`. Al pulsar guardar `#btnSave`, el sistema valida la combinación, persiste la relación y refresca la grilla `#data-table`.
3. **Edición de Vinculación:** El operador pulsa el botón de edición en la fila correspondiente, recuperando la relación actual mediante `#modalEditarEstacionArea`. Modifica la estación (`#selectEstacion3`) o el área (`#selectArea3`) y pulsa `#btnEditEstacionArea` para consolidar los cambios en el catálogo.

### 3.2 Pestaña 2: Operativa del Catálogo Maestro de Estaciones (`#estacion`)
1. **Acceso y Renderizado:** Al seleccionar la pestaña `ESTACION`, el sistema muestra la grilla `#data-table2` con la totalidad de estaciones operativas registradas.
2. **Alta de Nueva Estación:** El operador pulsa `.btnAgregarEstacion` para abrir `#modalRegistrarEstacion`. Ingresa la denominación en `#txtEstacion`. El sistema comprueba de forma asíncrona la no duplicidad del código o descripción. Al confirmar mediante `#btnSave`, la estación queda creada y disponible para vinculaciones.
3. **Modificación de Estación:** El operador pulsa editar en la grilla, desplegando `#modalEditarEstacion`. Modifica la denominación en `#txtEstacion2` y confirma con `#btnEditEstacion`.

### 3.3 Pestaña 3: Operativa del Catálogo Maestro de Áreas Técnicas (`#area`)
1. **Acceso y Renderizado:** Al seleccionar la pestaña `AREA`, el sistema carga la grilla `#data-table3` con las áreas técnicas y su categoría funcional asociada (`tipoArea`).
2. **Alta de Nueva Área Técnica:** El operador pulsa `AGREGAR AREA` para desplegar `#modalRegistrarArea`. Ingresa la descripción en `#txtArea` y selecciona la tipología funcional en `#selectTipoArea`. El sistema valida la no existencia previa de la denominación. Al confirmar con `#btnSave`, se registra la nueva área y se recarga la tabla.
3. **Modificación de Área y Tipo:** El operador pulsa editar en la grilla, abriendo `#modalEditarAREA`. Actualiza el nombre en `#txtArea2` y la tipología en `#selectTipoArea2`, confirmando con `#btnEditArea`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Mantenimiento Estación y Área"]
        st_start(["🟢 Inicio: Acceso a Consola Mantenimiento Estación"]) --> act_verificar_permiso["🔐 Validar Permiso DB 51 y Sesión Activa"]
        act_verificar_permiso --> gw_perm{"❓ ¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["🔴 Bloqueo: Redirección Inmediata a Login"]
        gw_perm -->|Sí| act_load_tabs["📊 Cargar Consola con Tres Pestañas Operativas"]
        act_load_tabs --> act_tab_choice{"❓ ¿Pestaña Funcional Seleccionada?"}
    end

    subgraph sub_est_area ["2. Gestión de Vinculación Estación & Área"]
        act_tab_choice -->|Pestaña Estación y Área| act_grid_ea["📋 Desplegar Grilla de Relaciones (#data-table)"]
        act_grid_ea --> gw_accion_ea{"❓ ¿Acción Solicitada?"}
        gw_accion_ea -->|Nueva Vinculación| act_modal_new_ea["📝 Abrir Modal Registro (#modalRegistrarEstacionArea)"]
        act_modal_new_ea --> act_save_new_ea["💾 Asociar Estación y Área (#btnSave)"]
        gw_accion_ea -->|Editar Vinculación| act_modal_edit_ea["📝 Abrir Modal Edición (#modalEditarEstacionArea)"]
        act_modal_edit_ea --> act_save_edit_ea["💾 Actualizar Parámetros de Vinculación (#btnEditEstacionArea)"]
    end

    subgraph sub_estacion ["3. Catálogo Maestro de Estaciones"]
        act_tab_choice -->|Pestaña Estaciones| act_grid_e["📋 Desplegar Catálogo de Estaciones (#data-table2)"]
        act_grid_e --> gw_accion_e{"❓ ¿Acción sobre Estaciones?"}
        gw_accion_e -->|Nueva Estación| act_modal_new_e["📝 Abrir Modal Registro (#modalRegistrarEstacion)"]
        act_modal_new_e --> gw_val_e{"❓ ¿Denominación de Estación Única?"}
        gw_val_e -->|Duplicada| act_err_e["🔔 Notificar Denominación Existente"]
        gw_val_e -->|Conforme| act_save_new_e["💾 Registrar Estación en Catálogo (#btnSave)"]
        gw_accion_e -->|Editar Estación| act_modal_edit_e["📝 Abrir Modal Edición (#modalEditarEstacion)"]
        act_modal_edit_e --> act_save_edit_e["💾 Actualizar Estación (#btnEditEstacion)"]
    end

    subgraph sub_area ["4. Catálogo Maestro de Áreas Técnicas"]
        act_tab_choice -->|Pestaña Áreas| act_grid_a["📋 Desplegar Catálogo de Áreas (#data-table3)"]
        act_grid_a --> gw_accion_a{"❓ ¿Acción sobre Áreas?"}
        gw_accion_a -->|Nueva Área| act_modal_new_a["📝 Abrir Modal Registro (#modalRegistrarArea)"]
        act_modal_new_a --> gw_val_a{"❓ ¿Denominación de Área Única?"}
        gw_val_a -->|Duplicada| act_err_a["🔔 Notificar Denominación Existente"]
        gw_val_a -->|Conforme| act_save_new_a["💾 Registrar Área y Tipo (#btnSave)"]
        gw_accion_a -->|Editar Área| act_modal_edit_a["📝 Abrir Modal Edición (#modalEditarAREA)"]
        act_modal_edit_a --> act_save_edit_a["💾 Actualizar Área y Tipo (#btnEditArea)"]
    end

    subgraph sub_cierre ["5. Cierre y Actualización"]
        act_save_new_ea & act_save_edit_ea & act_save_new_e & act_save_edit_e & act_save_new_a & act_save_edit_a --> act_refresh["🔄 Actualizar Grilla Correspondiente y Notificar Conforme"]
        act_refresh --> st_end(["🔴 Fin: Operación Finalizada Conforme"])
        st_denied --> st_end
        act_err_e --> act_modal_new_e
        act_err_a --> act_modal_new_a
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador TDP
    participant UI as Consola Web (v_areaEstacion)
    participant Core as Núcleo HubLean
    participant Repo as Repositorio de Datos (estacionarea / estacion / area)

    Admin->>UI: 1. Accede a /EstacionArea
    UI->>Core: 2. Solicita inicialización de consola con credenciales
    Core->>Core: 3. Evalúa Permiso DB 51 en módulo de Mantenimiento
    Core->>Repo: 4. Consulta catálogos de estaciones, áreas y vinculaciones
    Repo-->>Core: 5. Retorna colecciones estructuradas
    Core-->>UI: 6. Renderiza consola y grillas (#data-table, #data-table2, #data-table3)

    alt Gestión de Vinculación Estación & Área
        Admin->>UI: 7a. Pulsa botón de agregar vinculación
        UI-->>Admin: 8a. Despliega modal de vinculación (#modalRegistrarEstacionArea)
        Admin->>UI: 9a. Selecciona estación (#selectEstacion), área (#selectArea) y confirma (#btnSave)
        UI->>Core: 10a. Envía solicitud de vinculación con identificadores
        Core->>Repo: 11a. Inserta relación en tabla estacionarea
        Repo-->>Core: 12a. Confirma persistencia conforme
        Core-->>UI: 13a. Refresca grilla de vinculaciones (#data-table)
        UI-->>Admin: 14a. Notifica operación exitosa y cierra modal
    else Alta de Estación Operativa
        Admin->>UI: 7b. Pulsa botón de agregar estación
        UI-->>Admin: 8b. Despliega modal de registro (#modalRegistrarEstacion)
        Admin->>UI: 9b. Ingresa denominación (#txtEstacion) y confirma (#btnSave)
        UI->>Core: 10b. Envía solicitud de registro de estación
        Core->>Repo: 11b. Comprueba unicidad de descripción en catálogo
        alt Descripción Disponible
            Core->>Repo: 12b. Inserta nueva estación en tabla estacion
            Repo-->>Core: 13b. Confirma inserción exitosa
            Core-->>UI: 14b. Refresca grilla de estaciones (#data-table2)
            UI-->>Admin: 15b. Cierra modal y muestra confirmación
        else Descripción Duplicada
            Core-->>UI: 12b_alt. Retorna alerta preventiva (MSG-FIJ-004)
            UI-->>Admin: 13b_alt. Mantiene modal abierta para subsanar
        end
    else Alta de Área Técnica
        Admin->>UI: 7c. Pulsa botón de agregar área
        UI-->>Admin: 8c. Despliega modal de registro (#modalRegistrarArea)
        Admin->>UI: 9c. Ingresa nombre (#txtArea), selecciona tipología (#selectTipoArea) y confirma (#btnSave)
        UI->>Core: 10c. Envía solicitud de creación de área técnica
        Core->>Repo: 11c. Comprueba no duplicidad de denominación en tabla area
        alt Nombre Disponible
            Core->>Repo: 12c. Inserta registro en tabla area
            Repo-->>Core: 13c. Confirma persistencia conforme
            Core-->>UI: 14c. Refresca grilla de áreas (#data-table3)
            UI-->>Admin: 15c. Cierra modal y muestra confirmación
        else Nombre Duplicado
            Core-->>UI: 12c_alt. Notifica observación preventiva (MSG-FIJ-005)
            UI-->>Admin: 13c_alt. Mantiene modal abierta para corrección
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grillas Principales de Navegación

| Componente UI | Selector ID | Tipo de Control | Origen y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Grilla Estación & Área** | `#data-table` | Tabla DataTable | Presenta vinculaciones vigentes: `ESTACION`, `AREA` y acción de edición. |
| **Grilla de Estaciones** | `#data-table2` | Tabla DataTable | Despliega catálogo maestro: `Estacion` y control de modificación. |
| **Grilla de Áreas Técnicas** | `#data-table3` | Tabla DataTable | Despliega catálogo maestro: `Area`, `Tipo Area` y acción de edición. |

### 5.2 Formularios, Controles y Ventanas Modales

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Modal Alta Estación-Área** | `#modalRegistrarEstacionArea` | Ventana Modal | Formulario para asociar estación y área técnica. |
| **Modal Edición Estación-Área**| `#modalEditarEstacionArea` | Ventana Modal | Modifica la vinculación entre estación y área técnica. |
| **Selector Estación (Alta Rel)** | `#selectEstacion` | Dropdown Select | Selección de la estación técnica para la vinculación. |
| **Selector Área (Alta Rel)** | `#selectArea` | Dropdown Select | Selección del área presupuestal para la vinculación. |
| **Selector Estación (Edit Rel)** | `#selectEstacion3` | Dropdown Select | Modificación de la estación técnica vinculada. |
| **Selector Área (Edit Rel)** | `#selectArea3` | Dropdown Select | Modificación del área presupuestal vinculada. |
| **Botón Guardar Vinculación** | `#btnEditEstacionArea` | Botón Primario | Persiste los cambios de la relación Estación & Área. |
| **Modal Alta Estación** | `#modalRegistrarEstacion` | Ventana Modal | Formulario para registrar una nueva estación operativa. |
| **Modal Edición Estación** | `#modalEditarEstacion` | Ventana Modal | Formulario para actualizar la denominación de estación. |
| **Input Estación (Alta)** | `#txtEstacion` | Campo Texto | Captura el nombre descriptivo de la nueva estación. |
| **Input Estación (Edit)** | `#txtEstacion2` | Campo Texto | Actualiza el nombre descriptivo de la estación seleccionada. |
| **Botón Guardar Estación** | `#btnEditEstacion` | Botón Primario | Confirma la actualización de la estación técnica. |
| **Modal Alta Área** | `#modalRegistrarArea` | Ventana Modal | Formulario para dar de alta una nueva área técnica. |
| **Modal Edición Área** | `#modalEditarAREA` | Ventana Modal | Formulario para actualizar el área y su tipo funcional. |
| **Input Área (Alta)** | `#txtArea` | Campo Texto | Captura la denominación de la nueva área técnica. |
| **Selector Tipo Área (Alta)** | `#selectTipoArea` | Dropdown Select | Define la tipología funcional del área (MO, MAT, etc.). |
| **Input Área (Edit)** | `#txtArea2` | Campo Texto | Actualiza el nombre del área técnica seleccionada. |
| **Selector Tipo Área (Edit)** | `#selectTipoArea2` | Dropdown Select | Modifica la categoría funcional asignada al área. |
| **Botón Guardar Área** | `#btnEditArea` | Botón Primario | Confirma la persistencia de cambios del área técnica. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario expirada o inexistente | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos | Bloqueo de acceso y redirección forzada a inicio de sesión | "Su sesión ha expirado, ingrese nuevamente." |
| Falla al registrar vinculación Estación & Área en base de datos | `MSG-FIJ-002` | `ERR_INSERT_EST_AREA` | Gestión de Datos | Notificación de error y mantenimiento de formulario abierto | "Error al Insertar createEstacion" |
| Falla al modificar vinculación Estación & Área en base de datos | `MSG-FIJ-003` | `ERR_UPDATE_EST_AREA` | Gestión de Datos | Notificación de observación técnica en modal | "Error al Insertar ModificarAreaEstacion" |
| Denominación de estación preexistente en el catálogo maestro | `MSG-FIJ-004` | `ERR_DUPLICATE_ESTACION` | Validación Funcional | Notificación preventiva impidiendo el alta duplicada | "Código o denominación de estación ya registrado, ingrese otro." |
| Denominación de área técnica preexistente en el catálogo | `MSG-FIJ-005` | `ERR_DUPLICATE_AREA` | Validación Funcional | Notificación preventiva impidiendo el alta duplicada | "Código o denominación de área ya registrado, ingrese otro." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola `/EstacionArea` requiere sesión activa y asignación del Permiso DB `51` bajo el módulo de Mantenimiento (`4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda creación o actualización en las tablas de estaciones, áreas y vinculaciones debe asentar el usuario ejecutor y marca temporal en los registros del sistema.
- **RN-FIJ-001 (Integridad Territorial y Parametrización de Red):** La vinculación Estación & Área establece la compatibilidad técnica requerida para la liquidación de partidas de obra y la configuración de presupuestos en los proyectos de Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Vinculación y Parametrización de Estación y Área Técnica [HU-FIJ-EST-01]
* **Propósito Operativo:** Administrar la matriz relacional de compatibilidad entre estaciones técnicas operativas y áreas presupuestales de liquidación, permitiendo consultar, asociar y actualizar las combinaciones vigentes.
* **Criterios de Entrada:** Selección de estación en `#selectEstacion` y área técnica en `#selectArea` dentro de los formularios modales correspondientes, con Permiso DB `51`.
* **Lógica de Decisión y Reglas de Negocio:** Valida la obligatoriedad de ambos selectores, comprueba la no existencia de una vinculación previa idéntica (`RN-FIJ-001`), almacena el registro en el repositorio relacional `estacionarea` y actualiza reactivamente la grilla `#data-table`.
* **Resultado y Efecto de Negocio:** Matriz de compatibilidad actualizada para respaldar la imputación presupuestal y liquidación técnica en Órdenes de Servicio (PO).
* 📌 *Traza Legacy de Verificación:* Endpoints `EstacionArea`, `AddEstacionArea`, `getInfoEstacionArea` y `editEstacionArea` en `controllers/cf_areaEstacion/C_areaEstacion.php` (`index()`, `createEstacionArea()`, `getInfoEstacionArea()`, `editEstacionArea()`).

#### Capacidad 2: Administración del Catálogo Maestro de Estaciones Operativas [HU-FIJ-EST-02]
* **Propósito Operativo:** Proveer la administración integral del catálogo maestro de estaciones técnicas de Red Fija, incluyendo alta de nuevas tipologías, verificación preventiva de duplicidad y modificación de denominaciones.
* **Criterios de Entrada:** Formulario modal `#modalRegistrarEstacion` o `#modalEditarEstacion` con parámetro descriptivo `#txtEstacion` / `#txtEstacion2`.
* **Lógica de Decisión y Reglas de Negocio:** Verifica de forma asíncrona la no duplicidad de la estación (`existeCodigoEstacion`), valida longitud y caracteres válidos, persiste la entidad en la tabla `estacion` y refresca la grilla `#data-table2`.
* **Resultado y Efecto de Negocio:** Estaciones operativas homologadas y disponibles para la asignación de obras, proyectos y actividades técnicas.
* 📌 *Traza Legacy de Verificación:* Endpoints `validCodestacion`, `AddEstacion`, `getInfoEsta` y `editEstacion` en `controllers/cf_areaEstacion/C_areaEstacion.php` (`existeCodigoEstacion()`, `createEstacion()`, `getInfoEstacion()`, `editEstacion()`).

#### Capacidad 3: Administración del Catálogo Maestro de Áreas Técnicas y Tipologías [HU-FIJ-EST-03]
* **Propósito Operativo:** Administrar las especialidades funcionales y categorías presupuestales de liquidación técnica (Mano de Obra, Materiales, Diseños), garantizando su unicidad y tipificación formal.
* **Criterios de Entrada:** Formulario `#modalRegistrarArea` o `#modalEditarAREA` con campos de nombre `#txtArea` / `#txtArea2` y selector de tipo de área `#selectTipoArea` / `#selectTipoArea2`.
* **Lógica de Decisión y Reglas de Negocio:** Valida de forma asíncrona la unicidad del área técnica (`existeCodigoArea`), comprueba la selección obligatoria de tipología funcional, persiste el registro en la tabla `area` y refresca la grilla `#data-table3`.
* **Resultado y Efecto de Negocio:** Catálogo de áreas presupuestales estructurado para la imputación homogénea de recursos en los contratos de ejecución.
* 📌 *Traza Legacy de Verificación:* Endpoints `validCodArea`, `AddArea`, `getInfoArea` y `editArea` en `controllers/cf_areaEstacion/C_areaEstacion.php` (`existeCodigoArea()`, `createArea()`, `getInfoArea()`, `editArea()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Emisión de Órdenes de Servicio (PO):** La disponibilidad de estaciones y áreas vinculadas condiciona la generación de partidas y presupuestos para contratas.
2. **Configuración de Proyectos y Subproyectos:** Los módulos de alta de proyectos consumen el catálogo de estaciones para delimitar las fases técnicas autorizadas.
3. **Liquidación y Auditoría de Obra:** Las áreas técnicas categorizan los conceptos facturables (Mano de Obra vs Materiales) en las bandejas de certificación.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Conforme de Catálogos y Vinculaciones (Happy Path)**
  * **Dado que** el Administrador TDP cuenta con sesión activa y Permiso DB `51`,
  * **Cuando** accede a la consola mediante la ruta `EstacionArea`,
  * **Entonces** el sistema valida el permiso y despliega en tres pestañas las grillas `#data-table`, `#data-table2` y `#data-table3` con sus registros correspondientes.

* **Escenario 2: Vinculación Exitosa de Estación y Área**
  * **Dado que** el operador abre el formulario `#modalRegistrarEstacionArea`,
  * **Cuando** selecciona una estación técnica en `#selectEstacion`, un área técnica en `#selectArea` y pulsa `#btnSave`,
  * **Entonces** el sistema persiste la relación en base de datos, cierra la ventana modal y refresca la grilla `#data-table`.

* **Escenario 3: Bloqueo Preventivo ante Denominación Duplicada de Estación**
  * **Dado que** el operador intenta registrar una estación con un nombre preexistente en el catálogo,
  * **Cuando** acciona el botón de confirmación `#btnSave`,
  * **Entonces** el sistema impide la creación, mantiene la ventana modal abierta y presenta la notificación `MSG-FIJ-004`.

* **Escenario 4: Registro Conforme de Nueva Área Técnica**
  * **Dado que** el operador completa `#modalRegistrarArea` con un nombre único y selecciona su tipo funcional,
  * **Cuando** pulsa el botón guardar `#btnSave`,
  * **Entonces** el sistema almacena el registro en el catálogo de áreas, actualiza la grilla `#data-table3` y notifica confirmación de éxito.
