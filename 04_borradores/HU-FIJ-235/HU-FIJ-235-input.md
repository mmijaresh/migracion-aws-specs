---
id: "HU-FIJ-235"
title: "Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRECON"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/consulta_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-FIJ-234"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/getConsultaItemMadre"
  permission_db_id: 292
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_consulta.php::hijosItemMadre,openModalLogOP,cancelarIPM"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-235`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRECON`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-235` (✅ Entregado)
* **Título de la Historia:** Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Consulta de ItemPlan Madre (`/getConsultaItemMadre`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS` - solo consulta) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Disponer de modales especializados de auditoría e inspección técnica accesibles desde la columna de acciones (Detalle de Itemplan Hijos con acceso a Análisis Económico, Log de Solicitudes OC y Log de Movimientos con trazabilidad de estados y firmas digitales), así como ejecutar la cancelación controlada de un ItemPlan Madre sujeta a doble candado operativo (hijos cancelados y sin OC activa fuera de quiebre), registrando motivo y comentario obligatorio, (✅ Entregado)
* **Valor / Beneficio (Para):** Garantizar la transparencia 360° en la ejecución financiera y técnica de las obras, previniendo cancelaciones indebidas que generen descuadres contables o compromisos contractuales desatendidos ante SAP ERP. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Titular con facultades completas de auditoría, inspección económica y cancelación de obras macro en su jurisdicción.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Auditoría y cancelación zonal.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`) / `DESPLIEGUE_SOPORTE` (ID `106`) / `TI_SOPORTE` (ID `149`): Soporte operativo con acceso total a bitácoras y diagnóstico de cancelaciones.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Consulta de auditoría restringida a sus obras. **Bloqueo SoD:** Prohibición total de cancelación (`RN-FIJ-001`) y carencia de permiso para Análisis Económico (`449`).
* **Permiso Especial de Análisis Económico:**
  * **Permiso DB `449`:** Requiere scope `fija:analisis_economico:read` para habilitar el botón `$` dentro del modal de hijos. Sin este permiso, la acción se bloquea emitiendo `MSG-FIJ-692`.
