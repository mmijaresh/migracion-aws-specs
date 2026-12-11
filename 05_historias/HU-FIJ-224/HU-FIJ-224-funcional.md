---
id: HU-FIJ-224
title: "Especificación Funcional: Registro de Sustento Técnico y Circuito de Notificación para Subsanación"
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
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-224 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-224`  
> **Título:** Registro de Sustento Técnico y Circuito de Notificación para Subsanación  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** `HU-FIJ-223` (Inspección de Hijos y Habilitación Condicional de Edición)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con perfil operativo `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`),
* **Quiero:** Registrar obligatoriamente el sustento técnico y justificación de no conformidad en los modales de observación de Diseño u Operación de una obra hija, persistir la observación en la bitácora inmutable y formalizar la notificación correctiva hacia la Empresa Colaboradora (EECC),
* **Para:** Garantizar la trazabilidad contractual de las causas de rechazo y habilitar la reactivación automática de la obra en la Bandeja de Validación (`/banIMadreVali`) una vez que la EECC cargue los levantamientos técnicos corregidos en el diseño ejecutado.

---

## 2. Contexto Operativo y Alcance de Negocio

En la ejecución de obras públicas de infraestructura de telecomunicaciones, los tramos constructivos (representados por cada Itemplan hijo) son auditados de manera independiente en dos frentes de ingeniería:
1. **Frente de Diseño:** Evalúa metrados de fibra óptica, canalizaciones, cámaras, postes y especificaciones de ingeniería.
2. **Frente de Operación:** Evalúa interferencias físicas, permisos municipales, estudios de campo y autorizaciones viales.

Cuando uno de estos frentes recibe un dictamen desfavorable durante la validación previa, el expediente pasa a la Bandeja de Observación (`HU-FIJ-222`). Desde el modal de desglose de hijos (`HU-FIJ-223`), el Gestor TDP pulsa el lápiz interactivo habilitado en el frente observado (`icnEditarDiseno` o `icnEditarOperacion`). Esta acción abre el diálogo de redacción (`HU-FIJ-224`), cuya meta operativa es capturar de forma mandatoria la justificación pericial de la no conformidad y formalizar el requerimiento de subsanación hacia la contrata.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue del diálogo modal centrado `mdlObservacionFrente` con título dinámico (`OBSERVACIÓN DE DISEÑO` u `OBSERVACIÓN DE OPERACIÓN`).
  * Identificación del código de Itemplan hijo evaluado y el frente técnico correspondiente.
  * Captura obligatoria del sustento técnico mediante el área de texto `txtComentario` con límite de 2000 caracteres y contador dinámico.
  * Bloqueo reactivo de guardado si el comentario está vacío o contiene únicamente espacios en blanco (`RN-FIJ-018`).
  * Persistencia inmutable de la observación con sello de tiempo, usuario y frente auditado (`RN-FIJ-002`).
  * Emisión de notificación y confirmación transaccional con mensaje de éxito `MSG-FIJ-684`: *"Se validó correctamente"*.
  * Formalización del circuito de subsanación hacia la contrata y reactivación automática del lápiz en validación una vez corregido el diseño ejecutado (`RN-FIJ-019`).
* **Fuera del Alcance:**
  * Carga o reevaluación de partidas económicas de la obra (cubierto en Análisis Económico y cotizaciones).
  * Reevaluación final o aprobación definitiva del expediente (gestionada exclusivamente desde la Bandeja de Validación `/banIMadreVali`).

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz de usuario implementa la convención de prefijos estándar (`mdl`, `lbl`, `txt`, `btn`, `tst`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `mdlObservacionFrente` | Diálogo Modal Emergente | Sí | Contenedor del formulario de sustento técnico. Se abre al presionar el lápiz habilitado en `HU-FIJ-223`. | Ventana modal centrada con bloqueo de fondo. Muestra título dinámico: `OBSERVACIÓN DE DISEÑO` u `OBSERVACIÓN DE OPERACIÓN`. |
| `lblItemplanHijoObs` | Etiqueta de Solo Lectura | Sí | Identifica el código del Itemplan hijo observado. | Despliega el código formateado: `Itemplan: [AA-XXXXXXXXXX]` sin permitir edición. |
| `lblFrenteEvaluado` | Etiqueta de Solo Lectura | Sí | Indica el frente técnico evaluado. | Texto descriptivo resaltado: `Frente: DISEÑO` o `Frente: OPERACIÓN`. |
| `txtComentario` | Área de Texto Multilínea | Sí | Captura el sustento técnico y detalles de la no conformidad. Evento `onInput`. | **Regla RN-FIJ-018:** Obligatorio. Si está vacío o contiene solo espacios, bloquea el envío emitiendo `MSG-FIJ-657`. Límite máximo: 2000 caracteres con contador en pantalla. |
| `lblContadorCaracteres` | Etiqueta de Solo Lectura | Sí | Indicador reactivo de caracteres ingresados. | Texto reactivo al pie del área de texto: `[longitud] / 2000 caracteres`. |
| `btnAceptar` | Botón Primario de Envío | Sí | Confirma el registro del sustento técnico y dispara la notificación. Evento `onClick`. | Ejecuta validación de texto. Muestra indicador de progreso durante la transacción. Al culminar, emite mensaje `MSG-FIJ-684` y cierra el modal. |
| `btnCancelar` | Botón Secundario de Descarte | Sí | Cancela la operación sin guardar cambios. Evento `onClick` o tecla `Escape`. | Cierra el diálogo modal descartando el texto escrito y devuelve el foco al modal de obras hijas. |
| `tstNotificacion` | Componente Toast / Alerta | No | Notificación flotante de confirmación o error de negocio. | Despliega `MSG-FIJ-684` al confirmar el registro, o `MSG-FIJ-657` ante validación fallida. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con perfiles autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se deniega el acceso.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** La solicitud de confirmación exige un token Bearer JWT íntegro y vigente con claims de segmento Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo):** El permiso DB `300` gobierna la pantalla. La redacción y envío de sustentos de observación está reservada al Gestor TDP; la contrata receptora solo puede consultar observaciones dirigidas a sus tramos.
* **`RN-FIJ-002` (Trazabilidad y Auditoría de Estados de Obra):** Toda observación técnica debe persistir de manera inmutable: fecha y hora oficial UTC, identificador del usuario Gestor TDP, frente evaluado (`DISEÑO` u `OPERACIÓN`) y el texto íntegro del sustento técnico redactado.
* **`RN-FIJ-018` (Obligatoriedad del Sustento Técnico):** Prohibido registrar o confirmar una observación técnica con el campo de comentario vacío (`txtComentario.trim().length > 0`). Límite máximo de 2000 caracteres. Si el operador pulsa `btnAceptar` sin haber ingresado texto, el sistema bloquea el guardado y emite la alerta `MSG-FIJ-657`.
* **`RN-FIJ-019` (Reactivación Automática en Validación tras Subsanación):** Una vez que la Empresa Colaboradora realiza y carga las correcciones en el diseño ejecutado, el circuito no requiere trámites adicionales ni doble ingreso en `/banIMadreObs`; de manera automática en la Bandeja de Validación (`/banIMadreVali`) se vuelve a habilitar el ícono de lápiz para que el Gestor TDP ejecute la reevaluación.

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-657` | Advertencia | *"Ingrese comentario"* | El Gestor TDP intenta pulsar "Aceptar" con el campo de comentario vacío o compuesto exclusivamente por espacios en blanco. |
| `MSG-FIJ-684` | Éxito | *"Se validó correctamente"* | Confirmación exitosa del registro del sustento técnico en el repositorio central. |
| `MSG-FIJ-689` | Informativo | *"Observación técnica registrada. Notificación generada para subsanación por parte de la EECC"* | Emisión de la notificación de no conformidad orientada a las labores de campo e ingeniería de la contrata. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante la interacción con el modal. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de registro por un usuario que no ostenta el rol de Gestor TDP autorizado. |

