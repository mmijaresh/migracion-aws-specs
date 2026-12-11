---
id: "HU-FIJ-229"
title: "Gestión de Solicitud y Registro de Sustento Técnico Presupuestal"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANSOLHABPRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-228"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-017"
legacy_reference:
  route: "/gestionarSolHabPresuMadre"
  permission_db_id: 406
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::gestionarSolHabPresuMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-229`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-229` (✅ Entregado)
* **Título de la Historia:** Gestión de Solicitud y Registro de Sustento Técnico Presupuestal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modales de Gestión de Solicitud: Registro de Sustento (`#modalGestion`) y Visualización de Comentario (`#modalVerComentario`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `PLANESTRATEGICA_CONTROLADOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer de las acciones en fila de la bandeja presupuestal para: (1) abrir el modal interactivo `GESTIONAR SOLICITUD` sobre un expediente en estado `PENDIENTE`, ingresar la justificación técnica obligatoria del requerimiento de fondos, confirmar la operación en el pop-up preventivo y transicionar la solicitud a estado `GESTIONADO`; y (2) abrir el modal de visualización en solo lectura para inspeccionar el sustento registrado en solicitudes gestionadas, (✅ Entregado)
* **Valor / Beneficio (Para):** Justificar formalmente la necesidad presupuestal de la obra pública macro ante el equipo de Planificación Financiera (FinOps), garantizando la consistencia técnica previa a la asignación y liquidación del código PEP1 en SAP ERP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Titular operativo responsable del ingreso del sustento técnico.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor zonal con atribuciones de sustento.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefe territorial con supervisión presupuestal.
  * `PLANESTRATEGICA_CONTROLADOR` (ID `112`, scope `fija:plan:control`): Controlador de planificación para auditoría de fondos.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y auditoría transaccional.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte nacional de despliegue.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las contratas colaboradoras no pueden ingresar justificaciones presupuestales ni consultar sustentos financieros internos (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:habilitacion_presupuestal:manage`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura del modal `mdlGestionarSolicitud` condicionada a la directiva `*hasPermission="'fija:habilitacion_presupuestal:manage'"`. Si el usuario carece del permiso, el ícono de check se presenta en modo deshabilitado.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint transaccional `PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/gestionar` protegido con `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:manage')")`. Retorna `HTTP 403 Forbidden` ante accesos no autorizados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el ciclo de vida de la habilitación presupuestal, la Fase 2 (`GESTIONADO`) constituye la compuerta de validación técnica donde el Gestor de Integratel especifica y justifica formalmente ante FinOps la necesidad de los fondos (ej: *"Se requiere habilitar una PEP con 50000 soles para estudio técnico y licencias MTC"*). Este sustento es prerrequisito obligatorio para que Planificación proceda a imputar la bolsa PEP1 (`RN-FIJ-017`).
* **Paso previo en la operación:** La solicitud presupuestal se encuentra en estado `PENDIENTE` en la grilla tras el alta del Itemplan Madre (`HU-FIJ-228`).
* **Paso posterior en la operación:** La solicitud transiciona al estado `GESTIONADO`, estampando en bitácora el usuario y timestamp oficial; la fila queda lista para ser liquidada en Fase 3 con código PEP1 (`HU-FIJ-230`).
* **Premisas de Estado:** La solicitud debe estar estrictamente en estado `PENDIENTE`. Si el usuario intenta gestionar una solicitud en otro estado, el sistema bloquea la mutación emitiendo `MSG-FIJ-672`. El comentario técnico de requerimiento es obligatorio y no puede estar vacío (`MSG-FIJ-671`).
* 🚫 **Fuera de Alcance:** La liquidación con código PEP1 y el disparo de la Solicitud de Orden de Compra ante SAP (atendidos en `HU-FIJ-230`), y la alteración de datos básicos del Itemplan Madre.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).

