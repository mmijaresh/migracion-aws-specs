---
flow_id: "FLUJO-MAS-MNT-ALMACEN"
name: "Flujo de Mantenimiento: Centros y Almacenes Logísticos SAP"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-006"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-MNT-007"
legacy_trace:
  route: "mantAlmacen"
  permission_db_id: 241
  controller: "controllers/cf_mantenimiento/C_bandeja_almacen.php"
  view: "views/vf_mantenimiento/v_bandeja_almacen.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: Centros y Almacenes Logísticos SAP

> **Identificador:** `FLUJO-MAS-MNT-ALMACEN`  
> **Propósito Operativo:** Administrar la matriz de asignación entre los Centros y Almacenes logísticos de SAP ERP, las Jefaturas territoriales de Telefónica y las Empresas Colaboradoras (EECC) en Más Despliegue. Este flujo gobierna el alta, actualización y consulta de la entidad `jefatura_sap_x_empresacolab`, asegurando que toda solicitud de materiales, vale de reserva o despacho logístico generado para una obra se enrute al almacén físico y centro contable exacto de SAP asignado a la contrata según su demarcación geográfica.  
> **Ruta Legacy de Acceso:** `/mantAlmacen` (Módulo Padre: *Nuevo Modelo / Mantenimiento*) | Rutas Hermanas: `/regAlmacen`, `/updateAlmacen`, `/getDetAlmacen`, `/getCmbRegAlma`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar la interoperabilidad logística entre las obras de Más Despliegue (`Plan Obra 2.1 / HubLean`) y los almacenes de abastecimiento gestionados en SAP MM/ERP:

1. **CONSULTA DE ALMACENES HOMOLOGADOS (`/mantAlmacen`):**
   * Grilla interactiva que despliega la asignación cuádrupla: Código de Centro SAP (`codCentro`), Código de Almacén SAP (`codAlmacen`), Jefatura Territorial (`jefatura_sap`) y Empresa Colaboradora (`empresacolab`).
2. **REGISTRO UNITARIO DE ALMACÉN (`/regAlmacen`):**
   * Alta en modal de la combinatoria Centro + Almacén + Jefatura + EECC.
   * Validación bloqueante de no-duplicidad: impide registrar un almacén ya existente para la misma jefatura y contratista (`countAlmacenByJefaEECC`).
3. **EDICIÓN Y ACTUALIZACIÓN LOGÍSTICA (`/updateAlmacen`):**
   * Modificación de parámetros de centro o almacén para reconfiguraciones de abastecimiento.
4. **TRAZABILIDAD LOGÍSTICA INMUTABLE:**
   * Inserción automática de auditoría en `log_jefatura_sap_x_empresacolab` con el usuario responsable (`idPersonaSession`) y timestamp exacto.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador Logístico / Mantenimiento | Gestor Integratel (Despliegue) | Empresa Colaboradora (EECC) | SAP ERP (Módulo MM / Logística) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta de Almacenes SAP** | **A / R** | C | I | **S** (SSOT Centros/Almacenes) |
