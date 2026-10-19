---
id: "HU-FIJ-225"
title: "Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre"
epic: "HL-133"
domain: "fija"
bounded_context: "obras_publicas"
parent_flow: "FL-FIJ-RT-BANIMADRE"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_registro_itemplan_madre.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/banIMadre"
  permission_db_id: 285
  endpoint: "controllers/cf_itemplan_madre/C_bandeja_registro.php::consultaTablaItemplanMadre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-225`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-225` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Obras Públicas / Bandeja de Registro de Itemplan Madre (`/banIMadre`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar y filtrar el catálogo consolidado de expedientes macro de Itemplan Madre correspondientes al proyecto Obras Públicas, visualizando su grilla oficial de 17 columnas con controles de paginación a 15 filas, búsqueda reactiva, exportación, acceso a las modalidades de alta y descarga directa de cartas oficiales en formato PDF desde la primera columna de la grilla, (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar la auditoría técnica y administrativa de las obras públicas macro, supervisar la asignación de EECCs, elementos PEP, órdenes de compra y obras hijas vinculadas, garantizando una consulta eficiente previa al registro o edición de expedientes. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Perfiles Técnicos Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`, scope `fija:op:gestor`): Gestor titular de Integratel (TDP) con filtro por jefatura zonal.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:op:gestor`): Gestor general de ingeniería con restricción territorial.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Supervisión ejecutiva sin restricción territorial.
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`, scope `fija:op:gestor`): Operaciones PEX/HFC para interferencias de red.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`, scope `fija:admin:soporte`): Soporte de segundo nivel de ingeniería.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte transversal de despliegue nacional.
  * `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte tecnológico nacional.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): 🚫 **Acceso Prohibido.** Las Empresas Colaboradoras (EECC) carecen de autorización para acceder a la bandeja `/banIMadre` (`RN-FIJ-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:registro_itemplan_madre:read`
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`. Para perfiles zonales (`ID 130`, `ID 145`), se aplica filtrado por `custom:jefatura` según el token JWT.
* **Comportamiento en Frontend (Angular 18+):** Acceso a la ruta `/banIMadre` gobernado por la directiva estructural `*hasPermission="'fija:registro_itemplan_madre:read'"`. Si el usuario no cuenta con el scope, el enrutador bloquea el acceso y redirige a la consola principal de navegación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/obras-publicas/itemplan-madre` resguardado mediante anotación `@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:read')")`. Si el token carece del permiso, retorna `HTTP 403 Forbidden`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** El macroproceso de Obras Públicas gestiona intervenciones viales, interferencias con entidades gubernamentales (MTC, ATU, Municipalidades, Gobiernos Regionales) y megaproyectos de infraestructura. La bandeja principal centraliza todos los registros macro de tipo Itemplan Madre (`M-AA-MM-XXX`), permitiendo su auditoría administrativa y técnica (`RN-FIJ-020`).
* **Paso previo en la operación:** El Gestor de Integratel inicia sesión en el sistema Plan Obra 2.0 / HubLean y selecciona en el menú de navegación la opción *Despliegue Fija > Obras Públicas > Bandeja Registro IP Madre* (`RN-GLO-001`).
* **Paso posterior en la operación:**
  * Si requiere crear un nuevo expediente, presiona `btnNuevoItemMadre` o `btnNuevoItemMadreSinZona` para navegar a los formularios de alta (`HU-FIJ-226`).
  * Si requiere actualizar metadatos o auditar obras hijas, pulsa el ícono de lápiz o el ícono de organigrama en la fila seleccionada (`HU-FIJ-227`).
  * Si requiere consultar el documento legal de respaldo, presiona el ícono de descarga de carta PDF.
