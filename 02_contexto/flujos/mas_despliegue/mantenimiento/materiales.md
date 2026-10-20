---
flow_id: "FLUJO-MAS-MNT-MATERIALES"
name: "Flujo de Mantenimiento: Catálogo Maestro de Materiales y Costos"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-007"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-001"
legacy_trace:
  route: "mantMaterial"
  permission_db_id: 241
  controller: "controllers/cf_mantenimiento/C_bandeja_material.php"
  view: "views/vf_mantenimiento/v_bandeja_material.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: Catálogo Maestro de Materiales y Costos

> **Identificador:** `FLUJO-MAS-MNT-MATERIALES`  
> **Propósito Operativo:** Administrar y custodiar el catálogo maestro de materiales técnicos, precios unitarios, unidades de medida y estados de ciclo de vida para los proyectos de Más Despliegue. Este flujo gobierna el alta, actualización, clasificación operativa (`BUCLE` vs `NO BUCLE`) y ciclo de vida (`ACTIVO`, `INACTIVO`, `PHASE OUT`) de cada código de material en la entidad `material`, asegurando la valorización financiera exacta en las órdenes de compra de materiales (PO Mat) y kits técnicos de subproyectos.  
> **Ruta Legacy de Acceso:** `/mantMaterial` (Módulo Padre: *Nuevo Modelo / Mantenimiento*) | Rutas Hermanas: `/regMaterial`, `/updateMaterial`, `/getDetMatEdit`, `/getCmbUdm`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer la fuente única de verdad para los insumos físicos consumidos en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **CONSULTA DE MATERIALES HOMOLOGADOS (`/mantMaterial`):**
   * Grilla interactiva que despliega el inventario de materiales: Código (`id_material`), Descripción (`descrip_material`), Costo Unitario (`costo_material`), Estado (`ACTIVO`, `INACTIVO`, `PHASE OUT`), Tipo (`BUCLE` / `NO BUCLE`) y Unidad de Medida (`unidad_medida`).
2. **ALTA UNITARIA DE MATERIAL (`/regMaterial`):**
   * Registro interactivo en modal validando que el código no exista previamente en el sistema (`countMaterial`).
3. **EDICIÓN Y ACTUALIZACIÓN DE COSTOS / ESTADOS (`/updateMaterial`):**
   * Ajuste de precios de referencia, conmutación de estado a `PHASE OUT` o `INACTIVO` para descontinuar materiales en nuevas cotizaciones.
4. **CATÁLOGO DE UNIDADES DE MEDIDA (`/getCmbUdm`):**
   * Vinculación a la tabla maestra `unidad_medida_material` (metros, unidades, bobinas, kits).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador Logístico / Materiales | Analista GETEC (Finanzas) | Gestor Integratel (Despliegue) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de Catálogo de Materiales**| **A / R** | C | C | **S** (Valida Sesión) |
| **2. Alta de Código de Material** | **A / R** | C | I | **R** (Valida Código y Guarda) |
| **3. Actualización de Costo / Estado** | **A / R** | **A / R** | I | **R** (Aplica Modificación) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a Mantenimiento Materiales"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Materiales y Costos"]
    end

    subgraph S2 ["2. Operaciones sobre Catálogo de Materiales"]
        load_console --> user_action{"❓ ¿Acción Operativa?"}
        
        user_action -- "Registrar Nuevo Material" --> open_add_modal["📋 Abrir Modal Alta Material: Cargar UDM (getCmbUdm)"]
        open_add_modal --> input_data["📝 Ingresar Código, Descripción, Costo, Estado, Tipo y UDM"]
        input_data --> submit_reg["👆 Confirmar Registro: Invocar regMaterial"]
        submit_reg --> check_dup{"❓ ¿Código de Material ya Existe?"}
        check_dup -- "Sí" --> alert_dup["⚠️ Alerta: Ya existe este material, ingrese otro por favor!!"]
        alert_dup --> open_add_modal
        check_dup -- "No" --> persist_reg["⚙️ Insertar Registro en material"]

        user_action -- "Editar Material" --> open_edit_modal["📋 Abrir Modal Edición: Invocar getDetMatEdit"]
        open_edit_modal --> submit_update["👆 Actualizar: Invocar updateMaterial"]
        submit_update --> persist_update["⚙️ Actualizar Datos en Base de Datos"]
    end

    persist_reg --> reload_grid["🔄 Actualizar Grilla data-table"]
    persist_update --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador de Materiales
    participant UI as Consola Web (/mantMaterial)
    participant Core as Backend HubLean (C_bandeja_material)
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /mantMaterial
    UI->>Core: 2. GET /mantMaterial
    Core->>Core: 3. Validar sesión de usuario
    Core->>ModelUtils: 4. getAllMateriales()
    ModelUtils->>DB: 5. SELECT id_material, descrip_material, costo_material, estado_material, flg_tipo, unidad_medida FROM material
    DB-->>ModelUtils: 6. Dataset de materiales
    Core-->>UI: 7. Renderiza vista v_bandeja_material con grilla data-table

    Note over Operador,UI: Alta de Material con Control de Duplicidad
    Operador->>UI: 8. Clic en "Registrar Material", completa formulario y guarda
    UI->>Core: 9. POST /regMaterial (codigoMaterial, descripMat, costoMat, estadoMaterial, tipoMaterial, unidadMedida)
    Core->>ModelUtils: 10. countMaterial(codigoMaterial)
    ModelUtils->>DB: 11. SELECT COUNT(1) FROM material WHERE id_material = ?
    DB-->>ModelUtils: 12. Retorna 0
    Core->>ModelUtils: 13. insertarMaterial(data)
    ModelUtils->>DB: 14. INSERT INTO material VALUES (...)
    DB-->>ModelUtils: 15. Confirmación de inserción
    Core-->>UI: 16. JSON con catálogo actualizado
    UI->>UI: 17. Refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/mantMaterial`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Registrar Material** | `#btnOpenModalReg` | Botón Modal | Texto: "Registrar Material" | Abre modal `#modalRegistrarMaterial` e invoca `/getCmbUdm`. |
