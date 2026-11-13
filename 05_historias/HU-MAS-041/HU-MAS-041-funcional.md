---
id: HU-MAS-041
title: "Especificación Funcional: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-041 -- Especificación Funcional: Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Auditores Técnicos (TDP / GETEC / Finanzas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/cancelarSolicitudQuiebre`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso administrativo de desestimación formal y desvinculación unitaria para dar de baja definitiva aquellas solicitudes de **Orden de Compra CAPEX** retenidas en la **Bandeja de Quiebres** que hayan quedado obsoletas, duplicadas o improcedentes como consecuencia de desestimaciones comerciales, rectificaciones en las órdenes de compra o sustitución de trámites. Permite al Supervisor de Finanzas seleccionar la solicitud inviable y confirmar su anulación en un diálogo de confirmación en dos pasos. A través de esta acción, la solicitud pasa de forma irreversible al estado cancelado, la obra queda liberada de la contingencia presupuestal y se remueve de la bandeja activa, preservando el estado operativo macro de la obra sin forzar un retorno a pre-liquidación.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Supervisor de Finanzas / Administrador de Quiebres CAPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra en quiebre presupuestal que resulte improcedente o duplicada y confirmar su anulación definitiva en un diálogo de confirmación.
* **Para:** Desestimar la solicitud cancelándola de manera controlada, limpiar la marca de quiebre de la obra y asegurar la auditoría de baja sin alterar el estado macro del Itemplan, depurando la bandeja de quiebres de forma segura.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Supervisor Financiero de Quiebres** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Evaluación de solicitudes improcedentes, apertura del diálogo de baja, ingreso opcional de justificación y confirmación de la cancelación definitiva. |
| **Analista Financiero / GETEC** | `ROLE_ANALISTA_GETEC` | Consulta de la bandeja de quiebres; no posee permisos para cancelar solicitudes unitarias (acción restringida). |
| **Auditor de Control de Compras** | `ROLE_AUDITOR_COMPRAS` | Consulta de la bitácora histórica de solicitudes desestimadas y canceladas. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa con el rol de supervisión financiera `ROLE_ADMIN_FINANCIERO_QUIEBRES` y permisos específicos de cancelación de trámites de compra.
2. La solicitud de compra debe encontrarse actualmente en estado de quiebre activo y listada dentro de la grilla de quiebres CAPEX.
3. La obra asociada debe registrar la condición de quiebre presupuestal activo.

