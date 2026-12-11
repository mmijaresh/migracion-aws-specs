---
id: "HU-FIJ-228"
title: "Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANSOLHABPRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-020"
legacy_reference:
  route: "/getSolHabiPres"
  permission_db_id: 406
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::filtrarSolicitudHabPresu"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-228`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Estado:** Validado Funcional
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-228` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Habilitación Presupuestal (`/getSolHabiPres`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) / Controlador de Planificación (Perfiles autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar y filtrar las solicitudes de habilitación presupuestal asociadas a los expedientes de Itemplan Madre bajo la premisa de carga inicial vacía y selección obligatoria del estado presupuestal (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`), visualizando la grilla oficial de 20 columnas con paginación a 15 filas, controles utilitarios y acceso a la descarga de la carta oficial en formato PDF, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar el avance del trámite financiero de las obras públicas macro, optimizar el consumo de datos evitando consultas masivas no deseadas, y disponer de una consola centralizada para gobernar la transición presupuestal hacia la emisión de órdenes de compra. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `PLANESTRATEGICA_CONTROLADOR` (ID `112`, scope `fija:plan:control`): Controlador FinOps responsable de la supervisión y liquidación de solicitudes presupuestales.
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor titular de Integratel (TDP) responsable de dar seguimiento a sus solicitudes.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor de ingeniería con filtro de jefatura territorial.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefe territorial con supervisión presupuestal amplia.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Operaciones PEX/HFC para seguimiento de redes fijas.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de segundo nivel de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte nacional de despliegue.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico y trazabilidad global.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las Empresas Colaboradoras (EECC) carecen terminantemente de acceso a información presupuestal interna, PEPs y montos reservados (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:habilitacion_presupuestal:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Si el rol posee restricción territorial, el microservicio evalúa `custom:jefatura`.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la ruta `/getSolHabiPres` gobernado por la directiva estructural `*hasPermission="'fija:habilitacion_presupuestal:read'"`. Si el usuario carece del permiso, es redireccionado a la consola principal de navegación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/habilitacion-presupuestal` resguardado mediante anotación `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:read')")`. Si no cumple con el scope, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que un Itemplan Madre es registrado formalmente en el sistema, nace de forma automática e inmediata una solicitud de habilitación presupuestal en estado `PENDIENTE` (`RN-FIJ-015`). La bandeja `/getSolHabiPres` provee el espacio de auditoría y monitoreo para gestionar dicha solicitud y transicionarla hacia su atención con código PEP1 (`RN-FIJ-018`).
* **Paso previo en la operación:** Alta exitosa de un Itemplan Madre en `/getItemplanMadre` (`HU-FIJ-226`) que genera el registro inicial en la tabla de solicitudes presupuestales.
* **Paso posterior en la operación:**
  * Si la solicitud está en estado `PENDIENTE`, el Gestor pulsa el ícono de check para abrir el modal `GESTIONAR SOLICITUD` e ingresar el sustento técnico (`HU-FIJ-229`).
  * Si la solicitud está en estado `GESTIONADO`, el usuario con atribuciones pulsa el ícono de herramienta para abrir el modal `LIQUIDAR SOLICITUD` e ingresar la PEP1 (`HU-FIJ-230`), o pulsa el check para consultar el comentario registrado.
  * Si requiere auditar la solicitud formal, pulsa el ícono de descarga de carta PDF.
* **Premisas de Estado:** La bandeja carga inicialmente con la grilla vacía (*"Showing 0 to 0 of 0 entries"*). La selección del selector de estado es obligatoria para disparar la consulta (`RN-FIJ-016`). En la arquitectura Target, se filtran e ignoran expedientes cancelados, restringiendo la gestión a obras en estado `Registrado` (`RN-FIJ-020`).
* 🚫 **Fuera de Alcance:** La mutación de estados de la solicitud (cubierto en `HU-FIJ-229` y `HU-FIJ-230`), la asignación directa de PEP en SAP ERP, y la intervención de contratas externas (EECC).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `icn`, `bdg`, `pnl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboEstado` | Selector Desplegable | Sí | Filtro mandatorio por estado de solicitud. Evento `onChange`. | **Obligatorio para consultar (`RN-FIJ-016`).** Opciones: `PENDIENTE`, `GESTIONADO` y `ATENDIDO`. Si se omite al consultar, emite `MSG-FIJ-677`. | ✅ Entregado |
| `txtSolicitud` | Cuadro de Texto | No | Captura código específico de solicitud presupuestal (`SHP-YYYY-MM-XXXXX`). Evento `onInput`. | Filtro alfanumérico opcional. Admite búsqueda por prefijo o coincidencia exacta. | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Captura código de Itemplan Madre (`M-AA-MM-XXX`). Evento `onInput`. | Filtro alfanumérico opcional con formato canónico. | ✅ Entregado |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta filtrada en servidor. Evento `onClick`. | Valida selección obligatoria de `cboEstado`. Muestra spinner reactivo `spnCarga` durante la petición. | ✅ Entregado |
| `txtBuscar` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre la grilla visible en cliente. Evento `onInput`. | Evalúa instantáneamente las 20 columnas de datos en memoria sin peticiones al servidor. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control del tamaño de página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista optimizada para impresión física o PDF. Evento `onClick`. | Dispara diálogo nativo de impresión del navegador formateado para CSS print. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Alterna modo fullscreen reactivo sobre el contenedor `pnlGrillaPresupuestal`. | ✅ Entregado |
| `btnDescargar` | Botón Utilitario | No | Exporta el conjunto de registros visibles a Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 20 columnas del listado visible o filtrado. | ✅ Entregado |
| `tblSolicitudHabilitacion` | Grilla DataTable | Sí | Renderiza las solicitudes presupuestales en 20 columnas oficiales con paginación y ordenamiento. | Grilla reactiva con ordenamiento (`onSort`), alternancia visual y badges semánticos. | ✅ Entregado |
| `icnDescargarCarta` | Ícono de Acción en Fila | Sí | Descarga el archivo PDF de la carta oficial adjunta al expediente madre. Evento `onClick`. | Ubicado en la columna `SOLICITUD`. Valida existencia de PDF y descarga el binario seguro. | ✅ Entregado |
| `icnGestionar` | Ícono de Acción en Fila | Condicional | Abre el diálogo modal `GESTIONAR SOLICITUD` (`mdlGestionarSolicitud`). Evento `onClick`. | **Visible exclusivamente en filas en estado `PENDIENTE`.** Ícono de check (delegado a `HU-FIJ-229`). | ✅ Entregado |
| `icnVerComentario` | Ícono de Acción en Fila | Condicional | Abre el modal de consulta de sustento en solo lectura (`mdlVerComentario`). Evento `onClick`. | **Visible exclusivamente en filas en estado `GESTIONADO`.** Ícono de check (delegado a `HU-FIJ-229`). | ✅ Entregado |
| `icnLiquidar` | Ícono de Acción en Fila | Condicional | Abre el diálogo modal `LIQUIDAR SOLICITUD` (`mdlLiquidarSolicitud`). Evento `onClick`. | **Visible exclusivamente en filas en estado `GESTIONADO`.** Ícono de llave (delegado a `HU-FIJ-230`). | ✅ Entregado |
| `bdgEstadoSolicitud` | Badge de Estado | Sí | Indicador visual del estado de la solicitud presupuestal. | Muestra `PENDIENTE` (amarillo), `GESTIONADO` (azul) o `ATENDIDO` (verde). | ✅ Entregado |
| `bdgEstadoIpMadre` | Badge de Estado | Sí | Indicador del estado operativo de la obra macro. | Muestra estado operativo del Itemplan Madre (restringido a `Registrado` bajo `RN-FIJ-020`). | ✅ Entregado |
| `bdgPrioridad` | Badge de Estado | Sí | Indicador de prioridad presupuestal. | Muestra condicionalmente `SI` o `NO`. | ✅ Entregado |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el backend. | Activo durante la ejecución de consultas y filtrados en servidor. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`. Las contratas (EECC, ID 127) están excluidas tajantemente de la gestión presupuestal. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Toda consulta y descarga documental registra en bitácora inmutable el usuario, IP y marca temporal de acceso. | Auditoría / Trazabilidad |
| `RN-FIJ-015` | Nacimiento Automático de Solicitud en PENDIENTE | Al completarse el alta de un Itemplan Madre, el sistema crea automáticamente una solicitud presupuestal en estado `PENDIENTE` vinculada al código `M-AA-MM-XXX`. | Ciclo de Vida / Evento |
| `RN-FIJ-016` | Obligatoriedad de Selección de Estado en Consulta | La bandeja no realiza precarga indiscriminada (muestra 0 entries al ingresar). Es estrictamente obligatorio seleccionar un `ESTADO` para consultar (`MSG-FIJ-677`). | Optimización / Bloqueante |
| `RN-FIJ-020` | Gobierno de Obras Elegibles en Estado Registrado | La gestión presupuestal aplica exclusivamente a obras madre con viabilidad técnica vigente, restringiendo la vista a expedientes en estado `Registrado`. | Calidad de Datos |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Validación de Filtro Mandatorio:**  
  * `MSG-FIJ-677`: `"Debe seleccionar un Estado para consultar registros."`  
    *(Disparador: Intento de presionar `btnConsultar` manteniendo el selector `cboEstado` vacío).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboEstado` (Selector Desplegable de Estado Mandatorio):**
  * *Función Operativa:* Condiciona la consulta en backend a una fase específica del ciclo presupuestal para segmentar la carga de trabajo y optimizar el rendimiento (`RN-FIJ-016`).
  * *Evento / Acción Disparadora:* Evento `onChange` o selección en combo.
  * *Validación y Reglas Asociadas:* Opciones permitidas: `PENDIENTE`, `GESTIONADO` y `ATENDIDO`. Si el usuario no ha seleccionado un estado e intenta pulsar `btnConsultar`, el formulario reactivo bloquea el despacho y despliega la advertencia `MSG-FIJ-677`.
  * *Feedback Visual al Usuario:* Borde del selector en color de advertencia y toast flotante descriptivo.

* **`btnConsultar` (Botón Primario de Búsqueda):**
  * *Función Operativa:* Ejecuta la llamada asíncrona al microservicio de habilitación presupuestal enviando el estado seleccionado, filtros opcionales de texto y parámetros de paginación.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Requiere `cboEstado` válido. Si se ingresa código de solicitud o Itemplan Madre, los incorpora como query parameters.
  * *Feedback Visual al Usuario:* Estado loading en botón, despliegue del spinner `spnCarga` sobre el contenedor de la grilla y renderizado de resultados.

* **`tblSolicitudHabilitacion` (Grilla DataTable Principal de 20 Columnas):**
  * *Función Operativa:* Despliega la información consolidada de cada solicitud presupuestal en sus 20 columnas oficiales:
    1. **`SOLICITUD`:** Código identificador (ej: `SHP-2026-10-00004`) acompañado de los íconos de descarga de carta PDF (`icnDescargarCarta`) y acciones contextuales (`icnGestionar`, `icnVerComentario`, `icnLiquidar`).
    2. **`TRANSACCION`:** Detalle del trámite (ej: `HABILITACION PEP`).
    3. **`PEP1`:** Código de la PEP asignada en SAP (se muestra poblado en estado `ATENDIDO`).
    4. **`IP MADRE`:** Código canónico del Itemplan Madre (`M-AA-MM-XXX`).
    5. **`CUI`:** Código Único de Inversión del Estado Peruano.
    6. **`ESTADO IP MADRE`:** Badge `bdgEstadoIpMadre` (filtrado a `Registrado` bajo `RN-FIJ-020`).
    7. **`ORDEN DE COMPRA`:** Número formal de OC en SAP ERP (si fue generada).
    8. **`FECHA DE EMISION DE OC`:** Timestamp de emisión de la OC en el ERP.
    9. **`NOMBRE CLIENTE`:** Denominación de la entidad pública solicitante.
    10. **`SUBPROYECTO`:** Subproyecto específico de Obras Públicas.
    11. **`MONTO`:** Presupuesto base formateado con separadores de miles y símbolo monetario (`S/`).
    12. **`NUMERO DE CARTA`:** Oficio formal emitido por la entidad requirente.
    13. **`PRIORIDAD`:** Badge `bdgPrioridad` con valores `SI` o `NO`.
    14. **`FECHA SOLICITUD`:** Timestamp de creación automática de la solicitud (`RN-FIJ-015`).
    15. **`ESTADO SOLICITUD`:** Badge `bdgEstadoSolicitud` (`PENDIENTE`, `GESTIONADO`, `ATENDIDO`).
    16. **`USUARIO SOLICITUD`:** Identificador del Gestor TDP creador del Itemplan Madre.
    17. **`USUARIO GESTION`:** Gestor TDP que registró el sustento técnico.
    18. **`FECHA GESTION`:** Timestamp del paso a `GESTIONADO`.
    19. **`USUARIO ATENCION`:** Gestor o Controlador que liquidó la solicitud ingresando la PEP1.
    20. **`FECHA ATENCION`:** Timestamp de la liquidación y paso a `ATENDIDO`.
  * *Evento / Acción Disparadora:* Ordenamiento por columna (`onSort`), cambio de página (`onPageChange`) y filtrado rápido cliente (`onInput`).
  * *Feedback Visual al Usuario:* Filas alternadas, resaltado en hover y badges con colores semánticos según el estado de la solicitud.

* **`icnDescargarCarta` (Ícono de Descarga de Carta PDF en Fila):**
  * *Función Operativa:* Permite obtener el archivo PDF de respaldo cargado durante el registro del expediente madre.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de documento en la columna `SOLICITUD`.
  * *Validación y Reglas Asociadas:* Solicita la URL pre-firmada a S3 e inicia la descarga directa en el navegador del archivo `Carta_[ITEMPLAN_MADRE].pdf`.
  * *Feedback Visual al Usuario:* Breve indicador de descarga y confirmación en el explorador.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con título del módulo, panel superior de filtros (`pnlFiltrosSuperiores`: selector de estado obligatorio, inputs opcionales de solicitud e Itemplan Madre, y botón de consulta), barra de utilidades de grilla alineada a la derecha, y tabla principal `mat-table` con paginador reactivo integrado `mat-paginator`.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `estadoFiltroSignal`: Almacena el estado seleccionado; si está vacío, deshabilita la ejecución automática.
  * `solicitudesListSignal`: Lista reactiva de solicitudes presupuestales retornadas por el backend.
  * `loadingSignal`: Controla la visualización del spinner `spnCarga` sobre la grilla.
  * `initialEmptySignal`: Señal booleana que mantiene la grilla vacía (*"Showing 0 to 0 of 0 entries"*) hasta la primera consulta válida.
* **Flujo de Interacción:**
  1. El Gestor accede a `/getSolHabiPres`. La tabla se presenta inicialmente vacía con 0 registros.
  2. Si presiona `CONSULTAR` sin elegir estado, el sistema emite `MSG-FIJ-677`.
  3. Selecciona el estado deseado (ej: `PENDIENTE`) y presiona `CONSULTAR`. La grilla renderiza las 20 columnas con las solicitudes correspondientes.
  4. En la columna `SOLICITUD`, puede descargar la carta oficial o hacer clic en los íconos de gestión/liquidación según el estado de cada fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-228 @smoke @happy_path
Escenario: Carga inicial vacía y consulta exitosa al seleccionar estado obligatorio
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 406 y scope "fija:habilitacion_presupuestal:read"
  Cuando accede a la ruta de la bandeja "/getSolHabiPres"
  Entonces la grilla se inicializa vacía mostrando "Showing 0 to 0 of 0 entries"
  Cuando selecciona el estado "PENDIENTE" en el control "cboEstado" y presiona el botón "btnConsultar"
  Entonces el microservicio backend retorna las solicitudes presupuestales pendientes
  Y la grilla renderiza sus 20 columnas oficiales mostrando SOLICITUD, TRANSACCION, PEP1, IP MADRE, CUI, ESTADO IP MADRE, ORDEN DE COMPRA, FECHA DE EMISION DE OC, NOMBRE CLIENTE, SUBPROYECTO, MONTO, NUMERO DE CARTA, PRIORIDAD, FECHA SOLICITUD, ESTADO SOLICITUD, USUARIO SOLICITUD, USUARIO GESTION, FECHA GESTION, USUARIO ATENCION y FECHA ATENCION
  Y el paginador fija la visualización en 15 filas por página
  Y las filas en estado PENDIENTE muestran el ícono de check para gestionar y el ícono de descarga de carta PDF

@HU-FIJ-228 @happy_path @filter_optional
Escenario: Filtrado específico por código de Itemplan Madre con estado seleccionado
  Dado que el Gestor se encuentra en la bandeja "/getSolHabiPres"
  Cuando selecciona el estado "GESTIONADO" en "cboEstado", ingresa el código "M-26-10-016" en "txtItemplan" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta acotada en servidor
  Y renderiza únicamente la solicitud presupuestal vinculada a la obra madre "M-26-10-016" en estado GESTIONADO
  Y muestra disponibles los íconos de ver comentario y herramienta de liquidación

@HU-FIJ-228 @negative @validation_state
Escenario: Bloqueo de consulta por omisión del selector obligatorio de estado
  Dado que el usuario se encuentra en la bandeja "/getSolHabiPres" con el selector "cboEstado" sin valor seleccionado
  Cuando presiona el botón "btnConsultar"
  Entonces el sistema bloquea el envío de la petición al servidor
  Y despliega la notificación de advertencia oficial "MSG-FIJ-677": "Debe seleccionar un Estado para consultar registros."
  Y mantiene la grilla en su estado previo sin recargar

@HU-FIJ-228 @happy_path @download_pdf
Escenario: Descarga exitosa de carta oficial PDF desde la columna de solicitud
  Dado que se visualiza una solicitud presupuestal en la grilla que cuenta con carta PDF adjunta
  When el Gestor presiona el ícono "icnDescargarCarta" en la columna SOLICITUD
  Then el navegador descarga el archivo digital oficial de sustento del Itemplan Madre

@HU-FIJ-228 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de Contratista (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/getSolHabiPres"
  Cuando el enrutador y el interceptor de seguridad evalúan los privilegios del token JWT
  Entonces deniegan el acceso aplicando la política SoD y RN-FIJ-001
  Y retornan el error HTTP 403 Forbidden impidiendo la visualización de la bandeja presupuestal
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:habilitacion_presupuestal:read`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-677`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `icn`, `bdg`, `pnl`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@filter_optional`, `@validation_state`, `@download_pdf` y `@forbidden`.
