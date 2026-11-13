---
id: HU-MAS-034
title: "Especificación Funcional: Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-034 -- Especificación Funcional: Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC / EECC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 6: Validación de Anulación de Posición OC)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/validarAnulacionOcOpex`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el proceso de formalización y confirmación administrativa para la **Anulación de Posiciones de Orden de Compra OPEX** en Más Despliegue. Permite a los Administradores de Órdenes de Compra y Analistas de Gestión Económica (GETEC) revisar las solicitudes de baja de posiciones de gasto operativo generadas por desistimiento de servicios o regularización de ítems, confirmar de forma explícita la desafección presupuestal de la posición sobre el expediente de la obra y conmutar la solicitud de estado `PENDIENTE` al estado definitivo **`ATENDIDO`**, garantizando plena trazabilidad y auditoría.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre la acción de anulación (icono de maletín/baja) en una solicitud de anulación de posición OPEX en estado `PENDIENTE`, visualizar el diálogo modal de confirmación con los datos de la obra y posición de gasto a desafectar, y confirmar la baja administrativa.
* **Para:** Desvincular formalmente los compromisos presupuestales de gasto corriente imputados a la cuenta contable y Centro de Costos (CECO) de la gerencia operativa (`RN-MAS-003`), regularizando el expediente para su archivo o replanificación con registro inmutable de auditoría (`RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Administrador de OC** | `ROLE_ADMIN_OC` | Verificación de pertinencia de la anulación de la posición, confirmación en el diálogo modal y formalización de la baja administrativa. |
| **Analista GETEC** | `ROLE_GETEC` | Revisión económica de la desafección presupuestal en la cuenta de gasto operativo y confirmación de la anulación. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y autenticada con los permisos requeridos para la gestión de órdenes de compra OPEX.
2. La solicitud seleccionada en la bandeja debe corresponder a un trámite de tipo `ANULACIÓN DE POSICIÓN OC OPEX` y encontrarse en estado `PENDIENTE`.
3. La obra y posición de orden de compra asociada deben existir y estar activas en el sistema.

### 3.2 Disparadores
* El usuario hace clic sobre el icono de acción de anulación `icnAnularPosicionOc` en la fila correspondiente a una solicitud de anulación de posición en estado `PENDIENTE` dentro de la grilla de la bandeja OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación e Intención"]
        start_node(["🟢 Inicio: Clic en icnAnularPosicionOc"]) --> check_status{"¿Solicitud tipo Anulación y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_modal["🪟 Desplegar Diálogo mdlConfirmarAnulacionOpex"]
    end

    subgraph S2 ["2. Confirmación Explícita"]
        open_modal --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, OC, Posición y CECO"]
        show_summary --> user_choice{"¿Confirmación del Operador?"}
        user_choice -- "Cancelar" --> close_modal["Cerrar Diálogo sin Cambios"]
        user_choice -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarAnulacion"]
    end

    subgraph S3 ["3. Persistencia y Cierre"]
        click_confirm --> save_baja["📝 Registrar Baja de Posición y Actualizar Solicitud a ATENDIDO"]
        save_baja --> save_audit["🔒 Registrar Traza Inmutable de Auditoría"]
        save_audit --> show_toast["🔔 Mostrar Notificación: Anulación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Posición OPEX Anulada"])
        close_modal --> end_node
    end
```

---

## 5. Descripción Detallada de Pasos y Reglas de Negocio

### Paso 1: Selección de Solicitud y Apertura de Diálogo de Confirmación
* **Acción:** El usuario localiza en la bandeja de órdenes de compra OPEX una solicitud con tipo `ANULACIÓN DE POSICIÓN` y estado `PENDIENTE`.
* **Comportamiento UI:** La columna de acciones presenta habilitado el botón `icnAnularPosicionOc`. Al pulsarlo, el sistema despliega el diálogo modal interactivo `mdlConfirmarAnulacionOpex`.
* **Regla:** Si la solicitud no se encuentra en estado `PENDIENTE`, el botón de anulación permanece deshabilitado.

### Paso 2: Revisión de Información y Confirmación del Operador
* **Acción:** En el diálogo de confirmación `mdlConfirmarAnulacionOpex`, el sistema presenta al usuario el texto descriptivo informativo:
  *"¿Está seguro de confirmar la anulación de la posición de Orden de Compra para la solicitud {codigoSolicitud} e Itemplan {itemplan}? Esta acción registrará la baja de la posición OPEX en el maestro de obra."*
* **Opciones del Usuario:**
  * Si pulsa `btnCancelarAnulacion`, el diálogo se descarta de inmediato sin alterar ningún dato en el sistema.
  * Si pulsa `btnConfirmarAnulacion`, se bloquea el modal con un indicador de carga reactivo (`spnProcesandoAnulacion`) y se envía la solicitud de confirmación hacia el servidor.

### Paso 3: Persistencia de la Baja Administrativa y Notificación
* **Acción:** El sistema procesa la baja de la posición OPEX, conmuta el estado de la solicitud a `ATENDIDO`, almacena la fecha y el usuario validador, y registra la traza de auditoría.
* **Comportamiento UI:** Tras recibir la respuesta exitosa:
  1. Se cierra automáticamente el diálogo modal.
  2. Se muestra la notificación flotante `tstNotificacionAnulacion`: `"Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."` (`MSG-MAS-SUC-016`).
  3. La grilla actualiza reactivamente la fila correspondiente, reflejando el estado `ATENDIDO` y deshabilitando la acción de anulación.

---

## 6. Catálogo de Componentes de Interfaz

| Identificador Componente | Tipo de Control | Ubicación / Contexto | Descripción Funcional y Comportamiento |
|---|---|---|---|
| `icnAnularPosicionOc` | Botón con icono de acción | Grilla de Bandeja OPEX (columna Acciones) | Habilitado solo en filas con tipo `ANULACIÓN DE POSICIÓN` y estado `PENDIENTE`. Abre el diálogo `mdlConfirmarAnulacionOpex`. |
| `mdlConfirmarAnulacionOpex` | Diálogo Modal Interactivo | Capa modal (overlay) | Contenedor principal con encabezado, mensaje informativo y botones de decisión. |
| `lblMensajeConfirmacionAnulacion` | Etiqueta de texto informativo | Cuerpo de `mdlConfirmarAnulacionOpex` | Despliega el texto de advertencia con el código de solicitud y código de obra afectados. |
| `btnConfirmarAnulacion` | Botón primario de acción (destructivo) | Pie de `mdlConfirmarAnulacionOpex` | Ejecuta la confirmación de baja de la posición. Muestra spinner y previene doble clic durante el envío. |
| `btnCancelarAnulacion` | Botón secundario de descarte | Pie de `mdlConfirmarAnulacionOpex` | Cierra el diálogo modal sin realizar modificaciones en el sistema. |
| `spnProcesandoAnulacion` | Indicador de progreso (Spinner) | Overlay sobre diálogo | Visible únicamente mientras se procesa la confirmación en el servidor. |
| `tstNotificacionAnulacion` | Notificación flotante (Toast) | Esquina superior derecha | Presenta el mensaje de éxito `MSG-MAS-SUC-016` tras la confirmación exitosa. |

---

## 7. Matriz de Mensajes y Notificaciones al Usuario

| Código de Mensaje | Evento Disparador | Tipo de Mensaje | Texto Literal Desplegado en Interfaz |
|---|---|---|---|
| `MSG-MAS-SUC-016` | Confirmación exitosa de la anulación de posición OPEX | Éxito (Verde) | *"Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."* |
| `MSG-MAS-OPE-001` | Sesión inactiva o credenciales expiradas al intentar confirmar | Seguridad (Rojo) | *"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."* |
| `MSG-MAS-ERR-005` | Intento de confirmar una solicitud que ya no está en estado PENDIENTE | Error (Ámbar) | *"La solicitud ya fue procesada o no se encuentra en estado pendiente."* |

---

## 8. Reglas de Negocio Funcionales Vinculadas

* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Cada solicitud de anulación identifica unívocamente la posición de compra y el expediente de obra asociado.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda validación de anulación registra formalmente el usuario aprobador, la marca temporal exacta y el estado resultante `ATENDIDO`.
* **`RN-GLO-002` (Control de Concurrencia y Consistencia Operativa):** El sistema garantiza que una solicitud no pueda ser procesada o anulada en paralelo por más de un operador de forma simultánea.

---

## 9. Escenarios de Aceptación BDD (Gherkin)

### Escenario 1: Confirmación Exitosa de la Anulación de Posición OPEX (Happy Path)
* **Dado que** el usuario autenticado cuenta con el rol `ROLE_ADMIN_OC` y visualiza la bandeja de órdenes de compra OPEX,
* **Y** existe una solicitud con código `"SOL-OPEX-2026-0089"` de tipo `"ANULACIÓN DE POSICIÓN"` en estado `"PENDIENTE"`,
* **Cuando** hace clic en el botón `icnAnularPosicionOc` de dicha solicitud,
* **Y** se despliega el diálogo modal `mdlConfirmarAnulacionOpex` con el resumen de la obra y posición,
* **Y** hace clic en el botón `btnConfirmarAnulacion`,
* **Entonces** el diálogo se cierra automáticamente,
* **Y** el sistema muestra la notificación `MSG-MAS-SUC-016`: *"Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."*,
* **Y** el estado de la solicitud en la grilla cambia reactivamente a `"ATENDIDO"`,
* **Y** el botón `icnAnularPosicionOc` queda deshabilitado para esa fila.

### Escenario 2: Descarte y Cancelación en el Diálogo Modal
* **Dado que** el operador ha abierto el diálogo `mdlConfirmarAnulacionOpex` sobre una solicitud en estado `"PENDIENTE"`,
* **Cuando** presiona el botón `btnCancelarAnulacion` o la tecla `Escape`,
* **Entonces** el modal se cierra de forma inmediata,
* **Y** la solicitud permanece inalterada en estado `"PENDIENTE"`,
* **Y** no se emite ninguna transacción ni cambio de estado hacia el servidor.

---

## 10. Consideraciones de Usabilidad y Accesibilidad

1. **Prevención de Errores Críticos (Poka-Yoke):** La anulación de una posición es una acción de impacto financiero y operativo. El diálogo de confirmación exige una acción deliberada del usuario antes de proceder.
2. **Estilo Destructivo Seguro:** El botón `btnConfirmarAnulacion` utiliza diseño visual de advertencia (`btn-danger`) claramente diferenciado del botón de cancelación neutro (`btn-outline-secondary`).
3. **Manejo de Teclado y Foco:** Al abrir el diálogo, el foco se posiciona automáticamente en `btnCancelarAnulacion` para evitar confirmaciones accidentales al presionar la tecla Enter. La tecla `Escape` descarta el diálogo de forma segura.
4. **Retroalimentación Asíncrona Inmediata:** Mientras la operación es procesada en el backend, el botón de confirmación muestra un spinner y se bloquea frente a dobles pulsaciones, previniendo condiciones de carrera.

