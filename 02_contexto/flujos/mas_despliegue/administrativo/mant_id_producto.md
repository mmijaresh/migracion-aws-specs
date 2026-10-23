---
flow_id: "FLUJO-MAS-ADM-PRE-ID-PRODUCTO"
name: "Flujo Administrativo: Presupuesto - Mantenimiento ID Producto (CAPEX y OPEX)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-071"
    - "HU-MAS-072"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-001"
    - "HU-MAS-ADM-009"
legacy_trace:
  route: "getMantIdProducto"
  permission_db_id: 343
  controller: "controllers/cf_adm_sbe/C_mant_id_producto.php"
  view: "views/vf_adm_sbe/v_mant_id_producto.php"
  module_js:
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Mantenimiento ID Producto (CAPEX y OPEX)

> **Identificador:** `FLUJO-MAS-ADM-PRE-ID-PRODUCTO`  
> **Propósito Operativo:** Administrar y custodiar el catálogo de Identificadores de Producto (ID Producto) para la tipificación técnica y contable de obras en Más Despliegue. Este flujo gobierna de manera bimodal la parametrización de IDs de Producto para proyectos de inversión de capital (**CAPEX**, en la entidad `config_id_producto_capex`) y para asignaciones de cuentas operativas (**OPEX**, en la entidad `cuenta_x_producto`), permitiendo el alta, edición interactiva y activación o inactivación lógica de productos para el direccionamiento presupuestal de órdenes de compra.  
> **Ruta Legacy de Acceso:** `/getMantIdProducto` (Permiso DB: `343` - *Mant. Id Producto*, Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermanas: `/saveIdProductoCapex`, `/updateIdProductoCapex`, `/saveIdProductoOpex`, `/updateIdProductoOpex`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Definir y controlar los catálogos de **ID Producto** que categorizan el tipo de infraestructura y servicio financiado en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **GESTIÓN DE ID PRODUCTO CAPEX (`tbProductoCapex` / `config_id_producto_capex`):**
   * Consulta, filtrado y alta de identificadores de producto vinculados a proyectos de inversión de capital.
   * Edición y actualización de estado (`1: ACTIVO`, `0: INACTIVO`) para habilitar o suspender su uso en cotizaciones CAPEX.
2. **GESTIÓN DE CUENTA POR PRODUCTO OPEX (`tbProductoOpex` / `cuenta_x_producto`):**
   * Configuración de la relación entre la Cuenta Contable de gasto operativo, el ID de Producto y su descripción operativa.
   * Alta y modificación de cuentas contables operativas asignadas a cada familia de producto.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Consulta de Catálogos ID Producto** | **A / R** | C | **S** (Valida Permiso DB 343) |
| **2. Alta / Edición de ID Producto CAPEX**| **A / R** | I | **R** (Valida y Guarda en config_id_producto_capex) |
| **3. Alta / Edición de Cuenta OPEX** | **A / R** | I | **R** (Valida y Guarda en cuenta_x_producto) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación RBAC (Permiso 343)"]
        start_node(["🟢 Inicio: Acceso a Mant. ID Producto"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 343?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola: Pestañas CAPEX (config_id_producto_capex) y OPEX (cuenta_x_producto)"]
    end

    subgraph S2 ["2. Operaciones por Tipología de Producto"]
        load_console --> select_tab{"❓ ¿Ámbito Seleccionado?"}
        
        select_tab -- "Pestaña CAPEX" --> view_capex["📋 Grilla ID Producto CAPEX"]
        view_capex --> capex_action{"❓ ¿Acción?"}
        capex_action -- "Registrar Nuevo" --> open_modal_add_capex["📋 Abrir Modal Alta CAPEX (flgAction = 1)"]
        open_modal_add_capex --> submit_add_capex["👆 Guardar: Invocar saveIdProductoCapex"]
        submit_add_capex --> persist_capex["⚙️ Insertar en config_id_producto_capex"]
        capex_action -- "Editar / Estado" --> open_modal_edit_capex["📋 Abrir Modal Edición CAPEX (flgAction = 2)"]
        open_modal_edit_capex --> submit_edit_capex["👆 Actualizar: Invocar updateIdProductoCapex"]
        submit_edit_capex --> persist_capex

        select_tab -- "Pestaña OPEX" --> view_opex["📋 Grilla Cuentas por Producto OPEX"]
        view_opex --> opex_action{"❓ ¿Acción?"}
        opex_action -- "Registrar Nuevo" --> open_modal_add_opex["📋 Abrir Modal Alta OPEX (flgAction = 1)"]
        open_modal_add_opex --> submit_add_opex["👆 Guardar: Invocar saveIdProductoOpex"]
        submit_add_opex --> persist_opex["⚙️ Insertar en cuenta_x_producto"]
        opex_action -- "Editar / Estado" --> open_modal_edit_opex["📋 Abrir Modal Edición OPEX (flgAction = 2)"]
        open_modal_edit_opex --> submit_edit_opex["👆 Actualizar: Invocar updateIdProductoOpex"]
        submit_edit_opex --> persist_opex
    end

    persist_capex --> reload_grid["🔄 Actualizar Grilla data-table"]
    persist_opex --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getMantIdProducto)
    participant Core as Backend HubLean (C_mant_id_producto)
    participant ModelProd as m_mant_id_producto
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getMantIdProducto
    UI->>Core: 2. GET /getMantIdProducto
    Core->>Core: 3. Validar sesión y permiso DB 343
    Core->>ModelProd: 4. Consulta productos CAPEX y OPEX
    ModelProd->>DB: 5. SELECT sobre config_id_producto_capex y cuenta_x_producto
    DB-->>ModelProd: 6. Datasets de productos
    Core-->>UI: 7. Renderiza vista bimodal con grillas data-table
    Operador->>UI: 8. Clic en "Registrar Producto CAPEX", ingresa código y guarda
    UI->>Core: 9. POST /saveIdProductoCapex (idProducto, flgAction=1)
    Core->>ModelProd: 10. saveIdProductoCapex(datos)
    ModelProd->>DB: 11. INSERT INTO config_id_producto_capex VALUES (...)
    DB-->>ModelProd: 12. Confirmación
    Core-->>UI: 13. JSON { error: 0, msj: "Se registró correctamente." }
    UI->>UI: 14. Refresca grilla CAPEX
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getMantIdProducto`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Pestaña CAPEX** | `#tabCapex` | Tab Navegación | Vista de IDs Producto CAPEX | Conmuta a la grilla `#tbProductoCapex`. |
| **Pestaña OPEX** | `#tabOpex` | Tab Navegación | Vista de Cuentas por Producto OPEX | Conmuta a la grilla `#tbProductoOpex`. |
| **Botón Registrar CAPEX**| `#btnRegCapex` | Botón Modal | Texto: "Registrar Id Producto" | Abre modal `#modalProductoCapex`. |
| **Botón Registrar OPEX** | `#btnRegOpex` | Botón Modal | Texto: "Registrar Cuenta Producto" | Abre modal `#modalProductoOpex`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva | `MSG-MAS-PRD-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso DB 343 | `MSG-MAS-PRD-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar IDs de Producto." |
| Acción o transacción no válida | `MSG-MAS-PRD-003` | `tipo de transacción no válida.` | GESTIÓN GETEC | Bloqueo de modal | "tipo de transacción no válida." |
| Código de producto duplicado | `MSG-MAS-PRD-004` | Clave única violada | GESTIÓN GETEC | Bloqueo de registro | "El Id Producto ingresado ya se encuentra registrado." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Excluyente OPEX vs CAPEX):** Mantiene la segregación estricta entre identificadores de inversión (`config_id_producto_capex`) y cuentas corrientes operativas (`cuenta_x_producto`).
* **`RN-MAS-022` (Validación Presupuestal):** Los IDs de Producto activos son requeridos para tipificar la cesta o posición de compra al emitir órdenes de compra en Más Despliegue.
* **`RN-GLO-001` y `RN-GLO-002`:** Trazabilidad inmutable de cambios y control de acceso RBAC.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Mantenimiento de ID Producto CAPEX:** Registro, edición y activación/desactivación de códigos de producto para obras de capital.
* **Capacidad 2: Mantenimiento de Cuenta por Producto OPEX:** Configuración de la terna Cuenta Contable - ID Producto para obras de gasto corriente.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Alta Exitosa de ID Producto CAPEX:**
  * **Dado que** el analista de GETEC tiene permiso `343`,
  * **Cuando** accede a la pestaña CAPEX en `/getMantIdProducto`, ingresa un nuevo ID Producto y guarda,
  * **Entonces** el sistema persiste el registro en `config_id_producto_capex` con estado activo y actualiza la grilla.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Mantenimiento de ID Producto CAPEX** | `HU-MAS-071` | Consola y Gestión Integral de Identificadores de Producto CAPEX (Inversión) | `presupuesto` | Consulta / Formulario / Mutación Atómica | `04_borradores/HU-MAS-071/` (`Draft`) |
| **Capacidad 2: Mantenimiento de Cuenta por Producto OPEX** | `HU-MAS-072` | Consola y Parametrización de Cuentas Contables por Producto OPEX (Gasto Corriente) | `presupuesto` | Consulta / Formulario / Mutación Atómica | `04_borradores/HU-MAS-072/` (`Draft`) |

