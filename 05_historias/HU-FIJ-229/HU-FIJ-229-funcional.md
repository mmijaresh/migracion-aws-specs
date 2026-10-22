---
id: HU-FIJ-229
title: "Especificación Funcional: Gestión de Solicitud y Registro de Sustento Técnico Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-017
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-229 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-229`  
> **Título:** Gestión de Solicitud y Registro de Sustento Técnico Presupuestal  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-228` (Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `PLANESTRATEGICA_CONTROLADOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`),
* **Quiero:** Disponer de las acciones en fila de la bandeja presupuestal para: (1) abrir el modal interactivo `GESTIONAR SOLICITUD` sobre un expediente en estado `PENDIENTE`, ingresar la justificación técnica obligatoria del requerimiento de fondos, confirmar la operación en el pop-up preventivo y transicionar la solicitud a estado `GESTIONADO`; y (2) abrir el modal de visualización en solo lectura para inspeccionar el sustento registrado en solicitudes gestionadas,
* **Para:** Justificar formalmente la necesidad presupuestal de la obra pública macro ante el equipo de Planificación Financiera (FinOps), garantizando la consistencia técnica previa a la asignación y liquidación del código PEP1 en SAP ERP.

---

## 2. Contexto Operativo y Alcance de Negocio

En el flujo de vida de la habilitación presupuestal de Obras Públicas, la **Fase 2 (`GESTIONADO`)** representa la compuerta de sustentación técnica y formalización del requerimiento financiero. Cuando un Itemplan Madre nace en estado `PENDIENTE`, carece de una descripción detallada sobre el alcance específico de los fondos solicitados.

El Gestor de Integratel (TDP) es el único facultado para abrir el modal `GESTIONAR SOLICITUD` desde la bandeja `/getSolHabiPres` (`HU-FIJ-228`), fundamentar la solicitud ingresando un comentario técnico pericial (ej: necesidad de fondos para estudios de mecánica de suelos, licencias MTC o replanteo de interferencias) y ratificar la acción en una confirmación preventiva.

Asimismo, una vez que la solicitud transiciona al estado `GESTIONADO`, el sistema preserva el comentario técnico en modo inmutable de solo lectura, permitiendo a cualquier actor autorizado de Planificación o Ingeniería auditar el sustento histórico antes de imputar la PEP1 (`HU-FIJ-230`).

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue del modal interactivo `mdlGestionarSolicitud` desde el ícono de check en filas con estado `PENDIENTE`.
  * Visualización en cabecera del identificador de la solicitud (`SOLICITUD: SHP-...`).
  * Captura obligatoria del sustento técnico en área de texto multilínea (`txtComentario`).
  * Validación bloqueante ante comentario vacío o con puros espacios (`MSG-FIJ-671`).
  * Disparo del pop-up preventivo interactivo `mdlConfirmacionPreventiva` con la confirmación oficial (`MSG-FIJ-678`).
  * Transición de estado de `PENDIENTE` a `GESTIONADO`, registrando usuario responsable y marca de tiempo oficial.
  * Emisión de mensaje de confirmación exitosa (`MSG-FIJ-679`) y actualización reactiva de la grilla.
  * Despliegue del modal informativo `mdlVerComentario` en modo solo lectura para filas en estado `GESTIONADO`.
  * Restricción y exclusión terminante a empresas colaboradoras contratistas (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * Asignación y validación del código PEP1 (gestionado en `HU-FIJ-230`).
  * Disparo de la solicitud de creación de Orden de Compra ante SAP ERP (gestionado en `HU-FIJ-230`).
  * Cancelación o anulación del expediente de Itemplan Madre.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`mdl`, `lbl`, `txt`, `btn`, `spn`).

### 3.1 Modal `GESTIONAR SOLICITUD` (`mdlGestionarSolicitud`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlGestionarSolicitud` | Diálogo Modal | Sí | Ventana modal emergente que captura la justificación presupuestal de la solicitud. | Transición fluida con backdrop bloqueante. Cierre por tecla Escape o botón de descarte. |
| `lblSolicitudHeader` | Etiqueta de Texto | Sí | Muestra el código de la solicitud en la cabecera del modal (`SOLICITUD: SHP-...`). | Solo lectura. Refleja el identificador único del expediente seleccionado. |
| `txtComentario` | Área de Texto / TextArea | Sí | Captura la justificación técnica del requerimiento presupuestal. Evento `onInput`. | **Campo obligatorio (`RN-FIJ-017`).** Si está vacío al intentar enviar, emite alerta `MSG-FIJ-671`. Límite de 1000 caracteres. |
| `btnGestionar` | Botón Primario | Sí | Valida el contenido y dispara el pop-up preventivo interactivo. Evento `onClick`. | Habilitado reactivamente. Si el comentario es válido, abre `mdlConfirmacionPreventiva`. |
| `btnCancelarGestion` | Botón Secundario | Sí | Cierra el diálogo modal descartando el texto ingresado. Evento `onClick`. | Cierra `mdlGestionarSolicitud` sin persistir información. |