* **Premisas de Estado:** Usuario con autenticación vigente y Permiso DB 285 (`RN-FIJ-001`).
* 🚫 **Fuera de Alcance:** El registro y mutación de altas de Itemplan Madre (cubierto en `HU-FIJ-226`), la edición de metadatos o reemplazo de PDF de cartas y la auditoría de costos de obras hijas (cubiertos en `HU-FIJ-227`), y la intervención o acceso de contratas colaboradoras (EECC).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles utilizan la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `icn`, `bdg`, `pnl`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplanMadre` | Cuadro de Texto | No | Captura código de Itemplan Madre para búsqueda focalizada. Dispara `onKeyUp.enter` o clic en `btnConsultar`. | Entrada alfanumérica en formato canónico `M-AA-MM-XXX`. Si se ingresan caracteres inválidos, emite advertencia `MSG-FIJ-661`. | ✅ Entregado |
| `btnConsultar` | Botón Primario | Sí | Dispara la consulta filtrada en servidor. Evento `onClick`. | Habilitado permanentemente. Activa spinner de carga `spnCarga` durante la petición HTTP asíncrona. | ✅ Entregado |
| `btnNuevoItemMadre` | Botón de Acción | Sí | Redirige al formulario de alta estándar (`/getItemplanMadre`). Evento `onClick`. | Navegación hacia formulario de alta donde la EECC se autocompleta por MDF del mapa interactivo. | ✅ Entregado |
| `btnNuevoItemMadreSinZona` | Botón de Acción | Sí | Redirige al formulario de alta sin restricción de zona (`/getItemplanMadre?zona=true`). Evento `onClick`. | Navegación hacia formulario de alta con menú desplegable para selección manual libre de EECC. | ✅ Entregado |
| `txtBuscar` | Cuadro de Texto | No | Filtrado reactivo en caliente sobre la grilla visible en cliente. Evento `onInput`. | Filtra instantáneamente sin llamadas a backend evaluando todas las 17 columnas de datos. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Control del tamaño de página. Evento `onChange`. | Fijo por defecto en `15 Filas` con opciones configuradas de 15, 25, 50 y 100 registros. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista optimizada para impresión física o PDF. Evento `onClick`. | Dispara diálogo nativo de impresión del navegador bajo hoja de estilos para impresión. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna la visualización de la grilla en pantalla completa. Evento `onClick`. | Conmuta modo fullscreen reactivo sobre el contenedor `pnlGrillaPrincipal`. | ✅ Entregado |
| `btnDescargar` | Botón Utilitario | No | Exporta el conjunto de registros de la grilla a Excel/CSV. Evento `onClick`. | Genera archivo estructurado con las 17 columnas del listado visible o filtrado. | ✅ Entregado |
| `tblItemplanMadre` | Grilla DataTable | Sí | Renderiza los registros macro en 17 columnas oficiales con paginación y ordenamiento. | Grilla reactiva con ordenamiento de columnas (`onSort`), alternancia visual y badges de estado. | ✅ Entregado |
| `icnDescargarPdf` | Ícono de Acción en Fila | Sí | Descarga el archivo PDF de la carta oficial adjunta al expediente. Evento `onClick`. | Valida existencia de PDF; si no existe, emite advertencia `MSG-FIJ-663`. Si existe, descarga binario seguro. | ✅ Entregado |
| `icnEditarCarta` | Ícono de Acción en Fila | Sí | Abre el diálogo modal `Editar carta de ItemPlan Madre` (`mdlEditarCartaMadre`). Evento `onClick`. | Dispara apertura de modal para actualización de metadatos (delegado a `HU-FIJ-227`). | ✅ Entregado |
| `icnVerHijos` | Ícono de Acción en Fila | Sí | Abre el modal de auditoría de obras hijas asociadas (`mdlItemplanHijos`). Evento `onClick`. | Dispara apertura de modal de desglose de Itemplan Hijos de MO y Materiales (delegado a `HU-FIJ-227`). | ✅ Entregado |
| `bdgPrioridad` | Badge de Estado | No | Indicador visual de prioridad presupuestal. | Renderizado condicional en verde (`SI`) o gris neutro (`NO`). | ✅ Entregado |
| `bdgEstado` | Badge de Estado | No | Indicador del ciclo de vida del Itemplan Madre. | Muestra estado operativo (`Pre Registro`, `En Aprobación`, `Ejecución`, etc.) con color semántico. | ✅ Entregado |
| `spnCarga` | Spinner de Progreso | No | Indicador visual de comunicación asíncrona con el backend. | Se muestra activo durante la carga inicial y peticiones de filtrado en servidor. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Requiere autenticación válida y perfil autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Autenticación Mandatoria JWT | Token Bearer JWT íntegro, válido y vigente en cada petición HTTP al microservicio. | Seguridad / Autenticación |
| `RN-FIJ-001` | Control de Acceso por Módulo y Exclusión de Contratas | Acceso condicionado al permiso `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`. El Gestor de Integratel es responsable exclusivo del módulo; las contratas (EECC, ID 127) están excluidas tajantemente. | Seguridad / SoD |
| `RN-FIJ-002` | Trazabilidad y Auditoría Transaccional | Toda consulta y descarga de documentos registra en bitácora inmutable el usuario, IP y marca temporal de acceso. | Auditoría / Trazabilidad |
| `RN-FIJ-019` | Integridad y Restricciones de Cartas PDF | La descarga de cartas oficiales se realiza exclusivamente desde el repositorio documental para archivos binarios `.pdf` válidos. Si el registro carece de PDF, se emite `MSG-FIJ-663`. | Integridad Documental |
| `RN-FIJ-020` | Parámetros Fijos y Nomenclatura Canónica | La columna `PROYECTO` muestra inmutablemente `OBRAS PUBLICAS`. Los códigos de Itemplan Madre cumplen la estructura canónica `M-AA-MM-XXX`. | Formato de Datos |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Advertencia:**  
  * `MSG-FIJ-661`: `"El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."`  
    *(Disparador: Sintaxis alfanumérica inválida en el campo `txtItemplanMadre`).*
  * `MSG-FIJ-663`: `"SIN PDF PARA DESCARGAR"`  
    *(Disparador: Gestor presiona el ícono `icnDescargarPdf` en un expediente que no cuenta con archivo PDF cargado).*
* **Mensaje de Búsqueda Vacía:**  
  * `MSG-FIJ-662`: `"No se encontraron expedientes de Itemplan Madre para el código consultado."`  
    *(Disparador: La búsqueda en base de datos no retorna coincidencias).*

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtItemplanMadre` (Cuadro de Texto de Filtro):**
  * *Función Operativa:* Captura el código canónico de Itemplan Madre (`M-AA-MM-XXX`) para acotar la consulta en la base de datos.
  * *Evento / Acción Disparadora:* Evento `onKeyUp.enter` o clic en `btnConsultar`.
  * *Validación y Reglas Asociadas:* Expresión regular reactiva `^M-\d{2}-\d{2}-\d{3}$`. Si el usuario ingresa un valor no vacío que no coincida con el patrón canónico, se despliega la advertencia `MSG-FIJ-661` y se suspende la consulta.
  * *Feedback Visual al Usuario:* Borde en color ámbar de advertencia y notificación toast flotante.

