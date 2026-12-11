---
id: HU-FIJ-230
title: "Especificación Funcional: Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-230 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-230`  
> **Título:** Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-228` (Consulta y Filtrado Obligatorio por Estado en Bandeja) y `HU-FIJ-229` (Gestión de Solicitud y Registro de Sustento Técnico)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Controlador de Planificación / Jefe de Ingeniería TDP / Gestor de Integratel con perfil autorizado (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`),
* **Quiero:** Disponer del ícono de herramienta/llave en las filas en estado `GESTIONADO` de la bandeja `/getSolHabiPres` para abrir el modal interactivo `LIQUIDAR SOLICITUD`, ingresar el código del Elemento PEP1 con presupuesto disponible en SAP ERP, confirmar la operación en el pop-up preventivo interactivo, y tras ratificar con `SÍ`, transicionar la solicitud a estado `ATENDIDO`, vincular formalmente la clave PEP1 en el expediente del Itemplan Madre, disparar de manera automática y desatendida la Solicitud de Creación de Orden de Compra ante SAP ERP en estado `PENDIENTE` conservando el importe de la obra, y visualizar el pop-up modal con check verde de éxito (`MSG-FIJ-676`),
* **Para:** Imputar la bolsa financiera oficial al expediente de obra pública macro, automatizar la generación de la Solicitud de Orden de Compra de diseño sin reprocesos manuales, y habilitar la tramitación directa de la OC ante SAP ERP y GETEC.

---

## 2. Contexto Operativo y Alcance de Negocio

En el ciclo de vida de habilitación presupuestal de Obras Públicas, la **Fase 3 (`ATENDIDO`)** constituye el hito culminante y de mayor impacto financiero del proceso. Una vez que el requerimiento presupuestal fue debidamente fundamentado mediante sustento técnico pericial (`HU-FIJ-229`) y se encuentra en estado `GESTIONADO`, el equipo de Planificación Financiera y Control Presupuestal (FinOps) o la Jefatura Territorial procede con la imputación formal de los fondos económicos disponibles en la compañía.

Esta operación se materializa asociando un código válido de **Elemento PEP1 (Plan de Estructura de Proyecto)** emitido por SAP ERP. Al liquidar la solicitud con la clave PEP1, el sistema automatiza íntegramente la siguiente fase operativa:
1. Cambia el estado de la solicitud a `ATENDIDO`, sellando el ciclo presupuestal con el usuario y fecha oficial de atención.
2. Asocia la PEP1 de manera vinculante en la ficha maestra del Itemplan Madre.
3. Dispara de forma automática la creación de la Solicitud de Orden de Compra (OC) en estado `PENDIENTE`, preservando con total integridad el importe económico registrado al alta de la obra macro.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Habilitación del ícono de herramienta/llave (`icnLiquidar`) exclusivamente en filas con estado `GESTIONADO` dentro de la bandeja `/getSolHabiPres`.
  * Apertura del modal interactivo `mdlLiquidarSolicitud` con exhibición del identificador del expediente en cabecera (`SOLICITUD: SHP-...`).
  * Captura y validación sintáctica del código alfanumérico del Elemento PEP1 (`txtPep1`).
  * Validación bloqueante ante campo vacío (`MSG-FIJ-673`) o formato de PEP1 inválido (`MSG-FIJ-674`).
  * Validación en backend de no duplicidad de Orden de Compra previa (`MSG-FIJ-675`).
  * Disparo del diálogo interactivo preventivo `mdlConfirmacionPreventiva` solicitando confirmación con texto oficial (`MSG-FIJ-678`).
  * Transición de estado de `GESTIONADO` a `ATENDIDO`, registrando usuario y fecha de liquidación.
  * Asociación formal de la clave PEP1 en el expediente de la obra macro.
  * Creación automática y desatendida de la Solicitud de Orden de Compra ante SAP ERP en estado `PENDIENTE` conservando el monto original de la obra.
  * Despliegue del diálogo modal de confirmación `mdlExitoLiquidacion` con check verde y mensaje de éxito (`MSG-FIJ-676`).
  * Refresco reactivo de la grilla mostrando la solicitud en estado `ATENDIDO` con su PEP1 visible.
  * Restricción y exclusión terminante a empresas colaboradoras contratistas (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * La liberación contable y firma electrónica de la Orden de Compra en los servidores centrales de SAP ERP.
  * La ejecución física de obras civiles y tendido de infraestructura.
  * La emisión de órdenes de compra para tramos hijos (Mano de Obra o Materiales secundarios).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).

