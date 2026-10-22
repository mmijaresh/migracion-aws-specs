---
id: HU-FIJ-228
title: "Especificación Funcional: Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-228 — Especificación Funcional Detallada

> **Código:** `HU-FIJ-228`  
> **Título:** Consulta y Filtrado Obligatorio por Estado en Bandeja de Habilitación Presupuestal  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas)  
> **Dominio:** `fija` (Red Fija y Despliegue)  
> **Bounded Context:** `obras_publicas`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md))  
> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI, QA y Líderes Operativos  
> **Prerrequisito Funcional:** Ninguno (Capacidad 1 de Entrada a la Gestión Presupuestal)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-20  

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o Controlador de Planificación con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`),
* **Quiero:** Consultar y filtrar las solicitudes de habilitación presupuestal asociadas a los expedientes de Itemplan Madre bajo la premisa de carga inicial vacía y selección obligatoria del estado presupuestal (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`), visualizando la grilla oficial de 20 columnas con paginación a 15 filas, controles utilitarios y acceso a la descarga de la carta oficial en formato PDF,
* **Para:** Auditar el avance del trámite financiero de las obras públicas macro, optimizar el consumo de datos evitando consultas masivas no deseadas, y disponer de una consola centralizada para gobernar la transición presupuestal hacia la emisión de órdenes de compra.

---

## 2. Contexto Operativo y Alcance de Negocio

El ciclo financiero de una Obra Pública se activa automáticamente tras el alta del expediente matriz (Itemplan Madre, `HU-FIJ-226`). En ese instante, nace en el sistema una solicitud de habilitación presupuestal en estado `PENDIENTE` (`RN-FIJ-015`). Para administrar la evolución de esta solicitud hasta la asignación de su presupuesto formal (código PEP1), el sistema provee la bandeja `/getSolHabiPres`.

