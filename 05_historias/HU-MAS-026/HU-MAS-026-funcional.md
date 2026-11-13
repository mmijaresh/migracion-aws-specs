---
id: HU-MAS-026
title: "Especificación Funcional: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-026 -- Especificación Funcional: Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX

> **Audiencia:** Product Owners, Analistas de Negocio, Especialistas de Gestión Económica, Diseñadores UX/UI y QA Funcionales.  
> **Sistema Origen:** HubLean (+Despliegue) / Módulo Administrativo / Bandeja Orden de Compra CAPEX  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)  
> **Historia Precursora:** [HU-MAS-021 (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes de OC CAPEX)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)  
> **Historias Conexas:** [HU-MAS-023 (Conciliación de Edición de OC)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-023/HU-MAS-023.md), [HU-MAS-024 (Certificación Operativa de OC)](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-024/HU-MAS-024.md)

---

## 1. Resumen Ejecutivo de la Historia de Usuario

* **Como:** Gestor de Proyectos de Despliegue o Administrador de Órdenes de Compra
* **Quiero:** Seleccionar la acción de suspensión/quiebre (icono X roja) en cualquier solicitud en estado PENDIENTE que presente insuficiencia presupuestal en su bolsa PEP 2 o anomalías técnicas insubsanables en campo, abrir el modal emergente para seleccionar un motivo tipificado del catálogo de quiebres (`cboMotivoQuiebre`), redactar obligatoriamente una justificación circunstanciada (`txtComentarioQuiebre`), validar que el subproyecto no tenga directiva de no-rechazo activa, y confirmar la derivación atómica
* **Para:** Suspender ordenadamente las solicitudes que no pueden cerrarse financieramente por falta de cupo presupuestal o incidencias de ejecución (`RN-MAS-023`), enrutándolas a la célula especializada de Finanzas y Control Presupuestal en la **Bandeja de Quiebres Capex** para la ampliación de bolsas o corrección técnica sin generar pasivos ocultos (`RN-GLO-001`, `RN-GLO-002`).

---

## 2. Objetivos y Alcance Funcional

### 2.1 Objetivos de Negocio
* **Aislamiento de Incidencias Presupuestales:** Evitar que solicitudes bloqueadas por falta de fondos en la bolsa PEP 2 entorpezcan la operación regular de la bandeja de órdenes de compra.
* **Canalización hacia Finanzas:** Enrutar automáticamente los expedientes suspendidos a la célula de Control Presupuestal para la inyección o reasignación de partidas financieras.
* **Tipificación Obligatoria:** Exigir la selección de un motivo oficial de catálogo y la redacción de un sustento descriptivo para garantizar la trazabilidad de la suspensión.
* **Respeto a Políticas Institucionales:** Respetar las políticas de proyectos especiales que prohíben el rechazo automático o quiebre sin previa coordinación directiva.

### 2.2 Alcance
* **Dentro del Alcance:**
  * Visualización del botón de suspensión/quiebre (`icnSuspenderQuiebre`) en filas con solicitudes en estado PENDIENTE.
  * Diálogo modal interactivo (`mdlDesvioQuiebre`) con carga del catálogo oficial de motivos (`cboMotivoQuiebre`) y área de justificación descriptiva (`txtComentarioQuiebre`).
  * Validación de completitud en cliente y verificación en servidor de la política de subproyecto (no-rechazo).
  * Suspensión transaccional de la solicitud, registro en bitácora histórica y desvío a la Bandeja de Quiebres Capex.
  * Notificación flotante de confirmación (`tstNotificacionQuiebre`) y refresco reactivo de la grilla operativa.
* **Fuera del Alcance:**
  * Resolución o reasignación presupuestal dentro de la Bandeja de Quiebres Capex (atendida en módulo de gestión de quiebres).
  * Anulación definitiva de órdenes de compra (gestionada en [HU-MAS-025](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-025/HU-MAS-025.md)).

---

## 3. Perfil de Usuario y Permisos Funcionales