### 3.1 Modal `LIQUIDAR SOLICITUD` (`mdlLiquidarSolicitud`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlLiquidarSolicitud` | Diálogo Modal | Sí | Ventana modal interactiva para la captura de la clave presupuestal PEP1. | Transición fluida con fondo bloqueante. Cierre por tecla Escape o botón de cancelación. |
| `lblSolicitudHeader` | Etiqueta de Texto | Sí | Muestra el código formal de la solicitud en la cabecera (`SOLICITUD: SHP-...`). | Solo lectura. Refleja el identificador único del expediente seleccionado. |
| `txtPep1` | Cuadro de Texto con Máscara | Sí | Captura el código formal del Elemento PEP1 asignado en SAP ERP (ej: `P-0000-24-0137-00002`). | **Campo obligatorio (`RN-FIJ-018`).** Validación sintáctica reactiva. Si está vacío emite `MSG-FIJ-673`. Si el formato no corresponde a una PEP válida emite `MSG-FIJ-674`. |
| `btnLiquidar` | Botón Primario | Sí | Valida el contenido de la PEP1 y despliega el pop-up preventivo interactivo. Evento `onClick`. | Habilitado reactivamente. Al validar la estructura de la PEP, abre `mdlConfirmacionPreventiva`. |
| `btnCancelarLiquidacion` | Botón Secundario | Sí | Descarta el dato ingresado y cierra la ventana modal. Evento `onClick`. | Cierra `mdlLiquidarSolicitud` retornando el foco a la bandeja sin persistir cambios. |

### 3.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlConfirmacionPreventiva` | Diálogo de Confirmación | Sí | Pop-up interactivo que solicita ratificación explícita de la operación (`MSG-FIJ-678`). | Texto oficial: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*. |
| `btnConfirmarSi` | Botón Primario | Sí | Ratifica la operación y despacha la petición de liquidación al microservicio. Evento `onClick`. | Activa spinner de carga. Verifica que no exista Solicitud de OC previa y ejecuta la liquidación. |
| `btnConfirmarNo` | Botón Secundario | Sí | Cancela la confirmación y retorna el control al modal de liquidación. Evento `onClick`. | Cierra el pop-up preventivo preservando intacto el valor en `txtPep1`. |

