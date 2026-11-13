---
id: HU-MAS-035
title: "Especificación Funcional: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-035 -- Especificación Funcional: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 7: Derivación a Bandeja de Quiebres OPEX)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/openModalQuiebreSolOcOpex` y `/enviarQuiebreSolOcOpex`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso operativo de suspensión y derivación controlada de solicitudes de **Orden de Compra OPEX** hacia la **Bandeja de Quiebres OPEX** en Más Despliegue. Permite a los Gestores de Despliegue y Administradores de Órdenes de Compra suspender oportunamente aquellas solicitudes de compra en estado `PENDIENTE` que no puedan ser atendidas debido a falta de saldo presupuestal en su Línea OPEX o discrepancias contables en el Centro de Costos (CECO), Cuenta Contable o partidas operativas (`RN-MAS-024`). La funcionalidad provee una ventana modal interactiva para seleccionar un motivo tipificado, redactar una justificación obligatoria y validar las políticas del subproyecto antes de transferir el caso a la bandeja especializada de gestión financiera, asegurando plena trazabilidad (`RN-GLO-001`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Proyectos de Despliegue o Administrador de Órdenes de Compra (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`).
* **Quiero:** Hacer clic sobre la acción de suspensión/quiebre (icono cruz roja) en cualquier solicitud OPEX en estado `PENDIENTE` que presente insuficiencia presupuestal o inconsistencias contables, abrir el diálogo modal de quiebre, seleccionar un motivo del catálogo, ingresar una justificación detallada y confirmar la derivación.
* **Para:** Suspender de forma oportuna y controlada los expedientes de gasto corriente que no pueden liquidarse (`RN-MAS-024`), transfiriéndolos a la célula de Finanzas para su subsanación presupuestal sin generar compromisos viciados ni paralizaciones no auditadas (`RN-GLO-001`, `RN-GLO-002`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Gestor de Despliegue** | `ROLE_GESTOR_DESPLIEGUE` | Detección de insuficiencias de saldo o errores de imputación contable, tipificación del quiebre y derivación a la bandeja especializada. |
| **Administrador de OC** | `ROLE_ADMIN_OC` | Control y suspensión administrativa de solicitudes no aptas para aprobación en la bandeja regular de órdenes de compra. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con permisos para la gestión de órdenes de compra OPEX y suspensión de solicitudes.
2. La solicitud seleccionada debe encontrarse en estado `PENDIENTE` dentro de la bandeja de órdenes de compra OPEX.
3. El subproyecto asociado a la obra no debe contar con la directiva institucional de "No Rechazo" activa en la parametrización del sistema.

### 3.2 Disparadores
* El usuario hace clic sobre el icono de suspensión `icnSuspenderQuiebre` (cruz roja) en la fila de una solicitud en estado `PENDIENTE` dentro de la grilla de la bandeja OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Catálogo"]
        start_node(["🟢 Inicio: Clic en icnSuspenderQuiebre"]) --> open_modal["🪟 Abrir Diálogo Modal mdlDesvioQuiebreOpex"]
        open_modal --> fetch_motivos["⚙️ Cargar Catálogo Oficial de Motivos de Quiebre OPEX"]
        fetch_motivos --> render_form["📋 Desplegar Resumen de Solicitud, Selector y Comentario"]
    end

    subgraph S2 ["2. Captura y Validaciones Reactivas"]
        render_form --> select_motivo["📝 Operador selecciona Motivo en cboMotivoQuiebre"]
        select_motivo --> input_comentario["📝 Operador redacta justificación en txtComentarioQuiebre"]
        input_comentario --> click_confirm["👆 Clic en btnConfirmarQuiebre"]
        click_confirm --> check_motivo{"¿Motivo seleccionado?"}
        check_motivo -- "No" --> err_motivo["⚠️ Alerta: 'Debe seleccionar un motivo'"]
        err_motivo --> select_motivo
        check_motivo -- "Sí" --> check_comentario{"¿Comentario válido (>=15 caracteres)?"}
        check_comentario -- "No" --> err_comentario["⚠️ Alerta: 'Debe ingresar un comentario'"]
        err_comentario --> input_comentario
    end

    subgraph S3 ["3. Validación de Políticas de Proyecto y Cierre"]
        check_comentario -- "Sí" --> check_policy{"¿Subproyecto admite rechazo / quiebre?"}
        check_policy -- "No" --> err_policy["⚠️ Alerta: 'HUBLEAN NO PERMITE RECHAZAR'"]
        check_policy -- "Sí" --> save_quiebre["📝 Suspender Solicitud y Derivar a Bandeja de Quiebres OPEX"]
        save_quiebre --> save_audit["🔒 Registrar Bitácora Inmutable de Auditoría"]
        save_audit --> show_toast["🔔 Mostrar Notificación: Desvío Exitoso"]
        show_toast --> refresh_grid["🔄 Remover Solicitud de la Bandeja Activa"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud Derivada a Quiebres OPEX"])
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Disparo de Suspensión y Carga de Catálogo
* **Acción:** El usuario identifica una solicitud en estado `PENDIENTE` con déficit de saldo o inconsistencias contables y pulsa el botón `icnSuspenderQuiebre`.
* **Comportamiento UI:** Se abre el diálogo modal `mdlDesvioQuiebreOpex`. Mientras se cargan los motivos de quiebre vigentes, se muestra un indicador de carga (`spnCargandoMotivos`). El modal presenta el resumen de la solicitud (`lblCodigoSolicitudQuiebre`, `lblItemplanQuiebre` y `lblMontoAfectado`).

### Paso 2: Selección de Motivo y Redacción de Justificación
* **Acción:** El operador selecciona una opción en `cboMotivoQuiebre` (ej. *"SIN SALDO LINEA OPEX"*, *"COMBINATORIA CONTABLE INACTIVA"*, *"DISCREPANCIA EN PARTIDAS DE TRANSPORTE"*).
* **Acción:** El operador redacta en `txtComentarioQuiebre` la justificación detallada de por qué no puede procesarse la solicitud.
* **Validaciones Reactivas:**
  * Si el motivo no ha sido seleccionado, se bloquea la confirmación con el mensaje: *"Debe seleccionar un motivo"* (`MSG-MAS-OPE-007`).
  * Si el comentario está vacío o tiene menos de 15 caracteres, se bloquea la confirmación con el mensaje: *"Debe ingresar un comentario"* (`MSG-MAS-OPE-006`).

### Paso 3: Validación de Gobernanza de Subproyecto y Desvío
* **Acción:** El operador pulsa `btnConfirmarQuiebre`.
* **Comprobación de Gobernanza:** El sistema valida si el subproyecto de la obra tiene restringido el rechazo. En caso afirmativo, se detiene la acción y se presenta el mensaje de bloqueo: *"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."` (`MSG-MAS-OPE-008`).
* **Finalización:** Si el subproyecto permite la derivación:
  1. Se suspende la solicitud y se deriva a la Bandeja de Quiebres OPEX.
  2. Se registra la auditoría con el usuario, fecha, motivo y justificación.
  3. Se muestra la notificación flotante: *"La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."` (`MSG-MAS-SUC-017`).
  4. La solicitud se retira de la grilla activa de órdenes de compra.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `icnSuspenderQuiebre` | Botón con icono de cruz roja | Grilla de Bandeja OPEX (columna Acciones) | Habilitado en solicitudes en estado `PENDIENTE`. Dispara la apertura de `mdlDesvioQuiebreOpex`. |
| `mdlDesvioQuiebreOpex` | Diálogo Modal Interactivo | Capa modal (overlay) | Contenedor principal para la captura del motivo y justificación de quiebre. |
| `lblCodigoSolicitudQuiebre` | Etiqueta de texto | Encabezado del diálogo | Despliega el código unívoco de la solicitud en gestión. |
| `lblItemplanQuiebre` | Etiqueta de texto | Encabezado del diálogo | Despliega el código de la obra asociada a la orden de compra. |
| `lblMontoAfectado` | Etiqueta de texto | Encabezado del diálogo | Despliega el importe financiero en soles de la orden. |
| `cboMotivoQuiebre` | Selector desplegable | Cuerpo del diálogo | Despliega el catálogo de motivos tipificados de quiebre OPEX. Selección obligatoria. |
| `txtComentarioQuiebre` | Área de texto multilínea | Cuerpo del diálogo | Entrada de texto para justificación circunstanciada (15 a 500 caracteres obligatorios). |
| `btnConfirmarQuiebre` | Botón primario de acción (advertencia) | Pie del diálogo | Ejecuta la derivación hacia quiebres. Presenta spinner y previene doble clic durante el envío. |
| `btnCancelarQuiebre` | Botón secundario de descarte | Pie del diálogo | Cierra el diálogo modal sin registrar ningún cambio en el sistema. |
| `spnCargandoMotivos` | Indicador de carga (Spinner) | Diálogo modal | Visible mientras se consulta el catálogo de motivos. |
| `spnProcesandoQuiebre` | Indicador de carga (Spinner) | Overlay sobre botón de confirmación | Visible mientras el servidor procesa la derivación a quiebres. |
| `tstNotificacionQuiebre` | Notificación flotante (Toast) | Esquina superior derecha | Notifica el éxito o error tras la confirmación de la operación. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-SUC-017` | Derivación exitosa a la Bandeja de Quiebres OPEX | Éxito (Verde) | *"La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."* |
| `MSG-MAS-OPE-006` | Intento de confirmación con justificación vacía o menor a 15 caracteres | Validación (Ámbar) | *"Debe ingresar un comentario"* |
| `MSG-MAS-OPE-007` | Intento de confirmación sin seleccionar un motivo del catálogo | Validación (Ámbar) | *"Debe seleccionar un motivo"* |
| `MSG-MAS-OPE-008` | Subproyecto con política de gobernanza de no-rechazo activa | Bloqueo (Rojo) | *"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-024` (Consistencia Contable OPEX y Control de Quiebres):** Las órdenes con insuficiencia de saldo corriente o inconsistencias contables deben suspenderse y canalizarse a la Bandeja de Quiebres para regularización financiera.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda suspensión persiste el usuario ejecutor, fecha y hora exacta, motivo y justificación en la bitácora histórica.
* **`RN-GLO-002` (Control de Concurrencia y Consistencia Operativa):** La derivación remueve inmediatamente el expediente de la cola operativa para impedir atenciones paralelas desalineadas.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Derivación Exitosa a Bandeja de Quiebres OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue con perfil autorizado visualiza una solicitud en estado `"PENDIENTE"` con código `"SOL-OPEX-2026-0045"`,
* **Y** la línea OPEX configurada no cuenta con saldo disponible suficiente,
* **Cuando** hace clic en el icono `icnSuspenderQuiebre`,
* **Y** se despliega el diálogo modal `mdlDesvioQuiebreOpex`,
* **Y** selecciona el motivo `"SIN SALDO LINEA OPEX"` en `cboMotivoQuiebre`,
* **Y** escribe `"Saldo insuficiente en línea OPEX. Requiere ampliación de bolsa en Finanzas"` en `txtComentarioQuiebre`,
* **Y** presiona `btnConfirmarQuiebre`,
* **Entonces** el diálogo se cierra automáticamente,
* **Y** el sistema muestra la notificación `MSG-MAS-SUC-017`: *"La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."*,
* **Y** la solicitud se remueve de la grilla de la bandeja activa de órdenes de compra.

### Escenario 2: Bloqueo por Justificación Incompleta
* **Dado que** el operador tiene abierto el modal `mdlDesvioQuiebreOpex` y ha seleccionado un motivo válido,
* **Cuando** deja el campo `txtComentarioQuiebre` vacío o escribe menos de 15 caracteres y presiona `btnConfirmarQuiebre`,
* **Entonces** el sistema bloquea el envío,
* **Y** resalta el campo de comentario en rojo mostrando el mensaje `MSG-MAS-OPE-006`: *"Debe ingresar un comentario"*.

### Escenario 3: Bloqueo por Restricción de Gobernanza Institucional
* **Dado que** la solicitud seleccionada corresponde a un subproyecto con directiva de no-rechazo activa,
* **Cuando** el operador selecciona un motivo, ingresa el comentario y presiona `btnConfirmarQuiebre`,
* **Entonces** el sistema no ejecuta la derivación,
* **Y** despliega la notificación de advertencia `MSG-MAS-OPE-008`: *"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."*.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Gobernanza Visual de Alertas:** El botón de quiebre `icnSuspenderQuiebre` y el botón de confirmación en el modal utilizan colores de advertencia controlada (`btn-outline-danger` y `btn-danger`) para indicar la naturaleza de suspensión de la acción.
2. **Contador Reactivo de Caracteres:** El campo `txtComentarioQuiebre` cuenta con indicador visual reactivo de caracteres (`15 / 500`), informando al operador cuándo se alcanza el umbral mínimo exigido.
3. **Manejo Accesible de Teclado:** Se soporta cierre rápido mediante tecla `Escape` y navegación accesible mediante teclado (`Tab` / `Shift+Tab`) para todos los controles del diálogo modal.
4. **Prevención de Operaciones Duplicadas:** Al confirmarse la derivación, `btnConfirmarQuiebre` se bloquea y muestra un spinner overlay (`spnProcesandoQuiebre`) para evitar envíos múltiples concurrentes.

