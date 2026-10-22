---
id: HU-FIJ-235
title: "Especificación Funcional: Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-019
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Funcional: HU-FIJ-235 — Auditoría Integral, Trazabilidad de Quiebres y Cancelación Controlada de ItemPlan Madre

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`) y Contratista EECC (`TERRITORIO_INGENIERIA_CONTRATAS` en modalidad solo lectura).
* **Quiero:** Disponer de modales especializados de auditoría e inspección técnica accesibles desde la columna de acciones de la bandeja `/getConsultaItemMadre` (Detalle de Itemplan Hijos con sumatoria de costos y acceso al Análisis Económico, Log de Solicitudes OC con detalle de quiebres, y Log de Movimientos con trazabilidad de transiciones y las 4 firmas digitales de certificación), así como ejecutar la cancelación controlada de un ItemPlan Madre sujeta a un doble candado operativo (100% de hijos cancelados y sin órdenes de compra activas fuera de quiebre), registrando obligatoriamente motivo y comentario de sustento.
* **Para:** Garantizar la transparencia 360° en la ejecución financiera y técnica de las obras macro, previniendo cancelaciones indebidas que generen descuadres contables o compromisos contractuales desatendidos ante SAP ERP.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el ciclo de vida de los proyectos macro de Obras Públicas, la consulta de expedientes requiere herramientas de auditoría profunda que permitan inspeccionar las obras hijas vinculadas, auditar la evolución de las órdenes de compra e inspeccionar las bitácoras de transiciones de estado y firmas digitales de certificación. Asimismo, la cancelación de una obra macro representa un hito crítico que no puede realizarse de manera indiscriminada, debiendo certificar que no existan obras hijas en ejecución ni compromisos financieros vigentes en trámite.

### 2.1 Matriz de Componentes de Interfaz

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `mdlDetalleItemplanHijos` | Diálogo Modal | No | Contenedor de la grilla de auditoría de obras hijas. Evento `onClick` en `icnVerHijos`. | Apertura modal con backdrop estático. Carga dataset de obras hijas y bloquea interacción de fondo. |
| `tblDetalleHijos` | Grilla DataTable | Sí | Despliega los hijos en 8 columnas (`ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `ESTADO`, `COSTO MAT`, `COSTO MO`, `ACCIÓN`). | Paginación a 15 filas, fila final de Totales acumulados con sumatoria de montos (`RN-FIJ-015`). |
| `btnAnalisisEconomico` | Botón en Fila | No | Dispara la navegación hacia `/getAnalisisEconomico?itemplan=[codigo]`. Evento `onClick` en ícono `$`. | Evalúa permiso de Análisis Económico (449). Si no cuenta con él, muestra alerta `MSG-FIJ-692` y bloquea la navegación. |
| `mdlLogSolicitudOc` | Diálogo Modal | No | Contenedor de la auditoría de solicitudes de OC tramitadas ante SAP. Evento `onClick` en `icnVerLogOc`. | Muestra historial de tipos de solicitud (Creación, Edición, Certificación, Anulación), estados y bitácora de causales de quiebre. |
| `mdlLogMovimientos` | Diálogo Modal con Pestañas | No | Contenedor de auditoría de ciclo de vida y firmas digitales. Evento `onClick` en `icnVerLogMovimientos`. | Dispone de pestañas `tabLogOp` (cambios de estado) y `tabLogFirmas` (circuito de 4 niveles de firmas digitales). |
| `tabLogOp` | Pestaña de Contenido | Sí | Muestra la línea de tiempo de cambios de estado del ItemPlan Madre con usuario y fecha. | Carga cronológica inmutable ordenada por marca temporal descendente. |
| `tabLogFirmas` | Pestaña de Contenido | Sí | Presenta el circuito universal de 4 firmas (Jefe EECC, Supervisor, Jefe TDP, Gerente TDP). | Visualiza estado de visado, usuario firmante, fecha/hora y documento digital asociado. |
| `mdlReportesItemplanHijo` | Diálogo Modal | No | Modal de carga de reportes técnicos Excel para obras hijas (estado TERMINADO / CERTIFICADO). Evento `onClick` en botón celeste. | Permite adjuntar archivos Excel (.xls, .xlsx) con control de tamaño máximo de 40 MB (`RN-FIJ-019`). |
| `fupReporteExcelHijos` | Cargador de Archivos | Sí | Carga archivo Excel de sustento para hijos. Evento `onFileSelect`. | Valida extensiones `.xls`, `.xlsx` y tamaño `<= 40 MB`. Si excede, emite error `MSG-FIJ-699`. |
| `btnDescargarDesglose` | Botón de Descarga | No | Exporta matriz detallada de montos y partidas de los hijos. Evento `onClick` (ícono de rejilla verde). | Genera reporte Excel estructurado con partidas y metrados consolidados. |
| `icnCancelarItemplanMadre` | Ícono de Acción | Sí | Dispara la solicitud de cancelación en la fila de la grilla principal. Evento `onClick`. | Evalúa precondiciones de doble candado: valida hijos cancelados (`MSG-FIJ-694`) y ausencia de OC activa fuera de quiebre (`MSG-FIJ-693`) antes de abrir modal (`RN-FIJ-020`). |
| `mdlCancelarItemplanMadre` | Diálogo Modal | No | Modal de confirmación y captura de sustento para cancelación de la obra macro. | Despliega selector de motivo y campo de comentarios obligatorios. |
| `cboMotivoCancelacion` | Selector Desplegable | Sí | Despliega catálogo maestro de motivos de cancelación oficial (`MSG-FIJ-695`). Evento `onSelect`. | Carga catálogo institucional de motivos autorizados. Obligatorio para habilitar confirmación. |
| `txtComentarioCancelacion` | Cuadro de Texto Multilínea | Sí | Captura la fundamentación técnica y operativa de la anulación. Evento `onInput`. | Mínimo 10 caracteres alfanuméricos. Obligatorio. |
| `btnConfirmarCancelacion` | Botón de Acción / Submit | Sí | Confirma y persiste la cancelación transaccional. Evento `onClick`. | Requiere motivo y comentario. Muestra indicador de espera y emite `MSG-FIJ-696`. |
| `btnDescartarCancelacion` | Botón Secundario | No | Cierra el modal de cancelación sin persistir cambios. Evento `onClick`. | Cierra el modal y preserva el estado original de la obra. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Autenticación y Autorización Centralizada):** Toda interacción con los modales de auditoría y operaciones de cancelación exige sesión activa. La cancelación exige el scope de cancelación de ItemPlan Madre. La navegación a Análisis Económico requiere el permiso correspondiente (Permiso DB 449).
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda cancelación completada genera un registro inmutable en la bitácora de auditoría con identificación del usuario operador, estampa temporal oficial, motivo formal y fundamentación técnica.
* **`RN-FIJ-001` (Control de Acceso RBAC y Segregación SoD):** El rol de Empresa Colaboradora (EECC) tiene restringido el acceso exclusivamente a la visualización de auditoría sobre sus obras asignadas. Por segregación de funciones, tiene estrictamente prohibida la cancelación de obras y carece de acceso a la vista de Análisis Económico.
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Los historiales de transacciones de compra, cambios de estado y firmas digitales constituyen bitácoras de solo lectura, garantizando la inmutabilidad histórica del expediente.
* **`RN-FIJ-015` (Validación Atómica de Itemplan Hijos en Grilla):** En el modal de obras hijas, los importes correspondientes a materiales y mano de obra calculan en tiempo real la sumatoria exacta de las partidas ejecutadas, culminando en una fila de totales generales.
* **`RN-FIJ-019` (Integridad Documental de Archivos en 40 MB):** Todo reporte técnico en formato Excel adjuntado en el modal de reportes de hijos debe contar con un peso máximo de **40 MB**. Si el archivo supera dicho tamaño, el sistema bloquea la carga mediante `MSG-FIJ-699`.
* **`RN-FIJ-020` (Doble Candado de Cancelación de Obra Madre):** La cancelación de un ItemPlan Madre solo es admisible si se cumplen simultáneamente dos condiciones mandatorias:
  1. Que la **totalidad de los ItemPlan hijos asociados** se encuentren en estado `Cancelado` (si existe al menos uno activo, bloquea con `MSG-FIJ-694`).
  2. Que la obra macro **no registre solicitudes de Orden de Compra activas en SAP fuera de quiebre** (si existe alguna en trámite normal o pendiente de atención, bloquea con `MSG-FIJ-693`).

