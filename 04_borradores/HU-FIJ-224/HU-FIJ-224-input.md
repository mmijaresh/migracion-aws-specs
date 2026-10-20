---
id: "HU-FIJ-224"
title: "Registro de Sustento Técnico y Circuito de Notificación para Subsanación"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADREOBS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-223"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/itObs"
  permission_db_id: 300
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_observacion.php::validarItemplan"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-224`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-224` (✅ Entregado)
* **Título de la Historia:** Registro de Sustento Técnico y Circuito de Notificación para Subsanación (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modales de Observación Técnica (Diseño y Operación) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfil oficial `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, ID `130`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Registrar obligatoriamente el sustento técnico y justificación de no conformidad en los modales de observación de Diseño u Operación de una obra hija, persistir la observación en bitácora inmutable y formalizar la notificación correctiva hacia la Empresa Colaboradora, (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la trazabilidad contractual de las causas de rechazo y habilitar la reactivación automática de la obra en la Bandeja de Validación (`/banIMadreVali`) una vez que la EECC cargue los levantamientos técnicos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor TDP titular facultado para formalizar y redactar sustentos técnicos de no conformidad.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Receptor de la observación técnica para la ejecución de la subsanación.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte nacional para asistencia en trazabilidad.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte TI y trazabilidad de eventos.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:observacion_itemplan_madre:write` (✅ Entregado)
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"` (✅ Entregado)
* **Comportamiento en Frontend (Angular 18+):** El botón `btnAceptar` dentro de los modales de observación valida el scope `fija:observacion_itemplan_madre:write` antes de emitir la mutación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/obras-publicas/itemplan-hijo/{idHijo}/observacion` protegido mediante `@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:write')")`. Si el token carece del permiso, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La emisión de un rechazo técnico en proyectos de Obra Pública exige sustento pericial documentado para que la contrata corrija planos, cálculos de metrados o estudios de interferencia. Este requerimiento formaliza el registro inmutable de la observación y establece el enlace de reactivación automática hacia la fase de reevaluación (`RN-FIJ-018`, `RN-FIJ-019`).
* **Paso previo en la operación:** El operador hace clic en el lápiz interactivo de Diseño (`icnEditarDiseno`) o de Operación (`icnEditarOperacion`) en el modal de hijos de `HU-FIJ-223`.
* **Paso posterior en la operación:** La EECC recibe la notificación técnica, corrige el expediente de diseño ejecutado y carga las correcciones, lo que reactiva automáticamente el ícono de lápiz en la Bandeja de Validación (`/banIMadreVali`) para la reevaluación del Gestor TDP (`RN-FIJ-019`).
* **Premisas de Estado:** El Itemplan hijo se encuentra en estado `Diseño Ejecutado` con dictamen de rechazo activo en el frente correspondiente.
* 🚫 **Fuera de Alcance:** Reevaluación final o aprobación definitiva de la obra (se gestiona exclusivamente desde `/banIMadreVali`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlObservacionFrente` | Diálogo Modal Emergente | Sí | Contenedor del formulario de sustento técnico. | Título dinámico: `OBSERVACIÓN DE DISEÑO` u `OBSERVACIÓN DE OPERACIÓN` según el frente accionado. Backdrop bloqueante. | ✅ Entregado |
| `lblItemplanHijoObs` | Etiqueta de Solo Lectura | Sí | Identifica el código del Itemplan hijo en observación. | Formato monoespaciado: `Itemplan: [AA-XXXXXXXXXX]`. | ✅ Entregado |
| `lblFrenteEvaluado` | Etiqueta de Solo Lectura | Sí | Indica el frente técnico evaluado. | Texto resaltado: `Frente: DISEÑO` o `Frente: OPERACIÓN`. | ✅ Entregado |
| `txtComentario` | Área de Texto Multilínea | Sí | Captura el sustento técnico de no conformidad del Gestor TDP. Evento `onInput`. | **Regla RN-FIJ-018:** Obligatorio. Si está vacío o contiene solo espacios en blanco, bloquea el guardado emitiendo `MSG-FIJ-657`. Límite máximo: 2000 caracteres con contador en caliente. | ✅ Entregado |
| `btnAceptar` | Botón Primario de Envío | Sí | Valida y persiste la observación técnica en backend. Evento `onClick`. | Dispara validación reactiva de `txtComentario`. Muestra spinner durante la transacción. | ✅ Entregado |
| `btnCancelar` | Botón Secundario de Descarte | Sí | Cierra el diálogo modal sin guardar cambios. Evento `onClick`. | Descarta el contenido ingresado y retorna el foco a `mdlItemplanHijosObs`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Exclusivo para usuarios autenticados con perfiles autorizados (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_CONTRATAS`, etc.). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro y vigente en la petición POST de observación. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo | Permiso DB 300 para mutación y registro de observaciones. | Seguridad / Autorización |
| `RN-FIJ-002` | Trazabilidad y Auditoría de Estados | Toda observación debe persistir inmutablemente: fecha y hora oficial, usuario del Gestor TDP, frente evaluado y el texto completo del sustento en `log_itemplan_observacion`. | Auditoría / Persistencia |
| `RN-FIJ-018` | Obligatoriedad del Sustento Técnico | Prohibido registrar una observación con el campo de comentario vacío (`txtComentario.trim().length > 0`). | Validación de Entrada / Bloqueante |
| `RN-FIJ-019` | Reactivación Automática en Validación tras Subsanación | Tras la carga de subsanaciones por la EECC en el diseño ejecutado, el sistema no exige reingresos en `banIMadreObs`; automáticamente reactiva el lápiz en `banIMadreVali` para reevaluación. | Automatización Operativa / Transición |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Validación de Campo Obligatorio:**  
  * `MSG-FIJ-657`: `"Ingrese comentario"`
* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-684`: `"Se validó correctamente"`
* **Mensaje Informativo de Notificación a EECC:**  
  * `MSG-FIJ-689`: `"Observación técnica registrada. Notificación generada para subsanación por parte de la EECC"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlObservacionFrente` (Modal Emergente de Sustento):**
  * *Función Operativa:* Capturar de forma estructurada el dictamen técnico de rechazo para el frente de Diseño o de Operación.
  * *Evento / Acción Disparadora:* Se abre al hacer clic en `icnEditarDiseno` o `icnEditarOperacion` en el modal de hijos (`HU-FIJ-223`).
  * *Validación y Reglas Asociadas:* Despliega dinámicamente el título correspondiente (`OBSERVACIÓN DE DISEÑO` u `OBSERVACIÓN DE OPERACIÓN`).
  * *Feedback Visual al Usuario:* Diálogo modal limpio con foco automático en el cuadro de texto `txtComentario`.

* **`txtComentario` (Área de Texto de Justificación Técnica):**
  * *Función Operativa:* Registro detallado de las observaciones técnicas (discrepancias en topografía, metrados de fibra óptica, interferencias no resueltas o planos As-Built incompletos) que la contrata debe subsanar.
  * *Evento / Acción Disparadora:* Evento `onInput` / `onChange`.
  * *Validación y Reglas Asociadas:* Invariante `RN-FIJ-018`: Validación reactiva `Validators.required` y `Validators.maxLength(2000)`. Si el usuario pulsa `btnAceptar` sin haber ingresado texto, el campo se bordea en rojo y emite la alerta `MSG-FIJ-657`.
  * *Feedback Visual al Usuario:* Contador reactivo de caracteres restantes en el pie del control (`X / 2000 caracteres`).

* **`btnAceptar` (Botón Transaccional de Confirmación):**
  * *Función Operativa:* Envía el payload con el sustento técnico hacia el servicio backend para persistir la observación y disparar el circuito de notificación.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Inicia transacción en backend. Inserta registro en la bitácora de auditoría (`RN-FIJ-002`) y dispara evento asíncrono de notificación técnica a la EECC (`RN-FIJ-019`).
  * *Feedback Visual al Usuario:* Spinner de espera en el botón durante la petición; al completarse exitosamente, despliega toast de confirmación `MSG-FIJ-684`: *"Se validó correctamente"*, cierra el modal y refresca el estado del tramo.

* **`btnCancelar` (Botón de Descarte):**
  * *Función Operativa:* Permite al operador desistir de la redacción sin persistir información.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* No altera el estado de la base de datos ni emite notificaciones.
  * *Feedback Visual al Usuario:* Cierre inmediato del modal con animación de descarte.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Subcomponente modal secundario superpuesto a `mdlItemplanHijosObs`. Contenedor `mat-card` con campo de texto `matInput` con directiva `cdkTextareaAutosize` para ajuste dinámico de altura.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con control `comentarioCtrl`. Estado de envío manejado mediante señal booleana `isSubmittingSignal`.
* **Flujo de Interacción:** El Gestor TDP redacta el sustento de rechazo, verifica el contador de caracteres, presiona "Aceptar", recibe el feedback de confirmación `MSG-FIJ-684` y el sistema deja la obra lista para la notificación a la contrata.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de observación técnica para frente de Diseño
  Dado que el Gestor de Integratel con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" abre el modal "mdlObservacionFrente" para el frente "DISEÑO"
  Y el modal muestra el título "OBSERVACIÓN DE DISEÑO" y el código del Itemplan hijo correspondiente
  Cuando ingresa en "txtComentario" el sustento: "Plano de interferencia vial presenta discrepancia en sector 3"
  Y presiona el botón "btnAceptar"
  Entonces el sistema valida la presencia de texto y persiste el registro en bitácora de auditoría
  Y muestra la notificación de éxito "MSG-FIJ-684": "Se validó correctamente"
  Y emite la notificación a la EECC informando de la observación técnica
  Y cierra el modal retornando al listado de hijos

@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de observación técnica para frente de Operación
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

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Cero tags HTML (`<br>`, `<div>`, `<span>`) y cero bloques de fórmulas LaTeX `$$`.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_CONTRATAS`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:observacion_itemplan_madre:write`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-657`, `MSG-FIJ-684`, `MSG-FIJ-689`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `mdl`, `frm`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@cancel` e `@integration`.
