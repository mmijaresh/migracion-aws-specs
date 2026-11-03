---
flow_id: "FL-FIJ-RT-MPERMIPERFIL"
name: "Flujo Oficial de Mantenimiento de Permisos por Perfil"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-287"
    - "HU-FIJ-288"
    - "HU-FIJ-289"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "mpermiperfil"
  permission_db_id: 62
  controller: "controllers/cf_mantenimiento/C_permisos_perfil.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Permisos por Perfil (`mpermiperfil`)

> **Identificador del Flujo:** `FL-FIJ-RT-MPERMIPERFIL`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_mantenimiento/C_permisos_perfil.php`  
> **Permiso ID:** `62` | **Ruta:** `mpermiperfil`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-287`, `HU-FIJ-288`, `HU-FIJ-289`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Administrar, auditar y gobernar la **Matriz de Permisos por Perfil (`mpermiperfil`)** en el dominio de Red Fija. Este módulo centraliza las autorizaciones operativas asignadas a los perfiles de usuario del sistema (tales como *ADMINISTRADOR*, *CAP*, *SOPORTE* y roles de gestión), controlando el acceso granular a las opciones de navegación, consolas operativas y capacidades de ejecución de obra.

El módulo legacy gestiona la persistencia física de la relación entre perfiles y permisos en el repositorio relacional. En la arquitectura target de HubLean (Genesis / Spring Boot 3 con Angular 18+), esta matriz de permisos evoluciona hacia un modelo desacoplado basado en **RBAC con Scopes JWT / OAuth2 Keycloak**, garantizando inmutabilidad, control de accesos de mínimo privilegio y trazabilidad delta inalterable de auditoría.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Administrador de Seguridad (`ADMINISTRADOR`) | Soporte Operativo TI (`SOPORTE`) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Carga y Consulta de Matriz de Asignaciones** | **A / R** | C | **S** |
| **2. Alta de Nueva Asignación Perfil-Permiso** | **A / R** | I | **S** |
| **3. Modificación y Reasignación de Permisos** | **A / R** | I | **S** |
| **4. Revocación / Eliminación de Acceso de Perfil** | **A / R** | I | **S** |
| **5. Sincronización de Scopes JWT y Trazabilidad Delta** | I | I | **A / R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
* **Autenticación y Sesión Activa:** El usuario debe iniciar sesión válidamente en la plataforma con credenciales corporativas autorizadas.
* **Autorización RBAC Estricta:** El usuario debe contar con el Permiso DB `62` (`Perfil - Acceso`) asociado a su perfil operativo en el subsistema de seguridad.
* **Integridad Referencial de Catálogos:** Deben existir previamente registrados los perfiles de usuario en el catálogo maestro y los permisos operativos vigentes.

### 2.2 Catálogos de Dominio Involucrados

| N° | Catálogo de Dominio | Origen de Datos / Entidad | Alcance Operativo y de Negocio |
|:---:|:---|:---|:---|
| 01 | **Catálogo Maestro de Perfiles** | `perfil` (`getAllPerfil`) | Relación de perfiles funcionales del sistema (ej. *ADMINISTRADOR [4]*, *CAP [45]*, *SOPORTE [101]*). |
| 02 | **Catálogo de Permisos y Opciones** | `permisos` (`getAllPermisos`) | Inventario de permisos funcionales y opciones jerárquicas con identificador padre no nulo. |
| 03 | **Matriz de Asignaciones Perfil-Permiso** | `permisos_x_perfil` (`getAllPermisosPerfil`) | Registro vincular activo entre perfiles y funcionalidades autorizadas para evaluación de acceso. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Consulta y Filtrado de Asignaciones
1. **Paso 1 (Ingreso a la Consola):** El Administrador de Seguridad ingresa a la ruta `/mpermiperfil`. El sistema evalúa la posesión del Permiso DB `62`.
2. **Paso 2 (Recuperación y Renderizado):** El sistema consulta las asignaciones registradas y renderiza la tabla central (`#data-table`) desplegando el nombre del perfil, la descripción de la funcionalidad y las acciones de fila.
3. **Paso 3 (Búsqueda y Filtrado en Tiempo Real):** El usuario filtra interactivamente por texto para ubicar de manera inmediata las vinculaciones perfil-funcionalidad deseadas.

### 3.2 Operativa de Registro de Nueva Asignación
1. **Paso 1 (Apertura de Formulario):** El Administrador pulsa el comando de alta para desplegar la ventana de asignación (`#modalRegistrarPermisoPerfil`).
2. **Paso 2 (Selección de Parámetros):** El usuario selecciona en los menús desplegables el perfil destinatario (`#selectPerfil`) y la funcionalidad a conceder (`#selectPermiso`).
3. **Paso 3 (Validación de No Duplicidad y Confirmación):** Al confirmar mediante el comando de guardado (`#btnSave`), el sistema verifica de forma preventiva que la relación no se encuentre previamente asignada (`RN-FIJ-001`). Tras validar la unicidad, persiste la vinculación y refresca la grilla principal.