### 3.1 Modal `GESTIONAR SOLICITUD` (`mdlGestionarSolicitud`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlGestionarSolicitud` | Diálogo Modal | Sí | Ventana modal emergente que captura la justificación presupuestal de la solicitud. | Transición fluida con backdrop bloqueante. Cierre por tecla Escape o botón de descarte. | ✅ Entregado |
| `lblSolicitudHeader` | Etiqueta de Texto | Sí | Muestra el código de la solicitud en la cabecera del modal (`SOLICITUD: SHP-...`). | Solo lectura. Refleja el identificador único del expediente seleccionado. | ✅ Entregado |
| `txtComentario` | Área de Texto / TextArea | Sí | Captura la justificación técnica del requerimiento presupuestal. Evento `onInput`. | **Campo obligatorio (`RN-FIJ-017`).** Si está vacío al intentar enviar, emite alerta `MSG-FIJ-671`. Longitud máxima de 1000 caracteres. | ✅ Entregado |
| `btnGestionar` | Botón Primario | Sí | Valida el contenido y dispara el pop-up preventivo interactivo. Evento `onClick`. | Habilitado reactivamente. Si el comentario es válido, abre `mdlConfirmacionPreventiva`. | ✅ Entregado |
| `btnCancelarGestion` | Botón Secundario | Sí | Cierra el diálogo modal descartando el texto ingresado. Evento `onClick`. | Cierra `mdlGestionarSolicitud` sin persistir información. | ✅ Entregado |

### 3.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlConfirmacionPreventiva` | Diálogo Modal de Confirmación | Sí | Pop-up interactivo que solicita ratificación explícita de la operación (`MSG-FIJ-678`). | Texto oficial: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*. | ✅ Entregado |
| `btnConfirmarSi` | Botón Primario | Sí | Ratifica la operación y despacha la petición `PUT` hacia el backend. Evento `onClick`. | Activa spinner `spnGestionar` en backend. Si es exitoso, despliega notificación `MSG-FIJ-679`. | ✅ Entregado |
| `btnConfirmarNo` | Botón Secundario | Sí | Cancela la confirmación y retorna el foco al modal de gestión. Evento `onClick`. | Cierra el pop-up preventivo preservando el texto en `txtComentario`. | ✅ Entregado |

### 3.3 Modal Informativo de Comentario Registrado (`mdlVerComentario`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlVerComentario` | Diálogo Modal Informativo | Sí | Despliega en solo lectura el sustento registrado en solicitudes gestionadas. | Se abre al hacer clic en el ícono de check de una fila en estado `GESTIONADO`. | ✅ Entregado |
| `lblSolicitudHeaderVer` | Etiqueta de Texto | Sí | Muestra el código de la solicitud consultada (`SOLICITUD: SHP-...`). | Solo lectura en la cabecera del modal. | ✅ Entregado |
| `lblComentarioRegistrado` | Área de Texto / Solo Lectura | Sí | Muestra el texto íntegro del sustento técnico registrado en la Fase 2. | **Bloqueado para edición (`readonly / disabled`).** Muestra el comentario histórico. | ✅ Entregado |
| `btnCerrarVerComentario` | Botón Primario | Sí | Cierra el modal informativo y retorna a la bandeja. Evento `onClick`. | Cierra la ventana modal sin alterar el estado de la grilla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `PLANESTRATEGICA_CONTROLADOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | La gestión de la solicitud registra en bitácora inmutable el usuario responsable (`usuario_gestion`) y timestamp oficial (`fecha_gestion = NOW()`). | Auditoría / Trazabilidad |
| `RN-FIJ-017` | Justificación Técnica Obligatoria en Transición a GESTIONADO | La transición de `PENDIENTE` a `GESTIONADO` exige el ingreso de un comentario descriptivo no vacío en `txtComentario` (`MSG-FIJ-671`) y confirmación preventiva (`MSG-FIJ-678`). | Transición de Estado |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-679`: `"Se gestionó con éxito la solicitud"`  
    *(Disparador: Confirmación exitosa de la mutación a estado `GESTIONADO` en backend).*
