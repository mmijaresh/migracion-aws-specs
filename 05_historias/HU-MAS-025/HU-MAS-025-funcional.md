---
id: HU-MAS-025
title: "Especificación Funcional: Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-025 -- Especificación Funcional: Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX

> **Audiencia:** Product Owners, Analistas de Negocio, Especialistas de Gestión Económica, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historias Conexas:** [HU-MAS-022 (Auditoría Modal de Detalle de Obra y POs)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-022/HU-MAS-022.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (GETEC)
* **Quiero:** Seleccionar la acción de anulación (icono maletín/baja) en la bandeja sobre una solicitud de Anulación de Posición de OC en estado PENDIENTE, visualizar el diálogo modal de confirmación con los datos de la obra y posición a desafectar, y confirmar la baja administrativa
* **Para:** Procesar formalmente la desvinculación y baja de posiciones de compra solicitadas para una obra en Más Despliegue, liberando las reservas presupuestarias en el elemento PEP 2 de SAP ERP (`RN-MAS-003`, `RN-GLO-001`), transitar la solicitud al estado ATENDIDO y regularizar el expediente de compras para su archivo o replanificación contractual.

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Desafectación Presupuestaria Oportuna:** Dar de baja definitiva a compromisos y posiciones de órdenes de compra canceladas en campo, liberando el techo presupuestal reservado en SAP ERP.
* **Confirmación Asistida y Segura:** Evitar anulaciones accidentales exigiendo una confirmación explícita mediante un diálogo modal centrado con el resumen descriptivo de la obra y posición afectada.
* **Cierre Formal de Trámite:** Transicionar la solicitud de anulación al estado ATENDIDO, garantizando la consistencia del expediente para posteriores auditorías financieras.
* **Trazabilidad Inalterable:** Registrar de forma automática la identidad del operador y la marca de tiempo de la anulación.

### 2.2 Alcance
* **Dentro del Alcance:**
  * Activación del botón de acción (`icnAnularPosicionOc`) exclusivamente en filas con tipo de solicitud Anulación de Posición en estado PENDIENTE.
  * Diálogo modal interactivo (`mdlConfirmarAnulacion`) con mensaje preventivo y resumen de la solicitud, Itemplan y monto desafectado.
  * Confirmación explícita por parte del analista (`btnConfirmarAnulacion`) con protección contra pulsaciones múltiples.
  * Transición de la solicitud al estado ATENDIDO con registro del usuario ejecutor y fecha.
  * Notificación flotante de éxito (`tstNotificacionAnulacion`) y refresco dinámico de la bandeja de órdenes de compra.
* **Fuera del Alcance:**
  * Tratamiento de solicitudes que caen en quiebre presupuestal (atendido en [HU-MAS-026](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-026/HU-MAS-026-input.md)).
  * Edición de montos de compra (atendida en [HU-MAS-023](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-023/HU-MAS-023.md)).
  * Certificación contable de órdenes de compra (atendida en [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-024/HU-MAS-024.md)).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Gestiona los estados y expedientes de compra; ejecuta la confirmación de anulación de posiciones. | Visualización, confirmación de baja y actualización de estado en la bandeja CAPEX. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Controla las liberaciones presupuestales de capital y concilia cancelaciones de compras con SAP. | Visualización, confirmación de baja y auditoría presupuestal. |
| **Gestor de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`)** | Supervisa el replanteo técnico y obras en ejecución. | Solo lectura en la bandeja; el botón de anulación permanece inactivo o no visible. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo y Verificación de Estado"]
        start_node(["🟢 Inicio: Clic en icnAnularPosicionOc"]) --> check_status{"¿Solicitud es Anulación y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_modal["🪟 Desplegar Modal mdlConfirmarAnulacion"]
    end

    subgraph S2 ["2. Confirmación Explícita del Operador"]
        open_modal --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, OC y Monto"]
        show_summary --> user_decision{"¿Operador confirma anulación?"}
        user_decision -- "No / Cancelar" --> cancel_action["Cerrar Diálogo sin Cambios"]
        user_decision -- "Sí / Confirmar" --> click_confirm["👆 Clic en btnConfirmarAnulacion"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cierre"]
        click_confirm --> start_tx["💾 Iniciar Transacción de Anulación"]
        start_tx --> update_sol["📝 Actualizar solicitud a ATENDIDO (registro de usuario y fecha)"]
        update_sol --> commit_tx["✅ Confirmar Operación y Enviar Evento Kafka"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionAnulacion: MSG-MAS-SUC-010"]
        show_toast --> refresh_grid["🔄 Actualizar fila en la bandeja a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Posición Anulada"])
        cancel_action --> end_node
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnAnularPosicionOc`** | Botón Icono (Maletín / Baja) | Sí | Abre el diálogo modal de confirmación de anulación de la posición. | Solo visible y habilitado si la solicitud es de tipo Anulación (`tipo_solicitud == 4`) y se encuentra en estado `PENDIENTE`. |
| **`mdlConfirmarAnulacion`** | Diálogo Modal (MatDialog) | Sí | Ventana emergente centrada para solicitar la confirmación explícita de la baja. | Modal centrado con fondo atenuado, captura el foco de teclado y admite tecla Escape. |
| **`lblMensajeConfirmacionAnulacion`** | Etiqueta Descriptiva / Warning | Sí | Presenta el mensaje preventivo advirtiendo sobre el impacto de la baja. | Tipografía destacada con icono de advertencia (`¿Está seguro de confirmar...?`). |
| **`btnConfirmarAnulacion`** | Botón Primario Destructivo | Sí | Ejecuta la petición transaccional hacia el backend para consumar la baja. | Estilo `btn-danger`; previene pulsaciones múltiples y activa spinner interno durante el guardado. |
| **`btnCancelarAnulacion`** | Botón de Descarte | No | Cierra el diálogo modal sin alterar la solicitud. | Restablece el formulario y cierra el modal limpiamente. |
| **`spnProcesandoAnulacion`** | Indicador de Progreso / Spinner | No | Informa al usuario que la anulación está siendo persistida en servidor. | Bloquea la interacción del modal mientras el backend responde. |
| **`tstNotificacionAnulacion`** | Notificación Flotante (Toast) | Sí | Despliega el resultado de éxito tras confirmar la anulación. | Muestra el mensaje oficial de éxito durante 4 segundos. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-003` [Identificador Único y Trazabilidad de Solicitud de OC]
* Toda solicitud de anulación cuenta con un código correlativo unívoco anual y vincula estrictamente una única obra (Itemplan base), garantizando la trazabilidad histórica de los expedientes de compra.

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]
* Al procesar la anulación de la posición, el sistema estampa de forma automática e inalterable el identificador del analista ejecutor (`usuario_valida`), la fecha y hora exacta de resolución (`fecha_valida`) y transiciona el estado de la solicitud a `ATENDIDO` (`2`).

### `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]
* El control de concurrencia impide que dos operadores confirmen o modifiquen simultáneamente la misma solicitud de anulación de posición de compra.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-003`** | Seguridad | Sesión inactiva o token OAuth2 expirado durante la operación. | `tstNotificacion` (Toast Ámbar) | "Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión." |
| **`MSG-MAS-ADM-007`** | Error Integridad | La solicitud no registra relación válida con un Itemplan en base de datos. | `tstNotificacion` (Toast Rojo) | "Error interno: la solicitud no cuenta con Itemplan asociado." |
| **`MSG-MAS-SUC-010`** | Éxito Operativo | Confirmación exitosa de la anulación de la posición de compra. | `tstNotificacionAnulacion` (Toast Verde) | "Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente." |
| **`MSG-MAS-WRN-003`** | Conflicto Concurrente | La solicitud fue validada o cancelada por otro operador en paralelo. | `tstNotificacion` (Toast Ámbar) | "SOLICITUD ATENDIDA / CANCELADA" |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-025 @smoke @happy_path
Scenario: Confirmación y anulación exitosa de posición de OC CAPEX
  Given que el Administrador de OC con permisos autorizados visualiza la bandeja de OC CAPEX
  And la solicitud de anulación "2026-03-00105" se encuentra en estado "PENDIENTE"
  When el usuario hace clic en el icono "icnAnularPosicionOc"
  And en el modal de confirmación "mdlConfirmarAnulacion" pulsa "btnConfirmarAnulacion"
  Then el sistema procesa la transacción exitosamente
  And actualiza la solicitud al estado "ATENDIDO"
  And registra el usuario y fecha de validación en la base de datos
  And emite la notificación "Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente." (MSG-MAS-SUC-010)
  And actualiza la fila en la bandeja reflejando el estado ATENDIDO

@HU-MAS-025 @alternative @cancel_dialog
Scenario: Cancelación del diálogo modal sin mutación de datos
  Given el modal "mdlConfirmarAnulacion" desplegado
  When el analista pulsa el botón "btnCancelarAnulacion" o hace clic fuera del modal
  Then el diálogo se cierra inmediatamente sin enviar ninguna petición al servidor
  And la solicitud permanece intacta en estado "PENDIENTE"

@HU-MAS-025 @negative @concurrency_conflict
Scenario: Conflicto de concurrencia al intentar anular una solicitud ya procesada
  Given que otro operador atendió previamente la solicitud de anulación
  When el usuario intenta confirmar la anulación
  Then el servidor rechaza la operación informando conflicto concurrente
  And despliega la alerta "SOLICITUD ATENDIDA / CANCELADA"

@HU-MAS-025 @negative @orphan_request
Scenario: Detección y rechazo de solicitud huérfana sin Itemplan
  Given una solicitud corrupta sin asociación a un Itemplan válido
  When se intenta confirmar la anulación
  Then el sistema detiene el avance y despliega "Error interno: la solicitud no cuenta con Itemplan asociado." (MSG-MAS-ADM-007)
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Protección contra Doble Clic:** El botón de confirmación debe deshabilitarse inmediatamente tras la primera pulsación para evitar envíos transaccionales redundantes.
* **Consistencia de Expediente:** La anulación atiende la solicitud administrativa dejando el registro inmutable para consulta en auditorías.
* **Trazabilidad Funcional:** La anulación concluye el ciclo de vida de la solicitud originada en la bandeja general ([HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)).

---

## 10. Glosario de Términos Funcionales

* **Solicitud de Anulación de Posición de OC:** Requerimiento administrativo mediante el cual se formaliza la desvinculación y baja de una línea o partida de compra que ya no será ejecutada en campo.
* **Desafectación Presupuestal:** Proceso administrativo-financiero mediante el cual se devuelven los recursos económicos comprometidos al saldo disponible del elemento PEP 2 en SAP ERP.
* **Estado Atendido:** Condición final de una solicitud administrativa que certifica la conclusión de las operaciones del trámite.

