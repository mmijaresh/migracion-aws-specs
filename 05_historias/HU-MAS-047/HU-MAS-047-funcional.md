---
id: HU-MAS-047
title: "Especificación Funcional: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-047 -- Especificación Funcional: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Supervisores Financieros (TDP / GETEC / Contratistas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaQuiebreOpex` (Permiso: `337`) $\longrightarrow$ `/cancelarSolicitudQuiebreDespliegue`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres OPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el mecanismo de anulación unitaria y desvinculación administrativa para dar de baja formalmente aquellas solicitudes de **Orden de Compra OPEX** (gasto operativo) retenidas en la **Bandeja de Quiebres** que hayan quedado improcedentes, duplicadas o descartadas por replanteamientos comerciales o técnicos. A diferencia de la devolución de obra a pre-liquidación, esta funcionalidad permite desestimar únicamente el trámite de compra sin alterar el ciclo de vida macro de la obra, retirando la condición de contingencia presupuestal para que el plan de obra no quede retenido artificialmente en el sistema.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Supervisor de Finanzas / Administrador de Quiebres OPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra OPEX en quiebre presupuestal que resulte improcedente o duplicada y confirmar su anulación definitiva en un diálogo de confirmación.
* **Para:** Desestimar la solicitud cancelándola atómicamente, limpiar la bandera de quiebre de la obra y asegurar la auditoría de baja sin alterar el estado macro del Itemplan, depurando la bandeja de quiebres de forma controlada y segura.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Supervisor Financiero de Quiebres** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Evaluación de solicitudes en quiebre, identificación de trámites improcedentes, apertura del diálogo de confirmación y orden de cancelación formal. |
| **Analista de Finanzas / GETEC** | `ROLE_ANALISTA_FINANZAS` | Consulta del estado de solicitudes canceladas en la bitácora de auditoría histórica. |
| **Gestor Técnico de Obra** | `ROLE_GESTOR_OBRAS` | Recepción de la obra libre de contingencia presupuestal para coordinar nuevas solicitudes si correspondiese. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa autenticada con atribuciones de supervisión financiera y permiso específico para anulación de solicitudes OPEX.
2. La solicitud de compra debe encontrarse en estado pendiente dentro de la Bandeja de Quiebres OPEX con marca de contingencia presupuestal activa.
3. La solicitud debe haber sido declarada improcedente, duplicada o descartada en común acuerdo entre Finanzas y el área técnica.

