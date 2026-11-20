---
id: "HU-MAS-035"
title: "Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX"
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
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/enviarQuiebreSolOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-035`  
> **Flujo Origen:** `FLUJO-MAS-ADM-OC-OPEX` (Capacidad 7)  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-035` (✅ Entregado)
* **Título de la Historia:** Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / HubLean (+Despliegue) - Modal de Quiebre de Solicitud de OC OPEX (`C_itemplan_creacion_oc::openModalQuiebreSolOcOpex` y `C_itemplan_creacion_oc::enviarQuiebreSolOcOpex` / `/enviarQuiebreSolOcOpex`) (✅ Entregado)
* **Módulo Funcional:** Módulo Administrativo / Certificación / Desvío a Quiebres OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Despliegue o Administrador de Órdenes de Compra (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar la acción de suspensión/quiebre (icono X roja) en cualquier solicitud OPEX en estado `PENDIENTE` que presente insuficiencia presupuestal en su Línea OPEX o inconsistencias en su combinatoria contable (CECO, Cuenta o Área Funcional), abrir el modal emergente para seleccionar un motivo tipificado del catálogo de quiebres OPEX (`cboMotivoQuiebre`), redactar obligatoriamente una justificación circunstanciada (`txtComentarioQuiebre`), validar que el subproyecto no tenga directiva de no-rechazo activa, y confirmar la derivación atómica para suspender la obra y transferir el expediente a la **Bandeja de Quiebres Opex**, registrando la traza inmutable en `log_bandeja_quiebre`. (✅ Entregado)
* **Valor / Beneficio (Para):** Suspender de forma controlada las órdenes de compra operativas que no pueden liquidarse por agotamiento de saldo corriente o errores de imputación contable (`RN-MAS-024`), canalizándolas a la célula de Finanzas para la ampliación de bolsas o traspaso de líneas OPEX sin generar compromisos contables viciados (`RN-GLO-001`, `RN-GLO-002`). (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  - `ROLE_GESTOR_DESPLIEGUE` (Gestor de Proyectos de Despliegue)
  - `ROLE_ADMIN_OC` (Administrador de Órdenes de Compra)
* **Contrato de Seguridad OAuth2:**
  - **Scope Requerido:** `mas_despliegue:orden_compra_opex:divert_quiebre`
  - **Claims / Atributos Evaluados (ABAC):**
    - `custom:dominio == "mas_despliegue"`
    - `custom:tipo_presupuesto == "OPEX"`
    - `custom:approval_level >= 2`
* **Comportamiento en Frontend (Angular 18+):**
  - El botón `icnSuspenderQuiebre` se encuentra visible para solicitudes en estado `PENDIENTE` mediante directiva `*hasPermission="['mas_despliegue:orden_compra_opex:divert_quiebre']"`.
  - El modal `mdlDesvioQuiebreOpex` valida en caliente que tanto el motivo como el comentario cumplan las condiciones mínimas de obligatoriedad antes de habilitar el botón de confirmación.
* **Comportamiento en Backend (Spring Boot 3 / Genesis):**
  - Endpoint `/api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:divert_quiebre')")`.
  - Transacción atómica actualizando `planobra` e insertando la auditoría en `log_bandeja_quiebre`.

---

## 2. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Catálogo"]
        start_node(["🟢 Inicio: Clic en icnSuspenderQuiebre"]) --> open_modal["🪟 Abrir Componente mdlDesvioQuiebreOpex"]
        open_modal --> show_spn["⏳ Activar spnCargandoMotivos"]
        show_spn --> fetch_motivos["⚙️ Cargar Catálogo Oficial de Motivos de Quiebre OPEX"]
        fetch_motivos --> render_form["📋 Renderizar cboMotivoQuiebre y txtComentarioQuiebre"]
    end

    subgraph S2 ["2. Captura y Validaciones Reactivas"]
        render_form --> select_motivo["📝 Operador selecciona Motivo en cboMotivoQuiebre"]
        select_motivo --> input_comentario["📝 Operador redacta justificación en txtComentarioQuiebre"]
        input_comentario --> click_confirm["👆 Clic en btnConfirmarQuiebre"]
        click_confirm --> check_motivo{"❓ ¿Motivo seleccionado?"}
        check_motivo -- "No" --> err_motivo["⚠️ MSG-MAS-OPE-007: Debe seleccionar un motivo"]
        err_motivo --> select_motivo
        check_motivo -- "Sí" --> check_comentario{"❓ ¿Comentario no vacío?"}
        check_comentario -- "No" --> err_comentario["⚠️ MSG-MAS-OPE-006: Debe ingresar un comentario"]
        err_comentario --> input_comentario
    end

    subgraph S3 ["3. Validación de Políticas de Proyecto y Persistencia"]
        check_comentario -- "Sí" --> check_policy{"❓ ¿Subproyecto admite rechazo / quiebre?"}
        check_policy -- "No" --> err_policy["⚠️ MSG-MAS-OPE-008: HUBLEAN NO PERMITE RECHAZAR"]
        check_policy -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_obra["📝 Actualizar planobra (idMotivoQuiebre, comentarioQuiebre, usuario_rechazo, fecha_rechazo)"]
        update_obra --> insert_log["📝 Insertar Registro en log_bandeja_quiebre"]
        insert_log --> commit_tx["✅ Commit Transaccional"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionQuiebre: Desvío Exitoso"]
        show_toast --> refresh_grid["🔄 Actualizar/Remover Solicitud de la Bandeja Activa"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud en Bandeja de Quiebres Opex"])
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 3.1 Controles de la Acción de Quiebre OPEX
* **`icnSuspenderQuiebre`:**
  - **Tipo / Control:** Botón con icono de cruz roja en fila de la grilla (`btn-outline-danger` / `mat-icon: cancel`).
  - **Disparador:** Clic de usuario en solicitudes en estado `PENDIENTE`.
  - **Función:** Abre el diálogo modal `mdlDesvioQuiebreOpex`.
* **`mdlDesvioQuiebreOpex`:**
  - **Tipo / Control:** Diálogo modal interactivo (`MatDialog`).
  - **Título:** *"Derivación a Bandeja de Quiebres Presupuestales OPEX"*.
  - **Encabezado:** Muestra `lblCodigoSolicitudQuiebre`, `lblItemplanQuiebre` y `lblMontoAfectado`.
* **`cboMotivoQuiebre`:**
  - **Tipo / Control:** Selector desplegable (`MatSelect`).
  - **Función:** Despliega el catálogo de motivos de quiebre OPEX (ej. *"SIN SALDO LINEA OPEX"*, *"COMBINATORIA CONTABLE INACTIVA"*, *"DISCREPANCIA EN PARTIDAS DE TRANSPORTE"*, *"PENDIENTE AMPLIACION BOLSA CORRIENTE"*).
  - **Validación:** Selección obligatoria (`MSG-MAS-OPE-007`).
* **`txtComentarioQuiebre`:**
  - **Tipo / Control:** Área de texto multilínea (`MatInput` / textarea).
  - **Función:** Captura la justificación circunstanciada de la suspensión.
  - **Validación:** Campo obligatorio; longitud mínima: 15 caracteres; longitud máxima: 500 caracteres (`MSG-MAS-OPE-006`).
* **`btnConfirmarQuiebre`:**
  - **Tipo / Control:** Botón de acción primario con estilo de advertencia (`btn btn-danger`).
  - **Comportamiento Reactivo:** Permanece inactivo hasta que se seleccione un motivo y se redacte el comentario.
* **`btnCancelarQuiebre`:**
  - **Tipo / Control:** Botón de descarte (`btn btn-outline-secondary`).
  - **Función:** Cierra el modal sin afectar la solicitud.
* **`spnProcesandoQuiebre`:**
  - **Tipo / Control:** Spinner de progreso overlay.
* **`tstNotificacionQuiebre`:**
  - **Tipo / Control:** Notificación flotante tipo Toast.

---

## 4. Matriz de Mensajes y Excepciones de Negocio (SSOT)

| Código de Mensaje | Evento Disparador | Componente / Ubicación | Tipo | Texto Literal del Mensaje |
|---|---|---|---|---|
| `MSG-MAS-OPE-006` | Intento de confirmar con comentario vacío | `mdlDesvioQuiebreOpex` | Error Validación | "Debe ingresar un comentario" |
| `MSG-MAS-OPE-007` | Intento de confirmar sin seleccionar motivo | `mdlDesvioQuiebreOpex` | Error Validación | "Debe seleccionar un motivo" |
| `MSG-MAS-OPE-008` | Proyecto o subproyecto con política de no-rechazo activa | `tstNotificacion` | Bloqueo Gobernanza | "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." |
| `MSG-MAS-SUC-017` | Desvío exitoso a la Bandeja de Quiebres Opex | `tstNotificacionQuiebre` | Éxito | "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-024` (Consistencia Contable OPEX y Control de Quiebres):** Si la verificación de la orden evidencia falta de disponibilidad de saldo en la Línea OPEX o incongruencias en el CECO/Cuenta, la solicitud debe suspenderse derivándola a la Bandeja de Quiebres Opex.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda derivación persiste el identificador de usuario (`usuario_rechazo`), la fecha (`fecha_rechazo`), el motivo tipificado (`idMotivoQuiebre`), el comentario e inserta traza en `log_bandeja_quiebre`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** El registro se suspende de inmediato para la bandeja operativa activa.

---

## 6. Escenarios de Aceptación BDD (Gherkin Formato Oficial)

### Escenario 1: Derivación Exitosa a Bandeja de Quiebres Opex (Happy Path)
* **Dado que** el Gestor de Despliegue con scope `mas_despliegue:orden_compra_opex:divert_quiebre` detecta saldo insuficiente en la línea OPEX configurada,
* **Cuando** hace clic en `icnSuspenderQuiebre`, selecciona el motivo `"SIN SALDO LINEA OPEX"` en `cboMotivoQuiebre`, ingresa `"Se requiere traspaso de línea OPEX en Finanzas"` en `txtComentarioQuiebre` y pulsa `btnConfirmarQuiebre`,
* **Entonces** el sistema persiste los datos en `planobra`,
* **Y** registra el evento en `log_bandeja_quiebre`,
* **Y** emite la notificación `"La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."`,
* **Y** remueve la solicitud de la grilla activa.

### Escenario 2: Bloqueo por Omisión de Comentario Justificativo
* **Dado que** el usuario selecciona un motivo en `cboMotivoQuiebre` pero deja el campo `txtComentarioQuiebre` vacío,
* **Cuando** hace clic en `btnConfirmarQuiebre`,
* **Entonces** el sistema bloquea el envío y muestra la alerta `"Debe ingresar un comentario"` (`MSG-MAS-OPE-006`).

### Escenario 3: Bloqueo por Omisión de Motivo de Catálogo
* **Dado que** el usuario ingresa un comentario pero no selecciona ninguna opción en `cboMotivoQuiebre`,
* **Cuando** intenta confirmar la operación,
* **Entonces** el sistema detiene la transacción y despliega la advertencia `"Debe seleccionar un motivo"` (`MSG-MAS-OPE-007`).

### Escenario 4: Bloqueo por Política de No-Rechazo en el Subproyecto
* **Dado que** la solicitud pertenece a un subproyecto configurado con la bandera institucional de no-rechazo activa,
* **Cuando** el usuario intenta enviar la obra a quiebre,
* **Entonces** el sistema rechaza la operación y muestra el mensaje oficial `"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."` (`MSG-MAS-OPE-008`).

---

## 7. Checklist de Calidad Docs-as-Code

- [x] Cumple con el estándar **IEEE 29148** y principio **INVEST** (microhistoria atómica de dictamen y quiebre OPEX).
- [x] Controles UI nombrados bajo nomenclatura estándar Java/.NET (`icn...`, `mdl...`, `lbl...`, `cbo...`, `txt...`, `btn...`, `spn...`, `tst...`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] Seguridad desacoplada mediante Scope OAuth2 (`mas_despliegue:orden_compra_opex:divert_quiebre`).
- [x] Control estricto de motivo y justificación obligatorios con trazabilidad en bitácora (`log_bandeja_quiebre`).
- [x] Catálogo de mensajes de negocio (`MSG-MAS-OPE-006`, `MSG-MAS-OPE-007`, `MSG-MAS-OPE-008`, `MSG-MAS-SUC-017`).
- [x] Trazabilidad estricta con el flujo origen (`FLUJO-MAS-ADM-OC-OPEX`).
- [x] CERO modificaciones en `05_historias/` (aislamiento garantizado).
