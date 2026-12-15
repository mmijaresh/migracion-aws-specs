---
flow_id: FLUJO-SIT-EDICION-REUBICACION
name: Flujo Oficial de Edición Individual de Código Único para Asociación de Reubicación de Sitio
domain: sites_inventory
application: Site Inventory / Plan de Obras
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue Móvil / Reubicador
  - Plataforma Web Sites Inventory Frontend
  - Microservicio Backend
---

# Flujo Oficial de Edición Individual de Código Único para Asociación de Reubicación de Sitio

> **Identificador del Flujo:** `FLUJO-SIT-EDICION-REUBICACION`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Sites Inventory` / `Plan de Obras` (`ms-sites-inventory`)  
> **Historia de Usuario Asociada:** `HU-SIT-011`  
> **Reglas de Negocio Oficiales:** [`RN-SIT-072` a `RN-SIT-077`, `RN-SIT-084`](../../01_glosario/reglas_negocio/sites_inventory.md)  
> **Catálogo de Mensajes:** [`MSG-SIT-SUC-001`, `MSG-SIT-SUC-005`, `MSG-SIT-ERR-064..067`, `MSG-SIT-CNF-004`, `MSG-SIT-CNF-006`, `MSG-SIT-INF-007`](../../01_glosario/dominios/sites_inventory.md)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Formalizar la secuencia operativa y el comportamiento del sistema durante la edición individual de un código único receptor para marcarlo como reubicación y asociarle el código único del sitio anterior que está siendo reemplazado, así como el flujo de desasociación explícita (apagado del switch `Reubicación`), garantizando la trazabilidad cruzada, la transición automática e inmediata del código anterior a condición inactiva e inoperativa, la preservación de dicho estado ante desvinculaciones y la integridad transaccional del inventario sin duplicidades operativas.

### 1.2 Alcance
Aplica al **Gestor de Despliegue Móvil** (`DESPLIEGUE_MOVIL_GESTOR`) y al **Reubicador** con los permisos explícitos `Editar Codigo Unico` y `Editar Codigo Unico Anterior` (`RN-SIT-077`), sobre la grilla general de Códigos Únicos (`/uniquecodes`) y el modal de edición de atributos (`HU-SIT-004` / `HU-SIT-011`).

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Autorizado | Frontend (Angular) | Backend (ms-sites-inventory) | Base de Datos (Aurora) |
| :--- | :---: | :---: | :---: | :---: |
| **Búsqueda y selección de código receptor en grilla** | **A / R** | C | I | I |
| **Apertura de modal "Editar Código"** | **A / R** | **A / R** | C | I |
| **Activación de switch "Reubicación" (ON)** | **A / R** | **A / R** | I | I |
| **Búsqueda predictiva de código anterior** | **A / R** | **A / R** | C | I |
| **Validación de anti-autorreferencia y anti-colisión** | I | **A / R** | **A / R** | C |
| **Confirmación de diálogo modal de cascada (MSG-SIT-CNF-004)** | **A / R** | **A / R** | I | I |
| **Persistencia transaccional ACID de reubicación** | I | I | **A / R** | **A / R** |
| **Inactivación e inoperatividad automática del anterior**| I | I | **A / R** | **A / R** |
| **Despliegue de etiqueta de trazabilidad en anterior** | I | **A / R** | C | I |
| **Desactivación de switch "Reubicación" (OFF)** | **A / R** | **A / R** | I | I |
| **Confirmación modal de desvinculación (MSG-SIT-CNF-006)** | **A / R** | **A / R** | I | I |
| **Persistencia de desvinculación y preservación inactiva** | I | I | **A / R** | **A / R** |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph SG_UI ["1. Interfaz de Usuario (Sites Inventory)"]
        start_node(["🟢 Inicio: Edición y Asociación de Reubicación"])
        step_grid["📋 Ubicar Código Único Receptor en Grilla (/uniquecodes)"]
        step_menu["📋 Menú (...) -> Seleccionar 'Editar código único'"]
        step_modal["📋 Modal 'EDITAR CÓDIGO ÚNICO [CÓDIGO]' (Pestaña Resumen)"]
        decision_mode{"¿Acción sobre Switch 'Reubicación'?"}
        
        step_toggle_reub["🔘 Activar Switch 'Reubicación' (ON)"]
        step_show_selector["👁️ Despliegue Dinámico de Selector 'Código unico (Anterior)'"]
        step_search_ant["🔍 Escribir en Autocomplete y Seleccionar Código Anterior"]
        step_click_save["🖱️ Clic en Botón Primario 'GUARDAR'"]
        step_show_confirm["⚠️ Diálogo de Confirmación (MSG-SIT-CNF-004)"]
        step_accept_confirm["🖱️ Aceptar Confirmación"]

        step_toggle_off["🔘 Desactivar Switch 'Reubicación' (OFF)"]
        step_modal_desv["⚠️ Modal Alerta y Confirmación (MSG-SIT-CNF-006)"]
        step_confirm_desv["🖱️ Aceptar Desvinculación y Clic en 'GUARDAR'"]
        
        step_refresh_views["🔄 Actualizar Grilla Principal y Fichas Técnicas"]
        end_node(["🔴 Fin: Transacción Consolidada"])
    end

    subgraph SG_VALIDATION ["2. Validaciones Frontend y Backend"]
        val_rbac{"¿Posee roles y permisos 'Editar Codigo Unico' + 'Editar Codigo Unico Anterior'?"}
        val_not_allowed["⛔ Bloquear o Mostrar Solo Lectura (MSG-SIT-ERR-009)"]
        val_req_anterior{"¿Selector 'Código unico (Anterior)' contiene valor válido?"}
        val_err_req["⛔ Bloquear Guardado (MSG-SIT-ERR-064)"]
        val_self{"¿Código anterior == Código receptor en edición?"}
        val_err_self["⛔ Bloquear: Autorreferencia Prohibida (MSG-SIT-ERR-065)"]
        val_prev_reub{"¿Código anterior ya fue reubicado previamente?"}
        val_err_prev["⛔ Bloquear: Código ya Reubicado (MSG-SIT-ERR-066)"]
    end

    subgraph SG_BACKEND ["3. Backend (ms-sites-inventory / Aurora DB)"]
        srv_tx_start["⚙️ Iniciar Transacción ACID"]
        srv_persist_rec["⚙️ Actualizar Código Receptor: Asociar codigo_unico_anterior"]
        srv_cascade_ant["⚙️ Actualizar Código Anterior: Estado=INACTIVO, Operatividad=INOPERATIVO"]
        srv_label_ant["⚙️ Asociar codigo_unico_reubicado en Código Anterior"]
        srv_audit["⚙️ Registrar Auditoría Transaccional Inmutable"]
        srv_commit["⚙️ Commit Transaccional y Emisión MSG-SIT-SUC-005"]
        srv_rollback["❌ Rollback Transaccional (MSG-SIT-ERR-067)"]

        srv_tx_desv["⚙️ Iniciar Transacción ACID Desvinculación"]
        srv_clear_rec["⚙️ Actualizar Receptor: codigo_unico_anterior = NULL"]
        srv_clear_ant["⚙️ Actualizar Anterior: codigo_unico_reubicado = NULL (Preserva INACTIVO/INOPERATIVO)"]
        srv_commit_desv["⚙️ Commit y Emisión MSG-SIT-SUC-001"]
    end

    start_node --> step_grid
    step_grid --> step_menu
    step_menu --> val_rbac
    val_rbac -- "No" --> val_not_allowed
    val_rbac -- "Sí" --> step_modal

    step_modal --> decision_mode
    decision_mode -- "Asociar Reubicación (ON)" --> step_toggle_reub
    decision_mode -- "Desasociar (OFF)" --> step_toggle_off

    step_toggle_reub --> step_show_selector
    step_show_selector --> step_search_ant

    step_search_ant --> val_self
    val_self -- "Sí" --> val_err_self
    val_self -- "No" --> val_prev_reub
    val_prev_reub -- "Sí" --> val_err_prev
    val_prev_reub -- "No" --> step_click_save

    step_click_save --> val_req_anterior
    val_req_anterior -- "Vacío" --> val_err_req
    val_req_anterior -- "Válido" --> step_show_confirm

    step_show_confirm --> step_accept_confirm
    step_accept_confirm --> srv_tx_start

    srv_tx_start --> srv_persist_rec
    srv_persist_rec --> srv_cascade_ant
    srv_cascade_ant --> srv_label_ant
    srv_label_ant --> srv_audit
    srv_audit --> srv_commit
    srv_cascade_ant -. "Fallo" .-> srv_rollback

    srv_commit --> step_refresh_views

    step_toggle_off --> step_modal_desv
    step_modal_desv -- "Confirmar" --> step_confirm_desv
    step_confirm_desv --> srv_tx_desv
    srv_tx_desv --> srv_clear_rec
    srv_clear_rec --> srv_clear_ant
    srv_clear_ant --> srv_commit_desv
    srv_commit_desv --> step_refresh_views

    step_refresh_views --> end_node
```