### 3.3 Operativa de Edición y Revocación de Accesos
1. **Paso 1 (Modificación de Asignación):** Desde la grilla principal, el usuario activa el botón de modificación en la fila deseada (`editPermisoPerfil`), visualizando la ventana de edición (`#modalEditarPermisoPerfil`) con los selectores precargados (`#selectPerfil2`, `#selectPermiso2`) para ajustar la relación.
2. **Paso 2 (Revocación / Baja de Acceso):** El Administrador presiona el comando de eliminación en la fila correspondiente (`deletePermisoPerfil`), confirmando la remoción del privilegio para el perfil seleccionado.
3. **Paso 3 (Actualización de Matriz):** El sistema actualiza el estado persistido, remueve la autorización y refresca de inmediato la visualización de la tabla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Mantenimiento de Permisos por Perfil"]
        st_start(["🟢 Inicio: Acceso a Consola Permisos por Perfil"]) --> act_cargar["📋 Cargar Consola y Matriz de Asignaciones"]
        act_cargar --> act_grilla["📊 Visualizar Grilla de Permisos por Perfil (#data-table)"]
        act_grilla --> act_decision{"❓ Acción Seleccionada por Administrador"}
    end

    subgraph sub_gestion ["2. Gestión y Transacciones de Asignación"]
        act_decision -- "Registrar Nueva Asignación" --> act_modal_reg["📝 Desplegar Formulario de Alta (#modalRegistrarPermisoPerfil)"]
        act_modal_reg --> act_sel_reg["Seleccionar Perfil (#selectPerfil) y Permiso (#selectPermiso)"]
        act_sel_reg --> val_duplicado{"❓ ¿Asignación ya existe para el perfil?"}
        val_duplicado -- "Sí" --> err_duplicado["⚠️ Notificar Asignación Preexistente (MSG-FIJ-002)"]
        val_duplicado -- "No" --> act_save_reg["💾 Confirmar Guardado de Nueva Asignación"]

        act_decision -- "Modificar Asignación Existente" --> act_modal_edit["✏️ Desplegar Formulario de Edición (#modalEditarPermisoPerfil)"]
        act_modal_edit --> act_sel_edit["Ajustar Perfil (#selectPerfil2) o Permiso (#selectPermiso2)"]
        act_sel_edit --> act_save_edit["💾 Confirmar Modificación de Asignación"]

        act_decision -- "Revocar Acceso" --> act_del["🗑️ Confirmar Revocación de Permiso en Fila"]
    end

    subgraph sub_persistencia ["3. Persistencia y Actualización de Seguridad"]
        act_save_reg --> act_persist["⚡ Persistir Cambios en Repositorio de Seguridad"]
        act_save_edit --> act_persist
        act_del --> act_persist
        act_persist --> act_refresh["🔄 Actualizar Grilla Central y Confirmar Operación"]
        act_refresh --> st_end(["🔴 Fin: Matriz de Permisos Actualizada"])
        err_duplicado --> act_sel_reg
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador de Seguridad
    participant UI as Consola Web Permisos por Perfil (v_permisos_perfil)
    participant Core as Núcleo Orquestador de Permisos (C_permisos_perfil)
    participant SecModel as Servicio de Matriz de Accesos (m_permisos_perfil)
    participant SecRepo as Repositorio de Seguridad y Permisos

    Admin->>UI: 1. Accede a Consola Permisos por Perfil (/mpermiperfil)
    UI->>Core: 2. Solicita inicialización de consola y matriz de permisos
    Core->>Core: 3. Valida Permiso DB 62 y estado de sesión
    Core->>SecModel: 4. Solicita perfiles activos, permisos y asignaciones
    SecModel->>SecRepo: 5. Consulta relaciones registradas en permisos_x_perfil
    SecRepo-->>SecModel: 6. Retorna registros de asignación vigentes
    SecModel-->>Core: 7. Retorna listas de perfiles, permisos y matriz
    Core-->>UI: 8. Renderiza consola con grilla principal (#data-table)

    alt Alta de Nueva Asignación
        Admin->>UI: 9. Solicita registrar nueva vinculación
        UI-->>Admin: 10. Despliega modal de registro (#modalRegistrarPermisoPerfil)
        Admin->>UI: 11. Selecciona Perfil (#selectPerfil) y Permiso (#selectPermiso) y pulsa Guardar
        UI->>Core: 12. Transmite solicitud de vinculación (/addPermisoPerfil)
        Core->>SecModel: 13. Verifica no duplicidad de asignación
        SecModel->>SecRepo: 14. Persiste nueva relación perfil-permiso
        SecRepo-->>SecModel: 15. Confirma persistencia exitosa
        SecModel-->>Core: 16. Retorna matriz actualizada
        Core-->>UI: 17. Refresca grilla (#data-table) y confirma guardado
    else Modificación de Asignación
        Admin->>UI: 18. Selecciona opción Editar en fila de la grilla
        UI->>Core: 19. Solicita información de asignación (/getInfoPermisoPerfil)
        Core->>SecModel: 20. Obtiene datos de la relación por identificador
        SecModel-->>Core: 21. Retorna datos de perfil y permiso
        Core-->>UI: 22. Despliega modal (#modalEditarPermisoPerfil) con datos precargados
        Admin->>UI: 23. Ajusta valores (#selectPerfil2, #selectPermiso2) y confirma
        UI->>Core: 24. Transmite orden de modificación (/editPermisoPerfil)
        Core->>SecModel: 25. Actualiza asignación en repositorio
        SecModel-->>Core: 26. Confirma actualización
        Core-->>UI: 27. Refresca grilla (#data-table) y confirma cambio
    else Revocación de Permiso
        Admin->>UI: 28. Selecciona opción Eliminar en fila de la grilla
        UI->>Core: 29. Transmite orden de revocación (/delPermisoPerfil)
        Core->>SecModel: 30. Elimina relación perfil-permiso
        SecModel-->>Core: 31. Confirma revocación
        Core-->>UI: 32. Remueve fila de la grilla (#data-table) y notifica al usuario
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#data-table` | Grilla Central | Endpoint `mpermiperfil` / `getAllPermisosPerfil` | Despliega columnas Perfil, Permiso y Acciones (Editar/Eliminar) con paginación y búsqueda |
| `#modalRegistrarPermisoPerfil` | Ventana Modal | Formulario de Alta | Contenedor emergente para la creación de nuevas asignaciones perfil-permiso |
| `#selectPerfil` | Menú Desplegable | Catálogo `perfil` (`getAllPerfil`) | Selector obligatorio del perfil funcional a configurar |
| `#selectPermiso` | Menú Desplegable | Catálogo `permisos` (`getAllPermisos`) | Selector obligatorio del permiso o funcionalidad a conceder |
| `#btnSave` | Botón de Acción | Disparador de Guardado | Valida selección no vacía y dispara el proceso de alta |
| `#modalEditarPermisoPerfil` | Ventana Modal | Formulario de Edición | Contenedor emergente para modificar una asignación existente |
| `#selectPerfil2` | Menú Desplegable | Catálogo `perfil` (`getAllPerfil`) | Selector del perfil destinatario en modalidad de edición |
| `#selectPermiso2` | Menú Desplegable | Catálogo `permisos` (`getAllPermisos`) | Selector de la funcionalidad modificada en modalidad de edición |
| `.btn-warning` (Editar) | Botón en Fila | Acción de Fila Grilla | Carga datos de la relación en el formulario modal de edición |
| `.btn-danger` (Eliminar) | Botón en Fila | Acción de Fila Grilla | Dispara la confirmación y revocación del acceso para el perfil |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Intento de acceso sin Permiso DB 62 o sesión no autenticada | `MSG-FIJ-001` | Redirección de autenticación | Seguridad / Gestión de Accesos | Bloqueo de acceso y redirección inmediata a la pantalla de autenticación | Redirección obligatoria a inicio de sesión seguro |
| Intento de registrar una relación perfil-permiso preexistente | `MSG-FIJ-002` | `cant >= 1` (`validaPermisoPerfil`) | Operaciones / Administración de Usuarios | Bloqueo de inserción duplicada | `"La asignación de permiso seleccionada ya se encuentra registrada para este perfil."` |
| Fallo en la inserción durante el alta de asignación | `MSG-FIJ-003` | `Error al Insertar createPermisoPerfil` | Soporte Técnico / Plataforma | Captura de excepción y reversión | `"Error al Insertar createPermisoPerfil"` |
| Fallo en la actualización durante la edición de asignación | `MSG-FIJ-004` | `Error al editar permiso por perfil` | Soporte Técnico / Plataforma | Captura de excepción y reversión | `"Error al editar permiso por perfil"` |
| Fallo en la remoción durante la eliminación de asignación | `MSG-FIJ-005` | `Error al editar permiso por perfil` | Soporte Técnico / Plataforma | Captura de excepción y reversión | `"Error al editar permiso por perfil"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Control de Acceso RBAC y Scopes JWT):** La gestión de la matriz de permisos exige de manera obligatoria la posesión del Permiso DB `62` (`Perfil - Acceso`) en el perfil del usuario autenticado. En la arquitectura target se valida el scope JWT correspondiente (`fija:admin:permissions`).
* **RN-GLO-002 (Auditoría y Trazabilidad Delta de Accesos):** Toda operación de alta, modificación o revocación de permisos sobre perfiles debe registrar una estampa inmutable de auditoría con identificador de usuario, marca temporal y detalle de la modificación efectuada.
* **RN-FIJ-001 (Unicidad y No Duplicidad de Asignaciones):** Una funcionalidad o permiso operativo no puede ser asignado en más de una ocasión a un mismo perfil funcional. El sistema debe validar preventivamente la inexistencia de duplicados antes de persistir.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Exploración de la Matriz de Permisos por Perfil [HU-FIJ-287]
* **Propósito Operativo:** Proveer la interfaz central `/mpermiperfil` para la visualización tabular completa de las asignaciones activas entre perfiles funcionales y permisos del sistema, permitiendo la búsqueda interactiva, filtrado y auditoría de privilegios asignados.
* **Criterios de Entrada:** Usuario autenticado con rol de Administrador y Permiso DB `62` activo.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación mandatoria de Permiso DB `62` (`RN-GLO-001`). Si no cuenta con el permiso, redirecciona a la pantalla de autenticación.
  - Carga y renderizado de la grilla principal `#data-table` con las columnas Perfil, Permiso y Acciones.
* **Resultado y Efecto de Negocio:** Visibilidad integral e inmediata de las autorizaciones operativas otorgadas en la plataforma.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_permisos_perfil.php` (`index`, `makeHTMLTablaCentral`).

#### Capacidad 2: Asignación y Alta de Permisos a Perfiles [HU-FIJ-288]
* **Propósito Operativo:** Permitir la concesión de nuevos permisos y opciones funcionales a perfiles existentes mediante formulario modal asistido con validación de no duplicidad.
* **Criterios de Entrada:** Selección obligatoria de un perfil funcional (`#selectPerfil`) y un permiso activo (`#selectPermiso`) desde `#modalRegistrarPermisoPerfil`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Comprobación preventiva de duplicidad de la relación perfil-permiso (`RN-FIJ-001` mediante consulta de existencia).
  - En caso de preexistencia, impide el guardado y notifica al usuario (`MSG-FIJ-002`).
  - Si la relación es nueva, persiste el registro y genera la traza delta de auditoría (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Otorgamiento formal del privilegio operativo al perfil destinatario y actualización instantánea de la grilla.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_permisos_perfil.php` (`createPermisoPerfil`, `validaPermisoPerfil`).

#### Capacidad 3: Edición y Revocación de Privilegios por Perfil [HU-FIJ-289]
* **Propósito Operativo:** Facilitar el mantenimiento dinámico de la matriz de accesos permitiendo la reasignación de permisos existentes y la revocación segura de funcionalidades sobre perfiles.
* **Criterios de Entrada:** Selección de la acción Editar o Eliminar sobre una fila específica de la grilla `#data-table`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Para edición: precarga los selectores `#selectPerfil2` y `#selectPermiso2` en `#modalEditarPermisoPerfil`, validando consistencia antes de actualizar.
  - Para eliminación: solicita confirmación de revocación y ejecuta la baja de la relación en el repositorio de seguridad.
  - Ambas acciones registran evento de trazabilidad inmutable en la bitácora (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Ajuste o deshabilitación inmediata del acceso funcional para los usuarios asociados al perfil gestionado.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_mantenimiento/C_permisos_perfil.php` (`getInfoPermisoPerfil`, `editPermisoPerfil`, `delPermisoPerfil`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las asignaciones y revocaciones gestionadas en este módulo determinan directamente la visibilidad de los árboles de navegación, el acceso a consolas transaccionales y la capacidad de ejecución de tareas operativas para todos los usuarios activos en los módulos de Red Fija y HubLean.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path - HU-FIJ-287):** *Dado que* un Administrador con Permiso DB `62` accede a `/mpermiperfil`, *cuando* la pantalla inicializa, *entonces* el sistema despliega la grilla central con la totalidad de asignaciones perfil-permiso registradas y habilita los controles de gestión.
* **Escenario de Excepción / Bloqueo (HU-FIJ-288):** *Dado que* el Administrador intenta registrar una relación permiso-perfil que ya se encuentra activa, *cuando* confirma el guardado, *entonces* el sistema bloquea la transacción y notifica la existencia previa de la asignación.
* **Escenario Operativo de Revocación (HU-FIJ-289):** *Dado que* el Administrador selecciona revocar un permiso asignado a un perfil, *cuando* confirma la orden de eliminación, *entonces* el sistema elimina la vinculación, actualiza la matriz en base de datos y refresca la grilla visible.
