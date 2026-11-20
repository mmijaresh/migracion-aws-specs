---
id: "HU-MAS-025"
title: "Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-CAPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-021"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "createOC"
  permission_db_id: 256
  endpoint: "/validarAnulacionOc"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-025`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-CAPEX` (Capacidad 5)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-025` (✅ Entregado)
* **Título de la Historia:** Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Acción de Anulación Individual de Posición de OC (`C_creacion_oc::validarAnulacionOc` / `/validarAnulacionOc`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Anulación de Posición CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de anulación (icono maletín/baja) sobre una solicitud de Anulación de Posición de OC (`tipo_solicitud = 4`) que se encuentre en estado `PENDIENTE`, visualizar el diálogo modal de confirmación con los datos de la obra y posición de compra a desafectar, y confirmar la baja administrativa para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), registrando la auditoría del usuario validador y la fecha de ejecución. (✅ Entregado)
* **Valor / Beneficio (Para):** Procesar formalmente la desvinculación y baja de posiciones de compra solicitadas para una obra, liberando las reservas presupuestarias en el elemento PEP 2 de SAP y regularizando el expediente para su archivo o replanificación contractual (`RN-GLO-001`, `RN-GLO-002`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_capex:cancel_position`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "CAPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnAnularPosicionOc` solo se muestra habilitado en filas donde `tipo_solicitud == 4` y `estado == 1`.
  - Al hacer clic, despliega el diálogo de confirmación `mdlConfirmarAnulacion`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/capex/anulacion-posicion/confirmar` protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:cancel_position')")`.
  - Transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)` para actualizar el estado de la solicitud y registrar la traza delta.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación e Intención"]
        start_node(["🟢 Inicio: Clic en icnAnularPosicionOc"]) --> check_status{"❓ ¿Solicitud tipo 4 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_modal["🪟 Desplegar Diálogo mdlConfirmarAnulacion"]
    end

    subgraph S2 ["2. Confirmación Explícita"]
        open_modal --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, OC, Posición y Monto"]
        show_summary --> user_choice{"❓ Confirmación del Operador"}
        user_choice -- "Cancelar" --> close_modal["Cerrar Diálogo sin Cambios"]
        user_choice -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarAnulacion"]
    end

    subgraph S3 ["3. Persistencia Atómica"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, usuario_valida, fecha_valida)"]
        update_sol --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionAnulacion: Anulación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Posición Anulada"])
        close_modal --> end_node
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Anulación
* **`icnAnularPosicionOc`:**
  - **Tipo / Control:** Botón con icono de maletín / anulación (`btn-danger` / `mat-icon: work_off`).
  - **Disparador:** Clic de usuario en filas de la grilla con `tipo_solicitud == 4` y `estado == 1`.
  - **Función:** Abre el diálogo modal `mdlConfirmarAnulacion`.
* **`mdlConfirmarAnulacion`:**
  - **Tipo / Control:** Diálogo modal interactivo de confirmación (`MatDialog`).
  - **Título:** *"Confirmación de Anulación de Posición de Orden de Compra"*.
* **`lblMensajeConfirmacionAnulacion`:**
  - **Tipo / Control:** Etiqueta descriptiva con formato de advertencia.
  - **Texto Informativo:** *"¿Está seguro de confirmar la anulación de la posición de Orden de Compra para la solicitud {codigoSolicitud} e Itemplan {itemplan}? Esta acción registrará la baja definitiva en el sistema."*
* **`btnConfirmarAnulacion`:**
  - **Tipo / Control:** Botón de acción primario con estilo destructivo (`btn btn-danger`).
  - **Función:** Ejecuta la petición transaccional hacia el backend.
  - **Comportamiento Reactivo:** Muestra spinner interno durante la ejecución y se bloquea contra doble clic.
* **`btnCancelarAnulacion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el diálogo preservando el estado original de la solicitud.
* **`spnProcesandoAnulacion`:**
  - **Tipo / Control:** Spinner de progreso overlay.
  - **Función:** Informa al usuario durante la persistencia en el backend.
* **`tstNotificacionAnulacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.
  - **Función:** Presenta el mensaje oficial de finalización.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-ADM-003` | Sesión inactiva o token expirado | `tstNotificacion` | Seguridad | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| `MSG-MAS-ADM-007` | Solicitud huérfana sin Itemplan en BD | `tstNotificacion` | Error Integridad | "Error interno: la solicitud no cuenta con Itemplan asociado." |
| `MSG-MAS-SUC-010` | Anulación exitosa de la posición de compra | `tstNotificacionAnulacion` | Éxito | "Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de anulación cuenta con código unívoco y vincula una única obra.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Al anular la posición, se almacena el usuario ejecutor (`usuario_valida`), la fecha de resolución (`fecha_valida`) y se actualiza el estado a `ATENDIDO` (`2`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La confirmación atómica previene que dos usuarios procesen concurrentemente la misma solicitud de anulación.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Anulación Exitosa de Posición de OC (Happy Path)
* **Dado que** el Administrador de OC con scope `mas_despliegue:orden_compra_capex:cancel_position` visualiza una solicitud de anulación (`tipo_solicitud = 4`) en estado `PENDIENTE`,
* **Cuando** hace clic en `icnAnularPosicionOc` y presiona `btnConfirmarAnulacion` en el modal de confirmación,
* **Entonces** el sistema actualiza la solicitud a estado `ATENDIDO` (`estado = 2`),
* **Y** registra el usuario y fecha de validación en la entidad `solicitud_orden_compra`,
* **Y** muestra la notificación `"Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente."`,
* **Y** actualiza la fila en la grilla reflejando el nuevo estado.

### Escenario 2: Cancelación del Diálogo sin Persistir Cambios
* **Dado que** el operador tiene abierto el modal `mdlConfirmarAnulacion`,
* **Cuando** hace clic en `btnCancelarAnulacion` o fuera del modal,
* **Entonces** el sistema cierra el diálogo sin enviar ninguna petición al servidor,
* **Y** la solicitud permanece intacta en estado `PENDIENTE`.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de anulación de posición).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_capex:cancel_position`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-ADM-003`, `MSG-MAS-ADM-007`, `MSG-MAS-SUC-010`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-CAPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