### 3.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlConfirmacionPreventiva` | Diálogo de Confirmación | Sí | Pop-up interactivo que solicita ratificación explícita de la operación (`MSG-FIJ-678`). | Texto oficial: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*. |
| `btnConfirmarSi` | Botón Primario | Sí | Ratifica la operación y despacha la petición de actualización. Evento `onClick`. | Activa spinner de carga. Si es exitoso, despliega notificación `MSG-FIJ-679`. |
| `btnConfirmarNo` | Botón Secundario | Sí | Cancela la confirmación y retorna el foco al modal de gestión. Evento `onClick`. | Cierra el pop-up preventivo preservando el texto en `txtComentario`. |

### 3.3 Modal Informativo de Comentario Registrado (`mdlVerComentario`)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlVerComentario` | Diálogo Informativo | Sí | Despliega en solo lectura el sustento registrado en solicitudes gestionadas. | Se abre al hacer clic en el ícono de check de una fila en estado `GESTIONADO`. |
| `lblSolicitudHeaderVer` | Etiqueta de Texto | Sí | Muestra el código de la solicitud consultada (`SOLICITUD: SHP-...`). | Solo lectura en la cabecera del modal. |
| `lblComentarioRegistrado` | Área de Texto / Solo Lectura | Sí | Muestra el texto íntegro del sustento técnico registrado en la Fase 2. | **Bloqueado para edición (solo lectura).** Muestra el comentario histórico inalterable. |
| `btnCerrarVerComentario` | Botón Primario | Sí | Cierra el modal informativo y retorna a la bandeja. Evento `onClick`. | Cierra la ventana modal sin alterar el estado de la grilla. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con perfiles oficiales autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `PLANESTRATEGICA_CONTROLADOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** Toda petición HTTP de gestión o consulta exige token Bearer JWT íntegro y vigente con claims de segmento Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso DB `406` gobierna las operaciones presupuestales. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la justificación o visualización de presupuestos internos bajo política SoD.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** La gestión de la solicitud registra en la bitácora inmutable de auditoría el usuario responsable (`usuario_gestion`) y la marca temporal oficial (`fecha_gestion = NOW()`).
* **`RN-FIJ-017` (Justificación Técnica Obligatoria en Transición a GESTIONADO):** La transición de `PENDIENTE` a `GESTIONADO` exige:
  1. Que la solicitud se encuentre en estado `PENDIENTE` (`MSG-FIJ-672`).
  2. El ingreso de un comentario técnico no vacío en `txtComentario` con longitud mínima de 10 caracteres (`MSG-FIJ-671`).
  3. La ratificación explícita del operador en el pop-up preventivo interactivo (`MSG-FIJ-678`).

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-671` | Bloqueante | *"Debe ingresar un comentario para gestionar la solicitud."* | Intento de presionar el botón `Gestionar` con el campo `txtComentario` vacío. |
| `MSG-FIJ-672` | Bloqueante | *"Solo puede pasar a gestionado la solicitud si esta en estado pendiente."* | Intento anómalo de gestionar una solicitud que no se encuentra en estado `PENDIENTE`. |
| `MSG-FIJ-678` | Confirmación | *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"* | Disparo preventivo al presionar `btnGestionar` en el modal de gestión. |
| `MSG-FIJ-679` | Éxito | *"Se gestionó con éxito la solicitud"* | Confirmación exitosa de la transición a estado `GESTIONADO`. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante la interacción con los modales. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso de un perfil no autorizado o contratista excluida (EECC). |

---

## 5. Flujos Operativos Funcionales