* **`btnConsultar` (Botón Primario de Búsqueda):**
  * *Función Operativa:* Ejecuta la petición asíncrona hacia el microservicio backend enviando los filtros de cabecera y parámetros de paginación.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Si el campo de texto está vacío, consulta el universo completo de expedientes madre correspondientes a la jurisdicción territorial del usuario.
  * *Feedback Visual al Usuario:* Botón con estado loading, despliegue del spinner reactivo `spnCarga` sobre la grilla.

* **`btnNuevoItemMadre` (Botón de Navegación a Alta Estándar):**
  * *Función Operativa:* Permite iniciar el flujo de registro de un nuevo Itemplan Madre bajo la modalidad estándar con asignación automática de EECC según MDF.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Redirecciona reactivamente a la ruta `/getItemplanMadre` (`HU-FIJ-226`).
  * *Feedback Visual al Usuario:* Transición de pantalla inmediata hacia el formulario de alta.

* **`btnNuevoItemMadreSinZona` (Botón de Navegación a Alta Sin Restricción):**
  * *Función Operativa:* Permite iniciar el flujo de registro de un nuevo Itemplan Madre con selector manual libre de Empresa Colaboradora.
  * *Evento / Acción Disparadora:* Evento `onClick`.
  * *Validación y Reglas Asociadas:* Redirecciona reactivamente a la ruta `/getItemplanMadre?zona=true` (`HU-FIJ-226`).
  * *Feedback Visual al Usuario:* Transición de pantalla inmediata hacia el formulario de alta sin restricción de zona.