---

## 5. Flujo Operativo Funcional

El siguiente diagrama detalla la interacción del Gestor TDP al registrar el sustento técnico y la posterior reactivación automática:

```mermaid
flowchart TD
    Start(["🟢 Inicio: Clic en lápiz de frente observado en HU-FIJ-223"]) --> CheckFrente{"¿Frente accionado?"}
    
    CheckFrente -- "Diseño" --> OpenModalDis["Abrir modal 'OBSERVACIÓN DE DISEÑO'"]
    CheckFrente -- "Operación" --> OpenModalOpe["Abrir modal 'OBSERVACIÓN DE OPERACIÓN'"]
    
    OpenModalDis --> RenderForm["Mostrar código Itemplan hijo y campo txtComentario"]
    OpenModalOpe --> RenderForm
    
    RenderForm --> InputText["Gestor redacta sustento técnico detallado"]
    InputText --> CounterUpdate["Actualizar contador reactivo de caracteres (X / 2000)"]
    
    CounterUpdate --> ActionChoice{"¿Qué acción ejecuta el Gestor?"}
    
    ActionChoice -- "Cancelar o Escape" --> DiscardAction["Descartar cambios sin persistir"]
    DiscardAction --> CloseModalCancel["Cerrar modal y volver a lista de hijos"]
    CloseModalCancel --> EndCancel(["🔴 Fin: Operación cancelada"])
    
    ActionChoice -- "Clic en Aceptar" --> ValidateEmpty{"¿Comentario contiene texto válido? (RN-FIJ-018)"}
    
    ValidateEmpty -- No --> AlertEmpty["Mostrar alerta MSG-FIJ-657: 'Ingrese comentario'"]
    AlertEmpty --> FocusText["Resaltar campo en advertencia y mantener foco"]
    FocusText --> InputText
    
    ValidateEmpty -- Sí --> SaveObservation["Persistir observación inmutable en bitácora (RN-FIJ-002)"]
    SaveObservation --> ShowSuccessToast["Desplegar toast MSG-FIJ-684: 'Se validó correctamente'"]
    ShowSuccessToast --> SendNoticeEECC["Formalizar notificación técnica hacia la contrata EECC"]
    SendNoticeEECC --> CloseModalSuccess["Cerrar diálogo modal y refrescar estado en grilla"]
    
    CloseModalSuccess --> EECCCorrection["EECC ejecuta correcciones técnicas y carga levantamiento"]
    EECCCorrection --> AutoReactivate["Reactivación AUTOMÁTICA de lápiz en /banIMadreVali (RN-FIJ-019)"]
    AutoReactivate --> EndSuccess(["🟢 Fin: Obra lista para reevaluación técnica"])
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Modal de Observación de Diseño (`mdlObservacionFrente`)

```text
+--------------------------------------------------------------------------+
|  OBSERVACIÓN DE DISEÑO                                              [ X ]|
+--------------------------------------------------------------------------+
|                                                                          |
|  Itemplan: 26-1549101018                  Frente Evaluado: DISEÑO        |
|  Obra Madre: M-26-10-016                  EECC: DOMINION PERU S.A.C.     |
|                                                                          |
|  Sustento Técnico de Observación: (*)                                    |
|  +--------------------------------------------------------------------+  |
|  | El plano de interferencias presenta discrepancias en el cruce de   |  |
|  | tuberías del sector 3. Se solicita replanteo topográfico y ajuste  |  |
|  | del metrado de canalización en la partida 11000-0.                 |  |
|  |                                                                    |  |
|  +--------------------------------------------------------------------+  |
|  168 / 2000 caracteres                                                   |
|                                                                          |
|  [Cancelar]                                            [ Aceptar ]       |
+--------------------------------------------------------------------------+
```

### 6.2 Estado de Error por Validación Fallida (`txtComentario` vacío)

```text
+--------------------------------------------------------------------------+
|  OBSERVACIÓN DE DISEÑO                                              [ X ]|
+--------------------------------------------------------------------------+
|                                                                          |
|  Itemplan: 26-1549101018                  Frente Evaluado: DISEÑO        |
|                                                                          |
|  Sustento Técnico de Observación: (*)                                    |
|  +!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!+  |
|  !                                                                    !  |
|  +!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!+  |
|  [!] Ingrese comentario (MSG-FIJ-657)                    0 / 2000 car.   |
|                                                                          |
|  [Cancelar]                                            [ Aceptar ]       |
+--------------------------------------------------------------------------+
```

### 6.3 Notificación Flotante de Confirmación Transaccional

```text
+--------------------------------------------------------------------------+
|  [OK] Se validó correctamente (MSG-FIJ-684)                              |
|  Observación técnica registrada. Notificación enviada a la EECC.        |
+--------------------------------------------------------------------------+
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Registro Exitoso de Observación de Diseño
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** El tramo hijo presenta dictamen de rechazo en Diseño y su lápiz interactivo se encuentra activo en `HU-FIJ-223`.
* **Paso a Paso:**
  1. El Gestor hace clic en el lápiz interactivo de la columna `DISEÑO`.
  2. El sistema despliega el modal `mdlObservacionFrente` con título `OBSERVACIÓN DE DISEÑO`.
  3. El Gestor ingresa las fallas identificadas en metrados y planos.
  4. Pulsa el botón `btnAceptar`.
  5. El sistema persiste el comentario en la bitácora inmutable de auditoría.
  6. Se muestra el toast `MSG-FIJ-684`: *"Se validó correctamente"*.
  7. El modal se cierra y el expediente queda registrado formalmente como observado.

