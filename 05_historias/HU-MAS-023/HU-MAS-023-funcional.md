---
id: HU-MAS-023
title: "Especificación Funcional: Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-023 -- Especificación Funcional: Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP

> **Audiencia:** Product Owners, Analistas de Negocio, Especialistas de Gestión Económica, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historia Sucesora:** [HU-MAS-024 (Certificación Operativa Individual de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica y Finanzas (GETEC)
* **Quiero:** Seleccionar la acción de validación (icono check verde) sobre una solicitud de Edición de OC en estado PENDIENTE dentro de la bandeja de órdenes de compra CAPEX, ingresar el monto de Costo SAP conciliado en el modal interactivo, validar en tiempo real que la diferencia frente al costo liquidado en Web PO no supere la tolerancia permitida de S/ 1.00 ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$), y confirmar la persistencia atómica
* **Para:** Conciliar fielmente los montos ejecutados en campo con los compromisos financieros registrados en SAP ERP MM/FI (`RN-MAS-006`), actualizar el maestro de obras al estado atendido y liberar de manera automática cualquier solicitud de certificación que se encuentre retenida en espera de edición (`RN-MAS-008`), garantizando la continuidad del ciclo presupuestal sin desfases contables.

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Conciliación Económica Rigurosa:** Asegurar que las adendas de costo generadas durante la ejecución de obra móvil se alineen milimétricamente con los valores registrados en SAP ERP.
* **Control de Tolerancia Comercial:** Evitar diferencias no autorizadas entre el costo liquidado en Web PO y el costo registrado en SAP, restringiendo la variación a un margen máximo estricto de S/ 1.00 (`RN-MAS-006`).
* **Automatización del Circuito de Certificación:** Desbloquear automáticamente las solicitudes de certificación contable que hubieran quedado retenidas por adendas pendientes, eliminando tareas manuales repetitivas (`RN-MAS-008`).
* **Trazabilidad y Auditoría:** Registrar la fecha, hora exacta y la identidad del analista que valida la edición de la orden de compra.

### 2.2 Alcance
* **Dentro del Alcance:**
  * Activación condicional del icono de validación (`icnValidarEdicion`) en la bandeja de OC CAPEX solo para solicitudes de tipo Edición en estado PENDIENTE.
  * Diálogo modal interactivo (`mdlValidarEdicion`) con despliegue del costo liquidado en Web PO (`lblCostoWebPo`), cuadro de ingreso para Costo SAP (`txtCostoSap`) y cálculo en tiempo real de la diferencia (`lblDiferenciaCalculada`).
  * Validación reactiva en cliente y en servidor de la regla de tolerancia ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$).
  * Transición de la solicitud al estado ATENDIDO.
  * Desbloqueo y promoción automática de solicitudes de certificación asociadas en espera de edición al estado PENDIENTE.
  * Notificación flotante de confirmación y refresco reactivo de la bandeja.
* **Fuera del Alcance:**
  * Procesamiento masivo por archivo Excel (atendido específicamente en [HU-MAS-017](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-017/HU-MAS-017.md)).
  * Certificación contable de la orden de compra (gestionada en [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)).
  * Anulación de órdenes de compra o envío a quiebre presupuestal (atendidos en historias subsiguientes).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Administra el ciclo de vida de las solicitudes de OC y valida transacciones de edición en la bandeja CAPEX. | Validación individual completa, visualización de montos y confirmación de edición. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Controla el presupuesto CAPEX, concilia los montos contra SAP ERP y autoriza las adendas de costo de obra. | Validación individual completa, confirmación y desbloqueo de certificaciones. |