### 3.2 Disparadores
* El supervisor financiero hace clic sobre la acción **Cancelar Solicitud** (`icnAccionCancelarSolicitudOpex`) en la fila correspondiente a la solicitud en quiebre dentro de la bandeja.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura de Diálogo de Cancelación"]
        start_node(["🟢 Inicio: Clic en icnAccionCancelarSolicitudOpex"]) --> open_modal["🪟 Abrir Diálogo Modal mdlConfirmarCancelacionOpex"]
        open_modal --> show_details["📋 Mostrar Código de Solicitud, Itemplan y Tipo de Trámite"]
    end

    subgraph S2 ["2. Justificación Opcional"]
        show_details --> input_opt["✍️ Ingresar Justificación txtJustificacionCancelacionOpex (Opcional, hasta 250 caracteres)"]
        input_opt --> check_action{"¿Confirmar Cancelación?"}
    end

    subgraph S3 ["3. Decisión del Usuario"]
        check_action -- "Descartar / Cancelar" --> close_dialog["❌ Cerrar Diálogo sin Modificaciones"]
        close_dialog --> end_cancel(["🔴 Fin: Solicitud Permanece Activa en Quiebre"])
        check_action -- "Confirmar Baja" --> show_prompt["❓ Confirmación MSG-MAS-CNF-047"]
        show_prompt --> execute_cancel["⚡ Procesar Cancelación Atómica en Backend"]
    end

    subgraph S4 ["4. Ejecución Transaccional y Cierre"]
        execute_cancel --> update_status["🚫 Transicionar Solicitud a Estado CANCELADO"]
        update_status --> log_audit["📝 Registrar Dictamen en Bitácora de Auditoría (Tipo: LIBERADO POR CANCELAR SOLICITUD)"]
        log_audit --> clean_flag["🧹 Limpiar Marca de Contingencia Presupuestal en la Obra"]
        clean_flag --> preserve_state["🛡️ Preservar Estado Operativo Macro del Itemplan"]
        preserve_state --> emit_success["🎉 Emitir Mensaje de Éxito MSG-MAS-SUC-047"]
        emit_success --> refresh_grid["🔄 Actualizar Bandeja y Retirar Solicitud de la Grilla"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud Cancelada y Obra Depurada"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección y Apertura del Diálogo Modal
1. El supervisor financiero localiza en la Bandeja de Quiebres OPEX una solicitud que ha quedado sin procedencia técnica o comercial.
2. Al presionar el botón de cancelación, el sistema despliega el diálogo modal centrado `mdlConfirmarCancelacionOpex`.
3. El diálogo exhibe el código de solicitud, el código del Itemplan y una advertencia indicando que la baja es permanente.

### Paso 2: Registro de Motivo y Confirmación
1. El supervisor puede ingresar opcionalmente una breve justificación en `txtJustificacionCancelacionOpex` (hasta 250 caracteres).
2. El supervisor pulsa el botón `btnConfirmarCancelacionOpex`.
3. El sistema despliega el cuadro de confirmación `MSG-MAS-CNF-047`. Al aceptar, se activa el spinner `spnCancelandoSolicitudOpex` y se bloquean los controles.

### Paso 3: Ejecución de Baja y Limpieza Presupuestal
1. El sistema ejecuta una transacción atómica que:
   * Cambia el estado de la solicitud de compra a **CANCELADO**.
   * Registra la auditoría inmutable consignando al supervisor, fecha/hora y la tipificación `"LIBERADO POR CANCELAR SOLICITUD"`.
   * Remueve la marca de quiebre presupuestal de la obra, permitiendo que continúe su ciclo regular sin bloqueos artificiales.
   * Mantiene inalterado el estado macro del Itemplan (no retrotrae a pre-liquidación).

### Paso 4: Notificación y Refresco
1. El diálogo se cierra automáticamente.
2. Se despliega una notificación toast de éxito con el mensaje oficial `MSG-MAS-SUC-047`.
3. La solicitud desaparece de la bandeja activa de quiebres OPEX.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Aplica los lineamientos de asignación presupuestal y control financiero específicos para proyectos bajo modalidad de gasto operativo (OPEX).
* **`RN-MAS-024` -- Remoción de Marca de Excepción Presupuestal:** Establece que al cancelarse formalmente la solicitud causante del quiebre, la obra queda libre de la marca de contingencia presupuestal.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** La solicitud descartada transiciona de forma unitaria e irreversible al estado `CANCELADO`, asentando la trazabilidad con tipo `'LIBERADO POR CANCELAR SOLICITUD'`.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados y Trazabilidad:** La cancelación unitaria de la solicitud preserva el estado de ciclo de vida del Itemplan, impidiendo regresiones indeseadas.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige atribuciones de supervisión financiera bajo scope formal para anular compromisos de compra.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-047` | Éxito | `"La solicitud {codigoSolicitud} ha sido cancelada exitosamente y la obra {itemplan} fue liberada de la contingencia OPEX."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBO-009` | Error | `"No se encontró el código de solicitud o Itemplan."` | Cuadro de diálogo modal de error crítico impidiendo el procesamiento. |
| `MSG-MAS-QBR-009` | Error / Seguridad | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Banner de error y bloqueo de acción por falta de permisos. |
| `MSG-MAS-CNF-047` | Confirmación | `"¿Está seguro de que desea cancelar definitivamente la solicitud OPEX {codigoSolicitud}? Esta acción dará de baja la solicitud de compra sin opción a reversión."` | Modal de confirmación con botones 'Aceptar' y 'Cancelar'. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`mdlConfirmarCancelacionOpex` (Diálogo Modal de Cancelación):**
  * *Ubicación y Estilo:* Modal centrado en pantalla con fondo oscurecido (backdrop), cabecera con icono de alerta roja preventiva y advertencia de irreversibilidad.
  * *Campos de Lectura:* Identificador del Itemplan, Código de Solicitud de Compra y Tipo de Transacción.
* **`txtJustificacionCancelacionOpex` (Área de Texto Opcional):**
  * *Comportamiento:* Entrada de texto de 3 filas con placeholder: *"Ingrese motivo de la baja administrativa (opcional)..."*.
  * *Reglas de Validación:* Máximo 250 caracteres.
* **`btnConfirmarCancelacionOpex` (Botón de Aprobación de Cancelación):**
  * *Comportamiento:* Botón de acción con estilo destructivo/advertencia. Al hacer clic, abre confirmación y activa el spinner de espera.
* **`btnCancelarModalCancelacionOpex` (Botón de Descarte):**
  * *Comportamiento:* Botón secundario que cancela la acción y cierra el modal sin alterar datos.
* **`spnCancelandoSolicitudOpex` (Indicador de Progreso):**
  * *Comportamiento:* Spinner superpuesto sobre el botón de confirmación mientras la solicitud se procesa en el servidor.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-047 @smoke @happy_path
Escenario: Cancelación unitaria exitosa de solicitud en quiebre OPEX por supervisor financiero
  Dado que una solicitud de creación de OC OPEX "2026-09-00213" está en quiebre y resulta improcedente
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_opex:cancelar_solicitud"
  Cuando abre el diálogo de confirmación y confirma la cancelación
  Entonces el sistema actualiza la solicitud al estado CANCELADO (estado = 3)
  Y limpia la bandera de quiebre "flg_presupuesto_oc = NULL" del Itemplan
  Y registra la traza de auditoría con tipo "LIBERADO POR CANCELAR SOLICITUD"
  Y remueve el registro de la bandeja de quiebres mostrando el mensaje "MSG-MAS-SUC-047"

@HU-MAS-047 @security @unauthorized
Escenario: Intento de cancelación por usuario sin privilegios de supervisión financiera
  Dado que un analista sin el scope "mas_despliegue:quiebres_opex:cancelar_solicitud" intenta disparar la cancelación
  Cuando el endpoint procesa la llamada
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-QBR-009" impidiendo la modificación de la solicitud

@HU-MAS-047 @alternative @cancel
Escenario: Descarte del diálogo de cancelación OPEX
  Dado que el supervisor abrió el modal de confirmación de cancelación
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra sin aplicar ningún cambio sobre la solicitud ni sobre la obra
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres OPEX (HU-MAS-043)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) — Provee la lista de solicitudes retenidas sobre las cuales se realiza la depuración.
* **Módulo Complementario:** [`Liberación Presupuestal OPEX (HU-MAS-044)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md) — Atiende las solicitudes que sí continúan su curso financiero.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md).

