---
flow_id: FLUJO-SIT-CTRL-001
name: Flujo Oficial de Gestión de Catálogo Maestro de Controladores de Red Móvil (BSC / RNC)
domain: sites_inventory
application: Sites Inventory / Cell Inventory
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue Móvil / Soporte Administrador (Usuario RBAC)
  - Microfrontend Angular (Módulo Cell Inventory)
  - Backend ms-cell-inventory (Spring Boot 3 en AWS)
  - Base de Datos cell_inventory_db_dev (PostgreSQL Aurora)
---

# Flujo Oficial de Gestión de Catálogo Maestro de Controladores de Red Móvil (BSC / RNC)

> **Identificador del Flujo:** `FLUJO-SIT-CTRL-001`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Módulo Funcional:** Cell Inventory / Catálogos Técnicos de Radiodifusión / `CONTROLADORES` (URL base: `/cell-inventory/controllers/`)  
> **Microservicio Destino:** `ms-cell-inventory`  
> **Base de Datos:** `cell_inventory_db_dev` (Tabla maestra: `controladores` / `cat_controladores`)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Estandarizar el ciclo de vida operativo y técnico para la consulta, alta individual y múltiple dinámica, y edición de controladores de red celular (BSC para GSM/2G y RNC para UMTS/3G), asegurando la integridad, unicidad y disponibilidad inmediata de estos equipos para su vinculación lógica a celdas y sectores móviles en el ámbito nacional.

### 1.2 Alcance
El flujo abarca las siguientes operaciones del submódulo `CONTROLADORES`:
1. **Visualización y Consulta:** Búsqueda por coincidencia parcial y paginación determinista (`HU-SIT-040`).
2. **Creación Individual y Múltiple Dinámica:** Alta de uno o N controladores en lote atómico mediante modal interactivo (`HU-SIT-041`).
3. **Edición Individual:** Modificación de atributos de controladores existentes con validación de no colisión (`HU-SIT-042`).
4. **Alimentación de Catálogo Maestro:** Exposición reactiva de controladores activos para formularios de celdas (`HU-SIT-013`) y cargas masivas (`HU-SIT-017` a `HU-SIT-032`).

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Despliegue Móvil | Administrador TI / Soporte | Frontend Angular (UI) | ms-cell-inventory | DB Aurora |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Acceso a Catálogo de Controladores** | **R** | **A** | C | I | I |
| **Búsqueda y Navegación Paginada (`HU-SIT-040`)** | **R** | **A** | C | **R** | C |
| **Disparo de Creación (`CREAR CONTROLADOR`)** | **R** | **A** | C | - | - |
| **Adición / Eliminación Dinámica de Filas** | **R** | **A** | **A / R** | - | - |
| **Validación Preventiva en Cliente (Obligatoriedad / Unicidad)** | - | - | **A / R** | - | - |
| **Validación Backend (RBAC, Unicidad Global, Sanitización)** | - | - | I | **A / R** | C |
| **Persistencia Transaccional `@Transactional`** | - | - | I | **A / R** | **R** |
| **Notificación Toast y Refresco Reactivo (`Total N`)** | I | I | **A / R** | I | I |

---