| **Grilla de Materiales** | `#data-table` | Grilla Tabular | Registros de `material` | Columnas: `#`, `CÓDIGO`, `MATERIAL`, `COSTO`, `ESTADO`, `TIPO`, `UDM`, `ACCIÓN`. |

### 3.2 Modal de Alta y Edición de Material
| Campo en Formulario | Selector DOM / ID | Tipo de Control | Regla de Negocio / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Código Material** | `#txtCodigoMaterial` | Input Texto | Alfanumérico (ej: `MAT-100234`) | Obligatorio. Clave primaria única. |
| **Descripción** | `#txtDescripMaterial` | Input Texto | Texto alfanumérico | Obligatorio. Denominación técnica. |
| **Costo Unitario** | `#txtCostoMaterial` | Input Numérico (2 dec) | Moneda (`> 0.00`) | Obligatorio. Precio de referencia para órdenes de compra. |
| **Estado Material** | `#selectEstadoMaterial`| Select Dropdown | `ACTIVO`, `INACTIVO`, `PHASE OUT` | Obligatorio. |
| **Tipo de Material** | `#selectTipoMaterial` | Select Dropdown | `1: BUCLE`, `0: NO BUCLE` | Clasificación técnica para tendido de planta. |
| **Unidad de Medida** | `#selectUDM` | Select Dropdown | Catálogo `unidad_medida_material` | Obligatorio. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-MAT-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Código de material duplicado | `MSG-MAS-MAT-002` | `countMaterial > 0` | LOGÍSTICA / MATERIALES | Bloqueo de inserción | "Ya existe este material, ingrese otro por favor!!" |
| Error en recepción de parámetros | `MSG-MAS-MAT-003` | Error en campos POST | LOGÍSTICA / MATERIALES | Notificación de error | "Hubo un error al traer los datos a registrar, inténtelo de nuevo!!" |
| Error al recuperar detalle de material | `MSG-MAS-MAT-004` | Error en `getDetalleMaterial` | SISTEMA / HUBLEAN | Notificación de error | "Hubo un error al traer el material!!" |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integración de Datos de Obra):** Todo material cotizado o consumido en una PO de Materiales debe existir previamente en estado `ACTIVO` en el catálogo `material`.
* **`RN-MAS-010` (Imputación Presupuestaria de Insumos):** Los costos unitarios registrados rigen las órdenes de compra de materiales emitidas hacia SAP.
* **`RN-GLO-001` y `RN-GLO-002`:** Registro inmutable de transacciones y autenticación RBAC obligatoria.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta del Maestro de Materiales:** Inspección de precios unitarios y estados de vigencia.
* **Capacidad 2: Alta Unitaria con Validación de Unicidad:** Creación controlada de materiales.
* **Capacidad 3: Gestión de Ciclo de Vida (`Phase Out` / `Inactivo`):** Control para descontinuar materiales sin afectar el historial de obras pasadas.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Alta Exitosa de Material:**
  * **Dado que** un administrador ingresa a `/mantMaterial`,
  * **Cuando** registra un código nuevo, descripción, costo mayor a cero y UDM y pulsa guardar,
  * **Entonces** el sistema persiste en `material` con estado `ACTIVO` y refresca la grilla.

* **Escenario 2: Rechazo por Código Duplicado:**
  * **Dado que** ya existe un material con el mismo código,
  * **Cuando** el usuario intenta guardarlo,
  * **Entonces** el sistema bloquea la transacción con: `"Ya existe este material, ingrese otro por favor!!"` (`MSG-MAS-MAT-002`).
