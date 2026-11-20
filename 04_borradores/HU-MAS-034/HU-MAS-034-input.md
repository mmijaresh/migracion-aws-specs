---
id: "HU-MAS-034"
title: "Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/validarAnulacionOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-034`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 6)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-034` (✅ Entregado)
* **Título de la Historia:** Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Acción de Anulación Individual de Posición de OC OPEX (`C_itemplan_creacion_oc::validarAnulacionOcOpex` / `/validarAnulacionOcOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Anulación de Posición OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de anulación (icono maletín/baja) sobre una solicitud de Anulación de Posición de OC OPEX (`tipo_solicitud = 4`) en estado `PENDIENTE`, visualizar el diálogo modal de confirmación con los datos de la obra y posición de gasto operativo a desafectar, y confirmar la baja administrativa para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), cancelando el compromiso presupuestal y registrando la baja de la posición en el maestro de obra con traza inmutable de auditoría. (✅ Entregado)
* **Valor / Beneficio (Para):** Procesar formalmente la desvinculación y baja de posiciones de compra operativas, liberando los compromisos financieros de la cuenta corriente y del Centro de Costos (CECO) de la gerencia, y regularizando el expediente para su replanificación o archivo (`RN-GLO-001`, `RN-GLO-002`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:cancel_position`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnAnularPosicionOc` solo se muestra habilitado en filas donde `tipo_solicitud == 4` y `estado == 1`.
  - Al hacer clic, despliega el diálogo de confirmación `mdlConfirmarAnulacionOpex`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/anulacion-posicion/confirmar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:cancel_position')")`.
  - Transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)` actualizando `itemplan_solicitud_orden_compra` y cancelando la posición en `planobra`.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación e Intención"]
        start_node(["🟢 Inicio: Clic en icnAnularPosicionOc"]) --> check_status{"❓ ¿Solicitud tipo 4 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_modal["🪟 Desplegar Diálogo mdlConfirmarAnulacionOpex"]
    end

    subgraph S2 ["2. Confirmación Explícita"]
        open_modal --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, OC, Posición y CECO/Cuenta"]
        show_summary --> user_choice{"❓ Confirmación del Operador"}
        user_choice -- "Cancelar" --> close_modal["Cerrar Diálogo sin Cambios"]
        user_choice -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarAnulacion"]
    end

    subgraph S3 ["3. Persistencia Atómica"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, usuario_valida, fecha_valida)"]
        update_sol --> cancel_pos["📝 Registrar Baja de Posición en planobra"]
        cancel_pos --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionAnulacion: Anulación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Posición OPEX Anulada"])
        close_modal --> end_node
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Anulación OPEX
* **`icnAnularPosicionOc`:**
  - **Tipo / Control:** Botón con icono de maletín / anulación (`btn-danger` / `mat-icon: work_off`).
  - **Disparador:** Clic de usuario en filas con `tipo_solicitud == 4` y `estado == 1`.
  - **Función:** Abre el diálogo modal `mdlConfirmarAnulacionOpex`.
* **`mdlConfirmarAnulacionOpex`:**
  - **Tipo / Control:** Diálogo modal interactivo de confirmación (`MatDialog`).
  - **Título:** *"Confirmación de Anulación de Posición de Orden de Compra OPEX"*.
* **`lblMensajeConfirmacionAnulacion`:**
  - **Tipo / Control:** Etiqueta descriptiva con formato de advertencia.
  - **Texto Informativo:** *"¿Está seguro de confirmar la anulación de la posición de Orden de Compra para la solicitud {codigoSolicitud} e Itemplan {itemplan}? Esta acción registrará la baja de la posición OPEX en el maestro de obra."*
* **`btnConfirmarAnulacion`:**
  - **Tipo / Control:** Botón de acción primario con estilo destructivo (`btn btn-danger`).
  - **Función:** Ejecuta la petición transaccional hacia el backend.
  - **Comportamiento Reactivo:** Muestra spinner durante la ejecución y se bloquea contra doble clic.
* **`btnCancelarAnulacion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el diálogo sin modificaciones.
* **`spnProcesandoAnulacion`:**
  - **Tipo / Control:** Spinner de progreso overlay.
* **`tstNotificacionAnulacion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-001` | Sesión inactiva o expirada | `tstNotificacion` | Seguridad | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| `MSG-MAS-SUC-016` | Anulación exitosa de la posición de compra OPEX | `tstNotificacionAnulacion` | Éxito | "Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de anulación cuenta con código unívoco y vincula una única obra.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Al anular la posición, se almacena el usuario ejecutor (`usuario_valida`), la fecha de resolución (`fecha_valida`) y se actualiza el estado a `ATENDIDO` (`2`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La confirmación atómica previene operaciones simultáneas duplicadas sobre el mismo registro.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Anulación Exitosa de Posición de OC OPEX (Happy Path)
* **Dado que** el Administrador de OC con scope `mas_despliegue:orden_compra_opex:cancel_position` visualiza una solicitud de anulación (`tipo_solicitud = 4`) en estado `PENDIENTE`,
* **Cuando** hace clic en `icnAnularPosicionOc` y presiona `btnConfirmarAnulacion` en el modal de confirmación,
* **Entonces** el sistema actualiza la solicitud a estado `ATENDIDO` (`estado = 2`),
* **Y** registra la baja de la posición en `planobra`,
* **Y** muestra la notificación `"Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."`,
* **Y** actualiza la fila en la grilla reflejando el nuevo estado.

### Escenario 2: Cancelación del Diálogo sin Persistir Cambios
* **Dado que** el operador tiene abierto el modal `mdlConfirmarAnulacionOpex`,
* **Cuando** hace clic en `btnCancelarAnulacion` o fuera del modal,
* **Entonces** el sistema cierra el diálogo sin enviar ninguna petición al servidor,
* **Y** la solicitud permanece intacta en estado `PENDIENTE`.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de anulación de posición OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:cancel_position`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-001`, `MSG-MAS-SUC-016`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
