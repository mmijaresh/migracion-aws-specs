---
flow_id: "FLUJO-MAS-GES-APROB-PO-EQUIPO"
name: "Flujo de Gestión de Obras: Bandeja de Aprobación de PO de Equipo"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-006"
  antecessor_stories:
    - "HU-MAS-MNT-005"
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getBandejaAprobPoEquipo"
  permission_db_id: 341
  module_parent_id: 54
  controller: "controllers/cf_pqt_plan_obra/C_bandeja_aprobacion_po_equipo.php"
  view: "views/vf_pqt_plan_obra/v_bandeja_aprobacion_po_equipo.php"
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

# Flujo de Gestión de Obras: Bandeja de Aprobación de PO de Equipo

> **Identificador:** `FLUJO-MAS-GES-APROB-PO-EQUIPO`  
> **Propósito Operativo:** Administrar la bandeja de control, auditoría técnica y aprobación de órdenes de compra (PO) de equipamiento y suministro para obras de telecomunicaciones en Más Despliegue. Este flujo permite al supervisor técnico revisar los equipos asignados a un Itemplan mediante vales de reserva de materiales, validar su coherencia con el grafo técnico y la PEP correspondiente, y emitir la aprobación individual o masiva de la PO de equipo (`planobra_equipo`), registrando la auditoría inmutable e integrando el despacho con SAP MM.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Bandeja Aprobación PO Equipo* (`/getBandejaAprobPoEquipo`) | Permiso DB: `341` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Asegurar la trazabilidad y la correcta asignación presupuestal del equipamiento técnico requerido en campo:

1. **CONSULTA DE POS DE EQUIPO PENDIENTES DE APROBACIÓN (`/getBandejaAprobPoEquipo`, `/filtrarBandejaAprobPoEquipo`):**  
   Grilla interactiva que lista las POs de suministro en estado pendiente, detallando fecha de bandeja, código de PO, monto total, grafo, PEP1, PEP2, Itemplan, subproyecto, EECC y zona.
2. **VALIDACIÓN DE CONSISTENCIA Y VALE DE RESERVA:**  
   Verificación automática de que la PO de equipo cuenta con un Vale de Reserva asociado y que su estado actual es formalmente apto para aprobación.
3. **APROBACIÓN TRANSACCIONAL DE LA PO DE EQUIPO (`/aprobarPoEquipo`):**  
   Cambio de estado a aprobado en `planobra_equipo`, actualización de flags en `planobra_po` e inserción del movimiento de auditoría en `log_planobra_equipo`.
4. **INTEGRACIÓN LOGÍSTICA CON SAP ERP:**  
   La aprobación de la PO habilita la reserva de stock y preparación del despacho de materiales desde el centro logístico asignado.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Supervisor Técnico (TDP) | Administrador de Despliegue | Empresa Colaboradora (EECC) | HubLean / Backend Core | SAP ERP (MM / Reservas) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Monitoreo de POs de Equipo** | **A / R** | C | I | **S** (Grilla Filtrable) | - |