* **`tblItemplanMadre` (Grilla DataTable Principal de 17 Columnas):**
  * *Función Operativa:* Presenta el consolidado macro de cada expediente de obra pública en 17 columnas oficiales:
    1. **Acciones:** Agrupa tres controles interactivos: descarga de PDF (`icnDescargarPdf`), edición de carta (`icnEditarCarta`) y visualización de hijos (`icnVerHijos`).
    2. **`ITEMPLAN MADRE`:** Código identificador canónico (`M-AA-MM-XXX`).
    3. **`CUI`:** Código Único de Inversión del Estado Peruano.
    4. **`ITEMPLAN HIJOS`:** Badge numérico con la cantidad total de obras hijas asociadas.
    5. **`NOMBRE PLAN`:** Denominación descriptiva de la obra pública.
    6. **`PEP`:** Código del elemento PEP financiero en SAP.
    7. **`PROYECTO`:** Inmutablemente fijado en `OBRAS PUBLICAS` (`RN-FIJ-020`).
    8. **`SUB PROYECTO`:** Subproyecto asignado (ej: `MUNICIPALIDADES`, `GOBIERNOS REGIONALES`).
    9. **`PRIORIDAD`:** Badge `bdgPrioridad` con valores `SI` o `NO`.
    10. **`MONTO`:** Presupuesto referencial formateado con separadores de miles y símbolo de moneda local (`S/`).
    11. **`SOLICITUD`:** Código de solicitud de Orden de Compra tramitada en SAP/GETEC.
    12. **`ORDEN DE COMPRA`:** Número oficial de OC confirmada en SAP ERP.
    13. **`EECC`:** Empresa Colaboradora responsable asignada.
    14. **`ENCARGADO`:** Usuario Gestor de Integratel responsable del expediente.
    15. **`NÚMERO DE CARTA`:** Oficio o carta formal de solicitud de la entidad pública.
    16. **`FECHA DE RECEPCIÓN`:** Fecha formal de ingreso del requerimiento (`YYYY-MM-DD`).
    17. **`ESTADO`:** Badge `bdgEstado` representativo del estado operativo del expediente.
  * *Evento / Acción Disparadora:* Ordenamiento por cabecera de columna (`onSort`), cambio de página (`onPageChange`) y filtrado en caliente (`onFilter`).
  * *Validación y Reglas Asociadas:* Aplicación de reglas de formato numérico, monetario y de fechas.
  * *Feedback Visual al Usuario:* Resaltado visual en filas (`hover`), filas cebra alternadas y estados de carga fluidos.

* **`icnDescargarPdf` (Ícono de Acción de Descarga de Carta):**
  * *Función Operativa:* Dispara la descarga del archivo binario PDF de la carta oficial adjunta al expediente.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre la celda de acción.
  * *Validación y Reglas Asociadas:* Valida si el registro cuenta con identificador o ruta de carta PDF (`RN-FIJ-019`). Si no existe archivo cargado, interrumpe el flujo y emite el mensaje de advertencia `MSG-FIJ-663`. Si existe, solicita la URL pre-firmada a S3 e inicia la descarga local en el navegador.
  * *Feedback Visual al Usuario:* Spinner en miniatura sobre el ícono durante la resolución del enlace y confirmación de descarga del archivo `Carta_[ITEMPLAN_MADRE].pdf`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con título del módulo, panel superior de búsqueda y acciones de alta (`pnlCabeceraFiltros`), barra utilitaria con búsqueda rápida cliente y herramientas de grilla alineadas a la derecha, y grilla interactiva `mat-table` con paginador reactivo integrado `mat-paginator`.
* **Manejo de Estado Reactivo:** Implementado mediante **Angular Signals**:
  * `itemplansMadreSignal`: Colección de registros de expedientes devueltos por el backend.
  * `loadingSignal`: Booleano reactivo que controla la visualización del spinner `spnCarga`.
  * `totalElementsSignal` y `pageSizeSignal`: Control reactivo del paginador a 15 filas por defecto.
  * `filterSignal`: Filtro en cliente reactivo que refresca la vista sin recargar la página.
* **Flujo de Interacción:**
  1. El Gestor de Integratel ingresa a `/banIMadre`. El componente dispara automáticamente la consulta inicial de expedientes.
  2. El usuario puede acotar los resultados tipeando el código en `txtItemplanMadre` y pulsando `btnConsultar`.
  3. Puede utilizar `txtBuscar` para encontrar rápidamente registros en memoria del cliente.
  4. En la primera columna de la grilla, puede pulsar `icnDescargarPdf` para obtener la carta oficial en PDF.
  5. Puede navegar a las altas mediante `btnNuevoItemMadre` o `btnNuevoItemMadreSinZona`, o abrir los modales de edición/hijos desde las acciones en fila.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-225 @smoke @happy_path