| **Gestor de Despliegue Móvil (`ROLE_GESTOR_DESPLIEGUE`)** | Supervisa el avance físico y económico de las obras en campo. | Solo lectura en la bandeja; el icono de validación permanece deshabilitado u oculto. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Ingreso de Datos"]
        start_node(["🟢 Inicio: Clic en icnValidarEdicion"]) --> check_status{"¿Solicitud es Edición y estado PENDIENTE?"}
        check_status -- "No" --> err_invalid_state["⚠️ Solicitud No Apta para Edición"]
        check_status -- "Sí" --> open_dialog["🪟 Desplegar Modal mdlValidarEdicion"]
        open_dialog --> show_web_cost["📋 Mostrar Costo Liquidado Web PO: lblCostoWebPo"]
        show_web_cost --> input_sap_cost["📝 Operador digita Costo SAP en txtCostoSap"]
    end

    subgraph S2 ["2. Validación Algorítmica de Tolerancia (RN-MAS-006)"]
        input_sap_cost --> calc_live["🔢 Cálculo reactivo: delta = |Costo SAP - Costo Web PO|"]
        calc_live --> eval_live{"¿delta <= S/ 1.00?"}
        eval_live -- "Sí" --> live_green["🟢 Mostrar lblDiferenciaCalculada en verde"]
        live_green --> enable_btn["Habilitar btnConfirmarEdicion"]
        eval_live -- "No" --> live_red["🔴 Mostrar lblDiferenciaCalculada en rojo"]
        live_red --> disable_btn["Bloquear btnConfirmarEdicion"]

        enable_btn --> click_submit["👆 Operador hace clic en btnConfirmarEdicion"]
        click_submit --> check_numeric{"¿Costo SAP numérico mayor a cero?"}
        check_numeric -- "No" --> err_numeric["⚠️ MSG-MAS-ADM-001: Debe ingresar el costo correctamente."]
        check_numeric -- "Sí" --> check_server_tolerance{"¿Servidor confirma delta <= 1.00?"}
        check_server_tolerance -- "No" --> err_tolerance["⚠️ MSG-MAS-ADM-002: LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO."]
    end

    subgraph S3 ["3. Persistencia y Cascada (RN-MAS-008)"]
        check_server_tolerance -- "Sí" --> start_tx["💾 Iniciar Transacción de Validación"]
        start_tx --> update_sol["📝 Actualizar solicitud a ATENDIDO (registro de usuario y fecha)"]
        update_sol --> update_obra["📝 Actualizar maestro de obra con nuevo Costo SAP"]
        update_obra --> check_pending_cert{"¿Existe certificación retenida en espera de edición?"}
        check_pending_cert -- "Sí" --> release_cert["🚀 Promover certificación a PENDIENTE (RN-MAS-008)"]
        check_pending_cert -- "No" --> commit_tx["✅ Confirmar Operación"]
        release_cert --> commit_tx
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionEdicion: Validación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar fila en grilla a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Edición Conciliada"])
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnValidarEdicion`** | Botón Icono (Check verde) | Sí | Abre el diálogo modal de validación para la solicitud seleccionada. | Solo visible y habilitado si la solicitud es de tipo Edición (`tipo_solicitud == 2`) y se encuentra en estado `PENDIENTE`. |
| **`mdlValidarEdicion`** | Diálogo Modal Emergente | Sí | Contenedor centrado para la conciliación económica de la adenda de costo. | Captura el foco de pantalla con backdrop oscuro y soporte para tecla Escape. |
| **`lblCostoWebPo`** | Etiqueta Tipográfica / Badge | Sí | Presenta el costo total liquidado de mano de obra en Web PO. | Formato moneda estricto (`S/ #,##0.00`), solo lectura con estilo visual destacado. |
| **`txtCostoSap`** | Campo de Entrada Numérica | Sí | Captura el monto final reportado en SAP ERP MM/FI. | Acepta únicamente valores numéricos con hasta 2 decimales; dispara recálculo reactivo en cada pulsación. |
| **`lblDiferenciaCalculada`** | Etiqueta Dinámica de Estado | Sí | Muestra en tiempo real la diferencia absoluta entre el Costo SAP ingresado y el Costo Web PO. | Texto verde si la diferencia es $\le \text{S/ } 1.00$; texto rojo de alerta si la diferencia es $> \text{S/ } 1.00$. |
| **`btnConfirmarEdicion`** | Botón Primario de Acción | Sí | Despacha la solicitud de validación al backend para su confirmación transaccional. | Permanece inactivo (disabled) si el Costo SAP está vacío, es inválido o la diferencia supera S/ 1.00. |
| **`btnCancelarEdicion`** | Botón de Cancelación | No | Cierra el modal de diálogo descartando los datos ingresados. | Restablece el formulario y cierra el diálogo sin ejecutar mutaciones. |
| **`spnValidandoEdicion`** | Indicador de Progreso / Spinner | No | Informa al usuario que el sistema está procesando la validación transaccional. | Bloquea la interacción del modal durante el procesamiento en servidor. |
| **`tstNotificacionEdicion`** | Notificación Flotante (Toast) | Sí | Despliega el resultado de éxito o error tras la respuesta del sistema. | Muestra mensaje de éxito durante 4 segundos tras confirmar la operación. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-006` [Disparo Condicional de Solicitud de Edición y Conciliación de Costo SAP]
* Toda solicitud de edición de orden de compra requiere una conciliación financiera obligatoria entre el monto liquidado en Web PO y el monto registrado en SAP ERP.
* La diferencia económica absoluta entre ambos importes debe ser estrictamente menor o igual a S/ 1.00:
  $$|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$$
* Si la diferencia excede el margen de tolerancia permitido, el sistema prohíbe la persistencia y emite el mensaje bloqueante `MSG-MAS-ADM-002`.

### `RN-MAS-008` [Sincronización de Edición y Firmas para Habilitar Certificación]
* En el flujo de gestión de obras de Más Despliegue, una solicitud de certificación contable puede quedar temporalmente retenida en estado `EN ESPERA DE EDICION` cuando existe una adenda de costo no regularizada.
* Al validarse y atenderse la solicitud de edición de OC, el sistema debe inspeccionar automáticamente si la obra tiene una certificación contable retenida por adenda.
* De cumplirse la condición, el sistema promueve dicha solicitud de certificación al estado `PENDIENTE`, habilitándola inmediatamente para continuar su circuito hacia la certificación contable definitiva en [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md).

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]
* Cada operación de validación de edición registra un log de auditoría inmutable que incluye el identificador de la solicitud, el código de obra, el usuario validador, la marca de tiempo, el costo anterior y el nuevo costo conciliado.

### `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]
* Si dos operadores intentan validar simultáneamente la misma solicitud de edición, la primera transacción confirmada adquiere vigencia y la segunda es rechazada informando que la solicitud ya fue atendida.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-001`** | Error de Validación | El operador ingresa un valor no numérico, negativo o deja el Costo SAP en blanco. | `mdlValidarEdicion` (Bajo el campo `txtCostoSap`) | "Debe ingresar el costo correctamente." |
| **`MSG-MAS-ADM-002`** | Error Bloqueante | La diferencia calculada entre el Costo SAP y el Costo Web PO supera S/ 1.00 ($> 1.00$). | `mdlValidarEdicion` (`lblDiferenciaCalculada`) | "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO." |
| **`MSG-MAS-SUC-008`** | Éxito Operativo | La validación se confirma satisfactoriamente en el backend. | `tstNotificacionEdicion` (Toast Verde) | "Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra." |
| **`MSG-MAS-WRN-003`** | Conflicto Concurrente | La solicitud fue validada o cancelada por otro operador en paralelo. | `tstNotificacionEdicion` (Toast Ámbar) | "SOLICITUD ATENDIDA / CANCELADA" |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-023 @smoke @happy_path
Scenario: Validación y conciliación exitosa de solicitud de edición dentro de tolerancia comercial
  Given que el analista de Gestión Económica tiene permisos autorizados en la bandeja de OC CAPEX
  And visualiza la solicitud de edición "2026-03-00045" en estado "PENDIENTE" con costo Web PO de "S/ 14,250.00"
  When pulsa el icono de validación "icnValidarEdicion"
  And en el diálogo modal ingresa "S/ 14,250.80" en "txtCostoSap"
  And el sistema calcula una diferencia de "S/ 0.80", habilitando "btnConfirmarEdicion"
  And el operador hace clic en "btnConfirmarEdicion"
  Then el sistema procesa la validación exitosamente
  And actualiza el estado de la solicitud a "ATENDIDO"
  And actualiza el costo de la obra al valor conciliado de "S/ 14,250.80"
  And muestra la notificación "Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra." (MSG-MAS-SUC-008)
  And actualiza la fila correspondiente en la bandeja de órdenes de compra

@HU-MAS-023 @cascade @RN-MAS-008
Scenario: Liberación y habilitación automática de solicitud de certificación retenida por adenda
  Given que la obra asociada a la solicitud de edición registra una solicitud de certificación en estado "EN ESPERA DE EDICION"
  When el analista valida satisfactoriamente la solicitud de edición de OC dentro de la tolerancia de S/ 1.00
  Then el sistema promueve de inmediato dicha solicitud de certificación al estado "PENDIENTE"
  And la solicitud de certificación queda visible y habilitada para su atención individual en HU-MAS-024

@HU-MAS-023 @negative @tolerance_exceeded
Scenario: Bloqueo preventivo por discrepancia económica mayor a S/ 1.00
  Given una solicitud de edición con costo liquidado en Web PO de "S/ 14,250.00"
  When el operador ingresa en "txtCostoSap" el monto "S/ 14,255.00" (diferencia de S/ 5.00)
  Then la etiqueta "lblDiferenciaCalculada" muestra el mensaje "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO." en color rojo
  And el botón "btnConfirmarEdicion" permanece inhabilitado
  And la solicitud de edición permanece en estado "PENDIENTE" sin alteraciones

@HU-MAS-023 @negative @empty_or_negative_cost
Scenario: Validación de campo numérico de Costo SAP vacío o no numérico
  Given el modal "mdlValidarEdicion" abierto
  When el usuario intenta confirmar sin ingresar un costo o digitando caracteres alfanuméricos
  Then el sistema muestra la advertencia "Debe ingresar el costo correctamente." (MSG-MAS-ADM-001)
  And no se despacha ninguna petición de guardado

@HU-MAS-023 @alternative @cancel_dialog
Scenario: Cancelación del diálogo modal sin modificaciones
  Given el modal "mdlValidarEdicion" abierto con datos modificados
  When el usuario pulsa "btnCancelarEdicion" o la tecla Escape
  Then el modal se cierra inmediatamente
  And la bandeja mantiene su estado original sin aplicar cambios
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Retroalimentación Inmediata:** La interfaz debe calcular y mostrar la diferencia frente a Web PO instantáneamente al digitar cada carácter en el campo de Costo SAP.
* **Gobernanza Visual de Acciones:** El botón de validación no debe mostrarse activo para solicitudes que no correspondan al tipo Edición o que ya hayan sido atendidas o canceladas.
* **Trazabilidad Funcional:** Toda validación debe quedar enlazada con la historia precursora ([HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)) y preparar el escenario de certificación para la historia sucesora ([HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md)).

---

## 10. Glosario de Términos Funcionales

* **Solicitud de Edición de OC:** Petición administrativa generada cuando se requiere ajustar el valor monetario de una orden de compra debido a adendas, mayores metrados o variaciones de obra aprobadas.
* **Costo Web PO:** Valor económico acumulado de las líneas de trabajo y partidas de baremo liquidadas en la plataforma Web PO para la obra correspondiente.
* **Costo SAP:** Monto oficial de la orden de compra registrado en el módulo de gestión de materiales y finanzas (MM/FI) de SAP ERP.
* **Tolerancia Comercial (S/ 1.00):** Margen de variación máximo aceptado por política financiera entre el cálculo del sistema de obras y el redondeo de SAP ERP.
* **Certificación Retenida por Adenda:** Estado de espera en el que entra una solicitud de certificación cuando la obra tiene una adenda de costo pendiente de regularización.

