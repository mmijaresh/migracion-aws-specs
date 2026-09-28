---
flow_id: FLUJO-SIT-CODIGOS-SIMILARES
name: Flujo Oficial de Gestión y Vinculación de Códigos Únicos Similares con Jerarquía Principal
domain: sites_inventory
application: Site Inventory / Plan de Obras
version: 1.0.0
status: APROBADO
participants:
  - Gestor de Despliegue Móvil / Homologación de Accesos
  - Plataforma Web Sites Inventory (Frontend Angular)
  - Microservicio ms-sites-inventory (Backend Spring Boot / Aurora PostgreSQL)
---

# Flujo Oficial de Gestión y Vinculación de Códigos Únicos Similares con Jerarquía Principal

> **Identificador del Flujo:** `FLUJO-SIT-CODIGOS-SIMILARES`  
> **Dominio de Negocio:** `sites_inventory` (`site`)  
> **Sistema Orquestador:** `Sites Inventory` / `Plan de Obras` (`ms-sites-inventory`)  
> **Historia de Usuario Asociada:** `HU-SIT-010`  
> **Reglas de Negocio Oficiales:** [`RN-SIT-063` a `RN-SIT-071`, `RN-SIT-083`](../../../01_glosario/reglas_negocio/sites_inventory.md)  
> **Catálogo de Mensajes:** [`MSG-SIT-SUC-001`, `MSG-SIT-SUC-004`, `MSG-SIT-ERR-061..063`, `MSG-SIT-CNF-003`, `MSG-SIT-CNF-005`](../../../01_glosario/dominios/sites_inventory.md)

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gobernar el ciclo de vinculación, agrupación y asignación de jerarquía rectora entre códigos únicos homónimos o similares en el inventario activo de sitios, garantizando que el nodo designado como "Principal" concentre el tráfico operativo y la condición activa, mientras que los nodos secundarios pasen de forma atómica a condición inactiva e inoperativa para evitar duplicidades de inventario.

### 1.2 Alcance
Aplica al **Gestor de Despliegue Móvil** y al **Gestor de Homologación de Accesos** con el permiso explícito `Editar codigos unicos similares` (`RN-SIT-070`), sobre la grilla general de Códigos Únicos (`/uniquecodes`) y el modal de edición de atributos (`HU-SIT-004`).

### 1.3 Matriz RACI

| Actividad Operativa | Gestor Autorizado | Frontend (Angular) | Backend (ms-sites-inventory) | Base de Datos (Aurora) |
| :--- | :---: | :---: | :---: | :---: |
| **Búsqueda y selección de código en grilla** | **A / R** | C | I | I |
| **Apertura de modal "Editar Código"** | **A / R** | **A / R** | C | I |
| **Activación de switch "Codigo único similar"** | **A / R** | **A / R** | I | I |
| **Configuración de switch "Principal"** | **A / R** | **A / R** | I | I |
| **Búsqueda y selección en multiselect** | **A / R** | **A / R** | C | I |
| **Validación de reglas anti-colisión y auto-exclusión** | I | **A / R** | **A / R** | C |
| **Desactivación de switch (Desvinculación de cluster)** | **A / R** | **A / R** | I | I |
| **Confirmación de alerta de desvinculación (MSG-SIT-CNF-005)** | **A / R** | **A / R** | I | I |
| **Confirmación de modal de impacto en cascada** | **A / R** | **A / R** | I | I |
| **Persistencia transaccional de cluster y cascada** | I | I | **A / R** | **A / R** |
| **Renderizado de badges en grilla y detalle** | I | **A / R** | C | I |

---

