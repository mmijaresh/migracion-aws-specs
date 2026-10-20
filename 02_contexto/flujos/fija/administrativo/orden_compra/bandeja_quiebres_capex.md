---
flow_id: FL-FIJ-ADM-024
parent_flow: FL-FIJ-PADRE-217
name: "Flujo Oficial de Bandeja de Quiebres y Presupuesto OC CAPEX"
domain: fija
application: Plan Obra 2.0 / HubLean
version: 1.0.0
status: IN_REVIEW
permission_db_id: 389
route: /getBandejaPresuOCCapex
controller: controllers/cf_certificacion/C_bandeja_presupuesto_oc_capex.php
view: views/vf_certificacion/v_bandeja_presupuesto_oc_capex.php
participants:
  - sub_gestor
  - sub_eecc
  - sub_orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
---

# Flujo Oficial de Bandeja de Quiebres y Presupuesto OC CAPEX (`/getBandejaPresuOCCapex`)

> **Identificador del Flujo:** `FL-FIJ-ADM-024`  
> **Flujo Padre:** `FL-FIJ-PADRE-217` (`Administrativo Orden de Compra`)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Ruta Backend / Endpoint:** `/getBandejaPresuOCCapex` (`controllers/cf_certificacion/C_bandeja_presupuesto_oc_capex.php`)  
> **Vista Principal HTML:** `views/vf_certificacion/v_bandeja_presupuesto_oc_capex.php`  
> **Permiso RBAC DB:** `ID: 389` (Padre: `308` - `ID_MODULO_ADMINISTRATIVO`)  

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión funcional, auditoría operacional y desensamblado transaccional profundo para la capacidad de negocio **Bandeja de Quiebres y Presupuesto OC CAPEX** (`/getBandejaPresuOCCapex`). Este módulo administra las solicitudes de Orden de Compra (OC CAPEX / OPEX) bloqueadas por quiebre de presupuesto o inconsistencia de Cesta/PEP, permitiendo la liberación manual/RPA, regularización de solicitudes canceladas, devolución de obra a estados previos (Rollback PQT/Planta Interna) y cancelación directa de expedientes con trazabilidad inmutable en auditoría (`log_bandeja_quiebre`).

### 1.2 Alcance
Aplica a los analistas presupuestales de certificaciones, gestores de quiebres, administradores del sistema, soporte técnico de finanzas y la plataforma de robotización RPA de Plan Obra 2.0 / HubLean.

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola de Consulta y Filtros"]
        st_start(["🟢 Inicio: Acceso a Bandeja Quiebres CAPEX"]) --> act_init["📋 Cargar Consola y Validar Permiso RBAC 389"]
        act_init --> act_filter["🖱️ Seleccionar Filtros (#cmbGerencia, #cmbPromotor, #cmbResponsable)"]
        act_filter --> act_fetch["⚡ Ejecutar Consulta de Bandeja (#btnBuscar / filtrarTabla)"]
        act_fetch --> act_render["📊 Desplegar Solicitudes Pendientes en Grilla (#contTabla / #data-table)"]
    end

    subgraph sub_actions ["2. Operaciones Transaccionales y Modales UI"]
        act_render --> gw_choice{"¿Acción Seleccionada por el Usuario?"}
        
        gw_choice -->|Liberar Solicitud / Cambiar PEP| act_m_lib["✏️ Abrir Modal Liberar Solicitud (#modalLiberarSol)"]
        gw_choice -->|Regularizar IP Cancelado| act_m_can["⚠️ Abrir Modal Regularizar Cancelado (#modalCancelado)"]
        gw_choice -->|Liberar Administrativo| act_lib_adm["⚡ Ejecutar Liberación Administrativa (liberarQuiebreAdm)"]
        gw_choice -->|Devolver Obra / Rollback| act_dev_obra["🔄 Solicitar Motivo de Devolución (devolverObra)"]
        gw_choice -->|Cancelar Solicitud Quiebre| act_can_sol["❌ Cancelar Solicitud Directa (cancelarSolicitudQuiebre)"]
    end

    subgraph sub_exec ["3. Procesamiento y Mutaciones Backend"]
        act_m_lib --> act_rpa_lib["⚡ Ejecutar Liberación Robot RPA (liberarSolicitudRobotRPA)"]
        act_m_can --> act_reg_can["⚡ Regularizar Cancelado (regularizarSolicitudCreacionIpCancelado)"]
        
        act_rpa_lib --> act_log_quiebre["💾 Registrar Auditoría en log_bandeja_quiebre y log_seguimiento_sol_oc_rpa"]
        act_reg_can --> act_log_quiebre
        act_lib_adm --> act_log_quiebre
        act_dev_obra --> act_rollback["💾 Ejecutar Rollback Obra (devolverObraCapex) y log_devolucion_obra"]
        act_can_sol --> act_log_quiebre
    end

    subgraph sub_end ["4. Notificación y Cierre"]
        act_log_quiebre --> act_refresh["📊 Actualizar Grilla de Solicitudes (#contTabla)"]
        act_rollback --> act_refresh
        act_refresh --> st_end(["🔴 Fin: Operación de Quiebre Finalizada"])
    end
