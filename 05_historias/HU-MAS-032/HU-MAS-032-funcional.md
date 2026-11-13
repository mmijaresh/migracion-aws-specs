---
id: HU-MAS-032
title: "Especificación Funcional: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-032 -- Especificación Funcional: Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Analistas QA y Gestores de Negocio (TDP / GETEC).  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 4: Validación de Edición de OC OPEX)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/valSolEdiOCopex`  
> **Sistema Target:** Consola Unificada de Órdenes de Compra Más Despliegue (Angular 18+)

---

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito Operativo
El requerimiento funcional implementa el circuito de validación y conciliación económica para solicitudes de **Edición de Orden de Compra OPEX** en Más Despliegue. Permite a los Administradores de OC y analistas de finanzas examinar la variación entre el importe inicial cotizado de la orden de compra y el nuevo monto liquidado en campo devuelto por las actividades de mano de obra de transporte y mantenimiento (`RN-MAS-006`). Al confirmar la validación, el sistema conmuta la solicitud al estado **`ATENDIDO`**, actualiza el costo vigente de la obra en el maestro de proyectos y desbloquea de manera automática cualquier solicitud de certificación asociada que se encuentre retenida en espera de edición (`RN-MAS-008`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic en el icono de validación (check verde) sobre una solicitud de Edición de OC OPEX en estado `PENDIENTE`, revisar el resumen económico comparativo en un diálogo modal y confirmar la operación.
* **Para:** Conciliar formalmente el gasto operativo ejecutado contra el compromiso presupuestal de la obra, mantener la consistencia financiera en el sistema y habilitar sin retrasos la tramitación de la certificación contable definitiva (`RN-MAS-006`, `RN-MAS-008`, `RN-GLO-001`).

---

## 2. Actores y Permisos Funcionales

| Actor de Negocio | Rol del Sistema | Responsabilidades y Acciones Permitidas |
|---|---|---|
| **Administrador de OC** | `ROLE_ADMIN_OC` | Evaluación de la justificación técnica de la edición, aprobación transaccional y regularización de solicitudes. |
| **Analista GETEC** | `ROLE_GETEC` | Verificación de la imputación contable, control del balance de la Línea OPEX y conciliación económica. |

---

## 3. Precondiciones y Disparadores del Proceso

### 3.1 Precondiciones
1. El usuario debe poseer una sesión activa y contar con el permiso funcional de validación de ediciones de órdenes de compra OPEX.
2. La solicitud seleccionada debe corresponder a una adenda de tipo `EDICIÓN OC` y encontrarse en estado `PENDIENTE`.
3. Debe existir una discrepancia conciliada entre el costo original de la OC y el monto total liquidado devuelto (`RN-MAS-006`).

### 3.2 Disparadores
* El usuario hace clic sobre el icono de check verde `icnValidarEdicion` en la fila correspondiente a una solicitud de edición en estado `PENDIENTE` dentro de la bandeja principal de OC OPEX.

---

## 4. Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Intención"]
        start_node(["🟢 Inicio: Clic en icnValidarEdicion"]) --> check_status{"¿Solicitud tipo EDICIÓN y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_dialog["🪟 Desplegar Diálogo mdlValidarEdicionOpex"]
    end

    subgraph S2 ["2. Confirmación de Validación de Edición"]
        open_dialog --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, Monto Original vs Monto Devuelto"]
        show_summary --> user_decision{"¿Decisión del Operador?"}
        user_decision -- "Cancelar" --> close_dialog["Cerrar Diálogo sin Cambios"]
        user_decision -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarEdicion"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cascada"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar Solicitud a ATENDIDO con usuario y marca temporal"]
        update_sol --> update_obra["📝 Actualizar costo de la obra con el monto devuelto"]
        update_obra --> check_pending_cert{"¿Existe Solicitud de Certificación en Espera de Edición?"}
        check_pending_cert -- "Sí" --> release_cert["🚀 Actualizar Solicitud de Certificación a PENDIENTE"]
        check_pending_cert -- "No" --> commit_tx["✅ Confirmar Transacción"]
        release_cert --> commit_tx
        commit_tx --> show_toast["🔔 Notificar: 'Se validó la solicitud de edición exitosamente'"]
        show_toast --> refresh_grid["🔄 Actualizar Fila a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Edición OPEX Conciliada"])
        close_dialog --> end_node
    end
```

---

## 5. Descripción Detallada del Flujo Funcional

### 5.1 Flujo Principal: Validación de Edición y Conciliación (Happy Path)
1. **Identificación de la Solicitud:** En la grilla de la bandeja OPEX, el operador ubica una solicitud con badge `EDICIÓN OC` en estado `PENDIENTE` y presiona el icono `icnValidarEdicion`.
2. **Despliegue del Diálogo Modal:** El sistema abre el modal de confirmación `mdlValidarEdicionOpex` y presenta el resumen económico:
   - Código de solicitud y código del Itemplan.
   - Denominación de la obra, subproyecto y contratista adjudicada.
   - Importe original cotizado en la Orden de Compra (`lblMontoOriginal`).
   - Nuevo importe devuelto correspondiente a las partidas valorizadas en campo (`lblMontoDevuelto`), resaltado en color verde.
3. **Ingreso Opcional de Observaciones:** El analista puede ingresar una justificación o comentario de control en `txtComentarioValidacion`.
4. **Confirmación Transaccional:** El operador pulsa el botón `Confirmar Validación` (`btnConfirmarEdicion`). Se activa el indicador visual de progreso `spnValidandoEdicion`.
5. **Actualizaciones en Cascada del Sistema:**
   - La solicitud de edición conmuta su estado a **`ATENDIDO`**, registrando el nombre del usuario validador y la fecha/hora exacta de la resolución.
   - El sistema actualiza el costo vigente de mano de obra en el maestro de la obra con el nuevo monto devuelto.
   - Si la obra registra una solicitud de certificación retenida en estado `EN ESPERA DE EDICION`, el sistema la promueve automáticamente al estado **`PENDIENTE`** (`RN-MAS-008`).
6. **Notificación y Actualización de la Vista:** Se emite la notificación de éxito `MSG-MAS-SUC-014` (*"Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra."*), se cierra el diálogo modal y la fila en la grilla se refresca mostrando el badge verde `ATENDIDO`.

### 5.2 Flujos Alternativos y Excepcionales
* **FA-1: Cancelación de la Acción:** Si el operador pulsa `Cancelar` (`btnCancelarEdicion`), el modal se cierra de inmediato sin aplicar modificaciones en los registros.
* **FA-2: Sesión Expirada durante la Confirmación:** Si el token de seguridad del usuario ha caducado, el sistema interrumpe la operación y despliega la notificación de alerta `MSG-MAS-OPE-001` solicitando volver a iniciar sesión.

---

## 6. Catálogo de Componentes de Interfaz y Comportamiento UI

### 6.1 Disparador en la Grilla Principal
* **`icnValidarEdicion`:** Botón con icono de check verde (`btn-success`). Se muestra habilitado únicamente en filas de solicitudes de edición en estado `PENDIENTE`.

### 6.2 Componentes del Diálogo Modal (`mdlValidarEdicionOpex`)
* **`mdlValidarEdicionOpex`:** Ventana modal flotante con encabezado *"Validación de Solicitud de Edición de OC OPEX"*.
* **`lblCodigoSolicitudEdicion`:** Muestra el código correlativo `YYYY-MM-XXXXX`.
* **`lblItemplanEdicion`:** Muestra el código de la obra `26-XXXXXXXXXX`.
* **`lblMontoOriginal`:** Etiqueta con el importe cotizado previo de la OC en formato moneda (`S/ 0,000.00`).
* **`lblMontoDevuelto`:** Etiqueta destacada en color verde con el nuevo importe liquidado conciliado (`S/ 0,000.00`).
* **`txtComentarioValidacion`:** Campo de texto multilínea para observaciones del operador (máximo 255 caracteres).
* **`btnConfirmarEdicion`:** Botón principal de acción (`btn btn-primary`) para enviar la validación.
* **`btnCancelarEdicion`:** Botón secundario (`btn btn-outline-secondary`) para desestimar el modal.
* **`spnValidandoEdicion`:** Indicador de carga animado activo durante el procesamiento de la mutación.
* **`tstNotificacionEdicion`:** Notificación Toast para feedback de confirmación o alerta.

---

## 7. Reglas de Negocio Aplicables (Glosario SSOT)

* **`RN-MAS-006` (Disparo y Conciliación de Solicitud de Edición de OC):** Cuando el monto liquidado difiere del importe original de la OC, se valida la adenda y se actualiza el saldo de gasto operativo de la obra.
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Al validar satisfactoriamente la edición, el sistema verifica si existe una solicitud de certificación retenida en estado `EN ESPERA DE EDICION`. De ser así, la transiciona automáticamente a estado `PENDIENTE`, permitiendo que el flujo continúe hacia la certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Toda resolución transaccional audita de forma inmutable el usuario validador, fecha, hora, dirección IP y el cambio de estado a `ATENDIDO`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La mutación se ejecuta bajo aislamiento transaccional para impedir sobreescrituras simultáneas o inconsistencias de saldos entre gestores.

---

## 8. Matriz de Mensajes y Notificaciones

| Código Oficial | Nivel / Tipo | Canal / Componente | Mensaje Literal de Negocio | Causa Disparadora |
|---|---|---|---|---|
| `MSG-MAS-OPE-001` | Alerta / Error | Notificación Toast | *"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."* | Token de sesión expirado durante el envío. |
| `MSG-MAS-SUC-014` | Éxito | Notificación Toast | *"Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra."* | Validación y conciliación de edición procesada con éxito. |

---

## 9. Criterios de Aceptación (Escenarios BDD Gherkin)

### Escenario 1: Validación Exitosa de Edición de OC OPEX (Happy Path)
* **Dado que** el Administrador de OC visualiza una solicitud de edición en estado `PENDIENTE`,
* **Cuando** hace clic en `icnValidarEdicion` y confirma en `mdlValidarEdicionOpex` pulsando `btnConfirmarEdicion`,
* **Entonces** el sistema actualiza la solicitud al estado `ATENDIDO`,
* **Y** persiste el nuevo importe devuelto en los datos maestros de la obra,
* **Y** emite la notificación `"Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra."` (`MSG-MAS-SUC-014`),
* **Y** actualiza la fila en la grilla reflejando el estado atendido.

### Escenario 2: Liberación en Cascada de Solicitud de Certificación en Espera
* **Dado que** la obra vinculada registra una solicitud de certificación en estado `EN ESPERA DE EDICION`,
* **Cuando** el usuario confirma satisfactoriamente la validación de la edición,
* **Entonces** el sistema actualiza automáticamente dicha solicitud de certificación al estado `PENDIENTE` (`RN-MAS-008`),
* **Y** dicha solicitud queda habilitada de inmediato para su posterior procesamiento.

### Escenario 3: Cancelación del Diálogo sin Modificaciones
* **Dado que** el operador abrió el modal de validación de edición,
* **Cuando** pulsa el botón `btnCancelarEdicion`,
* **Entonces** el diálogo se cierra de inmediato,
* **Y** la solicitud permanece intacta en estado `PENDIENTE` sin ninguna modificación.

---

## 10. Dependencias e Impacto Cross-Domain

* **Pre-requisitos Funcionales:**
  * `HU-MAS-029`: Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC OPEX.
* **Historias Sucesoras Habilitadas:**
  * `HU-MAS-033`: Certificación Operativa Individual de Solicitudes de OC OPEX con Asignación de Código Contable.