## 2. Diagrama de Proceso E2E (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_usuario ["1. Gestor de Despliegue Móvil / Administrador"]
        start_node(["🟢 Inicio: Módulo Cell Inventory"])
        act_nav["📋 Navegación: CELL INVENTORY > CONTROLADORES<br>(URL: /cell-inventory/controllers/)"]
        act_grid["📋 Visualizar Grilla Maestra de Controladores<br>(Filtro Nombre, Paginación, Total 181)"]
        decision_opcion{"¿Qué operación<br>desea ejecutar?"}
        act_click_crear["🔘 Clic en botón 'CREAR CONTROLADOR'"]
        act_modal_interact["📝 Diligenciar campo 'Nombre controlador'<br>en fila inicial"]
        decision_agregar{"¿Desea registrar más<br>controladores en lote?"}
        act_click_agregar["🔘 Clic en botón 'AGREGAR'"]
        act_fill_nueva_fila["📝 Ingresar nombre en nueva fila"]
        decision_eliminar{"¿Requiere descartar<br>alguna fila?"}
        act_click_trash["🗑️ Clic en icono papelera de fila"]
        act_click_guardar["🔘 Clic en botón 'GUARDAR'"]
    end

    subgraph sub_frontend ["2. Microfrontend Angular (Cell Inventory)"]
        val_rbac_view{"¿Posee permiso<br>Visualizar controladores?"}
        render_grid["🖥️ Renderizar tabla de 10 registros y contador"]
        val_rbac_create{"¿Posee permiso<br>Crear controladores (ID 119)?"}
        render_modal["🪟 Desplegar modal 'CREAR CONTROLADOR(ES)'<br>(1 fila vacía, AGREGAR, papelera, GUARDAR)"]
        add_row["➕ Insertar nueva fila editable al final de la lista"]
        remove_row["➖ Remover fila seleccionada de la lista en memoria"]
        val_front_empty{"¿Todas las filas tienen<br>nombre diligenciado?<br>(RN-SIT-212)"}
        val_front_dupl{"¿Existen nombres duplicados<br>entre las filas del modal?<br>(RN-SIT-214)"}
        show_val_error["⚠️ Resaltar campo con error y emitir mensaje<br>(MSG-SIT-ERR-149 o MSG-SIT-ERR-150)"]
        send_req["📤 Enviar payload POST /api/v1/controllers/batch<br>con lista de nombres trim/uppercase"]
        handle_resp["🔔 Desplegar Toast de Éxito (MSG-SIT-SUC-016)<br>y cerrar modal automáticamente"]
        refresh_grid["🔄 Refrescar grilla y actualizar paginador<br>(Total 183 con nuevos registros)"]
        end_node(["🔴 Fin: Controladores dados de alta"])
    end

    subgraph sub_backend ["3. Microservicio ms-cell-inventory (Spring Boot 3)"]
        val_jwt_create{"¿Token JWT válido y claim<br>crear_controladores?<br>(RN-SIT-206)"}
        val_format{"¿Nombres cumplen longitud y<br>formato alfanumérico?<br>(RN-SIT-216)"}
        val_db_unique{"¿Nombres son únicos en catálogo maestro?<br>(LOWER(TRIM(nombre)))<br>(RN-SIT-215)"}
        tx_insert["💾 Ejecutar @Transactional INSERT<br>para todos los controladores del lote<br>(RN-SIT-217)"]
        resp_201["📥 Responder HTTP 201 Created"]
        resp_409["❌ Responder HTTP 409 Conflict<br>(MSG-SIT-ERR-151)"]
        resp_400["❌ Responder HTTP 400 Bad Request<br>(MSG-SIT-ERR-153)"]
        resp_403["❌ Responder HTTP 403 Forbidden<br>(MSG-SIT-ERR-145)"]
    end

    start_node --> act_nav
    act_nav --> val_rbac_view
    val_rbac_view -- "Sí" --> render_grid
    val_rbac_view -- "No" --> end_node
    render_grid --> act_grid
    act_grid --> decision_opcion
    decision_opcion -- "Crear" --> val_rbac_create
    val_rbac_create -- "Autorizado" --> act_click_crear
    val_rbac_create -- "No autorizado" --> act_grid
    act_click_crear --> render_modal
    render_modal --> act_modal_interact
    act_modal_interact --> decision_agregar
    decision_agregar -- "Sí" --> act_click_agregar
    act_click_agregar --> add_row
    add_row --> act_fill_nueva_fila
    act_fill_nueva_fila --> decision_eliminar
    decision_agregar -- "No" --> decision_eliminar
    decision_eliminar -- "Sí" --> act_click_trash
    act_click_trash --> remove_row
    remove_row --> decision_agregar
    decision_eliminar -- "No" --> act_click_guardar
    act_click_guardar --> val_front_empty
    val_front_empty -- "No (vacío)" --> show_val_error
    show_val_error --> act_modal_interact
    val_front_empty -- "Sí (válido)" --> val_front_dupl
    val_front_dupl -- "Sí (duplicado)" --> show_val_error
    val_front_dupl -- "No (únicos)" --> send_req
    send_req --> val_jwt_create
    val_jwt_create -- "No" --> resp_403
    val_jwt_create -- "Sí" --> val_format
    val_format -- "Inválido" --> resp_400
    val_format -- "Válido" --> val_db_unique
    val_db_unique -- "Existe en BD" --> resp_409
    val_db_unique -- "No existe" --> tx_insert
    tx_insert --> resp_201
    resp_201 --> handle_resp
    handle_resp --> refresh_grid
    refresh_grid --> end_node