| Rol Funcional | Responsabilidad en el Módulo | Nivel de Acceso y Visibilidad |
|---|---|---|
| **Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`)** | Supervisa la ejecución física en campo y reporta impedimentos técnicos o presupuestales. | Derivación a quiebre, selección de motivos y registro de comentarios justificativos. |
| **Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)** | Administra la bandeja y canaliza solicitudes con falta de fondos hacia Finanzas. | Derivación a quiebre, selección de motivos y supervisión de expedientes enrutados. |
| **Analista de Gestión Económica (`ROLE_GETEC`)** | Recibe y resuelve los quiebres en la bandeja especializada. | Consulta en bandeja activa y resolución posterior en bandeja de quiebres. |

---

## 4. Flujo de Trabajo Operativo (Workflow Funcional)

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Catálogo"]
        start_node(["🟢 Inicio: Clic en icnSuspenderQuiebre"]) --> open_modal["🪟 Desplegar Modal mdlDesvioQuiebre"]
        open_modal --> load_catalog["⚙️ Cargar Catálogo Oficial de Motivos"]
        load_catalog --> render_view["📋 Desplegar cboMotivoQuiebre y txtComentarioQuiebre"]
    end

    subgraph S2 ["2. Captura y Validaciones Funcionales"]
        render_view --> select_motivo["📝 Operador selecciona Motivo de Quiebre"]
        select_motivo --> input_comment["📝 Operador redacta justificación detallada"]
        input_comment --> click_confirm["👆 Clic en btnConfirmarQuiebre"]
        click_confirm --> check_m{"¿Motivo seleccionado?"}
        check_m -- "No" --> err_m["⚠️ MSG-MAS-ADM-005: Debe seleccionar un motivo"]
        err_m --> select_motivo
        check_m -- "Sí" --> check_c{"¿Comentario no vacío?"}
        check_c -- "No" --> err_c["⚠️ MSG-MAS-ADM-004: Debe ingresar un comentario"]
        err_c --> input_comment
    end

    subgraph S3 ["3. Verificación de Política y Persistencia"]
        check_c -- "Sí" --> check_policy{"¿Subproyecto admite rechazo/quiebre?"}
        check_policy -- "No" --> err_policy["⚠️ MSG-MAS-ADM-006: HUBLEAN NO PERMITE RECHAZAR"]
        check_policy -- "Sí" --> start_tx["💾 Iniciar Transacción de Suspensión"]
        start_tx --> update_status["📝 Registrar motivo, comentario, usuario y fecha de suspensión"]
        update_status --> log_history["📝 Grabar traza en bitácora histórica de quiebres"]
        log_history --> commit_tx["✅ Confirmar Operación y Despachar Evento Kafka"]
        commit_tx --> show_toast["🔔 Mostrar tstNotificacionQuiebre: MSG-MAS-SUC-011"]
        show_toast --> refresh_grid["🔄 Remover/Actualizar Solicitud en la Bandeja Activa"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud en Bandeja de Quiebres Capex"])
    end
```

---

## 5. Matriz de Componentes y Controles UI (Java/.NET Estándar)

| Identificador de Control | Tipo de Control | Obligatorio | Función Operativa | Comportamiento Reactivo (Angular 18+) |
|---|---|:---:|---|---|
| **`icnSuspenderQuiebre`** | Botón Icono (Aspa / Cruz roja) | Sí | Abre el diálogo modal de derivación a quiebre. | Habilitado en la grilla para solicitudes en estado `PENDIENTE`. |
| **`mdlDesvioQuiebre`** | Diálogo Modal (MatDialog) | Sí | Ventana centrada para capturar el dictamen de suspensión. | Backdrop oscuro, atrapa el foco de teclado y admite tecla Escape. |
| **`lblCodigoSolicitudQuiebre`** | Etiqueta Informativa | No | Presenta el código único de la solicitud a suspender. | Texto destacado en negrita. |
| **`lblItemplanQuiebre`** | Etiqueta Informativa | No | Muestra el código de Itemplan de la obra asociada. | Enlace tipográfico a los datos de la obra. |
| **`lblMontoAfectado`** | Etiqueta Informativa | No | Despliega el monto económico comprometido de la orden. | Formato moneda estricto (`S/ #,##0.00`). |
| **`cboMotivoQuiebre`** | Selector Desplegable (MatSelect) | Sí | Despliega el catálogo oficial de motivos tipificados. | Carga asíncrona al abrir el modal; selección obligatoria (`MSG-MAS-ADM-005`). |
| **`txtComentarioQuiebre`** | Área de Texto (Textarea) | Sí | Captura la justificación circunstanciada del quiebre. | Mínimo 15 caracteres; contador reactivo de caracteres (`MSG-MAS-ADM-004`). |
| **`btnConfirmarQuiebre`** | Botón Primario de Advertencia | Sí | Despacha la orden de derivación transaccional al backend. | Estilo `btn-danger`; inactivo mientras falten motivo o justificación. |
| **`btnCancelarQuiebre`** | Botón de Descarte | No | Cierra el diálogo modal sin guardar modificaciones. | Restablece el formulario y cierra el modal limpiamente. |
| **`spnProcesandoQuiebre`** | Indicador de Progreso / Spinner | No | Informa al usuario que la derivación está siendo persistida. | Bloquea los controles del modal mientras el backend responde. |
| **`tstNotificacionQuiebre`** | Toast Flotante | Sí | Muestra el resultado de éxito tras confirmar la derivación. | Despliega el mensaje oficial de éxito durante 4 segundos. |

---

## 6. Reglas de Negocio Oficiales Aplicadas (SSOT)

### `RN-MAS-023` [Control de Techo Presupuestal PEP 2 y Derivación Mandatoria a Quiebres]
* Cuando una solicitud de orden de compra evidencia insuficiencia presupuestal en su bolsa PEP 2 asignada o anomalías técnicas insubsanables en campo, el sistema exige suspender su tramitación estándar y derivarla formalmente a la Bandeja de Quiebres Capex.
* La derivación requiere obligatoriamente la tipificación del motivo y una justificación técnica detallada.