Escenario: Carga inicial exitosa de la bandeja principal con grilla de 17 columnas
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" posee el permiso DB 285 y scope "fija:registro_itemplan_madre:read"
  Cuando navega a la ruta de la bandeja "/banIMadre"
  Entonces el sistema consulta al microservicio backend y renderiza la grilla de datos
  Y despliega las 17 columnas oficiales: Acciones, ITAMPLAN MADRE, CUI, ITEMPLAN HIJOS, NOMBRE PLAN, PEP, PROYECTO, SUB PROYECTO, PRIORIDAD, MONTO, SOLICITUD, ORDEN DE COMPRA, EECC, ENCARGADO, NÚMERO DE CARTA, FECHA DE RECEPCIÓN y ESTADO
  Y la columna PROYECTO muestra el valor fijo "OBRAS PUBLICAS"
  Y el paginador se inicializa con el valor predeterminado de 15 filas por página
  Y se visualizan los botones de alta "Nuevo ItemPlan Madre" y "Nuevo ItemPlan Madre (Sin Rest. Zona)"

@HU-FIJ-225 @happy_path @filter
Escenario: Filtrado exitoso por código canónico de Itemplan Madre
  Dado que el Gestor de Integratel se encuentra en la bandeja "/banIMadre"
  Cuando ingresa el código canónico "M-26-10-016" en el campo "txtItemplanMadre" y presiona "btnConsultar"
  Entonces el sistema ejecuta la consulta filtrada en base de datos
  Y renderiza únicamente el registro correspondiente al expediente "M-26-10-016"
  Y muestra la cantidad exacta de obras hijas vinculadas en el badge correspondiente

@HU-FIJ-225 @happy_path @download_pdf
Escenario: Descarga exitosa de carta oficial en PDF desde la grilla
  Dado que un expediente de la grilla cuenta con una carta PDF cargada previamente
  Cuando el Gestor presiona el ícono "icnDescargarPdf" en la columna Acciones
  Entonces el sistema solicita la descarga segura del documento almacenado
  Y el navegador descarga el archivo oficial con la denominación "Carta_M-26-10-016.pdf"

@HU-FIJ-225 @negative @no_pdf
Escenario: Advertencia al intentar descargar carta de expediente sin PDF adjunto
  Dado que un expediente de la grilla no cuenta con archivo PDF de carta asociado
  Cuando el Gestor presiona el ícono "icnDescargarPdf" de dicha fila
  Entonces el sistema interrumpe la solicitud de descarga
  Y despliega la notificación de advertencia oficial "MSG-FIJ-663": "SIN PDF PARA DESCARGAR"

@HU-FIJ-225 @negative @validation
Escenario: Validación de sintaxis en el código de Itemplan Madre
  Dado que el Gestor ingresa un valor con formato no canónico como "ITEM-999" en "txtItemplanMadre"
  Cuando presiona el botón "btnConsultar" o pulsa Enter
  Entonces el sistema bloquea la ejecución de la consulta al servidor
  Y despliega la notificación de advertencia "MSG-FIJ-661": "El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."

@HU-FIJ-225 @negative @not_found
Escenario: Búsqueda sin registros coincidentes en base de datos
  Dado que el Gestor consulta un código de Itemplan Madre canónico válido "M-26-12-999" que no existe en el sistema
  Cuando presiona el botón "btnConsultar"
  Entonces el microservicio retorna una respuesta vacía
  Y la grilla muestra el mensaje informativo "MSG-FIJ-662": "No se encontraron expedientes de Itemplan Madre para el código consultado."

@HU-FIJ-225 @security @forbidden
Escenario: Bloqueo de acceso por exclusión de perfil de Contratista (EECC)
  Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a la ruta "/banIMadre"
  Cuando el sistema evalúa los permisos de acceso del usuario
  Entonces deniega el acceso aplicando la política de Segregación de Funciones (SoD) y RN-FIJ-001
  Y retorna el error HTTP 403 Forbidden impidiendo la visualización de la bandeja
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] Los roles provienen de los perfiles oficiales SSOT del dominio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, etc.).
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 (`fija:registro_itemplan_madre:read`) y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT (`MSG-FIJ-661`, `MSG-FIJ-662`, `MSG-FIJ-663`).
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `icn`, `bdg`, `spn`).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@not_found`, `@no_pdf` y `@forbidden`.