| **2. Registro de Centro y Almacén** | **A / R** | I | I | **R** (Valida Duplicidad y Registra)|
| **3. Actualización de Parámetros** | **A / R** | I | I | **R** (Aplica Modificación y Log) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Sesión"]
        start_node(["🟢 Inicio: Acceso a Mantenimiento Almacén"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Centros y Almacenes SAP"]
    end

    subgraph S2 ["2. Operaciones sobre Almacenes Logísticos"]
        load_console --> user_action{"❓ ¿Acción Solicitada?"}
        
        user_action -- "Registrar Nuevo Almacén" --> open_add_modal["📋 Abrir Modal Alta: Cargar Combos Jefatura y EECC (getCmbRegAlma)"]
        open_add_modal --> input_data["📝 Ingresar Código Centro, Código Almacén, Jefatura y EECC"]
        input_data --> submit_reg["👆 Confirmar Registro: Invocar regAlmacen"]
        submit_reg --> check_dup{"❓ ¿Ya Existe Almacén para esa Jefatura y EECC?"}
        check_dup -- "Sí" --> alert_dup["⚠️ Alerta: Ya existe este almacén relacionado con esta jefatura y EECC"]
        alert_dup --> open_add_modal
        check_dup -- "No" --> persist_reg["⚙️ Insertar en jefatura_sap_x_empresacolab y Registrar Log"]

        user_action -- "Editar Almacén" --> open_edit_modal["📋 Abrir Modal Edición: Invocar getDetAlmacen"]
        open_edit_modal --> submit_update["👆 Actualizar: Invocar updateAlmacen"]
        submit_update --> persist_update["⚙️ Actualizar Datos e Insertar en log_jefatura_sap_x_empresacolab"]
    end

    persist_reg --> reload_grid["🔄 Actualizar Grilla data-table"]
    persist_update --> reload_grid
    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador Logístico
    participant UI as Consola Web (/mantAlmacen)
    participant Core as Backend HubLean (C_bandeja_almacen)
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /mantAlmacen
    UI->>Core: 2. GET /mantAlmacen
    Core->>Core: 3. Validar sesión activa
    Core->>ModelUtils: 4. getJefaturaSapxEECC()
    ModelUtils->>DB: 5. SELECT jse.codCentro, jse.codAlmacen, j.descripcion, ec.empresaColabDesc FROM jefatura_sap_x_empresacolab jse ...
    DB-->>ModelUtils: 6. Dataset estructurado de almacenes
    Core-->>UI: 7. Renderiza vista v_bandeja_almacen con grilla data-table

    Note over Operador,UI: Registro de Almacén con Control de No Duplicidad
    Operador->>UI: 8. Clic en "Registrar Almacén", ingresa datos y confirma
    UI->>Core: 9. POST /regAlmacen (codCentro, codAlmacen, idJefatura, idEECC)
    Core->>ModelUtils: 10. countAlmacenByJefaEECC(idJefatura, idEECC)
    ModelUtils->>DB: 11. SELECT COUNT(1) FROM jefatura_sap_x_empresacolab WHERE idJefatura = ? AND idEmpresaColab = ?
    DB-->>ModelUtils: 12. Retorna cantidad = 0
    Core->>DB: 13. BEGIN TRANSACTION
    Core->>ModelUtils: 14. insertarAlmacen(data), insertarLogAlmacen(dataLog)
    ModelUtils->>DB: 15. INSERT INTO jefatura_sap_x_empresacolab VALUES (...)
    ModelUtils->>DB: 16. INSERT INTO log_jefatura_sap_x_empresacolab VALUES (...)
    DB-->>ModelUtils: 17. Confirmación de inserción
    Core->>DB: 18. COMMIT
    Core-->>UI: 19. JSON { error: 0, msj: "Se registró exitosamente." }
    UI->>UI: 20. Refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/mantAlmacen`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Registrar Almacén** | `#btnOpenModalReg` | Botón Modal | Texto: "Registrar Almacén" | Abre modal `#modalRegistrarAlmacen` e invoca `/getCmbRegAlma`. |
| **Grilla de Almacenes** | `#data-table` | Grilla Tabular | Registros de `jefatura_sap_x_empresacolab` | Columnas: `#`, `CÓDIGO CENTRO`, `CÓDIGO ALMACÉN`, `JEFATURA`, `EE.CC.`, `ACCIÓN`. |

### 3.2 Modal de Alta y Edición de Almacén
| Campo en Formulario | Selector DOM / ID | Tipo de Control | Regla de Negocio / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Código Centro SAP** | `#txtCodCentro` | Input Texto | Alfanumérico (ej: `2001`) | Obligatorio. Debe coincidir con centro SAP de abastecimiento. |
| **Código Almacén SAP**| `#txtCodAlmacen` | Input Texto | Alfanumérico (ej: `ALM1`) | Obligatorio. Código de almacén SAP. |
| **Jefatura Territorial**| `#selectJefatura`| Select Dropdown | Catálogo `jefatura_sap` | Obligatorio. Demarcación geográfica. |
| **Empresa Colaboradora**| `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Obligatorio. Contrata que retirará los materiales. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-ALM-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Almacén duplicado para Jefatura y EECC | `MSG-MAS-ALM-002` | `countAlmacenByJefaEECC > 0` | LOGÍSTICA / MANTENIMIENTO | Bloqueo de inserción | "Ya existe este almacén relacionado con esta jefatura y empresa colaboradora, ingrese otro por favor!!" |
| Error en recepción de parámetros | `MSG-MAS-ALM-003` | Error en campos POST | LOGÍSTICA / MANTENIMIENTO | Notificación de error | "Hubo un error al traer los datos a registrar, inténtelo de nuevo!!" |
| Error al recuperar detalle de almacén | `MSG-MAS-ALM-004` | Error en `getDetalleAlmacen` | SISTEMA / HUBLEAN | Notificación de error | "Hubo un error al traer el almacén!!" |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integración de Datos de Obra):** Toda solicitud de materiales vinculada a un Itemplan debe imputar sobre un Centro y Almacén logístico homologado para la jefatura y contratista de la obra.
* **`RN-MAS-022` (Vigencia de Contrato Marco):** Los almacenes se configuran exclusivamente para Empresas Colaboradoras activas y homologadas.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda inserción o actualización genera traza en `log_jefatura_sap_x_empresacolab`.
* **`RN-GLO-002` (RBAC):** Requiere sesión activa y permisos correspondientes.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta del Catálogo de Almacenes Logísticos:** Monitoreo de centros SAP asignados.
* **Capacidad 2: Registro Unitario con Prevención de Duplicidad:** Validación de unicidad por jefatura y contratista.
* **Capacidad 3: Actualización y Trazabilidad de Auditoría:** Modificación segura con bitácora inmutable.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Registro Exitoso de Almacén:**
  * **Dado que** un administrador ingresa a `/mantAlmacen`,
  * **Cuando** completa un código de centro, almacén, jefatura y contratista no asignados previamente y guarda,
  * **Entonces** el sistema persiste en `jefatura_sap_x_empresacolab`, inserta el log y refresca la grilla.

* **Escenario 2: Bloqueo por Combinatoria Duplicada:**
  * **Dado que** ya existe un almacén asignado a una jefatura y EECC,
  * **Cuando** el usuario intenta registrar nuevamente la misma combinación,
  * **Entonces** el sistema rechaza la operación con el mensaje: `"Ya existe este almacén relacionado con esta jefatura y empresa colaboradora, ingrese otro por favor!!"` (`MSG-MAS-ALM-002`).