## 2. Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph SG_UI ["1. Interfaz de Usuario (Sites Inventory)"]
        start_node(["🟢 Inicio: Gestión de Códigos Similares"])
        step_grid["📋 Ubicar Código Único en Grilla (/uniquecodes)"]
        step_menu["📋 Menú (...) -> Seleccionar 'Editar código único'"]
        step_modal["📋 Modal 'EDITAR CÓDIGO ÚNICO [CÓDIGO]' (Pestaña Resumen)"]
        step_toggle_sim["🔘 Activar Switch 'Codigo único similar' (ON)"]
        step_role_config{"¿Definir como Principal?"}
        step_set_principal["🔘 Activar Switch 'Principal' (ON)"]
        step_set_secundario["🔘 Dejar Switch 'Principal' (OFF)"]
        step_select_sim["📋 Seleccionar Códigos Únicos en Multiselect"]
        step_click_save["🖱️ Clic en Botón 'GUARDAR'"]
        step_confirm_modal{"¿Es Principal = ON?"}
        step_show_confirm["⚠️ Diálogo de Confirmación (MSG-SIT-CNF-003)"]
        step_accept_confirm["🖱️ Aceptar Confirmación"]
        step_render_badges["🏷️ Renderizar Badges en Grilla (Azul = Principal / Outline = Secundario)"]
        end_node(["🔴 Fin: Códigos Similares Guardados"])
    end

    subgraph SG_VALIDATION ["2. Validaciones Frontend y Backend"]
        val_rbac{"¿Tiene permiso 'Editar codigos unicos similares'?"}
        val_not_allowed["⛔ Ocultar controles o Bloquear (MSG-SIT-ERR-009)"]
        val_not_empty{"¿Selector tiene al menos 1 código?"}
        val_err_empty["⛔ Bloquear con MSG-SIT-ERR-063"]
        val_self{"¿Código seleccionado == Código en edición?"}
        val_err_self["⛔ Bloquear con MSG-SIT-ERR-062"]
        val_existing_group{"¿Código seleccionado pertenece a otro grupo?"}
        val_err_group["⛔ Bloquear con MSG-SIT-ERR-061"]
    end

    subgraph SG_BACKEND ["3. Backend (ms-sites-inventory / Aurora DB)"]
        srv_tx_start["⚙️ Iniciar Transacción ACID"]
        srv_persist_rel["⚙️ Guardar Relación Bidireccional de Grupo"]
        srv_cascade_update["⚙️ Cascada: Set Estado=INACTIVO, Operatividad=INOPERATIVO a Secundarios"]
        srv_audit["⚙️ Registrar Auditoría Transaccional"]
        srv_commit["⚙️ Commit Transaccional y Emisión MSG-SIT-SUC-004"]
    end

    start_node --> step_grid
    step_grid --> step_menu
    step_menu --> val_rbac
    val_rbac -- "No" --> val_not_allowed
    val_rbac -- "Sí" --> step_modal

    step_modal --> step_toggle_sim
    step_toggle_sim --> step_role_config
    step_role_config -- "Sí (ON)" --> step_set_principal
    step_role_config -- "No (OFF)" --> step_set_secundario

    step_set_principal --> step_select_sim
    step_set_secundario --> step_select_sim

    step_select_sim --> val_self
    val_self -- "Sí" --> val_err_self
    val_self -- "No" --> val_existing_group
    val_existing_group -- "Sí" --> val_err_group
    val_existing_group -- "No" --> step_click_save

    step_click_save --> val_not_empty
    val_not_empty -- "Vacío" --> val_err_empty
    val_not_empty -- "Válido" --> step_confirm_modal

    step_confirm_modal -- "Sí (Principal)" --> step_show_confirm
    step_confirm_modal -- "No (Secundario)" --> srv_tx_start

    step_show_confirm --> step_accept_confirm
    step_accept_confirm --> srv_tx_start

    srv_tx_start --> srv_persist_rel
    srv_persist_rel --> srv_cascade_update
    srv_cascade_update --> srv_audit
    srv_audit --> srv_commit

    srv_commit --> step_render_badges
    step_render_badges --> end_node
```

---

## 3. Descripción Funcional de las Fases del Proceso

### Fase 1: Acceso y Evaluación de Permisos
1. El usuario accede a la grilla general de Códigos Únicos (`/uniquecodes`).
2. Despliega el menú contextual de tres puntos (`...`) de la fila y selecciona **"Editar código único"**.
3. El frontend valida el scope en el token JWT (`RN-SIT-070`):
   - Si cuenta con `Editar codigos unicos similares`, habilita la interacción sobre la sección de similares.
   - De lo contrario, los controles se visualizan en solo lectura o se ocultan.

### Fase 2: Configuración del Grupo y Jerarquía
1. En la pestaña **Resumen**, sección **ESTACIÓN GENERAL**, el usuario enciende el switch **"Codigo único similar"** (`ON`).
2. Se despliegan dinámicamente:
   - **Switch "Principal":** Define si el código en edición es el nodo rector (`RN-SIT-065`).
   - **Selector predictivo múltiple "Código único":** Permite escribir para recibir sugerencias coincidentes.
3. El sistema aplica en tiempo real:
   - **Auto-exclusión (`RN-SIT-063`):** No muestra el código en edición en la lista de resultados (`MSG-SIT-ERR-062`).
   - **Exclusión de grupos preexistentes (`RN-SIT-064`):** Filtra códigos asignados a otros grupos (`MSG-SIT-ERR-061`).
4. **Desvinculación Explícita de Cluster (`RN-SIT-083`):**
   - Si el código ya formaba parte de una agrupación y el usuario desactiva el switch **"Codigo único similar"** (`OFF`), el frontend intercepta la acción y despliega el modal de confirmación `MSG-SIT-CNF-005` (*"¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."*).
   - Si el usuario cancela, el switch vuelve a `ON` y se preserva el grupo.
   - Si el usuario confirma, el switch pasa a `OFF`, se ocultan los selectores dependientes y se prepara la desvinculación transaccional.

### Fase 3: Validación y Confirmación de Cascada
1. Al presionar **"GUARDAR"**, el sistema evalúa la configuración:
   - Si el switch está en `ON`, valida que exista al menos un código vinculado (`RN-SIT-071` / `MSG-SIT-ERR-063`).
   - Si el switch **"Principal"** está activo: despliega el modal de advertencia `MSG-SIT-CNF-003` informando que los códigos secundarios pasarán a estado **Inactivo** y operatividad **Inoperativo** (`RN-SIT-066`).
2. El usuario confirma la acción requerida.

### Fase 4: Persistencia y Actualización de Vistas
1. El backend persiste la vinculación o desvinculación de forma atómica y bidireccional (`RN-SIT-068`, `RN-SIT-083`).
2. Si se designó principal, actualiza los estados de los secundarios a Inactivo / Inoperativo (`RN-SIT-066`).
3. Emite la notificación Toast de confirmación (`MSG-SIT-SUC-001`: *"El código unico se ha actualizado correctamente."* o `MSG-SIT-SUC-004`).
4. La grilla principal y la ficha de detalle actualizan la visualización de la columna **"Código Únicos"** con los badges correspondientes (`RN-SIT-069`):
   - Código Principal: Badge con fondo azul sólido.
   - Códigos Secundarios: Badge transparente con contorno outline neutro.
   - Código Desvinculado: Se remueve del agrupamiento visual en la grilla y el detalle.