### 3.2 Mensajería Oficial del Sistema
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*
* `MSG-FIJ-693`: *"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."*
* `MSG-FIJ-694`: *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"*
* `MSG-FIJ-695`: *"Debe seleccionar un motivo e ingresar un comentario para cancelar el ItemPlan Madre."*
* `MSG-FIJ-696`: *"El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."*
* `MSG-FIJ-699`: *"El archivo adjunto excede el límite máximo permitido de 40 MB."*

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Decisión Operativa de Cancelación (Doble Candado)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor presiona ícono de Cancelar en fila Registrado"]) --> CheckAuth{"¿Posee permiso de cancelación?"}
    
    CheckAuth -- No --> DenyCancel["🔴 Acceso Denegado: MSG-FIJ-692"]
    DenyCancel --> EndDenied(["🔴 Fin: Operación Bloqueada"])
    
    CheckAuth -- Sí --> PreCheckHijos{"¿Todos los Itemplan Hijos están en estado Cancelado?"}
    
    PreCheckHijos -- No --> BlockHijos["🔴 Abortar: Existen hijos activos (MSG-FIJ-694)"]
    BlockHijos --> KeepState["Mantener obra en estado Registrado"]
    KeepState --> EndAbort(["🔴 Fin: Cancelación Rechazada"])
    
    PreCheckHijos -- Sí --> PreCheckOc{"¿Tiene solicitudes OC activas fuera de quiebre?"}
    
    PreCheckOc -- Sí --> BlockOc["🔴 Abortar: Solicitud OC pendiente en trámite (MSG-FIJ-693)"]
    BlockOc --> KeepState
    
    PreCheckOc -- No --> OpenModal["Abrir modal 'mdlCancelarItemplanMadre'"]
    OpenModal --> UserInputs["Seleccionar motivo y redactar comentario obligatorio"]
    UserInputs --> ValidateInputs{"¿Motivo seleccionado y comentario >= 10 caracteres?"}
    
    ValidateInputs -- No --> RequireFields["🔴 Advertencia: Completar campos obligatorios (MSG-FIJ-695)"]
    RequireFields --> UserInputs
    
    ValidateInputs -- Sí --> ConfirmAction["Presionar botón 'btnConfirmarCancelacion'"]
    ConfirmAction --> ExecuteCancel["Persistir cancelación y tramitar anulación de OC en SAP ERP si existía orden"]
    ExecuteCancel --> NotifySuccess["Emitir notificación de éxito MSG-FIJ-696"]
    NotifySuccess --> RefreshRow["Actualizar fila a CANCELADO restringiendo a 4 botones únicos"]
    RefreshRow --> EndSuccess(["🟢 Fin del Flujo de Cancelación"])
