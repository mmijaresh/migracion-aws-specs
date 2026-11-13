---
id: HU-MAS-040
title: "Especificación Funcional: Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-040 -- Especificación Funcional: Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Auditores Técnicos (TDP / GETEC / Contratistas).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\longrightarrow$ `/devolverObraQuiebreCapex`  
> **Sistema Target:** Consola Unificada de Gestión de Quiebres CAPEX (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el mecanismo de excepción y rollback operativo para dictaminar la devolución formal de una obra de inversión **CAPEX** retenida en la **Bandeja de Quiebres**. Cuando un quiebre presupuestal resulta insubsanable o inviable para su liberación (debido a falta de saldo en bolsas PEP, desalineación técnica de partidas ejecutadas o discrepancias graves en la liquidación), el Analista Financiero de Quiebres debe ingresar una justificación técnica obligatoria para devolver la obra al estado **PRE-LIQUIDADO**. Esta acción reabre el expediente de la obra permitiendo que la empresa colaboradora (EECC) ajuste sus partidas y mediciones de obra, cancelando sincronizadamente cualquier trámite de compra o certificación pendiente y retirando la obra de la bandeja de excepciones presupuestales.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista Financiero de Quiebres CAPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una obra en quiebre presupuestal insubsanable e ingresar un comentario técnico justificatorio para ordenar la devolución del Itemplan al estado `PRE-LIQUIDADO`.
* **Para:** Reabrir el proceso de revisión y ajuste de partidas por la empresa contratista colaboradora (EECC), cancelar sincronizadamente las solicitudes de compra vinculadas y limpiar la marca de quiebre en una única transacción atómica, garantizando la integridad presupuestal y operativa sin inconsistencias de estado.

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Analista Financiero de Quiebres** | `ROLE_ADMIN_FINANCIERO_QUIEBRES` | Evaluación de viabilidad financiera, apertura del diálogo de devolución, registro de la justificación técnica obligatoria y confirmación del rollback operativo. |
| **Supervisor de GETEC / Obras** | `ROLE_SUPERVISOR_OBRAS` | Consulta de obras devueltas en la bitácora histórica y seguimiento de rectificación por parte de las contratas. |
| **Gestor de Contrata (EECC)** | `ROLE_GESTOR_EECC` | Recepción de la obra devuelta en pre-liquidación y subsanación de metrados y partidas en el módulo de gestión de obras. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe contar con una sesión activa autenticada con el rol `ROLE_ADMIN_FINANCIERO_QUIEBRES` y permisos específicos para operaciones de quiebres CAPEX.
2. La obra seleccionada debe encontrarse actualmente listada en la Bandeja de Quiebres CAPEX con estado de quiebre activo.
3. La obra debe contar con una solicitud activa de compra o certificación asociada a la retención presupuestal.

### 3.2 Disparadores
* El analista financiero hace clic sobre el icono de acción **Devolver Obra** (`icnAccionRollback`) en la fila correspondiente a la obra observada dentro de la grilla de quiebres CAPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura de Devolución"]
        start_node(["🟢 Inicio: Clic en icnAccionRollback"]) --> open_modal["🪟 Abrir Diálogo Modal mdlDevolucionObra"]
        open_modal --> show_details["📋 Mostrar Código de Obra, Solicitud y Monto Retenido"]
    end

    subgraph S2 ["2. Justificación Técnica"]
        show_details --> input_comment["✍️ Ingresar Justificación txtComentarioDevolucion (10 a 512 caracteres)"]
        input_comment --> check_valid{"¿Comentario Válido?"}
        check_valid -- "No (Vacío o < 10)" --> show_warn["⚠️ Mostrar Alerta MSG-MAS-QBR-007 y Bloquear Confirmación"]
        show_warn --> input_comment
        check_valid -- "Sí" --> enable_btn["✅ Habilitar Botón Confirmar Devolución"]
    end

    subgraph S3 ["3. Decisión del Usuario"]
        enable_btn --> click_confirm{"¿Acción del Usuario?"}
        click_confirm -- "Cancelar / Cerrar" --> cancel_flow["❌ Cerrar Diálogo sin Modificaciones"]
        cancel_flow --> end_cancel(["🔴 Fin: Obra Permanece en Quiebre"])
        click_confirm -- "Confirmar Devolución" --> show_prompt["❓ Confirmación MSG-MAS-CNF-040"]
        show_prompt --> execute_rollback["⚡ Procesar Devolución y Rollback Transaccional"]
    end

    subgraph S4 ["4. Ejecución Transaccional y Cierre"]
        execute_rollback --> cancel_requests["🚫 Cancelar Solicitud Activa y Solicitud Hermana Vinculada"]
        cancel_requests --> log_audit["📝 Registrar Dictamen en Bitácora de Devoluciones"]
        log_audit --> update_state["🔄 Retrotraer Ciclo de Vida: Estado PRE-LIQUIDADO"]
        update_state --> clean_flag["🧹 Limpiar Marca de Quiebre Presupuestal"]
        clean_flag --> emit_success["🎉 Emitir Mensaje de Éxito MSG-MAS-SUC-040"]
        emit_success --> refresh_grid["🔄 Actualizar Bandeja y Retirar Obra de la Grilla"]
        refresh_grid --> end_node(["🔴 Fin: Obra Habilitada para Ajuste en Pre-Liquidación"])
    end
```

---

## 5. Especificación Detallada de Pasos del Flujo

### Paso 1: Selección y Apertura del Diálogo Modal
1. El analista financiero localiza la obra en la Bandeja de Quiebres CAPEX e identifica que el requerimiento de fondos no cuenta con viabilidad en las bolsas PEP.
2. Al presionar el botón de devolución, el sistema abre el diálogo modal emergente `mdlDevolucionObra`.
3. El diálogo presenta de forma destacada el identificador de la obra (Itemplan), el código de la solicitud de compra asociada y un mensaje de advertencia informando el impacto de la operación.

### Paso 2: Redacción de la Justificación Obligatoria
1. El usuario interactúa con el campo de texto `txtComentarioDevolucion`.
2. El sistema controla en tiempo real la longitud del comentario, indicando los caracteres ingresados frente al límite máximo de 512.
3. Si el usuario intenta proceder dejando el texto en blanco o con menos de 10 caracteres, el sistema resalta el campo en rojo y emite el mensaje `MSG-MAS-QBR-007`.

### Paso 3: Confirmación y Procesamiento Integral
1. Con la justificación debidamente redactada, el analista hace clic en `btnConfirmarDevolucion`.
2. El sistema presenta el diálogo de confirmación `MSG-MAS-CNF-040`. Tras confirmar, se despliega el indicador de procesamiento `spnProcesandoDevolucion` y se deshabilitan los controles para evitar envíos concurrentes.
3. El sistema aplica las siguientes transformaciones de forma sincronizada e indivisible:
   * **Cancelación de Solicitudes:** La solicitud de compra en quiebre se transiciona a estado `CANCELADO` con el motivo formal `"CANCELADO DESDE QUIEBRE"`. Si existe una solicitud hermana vinculada (por ejemplo, una solicitud concurrente de edición o certificación), esta también se cancela sincronizadamente para erradicar inconsistencias operativas.
   * **Registro de Auditoría:** Se genera un registro histórico inmutable en la bitácora de devoluciones, consignando el identificador del analista, la fecha y hora exacta, el estado previo y la justificación redactada.
   * **Retorno del Ciclo de Vida:** La obra cambia su estado de ciclo de vida a **PRE-LIQUIDADO**, reabriendo su expediente para la revisión de partidas por la contrata.
   * **Remoción de Marca:** Se remueve la marca de quiebre presupuestal, haciendo que la obra desaparezca de la bandeja de quiebres.

### Paso 4: Notificación y Actualización
1. El modal se cierra automáticamente.
2. Se muestra una notificación toast de tipo éxito con el mensaje oficial `MSG-MAS-SUC-040`.
3. La grilla de la bandeja de quiebres se refresca automáticamente, excluyendo la obra devuelta.

---

## 6. Catálogo de Reglas de Negocio Funcionales

* **`RN-MAS-005` -- Retorno por Rechazo de Liquidación a Pre-Liquidado:** Dictamina que ante el rechazo o imposibilidad de certificar una obra, el ciclo de vida debe retrotraerse exclusivamente al estado `PRE-LIQUIDADO` para posibilitar la subsanación de partidas y metrados ejecutados.
* **`RN-MAS-008` -- Sincronización Transaccional de Trámites Vinculados:** Establece que la cancelación de un trámite en quiebre debe propagarse automáticamente hacia cualquier solicitud complementaria o concurrente abierta para el mismo Itemplan, evitando trámites huérfanos.
* **`RN-MAS-010` -- Proyectos de Inversión de Capital CAPEX:** Aplica los lineamientos de asignación presupuestal y control financiero específicos para proyectos de infraestructura fija y móvil.
* **`RN-MAS-024` -- Remoción de Marca de Excepción Presupuestal:** Establece que al resolverse el quiebre (ya sea por liberación o por devolución formal), la obra debe quedar libre de la marca de quiebre para reintegrarse a su flujo operativo normal.
* **`RN-MAS-028` -- Bifurcación y Resolución de Solicitudes en Quiebre:** Regula los caminos de salida de una obra en quiebre: liberación presupuestal con asignación de fondos o devolución a pre-liquidación para ajuste técnico.
* **`RN-GLO-001` -- Secuencia Obligatoria de Estados y Trazabilidad:** Garantiza la coherencia histórica del ciclo de vida de la obra y la inmutabilidad de los registros de auditoría.
* **`RN-GLO-002` -- Autenticación y Autorización de Perfiles:** Exige que únicamente usuarios con credenciales activas y perfiles financieros autorizados ejecuten acciones que alteren el estado de compromisos de compra.

---

## 7. Mensajería Oficial del Sistema

| Código | Clasificación | Mensaje Oficial | Comportamiento en Pantalla |
|---|---|---|---|
| `MSG-MAS-SUC-040` | Éxito | `"La obra {itemplan} fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."` | Notificación toast verde en esquina superior derecha con auto-cierre en 5 segundos. |
| `MSG-MAS-QBR-007` | Advertencia | `"Debe Ingresar un comentario!"` | Alerta visual en banner ámbar sobre el formulario y borde rojo en el área de texto. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Cuadro de diálogo modal de error crítico impidiendo el procesamiento. |
| `MSG-MAS-CNF-040` | Confirmación | `"¿Está seguro de realizar el rollback de la obra {itemplan}? Esta acción cancelará las solicitudes activas de compra y devolverá la obra a pre-liquidación."` | Modal de confirmación con botones 'Aceptar' y 'Cancelar'. |

---

## 8. Especificación Detallada de Componentes de Interfaz de Usuario

* **`mdlDevolucionObra` (Diálogo Modal de Devolución):**
  * *Ubicación y Estilo:* Modal centrado en pantalla con fondo oscurecido (backdrop), cabecera con icono de advertencia y descripción clara del impacto.
  * *Campos de Lectura:* Identificador de la Obra (Itemplan), Código de Solicitud de Compra y Estado Actual (`EN CERTIFICACIÓN` / `EN QUIEBRE`).
* **`txtComentarioDevolucion` (Área de Texto Justificativa):**
  * *Comportamiento:* Entrada multilínea de 4 filas con placeholder informativo: *"Describa el motivo técnico/financiero por el cual no procede la liberación y se devuelve la obra..."*.
  * *Reglas de Validación:* Campo obligatorio, mínimo 10 caracteres, máximo 512 caracteres.
  * *Contador:* Etiqueta dinámica `lblContadorCaracteres` que muestra el conteo en formato `X / 512 caracteres`.
* **`btnConfirmarDevolucion` (Botón de Aprobación de Rollback):**
  * *Comportamiento:* Botón primario de acción crítica. Se mantiene deshabilitado hasta que el área de texto cumpla con las validaciones de longitud. Al pulsar, abre la confirmación y随后 muestra el spinner de espera.
* **`btnCancelarDevolucion` (Botón de Descarte):**
  * *Comportamiento:* Botón secundario que cancela la operación y cierra el diálogo sin modificar el estado del sistema.
* **`spnProcesandoDevolucion` (Indicador de Carga):**
  * *Comportamiento:* Spinner superpuesto en el botón de confirmación mientras se ejecuta la transacción en el servidor.

---

## 9. Criterios de Aceptación y Casos de Prueba (BDD Gherkin)

```gherkin
@HU-MAS-040 @smoke @happy_path
Escenario: Devolución exitosa de obra a pre-liquidado con cancelación concurrente de solicitudes
  Dado que la solicitud de certificación "2026-04-00998" de la obra "26-0008877665" está en quiebre presupuestal
  Y la obra registra una solicitud de edición vinculada "2026-04-00997"
  Y el analista financiero abre el diálogo "mdlDevolucionObra"
  Cuando ingresa la justificación "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC"
  Y pulsa el botón "Confirmar Devolución"
  Entonces el sistema procesa la transacción de devolución
  Y cancela la solicitud de compra activa con motivo "CANCELADO DESDE QUIEBRE"
  Y cancela sincronizadamente la solicitud hermana vinculada
  Y registra la justificación y autoría en la bitácora histórica
  Y transiciona el estado de la obra a "PRE-LIQUIDADO" removiendo la marca de quiebre
  Y cierra el diálogo mostrando el mensaje "MSG-MAS-SUC-040"
  Y la obra deja de figurar en la bandeja de quiebres

@HU-MAS-040 @negative @validation
Escenario: Bloqueo de confirmación por omisión de justificación técnica
  Dado que el analista abre el diálogo de devolución de obra
  Cuando intenta confirmar la acción dejando el campo de comentario en blanco o con menos de 10 caracteres
  Entonces el sistema bloquea el envío
  Y muestra la alerta visual obligatoria "MSG-MAS-QBR-007"
  Y no se modifica el estado de la obra ni de sus solicitudes

@HU-MAS-040 @alternative @cancel
Escenario: Descarte voluntario del diálogo de devolución
  Dado que el analista abrió el diálogo modal de devolución
  Cuando pulsa el botón "Cancelar" o el icono de cierre superior
  Entonces el modal se cierra inmediatamente
  Y la obra continúa listada sin cambios en la bandeja de quiebres
```

---

## 10. Trazabilidad con Otros Módulos

* **Módulo Origen:** [`Bandeja de Quiebres CAPEX (HU-MAS-037)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) — Provee la lista de obras en quiebre sobre las cuales se ejecuta el dictamen de devolución.
* **Módulo Receptor:** [`Gestión de Obras y Liquidación (HU-MAS-013)`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-013/HU-MAS-013.md) — Recibe la obra en estado `PRE-LIQUIDADO` para que la contrata rectifique partidas de mano de obra y materiales.
* **Flujo Maestro:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md).