### 3.3 Pop-up Modal de Confirmación de Liquidación (`mdlExitoLiquidacion`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlExitoLiquidacion` | Diálogo Modal de Éxito | Sí | Pop-up interactivo centrado con check verde que certifica la liquidación y generación de OC. | Se despliega automáticamente tras recibir confirmación exitosa de la transacción. |
| `lblMensajeExito` | Etiqueta de Texto | Sí | Despliega el texto de confirmación oficial (`MSG-FIJ-676`). | Texto exacto: *"Se liquidó con éxito la solicitud"*. |
| `btnOkPopup` | Botón Primario | Sí | Cierra la ventana emergente de confirmación y refresca la bandeja. Evento `onClick`. | Cierra todos los modales abiertos y actualiza reactivamente la grilla exhibiendo el estado `ATENDIDO`. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con credenciales vigentes y perfiles oficiales autorizados (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`). De carecer de permisos, el sistema deniega el acceso emitiendo error de autorización.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición de liquidación presupuestal exige portar token de autenticación íntegro y vigente con claims de red Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso oficial `406` gobierna las operaciones presupuestales. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la liquidación presupuestal y asignación de fondos bajo principio de segregación de funciones.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Toda liquidación registra de manera inmutable el identificador del usuario responsable (`usuario_atencion`), marca de tiempo oficial (`fecha_atencion = NOW()`), código PEP1 y registro histórico en bitácora de auditoría.
* **`RN-FIJ-018` (Asignación Formal de PEP1 en Liquidación):** La liquidación de una solicitud exige:
  1. Que la solicitud se encuentre estrictamente en estado `GESTIONADO`.
  2. El ingreso obligatorio de una clave de Elemento PEP1 no vacía (`MSG-FIJ-673`).
  3. Que el formato de la PEP1 cumpla con el estándar canónico alfanumérico corporativo (`MSG-FIJ-674`).
  4. Que el expediente del Itemplan Madre no registre una Solicitud de Orden de Compra previa (`MSG-FIJ-675`).
  5. Tras la ratificación, la PEP1 queda formalmente imputada en la ficha maestra del Itemplan Madre.
* **`RN-FIJ-019` (Disparo Automático de Solicitud de Creación de OC):** Inmediatamente después de transicionar a estado `ATENDIDO`, el sistema genera automáticamente para el Itemplan Madre su solicitud de emisión de Orden de Compra ante SAP ERP en estado `PENDIENTE`, conservando el importe presupuestal asignado a la obra para su tramitación ante GETEC.
* **`RN-FIJ-020` (Gobierno de Obras Elegibles en Estado Registrado):** La habilitación presupuestal y liquidación aplican exclusivamente a obras madre en estado `Registrado`, asegurando que no se generen compromisos de compra sobre proyectos cancelados.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Operador |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-673` | Bloqueante | *"Debe ingresar una PEP1 para liquidar la solicitud presupuestal."* | Intento de presionar `btnLiquidar` manteniendo el campo `txtPep1` vacío. | Ingresar la clave de Elemento PEP1 asignada en SAP. |
| `MSG-FIJ-674` | Bloqueante | *"El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."* | El código ingresado no cumple con la estructura canónica de Elementos PEP corporativos. | Verificar y corregir la clave PEP1 en SAP ERP. |
| `MSG-FIJ-675` | Bloqueante | *"No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."* | Detección en backend de que la obra madre ya registra una Solicitud de OC generada. | Auditar el expediente en la bandeja de Órdenes de Compra. |
| `MSG-FIJ-676` | Éxito (Pop-up) | *"Se liquidó con éxito la solicitud"* | Liquidación satisfactoria, imputación de PEP1 y generación automática de la Solicitud de OC. | Presionar `OK` para refrescar la bandeja y continuar el seguimiento. |
| `MSG-FIJ-678` | Confirmación | *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* | Disparo preventivo al presionar `btnLiquidar` en el modal de liquidación. | Presionar `SÍ` para confirmar la operación o `NO` para revisar los datos. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración o invalidez de las credenciales de sesión activa. | Reautenticarse en el portal corporativo. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso sin contar con el perfil o scope autorizado. | Solicitar atribuciones al Administrador del Dominio. |

---

## 5. Diagrama de Flujo de Proceso y Transiciones (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Operador localiza fila GESTIONADO en /getSolHabiPres"]) --> ClickLiquidar["Clic en ícono de herramienta/llave (icnLiquidar)"]
    
    ClickLiquidar --> CheckPermiso{"¿Cuenta con perfil autorizado y scope fija:settle?"}
    CheckPermiso -- No --> ErrorPermiso["🔴 Denegar acción: Error de Autorización (MSG-FIJ-692)"]
    ErrorPermiso --> EndDeny(["🔴 Fin: Operación Bloqueada"])
    
    CheckPermiso -- Sí --> OpenModal["Abrir modal interactivo LIQUIDAR SOLICITUD (mdlLiquidarSolicitud)"]
    OpenModal --> DisplayHeader["Mostrar cabecera con código de solicitud (SOLICITUD: SHP-...)"]
    DisplayHeader --> InputPEP["Operador ingresa clave presupuestal en txtPep1"]
    
    InputPEP --> PressLiquidar["Operador presiona botón Liquidar (btnLiquidar)"]
    PressLiquidar --> ValidateEmpty{"¿Campo PEP1 vacío?"}
    ValidateEmpty -- Sí --> ShowMsg673["Mostrar alerta: 'Debe ingresar una PEP1...' (MSG-FIJ-673)"]
    ShowMsg673 --> InputPEP
    
    ValidateEmpty -- No --> ValidatePattern{"¿Formato alfanumérico canónico válido?"}
    ValidatePattern -- No --> ShowMsg674["Mostrar alerta: 'El formato de la PEP1 esta errado...' (MSG-FIJ-674)"]
    ShowMsg674 --> InputPEP
    
    ValidatePattern -- Sí --> OpenPopConfirm["Desplegar pop-up preventivo (mdlConfirmacionPreventiva)"]
    OpenPopConfirm --> PromptConfirm["Exhibir mensaje: '¿Está seguro de realizar la siguiente operación...?' (MSG-FIJ-678)"]
    
    PromptConfirm --> UserDecision{"¿Decisión del Operador?"}
    UserDecision -- "Presiona NO (btnConfirmarNo)" --> ClosePop["Cerrar pop-up preventivo y mantener foco en modal de liquidación"]
    ClosePop --> InputPEP
    
    UserDecision -- "Presiona SÍ (btnConfirmarSi)" --> CallBackend["Despachar petición transaccional PUT al microservicio"]
    CallBackend --> BackendCheckOC{"¿Itemplan Madre posee Solicitud de OC previa?"}
    
    BackendCheckOC -- Sí --> ShowMsg675["🔴 Interrumpir transacción: 'No puede liquidar, ya cuenta con OC previa' (MSG-FIJ-675)"]
    ShowMsg675 --> EndError(["🔴 Fin: Error de Integridad"])
    
    BackendCheckOC -- No --> ExecTransaction["Ejecutar transacción atómica en backend"]
    
    subgraph AtomicBackend ["Proceso Atómico en Backend"]
        UpdateSol["1. Actualizar solicitud a ATENDIDO con usuario_atencion y fecha_atencion"]
        UpdateIP["2. Imputar clave PEP1 en ficha maestra de Itemplan Madre"]
        InsertOC["3. Insertar Solicitud de OC ante SAP en estado PENDIENTE con importe de obra"]
        AuditLog["4. Registrar entrada inmutable en bitácora histórica de auditoría"]
        PublishKafka["5. Publicar evento de dominio fija.habilitacion-presupuestal-liquidada"]
        UpdateSol --> UpdateIP --> InsertOC --> AuditLog --> PublishKafka
    end
    
    ExecTransaction --> AtomicBackend
    AtomicBackend --> ShowSuccessModal["Desplegar pop-up modal con check verde (mdlExitoLiquidacion)"]
    ShowSuccessModal --> DisplayMsg676["Mostrar mensaje de éxito: 'Se liquidó con éxito la solicitud' (MSG-FIJ-676)"]
    
    DisplayMsg676 --> PressOk["Operador presiona botón OK (btnOkPopup)"]
    PressOk --> CloseAllModals["Cerrar todas las ventanas modales emergentes"]
    CloseAllModals --> RefreshGrid["Refrescar grilla de resultados mostrando estado ATENDIDO y clave PEP1"]
    RefreshGrid --> EndSuccess(["🟢 Fin: Liquidación y Disparo de OC Completados"])
```

---

## 6. Mockups Estructurados y Especificación de Experiencia de Usuario (UI/UX)

### 6.1 Modal de Liquidación Presupuestal (`mdlLiquidarSolicitud`)

```text
+---------------------------------------------------------------------------------+
|  LIQUIDAR SOLICITUD                                                         [X] |
+---------------------------------------------------------------------------------+
|                                                                                 |
|  SOLICITUD: SHP-2026-001042                                                     |
|                                                                                 |
|  Elemento PEP1 (*):                                                             |
|  +---------------------------------------------------------------------------+  |
|  | P-0000-24-0137-00002                                                      |  |
|  +---------------------------------------------------------------------------+  |
|  i Ingrese la clave PEP asignada en SAP con presupuesto disponible para la obra.|
|                                                                                 |
|  -----------------------------------------------------------------------------  |
|                                [ Cancelar ]            [ Liquidar Solicitud ]   |
+---------------------------------------------------------------------------------+
```

### 6.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

```text
+-------------------------------------------------------------------+
|  CONFIRMACIÓN DE OPERACIÓN                                    [X] |
+-------------------------------------------------------------------+
|                                                                   |
|  ¿Está seguro de realizar la siguiente operación?                 |
|  Asegúrese de validar la información.                             |
|                                                                   |
|  Esta acción transicionará la solicitud a ATENDIDO, imputará      |
|  la clave PEP1 al Itemplan Madre y disparará automáticamente      |
|  la Solicitud de Creación de Orden de Compra ante SAP ERP.        |
|                                                                   |
|  ---------------------------------------------------------------  |
|                      [ NO ]               [ SÍ ]                  |
+-------------------------------------------------------------------+
```

### 6.3 Pop-up Modal de Confirmación de Liquidación (`mdlExitoLiquidacion`)

```text
+-------------------------------------------------------------------+
|                                                                   |
|                              ( V )  <- Check Verde Animado        |
|                                                                   |
|                 Se liquidó con éxito la solicitud                 |
|                                                                   |
|        Se ha generado automáticamente la Solicitud de Creación    |
|        de Orden de Compra en estado PENDIENTE ante SAP ERP.       |
|                                                                   |
|                             [  OK  ]                              |
|                                                                   |
+-------------------------------------------------------------------+
```

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-230 @smoke @happy_path @liquidar
Característica: Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC

  Escenario: Liquidación exitosa con asignación de PEP1 y disparo automático de Solicitud de OC
    Dado que el usuario autenticado con perfil "PLANESTRATEGICA_CONTROLADOR" visualiza en la grilla una solicitud en estado "GESTIONADO" vinculada al Itemplan Madre "M-26-10-016" con monto "150000.00"
    Cuando presiona el ícono de herramienta "icnLiquidar"
    Entonces el sistema abre el diálogo modal "mdlLiquidarSolicitud" mostrando la cabecera "SOLICITUD: SHP-2026-001042"
    Cuando ingresa el código válido "P-0000-24-0137-00002" en el campo "txtPep1"
    Y presiona el botón "btnLiquidar"
    Entonces el sistema despliega el pop-up preventivo "mdlConfirmacionPreventiva" con el mensaje oficial "MSG-FIJ-678": "¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"
    Cuando el usuario presiona el botón "btnConfirmarSi" ("SÍ")
    Entonces el microservicio backend valida que no exista Solicitud de OC previa para el Itemplan Madre
    Y actualiza el estado de la solicitud presupuestal a "ATENDIDO", registrando el usuario y fecha actual de atención
    Y vincula formalmente el código "P-0000-24-0137-00002" en la columna "PEP1" del Itemplan Madre
    Y genera automáticamente para el Itemplan Madre su Solicitud de Creación de Orden de Compra ante SAP ERP en estado "PENDIENTE" conservando el monto "150000.00"
    Y despliega el pop-up modal de éxito "mdlExitoLiquidacion" con check verde mostrando el mensaje oficial "MSG-FIJ-676": "Se liquidó con éxito la solicitud"
    Cuando el usuario presiona el botón "btnOkPopup"
    Entonces el modal se cierra y la grilla principal se refresca exhibiendo la solicitud en estado "ATENDIDO" con su PEP1 asociada

  @negative @validation_pep_vacia
  Escenario: Bloqueo de liquidación por dejar el campo PEP1 vacío
    Dado que el usuario se encuentra en el modal "mdlLiquidarSolicitud" con el campo "txtPep1" en blanco
    Cuando presiona el botón "btnLiquidar"
    Entonces el sistema bloquea el avance al pop-up preventivo
    Y despliega la alerta de error oficial "MSG-FIJ-673": "Debe ingresar una PEP1 para liquidar la solicitud presupuestal."
    Y mantiene el foco en el campo "txtPep1"

  @negative @validation_pep_formato
  Escenario: Bloqueo de liquidación por formato erróneo en el código PEP1
    Dado que el usuario ingresa una cadena con formato inválido como "PEP-INVALIDA-123" en "txtPep1"
    Cuando presiona el botón "btnLiquidar"
    Entonces el componente reactivo detecta la inconsistencia de máscara
    Y despliega la notificación de error oficial "MSG-FIJ-674": "El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."

  @negative @solicitud_oc_existente
  Escenario: Bloqueo de liquidación por detección de Solicitud de OC previa en el Itemplan Madre
    Dado que el usuario confirma la liquidación con una PEP1 válida
    Cuando el microservicio backend verifica las premisas de estado y constata que el Itemplan Madre ya cuenta con una Solicitud de OC previa registrada
    Entonces interrumpe la transacción atómica
    Y emite el mensaje bloqueante oficial "MSG-FIJ-675": "No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."
    Y no altera el estado de la solicitud ni genera una nueva orden de compra

  @alternative @cancel_popup
  Escenario: Cancelación de la liquidación en el pop-up preventivo
    Dado que el usuario ingresó una PEP1 válida y visualiza el pop-up "mdlConfirmacionPreventiva"
    Cuando presiona el botón secundario "btnConfirmarNo" ("NO")
    Entonces el pop-up de confirmación se cierra sin persistir cambios en backend ni en SAP
    Y retorna el foco al modal "mdlLiquidarSolicitud" preservando el código ingresado en "txtPep1"

  @security @forbidden
  Escenario: Bloqueo de liquidación a usuarios de Empresa Colaboradora (EECC)
    Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta enviar una petición de liquidación presupuestal
    Cuando el microservicio intercepta la solicitud HTTP PUT
    Entonces deniega la operación retornando error HTTP 403 Forbidden
```

---

## 8. Casos Extremos, Manejo de Errores y Validaciones

1. **Intento de concurrencia simultánea:** Si dos operadores intentan liquidar la misma solicitud al mismo tiempo, el bloqueo optimista en base de datos asegura que solo el primero concrete la transacción (`HTTP 200`). El segundo recibirá error de conflicto (`HTTP 409 Conflict`) informando que la solicitud ya fue atendida.
2. **Caída o indisponibilidad en la cola de integración SAP:** Si la mensajería hacia SAP experimenta interrupciones transitorias, la Solicitud de Orden de Compra queda registrada en estado `PENDIENTE` en base de datos local y es encolada automáticamente para reintento con backoff exponencial.
3. **Pérdida de sesión o token expirado:** Si el token JWT expira mientras el operador mantiene abierto el modal de liquidación, la petición de ratificación es interceptada con `HTTP 401 Unauthorized` desplegando la alerta `MSG-FIJ-691` y redirigiendo al login corporativo.
4. **Espacios en blanco y caracteres de control en PEP:** El componente frontend y el backend sanitizan el valor mediante trim estricto y conversión automática a mayúsculas antes de evaluar el patrón regex.

---

## 9. Matriz de Trazabilidad Funcional y Dependencias

| Capacidad Operativa | Historia / Módulo | Dependencia / Interacción |
| :--- | :--- | :--- |
| **Bandeja de Consulta** | `HU-FIJ-228` | Provee la grilla `/getSolHabiPres` donde se localiza el expediente en estado `GESTIONADO` y se presiona `icnLiquidar`. |
| **Sustento Técnico** | `HU-FIJ-229` | Prerrequisito obligatorio. Registra la justificación técnica que habilita la transición de `PENDIENTE` a `GESTIONADO`. |
| **Liquidación y OC** | `HU-FIJ-230` | **(Historia Actual)** Asigna formalmente la PEP1, pasa a `ATENDIDO` y dispara la Solicitud de Orden de Compra ante SAP ERP. |
| **Emisión de OC en SAP** | Módulo de Compras / GETEC | Consume la Solicitud de OC generada en estado `PENDIENTE` para la emisión y certificación del compromiso financiero. |

---

## 10. Control de Cambios y Aprobaciones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-19 | Antigravity AI / Analista Funcional CoE | Versión oficial detallada de especificación funcional para la microhistoria `HU-FIJ-230` según estándar Docs-as-Code. |