```

### 4.2 Navegación de Modales de Auditoría e Inspección

```mermaid
flowchart TD
    GridAction(["🟢 Usuario en Grilla de Consulta"]) --> SelectIcon{"¿Qué ícono de auditoría presiona?"}
    
    SelectIcon -- "icnVerHijos" --> OpenMdlHijos["Abrir 'mdlDetalleItemplanHijos'"]
    OpenMdlHijos --> ViewHijos["Visualizar 8 columnas y fila de Totales MO/MAT"]
    ViewHijos --> ClickEco{"¿Usuario presiona botón '$' (Análisis Económico)?"}
    ClickEco -- Sí --> CheckEcoPerm{"¿Posee permiso 449?"}
    CheckEcoPerm -- Sí --> NavEco["Navegar a /getAnalisisEconomico"]
    CheckEcoPerm -- No --> DenyEco["🔴 Acceso denegado: MSG-FIJ-692"]
    ClickEco -- No --> CloseHijos["Cerrar modal"]
    
    SelectIcon -- "icnVerLogOc" --> OpenMdlOc["Abrir 'mdlLogSolicitudOc'"]
    OpenMdlOc --> ViewOcHistory["Auditar solicitudes de OC y causales de quiebres"]
    ViewOcHistory --> CloseOc["Cerrar modal"]
    
    SelectIcon -- "icnVerLogMovimientos" --> OpenMdlMov["Abrir 'mdlLogMovimientos'"]
    OpenMdlMov --> TabChoice{"Seleccionar pestaña"}
    TabChoice -- "tabLogOp" --> ViewLogOp["Línea de tiempo de cambios de estado"]
    TabChoice -- "tabLogFirmas" --> ViewLogFirmas["Matriz universal de 4 firmas de certificación"]
    ViewLogOp --> CloseMov["Cerrar modal"]
    ViewLogFirmas --> CloseMov
    
    NavEco --> EndAuditoria(["🟢 Fin de Auditoría"])
    CloseHijos --> EndAuditoria
    CloseOc --> EndAuditoria
    CloseMov --> EndAuditoria
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Modal de Detalle de ItemPlan Hijos (`mdlDetalleItemplanHijos`)
* **Cabecera:** Título *"Detalle de ItemPlan Hijos vinculados al ItemPlan Madre [Código]"*, con badge indicando el número total de obras hijas asociadas y botón de cierre en la esquina superior derecha.
* **Cuerpo:** Grilla tabular de 8 columnas:
  1. `ITEMPLAN`: Código del hijo.
  2. `PROYECTO`: Denominación del proyecto.
  3. `SUBPROYECTO`: Subproyecto específico.
  4. `EECC`: Empresa colaboradora ejecutante.
  5. `ESTADO`: Estado operativo del hijo (ej: `En Obra`, `Terminado`, `Cancelado`).
  6. `COSTO MAT`: Importe total de materiales en moneda `S/`.
  7. `COSTO MO`: Importe total de mano de obra en moneda `S/`.
  8. `ACCIÓN`: Botón circular con ícono de moneda (`$`), gobernado por el permiso de Análisis Económico.
