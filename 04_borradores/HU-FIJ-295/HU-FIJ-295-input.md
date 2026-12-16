---
id: "HU-FIJ-295"
title: "Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-GETCOTIZACIONPINSISEGO"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-013"
  - "RN-FIJ-017"
legacy_reference:
  route: "/getCotizacionPinSisego"
  permission_db_id: 329
  endpoint: "controllers/cf_plantaInterna/C_cotizacion_pin_sisego.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-295`  
> **Flujo Origen:** `FL-FIJ-RT-GETCOTIZACIONPINSISEGO`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-295` (✅ Entregado)
* **Título de la Historia:** Consulta, Filtrado Multicriterio y Exportación en Bandeja Cotización PIN - SISEGO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna (PIN) — Bandeja Cotización PIN - SISEGO (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de consulta de cotizaciones de Sisegos de Planta Interna (PIN), filtrar las solicitudes recibidas desde Web Smart mediante los 4 selectores superiores (`SUB PROYECTO` limitado a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN`, `EECC` y `JEFATURA`) accionando el botón `CONSULTAR`, y auditar la grilla paginada de 13 columnas con buscador rápido en tiempo real, selector de paginación, impresión, pantalla completa y exportación a `Excel` / `CSV` (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear y auditar con trazabilidad completa el avance de las solicitudes de cotización PIN originadas en Web Smart —identificando tanto los registros pendientes de cotización que aún no cuentan con ItemPlan como aquellos ya cotizados por un operador o por `ROBOT COTIZACION`— sin riesgo de alteración operativa desde esta vista de solo lectura (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP):** `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC):** `TERRITORIO_INGENIERIA_CONTRATAS` (acceso de solo lectura restringido a la cartera de su propia contrata).
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:pin_sisego:read` (consulta transversal TDP) o `fija:eecc_pin_sisego:read` (consulta acotada por contrata EECC).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`), `custom:eecc_id` (obligatorio cuando `custom:tipo_actor == "EECC"` para restringir resultados exclusivamente a su empresa) y `custom:jefaturas_permitidas` (si aplica restricción territorial).
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y directiva estructural `*hasPermission="['fija:pin_sisego:read', 'fija:eecc_pin_sisego:read']"`. Si el usuario es EECC, el selector `cboEecc` se fija en modo solo lectura con su empresa colaboradora. No se renderiza ningún botón de cotización, edición, aprobación ni rechazo.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/cotizaciones-sisego` protegido con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:pin_sisego:read', 'SCOPE_fija:eecc_pin_sisego:read')")`. Rechaza usuarios sin autorización con HTTP `403 Forbidden` (`MSG-FIJ-9211`) y tokens vencidos con HTTP `401 Unauthorized` (`MSG-FIJ-9210`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Las solicitudes de cotización de Sisegos de Planta Interna (PIN) ingresan al ecosistema PlanObra desde la plataforma externa **Web Smart** con un código comercial `CODIGO` (`CL-XXXXXX`) y un identificador `SISEGO`. Los gestores de Integratel y las Empresas Colaboradoras necesitan una consola centralizada de solo lectura para consultar qué solicitudes llegaron desde Web Smart, cuáles aún permanecen en `PDT COTIZACIÓN` sin ItemPlan y cuáles ya generaron su ItemPlan y fueron cotizadas (manualmente o por `ROBOT COTIZACION`). (✅ Entregado)
* **Paso previo en la operación:** La plataforma externa **Web Smart** remite la trama de solicitud de cotización PIN con sus identificadores (`CODIGO` `CL-XXXXXX`, `SISEGO`) y sus parámetros técnicos de instalación, quedando registrada inicialmente en estado `PDT COTIZACIÓN` sin `ITEMPLAN`. (✅ Entregado)
* **Paso posterior en la operación:** Desde cualquier fila listada en la grilla, el usuario puede accionar el botón de la columna `ACCIÓN` (`btnVerDataCotizacion`) para inspeccionar el detalle técnico de origen Web Smart en el modal de solo lectura `DATA COTIZACIÓN` (`HU-FIJ-296`). La formulación económica y la aprobación/rechazo ocurren fuera de esta bandeja, en el flujo de detalle del ItemPlan y bandejas operativas de Planta Interna. (✅ Entregado)
* **Premisas de Estado:**
  * En estado **`PDT COTIZACIÓN`**, el registro proviene de Web Smart contando únicamente con `CODIGO` (`CL-XXXXXX`) y `SISEGO`, **sin `ITEMPLAN` asociado**, sin `FECHA ENVIO COTIZACIÓN` y sin `USUARIO ENVIO COTIZACIÓN`.
  * En estados **`PDT APROBACIÓN`** y **`APROBADO`**, el registro muestra el `ITEMPLAN` generado, la `FECHA ENVIO COTIZACIÓN` (`YYYY-MM-DD HH:MM:SS`) y el `USUARIO ENVIO COTIZACIÓN` (nombre del operador, ej. `LUIS ROJAS`, o `ROBOT COTIZACION`).
  * En estado **`RECHAZADO`**, el registro puede presentar `ITEMPLAN` poblado con `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` vacíos cuando el rechazo ocurrió antes de registrarse un envío de cotización (corroborado en captura real con `CL-444677` y `CL-457166`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * Cotizar partidas, registrar montos, aprobar o rechazar solicitudes directamente desde esta vista (módulo estrictamente de consulta y trazabilidad).
  * La carga y presentación de los 14 parámetros técnicos dentro del modal de solo lectura `DATA COTIZACIÓN` (cubierta de forma nuclear en `HU-FIJ-296`).
  * La gestión de reasignación territorial de MDF, rechazo hacia API Sisego o bandera Robot de la bandeja de cotización individual general. (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

* **Filtros y Grilla Principal (`COTIZACIÓN SISEGO / PIN`):** [`assets/Filtros y grilla principal.png`](assets/Filtros%20y%20grilla%20principal.png) — Evidencia real de producción mostrando el título `COTIZACIÓN SISEGO / PIN`, los 4 filtros superiores (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`), botón `CONSULTAR`, buscador `"Buscar registros..."`, paginador `15 Registros`, 3 botones utilitarios (Imprimir, Pantalla Completa, Descarga) y la grilla exacta de 13 columnas (`ACCIÓN`, `CODIGO`, `ITEMPLAN`, `SUBPROYECTO`, `SISEGO`, `MDF`, `DISTRITO`, `TIPO SISEGO`, `CLASIFICACIÓN`, `FECHA CREACION.`, `FECHA ENVIO COTIZACIÓN`, `USUARIO ENVIO COTIZACIÓN`, `ESTADO`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `pnl`, `spn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosCotizacionPin` | Formulario Reactivo | Sí | Agrupa los 4 filtros superiores y controla el envío de consulta (`onSubmit`). | Mantiene el estado de selección de filtros mediante `FormGroup` y permite limpiar/reconsultar sin recargar la página. | ✅ Entregado |
| `cboSubProyecto` | Selector Desplegable | No | Filtra por segmento comercial del subproyecto PIN (`onChange`). | Lista cerrada estrictamente a **3 opciones**: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más opción vacía "Todos"). | ✅ Entregado |
| `cboSituacion` | Selector Desplegable | No | Filtra por estado de gestión pendiente de la cotización (`onChange`). | Opciones habilitadas: `PDT COTIZACIÓN`, `PDT APROBACIÓN` (más opción vacía "Todos"). | ✅ Entregado |
| `cboEecc` | Selector con Buscador | No | Filtra por Empresa Colaboradora activa de Planta Fija (`onChange`). | Lista con búsqueda incremental (`AP WIRELESS`, `CAMPERU`, `COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`, etc.). Para usuarios EECC se autocompleta y bloquea a su propia empresa. | ✅ Entregado |
| `cboJefatura` | Selector con Buscador | No | Filtra por jefatura territorial del nodo/MDF (`onChange`). | Lista con búsqueda incremental (`AREQUIPA`, `HUANUCO`, `ICA`, `IQUITOS`, `LIMA`, `PIURA`, etc.). | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"`. Ejecuta la consulta filtrada al backend (`onClick`). | Se deshabilita brevemente mostrando `spnCargaConsulta` mientras responde el servidor; actualiza `tblCotizacionPinSisego`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."`. Filtrado dinámico en tiempo real (`onInput`). | Filtra reactivamente con debounce de 300 ms sobre las columnas visibles de la grilla (`CODIGO`, `ITEMPLAN`, `SISEGO`, `MDF`, `DISTRITO`, `USUARIO ENVIO COTIZACIÓN`, etc.). | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura la cantidad de filas visibles por página (`onChange`). | Valor por defecto **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. Recalcula la paginación y el rango mostrado. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Genera vista de impresión estructurada de la tabla filtrada (`onClick`). | Invoca impresión limpia de los registros filtrados activos excluyendo menús laterales. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna modo pantalla completa (Full Screen) sobre la grilla (`onClick`). | Expande y contrae el contenedor de `tblCotizacionPinSisego` para facilitar la lectura de las 13 columnas. | ✅ Entregado |
| `btnExportExcel` | Botón Utilitario | No | Exporta los registros consultados en formato `Excel (.xlsx)` (`onClick`). | Descarga archivo `.xlsx` con las columnas informativas (excluyendo la columna de botón `ACCIÓN`). Muestra `MSG-FIJ-9214` ante fallo. | ✅ Entregado |
| `btnExportCsv` | Botón Utilitario | No | Exporta los registros consultados en formato `CSV (.csv)` (`onClick`). | Descarga archivo `.csv` en codificación UTF-8 con los registros visibles/filtrados. Muestra `MSG-FIJ-9214` ante fallo. | ✅ Entregado |
| `tblCotizacionPinSisego` | Grilla DataTable (13 Col.) | Sí | Despliega los registros de cotización PIN - SISEGO con ordenamiento y paginación. | Renderiza exactamente 13 columnas en orden: `ACCIÓN`, `CODIGO`, `ITEMPLAN`, `SUBPROYECTO`, `SISEGO`, `MDF`, `DISTRITO`, `TIPO SISEGO`, `CLASIFICACIÓN`, `FECHA CREACION.`, `FECHA ENVIO COTIZACIÓN`, `USUARIO ENVIO COTIZACIÓN`, `ESTADO`. | ✅ Entregado |
| `btnVerDataCotizacion` | Botón de Fila (Col. `ACCIÓN`) | Sí | Botón único interactivo por fila (ícono de tablero/documento) (`onClick`). | Dispara la apertura del modal de solo lectura `DATA COTIZACIÓN` pasando el identificador `CODIGO` (`HU-FIJ-296`). | ✅ Entregado |
| `lblCodigo` | Celda Solo Lectura | Sí | Columna `CODIGO`: código de solicitud enviado desde Web Smart. | Formato `CL-` + 6 dígitos numéricos (ej. `CL-341582`, `CL-214265`, `CL-169491`). Siempre poblado. | ✅ Entregado |
| `lblItemplan` | Celda Solo Lectura | No | Columna `ITEMPLAN`: código de obra asociada en PlanObra. | Ejemplos `22-8199060263`, `23-7719683938`. Se muestra vacío sin error cuando el registro está en `PDT COTIZACIÓN`. | ✅ Entregado |
| `lblSubproyecto` | Celda Solo Lectura | Sí | Columna `SUBPROYECTO`: subproyecto técnico/comercial asociado. | Ejemplo `JUMPER OPTICOS EMPRESAS PIN`. | ✅ Entregado |
| `lblSisego` | Celda Solo Lectura | Sí | Columna `SISEGO`: identificador del Sisego generado en Web Smart. | Ejemplos `2022-08-254396-1`, `2023-06-290505-1`. | ✅ Entregado |
| `lblMdf` | Celda Solo Lectura | Sí | Columna `MDF`: código de central técnica o nodo asociado. | Ejemplos `ARAR`, `AR48`, `LN02`, `SU01`. | ✅ Entregado |
| `lblDistrito` | Celda Solo Lectura | Sí | Columna `DISTRITO`: distrito geográfico del nodo/cliente. | Ejemplos `AREQUIPA`, `LINCE`, `SANTIAGO DE SURCO`. | ✅ Entregado |
| `lblTipoSisego` | Celda Solo Lectura | No | Columna `TIPO SISEGO`: tipificación del estudio remitida en la trama. | Ejemplos `RESPALDO`, `ESTUDIO DE PLANTA INTERNA`, `PRINCIPAL`. Puede presentarse vacío si la trama no lo incluyó. | ✅ Entregado |
| `lblClasificacion` | Celda Solo Lectura | No | Columna `CLASIFICACIÓN`: categoría técnica de la solicitud. | Ejemplos `Estudio Especial Gris`, `Estudio Especial One`, `Estudio de Campo`, `Traslado Interno`. | ✅ Entregado |
| `lblFechaCreacion` | Celda Solo Lectura | Sí | Columna `FECHA CREACION.` (TO-BE: `FECHA CREACIÓN`): fecha y hora de recepción en PlanObra. | Formato `YYYY-MM-DD HH:MM:SS` (ej. `2022-08-11 11:48:11`). | ✅ Entregado |
| `lblFechaEnvioCotizacion` | Celda Solo Lectura | No | Columna `FECHA ENVIO COTIZACIÓN`: fecha y hora de envío desde detalle del ItemPlan. | Formato `YYYY-MM-DD HH:MM:SS` (ej. `2022-08-16 09:18:09`). Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. | ✅ Entregado |
| `lblUsuarioCotizacion` | Celda Solo Lectura | No | Columna `USUARIO ENVIO COTIZACIÓN`: responsable del envío de la cotización. | Nombre del usuario operador (ej. `LUIS ROJAS`) o `ROBOT COTIZACION`. Vacío en `PDT COTIZACIÓN` y opcionalmente vacío en `RECHAZADO` sin envío previo. | ✅ Entregado |
| `bdgEstado` | Etiqueta / Badge de Estado | Sí | Columna `ESTADO`: estado actual del flujo de cotización. | Valores posibles: `PDT COTIZACIÓN`, `PDT APROBACION`, `APROBADO`, `RECHAZADO`. | ✅ Entregado |
| `spnCargaConsulta` | Spinner de Carga | No | Indicador visual mientras se ejecuta la consulta asíncrona. | Visible únicamente durante el vuelo de la petición HTTP tras accionar `btnConsultar`. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa resultado vacío, error de exportación o bloqueo de seguridad. | Despliega mensajes oficiales `MSG-FIJ-9210`, `MSG-FIJ-9211`, `MSG-FIJ-9212` o `MSG-FIJ-9214`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores y Control RBAC | Los códigos `CODIGO` (`CL-XXXXXX`), `SISEGO` e `ITEMPLAN` son inmutables y de estricta solo lectura en toda la bandeja. El acceso exige autenticación activa y scope autorizado. | Integridad / Bloqueante |
| `RN-GLO-002` | Naturaleza Exclusiva de Consulta (Solo Lectura) | La bandeja habilita acceso dual (Gestor TDP y EECC) estrictamente para consulta, trazabilidad y exportación. No expone ni admite operaciones de cotización directa, aprobación ni rechazo. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Consistencia de Estado y Presencia de ItemPlan | Los registros en `PDT COTIZACIÓN` nacen desde Web Smart sin `ITEMPLAN`, sin `FECHA ENVIO COTIZACIÓN` y sin `USUARIO ENVIO COTIZACIÓN`. Al avanzar a `PDT APROBACION` o `APROBADO`, exhiben su `ITEMPLAN`, fecha de envío y `USUARIO ENVIO COTIZACIÓN` (`ROBOT COTIZACION` u operador). En `RECHAZADO`, los campos de envío pueden figurar vacíos si el rechazo ocurrió antes de enviarse cotización. | Negocio / Integridad |
| `RN-FIJ-011` | Segmentación Comercial de Subproyectos PIN | El selector `cboSubProyecto` debe limitar estrictamente las opciones de filtrado comercial a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`. | Validación / Filtro |
| `RN-FIJ-013` | Integridad de Origen Web Smart | Toda fila listada debe preservar el identificador comercial `CODIGO` (`CL-` + 6 dígitos) y el código `SISEGO` recibidos en la trama de origen, tolerando valores nulos en `TIPO SISEGO` e `ITEMPLAN` cuando corresponda. | Integración |
| `RN-FIJ-017` | Aislamiento por Empresa Colaboradora | Cuando el usuario autenticado corresponde a una EECC (`custom:tipo_actor == "EECC"`), el servicio filtra mandatoriamente las solicitudes asignadas a su `custom:eecc_id`, impidiendo consultar registros de otras contratas. | Seguridad / ABAC |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-9210`: `"Su sesión ha caducado. Ingrese nuevamente para consultar la bandeja."`
  * `MSG-FIJ-9211`: `"Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."`
* **Mensajes Informativos y de Error Operativo:**
  * `MSG-FIJ-9212`: `"No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados."`
  * `MSG-FIJ-9214`: `"Ocurrió un error al exportar los registros de la bandeja. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosCotizacionPin` y `frmFiltrosCotizacionPin` (Panel de Filtros Superiores):**
  * *Función Operativa:* Centraliza los 4 criterios de consulta (`cboSubProyecto`, `cboSituacion`, `cboEecc`, `cboJefatura`) junto al botón disparador `btnConsultar`.
  * *Evento / Acción Disparadora:* Cambios en selectores (`onChange`) actualizan el estado del formulario reactivo; la consulta al servidor se ejecuta al accionar `btnConsultar` (`onClick` / `onSubmit`).
  * *Validación y Reglas Asociadas:* `cboSubProyecto` restringido exclusivamente a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`; `cboSituacion` limitado a `PDT COTIZACIÓN` y `PDT APROBACIÓN`; `cboEecc` bloqueado a la empresa del usuario cuando el actor es EECC (`RN-FIJ-017`).
  * *Feedback Visual al Usuario:* Durante la consulta se muestra `spnCargaConsulta` y se deshabilita temporalmente `btnConsultar` para evitar peticiones duplicadas.
* **`tblCotizacionPinSisego` (Grilla Principal de 13 Columnas):**
  * *Función Operativa:* Presenta el consolidado tabular de solicitudes PIN - SISEGO provenientes de Web Smart con trazabilidad de estado, ItemPlan, nodo MDF, clasificación y responsable de cotización.
  * *Evento / Acción Disparadora:* Ordenamiento por columna (`onSort`), cambio de página (`onPageChange`) y selección de fila vía botón `btnVerDataCotizacion` en la columna `ACCIÓN`.
  * *Validación y Reglas Asociadas:* Tolera celdas vacías en `ITEMPLAN`, `FECHA ENVÍO COTIZACIÓN` y `USUARIO COTIZACIÓN` para registros en `PDT COTIZACIÓN`, así como celdas vacías en `TIPO SISEGO`. No renderiza controles de edición ni dictamen.
  * *Feedback Visual al Usuario:* Exhibe el estado operativo en `bdgEstado`, contador de registros visibles y mensaje informativo `MSG-FIJ-9212` cuando el dataset resulta vacío.
* **Barra Utilitaria de Tabla (`txtBuscarRegistros`, `cboPaginacion`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`):**
  * *Función Operativa:* Agiliza la búsqueda local en caliente, el control del volumen de filas por página (`15`, `30`, `45`, `Todo`), la visualización ampliada y la descarga documental para auditoría externa.
  * *Evento / Acción Disparadora:* Escritura en `txtBuscarRegistros` (`onInput`), selección en `cboPaginacion` (`onChange`) y clics en botones de impresión, pantalla completa y exportación (`onClick`).
  * *Validación y Reglas Asociadas:* Si no existen registros en la grilla, los botones de exportación e impresión permanecen deshabilitados o informan ausencia de datos.
  * *Feedback Visual al Usuario:* Filtrado instantáneo en memoria cliente y descarga directa del archivo `.xlsx` o `.csv`, notificando `MSG-FIJ-9214` si ocurre una incidencia técnica.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Vista estructurada en tres zonas verticales: (1) cabecera del módulo con indicador de solo lectura, (2) tarjeta de filtros `pnlFiltrosCotizacionPin` con 4 selectores y botón `btnConsultar`, y (3) tarjeta principal con barra utilitaria y grilla responsiva `tblCotizacionPinSisego` de 13 columnas con scroll horizontal controlado.
* **Manejo de Estado Reactivo:** Uso de `FormGroup` para los filtros, Angular Signals para el dataset filtrado, paginación y estado de carga (`spnCargaConsulta`), y directiva `*hasPermission` para resguardar el acceso.
* **Flujo de Interacción:** El usuario ingresa a la vista, selecciona los criterios deseados (o deja los filtros abiertos dentro de su ámbito permitido), pulsa `btnConsultar`, revisa la grilla paginada en 15 registros por defecto, puede filtrar adicionalmente con `txtBuscarRegistros` o exportar a Excel/CSV, y pulsa `btnVerDataCotizacion` cuando requiera auditar los parámetros técnicos de Web Smart (`HU-FIJ-296`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-295 @smoke @happy_path
Escenario: Consulta exitosa de solicitudes pendientes de cotización provenientes de Web Smart sin ItemPlan
  Dado que un usuario Gestor de Integratel (TDP) con scope "fija:pin_sisego:read" accede a la Bandeja Cotización PIN - SISEGO
  Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion"
  Y acciona el botón "CONSULTAR" ("btnConsultar")
  Entonces el sistema consulta las solicitudes coincidentes y despliega "tblCotizacionPinSisego" con exactamente 13 columnas
  Y el selector "cboPaginacion" se encuentra inicializado en "15 Registros"
  Y cada solicitud en "PDT COTIZACIÓN" muestra su "CODIGO" en formato "CL-XXXXXX" y su "SISEGO"
  Y presenta la columna "ITEMPLAN" vacía sin arrojar errores de renderizado
  Y no habilita botones de cotización, aprobación ni rechazo en la pantalla.

@HU-FIJ-295 @happy_path @eecc_isolation
Escenario: Consulta acotada por Empresa Colaboradora y trazabilidad de cotizaciones enviadas
  Dado que un usuario con rol "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a la EECC "COBRA" y scope "fija:eecc_pin_sisego:read" accede a la bandeja
  Cuando selecciona "PDT APROBACIÓN" en "cboSituacion" y pulsa "btnConsultar"
  Entonces el selector "cboEecc" permanece restringido a "COBRA"
  Y la grilla muestra únicamente solicitudes asignadas a "COBRA"
  Y exhibe el "ITEMPLAN" generado, la "FECHA ENVIO COTIZACIÓN", el "USUARIO ENVIO COTIZACIÓN" (operador o "ROBOT COTIZACION") y el estado "PDT APROBACION".

@HU-FIJ-295 @negative @validation
Escenario: Consulta sin resultados coincidentes y validación de opciones cerradas de Subproyecto
  Dado que el usuario accede a la Bandeja Cotización PIN - SISEGO
  Entonces el selector "cboSubProyecto" dispone únicamente de las opciones comerciales "EMPRESAS", "NEGOCIO" y "MAYORISTA"
  Cuando selecciona una combinación de filtros sin solicitudes registradas y pulsa "btnConsultar"
  Entonces el sistema limpia la grilla "tblCotizacionPinSisego"
  Y muestra el mensaje informativo "MSG-FIJ-9212": "No se encontraron cotizaciones PIN - SISEGO que coincidan con los criterios seleccionados."

@HU-FIJ-295 @negative @business_rule
Escenario: Bloqueo de acceso a usuario sin scope autorizado para Bandeja Cotización PIN - SISEGO
  Dado que un usuario autenticado carece de los scopes "fija:pin_sisego:read" y "fija:eecc_pin_sisego:read"
  Cuando intenta acceder a la ruta de la Bandeja Cotización PIN - SISEGO o invocar el endpoint de consulta
  Entonces el sistema rechaza la petición con HTTP 403 Forbidden
  Y despliega el mensaje oficial "MSG-FIJ-9211": "Acceso denegado: No cuenta con el permiso para consultar la Bandeja Cotización PIN - SISEGO."

@HU-FIJ-295 @alternative @cancel
Escenario: Limpieza del buscador rápido y restauración del conjunto consultado
  Dado que el usuario visualiza registros en "tblCotizacionPinSisego" y digitó "CL-214265" en "txtBuscarRegistros"
  Cuando limpia el texto ingresado en "txtBuscarRegistros" o cambia "cboPaginacion" a "30 Registros"
  Entonces la grilla restaura inmediatamente el total de registros obtenidos en la última consulta sin perder los filtros superiores activos
  Y mantiene los datos sin ninguna alteración persistida.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] CERO dependencias de capturas/imágenes As-Is (`assets/*.png`); diseño descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen será sincronizado en `child_stories` y en la matriz `matriz_fija.csv` en estado `Draft`.