```

---

## 3. Especificación Detallada de las Fases Operativas

### Fase 1: Disparo e Inicialización del Modal (`CREAR CONTROLADOR(ES)`)
1. El usuario hace clic en el botón fucsia de cabecera `CREAR CONTROLADOR`.
2. El sistema valida los permisos RBAC (`RN-SIT-206`) y levanta el componente modal centrado.
3. El modal se inicializa en estado limpio con una única fila editable (`Nombre controlador`), un botón de eliminación por papelera, el subtítulo `Controladores` con su botón `AGREGAR`, y el botón principal `GUARDAR` (`RN-SIT-213`).

### Fase 2: Gestión Dinámica de Filas
1. **Adición de Filas:** Cada clic en `AGREGAR` inserta una nueva fila editable al final del listado.
2. **Remoción de Filas:** Cada clic en la papelera remueve exclusivamente dicha fila de la colección en memoria sin alterar las demás.
3. **Condición de Borde:** Si el usuario elimina filas hasta quedar una sola, el campo permanece visible para evitar que el formulario quede sin ningún input editable.

### Fase 3: Validación Preventiva en Cliente (Frontend)
1. Al hacer clic en `GUARDAR`, se aplican las siguientes comprobaciones síncronas:
   - **Obligatoriedad y Limpieza:** Se verifica que ninguna fila esté en blanco o contenga solo espacios (`RN-SIT-212`). Si falla, se muestra `MSG-SIT-ERR-149`.
   - **Unicidad Intra-Modal:** Se verifica que no se repitan nombres entre las filas (`RN-SIT-214`). Si hay duplicados, se muestra `MSG-SIT-ERR-150`.
   - **Cardinalidad:** Debe existir al menos un controlador válido (`controladores.length >= 1`).

### Fase 4: Validación y Persistencia Atómica en Backend
1. El microservicio valida claims de autorización (`RN-SIT-206`).
2. Se validan sintaxis y longitudes (`RN-SIT-216`).
3. Se verifica unicidad insensible a mayúsculas/minúsculas en base de datos (`RN-SIT-215`). Si existe colisión, se retorna `MSG-SIT-ERR-151`.
4. Se ejecuta la inserción atómica `@Transactional` (`RN-SIT-217`).

### Fase 5: Retroalimentación y Refresco Reactivo
1. Ante éxito (`HTTP 201`), se despliega la notificación toast `MSG-SIT-SUC-016` (*"Controlador(es) guardado exitosamente"*).
2. El modal se cierra automáticamente y reinicia su estado.
3. La grilla principal actualiza su consulta inmediatamente en segundo plano, mostrando los nuevos registros al inicio y actualizando el contador total (ej: `Total 183`).

---

## 4. Reglas de Negocio Oficiales Vinculadas

| Regla | Nombre de la Regla | Propósito y Tipo |
| :--- | :--- | :--- |
| **`RN-SIT-206`** | Control de Acceso y Autorización Granular en Catálogo de Controladores (RBAC) | Seguridad y autorización para visualización, creación (ID 119) y edición. |
| **`RN-SIT-212`** | Obligatoriedad y Limpieza del Nombre de Controlador en Creación | Validación obligatoria de campo no vacío con trim preventivo. |
| **`RN-SIT-213`** | Cardinalidad Mínima y Gestión Dinámica de Filas en Modal | Gestión interactiva de adición/eliminación de filas en el modal. |
| **`RN-SIT-214`** | Unicidad Intra-Petición de Controladores en el Modal | Validación de cliente que impide nombres repetidos en el mismo lote. |
| **`RN-SIT-215`** | Unicidad Global en Catálogo Maestro de Controladores | Validación estricta case-insensitive contra la base de datos de controladores. |
| **`RN-SIT-216`** | Restricciones de Formato, Longitud y Sanitización de Nombres de Controladores | Validación de nomenclatura técnica (máx. 50 caracteres alfanuméricos). |
| **`RN-SIT-217`** | Atomicidad Transaccional, Notificación y Refresco Reactivo en Creación | Persistencia all-or-nothing, toast de éxito y actualización de la grilla principal. |

---

## 5. Catálogo de Mensajes Asociados

| Código | Tipo | Texto Oficial | Contexto |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-SUC-016`** | Éxito (Toast) | `Controlador(es) guardado exitosamente` | Notificación superior flotante al completar el registro satisfactorio. |
| **`MSG-SIT-ERR-145`** | Error (403) | `No cuenta con los permisos necesarios para crear controladores.` | Bloqueo por falta de permiso `Crear controladores` (ID 119). |
| **`MSG-SIT-ERR-149`** | Validación | `El nombre del controlador es obligatorio.` | Error en línea al enviar campos vacíos o con solo espacios. |
| **`MSG-SIT-ERR-150`** | Validación | `No puede ingresar nombres de controladores duplicados en el mismo registro.` | Error en línea al repetir nombres en el modal interactivo. |
| **`MSG-SIT-ERR-151`** | Conflicto (409) | `El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema.` | Rechazo backend por existencia previa en base de datos. |
| **`MSG-SIT-ERR-152`** | Error (500) | `Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente.` | Notificación ante falla imprevista o caída de conexión. |
| **`MSG-SIT-ERR-153`** | Validación (400)| `El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).` | Rechazo por formato incorrecto o exceso de longitud. |
| **`MSG-SIT-CNF-008`** | Confirmación | `¿Está seguro de que desea salir? Se perderán los controladores no guardados.` | Diálogo modal al pulsar cerrar (X) con texto escrito. |
