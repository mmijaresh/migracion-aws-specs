---
id: "HU-FIJ-227"
title: "Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-225"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/getEditItemplanMadre"
  permission_db_id: 285
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_registro.php::updateConPrioridad"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-227`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-227` (✅ Entregado)
* **Título de la Historia:** Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Modales de Gestión de Fila: Edición de Carta (`#modalEditarCartaMadre`) e Inspección de Obras Hijas (`#modalItemplanHijos`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer de las acciones en fila de la grilla principal `/banIMadre` para: (1) abrir el modal interactivo de edición con el campo fecha de recepción bloqueado (solo lectura), modificar los metadatos de cliente, carta, nombre, CUI, monto, prioridad y reemplazar opcionalmente el archivo PDF oficial (máximo 40 MB); y (2) abrir el modal de organigrama jerárquico para auditar los Itemplan Hijos generados para la emisión y pago de POs de Mano de Obra (MO) y Materiales (excluyendo diseño), totalizando los costos acumulados por tramo y accediendo al análisis económico, (✅ Entregado)
* **Valor / Beneficio (Para):** Mantener actualizada la trazabilidad documental y administrativa de la obra pública ante adendas u oficios complementarios, y auditar la ejecución física y económica de los tramos hijos sin desvirtuar el principio de desacoplamiento entre diseño y obra civil. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Titular con atribuciones de edición de expedientes de su jefatura e inspección de hijos.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestión y auditoría técnica zonal.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Supervisión ejecutiva y control presupuestal de Obras Públicas.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Auditoría técnica de tramos de planta externa.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de segundo nivel de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte transversal y regularización de expedientes.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y auditoría transaccional.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las Empresas Colaboradoras (EECC) carecen de acceso a la edición de cartas o a la consola de gestión de obras madre (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido Edición:** `fija:registro_itemplan_madre:edit`
  * **Scope Requerido Inspección de Hijos:** `fija:registro_itemplan_madre:read_children`
  * **Scope Requerido Análisis Económico:** `fija:analisis_economico:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Apertura de los modales condicionada a las directivas estructurales `*hasPermission="'fija:registro_itemplan_madre:edit'"` e `*hasPermission="'fija:registro_itemplan_madre:read_children'"`. Si el usuario carece del permiso, los íconos de lápiz u organigrama se presentan deshabilitados.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `PUT /api/v1/obras-publicas/itemplan-madre/{codigoMadre}` y `GET /api/v1/obras-publicas/itemplan-madre/{codigoMadre}/hijos` resguardados mediante `@PreAuthorize`. Retornan `HTTP 403 Forbidden` ante intentos de acceso no autorizados.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez registrado el Itemplan Madre, pueden surgir actualizaciones contractuales (ampliaciones presupuestales, adendas de plazo, nuevos oficios del Estado o digitalizaciones de cartas rectificadas). Asimismo, a medida que el proyecto avanza, se generan múltiples obras hijas para ejecutar los tramos físicos de zanja, tendido y empalme. Este requerimiento resuelve la mutación de metadatos del expediente madre y la auditoría consolidada de sus hijos (`RN-FIJ-015`, `RN-FIJ-018`).
* **Paso previo en la operación:** El Gestor de Integratel visualiza la grilla de expedientes en `/banIMadre` y presiona el ícono de lápiz (`icnEditarCarta`) o el ícono de organigrama (`icnVerHijos`) en la fila correspondiente (`HU-FIJ-225`).
* **Paso posterior en la operación:**
  * Tras actualizar la carta y metadatos: el sistema confirma con `MSG-FIJ-666`, cierra el modal y recarga reactivamente la grilla en `/banIMadre`.
  * Tras consultar las obras hijas: el Gestor puede pulsar el enlace de análisis económico de un hijo para auditar sus partidas o cerrar el modal para continuar en la bandeja.
* **Premisas de Estado:** El expediente madre debe existir en la base de datos. En el modal de edición, la fecha original de recepción (`FEC. RECEPCION`) permanece bloqueada de forma inalterable para garantizar la auditoría legal del requerimiento.
* 🚫 **Fuera de Alcance:** La liquidación técnica de partidas de obras hijas (gestionada en los módulos de certificación y liquidación), la edición de las coordenadas del mapa (inmutables tras el alta para salvaguardar la cartografía aprobada), y la aprobación contable de la orden de compra.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`mdl`, `frm`, `txt`, `lbl`, `btn`, `cbo`, `fup`, `tbl`, `spn`).

### 3.1 Modal Edición de Carta de Itemplan Madre (`mdlEditarCartaMadre`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlEditarCartaMadre` | Diálogo Modal | Sí | Ventana modal emergente que aloja el formulario de edición de metadatos y reemplazo de PDF. | Despliegue con backdrop bloqueante. Cierre por tecla Escape o botón de descarte. | ✅ Entregado |
| `lblFecRecepcion` | Cuadro de Texto / Label | Sí | Muestra la fecha original de recepción de la solicitud oficial. | **Bloqueado para edición (solo lectura).** Muestra la fecha histórica inalterable (`YYYY-MM-DD`). | ✅ Entregado |
| `txtNombreCliente` | Cuadro de Texto | Sí | Permite modificar el nombre de la entidad solicitante. Evento `onInput`. | Entrada de texto requerida. Sanitización automática de espacios en blanco. | ✅ Entregado |
| `txtNumeroCarta` | Cuadro de Texto | Sí | Permite actualizar el código o número formal del oficio remitido. Evento `onInput`. | Entrada alfanumérica requerida. | ✅ Entregado |
| `txtNombreMadre` | Cuadro de Texto | Sí | Permite ajustar la denominación descriptiva de la obra pública. Evento `onInput`. | Entrada alfanumérica requerida. | ✅ Entregado |
| `txtCui` | Cuadro de Texto | Sí | Permite actualizar el Código Único de Inversión del Estado Peruano. Evento `onInput`. | Entrada alfanumérica requerida (`RN-FIJ-018`). Si se deja vacío emite `MSG-FIJ-665`. | ✅ Entregado |
| `fupActualizarCarta` | Selector de Archivos | No | Control opcional para reemplazar el archivo digital de la carta oficial en PDF. | **Exclusivamente archivos `.pdf` con tamaño máximo de 40 MB** (`RN-FIJ-019`). Si no es PDF o excede 40 MB emite `MSG-FIJ-664`. | ✅ Entregado |
| `txtMonto` | Cuadro de Texto / Numérico | Sí | Permite actualizar el presupuesto referencial base de la obra. Evento `onInput`. | Entrada numérica con máscara de moneda local. Requerido. | ✅ Entregado |
| `cboPrioridad` | Selector Desplegable | Sí | Actualiza la prioridad presupuestal del expediente. Evento `onChange`. | Opciones disponibles: `SI` y `NO`. | ✅ Entregado |
| `btnActualizarCarta` | Botón Primario | Sí | Valida campos requeridos, actualiza el PDF en S3 si fue adjuntado y persiste cambios en BD. | Botón submit. Muestra spinner `spnActualizar` durante la persistencia. | ✅ Entregado |
| `btnCancelarCarta` | Botón Secundario | Sí | Cierra la ventana modal descartando cualquier modificación realizada. Evento `onClick`. | Cierra `mdlEditarCartaMadre` sin persistir datos y restaura el formulario a su estado original. | ✅ Entregado |

### 3.2 Modal Inspección de Jerarquía de Obras Hijas (`mdlItemplanHijos`)

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlItemplanHijos` | Diálogo Modal | Sí | Ventana modal emergente que despliega el desglose de Itemplans Hijos vinculados. | Transición modal con backdrop oscuro. Muestra spinner de carga durante la consulta. | ✅ Entregado |
| `tblItemplanHijos` | Grilla DataTable | Sí | Despliega los Itemplans hijos asociados generados para el pago de POs de MO y Materiales. | Grilla de 7 columnas oficiales con ordenamiento y formateo monetario. | ✅ Entregado |
| `btnAnalisisEconomico` | Botón / Enlace por Fila | Sí | Redirige al módulo de Análisis Económico de la obra hija seleccionada. Evento `onClick`. | Enlace parametrizado hacia `/getAnalisisEconomico?itemplan=[itemplan]`. | ✅ Entregado |
| `lblTotalMateriales` | Etiqueta de Texto | Sí | Muestra el costo total acumulado de materiales de todas las obras hijas vinculadas. | Cálculo reactivo de la sumatoria de la columna `Costo Materiales`, formateado en `S/`. | ✅ Entregado |
| `lblTotalManoObra` | Etiqueta de Texto | Sí | Muestra el costo total acumulado de mano de obra de todas las obras hijas vinculadas. | Cálculo reactivo de la sumatoria de la columna `Costo Mano de Obra`, formateado en `S/`. | ✅ Entregado |
| `btnCerrarModalHijos` | Botón Secundario | Sí | Cierra la ventana modal de obras hijas y retorna el foco a la bandeja principal. Evento `onClick`. | Cierra `mdlItemplanHijos` sin alterar el estado de la grilla principal. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`. Las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Toda modificación de metadatos o reemplazo de PDF registra en bitácora inmutable usuario (`usu_upd`), fecha (`fecha_upd`) y valores diferenciales (`delta`). | Auditoría / Trazabilidad |
| `RN-FIJ-015` | Inspección Jerárquica de Obras Hijas para Pagos de MO y Materiales | La acción `Ver ItemPlan Hijo` despliega exclusivamente los Itemplans hijos generados para la emisión y pago de POs de Mano de Obra y Materiales, totalizando acumulados independientes. | Jerarquía / Financiero |
| `RN-FIJ-018` | Desacoplamiento de Diseño y Obra en Obra Pública | El Itemplan Madre tramita exclusivamente el expediente de diseño de alta ingeniería (estudio de suelos, expediente técnico, licencias especiales MTC). Los hijos tramitan y liquidan la obra civil física. | Arquitectura de Negocio |
| `RN-FIJ-019` | Integridad y Restricciones de Cartas PDF | La actualización de carta exige que el archivo binario sea estrictamente formato `.pdf` con un tamaño máximo de 40 MB (`MSG-FIJ-664`), almacenado en S3. | Integridad Documental |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito Transaccional:**  
  * `MSG-FIJ-666`: `"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."`  
    *(Disparador: Confirmación exitosa de la mutación de metadatos y/o reemplazo de carta PDF en base de datos y S3).*
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-FIJ-664`: `"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."`  
    *(Disparador: Intento de subir un archivo con extensión distinta a `.pdf` o con tamaño superior a 40 MB al actualizar la carta).*
  * `MSG-FIJ-665`: `"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."`  
    *(Disparador: Intento de guardar la edición dejando el campo `txtCui` vacío).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlEditarCartaMadre` (Modal de Edición de Metadatos y Carta):**
  * *Función Operativa:* Proporciona la interfaz interactiva para rectificar datos de la obra pública y reemplazar el PDF de la carta original ante adendas o subsanaciones documentales.
  * *Evento / Acción Disparadora:* Clic en el ícono de lápiz `icnEditarCarta` en cualquier fila de la bandeja principal.
  * *Validación y Reglas Asociadas:* Carga asíncrona de datos del expediente. El control `lblFecRecepcion` se renderiza inmutablemente en modo solo lectura (`disabled / readonly`). El campo `txtCui` es obligatorio (`MSG-FIJ-665`).
  * *Feedback Visual al Usuario:* Diálogo modal centrado con animación suave y formulario prellenado con la información vigente.

* **`fupActualizarCarta` (Control de Carga de Carta PDF de Reemplazo):**
  * *Función Operativa:* Permite adjuntar una nueva versión del archivo PDF oficial de la carta si la entidad pública remitió una adenda u oficio complementario.
  * *Evento / Acción Disparadora:* Evento `onFileSelected(event)`.
  * *Validación y Reglas Asociadas:* Opcional. Si el usuario selecciona un archivo, se valida formato `.pdf` y tamaño `<= 40 MB` (`RN-FIJ-019`). Si incumple, emite la alerta `MSG-FIJ-664` y descarta el archivo.
  * *Feedback Visual al Usuario:* Muestra nombre del nuevo archivo adjunto con indicador visual de reemplazo pendiente de confirmación.

* **`btnActualizarCarta` (Botón Primario de Guardado de Edición):**
  * *Función Operativa:* Despacha la solicitud `PUT` multipart hacia el microservicio para actualizar los metadatos y reemplazar el binario en S3 si aplica.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Si el guardado es exitoso, emite notificación toast `MSG-FIJ-666`, cierra el modal y refresca reactivamente la grilla principal `/banIMadre`.
  * *Feedback Visual al Usuario:* Botón con estado loading, spinner de carga `spnActualizar` y toast flotante en color verde de confirmación.

* **`mdlItemplanHijos` (Modal de Inspección Jerárquica de Obras Hijas):**
  * *Función Operativa:* Presenta al Gestor el desglose de tramos físicos asociados a la obra macro para supervisar el costo de Mano de Obra y Materiales asignados a la contrata (`RN-FIJ-015`, `RN-FIJ-018`).
  * *Evento / Acción Disparadora:* Clic en el ícono de organigrama `icnVerHijos` (`Ver ItemPlan Hijo`) en la bandeja principal.
  * *Validación y Reglas Asociadas:* Consulta en base de datos las obras hijas (`planobra`) asociadas al código de Itemplan Madre seleccionado.
  * *Feedback Visual al Usuario:* Modal interactivo de ancho extendido conteniendo la tabla `tblItemplanHijos`.

* **`tblItemplanHijos` (Grilla DataTable de Obras Hijas de 7 Columnas):**
  * *Función Operativa:* Despliega en 7 columnas oficiales los tramos de obra civil física:
    1. **Itemplan Hijo:** Código canónico de la obra individual (ej: `26-3510900001`).
    2. **Proyecto:** Proyecto asignado (fijo en `OBRAS PUBLICAS`).
    3. **Subproyecto:** Subproyecto del tramo físico.
    4. **EECC:** Contrata asignada para la ejecución de campo.
    5. **Estado de Plan:** Estado operativo del tramo (ej: `En Obra`, `Terminado`).
    6. **Costo Materiales (S/):** Importe monetario acumulado de partidas de materiales.
    7. **Costo Mano de Obra (S/):** Importe monetario acumulado de partidas de mano de obra civil.
  * *Evento / Acción Disparadora:* Ordenamiento por cabecera y clic en enlace de análisis económico.
  * *Totalizadores en Pie de Grilla:* Secciones destacadas en el footer de la tabla: `lblTotalMateriales` y `lblTotalManoObra` con el cálculo de sumatoria consolidada.

* **`btnAnalisisEconomico` (Acción de Enlace por Fila de Hijo):**
  * *Función Operativa:* Abre una nueva pestaña o redirige a la vista `/getAnalisisEconomico?itemplan=[itemplan]` para revisar el desglose pormenorizado de partidas y baremos de la obra hija seleccionada.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Feedback Visual al Usuario:* Ícono interactivo de moneda (`$`) con tooltip *"Ver desglose económico de partidas"*.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Dos componentes modales desacoplados gestionados mediante `MatDialog` de Angular Material:
  * `ItemplanMadreEditDialogComponent`: Formulario reactivo vertical con campos agrupados y sección de carga de archivo.
  * `ItemplanHijosDialogComponent`: Consola de inspección tabular con pie de totales financieros y enlaces de navegación económica.
* **Manejo de Estado Reactivo:** Uso de **Angular Signals**:
  * `selectedMadreSignal`: Mantiene el expediente seleccionado desde la bandeja principal.
  * `hijosListSignal`: Signal reactiva que contiene el listado de obras hijas y computa automáticamente los totales acumulados mediante funciones computadas (`computed()`).
  * `savingEditSignal`: Control reactivo del estado de envío para deshabilitar controles durante la mutación.
* **Flujo de Interacción:**
  1. Desde `/banIMadre`, el Gestor pulsa el ícono de lápiz en la fila deseada.
  2. Se abre `mdlEditarCartaMadre` con los datos cargados. El Gestor constata que `lblFecRecepcion` no puede ser modificada.
  3. Modifica el CUI, nombre o monto, o adjunta un nuevo PDF si corresponde, y pulsa `btnActualizarCarta`.
  4. El sistema guarda los cambios, despliega el toast `MSG-FIJ-666` y refresca la fila en la bandeja.
  5. Si el Gestor pulsa el ícono de organigrama `icnVerHijos`, se abre `mdlItemplanHijos` mostrando el detalle de las obras hijas y sus totalizadores de materiales y mano de obra.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-227 @smoke @happy_path @edit
Escenario: Edición exitosa de metadatos de Itemplan Madre con fecha de recepción bloqueada
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" pulsa el ícono de lápiz "icnEditarCarta" en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre el diálogo modal "mdlEditarCartaMadre"
  Entonces el campo "lblFecRecepcion" se muestra bloqueado para edición en modo solo lectura con su fecha histórica inalterable
  Cuando el Gestor modifica el campo "txtNombreMadre" a "AMPLIACION COLECTOR NORTE", actualiza "txtMonto" a "185000.00", selecciona "cboPrioridad" en "SI" y mantiene el CUI válido
  Y presiona el botón "btnActualizarCarta"
  Entonces el microservicio backend persiste los cambios en la base de datos y registra la traza de auditoría con el usuario responsable
  Y despliega la notificación toast oficial "MSG-FIJ-666": "El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."
  Y cierra el diálogo modal refrescando los valores en la grilla principal

@HU-FIJ-227 @happy_path @replace_pdf
Escenario: Reemplazo exitoso del archivo PDF de carta oficial en modal de edición
  Dado que el Gestor se encuentra en el modal "mdlEditarCartaMadre"
  Cuando selecciona un nuevo archivo PDF válido de 18 MB en "fupActualizarCarta"
  Y presiona el botón "btnActualizarCarta"
  Entonces el sistema valida el tipo MIME y tamaño menor o igual a 40 MB
  Y reemplaza el archivo digital en el almacenamiento de objetos S3
  Y actualiza la referencia documental del expediente en base de datos
  Y emite el mensaje de confirmación oficial "MSG-FIJ-666"

@HU-FIJ-227 @negative @validation_pdf
Escenario: Error al intentar reemplazar la carta con un archivo no válido o mayor a 40 MB
  Dado que el Gestor selecciona un archivo con extensión ".xlsx" o un archivo PDF de 48 MB en "fupActualizarCarta"
  Cuando el control evalúa el archivo adjunto
  Entonces bloquea la selección y limpia el control
  Y despliega el mensaje de error oficial "MSG-FIJ-664": "El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."

@HU-FIJ-227 @negative @validation_cui
Escenario: Bloqueo de actualización por dejar el campo CUI vacío
  Dado que el Gestor borra el contenido del campo "txtCui" dejándolo en blanco
  Cuando presiona el botón "btnActualizarCarta"
  Entonces el sistema bloquea el envío transaccional
  Y despliega la notificación bloqueante oficial "MSG-FIJ-665": "El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."

@HU-FIJ-227 @alternative @cancel_edit
Escenario: Cancelación de la edición y descarte de cambios
  Dado que el Gestor realizó modificaciones sobre los campos del modal de edición
  Cuando presiona el botón "btnCancelarCarta" o la tecla Escape
  Entonces el diálogo modal se cierra de inmediato
  Y ningún cambio es persistido en base de datos ni en almacenamiento S3
  Y la fila en la grilla principal conserva sus valores previos intactos

@HU-FIJ-227 @happy_path @view_children
Escenario: Inspección jerárquica exitosa de Itemplans Hijos para pago de POs de MO y Materiales
  Dado que el Gestor pulsa el ícono de organigrama "icnVerHijos" ("Ver ItemPlan Hijo") en una fila de la bandeja "/banIMadre"
  Cuando el sistema abre la ventana modal "mdlItemplanHijos"
  Entonces consulta en backend y despliega la grilla de 7 columnas oficiales listando los tramos hijos vinculados
  Y cada fila muestra su código de Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado de Plan, Costo Materiales y Costo Mano de Obra
  Y el pie de tabla calcula reactivamente la sumatoria total en "lblTotalMateriales" y "lblTotalManoObra"
  Y cada fila dispone del enlace "btnAnalisisEconomico" para navegar al desglose pormenorizado en "/getAnalisisEconomico?itemplan=[itemplan]"

@HU-FIJ-227 @security @forbidden
Escenario: Bloqueo de mutación a usuarios sin atribuciones de edición
  Dado que un usuario sin el scope "fija:registro_itemplan_madre:edit" intenta enviar una petición PUT de actualización
  Cuando el microservicio backend intercepta la solicitud
  Entonces deniega la transacción retornando el código HTTP 403 Forbidden
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:registro_itemplan_madre:edit`, etc.) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-664`, `MSG-FIJ-665`, `MSG-FIJ-666`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`mdl`, `frm`, `txt`, `lbl`, `btn`, `cbo`, `fup`, `tbl`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path @edit`, `@replace_pdf`, `@validation_pdf`, `@validation_cui`, `@cancel_edit`, `@view_children` y `@forbidden`.