---

## 3. Descripción Funcional de las Fases del Proceso

### Fase 1: Identificación y Acceso al Código Receptor
1. El gestor con rol `DESPLIEGUE_MOVIL_GESTOR` o `Reubicador` accede a la grilla general de Códigos Únicos (`/uniquecodes`).
2. Mediante el buscador o filtros dinámicos, localiza el código único receptor vigente (ej: `UC00254`) en condición `Activo` y `Operativo`.
3. Despliega el menú contextual de acciones (`...`) de la fila y selecciona **"Editar Código"** / **"Editar código único"**.
4. El sistema valida los permisos RBAC (`RN-SIT-077`):
   - Con permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`, habilita la edición completa incluyendo la sección de reubicación.
   - De carecer del permiso de código anterior, el control de reubicación se mantiene bloqueado o en modo solo lectura (`MSG-SIT-ERR-009`).

### Fase 2: Habilitación de Reubicación y Búsqueda Predictiva
1. El modal interactivo **"EDITAR CÓDIGO ÚNICO"** se abre en la pestaña **Resumen**, sección **ESTACIÓN GENERAL**.
2. Por defecto, el switch interactivo **"Reubicación"** se encuentra en estado inactivo (`OFF`).
3. El usuario activa el switch **"Reubicación"** (`ON`):
   - Inmediatamente, la interfaz renderiza de forma reactiva el campo selector predictivo **"Código unico (Anterior)"** (`RN-SIT-072`).
4. El usuario escribe los primeros caracteres del código a sustituir (ej: `uc00253`):
   - El sistema realiza una consulta debounce y despliega sugerencias de autocompletado en tiempo real.
   - Aplica filtro de anti-autorreferencia (`RN-SIT-073`): excluye al propio código en edición (`UC00254`).
   - Aplica filtro anti-colisión (`RN-SIT-074`): excluye códigos que ya figuren como sitio anterior reubicado en otra relación.
5. El usuario selecciona el código coincidente deseado (`UC00253`).

### Fase 3: Validación y Confirmación de Impacto en Cascada
1. El usuario hace clic en el botón primario **"GUARDAR"** al pie del modal.
2. El sistema valida la obligatoriedad estricta del código anterior (`RN-SIT-072` / `MSG-SIT-ERR-064`).
3. El sistema presenta el diálogo modal interactivo de confirmación `MSG-SIT-CNF-004`:
   > *"¿Está seguro de asociar el código único {codigo_anterior} como sitio anterior reubicado? Esta acción cambiará automáticamente su estado a Inactivo e Inoperativo."*
4. El usuario acepta la confirmación para proceder con la transacción.

### Fase 4: Persistencia Transaccional y Efectos Posteriores
1. El backend (`ms-sites-inventory`) inicia una transacción atómica (`RN-SIT-075`):
   - **En Sitio Receptor (`UC00254`):** Persiste `codigo_unico_anterior = 'UC00253'`. Mantiene `estado_global = 'ACTIVO'` y `operatividad_global = 'OPERATIVO'`.
   - **En Sitio Anterior (`UC00253`):** Actualiza `estado_global = 'INACTIVO'` y `operatividad_global = 'INOPERATIVO'`, y registra `codigo_unico_reubicado = 'UC00254'`.
   - **En Auditoría:** Registra la transacción con usuario, timestamp y valores cruzados.
   - Ejecuta commit y emite notificación Toast de éxito `MSG-SIT-SUC-005`.
   - En caso de excepción, ejecuta rollback completo emitiendo `MSG-SIT-ERR-067`.
2. **Visualización Posterior en Pantalla (`RN-SIT-076`):**
   - En la grilla principal `/uniquecodes`, el registro `UC00253` se actualiza mostrando inmediatamente semáforo rojo (`Inactivo`) y switch apagado (`Inoperativo`).
   - Al consultar o editar la ficha técnica del código anterior `UC00253`, en la sección ESTACIÓN GENERAL se muestra el microtexto informativo fijo: `"Codigo único reubicado en: UC00254"` (`MSG-SIT-INF-007`) situado sobre el switch `Reubicación` (que permanece en `OFF` y deshabilitado).

### Fase 5: Desasociación de Reubicación (OFF) y Preservación de Estado Inactivo/Inoperativo (`RN-SIT-084`)
1. **Detección de Reubicación Preexistente:** Si un gestor autorizado con permisos RBAC (`RN-SIT-077`) abre el modal de edición de un código receptor que ya tiene asignada una reubicación previa (`UC00254` con anterior `UC00253`).
2. **Apagado del Switch:** El usuario conmuta el switch interactivo "Reubicación" a estado inactivo (`OFF`).
3. **Intervención Preventiva (Modal de Confirmación y Alerta):** El frontend intercepta inmediatamente la acción y despliega el diálogo modal interactivo `MSG-SIT-CNF-006`:
   > *"El código único {codigo_anterior} ya no se encuentra reubicado en el código único {codigo_receptor}."*
4. **Decisión del Usuario:**
   - **Cancelar:** El switch retorna automáticamente a su estado `ON`, preservando la selección del código anterior.
   - **Confirmar:** El switch queda en `OFF`, se oculta y limpia el selector de código anterior.
5. **Persistencia Transaccional al Guardar:** Al pulsar el botón primario "GUARDAR", el backend ejecuta de forma atómica:
   - **En Sitio Receptor (`UC00254`):** Actualiza `codigo_unico_anterior = NULL`.
   - **En Sitio Anterior (`UC00253`):** Actualiza `codigo_unico_reubicado = NULL` y remueve la etiqueta informativa de trazabilidad (`MSG-SIT-INF-007`). El switch "Reubicación" en dicho sitio vuelve a quedar habilitado en estado `OFF`.
   - **Preservación Inmutable de Estados (No Reactivación Automática):** El código anterior `UC00253` **permanece en `Estado Global = INACTIVO` y `Operatividad Global = INOPERATIVO`**. El sistema bajo ninguna circunstancia lo restaura automáticamente a condición activa ni operativa.
   - **Reactivación Manual:** Si la operación técnica requiere que `UC00253` vuelva a operar o cursar tráfico, un gestor debe acceder de forma manual al formulario de edición individual de dicho código (`HU-SIT-004`) y encender explícitamente sus switches respectivos.
   - Emite notificación de éxito Toast `MSG-SIT-SUC-001` (*"El código unico se ha actualizado correctamente."*).

