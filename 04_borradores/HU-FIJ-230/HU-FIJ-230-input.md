---
id: "HU-FIJ-230"
title: "Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANSOLHABPRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-228"
  - "HU-FIJ-229"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/liquiSolHabPresuMadre"
  permission_db_id: 406
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::liquiSolHabPresuMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-230`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-230` (✅ Entregado)
* **Título de la Historia:** Liquidación con Asignación de PEP1 y Disparo Automático de Solicitud de OC (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modal de Liquidación Presupuestal (`#modalLiquidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Controlador de Planificación / Jefe de Ingeniería TDP / Gestor de Integratel (Perfiles autorizados: `PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer del ícono de herramienta/llave en las filas en estado `GESTIONADO` para abrir el modal interactivo `LIQUIDAR SOLICITUD`, ingresar el código del Elemento PEP1 con presupuesto disponible en SAP, confirmar la operación en el pop-up preventivo interactivo, y tras confirmar con `SÍ`, liquidar la solicitud pasando a estado `ATENDIDO`, vincular formalmente la PEP1 en el expediente del Itemplan Madre, disparar automáticamente la Solicitud de Creación de Orden de Compra en estado `PENDIENTE` ante SAP ERP conservando el importe de la obra, y visualizar el pop-up modal con check verde de éxito (`MSG-FIJ-676`), (✅ Entregado)
* **Valor / Beneficio (Para):** Imputar la bolsa financiera oficial al expediente de obra pública macro, automatizar la generación de la Solicitud de Orden de Compra de diseño sin reprocesos manuales, y habilitar la tramitación directa de la OC ante SAP y GETEC. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `PLANESTRATEGICA_CONTROLADOR` (ID `112`, scope `fija:plan:control`): Responsable FinOps principal de la liquidación y asignación de fondos PEP.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefe territorial con atribuciones de liquidación presupuestal ejecutiva.
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor titular con atribuciones de liquidación según delegación operativa.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y auditoría transaccional.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte nacional de despliegue.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las Empresas Colaboradoras (EECC) carecen terminantemente de acceso a la asignación de claves PEP1 y generación de órdenes de compra internas (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:habilitacion_presupuestal:settle`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura del modal `mdlLiquidarSolicitud` condicionada a la directiva `*hasPermission="'fija:habilitacion_presupuestal:settle'"`. Si el usuario carece del permiso, el ícono de llave se presenta oculto o deshabilitado.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/liquidar` protegido mediante anotación `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:settle')")`. Si el token carece del scope, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La Fase 3 (`ATENDIDO`) consuma la habilitación presupuestal del Itemplan Madre. El hito crítico de negocio radica en que, al vincular formalmente la PEP1 con disponibilidad presupuestal en SAP ERP, el sistema genera de forma automática y desatendida la Solicitud de Creación de Orden de Compra ante SAP en estado `PENDIENTE`, preservando inalterable el presupuesto referencial asignado durante el alta (`RN-FIJ-018`, `RN-FIJ-019`).
* **Paso previo en la operación:** La solicitud presupuestal fue gestionada con comentario técnico y se encuentra en estado `GESTIONADO` (`HU-FIJ-229`).
* **Paso posterior en la operación:** Con la solicitud en estado `ATENDIDO` y la PEP1 vinculada al Itemplan Madre, la Solicitud de Orden de Compra queda registrada en la cola de SAP/GETEC para su emisión formal por el área de Abastecimiento.
* **Premisas de Estado:** La solicitud debe estar en estado `GESTIONADO`. El código PEP1 es obligatorio (`MSG-FIJ-673`), debe cumplir la estructura alfanumérica estándar (`MSG-FIJ-674`) y el Itemplan Madre no debe poseer una Solicitud de OC previa registrada (`MSG-FIJ-675`).
* 🚫 **Fuera de Alcance:** La aprobación contable de la OC en los servidores de SAP ERP, la ejecución física de las obras civiles y la gestión de órdenes de compra de tramos hijos (MO y Materiales).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).

### 3.1 Modal `LIQUIDAR SOLICITUD` (`mdlLiquidarSolicitud`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlLiquidarSolicitud` | Diálogo Modal | Sí | Ventana modal emergente para el ingreso de la clave PEP1 y liquidación presupuestal. | Backdrop bloqueante. Cierre por tecla Escape o botón cancelar. | ✅ Entregado |
| `lblSolicitudHeader` | Etiqueta de Texto | Sí | Muestra el código de la solicitud en la cabecera del modal (`SOLICITUD: SHP-...`). | Solo lectura. Refleja el identificador de la solicitud seleccionada. | ✅ Entregado |
| `txtPep1` | Cuadro de Texto con Máscara | Sí | Captura el código formal del Elemento PEP1 asignado en SAP (ej: `P-0000-24-0137-00002`). | **Campo obligatorio (`RN-FIJ-018`).** Validación de sintaxis alfanumérica. Si está vacío emite `MSG-FIJ-673`. Si el formato es erróneo emite `MSG-FIJ-674`. | ✅ Entregado |
| `btnLiquidar` | Botón Primario | Sí | Valida la PEP1 y dispara el pop-up interactivo de confirmación preventiva. Evento `onClick`. | Habilitado reactivamente al ingresar texto. Despliega `mdlConfirmacionPreventiva`. | ✅ Entregado |
| `btnCancelarLiquidacion` | Botón Secundario | Sí | Cierra el diálogo modal descartando cualquier dato ingresado. Evento `onClick`. | Cierra `mdlLiquidarSolicitud` sin alterar el estado en la base de datos. | ✅ Entregado |

### 3.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlConfirmacionPreventiva` | Diálogo Modal de Confirmación | Sí | Pop-up interactivo que solicita ratificación explícita de la operación (`MSG-FIJ-678`). | Texto oficial: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*. | ✅ Entregado |
| `btnConfirmarSi` | Botón Primario | Sí | Ratifica la operación y despacha la transacción `PUT` hacia el backend. Evento `onClick`. | Activa spinner `spnLiquidar`. Valida regla `RN-FIJ-018` (sin OC previa) y dispara la Solicitud de OC. | ✅ Entregado |
| `btnConfirmarNo` | Botón Secundario | Sí | Cancela la confirmación y retorna el foco al modal de liquidación. Evento `onClick`. | Cierra el pop-up preventivo preservando el valor en `txtPep1`. | ✅ Entregado |

### 3.3 Pop-up Modal de Confirmación de Liquidación (`mdlExitoLiquidacion`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlExitoLiquidacion` | Diálogo Modal de Éxito | No | Pop-up interactivo con check verde que certifica la liquidación y disparo de OC. | Despliegue automático tras confirmación exitosa del microservicio backend. | ✅ Entregado |
| `lblMensajeExito` | Etiqueta de Texto | No | Despliega el texto de confirmación oficial (`MSG-FIJ-676`). | Texto exacto: *"Se liquidó con éxito la solicitud"*. | ✅ Entregado |
| `btnOkPopup` | Botón Primario | Sí | Cierra el modal de éxito y refresca reactivamente la grilla principal. Evento `onClick`. | Cierra la ventana emergente y recarga la grilla mostrando el estado `ATENDIDO`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | La liquidación registra de forma inmutable en bitácora el usuario responsable (`usuario_atencion`) y timestamp oficial (`fecha_atencion = NOW()`). | Auditoría / Trazabilidad |
| `RN-FIJ-018` | Asignación Formal de PEP1 en Liquidación | La liquidación exige que la solicitud esté en `GESTIONADO`, el ingreso de una clave PEP1 válida (`MSG-FIJ-673/674`), y valida que el Itemplan Madre no cuente con una Solicitud de OC previa (`MSG-FIJ-675`). Imputa formalmente la PEP1 al expediente macro. | Lógica de Negocio / Integridad |
| `RN-FIJ-019` | Disparo Automático de Solicitud de Creación de OC | Al transicionar la solicitud a `ATENDIDO`, el sistema genera automáticamente para el Itemplan Madre su solicitud de emisión de Orden de Compra ante SAP ERP en estado `PENDIENTE`, conservando el importe parametrizado en la obra. | Automatización / Transaccional |
| `RN-FIJ-020` | Gobierno de Obras Elegibles en Estado Registrado | La habilitación presupuestal aplica exclusivamente a obras madre en estado `Registrado`, asegurando que no se generen compromisos financieros sobre proyectos cancelados. | Calidad de Datos |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-676`: `"Se liquidó con éxito la solicitud"`  
    *(Disparador: Confirmación de liquidación en backend, vinculación de PEP1 y disparo de Solicitud de OC; desplegado en pop-up modal con check verde).*
* **Mensaje de Confirmación Preventiva:**  
  * `MSG-FIJ-678`: `"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"`  
    *(Disparador: Gestor presiona `btnLiquidar` en el modal interactivo).*
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-673`: `"Debe ingresar una PEP1 para liquidar la solicitud presupuestal."`  
    *(Disparador: Intento de presionar `btnLiquidar` manteniendo el campo `txtPep1` vacío).*
  * `MSG-FIJ-674`: `"El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."`  
    *(Disparador: Estructura o sintaxis no conforme en el código de Elemento PEP ingresado).*
  * `MSG-FIJ-675`: `"No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."`  
    *(Disparador: Detección en backend de que el Itemplan Madre ya registra una Solicitud de OC generada).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlLiquidarSolicitud` (Modal de Asignación de PEP1):**
  * *Función Operativa:* Proveer la interfaz para la imputación formal de la clave presupuestal PEP1 sobre la solicitud gestionada (`RN-FIJ-018`).
  * *Evento / Acción Disparadora:* Clic en el ícono de herramienta/llave `icnLiquidar` en una fila en estado `GESTIONADO` de la grilla `/getSolHabiPres`.
  * *Validación y Reglas Asociadas:* Verifica que la solicitud esté en estado `GESTIONADO`. Muestra la cabecera `SOLICITUD: SHP-...`.
  * *Feedback Visual al Usuario:* Ventana modal emergente con diseño corporativo, foco automático en el input `txtPep1` y backdrop oscuro bloqueante.

* **`txtPep1` (Cuadro de Texto con Máscara para Código PEP):**
  * *Función Operativa:* Captura el código oficial del Elemento PEP asignado en SAP (ej: `P-0000-24-0137-00002`).
  * *Evento / Acción Disparadora:* Evento `onInput`.
  * *Validación y Reglas Asociadas:* Validación de longitud y formato alfanumérico. Si está vacío al liquidar, emite `MSG-FIJ-673`. Si no cumple con el patrón canónico de PEP, emite `MSG-FIJ-674`.
  * *Feedback Visual al Usuario:* Máscara interactiva con formateo automático de guiones y borde reactivo de validación.

* **`mdlConfirmacionPreventiva` (Pop-up Interactivo de Confirmación):**
  * *Función Operativa:* Prevenir liquidaciones accidentales solicitando confirmación explícita al operador (`MSG-FIJ-678`).
  * *Evento / Acción Disparadora:* Clic en `btnLiquidar` tras superar las validaciones de formato de la PEP1.
  * *Validación y Reglas Asociadas:* Muestra el texto oficial *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* con botones `SÍ` y `NO`.
  * *Feedback Visual al Usuario:* Diálogo de confirmación centrado con foco predeterminado en `btnConfirmarSi`.

* **`mdlExitoLiquidacion` (Pop-up Modal de Confirmación con Check Verde):**
  * *Función Operativa:* Notificar de forma fehaciente al operador la liquidación exitosa de la solicitud y la generación automática de la Solicitud de OC (`RN-FIJ-019`).
  * *Evento / Acción Disparadora:* Recepción de respuesta HTTP 200 OK con confirmación transaccional desde el microservicio backend.
  * *Validación y Reglas Asociadas:* Presenta ícono de check verde animado y texto oficial `MSG-FIJ-676`: *"Se liquidó con éxito la solicitud"*.
  * *Feedback Visual al Usuario:* Pop-up interactivo modal con botón primario `btnOkPopup` para retornar a la bandeja y recargar la grilla.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales desacoplados gestionados mediante `MatDialog` de Angular Material, garantizando un flujo secuencial: Modal de Captura -> Pop-up Preventivo -> Transacción Backend -> Pop-up Modal de Éxito.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `solicitudLiquidarSignal`: Almacena la solicitud activa sujeta a liquidación.
  * `pep1InputSignal`: Controla reactivamente el valor y la validez sintáctica de la PEP.
  * `liquidandoSignal`: Deshabilita controles para impedir múltiples envíos concurrentes.
* **Flujo de Interacción:**
  1. En `/getSolHabiPres`, el usuario filtra por estado `GESTIONADO` y ubica el expediente.
  2. Presiona el ícono de llave `icnLiquidar`. Se abre `mdlLiquidarSolicitud`.
  3. Ingresa la clave PEP1 en `txtPep1` y presiona `btnLiquidar`.
  4. Aparece el pop-up preventivo `mdlConfirmacionPreventiva`. El usuario presiona `btnConfirmarSi`.
  5. El microservicio backend valida la ausencia de solicitudes de OC previas, actualiza el estado a `ATENDIDO`, vincula la PEP1 al Itemplan Madre e inserta la Solicitud de Creación de OC en estado `PENDIENTE` ante SAP ERP.
  6. Se despliega el pop-up modal `mdlExitoLiquidacion` con check verde y mensaje `MSG-FIJ-676`. Al presionar `btnOkPopup`, la grilla se refresca mostrando el estado `ATENDIDO` y el código PEP1 asignado.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-230 @smoke @happy_path @liquidar
Escenario: Liquidación exitosa con asignación de PEP1 y disparo automático de Solicitud de OC
  Dado que el usuario autenticado con perfil "PLANESTRATEGICA_CONTROLADOR" visualiza en la grilla una solicitud en estado "GESTIONADO" vinculada al Itemplan Madre "M-26-10-016" con monto "150000.00"
  Cuando presiona el ícono de herramienta "icnLiquidar"
  Entonces el sistema abre el diálogo modal "mdlLiquidarSolicitud" mostrando la cabecera correspondiente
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

@HU-FIJ-230 @negative @validation_pep_vacia
Escenario: Bloqueo de liquidación por dejar el campo PEP1 vacío
  Dado que el usuario se encuentra en el modal "mdlLiquidarSolicitud" con el campo "txtPep1" en blanco
  Cuando presiona el botón "btnLiquidar"
  Entonces el sistema bloquea el avance al pop-up preventivo
  Y despliega la alerta de error oficial "MSG-FIJ-673": "Debe ingresar una PEP1 para liquidar la solicitud presupuestal."
  Y mantiene el foco en el campo "txtPep1"

@HU-FIJ-230 @negative @validation_pep_formato
Escenario: Bloqueo de liquidación por formato erróneo en el código PEP1
  Dado que el usuario ingresa una cadena con formato inválido como "PEP-INVALIDA-123" en "txtPep1"
  Cuando presiona el botón "btnLiquidar"
  Entonces el componente detecta la inconsistencia de máscara
  Y despliega la notificación de error oficial "MSG-FIJ-674": "El formato de la PEP1 esta errado. Debe contener una estructura alfanumérica válida."

@HU-FIJ-230 @negative @solicitud_oc_existente
Escenario: Bloqueo de liquidación por detección de Solicitud de OC previa en el Itemplan Madre
  Dado que el usuario confirma la liquidación con una PEP1 válida
  Cuando el microservicio backend verifica las premisas de estado y constata que el Itemplan Madre ya cuenta con una Solicitud de OC previa registrada
  Entonces interrumpe la transacción atómica
  Y emite el mensaje bloqueante oficial "MSG-FIJ-675": "No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."
  Y no altera el estado de la solicitud ni genera una nueva orden

@HU-FIJ-230 @alternative @cancel_popup
Escenario: Cancelación de la liquidación en el pop-up preventivo
  Dado que el usuario ingresó una PEP1 válida y visualiza el pop-up "mdlConfirmacionPreventiva"
  Cuando presiona el botón secundario "btnConfirmarNo" ("NO")
  Entonces el pop-up de confirmación se cierra sin persistir cambios en backend ni en SAP
  Y retorna el foco al modal "mdlLiquidarSolicitud" preservando el código ingresado en "txtPep1"

@HU-FIJ-230 @security @forbidden
Escenario: Bloqueo de liquidación a usuarios de Empresa Colaboradora (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta enviar una petición de liquidación presupuestal
  Cuando el microservicio intercepta la solicitud HTTP PUT
  Entonces deniega la operación retornando error HTTP 403 Forbidden
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:habilitacion_presupuestal:settle`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-673`, `MSG-FIJ-674`, `MSG-FIJ-675`, `MSG-FIJ-676`, `MSG-FIJ-678`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @liquidar`, `@validation_pep_vacia`, `@validation_pep_formato`, `@solicitud_oc_existente`, `@cancel_popup` y `@forbidden`.