### Caso de Uso 2: Intento de Registro con Comentario Vacío
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El operador abre el modal de observación técnica.
  2. Sin escribir texto (o ingresando únicamente espacios), pulsa el botón `btnAceptar`.
  3. El sistema intercepta el evento e impide la mutación.
  4. Se muestra la advertencia `MSG-FIJ-657`: *"Ingrese comentario"*.
  5. El modal permanece abierto con foco en el control `txtComentario`.

### Caso de Uso 3: Levantamiento de Observación y Reactivación Automática
* **Actor:** Empresa Colaboradora (EECC).
* **Paso a Paso:**
  1. La contrata consulta la observación registrada y elabora los planos corregidos.
  2. Carga el nuevo expediente en el diseño ejecutado.
  3. El sistema procesa la subsanación y, sin requerir reingresos en `/banIMadreObs`, reactiva de forma automática el ícono de lápiz en la Bandeja de Validación (`/banIMadreVali`).
  4. El Gestor TDP puede proceder con la reevaluación inmediata.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de sustento técnico para frente de Diseño
  Dado que el Gestor de Integratel con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" abre el modal "mdlObservacionFrente" para el frente "DISEÑO"
  Y el modal muestra el título "OBSERVACIÓN DE DISEÑO" y el código del Itemplan hijo correspondiente
  Cuando ingresa en "txtComentario" el sustento: "Plano de interferencia vial presenta discrepancia en sector 3"
  Y presiona el botón "btnAceptar"
  Entonces el sistema valida la presencia de texto y persiste el registro en bitácora de auditoría
  Y muestra la notificación de éxito "MSG-FIJ-684": "Se validó correctamente"
  Y formaliza la notificación técnica orientada a la EECC
  Y cierra el modal retornando a la grilla de hijos

