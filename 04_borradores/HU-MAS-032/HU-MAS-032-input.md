---
id: "HU-MAS-032"
title: "Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: "mas_despliegue"
bounded_context: "atencion_orden_compra"
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-033"
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/valSolEdiOCopex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-032`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 4)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-032` (✅ Entregado)
* **Título de la Historia:** Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Acción de Validación de Edición de OC OPEX (`C_itemplan_creacion_oc::validarSolicitudEdicionOC` / `/valSolEdiOCopex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Validación de Edición OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de validación (icono check verde) sobre una solicitud de Edición de OC OPEX (`tipo_solicitud = 2`) en estado `PENDIENTE`, abrir el diálogo de confirmación visualizando el monto de mano de obra liquidado devuelto, confirmar la validación transaccional para transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`), actualizar los montos de la obra en el maestro de datos y liberar automáticamente cualquier solicitud de certificación vinculada que se encuentre en espera de edición (`estado = 4` a `1`). (✅ Entregado)
* **Valor / Beneficio (Para):** Conciliar oportunamente las adendas económicas de gasto operativo en Más Despliegue (`RN-MAS-006`), garantizando la concordancia presupuestal con el balance contable y desbloqueando de forma automática el circuito de certificación sin demoras operativas (`RN-MAS-008`, `RN-GLO-001`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
  - `ROLE_GETEC` (Analista de Gestión Económica y Finanzas)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:validate_edition`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnValidarEdicion` solo se muestra habilitado en filas donde `tipo_solicitud == 2` y `estado == 1` mediante directiva `*hasPermission="['mas_despliegue:orden_compra_opex:validate_edition']"`.
  - Al pulsar el botón, despliega el diálogo de confirmación `mdlValidarEdicionOpex`.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/edicion/validar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:validate_edition')")`.
  - Transacción atómica `@Transactional(isolation = Isolation.READ_COMMITTED)` actualizando `itemplan_solicitud_orden_compra`, `planobra` y promoviendo solicitudes de certificación en espera (`RN-MAS-008`).

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Intención"]
        start_node(["🟢 Inicio: Clic en icnValidarEdicion"]) --> check_status{"❓ ¿Solicitud tipo 2 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_dialog["🪟 Desplegar Diálogo mdlValidarEdicionOpex"]
    end

    subgraph S2 ["2. Confirmación de Validación de Edición"]
        open_dialog --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, Combinatoria Contable y Monto Devuelto"]
        show_summary --> user_decision{"❓ Decisión del Operador"}
        user_decision -- "Cancelar" --> close_dialog["Cerrar Diálogo sin Cambios"]
        user_decision -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarEdicion"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cascada"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, usuario_valida, fecha_valida)"]
        update_sol --> update_obra["📝 Actualizar planobra con el monto devuelto"]
        update_obra --> check_pending_cert{"❓ ¿Existe Solicitud de Certificación en estado 4 (EDICION)?"}
        check_pending_cert -- "Sí" --> release_cert["🚀 Actualizar Solicitud de Certificación a estado 1 (PENDIENTE)"]
        check_pending_cert -- "No" --> commit_tx["✅ Commit Transaccional"]
        release_cert --> commit_tx
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionEdicion: Validación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Edición OPEX Conciliada"])
        close_dialog --> end_node
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Edición OPEX
* **`icnValidarEdicion`:**
  - **Tipo / Control:** Botón de acción con icono de check (`btn-success` / `mat-icon: check_circle`).
  - **Disparador:** Clic de usuario en filas con `tipo_solicitud == 2` y `estado == 1`.
  - **Función:** Abre el diálogo de confirmación `mdlValidarEdicionOpex`.
* **`mdlValidarEdicionOpex`:**
  - **Tipo / Control:** Diálogo modal interactivo de confirmación (`MatDialog`).
  - **Título:** *"Validación de Solicitud de Edición de OC OPEX"*.
* **`lblMontoOriginal`:**
  - **Tipo / Control:** Etiqueta de solo lectura con el importe cotizado original de la OC.
* **`lblMontoDevuelto`:**
  - **Tipo / Control:** Etiqueta destacada en color verde con el nuevo importe liquidado a actualizar.
* **`btnConfirmarEdicion`:**
  - **Tipo / Control:** Botón de acción primario (`btn btn-primary`).
  - **Función:** Envía la petición transaccional hacia el backend.
* **`btnCancelarEdicion`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el diálogo sin aplicar modificaciones.
* **`spnValidandoEdicion`:**
  - **Tipo / Control:** Spinner de progreso overlay.
* **`tstNotificacionEdicion`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-001` | Sesión inactiva o expirada durante la transacción | `tstNotificacion` | Seguridad | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| `MSG-MAS-SUC-014` | Validación y actualización exitosa de la edición OPEX | `tstNotificacionEdicion` | Éxito | "Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Si el monto liquidado difiere del importe original de la OC, se valida la adenda y se actualiza el saldo de gasto operativo de la obra.
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Al validar la edición, el sistema verifica si existe una solicitud de certificación retenida en `estado = 4` (`EN ESPERA DE EDICION`). De ser así, la transiciona automáticamente a `estado = 1` (`PENDIENTE`), permitiendo que el flujo continúe hacia la certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Registra el usuario que validó la transacción (`usuario_valida`), la fecha de resolución (`fecha_valida`) y actualiza el estado a `ATENDIDO` (`2`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción atómica impide colisiones concurrentes entre operadores.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Validación Exitosa de Edición de OC OPEX (Happy Path)
* **Dado que** el Administrador de OC con scope `mas_despliegue:orden_compra_opex:validate_edition` visualiza una solicitud de edición en estado `PENDIENTE`,
* **Cuando** hace clic en `icnValidarEdicion` y confirma en `mdlValidarEdicionOpex` pulsando `btnConfirmarEdicion`,
* **Entonces** el sistema actualiza la solicitud a estado `ATENDIDO` (`estado = 2`),
* **Y** persiste el nuevo importe devuelto en `planobra`,
* **Y** emite la notificación `"Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra."`,
* **Y** actualiza la fila en la grilla reflejando el estado atendido.

### Escenario 2: Liberación en Cascada de Solicitud de Certificación en Espera
* **Dado que** la obra vinculada a la solicitud de edición registra una solicitud de certificación en estado `EN ESPERA DE EDICION` (`estado = 4`),
* **Cuando** el usuario confirma satisfactoriamente la validación de la edición,
* **Entonces** el sistema actualiza automáticamente la solicitud de certificación al estado `PENDIENTE` (`estado = 1`) (`RN-MAS-008`),
* **Y** dicha solicitud queda disponible de inmediato para ser certificada.

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de mutación financiera OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:validate_edition`).
- [x] Sincronización en cascada de solicitudes de certificación en espera (`RN-MAS-008`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-001`, `MSG-MAS-SUC-014`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