| **2. Verificación de Vales de Reserva** | **A / R** | C | I | **R** (Valida Coherencia) | **S** (Vale de Reserva) |
| **3. Aprobación de PO de Equipo** | **A / R** | C | I | **R** (Transacción ACID) | **R** (Despacho SAP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtrado de Bandeja (DB 341)"]
        start_node(["🟢 Inicio: Acceso a Aprobación PO Equipo"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 341?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Bandeja de POs de Equipo"]
        load_console --> apply_filters["🔍 Filtrar por Subproyecto, EECC, Itemplan o Zona"]
        apply_filters --> show_grid["📊 Desplegar Grilla: PO Suministro, Monto, PEPs, Grafo"]
    end

    subgraph S2 ["2. Auditoría y Confirmación de Aprobación"]
        show_grid --> select_row["👆 Clic en 'Aprobar PO Equipo'"]
        select_row --> validate_state{"❓ ¿Estado de PO Válido para Aprobación?"}
        validate_state -- "No" --> alert_state["⚠️ Error: La PO de equipo no tiene un estado válido para aprobación"]
        alert_state --> show_grid

        validate_state -- "Sí" --> check_vr{"❓ ¿Cuenta con Vale de Reserva Asociado?"}
        check_vr -- "No" --> alert_vr["⚠️ Error: Hubo un error al recibir el vale de reserva"]
        alert_vr --> show_grid

        check_vr -- "Sí" --> confirm_dialog["📋 Modal Confirmar: Confirmar aprobación de PO Suministro"]
        confirm_dialog --> submit_approval["👆 Confirmar Aprobación"]
    end

    subgraph S3 ["3. Persistencia y Transición de Estado"]
        submit_approval --> begin_tx["⚙️ Iniciar Transacción ACID"]
        begin_tx --> upd_po_eq["📝 UPDATE planobra_equipo: SET estado = APROBADO"]
        upd_po_eq --> log_audit["📝 INSERT INTO log_planobra_equipo"]
        log_audit --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'PO de equipo aprobada exitosamente'"]
        notify_ok --> reload_grid["🔄 Refrescar Grilla"]
        reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Supervisor Técnico (TDP)
    participant UI as Consola Web (/getBandejaAprobPoEquipo)
    participant Core as Backend HubLean (C_bandeja_aprobacion_po_equipo)
    participant ModelEq as m_bandeja_aprobacion_po_equipo
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getBandejaAprobPoEquipo
    UI->>Core: 2. GET /getBandejaAprobPoEquipo
    Core->>Core: 3. Validar sesión y permiso DB 341
    Core->>ModelEq: 4. getListaPoEquipoPdtAprob()
    ModelEq->>DB: 5. SELECT pe.*, po.itemplan, po.grafo, pe.costo_total FROM planobra_equipo pe ...
    DB-->>ModelEq: 6. Dataset de POs pendientes
    Core-->>UI: 7. Renderiza v_bandeja_aprobacion_po_equipo con grilla data-table

    Operador->>UI: 8. Clic en "Aprobar" sobre una fila
    UI->>Core: 9. POST /aprobarPoEquipo (ptr_equipo, vale_reserva)
    Core->>ModelEq: 10. getInfoPoEquipoByCod(ptr_equipo)
    ModelEq->>DB: 11. SELECT * FROM planobra_equipo WHERE ptr_equipo = ?
    DB-->>ModelEq: 12. Retorna estado actual
    Core->>DB: 13. BEGIN TRANSACTION
    Core->>ModelEq: 14. aprobarPoEquipo(ptr_equipo, vale_reserva, idUsuario)
    ModelEq->>DB: 15. UPDATE planobra_equipo SET estado = 2 WHERE ptr_equipo = ?
    ModelEq->>DB: 16. INSERT INTO log_planobra_equipo VALUES (...)
    Core->>DB: 17. COMMIT
    Core-->>UI: 18. JSON { error: 0, msj: "PO de equipo aprobada exitosamente." }
    UI->>UI: 19. Refresca la grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getBandejaAprobPoEquipo`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Filtro Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Filtro de proyectos móviles. |
| **Filtro EECC** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contratista asignada. |
| **Filtro Zona** | `#selectZona` | Select Dropdown | Catálogo `zona` | Opcional. Demarcación territorial. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Recarga dinámica de la grilla. |
| **Grilla de POs de Equipo** | `#data-table` | Grilla Tabular | Registros de `planobra_equipo` | Columnas: `ACCIÓN`, `FEC. BANDEJA`, `PO SUMINISTRO`, `ESTADO`, `MONTO TOTAL`, `GRAFO`, `PEP1`, `PEP2`, `ITEMPLAN`, `SUBPROY`, `EECC`, `ZONA`. |
| **Botón Aprobar Fila** | `.btnAprobarPoEq` | Botón Primario en Fila | Atributo `data-ptr_equipo` | Dispara `/aprobarPoEquipo`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-EQ-001` | `$idPersonaSession == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Código de PO de equipo no recibido | `MSG-MAS-EQ-002` | `empty($ptr_equipo)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Hubo un error al recibir el codigo de equipo." |
| Vale de reserva no recibido | `MSG-MAS-EQ-003` | `empty($vale_reserva)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Hubo un error al recibir el vale de reserva." |
| PO no tiene estado válido para aprobar | `MSG-MAS-EQ-004` | Estado diferente a pendiente | SUPERVISIÓN TÉCNICA | Bloqueo de aprobación | "La po de equipo tiene un estado válido para la aprobación." |
| No se encontraron datos para la PO | `MSG-MAS-EQ-005` | PO no encontrada en DB | GESTIÓN DE OBRAS | Error en consulta | "No se encontro datos para la po de equipo recibida." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda PO de equipo debe vincularse a un Itemplan y estación base válidos.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La PO de equipo requiere disponibilidad presupuestal en las PEPs asignadas.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en `log_planobra_equipo`.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `341`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta Especializada de POs de Suministro:** Visibilidad de montos, grafos y PEPs de equipos.
* **Capacidad 2: Validación de Vales de Reserva:** Integración técnica con el abastecimiento de materiales.
* **Capacidad 3: Aprobación Transaccional con Auditoría:** Transición de estado segura y trazable.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Aprobación Exitosa de PO de Equipo:**
  * **Dado que** un supervisor técnico con permiso 341 ubica una PO de equipo pendiente con vale de reserva válido,
  * **Cuando** hace clic en "Aprobar" y confirma la acción en la bandeja `/getBandejaAprobPoEquipo`,
  * **Entonces** el sistema actualiza la PO a estado `APROBADO`, genera el log de auditoría y actualiza la fila en pantalla.

* **Escenario 2: Bloqueo por PO en Estado No Apto:**
  * **Dado que** una PO de equipo ya fue previamente aprobada o cancelada por otro usuario,
  * **Cuando** el operador intenta pulsar aprobar,
  * **Entonces** el sistema bloquea la operación emitiendo el mensaje de control correspondiente (`MSG-MAS-EQ-004`).