* **Contrato de Seguridad OAuth2:**
  * **Scope de Cancelación:** `fija:consulta_itemplan_madre:cancel` (Permiso DB Base `292`).
  * **Scope de Análisis Económico:** `fija:analisis_economico:read` (Permiso DB `449`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.
* **Comportamiento en Frontend (Angular 18+):** Los botones de cancelación evalúan la directiva `*hasPermission="'fija:consulta_itemplan_madre:cancel'"`. En EECC se oculta automáticamente. El botón `$` evalúa `*hasPermission="'fija:analisis_economico:read'"`.
* **Comportamiento en Backend (Spring Boot 3):**
  * `POST /api/v1/obras-publicas/itemplan-madre/{id}/cancelar`: Protegido por `@PreAuthorize("hasAuthority('fija:consulta_itemplan_madre:cancel')")`.
  * `GET /api/v1/obras-publicas/itemplan-madre/{id}/analisis-economico`: Protegido por `@PreAuthorize("hasAuthority('fija:analisis_economico:read')")`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una obra pública macro involucra múltiples expedientes hijos y transacciones de OC. La auditoría requiere trazas inmutables de transiciones de estado, firmas digitales y quiebres. La cancelación es un evento crítico que solo puede proceder si la obra macro no compromete fondos activos en SAP y sus frentes constructivos hijos han sido formalmente cancelados (`RN-FIJ-020`).
* **Paso previo en la operación:** Consulta de la obra macro en la grilla principal `/getConsultaItemMadre` (`HU-FIJ-234`).
* **Paso posterior en la operación:** En caso de cancelación exitosa, la obra transiciona a estado `CANCELADO`, se tramita la anulación de OC en SAP si correspondía y la fila en la grilla principal queda restringida a solo 4 botones de auditoría.
* **Premisas de Estado:** La cancelación solo es admisible desde el estado inicial `Registrado`. En estado `CANCELADO` o posteriores (`Diseño`, `Terminado`, `En Certificación`, `Certificado`), el ícono de cancelación permanece inhabilitado u oculto.
* 🚫 **Fuera de Alcance:** La búsqueda principal de expedientes (cubierta en `HU-FIJ-234`), la gestión de cotizaciones y facturas contables en `/getGestionObraPublica` (cubierta en `HU-FIJ-236`) y la aprobación de firmas de actas.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`txt`, `btn`, `tbl`, `cbo`, `lbl`, `bdg`, `mdl`, `tab`, `fup`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlDetalleItemplanHijos` | Diálogo Modal | No | Contenedor de la grilla de auditoría de obras hijas. Evento `onClick` en `icnVerHijos`. | Apertura modal con backdrop estático. Carga dataset de obras hijas y bloquea interacción de fondo. | ✅ Entregado |
| `tblDetalleHijos` | Grilla DataTable | Sí | Despliega los hijos en 8 columnas (`ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `ESTADO`, `COSTO MAT`, `COSTO MO`, `ACCIÓN`). | Paginación a 15 filas, fila final de Totales acumulados con sumatoria de montos (`RN-FIJ-015`). | ✅ Entregado |
| `btnAnalisisEconomico` | Botón en Fila | No | Dispara la navegación hacia `/getAnalisisEconomico?itemplan=[codigo]`. Evento `onClick`. | Evalúa permiso `449`. Si no cuenta con él, muestra alerta `MSG-FIJ-692` y bloquea la navegación. | ✅ Entregado |
| `mdlLogSolicitudOc` | Diálogo Modal | No | Contenedor de la auditoría de solicitudes de OC tramitadas ante SAP. Evento `onClick` en `icnVerLogOc`. | Muestra historial de tipos de solicitud (1, 2, 3, 4), estados y bitácora de causales de quiebre o rechazo. | ✅ Entregado |
| `mdlLogMovimientos` | Diálogo Modal con Pestañas | No | Contenedor de auditoría de ciclo de vida y firmas digitales. Evento `onClick` en `icnVerLogMovimientos`. | Dispone de pestañas `tabLogOp` (cambios de estado) y `tabLogFirmas` (circuito de 4 niveles de firmas digitales). | ✅ Entregado |
| `tabLogOp` | Pestaña de Contenido | Sí | Muestra la línea de tiempo de cambios de estado del ItemPlan Madre con usuario y fecha. | Carga cronológica inmutable ordenada por marca temporal descendente. | ✅ Entregado |
| `tabLogFirmas` | Pestaña de Contenido | Sí | Presenta el circuito universal de 4 firmas (Jefe EECC, Supervisor, Jefe TDP, Gerente TDP). | Visualiza estado de visado, usuario firmante, fecha/hora y documento digital asociado. | ✅ Entregado |
| `mdlReportesItemplanHijo` | Diálogo Modal | No | Modal de carga de reportes técnicos Excel para obras hijas (estado TERMINADO). Evento `onClick` en botón celeste. | Permite adjuntar archivos Excel (.xls, .xlsx) con control de tamaño máximo de 40 MB (`RN-FIJ-019`). | ✅ Entregado |
| `fupReporteExcelHijos` | Cargador de Archivos | Sí | Carga archivo Excel de sustento para hijos. Evento `onFileSelect`. | Valida extensiones `.xls`, `.xlsx` y tamaño `<= 40 MB`. Si excede, emite error `MSG-FIJ-699`. | ✅ Entregado |
| `btnDescargarDesglose` | Botón de Descarga | No | Exporta matriz detallada de montos y partidas de los hijos. Evento `onClick` (ícono de rejilla verde). | Genera reporte Excel estructurado con partidas y metrados consolidados. | ✅ Entregado |
| `icnCancelarItemplanMadre` | Ícono de Acción | Sí | Dispara la solicitud de cancelación en la fila de la grilla principal. Evento `onClick`. | Evalúa precondiciones: valida hijos cancelados (`MSG-FIJ-694`) y ausencia de OC activa fuera de quiebre (`MSG-FIJ-693`) antes de abrir modal (`RN-FIJ-020`). | ✅ Entregado |
| `mdlCancelarItemplanMadre` | Diálogo Modal | No | Modal de confirmación y captura de sustento para cancelación de la obra macro. | Despliega selector de motivo y campo de comentarios obligatorios. | ✅ Entregado |
| `cboMotivoCancelacion` | Selector Desplegable | Sí | Despliega catálogo maestro de motivos de cancelación oficial (`MSG-FIJ-695`). Evento `onSelect`. | Carga catálogo institucional de motivos autorizados. Obligatorio para habilitar confirmación. | ✅ Entregado |
| `txtComentarioCancelacion` | Cuadro de Texto Multilínea | Sí | Captura la fundamentación técnica y operativa de la anulación. Evento `onInput`. | Mínimo 10 caracteres alfanuméricos. Obligatorio. | ✅ Entregado |
| `btnConfirmarCancelacion` | Botón de Acción / Submit | Sí | Confirma y persiste la cancelación transaccional en backend y SAP. Evento `onClick`. | Requiere motivo y comentario. Muestra spinner de espera y emite `MSG-FIJ-696`. | ✅ Entregado |
| `btnDescartarCancelacion` | Botón Secundario | No | Cierra el modal de cancelación sin persistir cambios. Evento `onClick`. | Cierra el modal y preserva el estado original de la obra. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Autenticación y Autorización Centralizada | Toda apertura de modales y peticiones transaccionales exige token JWT activo y verificado. | Seguridad |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | La cancelación de una obra macro genera registros inmutables en bitácoras de auditoría de cancelaciones y logs de OP. | Auditoría / Inmutable |
| `RN-FIJ-001` | Control de Acceso RBAC y Segregación SoD | La EECC tiene prohibido cancelar obras madre y no cuenta con acceso a Análisis Económico (Permiso 449). | Gobernanza / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | El historial de solicitudes de OC y cambios de estado se preserva sin sobreescritura física. | Trazabilidad |
| `RN-FIJ-015` | Validación Atómica de Itemplan Hijos en Grilla | Los costos de materiales y mano de obra en el modal de hijos calculan la sumatoria de todas las partidas ejecutadas. | Integridad Financiera |
| `RN-FIJ-019` | Integridad Documental de Archivos en 40 MB | Todo archivo Excel cargado en `fupReporteExcelHijos` debe tener un tamaño inferior o igual a 40 MB. | Control Documental |
| `RN-FIJ-020` | Doble Candado de Cancelación de Obra Madre | No se permite cancelar si: (a) existen hijos con estado != 'Cancelado', o (b) existen solicitudes OC activas en SAP fuera de quiebre. | Control Bloqueante |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:**
  * `MSG-FIJ-696`: `"El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."` (Cancelación confirmada y propagada a SAP).
* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Caducidad del token).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Intento de acceso sin Permiso 449 para Análisis Económico).
  * `MSG-FIJ-693`: `"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."` (Bloqueo por solicitud OC activa fuera de quiebre).
  * `MSG-FIJ-694`: `"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"` (Bloqueo por existir hijos activos).
  * `MSG-FIJ-695`: `"Debe seleccionar un motivo e ingresar un comentario para cancelar el ItemPlan Madre."` (Omisión de campos requeridos en el modal de cancelación).
  * `MSG-FIJ-699`: `"El archivo adjunto excede el límite máximo permitido de 40 MB."` (Carga de archivo Excel superior a 40 MB).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`mdlDetalleItemplanHijos` (Modal de Inspección Jerárquica de Hijos):**
  * *Función Operativa:* Presenta el desglose pormenorizado de las obras hijas vinculadas a la obra madre consultada.
  * *Evento / Acción Disparadora:* Clic en `icnVerHijos` (organigrama) en la grilla principal.
  * *Validación y Reglas Asociadas:* Carga la lista paginada a 15 filas mostrando `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `ESTADO`, `COSTO MAT`, `COSTO MO` y fila de totales sumatoria (`RN-FIJ-015`).
  * *Feedback Visual al Usuario:* Diálogo modal emergente con tabla responsiva y botón de cierre `btnCerrarModalHijos`.

* **`btnAnalisisEconomico` (Acceso a Desglose Económico de Obra Hija):**
  * *Función Operativa:* Permite auditar el desglose de estaciones técnicas, POs asociadas y partidas económicas en `/getAnalisisEconomico`.
  * *Evento / Acción Disparadora:* Clic en el botón con ícono de moneda (`$`) en la fila de una obra hija.
  * *Validación y Reglas Asociadas:* Evalúa la presencia del claim de permiso `449`. Si no lo posee, emite toast `MSG-FIJ-692`.
  * *Feedback Visual al Usuario:* Redirección fluida a la vista de análisis económico pasando como query param el código de la obra hija.

* **`mdlCancelarItemplanMadre` (Modal de Cancelación con Doble Candado):**
  * *Función Operativa:* Captura el sustento de anulación de la obra madre previa validación de integridad presupuestal y de hijos.
  * *Evento / Acción Disparadora:* Clic en `icnCancelarItemplanMadre` (ícono de tacho rojo).
  * *Validación y Reglas Asociadas:* Previo a desplegar el modal, el frontend/backend evalúa `RN-FIJ-020`: si existen hijos no cancelados aborta con `MSG-FIJ-694`; si existen solicitudes OC en trámite aborta con `MSG-FIJ-693`. Dentro del modal, valida obligatoriedad de `cboMotivoCancelacion` y `txtComentarioCancelacion` (`MSG-FIJ-695`).
  * *Feedback Visual al Usuario:* Modal con alerta visual destacada en rojo; spinner en `btnConfirmarCancelacion` durante la persistencia.

* **`mdlLogMovimientos` (Modal de Auditoría con Doble Pestaña):**
  * *Función Operativa:* Proveer auditoría integral del historial de estados de la obra y del circuito de firmas de certificación.
  * *Evento / Acción Disparadora:* Clic en `icnVerLogMovimientos`.
  * *Validación y Reglas Asociadas:* Despliega pestañas `tabLogOp` (historial cronológico de transiciones) y `tabLogFirmas` (matriz de 4 niveles: Jefe EECC -> Supervisor -> Jefe TDP -> Gerente TDP).
  * *Feedback Visual al Usuario:* Línea de tiempo visual interactiva con sellos de fecha, usuario y estado de aprobación.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Modales implementados mediante componentes `MatDialog` desacoplados. Cada modal gestiona su ciclo de vida y destruye sus subscripciones al descartarse.
* **Manejo de Estado Reactivo:** Formularios reactivos (`FormBuilder`) con validación de estados y Angular Signals para actualizar reactivamente la fila de la grilla en la vista padre sin recargar toda la página.
* **Flujo de Interacción:**
  1. El usuario visualiza una obra en la grilla y presiona el ícono correspondiente de auditoría o cancelación.
  2. Si presiona cancelar, el sistema ejecuta la verificación preventiva en segundo plano; si detecta quiebres o hijos activos, muestra inmediatamente el toast bloqueante.
  3. Si la obra es elegible para cancelación, se abre `mdlCancelarItemplanMadre`, el usuario selecciona el motivo del catálogo, digita la justificación y confirma.
  4. La obra es actualizada en base de datos, se envía la anulación a SAP si correspondía, se cierra el modal, se muestra `MSG-FIJ-696` y la fila conmuta a `CANCELADO`, bloqueando acciones futuras.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-235 @smoke @happy_path
Escenario: Cancelación exitosa de ItemPlan Madre con hijos cancelados y sin OC activa
  Dado que el usuario "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" con scope "fija:consulta_itemplan_madre:cancel" visualiza una obra en estado "Registrado"
  Y la totalidad de sus Itemplans hijos asociados se encuentran en estado "Cancelado"
  Y no registra solicitudes de Orden de Compra activas fuera de quiebre
  Cuando hace clic en el ícono de cancelar y se abre el modal "mdlCancelarItemplanMadre"
  Y selecciona el motivo "Desistimiento de Entidad Pública" en "cboMotivoCancelacion"
  Y redacta "Se cancela obra por cambio de traza municipal" en "txtComentarioCancelacion"
  Y confirma presionando "btnConfirmarCancelacion"
  Entonces el sistema actualiza el estado de la obra madre a "CANCELADO"
  Y tramita la anulación de la OC en SAP ERP si existía orden aprobada
  Y muestra la notificación oficial "MSG-FIJ-696": "El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."
  Y la grilla conmuta la fila a estado CANCELADO mostrando ÚNICAMENTE 4 botones de auditoría

@HU-FIJ-235 @negative @business_rule
Escenario: Bloqueo de cancelación por presencia de Itemplan hijos activos
  Dado que el usuario intenta cancelar un ItemPlan Madre en estado "Registrado"
  Y la obra madre registra al menos un Itemplan hijo en estado "En Obra" o diferente a "Cancelado"
  Cuando hace clic en el ícono de cancelación
  Entonces el sistema bloquea inmediatamente la apertura del modal de cancelación
  Y despliega la alerta bloqueante "MSG-FIJ-694": "No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"
  Y mantiene la obra madre en su estado operativo actual

@HU-FIJ-235 @negative @business_rule
Escenario: Bloqueo de cancelación por solicitudes de OC pendientes de atención
  Dado que el usuario intenta cancelar un ItemPlan Madre cuyos hijos están cancelados
  Pero registra una solicitud de Orden de Compra activa en estado de trámite fuera de quiebre
  Cuando intenta ejecutar la acción de cancelación
  Entonces el sistema rechaza la operación de forma bloqueante
  Y emite el mensaje oficial "MSG-FIJ-693": "No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."
  Y no modifica los registros en base de datos

@HU-FIJ-235 @alternative @inspection
Escenario: Inspección de Itemplans Hijos y acceso a Análisis Económico
  Dado que el usuario presiona el ícono "icnVerHijos" en una obra consultada
  Cuando se despliega el modal "mdlDetalleItemplanHijos"
  Entonces el sistema renderiza la grilla de obras hijas con costos de materiales, mano de obra y fila de totales acumulados
  Y si el usuario posee el permiso "449" y hace clic en el botón con ícono "$", navega exitosamente a la vista "/getAnalisisEconomico"
  Y si carece de dicho permiso, el sistema bloquea la acción emitiendo "MSG-FIJ-692"
```