```mermaid
flowchart TD
    Start(["🟢 Inicio: Clic en ícono de check en fila de /getSolHabiPres"]) --> CheckState{"¿Cuál es el estado de la fila?"}
    
    %% Rama 1: Estado PENDIENTE -> GESTIONAR
    CheckState -- "PENDIENTE" --> OpenModalGestion["Abrir modal mdlGestionarSolicitud"]
    OpenModalGestion --> RenderHeader["Mostrar cabecera con código SOLICITUD: SHP-..."]
    RenderHeader --> InputComentario["Gestor redacta sustento técnico en txtComentario"]
    
    InputComentario --> ClickGestionar["Gestor hace clic en botón 'Gestionar'"]
    ClickGestionar --> ValidateComentario{"¿Comentario no vacío y >= 10 caracteres? (RN-FIJ-017)"}
    
    ValidateComentario -- No --> AlertEmptyComentario["Alerta MSG-FIJ-671: Debe ingresar un comentario"]
    AlertEmptyComentario --> InputComentario
    
    ValidateComentario -- Sí --> OpenConfirmPop["Abrir pop-up preventivo mdlConfirmacionPreventiva (MSG-FIJ-678)"]
    OpenConfirmPop --> UserConfirm{"¿Usuario presiona 'SÍ' o 'NO'?"}
    
    UserConfirm -- "NO" --> CloseConfirmPop["Cerrar pop-up preventivo y preservar texto en txtComentario"]
    CloseConfirmPop --> InputComentario
    
    UserConfirm -- "SÍ" --> SendUpdate["Despachar actualización de estado a GESTIONADO"]
    SendUpdate --> CheckPrecondition{"¿Solicitud sigue en PENDIENTE?"}
    CheckPrecondition -- No --> AlertInvalidState["Alerta MSG-FIJ-672: Solo puede pasar a gestionado si está pendiente"]
    AlertInvalidState --> RefreshGrid
    
    CheckPrecondition -- Sí --> ProcessTransition["Persistir estado GESTIONADO, usuario y timestamp (RN-FIJ-002)"]
    ProcessTransition --> ShowSuccessToast["Desplegar notificación oficial MSG-FIJ-679"]
    ShowSuccessToast --> CloseModals["Cerrar modales interactivos"]
    CloseModals --> RefreshGrid["Refrescar fila reactivamente en la bandeja con badge GESTIONADO"]
    RefreshGrid --> EndFlow(["🟢 Fin: Solicitud gestionada"])

    %% Rama 2: Estado GESTIONADO -> VER COMENTARIO
    CheckState -- "GESTIONADO" --> OpenModalVer["Abrir modal informativo mdlVerComentario"]
    OpenModalVer --> DisplayReadOnly["Mostrar código de solicitud y sustento en solo lectura"]
    DisplayReadOnly --> ClickCloseVer["Gestor presiona botón 'Cerrar'"]
    ClickCloseVer --> EndFlow
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Modal `GESTIONAR SOLICITUD` (`mdlGestionarSolicitud`)

```text
+------------------------------------------------------------------------------------+
|  GESTIONAR SOLICITUD: SHP-2026-10-00004                                            |
+------------------------------------------------------------------------------------+
|                                                                                    |
|  INGRESE COMENTARIO / SUSTENTO TÉCNICO: (*)                                        |
|  +------------------------------------------------------------------------------+  |
|  | Se requiere habilitar una pep con 50000 soles para estudio de mecánica de    |  |
|  | suelos, elaboración de expediente técnico y pago de tasas municipales ante   |  |
|  | la Municipalidad Metropolitana de Lima para la obra colectora norte.          |  |
|  +------------------------------------------------------------------------------+  |
|  Caracteres restantes: 792 / 1000                                                  |
|                                                                                    |
+------------------------------------------------------------------------------------+
|                                             [ Cancelar ]              [ Gestionar ]|
+------------------------------------------------------------------------------------+
```

### 6.2 Pop-up Preventivo de Confirmación (`mdlConfirmacionPreventiva`)

```text
+--------------------------------------------------------------------------+
|                                                                          |
|                                 ( ? )                                    |
|                       CONFIRMACIÓN DE OPERACIÓN                          |
|                                                                          |
|         ¿Está seguro de realizar la siguiente operación?                 |
|         Asegúrese de validar la información                              |
|                                                                          |
|                     [ NO ]                  [ SÍ ]                       |
|                                                                          |
+--------------------------------------------------------------------------+
```

### 6.3 Modal Informativo de Sustento en Solo Lectura (`mdlVerComentario`)

```text
+------------------------------------------------------------------------------------+
|  CONSULTA DE SUSTENTO: SHP-2026-10-00004                                           |
+------------------------------------------------------------------------------------+
|                                                                                    |
|  SUSTENTO TÉCNICO REGISTRADO POR EL GESTOR:                                        |
|  +------------------------------------------------------------------------------+  |
|  | Se requiere habilitar una pep con 50000 soles para estudio de mecánica de    |  |
|  | suelos, elaboración de expediente técnico y pago de tasas municipales ante   |  |
|  | la Municipalidad Metropolitana de Lima para la obra colectora norte.     (X) |  |
|  +------------------------------------------------------------------------------+  |
|  Registrado por: C99812 (Gestor Integratel TDP) · Fecha: 19/10/2026 20:25:00 UTC   |
|                                                                                    |
+------------------------------------------------------------------------------------+
|                                                                         [ Cerrar ] |
+------------------------------------------------------------------------------------+
  Leyenda: (X) = Campo inmutable de solo lectura.
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Transición Exitosa de Solicitud a `GESTIONADO`
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado en `/getSolHabiPres` con solicitud en estado `PENDIENTE`.
* **Paso a Paso:**
  1. El Gestor localiza la solicitud `SHP-2026-10-00004` en estado `PENDIENTE` y hace clic en el ícono de check `icnGestionar`.
  2. Se abre el diálogo modal `mdlGestionarSolicitud`.
  3. Ingresa en `txtComentario`: *"Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias"*.
  4. Presiona el botón `btnGestionar`.
  5. El sistema despliega el pop-up preventivo `mdlConfirmacionPreventiva` con `MSG-FIJ-678`.
  6. El Gestor presiona el botón `btnConfirmarSi`.
  7. El microservicio actualiza la solicitud a estado `GESTIONADO`, estampa el usuario y fecha oficial en bitácora (`RN-FIJ-002`).
  8. Se despliega la notificación toast de éxito `MSG-FIJ-679`: *"Se gestionó con éxito la solicitud"*.
  9. Los modales se cierran y la grilla refresca la fila mostrando el badge `GESTIONADO`.