@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de sustento técnico para frente de Operación
  Dado que el Gestor de Integratel con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" abre el modal "mdlObservacionFrente" para el frente "OPERACIÓN"
  Cuando ingresa un sustento técnico válido en "txtComentario" y pulsa "btnAceptar"
  Entonces el sistema persiste la observación de operación con estampa de tiempo y usuario
  Y notifica a la contrata para el levantamiento de observaciones

@HU-FIJ-224 @negative @validation
Escenario: Bloqueo de guardado por comentario obligatorio vacío
  Dado que el usuario tiene abierto el modal de observación técnica
  Cuando deja el campo "txtComentario" vacío o ingresa únicamente espacios en blanco
  Y presiona el botón "btnAceptar"
  Entonces el sistema bloquea el envío hacia el servidor
  Y despliega la alerta de validación "MSG-FIJ-657": "Ingrese comentario"
  Y mantiene el modal abierto con foco en el área de texto

@HU-FIJ-224 @alternative @cancel
Escenario: Cancelación voluntaria del registro de observación
  Dado que el usuario redactó un comentario preliminar en "txtComentario"
  Cuando presiona el botón "btnCancelar" o la tecla Escape
  Entonces el sistema descarta el texto ingresado sin persistir en base de datos
  Y cierra el diálogo modal preservando intacto el estado previo de la obra hija

@HU-FIJ-224 @integration @reactivacion_automatica
Escenario: Reactivación automática de la obra en validación tras subsanación de la EECC
  Dado que se registró exitosamente la observación técnica para el Itemplan hijo
  Cuando la EECC carga los levantamientos técnicos corregidos en el expediente de diseño ejecutado
  Entonces el sistema reactiva automáticamente el ícono de lápiz en la Bandeja de Validación "/banIMadreVali"
  Y no exige reingresos ni pasos adicionales en la bandeja de observaciones
```

---

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Antecesora** | Prerrequisito | `HU-FIJ-223` (Inspección de Hijos y Habilitación Condicional de Edición) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)) |
| **Módulo Conectado** | Destino | Bandeja de Validación de ItemPlan Madre (`/banIMadreVali`, Permiso DB `299`) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-018`, `RN-FIJ-019` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Validación de Entrada Reactiva:** El formulario no permite el envío bajo ninguna circunstancia si `txtComentario` carece de caracteres visibles imprimibles, emitiendo invariablemente `MSG-FIJ-657`.
2. **Gate 2: Título Dinámico Contextual:** El título del modal se actualiza dinámicamente reflejando el frente accionado (`OBSERVACIÓN DE DISEÑO` u `OBSERVACIÓN DE OPERACIÓN`).
3. **Gate 3: Experiencia de Cierre:** El modal soporta descarte ágil mediante botón `Cancelar`, botón `X` o pulsación de la tecla `Escape`, devolviendo el foco al modal padre.
4. **Gate 4: Circuito Desatendido de Revalidación:** Tras la subsanación de la EECC en el diseño ejecutado, el sistema reactiva el lápiz en validación sin exigir intervenciones manuales del usuario en la bandeja de observaciones.