### 3.2 Disparadores
* El supervisor financiero hace clic sobre el icono de acción **Cancelar Solicitud** (`icnAccionCancelarSol`) en la fila correspondiente a la solicitud en quiebre.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Cancelación"]
        start_node(["🟢 Inicio: Clic en icnAccionCancelarSol"]) --> check_role{"¿Rol Supervisor Autorizado?"}
        check_role -- "No" --> show_err_auth["🚫 Alerta MSG-MAS-QBR-009: Acción No Autorizada"]
        show_err_auth --> end_blocked(["🔴 Fin: Operación Bloqueada"])
        check_role -- "Sí" --> open_modal["🪟 Desplegar Diálogo Modal mdlConfirmarCancelacionSolicitud"]
    end

    subgraph S2 ["2. Revisión y Confirmación"]
        open_modal --> show_summary["📋 Presentar Detalle: Código de Solicitud, Obra y Monto en Quiebre"]
        show_summary --> prompt_confirm["❓ Mostrar Advertencia MSG-MAS-CNF-041 (Acción Irreversible)"]
        prompt_confirm --> input_opt["✍️ Opcional: Ingresar Justificación txtJustificacionCancelacion (hasta 250 caracteres)"]
        input_opt --> user_choice{"¿Decisión del Supervisor?"}
        user_choice -- "Cancelar / Descartar" --> cancel_action["❌ Cerrar Modal sin Modificaciones"]
        cancel_action --> end_discard(["🔴 Fin: Solicitud Permanece en Quiebre"])
        user_choice -- "Confirmar Cancelación" --> execute_cancel["⚡ Disparar Transacción de Baja"]
    end

    subgraph S3 ["3. Procesamiento y Cierre"]
        execute_cancel --> cancel_req["🚫 Actualizar Solicitud al Estado CANCELADO"]
        cancel_req --> clear_flag["🧹 Remover Marca de Quiebre Presupuestal de la Obra"]
        clear_flag --> log_audit["📝 Registrar Traza Inmutable: LIBERADO POR CANCELAR SOLICITUD"]
        log_audit --> emit_success["🎉 Emitir Mensaje de Éxito MSG-MAS-SUC-041"]
        emit_success --> refresh_view["🔄 Actualizar Grilla y Retirar Registro de la Bandeja"]
        refresh_view --> end_success(["🔴 Fin: Solicitud Desestimada y Obra Depurada"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección y Apertura del Diálogo de Baja
1. El supervisor financiero identifica en la Bandeja de Quiebres CAPEX una solicitud que resulta improcedente (por ejemplo, una solicitud generada por duplicado o rechazada comercialmente).
2. El supervisor pulsa el botón de acción de cancelación unitaria.
3. El sistema valida sus permisos de supervisión y despliega el diálogo modal de confirmación `mdlConfirmarCancelacionSolicitud`.

### Paso 2: Revisión de Datos y Justificación
1. El diálogo modal presenta de solo lectura los datos identificadores: código de solicitud, identificador de obra (Itemplan), tipo de transacción (Creación, Edición o Certificación) e importe en contingencia.
2. Se muestra de forma destacada el mensaje preventivo `MSG-MAS-CNF-041`, informando que la baja es irreversible y desestimará de forma permanente la solicitud de compra.
3. El supervisor puede opcionalmente redactar un comentario o justificación breve en `txtJustificacionCancelacion` (máximo 250 caracteres).

### Paso 3: Confirmación de Baja y Ejecución Sincronizada
1. El supervisor pulsa el botón `btnConfirmarCancelacion`.
2. El sistema deshabilita la pantalla, muestra el indicador de procesamiento `spnCancelandoSolicitud` y ejecuta las siguientes acciones indivisibles:
   * **Baja de la Solicitud:** La solicitud de compra cambia su estado a `CANCELADO`, asentando el motivo de anulación registrado.
   * **Liberación de Marca de Quiebre:** La obra vinculada es liberada de la condición de quiebre presupuestal, permitiendo que continúe con sus actividades normales.
   * **Auditoría Inmutable:** Se registra el evento en la bitácora histórica con la etiqueta formal `"LIBERADO POR CANCELAR SOLICITUD"`, consignando fecha, hora y usuario ejecutor.
   * **Preservación de Estado de Obra:** El estado macro del ciclo de vida de la obra permanece intacto, evitando retrotraer indebidamente la obra a pre-liquidación.

### Paso 4: Notificación y Depuración de la Bandeja
1. El diálogo modal se cierra automáticamente.
2. Se emite una notificación toast de éxito con el mensaje oficial `MSG-MAS-SUC-041`.
3. La grilla de la bandeja de quiebres se refresca de forma reactiva, removiendo la fila procesada.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-010` -- Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:** Aplica los lineamientos de asignación presupuestal y control financiero específicos para solicitudes de inversión de capital (CAPEX) en quiebre.
* **`RN-MAS-024` -- Unicidad de Orden de Compra y Ausencia de Quiebres:** Establece que al cancelarse definitivamente la solicitud que originó la retención, la obra debe quedar libre de la marca de quiebre para no obstaculizar la operativa normal.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** Regula la salida administrativa por cancelación, transicionando la solicitud al estado `CANCELADO` bajo la tipificación formal `"LIBERADO POR CANCELAR SOLICITUD"`.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados e Integridad de Ciclo de Vida:** Garantiza que la desestimación unitaria de una solicitud no altere el estado macro del ciclo de vida de la obra ni fuerce un retroceso artificial de etapas.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige estrictamente credenciales activas y privilegios de supervisión financiera para confirmar la cancelación definitiva de solicitudes de compra.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-041` | Éxito | `"La solicitud {codigoSolicitud} ha sido cancelada exitosamente y la obra {itemplan} fue liberada de la contingencia."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Diálogo modal de error impidiendo la ejecución de la acción. |
| `MSG-MAS-QBR-009` | Error / Bloqueo | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Banner de advertencia y bloqueo de la acción destructiva. |
| `MSG-MAS-CNF-041` | Confirmación | `"¿Está seguro de que desea cancelar definitivamente la solicitud {codigoSolicitud}? Esta acción dará de baja la solicitud de compra sin opción a reversión."` | Mensaje destacado dentro del cuerpo del diálogo modal de confirmación. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`mdlConfirmarCancelacionSolicitud` (Diálogo Modal de Confirmación):**
  * *Ubicación y Estilo:* Modal centrado (ancho 480px) con fondo oscurecido (backdrop), cabecera con icono ámbar de alerta y cuerpo con resumen de datos.
* **`lblTituloModalCancelacion` (Etiqueta de Encabezado):**
  * *Texto:* *"Cancelar Solicitud en Quiebre"*. Tipografía en negrita destacada.
* **`lblDetalleSolicitudCancelar` (Etiqueta de Detalle):**
  * *Comportamiento:* Presenta en formato tabla compacta el código de solicitud, identificador de la obra (Itemplan) y monto retenido.
* **`txtJustificacionCancelacion` (Área de Texto Opcional):**
  * *Comportamiento:* Entrada de 3 líneas con placeholder: *"Ingrese opcionalmente un motivo de baja administrativa..."*. Límite máximo de 250 caracteres.
* **`btnConfirmarCancelacion` (Botón Destructivo):**
  * *Comportamiento:* Botón en tono rojo/ámbar de confirmación. Al pulsar, activa el spinner y dispara la llamada al servicio.
* **`btnCancelarModalCancelacion` (Botón Secundario):**
  * *Comportamiento:* Botón de descarte que cierra el modal sin alterar ningún dato en el sistema.
* **`spnCancelandoSolicitud` (Indicador de Progreso):**
  * *Comportamiento:* Rueda de carga animada que se muestra sobre el botón de confirmación durante la ejecución.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-041 @smoke @happy_path
Escenario: Cancelación unitaria exitosa de solicitud en quiebre por supervisor financiero
  Dado que una solicitud de creación de OC "2026-05-00112" está en quiebre y resulta improcedente
  Y el usuario autenticado posee privilegios de supervisión financiera
  Cuando abre el diálogo de confirmación y pulsa "Confirmar Cancelación"
  Entonces el sistema actualiza la solicitud al estado CANCELADO
  Y libera la marca de quiebre presupuestal de la obra sin alterar su estado macro
  Y registra la traza de auditoría con tipo "LIBERADO POR CANCELAR SOLICITUD"
  Y remueve el registro de la bandeja de quiebres mostrando el mensaje "MSG-MAS-SUC-041"

@HU-MAS-041 @security @unauthorized
Escenario: Intento de cancelación por usuario sin privilegios de supervisión financiera
  Dado que un analista sin privilegios de supervisión intenta ejecutar la acción de cancelación
  Cuando el sistema evalúa los permisos del usuario
  Entonces bloquea la operación emitiendo la alerta "MSG-MAS-QBR-009"
  Y no aplica ningún cambio sobre la solicitud ni sobre la obra

@HU-MAS-041 @alternative @cancel
Escenario: Descarte del diálogo de cancelación
  Dado que el supervisor abrió el modal de confirmación de cancelación
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra sin aplicar ningún cambio sobre la solicitud ni sobre la obra
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres CAPEX (HU-MAS-037)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) — Suministra la lista de solicitudes observadas.
* **Módulo Sucesor:** [`Liberación Administrativa Directa de Contingencia (HU-MAS-042)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042.md) — Gestión complementaria de contingencias presupuestales directas.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md).