* **Pie de Grilla:** Fila resaltada con el consolidado *"TOTALES"*, mostrando la sumatoria matemática exacta de las columnas `COSTO MAT` y `COSTO MO`.

### 5.2 Modal de Auditoría de Solicitudes de Orden de Compra (`mdlLogSolicitudOc`)
* **Cabecera:** *"Historial de Solicitudes de Orden de Compra ante SAP ERP"*.
* **Cuerpo:** Grilla cronológica con: `N° SOLICITUD`, `TIPO SOLICITUD` (Creación [1], Edición [2], Certificación [3], Anulación [4]), `ESTADO SOLICITUD` (`PENDIENTE`, `ATENDIDA`, `RECHAZADA`, `EN QUIEBRE`), `CÓDIGO SAP`, `FECHA ENVÍO`, `USUARIO REGISTRO` y columna de `DETALLE`.
* **Detalle de Quiebres:** Ícono de inspección visual que despliega un popover informativo detallando la respuesta técnica emitida por el ERP corporativo (ej: falta de saldo presupuestal en elemento PEP, discrepancia de cotización, etc.).

### 5.3 Modal de Trazabilidad de Movimientos y Firmas (`mdlLogMovimientos`)
* **Estructura por Pestañas:**
  1. **Pestaña `tabLogOp` (Historial Operativo):** Línea de tiempo vertical interactiva mostrando cada transición de estado (`Registrado` $\rightarrow$ `Diseño` $\rightarrow$ `Terminado` $\rightarrow$ `En Certificación` $\rightarrow$ `Certificado`), acompañada del nombre del usuario responsable, fecha y hora exacta, y comentarios asociados.
  2. **Pestaña `tabLogFirmas` (Circuito Universal de Certificación):** Cuadrícula con las 4 tarjetas de firmas:
     * *Nivel 1:* Jefe Empresa Colaboradora (EECC).
     * *Nivel 2:* Supervisor de Red Fija (Integratel / TDP).
     * *Nivel 3:* Jefe de Ingeniería (TDP).
     * *Nivel 4:* Gerente de Despliegue (TDP).
     Cada tarjeta presenta el estado del visado (`FIRMADO` en verde, `PENDIENTE` en amarillo, `RECHAZADO` en rojo), fecha/hora y usuario firmante.

### 5.4 Modal de Cancelación Controlada (`mdlCancelarItemplanMadre`)
* **Diseño Visual:** Diálogo modal con barra superior de advertencia en color rojo y título *"Cancelar ItemPlan Madre [Código]"*.
* **Texto de Alerta:** Mensaje destacado indicando que la acción es irreversible y conmutará la obra macro al estado `CANCELADO`.
* **Campos del Formulario:**
  * Selector desplegable `cboMotivoCancelacion`: Catálogo oficial de motivos de anulación (ej: *Desistimiento de la Entidad*, *Inviabilidad Técnica de Campo*, *Duplicidad de Expediente*, *Reestructuración Presupuestal*).
  * Campo de texto multilínea `txtComentarioCancelacion`: Justificación técnica obligatoria con contador dinámico de caracteres (mínimo 10 caracteres).
* **Botones:** Botón secundario `btnDescartarCancelacion` (*"Cancelar / Volver"*) y botón primario de peligro `btnConfirmarCancelacion` (*"Confirmar Cancelación"*), inhabilitado hasta cumplir las validaciones del formulario.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Cancelación Exitosa de Obra Macro
1. El gestor ubica una obra en estado `Registrado` en la grilla y hace clic en el ícono rojo de cancelar.
2. El sistema valida en segundo plano que todos los hijos estén en estado `Cancelado` y que no existan solicitudes de compra en trámite.
3. Al cumplirse ambas premisas, se abre el modal `mdlCancelarItemplanMadre`.
4. El operador selecciona el motivo *Desistimiento de Entidad Pública*, redacta el sustento y pulsa *Confirmar Cancelación*.
5. El sistema procesa la transacción, emite la solicitud de anulación de OC a SAP si existía una orden activa, notifica con `MSG-FIJ-696` y actualiza la fila a estado `CANCELADO`, restringiendo la columna de acciones a únicamente 4 botones.