```

### 2.2 Diagrama de Secuencia End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Presupuestal / Quiebres
    participant UI as Consola Quiebres CAPEX
    participant JS as Gestor Eventos Pantalla
    participant Ctrl as Controlador Quiebres CAPEX
    participant Model as Servicio Datos Certificación
    participant DB as Registro Obra 2.0

    Gestor->>UI: 1. Ingresa a la pantalla de gestión (/getBandejaPresuOCCapex)
    UI->>Ctrl: 2. Cargar consola y verificar permisos de acceso RBAC
    Ctrl->>Model: 3. Consultar promotores, gerencias y solicitudes pendientes
    Model->>DB: 4. Leer solicitudes de orden de compra y estado de obras
    DB-->>Model: 5. Retornar expedientes en quiebre presupuestal
    Model-->>Ctrl: 6. Formatear grilla interactiva de solicitudes
    Ctrl-->>UI: 7. Desplegar pantalla principal con datos (#contTabla)

    alt Liberar Solicitud y Cambiar PEP (#modalLiberarSol)
        Gestor->>UI: 8. Selecciona opción 'Liberar Solicitud'
        UI->>Gestor: 9. Desplegar modal (#modalLiberarSol) con opciones de liberación
        Gestor->>UI: 10. Selecciona 'CAMBIAR PEP', ingresa nueva PEP (#inputP1S) y confirma
        UI->>JS: 11. Invocar procesamiento con confirmación de usuario
        JS->>Ctrl: 12. Transmitir solicitud de liberación RPA con nueva PEP
        Ctrl->>Model: 13. Actualizar solicitud presupuestal y registro de obra
        Model->>DB: 14. Modificar registro de obra y registrar trazabilidad de auditoría
        DB-->>Model: 15. Confirmar actualización transaccional
        Model-->>Ctrl: 16. Retornar grilla de solicitudes actualizada
        Ctrl-->>JS: 17. Transmitir respuesta de éxito operacional
        JS-->>UI: 18. Actualizar vista (#contTabla) y cerrar ventana modal (#modalLiberarSol)
    end

    alt Devolución y Rollback de Obra (devolverObra)
        Gestor->>UI: 19. Selecciona opción 'Rollback de Obra'
        UI->>Gestor: 20. Solicitar motivo y comentario de rechazo (#comentarioText)
        Gestor->>UI: 21. Ingresa comentario y confirma devolución
        UI->>Ctrl: 22. Transmitir solicitud de retorno de expediente de obra
        Ctrl->>Model: 23. Ejecutar devolución de obra y reanudar estado previo
        Model->>DB: 24. Actualizar estado de obra y registrar bitácora de devolución
        DB-->>Ctrl: 25. Confirmar transacción de devolución
        Ctrl-->>UI: 26. Notificar confirmación exitosa y actualizar consola
    end
```

---

## 3. Desglose de Componentes de Interfaz, Modales y Eventos JS

### 3.1 Componentes de Interfaz UI

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Texto en Pantalla | Evento JS / Función Asociada | Uso y Lógica de Negocio |
| :--- | :--- | :--- | :--- | :--- |
| `#cmbGerencia` | Select2 Multi-select | `Gerencia` | `filtrarTabla()` | Filtra las solicitudes por la gerencia organizacional. |
| `#cmbPromotor` | Select2 Multi-select | `Promotor` | `filtrarTabla()` | Filtra por promotor de proyecto. Se deshabilita si el usuario es `VIEW_ONLY_B2B`. |
| `#cmbResponsable` | Select2 Multi-select | `Responsable` | `filtrarTabla()` | Filtra por el responsable asignado en Red Fija. |
| `#btnBuscar` | Button (`btn-success`) | `Mostrar Bandeja` | `filtrarTabla()` | Invoca consulta backend a `getBandejaSolPdtPptRobot` para actualizar `#contTabla`. |
| `#btnLiberar` | Button (`btn-success`) | `Liberación Masiva` | `goToLiberacionMasiva(1)` | Abre la consola de liberación masiva en ventana externa (`LiberacionMasivaQuiebre/get?origen=1`). |
| `#contTabla` | Div Contenedor | `GRILLA DE SOLICITUDES` | `initDataTable('#data-table')` | Renderiza la tabla HTML de solicitudes con columnas de transacciones, saldos SAP y acciones. |