* **Mensaje de Confirmación Preventiva:**  
  * `MSG-FIJ-678`: `"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"`  
    *(Disparador: Gestor presiona `btnGestionar` en el modal interactivo).*
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-671`: `"Debe ingresar un comentario para gestionar la solicitud."`  
    *(Disparador: Intento de presionar `btnGestionar` con el campo `txtComentario` vacío).*
  * `MSG-FIJ-672`: `"Solo puede pasar a gestionado la solicitud si esta en estado pendiente."`  
    *(Disparador: Intento de gestionar una solicitud que no se encuentra en estado `PENDIENTE`).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlGestionarSolicitud` (Modal de Captura de Sustento Presupuestal):**
  * *Función Operativa:* Capturar el requerimiento explícito de fondos del Gestor TDP antes de remitir la solicitud a FinOps (`RN-FIJ-017`).
  * *Evento / Acción Disparadora:* Clic en el ícono de check `icnGestionar` en una fila en estado `PENDIENTE` de la bandeja `/getSolHabiPres`.
  * *Validación y Reglas Asociadas:* Verifica que la solicitud esté en estado `PENDIENTE` (`MSG-FIJ-672`). Carga la cabecera con el código `SOLICITUD: SHP-...`. El campo `txtComentario` no admite solo espacios en blanco.
  * *Feedback Visual al Usuario:* Ventana modal emergente con animación de apertura, foco automático en el área de texto y contador de caracteres restantes.

* **`txtComentario` (Área de Texto Multilínea):**
  * *Función Operativa:* Redactar la justificación técnica y el monto proyectado para la habilitación de la obra macro (ej: *"Se requiere habilitar una pep con 50000 soles"*).
  * *Evento / Acción Disparadora:* Evento `onInput`.
  * *Validación y Reglas Asociadas:* Longitud mínima de 10 caracteres y máxima de 1000 caracteres. Sanitización automática de inyección de código.
  * *Feedback Visual al Usuario:* Borde del componente en verde al superar la longitud mínima requerida y alerta roja si se intenta enviar vacío.

* **`mdlConfirmacionPreventiva` (Pop-up Interactivo de Confirmación):**
  * *Función Operativa:* Prevenir mutaciones accidentales solicitando ratificación explícita de la operación al operador (`MSG-FIJ-678`).
  * *Evento / Acción Disparadora:* Clic en `btnGestionar` tras validar el comentario.
  * *Validación y Reglas Asociadas:* Muestra el texto oficial *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* con botones `SÍ` y `NO`.
  * *Feedback Visual al Usuario:* Diálogo de alerta centrado sobre el modal de gestión con backdrop oscurecido.

* **`mdlVerComentario` (Modal de Auditoría en Solo Lectura):**
  * *Función Operativa:* Permitir al Gestor o Controlador inspeccionar el sustento registrado en fases previas sin riesgo de alteración accidental.
  * *Evento / Acción Disparadora:* Clic en el ícono de check `icnVerComentario` en una fila en estado `GESTIONADO`.
  * *Validación y Reglas Asociadas:* Carga asíncrona del comentario persistido. El campo `lblComentarioRegistrado` se encuentra inmutablemente bloqueado para edición.
  * *Feedback Visual al Usuario:* Diálogo modal informativo con botón de cierre directo `btnCerrarVerComentario`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales desacoplados gestionados mediante `MatDialog` de Angular Material, con cabecera corporativa, cuerpo de formulario y acciones alineadas a la derecha.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `solicitudGestionSignal`: Almacena los metadatos de la solicitud seleccionada en la grilla.
  * `comentarioSignal`: Maneja reactivamente el texto ingresado y su validez en caliente.
  * `submittingGestionSignal`: Previene dobles clics deshabilitando los botones de confirmación durante la petición HTTP.
* **Flujo de Interacción:**
  1. En `/getSolHabiPres`, el Gestor filtra por estado `PENDIENTE` y localiza la solicitud.
  2. Presiona el ícono de check `icnGestionar`. Se abre `mdlGestionarSolicitud`.
  3. Ingresa el sustento técnico en `txtComentario` y presiona `btnGestionar`.
  4. Aparece el pop-up preventivo `mdlConfirmacionPreventiva`. El Gestor presiona `btnConfirmarSi`.
  5. El microservicio actualiza a `GESTIONADO`, emite la alerta `MSG-FIJ-679`, cierra los modales y refresca la grilla.
  6. Posteriormente, al filtrar por `GESTIONADO`, el usuario puede pulsar el check para revisar el comentario en `mdlVerComentario`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-229 @smoke @happy_path @gestionar