### Escenario 2: Intento de Cancelación con Obras Hijas Activas
1. El gestor presiona el ícono de cancelación en una obra que tiene dos hijos cancelados y un hijo en estado `En Obra`.
2. El sistema detecta la existencia de obras hijas no canceladas e interrumpe de inmediato la operación.
3. Se despliega la alerta bloqueante `MSG-FIJ-694`: *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"*.
4. El modal de cancelación no se abre y la obra permanece intacta en estado `Registrado`.

### Escenario 3: Intento de Cancelación con Solicitud de Compra Pendiente
1. El gestor presiona cancelar en una obra cuyos hijos están cancelados, pero registra una solicitud de Orden de Compra en estado `PENDIENTE`.
2. El sistema detecta la solicitud activa fuera de quiebre y bloquea la operación.
3. Se despliega el mensaje oficial `MSG-FIJ-693`: *"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."*.

### Escenario 4: Auditoría de Hijos y Acceso a Análisis Económico
1. El operador presiona el ícono de organigrama `icnVerHijos`.
2. Se abre `mdlDetalleItemplanHijos` mostrando el listado de hijos con los costos desglosados y la sumatoria en la fila de totales.
3. El operador cuenta con el permiso de análisis económico y pulsa el botón `$`.
4. El sistema redirige a `/getAnalisisEconomico?itemplan=[codigo]` para inspeccionar estaciones técnicas y partidas.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-235 @smoke @happy_path
Escenario: Cancelación exitosa de ItemPlan Madre con hijos cancelados y sin OC activa
  Dado que el usuario "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" con permiso de cancelación visualiza una obra en estado "Registrado"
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

---

## 8. Evidencias Visuales y Referencias As-Is

* **Controladores Legacy Asociados:**
  * `controllers/cf_itemplan_madre/C_bandeja_consulta.php::hijosItemMadre`: Renderizaba el modal de hijos.
  * `controllers/cf_itemplan_madre/C_bandeja_consulta.php::openModalLogOP`: Desplegaba la bitácora de transiciones.
  * `controllers/cf_itemplan_madre/C_bandeja_consulta.php::openModalLogOcObraPub`: Mostraba las órdenes de compra.
  * `controllers/cf_itemplan_madre/C_bandeja_consulta.php::cancelarIPM`: Ejecutaba la cancelación sin control estricto de dobles candados ni trazabilidad completa.
* **Mejora To-Be Implementada:**
  * Desacoplamiento modular en componentes `MatDialog` reactivos e independientes.
  * Verificación preventiva de doble candado (`RN-FIJ-020`) que resguarda la integridad contable con SAP ERP.
  * Matriz visual de 4 firmas de certificación y trazabilidad de quiebres en solicitudes de compra.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-BANIMADRECON` (Consulta de Itemplan Madre y Gestión de Obra Pública).
* **Historias Relacionadas:**
  * `HU-FIJ-234` (Prerrequisito): Búsqueda multicriterio y grilla principal de 18 columnas donde se alojan los íconos disparadores.
  * `HU-FIJ-236` (Sucesora): Sub-Módulo de convenios y facturación en `/getGestionObraPublica`.
* **Dependencias Transversales:**
  * Módulo `usuarios` para la resolución de roles y evaluación de permisos `449` y de cancelación.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:**
  - [x] Especificación de controles de modales, grillas de detalle y formularios con nomenclatura Java/.NET.
  - [x] Catálogo de reglas oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-019`, `RN-FIJ-020` y mensajes asociados incorporados.
  - [x] Diagramas Mermaid validados con sintaxis poka-yoke.
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación.

* **DoD Funcional:**
  - [ ] Modales de detalle de hijos, log OC, log movimientos y cancelación implementados en Angular 18+.
  - [ ] Doble candado de cancelación verificado con casos de prueba de hijos activos y órdenes de compra en trámite.
  - [ ] Fila de totales acumulados verificada en la grilla de obras hijas.
  - [ ] Aislamiento SoD para el perfil de contratistas verificado en pruebas de integración.