### `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]
* Cada operación de derivación a quiebre almacena de forma inalterable la identidad del usuario ejecutor (`usuario_rechazo`), la fecha y hora exacta (`fecha_rechazo`), el motivo tipificado (`idMotivoQuiebre`), la justificación y genera un registro histórico en la bitácora de quiebres.

### `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]
* El registro queda suspendido inmediatamente para la bandeja operativa activa, impidiendo que otro operador intente certificar, editar o atender en paralelo la misma orden de compra.

---

## 7. Matriz de Mensajes al Usuario y Notificaciones

| Código Oficial | Nivel de Severidad | Evento Disparador | Componente Visual | Texto Literal del Mensaje |
|---|:---:|---|---|---|
| **`MSG-MAS-ADM-004`** | Error de Validación | El operador intenta confirmar con el campo de comentario vacío o menor al mínimo. | `mdlDesvioQuiebre` (`txtComentarioQuiebre`) | "Debe ingresar un comentario" |
| **`MSG-MAS-ADM-005`** | Error de Validación | El operador intenta confirmar sin haber seleccionado una opción del catálogo de motivos. | `mdlDesvioQuiebre` (`cboMotivoQuiebre`) | "Debe seleccionar un motivo" |
| **`MSG-MAS-ADM-006`** | Bloqueo Gobernanza | El subproyecto posee directiva institucional de no-rechazo activa. | `tstNotificacion` (Toast Ámbar) | "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." |
| **`MSG-MAS-SUC-011`** | Éxito Operativo | Derivación y suspensión exitosa hacia la Bandeja de Quiebres Capex. | `tstNotificacionQuiebre` (Toast Verde) | "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Capex." |

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-MAS-026 @smoke @happy_path
Scenario: Derivación exitosa de solicitud de OC a Bandeja de Quiebres Capex
  Given que el Gestor de Despliegue con permisos autorizados visualiza la bandeja de OC CAPEX
  And la solicitud "2026-03-00045" en estado "PENDIENTE" presenta insuficiencia de saldo presupuestal en su bolsa PEP 2
  When hace clic en el icono "icnSuspenderQuiebre"
  And en el diálogo modal selecciona el motivo "SIN SALDO EN BOLSA PEP 2" en "cboMotivoQuiebre"
  And redacta "Se requiere ampliación de presupuesto PEP 2 en Finanzas" en "txtComentarioQuiebre"
  And pulsa el botón "btnConfirmarQuiebre"
  Then el sistema procesa la suspensión atómicamente
  And registra el motivo, justificación, usuario y fecha de quiebre
  And emite la notificación "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Capex." (MSG-MAS-SUC-011)
  And actualiza la bandeja operativa removiendo la solicitud del flujo activo

@HU-MAS-026 @negative @missing_comment
Scenario: Bloqueo de confirmación por comentario de justificación vacío
  Given el modal "mdlDesvioQuiebre" desplegado con un motivo seleccionado
  When el usuario intenta confirmar dejando "txtComentarioQuiebre" en blanco
  Then el sistema bloquea el envío y despliega "Debe ingresar un comentario" (MSG-MAS-ADM-004)

@HU-MAS-026 @negative @missing_reason
Scenario: Bloqueo de confirmación por omisión de selección de motivo de quiebre
  Given el modal "mdlDesvioQuiebre" desplegado con justificación redactada
  When el usuario intenta confirmar sin seleccionar ninguna opción en "cboMotivoQuiebre"
  Then el sistema detiene la operación y muestra "Debe seleccionar un motivo" (MSG-MAS-ADM-005)

@HU-MAS-026 @negative @policy_no_rejection
Scenario: Bloqueo de desvío por política institucional de no-rechazo en el subproyecto
  Given una solicitud perteneciente a un subproyecto configurado con directiva de no-rechazo activa
  When el usuario intenta confirmar la derivación a quiebre
  Then el servidor deniega la transacción y muestra "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." (MSG-MAS-ADM-006)
  And la solicitud conserva su estado original en la bandeja
```

---

## 9. Requisitos Funcionales Transversales y Trazabilidad

* **Completitud Mandatoria de Datos:** Ninguna solicitud puede ser suspendida sin registrar la causa tipificada y el sustento argumental.
* **Seguridad de Operación:** La derivación suspende la solicitud y la traslada fuera de la vista operativa de compras para evitar intentos de cierre en falso.
* **Trazabilidad Funcional:** Enlaza directamente con la bandeja de origen ([HU-MAS-021](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)).

---

## 10. Glosario de Términos Funcionales

* **Bandeja de Quiebres Capex:** Módulo especializado donde se concentran todas las obras y solicitudes de compra que presentan impedimentos presupuestales, contractuales o técnicos insubsanables en el flujo estándar.
* **Quiebre Presupuestal:** Suspensión operativa formal de una orden de compra ocasionada por agotamiento de fondos en el elemento PEP 2 de la obra.
* **Motivo Tipificado:** Razón estandarizada dentro del catálogo corporativo que clasifica el origen de la suspensión para análisis estadístico y toma de decisiones en Finanzas.