Escenario: Transición exitosa de solicitud de PENDIENTE a GESTIONADO con sustento técnico
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" visualiza en la grilla una solicitud en estado "PENDIENTE" con código "SHP-2026-10-00004"
  Cuando presiona el ícono de check "icnGestionar"
  Entonces el sistema abre el diálogo modal "mdlGestionarSolicitud" mostrando en cabecera "SOLICITUD: SHP-2026-10-00004"
  Cuando ingresa en "txtComentario" el texto "Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias"
  Y presiona el botón "btnGestionar"
  Entonces el sistema despliega el pop-up interactivo "mdlConfirmacionPreventiva" con el mensaje oficial "MSG-FIJ-678": "¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"
  Cuando el usuario presiona el botón "btnConfirmarSi" ("SÍ")
  Entonces el microservicio backend actualiza el estado a "GESTIONADO", registra el usuario y fecha actual de gestión
  Y emite la notificación oficial "MSG-FIJ-679": "Se gestionó con éxito la solicitud"
  Y cierra los modales refrescando la fila en la grilla con el badge "GESTIONADO"

@HU-FIJ-229 @negative @validation_comentario_vacio
Escenario: Bloqueo de gestión por omitir el comentario técnico obligatorio
  Dado que el Gestor se encuentra en el modal "mdlGestionarSolicitud" con el campo "txtComentario" vacío
  Cuando presiona el botón "btnGestionar"
  Entonces el sistema bloquea el avance al pop-up preventivo
  Y despliega la alerta de validación oficial "MSG-FIJ-671": "Debe ingresar un comentario para gestionar la solicitud."
  Y mantiene el foco en el área de texto

@HU-FIJ-229 @alternative @cancel_confirmacion
Escenario: Cancelación de la confirmación preventiva y preservación de datos
  Dado que el Gestor ingresó un comentario válido y visualiza el pop-up preventivo "mdlConfirmacionPreventiva"
  Cuando presiona el botón secundario "btnConfirmarNo" ("NO")
  Entonces el pop-up preventivo se cierra sin persistir cambios en backend
  Y retorna el foco al modal "mdlGestionarSolicitud" preservando intacto el texto ingresado en "txtComentario"

@HU-FIJ-229 @happy_path @ver_comentario
Escenario: Visualización en solo lectura del comentario técnico en estado GESTIONADO
  Dado que el Gestor visualiza en la grilla una solicitud que ya se encuentra en estado "GESTIONADO"
  Cuando presiona el ícono de check "icnVerComentario"
  Entonces el sistema abre el diálogo modal informativo "mdlVerComentario"
  Y el campo "lblComentarioRegistrado" se muestra bloqueado para edición en modo solo lectura exhibiendo el sustento histórico
  Cuando presiona el botón "btnCerrarVerComentario"
  Entonces el modal se cierra retornando el foco a la bandeja sin aplicar cambios

@HU-FIJ-229 @negative @invalid_state
Escenario: Bloqueo de gestión si la solicitud no se encuentra en estado PENDIENTE
  Dado que un usuario intenta enviar una petición de gestión sobre una solicitud que ya está en estado "GESTIONADO" o "ATENDIDO"
  Cuando el microservicio intercepta la solicitud
  Entonces deniega la transición y emite la alerta bloqueante "MSG-FIJ-672": "Solo puede pasar a gestionado la solicitud si esta en estado pendiente."

@HU-FIJ-229 @security @forbidden
Escenario: Bloqueo de mutación a usuarios de Empresa Colaboradora (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta gestionar una solicitud presupuestal
  Cuando el microservicio backend intercepta la solicitud HTTP PUT
  Entonces deniega el acceso retornando error HTTP 403 Forbidden
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:habilitacion_presupuestal:manage`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-671`, `MSG-FIJ-672`, `MSG-FIJ-678`, `MSG-FIJ-679`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @gestionar`, `@validation_comentario_vacio`, `@cancel_confirmacion`, `@ver_comentario`, `@invalid_state` y `@forbidden`.
