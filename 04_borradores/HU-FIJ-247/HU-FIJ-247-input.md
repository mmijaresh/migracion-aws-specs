---
id: "HU-FIJ-247"
title: "Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJARECHAZADOS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-246"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::editarPtr"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-247`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-247` (✅ Entregado)
* **Título de la Historia:** Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Rechazadas (`/bandejaRechazados`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Seleccionar una PTR rechazada en la grilla, acceder a la interfaz de edición, agregar nuevas partidas de Mano de Obra o Materiales, eliminar actividades improcedentes, modificar metrados con recálculo automático de costos baremados, adjuntar obligatoriamente un archivo de sustento técnico y redactar una justificación textual explicativa, (✅ Entregado)
* **Valor / Beneficio (Para):** Reajustar técnicamente el presupuesto de la orden rechazada garantizando el estricto respaldo documental y la justificación técnica formal antes de procesar cualquier incremento presupuestal. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular autorizado para edición de órdenes.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Supervisión y autorización de modificaciones.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo en edición asistida.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:write` (Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** El botón "Editar PTR" y el formulario de modificación exigen `*hasPermission="'fija:po_rechazadas:write'"`. El botón de guardado permanece deshabilitado hasta que se adjunte el archivo y se ingrese el comentario.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `POST /api/v1/fija/planta-interna/ptr/{ptr}/partidas` asegurado con `@PreAuthorize("hasAuthority('fija:po_rechazadas:write')")`. Valida la presencia del archivo multiparte y el texto de justificación (`RN-FIJ-016`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La reconfiguración manual de partidas sobre órdenes rechazadas constituye un procedimiento técnico excepcional que altera los importes contratados. Conforme a `RN-FIJ-016`, no se admite ninguna modificación que carezca de sustento documental o justificación técnica registrada en bitácora.
* **Paso previo en la operación:** El gestor localiza la PTR en la grilla principal (`HU-FIJ-246`) y pulsa `btnEditarPtr`.
* **Paso posterior en la operación:** Al guardar las modificaciones, el sistema invoca la transacción de guardado y dispara la Solicitud de Exceso con validación anti-orfandad (`HU-FIJ-248`).
* **Premisas de Estado:** La PTR debe encontrarse en estado rechazado y pertenecer a un Itemplan activo.
* 🚫 **Fuera de Alcance:** La evaluación del estado final del Itemplan para bloqueo de orfandad y la creación de la Solicitud de Exceso en base de datos (gobernado en `HU-FIJ-248`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`mdl`, `lbl`, `tbl`, `btn`, `txt`, `cbo`, `fup`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlEdicionPtr` | Modal Emergente | Sí | Contenedor principal de la interfaz de edición de la orden. | Modal centrado con backdrop bloqueante. Cabecera con datos de la PTR. | ✅ Entregado |
| `lblPtrSeleccionada` | Etiqueta Informativa | Sí | Muestra el código de la PTR en edición. | Solo lectura. Identificador unívoco de la orden. | ✅ Entregado |
| `lblItemplanAsociado` | Etiqueta Informativa | Sí | Muestra el código del Itemplan vinculado. | Solo lectura. Formato `##-##########`. | ✅ Entregado |
| `tblPartidasPtr` | Grilla DataTable | Sí | Tabla interactiva de partidas de la PTR. | Lista partidas actuales con columnas: Actividad, Tipo, Tarifa, Baremo, Cantidad, Subtotal, Acciones. | ✅ Entregado |
| `btnAgregarPartidaMo` | Botón de Acción | No | Abre selector para incorporar nueva actividad de Mano de Obra. Dispara `onClick`. | Agrega una nueva fila editable a `tblPartidasPtr` con tipo MO. | ✅ Entregado |
| `btnAgregarPartidaMat` | Botón de Acción | No | Abre selector para incorporar nuevo kit de Materiales. Dispara `onClick`. | Agrega una nueva fila editable a `tblPartidasPtr` con tipo MAT. | ✅ Entregado |
| `btnEliminarPartida` | Botón de Ícono | No | Elimina la partida de la orden. Dispara `onClick` en fila. | Remueve la fila seleccionada y recalcula inmediatamente los totales. | ✅ Entregado |
| `txtCantidadPartida` | Cuadro de Texto Numérico | Sí | Define el metrado o cantidad de la partida. Dispara `onInput`. | Validación reactiva: numérico mayor a cero. Recalcula subtotal y total de la orden. | ✅ Entregado |
| `lblTotalManoObra` | Etiqueta Numérica | Sí | Subtotal acumulado de Mano de Obra recalculado. | Sumatoria reactiva de subtotales MO en formato moneda (`S/ #,##0.00`). | ✅ Entregado |
| `lblTotalMateriales` | Etiqueta Numérica | Sí | Subtotal acumulado de Materiales recalculado. | Sumatoria reactiva de subtotales MAT en formato moneda (`S/ #,##0.00`). | ✅ Entregado |
| `lblTotalGeneralPtr` | Etiqueta Numérica | Sí | Importe total consolidado de la PTR: Total MO + Total MAT. | Resaltado en negrita y tipografía destacada (`RN-FIJ-019`). | ✅ Entregado |
| `fupArchivoSustento` | Cargador de Archivos | **Sí** | Permite adjuntar el sustento técnico de la modificación (`RN-FIJ-016`). Dispara `onChange`. | **Campo estrictamente obligatorio.** Acepta cualquier formato (PDF, XLSX, DOCX, ZIP, imágenes). Tamaño máx: 20MB. | ✅ Entregado |
| `txtComentarioJustificacion` | Área de Texto | **Sí** | Redacción del motivo explicativo de la edición (`RN-FIJ-016`). Dispara `onInput`. | **Campo estrictamente obligatorio.** Longitud mínima: 10 caracteres, máxima: 500. Alerta si está vacío. | ✅ Entregado |
| `btnGuardarModificacionesPtr` | Botón de Acción | Sí | Confirma los cambios y dispara la persistencia con exceso. Dispara `onClick`. | Habilitado solo si el formulario es válido, hay archivo adjunto y comentario completo. | ✅ Entregado |
| `btnCancelarEdicionPtr` | Botón de Acción | Sí | Descarta los cambios y cierra el modal sin persistir. Dispara `onClick`. | Cierra `mdlEdicionPtr` restaurando los valores originales de la orden. | ✅ Entregado |
| `spnGuardandoPtr` | Spinner de Progreso | No | Indicador de espera durante la persistencia multipart. | Se muestra activo mientras se transmite el archivo y la trama de partidas. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Edición exclusiva para perfiles técnicos autorizados de Redes TDP (Permiso DB 103). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La justificación textual y el archivo adjunto se registran inmutablemente en `log_planobra`. | Auditoría / Inmutable |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La orden debe pertenecer a un Itemplan activo de Red Fija. | Integridad de Datos |
| `RN-FIJ-015` | Segmentación PIN | Las partidas intervenidas pertenecen al catálogo de Planta Interna (`idTipoPlanta = 2`). | Dominio Técnico |
| `RN-FIJ-016` | Obligatoriedad de Sustento en Modificaciones | Ninguna reconfiguración de partidas puede guardarse sin archivo adjunto y comentario obligatorio. | Validación Bloqueante |
| `RN-FIJ-019` | Formulación de Totales | El importe total de la orden debe cumplir estrictamente: $	ext{TOTAL} = 	ext{Total MO} + 	ext{Total MAT}$. | Consistencia Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-734`: `"Debe adjuntar obligatoriamente el archivo de sustento técnico y redactar un comentario justificativo."` (Intento de enviar formulario incompleto).
  * `MSG-FIJ-704`: `"Debe completar todos los campos obligatorios del formulario"` (Metrados en blanco o partidas inválidas).
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Falta de permisos).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`tblPartidasPtr` y Controles de Edición (`btnAgregarPartidaMo`, `btnAgregarPartidaMat`, `btnEliminarPartida`):**
  * *Función Operativa:* Permitir la reestructuración completa de actividades de Mano de Obra y Materiales de la PTR rechazada.
  * *Evento / Acción Disparadora:* Clic en botones de adición/eliminación y cambios en `txtCantidadPartida`.
  * *Validación y Reglas Asociadas:* Al modificar cantidades o agregar partidas, recalcula de inmediato los subtotales usando la fórmula contractual: $	ext{Subtotal} = 	ext{Precio} 	imes 	ext{Baremo} 	imes 	ext{Cantidad}$.
  * *Feedback Visual al Usuario:* Actualización reactiva instantánea en `lblTotalManoObra`, `lblTotalMateriales` y `lblTotalGeneralPtr`.

* **`fupArchivoSustento` (Cargador Obligatorio de Archivo de Sustento):**
  * *Función Operativa:* Recibir el documento probatorio que avala la modificación de la orden rechazada.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar el archivo en el explorador.
  * *Validación y Reglas Asociadas:* Obligatorio bajo `RN-FIJ-016`. Acepta cualquier extensión; valida tamaño máximo de 20MB.
  * *Feedback Visual al Usuario:* Muestra nombre del archivo cargado con ícono verde de conformidad y botón para reemplazar o descartar.

* **`txtComentarioJustificacion` (Justificación Textual Obligatoria):**
  * *Función Operativa:* Registrar la explicación técnica del gestor para auditorías de control interno.
  * *Evento / Acción Disparadora:* Evento `onInput` en el textarea.
  * *Validación y Reglas Asociadas:* Obligatorio (`RN-FIJ-016`). Mínimo 10 caracteres significativos.
  * *Feedback Visual al Usuario:* Contador de caracteres en tiempo real (ej. `25/500`) y borde preventivo si está por debajo del mínimo.

* **`btnGuardarModificacionesPtr` (Botón de Persistencia):**
  * *Función Operativa:* Enviar la orden reconfigurada al microservicio.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Condicionado a la validez de todo el formulario.
  * *Feedback Visual al Usuario:* Muestra spinner `spnGuardandoPtr` bloqueando la pantalla para evitar envíos múltiples.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Diálogo modal reactivo `MatDialog` ancho (`width: 900px`) con cabecera de metadatos, tabla central de partidas con barra de acciones, sección inferior de carga de sustento y comentarios, y barra de botones de pie.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con `FormArray` para la lista de partidas. Señales computadas (`computed()`) recalculan automáticamente los totales de MO, MAT y Total general.
* **Flujo de Interacción:**
  1. El gestor hace clic en "Editar PTR" en la grilla principal.
  2. Se abre el modal `mdlEdicionPtr` cargando las partidas actuales de la orden.
  3. El gestor agrega una nueva partida de MO, elimina una partida improcedente y ajusta cantidades.
  4. Los totales económicos se actualizan automáticamente en pantalla.
  5. El usuario adjunta el archivo técnico en `fupArchivoSustento` e ingresa la justificación en `txtComentarioJustificacion`.
  6. Se habilita el botón `btnGuardarModificacionesPtr`.
  7. El gestor presiona guardar; la petición se transmite al backend para su procesamiento transaccional con disparo de excesos (`HU-FIJ-248`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-247 @smoke @happy_path
Escenario: Edición conforme de partidas con carga obligatoria de sustento y comentario
  Dado que el gestor TDP abre el modal de edición para la PTR "2026-PIN-0091"
  Cuando agrega una partida de Mano de Obra e ingresa la cantidad "5"
  Y adjunta el archivo técnico "Sustento_Rechazo_PTR0091.pdf" en "fupArchivoSustento"
  E ingresa en "txtComentarioJustificacion" el texto "Ajuste de metrados por replanteo técnico en sala MDF"
  Entonces el sistema habilita el botón "btnGuardarModificacionesPtr"
  Y calcula en tiempo real los subtotales de Mano de Obra, Materiales y el Total general de la orden
  Y al presionar guardar transmite los datos multipart exitosamente al backend.

@HU-FIJ-247 @negative @validation
Escenario: Bloqueo de guardado por omisión de archivo de sustento o comentario vacío
  Dado que el gestor modificó las cantidades de partidas en "mdlEdicionPtr"
  Cuando intenta guardar sin haber adjuntado un archivo en "fupArchivoSustento" o con el comentario vacío
  Entonces el sistema mantiene deshabilitado el botón de guardado
  Y resalta visualmente en rojo los campos obligatorios pendientes mostrando la alerta "MSG-FIJ-734"
  Y no realiza ninguna llamada de mutación al servidor.

@HU-FIJ-247 @alternative @cancel
Escenario: Cancelación de la edición y descarte de cambios
  Dado que el gestor modificó partidas en el formulario de edición
  Cuando presiona el botón "btnCancelarEdicionPtr"
  Entonces el modal se cierra inmediatamente descartando las modificaciones
  Y la PTR conserva sus partidas y montos originales en la grilla principal.
```\n