### 3.2 Modales Operativos y Disparadores Transaccionales

| Elemento / Modal UI | ID Selector | Disparador / Evento JS | Método Backend del Controlador | Payload / Parámetros Transmitidos |
| :--- | :--- | :--- | :--- | :--- |
| **Modal Liberar Solicitud** | `#modalLiberarSol` | `openModalLiberarSol` / `liberarSolicitud` | `liberarSolicitudRobotRPA` | `itemplan`, `codigoSolicitud`, `newPep1` (`#inputP1S`), `accion` (`S` / `P`) |
| **Modal Regularizar Cancelado** | `#modalCancelado` | `openModalCancelado` / `regularizarCancelado` | `regularizarSolicitudCreacionIpCancelado` | `itemplan`, `codigoSolicitud` |
| **Botonera Grilla Directa** | `a.btn-cancela-sol` | `cancelarSolicitudQuiebre` | `cancelarSolicitudQuiebre` | `codigoSolicitud`, `itemplan` |
| **Botonera Grilla Directa** | `a.btn-rollback` | `devolverObra` | `devolverObraQuiebreCapex` | `codigoSolicitud`, `itemplan`, `comentario` (`#comentarioText`) |
| **Botonera Grilla Directa** | `a.btn-liberar-adm` | `liberarQuiebreAdm` | `liberarQuiebreAdm` | `itemplan`, `codigoSolicitud` |

---

## 4. Desensamblado Transaccional y Efectos Secundarios en Base de Datos

### 4.1 Método `liberarSolicitudRobotRPA()`
1. **Validación Previas:** Verifica sesión activa de persona (`idPersonaSession`), existencia de `itemplan`, `codigoSolicitud` y `accion`.
2. **Acción 'S' (Liberar y Cambiar PEP):** Exige `newPep1`. Invoca `m_bandeja_presupuesto_oc_capex->updateSolicitudesPdt()` actualizando `pep1` y `pep2` (`newPep1-001`).
3. **Acción 'P' (Solo Liberar):** Invoca `updateSolicitudesPdtNoPep()`.
4. **Mutación Planobra:** Resetea banderas en `planobra` (`flg_presupuesto_oc = NULL`, `fecha_presupuesto_oc = NULL`).
5. **Auditoría:** Inserta registro en `log_bandeja_quiebre` (`tipo_log = 'LIBERADO'`), actualiza `planobra_quiebre` (`usuario_liberacion`, `fecha_liberacion`), e inserta en `log_seguimiento_sol_oc_rpa`.

### 4.2 Método `devolverObraQuiebreCapex()`
1. **Verificación:** Valida que exista la solicitud en `solicitud_orden_compra`.
2. **Cancelación de Solicitudes:** Cambia `estado = 3` (CANCELADO DESDE QUIEBRE) y registra `fecha_cancelacion`. Cancelación en cadena para solicitudes asociadas de edición/certificación.
3. **Rollback de Estado de Obra:**
   - Si `idTipoPlanta == 1` (Planta Externa): Retorna `idEstadoPlan = 4` (Pendiente Validar N1/N2), revierte expedientes en `itemplan_expediente` a `DEVUELTO` y reactiva la solicitud de validación.
   - Si es Planta Interna: Retorna `idEstadoPlan = 9`.
4. **Auditoría:** Registra en `log_devolucion_obra` (`origen = 4`) con el comentario de rechazo ingresado por el usuario.

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción y Control Enforzado en Backend |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control de Acceso RBAC | Verificación estricta del permiso DB `389` mediante `$this->lib_utils->getHTMLPermisos($permisos, 308, 389, ID_MODULO_ADMINISTRATIVO)`. Si no cuenta con permiso, redirige a `login`. |
| **`RN-GLO-002`** | Trazabilidad de Quiebres | Registro obligatorio en `log_bandeja_quiebre` ante cualquier liberación, cancelación o devolución de solicitud de quiebre. |
| **`RN-FIJ-001`** | Integridad Presupuestal Obra | Restricción de liberación de solicitud si la PEP1 o Cesta Financiera introducida no está activa o carece de saldo disponible en SAP. |
| **`RN-FIJ-002`** | Tramado Robot RPA | Integración mediante `log_seguimiento_sol_oc_rpa` para enviar las solicitudes liberadas al robot de procesamiento SAP. |