### Caso de Uso 2: Intento de Envío con Comentario Vacío
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. En el modal `mdlGestionarSolicitud`, el Gestor omite redactar el sustento y presiona `btnGestionar`.
  2. El sistema detecta el campo vacío e impide la apertura del pop-up preventivo.
  3. Emite la alerta de validación oficial `MSG-FIJ-671`: *"Debe ingresar un comentario para gestionar la solicitud."*.
  4. El foco permanece en el área de texto resaltada en advertencia.

### Caso de Uso 3: Consulta del Comentario en Solicitud Gestionada
* **Actor:** Controlador de Planificación (FinOps).
* **Paso a Paso:**
  1. En la bandeja presupuestal, el Controlador filtra por estado `GESTIONADO`.
  2. En la solicitud `SHP-2026-10-00004`, pulsa el ícono de check `icnVerComentario`.
  3. Se abre el modal `mdlVerComentario` mostrando el texto del sustento en modo solo lectura (`lblComentarioRegistrado`).
  4. Tras revisar la justificación técnica, presiona `btnCerrarVerComentario`.
  5. El modal se cierra sin realizar modificaciones.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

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

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Antecesora** | Prerrequisito | `HU-FIJ-228` (Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal) |
| **Historia Sucesora** | Continuidad | `HU-FIJ-230` (Liquidación con Asignación de PEP1 y Disparo de Solicitud de OC) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md)) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-017` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Obligatoriedad del Sustento Técnico:** El botón `Gestionar` no activa el pop-up preventivo si `txtComentario` carece de un texto descriptivo de al menos 10 caracteres (`MSG-FIJ-671`).
2. **Gate 2: Ratificación Preventiva Obligatoria:** Ninguna solicitud transiciona a `GESTIONADO` sin la confirmación interactiva en `mdlConfirmacionPreventiva` (`MSG-FIJ-678`).
3. **Gate 3: Inmutabilidad en Solo Lectura:** El modal `mdlVerComentario` bloquea la edición del sustento histórico, permitiendo únicamente su lectura y cierre.
4. **Gate 4: Precondición de Estado:** La transición a `GESTIONADO` exige que el registro esté previamente en `PENDIENTE`, bloqueando cualquier mutación anómala con `MSG-FIJ-672`.