La bandeja implementa una política de optimización operativa y gobierno de datos:
1. **Cero Precarga Indiscriminada (`RN-FIJ-016`):** Al acceder a la pantalla, la grilla no ejecuta consultas automáticas masivas. Se inicializa completamente vacía (*"Showing 0 to 0 of 0 entries"*).
2. **Selección de Estado Mandatoria:** Es condición indispensable que el operador elija un estado presupuestal (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`) en el selector principal antes de presionar el botón de consulta. Si intenta consultar sin estado, el sistema emite `MSG-FIJ-677`.
3. **Consola Multicriterio de 20 Columnas:** Tras una búsqueda válida, la grilla presenta el consolidado integral del expediente madre en 20 columnas oficiales, diferenciando las acciones según el estado de cada fila y habilitando la descarga de la carta oficial de sustento en PDF.

### Alcance de la Microhistoria:
* **Dentro del Alcance:**
  * Despliegue de la vista `/getSolHabiPres` con estado inicial vacío (0 registros).
  * Selector desplegable obligatorio de estado presupuestal (`cboEstado`): `PENDIENTE`, `GESTIONADO`, `ATENDIDO`.
  * Filtros opcionales de búsqueda: código de solicitud (`txtSolicitud`) y código de Itemplan Madre (`txtItemplan`).
  * Validación bloqueante ante omisión de estado (`MSG-FIJ-677`).
  * Grilla de resultados de 20 columnas oficiales: `SOLICITUD`, `TRANSACCION`, `PEP1`, `IP MADRE`, `CUI`, `ESTADO IP MADRE`, `ORDEN DE COMPRA`, `FECHA DE EMISION DE OC`, `NOMBRE CLIENTE`, `SUBPROYECTO`, `MONTO`, `NUMERO DE CARTA`, `PRIORIDAD`, `FECHA SOLICITUD`, `ESTADO SOLICITUD`, `USUARIO SOLICITUD`, `USUARIO GESTION`, `FECHA GESTION`, `USUARIO ATENCION` y `FECHA ATENCION`.
  * Paginador reactivo configurado por defecto en 15 filas por página (`cboPaginacion`).
  * Controles utilitarios: impresión en papel/PDF, pantalla completa y exportación de datos.
  * Buscador rápido del lado cliente (`txtBuscar`) sobre los datos cargados en memoria.
  * Ícono de descarga de carta oficial en PDF (`icnDescargarCarta`) en la columna de solicitud.
  * Despliegue condicional de íconos de acción por fila: check de gestión (para `PENDIENTE`), check de solo lectura de comentario (para `GESTIONADO`) y herramienta de liquidación (para `GESTIONADO`).
  * Restricción y exclusión terminante a empresas colaboradoras contratistas (`RN-FIJ-001`).
* **Fuera del Alcance:**
  * La captura del sustento técnico y transición a `GESTIONADO` (especificado en `HU-FIJ-229`).
  * La captura del código PEP1, liquidación a `ATENDIDO` y disparo de OC (especificado en `HU-FIJ-230`).
  * La creación de órdenes de compra directas en SAP ERP.

---

## 3. Descripción del Requerimiento y Matriz de Campos UI

La interfaz adopta la nomenclatura estándar corporativa Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `icn`, `bdg`, `pnl`, `spn`).

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
| :--- | :--- | :---: | :--- | :--- |
| `cboEstado` | Selector Desplegable | Sí | Filtro mandatorio por estado de solicitud. Evento `onChange`. | **Obligatorio para consultar (`RN-FIJ-016`).** Opciones: `PENDIENTE`, `GESTIONADO` y `ATENDIDO`. Si se omite al consultar, emite `MSG-FIJ-677`. |
| `txtSolicitud` | Cuadro de Texto | No | Captura código específico de solicitud presupuestal (`SHP-YYYY-MM-XXXXX`). Evento `onInput`. | Filtro alfanumérico opcional. Admite búsqueda por prefijo o coincidencia exacta. |
| `txtItemplan` | Cuadro de Texto | No | Captura código de Itemplan Madre (`M-AA-MM-XXX`). Evento `onInput`. | Filtro alfanumérico opcional con formato canónico. |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta filtrada en servidor. Evento `onClick`. | Valida selección obligatoria de `cboEstado`. Muestra spinner reactivo `spnCarga` durante la petición. |
| `txtBuscar` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre la grilla visible en cliente. Evento `onInput`. | Evalúa instantáneamente las 20 columnas de datos en memoria sin peticiones al servidor. |
| `cboPaginacion` | Selector Desplegable | Sí | Control del tamaño de página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. |
| `btnImprimir` | Botón Utilitario | No | Genera vista optimizada para impresión física o PDF. Evento `onClick`. | Dispara diálogo nativo de impresión del navegador formateado para CSS print. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Alterna modo fullscreen reactivo sobre el contenedor de la grilla. |
| `btnDescargar` | Botón Utilitario | No | Exporta el conjunto de registros visibles a archivo estructurado. Evento `onClick`. | Genera archivo estructurado con las 20 columnas del listado visible o filtrado. |
| `tblSolicitudHabilitacion` | Grilla DataTable | Sí | Renderiza las solicitudes presupuestales en 20 columnas oficiales con paginación y ordenamiento. | Grilla reactiva con ordenamiento por cabecera, alternancia visual y badges semánticos. |
| `icnDescargarCarta` | Ícono de Acción en Fila | Sí | Descarga el archivo PDF de la carta oficial adjunta al expediente madre. Evento `onClick`. | Ubicado en la columna `SOLICITUD`. Valida existencia de PDF y descarga el binario seguro. |
| `icnGestionar` | Ícono de Acción en Fila | Condicional | Abre el diálogo modal de gestión presupuestal. Evento `onClick`. | **Visible exclusivamente en filas en estado `PENDIENTE`.** Ícono de check (enlace funcional a `HU-FIJ-229`). |
| `icnVerComentario` | Ícono de Acción en Fila | Condicional | Abre el diálogo modal de visualización de sustento. Evento `onClick`. | **Visible exclusivamente en filas en estado `GESTIONADO`.** Ícono de check (enlace funcional a `HU-FIJ-229`). |
| `icnLiquidar` | Ícono de Acción en Fila | Condicional | Abre el diálogo modal de liquidación con código PEP1. Evento `onClick`. | **Visible exclusivamente en filas en estado `GESTIONADO`.** Ícono de llave (enlace funcional a `HU-FIJ-230`). |
| `bdgEstadoSolicitud` | Badge de Estado | Sí | Indicador visual del estado de la solicitud presupuestal. | Muestra `PENDIENTE`, `GESTIONADO` o `ATENDIDO` con diferenciación semántica. |
| `bdgEstadoIpMadre` | Badge de Estado | Sí | Indicador del estado operativo de la obra macro. | Muestra estado operativo del Itemplan Madre (restringido a `Registrado` bajo `RN-FIJ-020`). |
| `bdgPrioridad` | Badge de Estado | Sí | Indicador de prioridad presupuestal. | Muestra condicionalmente `SI` o `NO`. |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el backend. | Activo durante la ejecución de consultas y filtrados en servidor. |

---

## 4. Reglas de Negocio Aplicables y Mensajería Oficial

### 4.1 Catálogo Oficial de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC):** Exclusivo para usuarios autenticados con perfiles oficiales autorizados (`PLANESTRATEGICA_CONTROLADOR`, `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`.
* **`RN-GLO-002` (Autenticación Mandatoria JWT):** La solicitud de consulta exige token Bearer JWT íntegro y vigente con claims de segmento Fija y módulo Obras Públicas.
* **`RN-FIJ-001` (Control de Acceso por Módulo y Exclusión de Contratas):** El permiso DB `406` gobierna la bandeja de habilitación presupuestal. Las empresas colaboradoras contratistas (EECC, ID `127`) tienen prohibido terminantemente el acceso a la gestión presupuestal bajo política de Segregación de Funciones (SoD).
* **`RN-FIJ-002` (Trazabilidad y Auditoría Transaccional):** Toda consulta, filtrado o descarga de carta oficial en PDF registra inmutablemente el usuario responsable, IP y marca temporal en la bitácora de auditoría.
* **`RN-FIJ-015` (Nacimiento Automático de Solicitud en PENDIENTE):** Al completarse el registro y alta de un Itemplan Madre (`HU-FIJ-226`), el sistema crea automáticamente una solicitud de habilitación presupuestal en estado `PENDIENTE` vinculada al código `M-AA-MM-XXX`.
* **`RN-FIJ-016` (Obligatoriedad de Selección de Estado en Consulta):** La bandeja no realiza precarga indiscriminada al acceder (la grilla inicial muestra 0 registros). Es regla de negocio obligatoria la selección explícita del parámetro `ESTADO` (`PENDIENTE`, `GESTIONADO` o `ATENDIDO`) para disparar la consulta (`MSG-FIJ-677`).
* **`RN-FIJ-020` (Gobierno de Obras Elegibles en Estado Registrado):** La gestión presupuestal aplica exclusivamente a obras madre con viabilidad técnica vigente, restringiendo la vista a expedientes en estado `Registrado` (excluyendo cancelados).

### 4.2 Matriz de Mensajería Oficial del Sistema

| Código Formal | Tipo de Mensaje | Texto Oficial en Pantalla | Causa de Negocio / Condición Disparadora |
| :--- | :--- | :--- | :--- |
| `MSG-FIJ-677` | Bloqueante | *"Debe seleccionar un Estado para consultar registros."* | Intento de presionar el botón `CONSULTAR` manteniendo el selector de estado en blanco. |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Expiración del token JWT durante la navegación en la bandeja. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* | Intento de acceso de un perfil no autorizado o contratista excluida (EECC). |

---

## 5. Flujos Operativos Funcionales

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor accede a /getSolHabiPres"]) --> LoadView["Cargar bandeja con grilla inicialmente vacía (0 registros)"]
    LoadView --> UserSelectsState["Gestor interactúa con selector cboEstado"]
    
    UserSelectsState --> ChooseState{"¿Seleccionó un estado?"}
    ChooseState -- No --> ClickConsultarEmpty["Gestor presiona botón 'Consultar'"]
    ClickConsultarEmpty --> AlertStateRequired["Alerta MSG-FIJ-677: Debe seleccionar un Estado para consultar"]
    AlertStateRequired --> UserSelectsState
    
    ChooseState -- Sí --> OptionalFilters["Opcional: Gestor ingresa código de Solicitud o Itemplan Madre"]
    OptionalFilters --> ClickConsultarValid["Gestor presiona botón 'Consultar'"]
    
    ClickConsultarValid --> ShowSpinner["Activar spinner spnCarga sobre la grilla"]
    ShowSpinner --> QueryBackend["Consultar microservicio con estado y filtros opcionales (RN-FIJ-016)"]
    QueryBackend --> FilterRegistrados["Filtrar obras madre en estado 'Registrado' (RN-FIJ-020)"]
    
    FilterRegistrados --> RenderGrid["Renderizar grilla de 20 columnas oficiales con paginación a 15 filas"]
    RenderGrid --> DisplayRows["Desplegar filas con badges de estado y controles contextuales"]
    
    DisplayRows --> UserAction{"¿Qué acción realiza el Gestor?"}
    
    UserAction -- "Descargar Carta PDF" --> DownloadPDF["Descargar carta oficial PDF de la obra madre"]
    DownloadPDF --> EndFlow(["🟢 Fin de Acción"])
    
    UserAction -- "Filtrado Rápido Local" --> FastSearch["Tipear en txtBuscar para filtrar 20 columnas en memoria"]
    FastSearch --> DisplayRows
    
    UserAction -- "Fila PENDIENTE: Check" --> DelegarGestion["Navegar a Modal 'GESTIONAR SOLICITUD' (HU-FIJ-229)"]
    UserAction -- "Fila GESTIONADO: Herramienta" --> DelegarLiquidar["Navegar a Modal 'LIQUIDAR SOLICITUD' (HU-FIJ-230)"]
    UserAction -- "Fila GESTIONADO: Check" --> DelegarVer["Navegar a Modal 'VER COMENTARIO' (HU-FIJ-229)"]
```

---

## 6. Prototipos de Pantalla y Estados UI (To-Be)

### 6.1 Bandeja de Habilitación Presupuestal (`/getSolHabiPres`)

```text
+--------------------------------------------------------------------------------------------------------------------+
|  BANDEJA DE HABILITACIÓN PRESUPUESTAL DE ITEMPLAN MADRE                                                            |
+--------------------------------------------------------------------------------------------------------------------+
|  [ FILTROS DE CONSULTA ]                                                                                           |
|  ESTADO: (*)                SOLICITUD:                   ITEMPLAN MADRE:                                           |
|  [ PENDIENTE            v ] [ SHP-2026-10-00004        ] [ M-26-10-016                ]    [ CONSULTAR ]           |
|                                                                                                                    |
|  Buscar registros: [                          ]    Mostrar: [ 15 Filas v ]     [ Imprimir ] [ Fullscreen ] [ Excel]|
+--------------------------------------------------------------------------------------------------------------------+
|  SOLICITUD        | TRANSACCION     | PEP1           | IP MADRE    | CUI     | EST. MADRE | MONTO (S/) | ESTADO SOL|
|-------------------+-----------------+----------------+-------------+---------+------------+------------+-----------|
|  SHP-2026-10-00004| HABILITACION PEP|                | M-26-10-016 | 2541890 | Registrado | 150,000.00 | PENDIENTE |
|  [PDF] [✓]        |                 |                |             |         |            |            |           |
|  SHP-2026-10-00005| HABILITACION PEP| P-0000-24-0137 | M-26-10-017 | 2541901 | Registrado |  85,000.00 | GESTIONADO|
|  [PDF] [✓] [⚙]    |                 |                |             |         |            |            |           |
|  SHP-2026-10-00006| HABILITACION PEP| P-0000-24-0138 | M-26-10-018 | 2541912 | Registrado | 210,000.00 | ATENDIDO  |
|  [PDF]            |                 |                |             |         |            |            |           |
+--------------------------------------------------------------------------------------------------------------------+
|  Mostrando 1 a 3 de 3 registros                                                 [ < ] [ 1 ] [ > ]                  |
+--------------------------------------------------------------------------------------------------------------------+
  Leyenda Acciones: [PDF] = Descargar Carta Oficial · [✓] = Gestionar / Ver Comentario · [⚙] = Liquidar con PEP1
```

### 6.2 Estado Inicial Vacío de la Pantalla

```text
+--------------------------------------------------------------------------------------------------------------------+
|  ESTADO: (*)                SOLICITUD:                   ITEMPLAN MADRE:                                           |
|  [ -- Seleccione --     v ] [                          ] [                            ]    [ CONSULTAR ]           |
+--------------------------------------------------------------------------------------------------------------------+
|                                                                                                                    |
|                             No hay registros para mostrar.                                                         |
|                             Seleccione un Estado obligatorio para consultar registros.                             |
|                                                                                                                    |
+--------------------------------------------------------------------------------------------------------------------+
|  Showing 0 to 0 of 0 entries                                                    [ < ] [ > ]                        |
+--------------------------------------------------------------------------------------------------------------------+
```

---

## 7. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Consulta Inicial con Grilla Vacía y Filtro Obligatorio de Estado
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado con Permiso DB 406 en `/getSolHabiPres`.
* **Paso a Paso:**
  1. El Gestor accede a la bandeja presupuestal.
  2. Constata que la grilla carga vacía (*"Showing 0 to 0 of 0 entries"*).
  3. En el selector `cboEstado`, elige la opción `PENDIENTE`.
  4. Presiona el botón `btnConsultar`.
  5. El sistema consulta las solicitudes pendientes asociadas a expedientes en estado `Registrado` (`RN-FIJ-020`).
  6. La grilla renderiza las 20 columnas oficiales con paginación fija a 15 filas.
  7. Cada fila en estado `PENDIENTE` muestra el ícono de check interactivo para gestionar y el ícono de descarga de carta PDF.

### Caso de Uso 2: Intento de Búsqueda sin Seleccionar Estado
* **Actor:** Gestor de Integratel (TDP).
* **Paso a Paso:**
  1. El Gestor ingresa a la bandeja manteniendo el selector `cboEstado` vacío.
  2. Presiona el botón `btnConsultar`.
  3. El sistema intercepta la acción antes de emitir cualquier petición al servidor.
  4. Despliega la notificación de advertencia `MSG-FIJ-677`: *"Debe seleccionar un Estado para consultar registros."*.
  5. La grilla permanece vacía y el foco se sitúa sobre el selector de estado.

### Caso de Uso 3: Descarga de Carta Oficial en PDF
* **Actor:** Controlador de Planificación (FinOps).
* **Paso a Paso:**
  1. En la grilla de resultados, el Controlador localiza la solicitud `SHP-2026-10-00004`.
  2. En la columna `SOLICITUD`, presiona el ícono `icnDescargarCarta`.
  3. El sistema obtiene la URL pre-firmada segura y descarga en el navegador el archivo `Carta_M-26-10-016.pdf`.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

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
  Cuando el Gestor presiona el ícono "icnDescargarCarta" en la columna SOLICITUD
  Entonces el sistema obtiene una URL pre-firmada segura y descarga en el navegador el archivo oficial de sustento del Itemplan Madre

@HU-FIJ-228 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de Contratista (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/getSolHabiPres"
  Cuando el enrutador y el interceptor de seguridad evalúan los privilegios del token JWT
  Entonces deniegan el acceso aplicando la política SoD y RN-FIJ-001
  Y retornan el error HTTP 403 Forbidden impidiendo la visualización de la bandeja presupuestal
```

---

## 9. Matriz de Trazabilidad y Dependencias

| Elemento | Relación | Detalle y Código Asociado |
| :--- | :---: | :--- |
| **Épica Madre** | Contenedor | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Historia Previa (Origen Datos)**| Predecesora | `HU-FIJ-226` (Registro y Alta de Itemplan Madre — origen del nacimiento de solicitudes) |
| **Historias Hermanas** | Continuidad | `HU-FIJ-229` (Gestión de Solicitud) y `HU-FIJ-230` (Liquidación con PEP1) |
| **Flujo de Negocio** | Origen | `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md)) |
| **Glosario del Dominio** | SSOT | [fija.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/fija.md) |
| **Reglas de Negocio** | SSOT | `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-020` |

---

## 10. Quality Gates y Criterios de Aceptación Funcional

1. **Gate 1: Bloqueo de Búsqueda sin Estado:** El botón `CONSULTAR` bloquea cualquier ejecución si `cboEstado` carece de valor seleccionado, desplegando `MSG-FIJ-677` (`RN-FIJ-016`).
2. **Gate 2: Inicialización Vacía de la Grilla:** La primera carga de la vista siempre exhibe 0 registros (*"Showing 0 to 0 of 0 entries"*), previniendo consultas accidentales no optimizadas.
3. **Gate 3: Integridad de 20 Columnas Oficiales:** La tabla renderiza las 20 columnas estandarizadas con paginación a 15 filas y formateo de montos en soles.
4. **Gate 4: Exclusión Estricta de Contratas (EECC):** Usuarios del rol `127` reciben bloqueo inmediato con `HTTP 403 Forbidden` (`RN-FIJ-001`).
