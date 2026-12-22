---
id: "HU-FIJ-039"
title: "Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
legacy_reference:
  route: "/bandejaCotizacionRed"
  route_alias: "/getBandejaCotizacionRed"
  permission_db_id: 432
  endpoint: "controllers/cf_cotizacion/C_bandeja_consulta_cotizacion_red.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-039`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACIONRED`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-039` (✅ Entregado)
* **Título de la Historia:** Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Consulta Cotización de Red (`BANDEJA CONSULTA COTIZACION DE RED`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ingresar a la bandeja de solo lectura `BANDEJA CONSULTA COTIZACION DE RED` con carga inicial automática sobre el rango de fechas preestablecido (`FECHA INICIO` y `FECHA FIN`), aplicar los 7 filtros literales (incluyendo la cascada `PROYECTO` → `SUBPROYECTO` y las 6 opciones exactas de `SITUACIÓN`) mediante `CONSULTAR`, visualizar la grilla de 15 columnas garantizando la corrección TO-BE de **`USUARIO COTIZACION`** (exclusivamente el usuario EECC que envió la cotización), y operar el buscador `"Buscar registros..."`, paginación (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries`, impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)` (✅ Entregado)
* **Valor / Beneficio (Para):** Dar visibilidad y trazabilidad integral al ciclo de cotización de red de Planta Fija desde el envío a la EECC hasta su aprobación, devolución o cancelación, diferenciando con precisión `COTIZADO` de `PDT. VALIDAR` y garantizando la atribución exacta de autoría EECC sin riesgo de mutación operativa (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP — Consulta Transversal):** `DESPLIEGUE_APAGADOS_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC — Consulta Acotada):** `TERRITORIO_INGENIERIA_CONTRATAS`.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_cotizacion_red:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_cotizacion_red:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (mandatorio cuando `custom:tipo_actor == "EECC"` para restringir la consulta estrictamente a su propia empresa colaboradora).
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y `*hasPermission="['fija:consulta_cotizacion_red:read', 'fija:eecc_consulta_cotizacion_red:read', 'fija:admin:soporte']"`. En sesión EECC el selector `cboEmpresaColaboradora` queda fijado en solo lectura a su empresa. No renderiza controles de cotización, aprobación, devolución ni cancelación.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-red/consulta` y `GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` protegidos con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:consulta_cotizacion_red:read', 'SCOPE_fija:eecc_consulta_cotizacion_red:read', 'SCOPE_fija:admin:soporte')")`, resolviendo en servidor la regla TO-BE de `USUARIO COTIZACION` = usuario EECC que ejecutó el envío formal a validación. Retorna HTTP `401` (`MSG-GLO-001`) y HTTP `403` (`MSG-GLO-002`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Las cotizaciones de red de Planta Fija transitan entre los módulos *Registro Cotización Red* y *Validar Cotización Red* atravesando 6 situaciones exactas: `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` (rollback) y `CANCELAR COTIZACION` (rechazo). En el sistema actual (AS-IS) existe un defecto crítico corroborado en pantalla real: los registros en `PDT. VALIDAR` llegan con `USUARIO COTIZACION` y `FECHA COTIZACION` vacíos, y al pasar por gestión/aprobación la columna `USUARIO COTIZACION` muestra erróneamente al usuario Gestor TDP (ej. `ZANACLETO`, `JSANTACRUZ`, `CPURISACA`, `VTAMAY`, `MHEREDIA`) en lugar del usuario EECC que efectivamente envió la cotización (ej. `BRIGITTE ANELY SOTO MEZA`). Esta historia formaliza la consola de consulta TO-BE con carga inicial automática, filtros en cascada y corrección definitiva de la atribución de autoría EECC al momento del envío a validación. (✅ Entregado)
* **Paso previo en la operación:** Un Gestor TDP deriva un ItemPlan en *Registro Cotización Red* (`PDT. COTIZAR`), la EECC registra montos/partidas y evidencia (`COTIZADO`) y la envía a validación (`PDT. VALIDAR`), donde el Gestor TDP la aprueba (`APROBADO`), devuelve (`DEVUELTO`) o rechaza (`CANCELAR COTIZACION`). (✅ Entregado)
* **Paso posterior en la operación:** Desde cualquier fila de la grilla de 15 columnas, el operador puede abrir la evidencia adjunta (a partir de `COTIZADO`) o el modal `"Historial de acciones"` (en todos los estados), cubiertos en `HU-FIJ-299`. (✅ Entregado)
* **Premisas de Estado y Ciclo de 6 Situaciones:**
  * **Carga inicial predeterminada:** Al ingresar, carga automáticamente los registros dentro del rango preestablecido (`FECHA INICIO` y `FECHA FIN`) sin pulsar `CONSULTAR`.
  * **`PDT. COTIZAR`:** Montos en `0.00` o monto flash/referencial heredado; `USUARIO COTIZACION` y `FECHA COTIZACION` vacías; en `ACCIONES` solo se muestra el botón de historial.
  * **`COTIZADO`:** La EECC ya registró montos (`> 0` o jalados por partidas) y cargó el archivo de evidencia, **pero aún no envió la cotización al Gestor TDP** (no figura aún en *Validar Cotización Red*).
  * **`PDT. VALIDAR`:** La EECC envió formalmente la cotización a *Validar Cotización Red*; dispara y actualiza **`USUARIO COTIZACION`** (exclusivamente usuario EECC) y **`FECHA COTIZACION`** (manteniéndose coherente tras eventuales reenvíos luego de `DEVUELTO`).
  * **`APROBADO` / `DEVUELTO` (rollback) / `CANCELAR COTIZACION` (rechazo):** Reflejan el dictamen del Gestor TDP manteniendo el registro solo lectura. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La descarga en archivo `.zip` de las evidencias subidas por la EECC y la tabla de 4 columnas del modal `"Historial de acciones"` (cubiertas de forma nuclear en `HU-FIJ-299`).
  * Acciones de cotizar, enviar, aprobar, devolver o rechazar (corresponden a *Registro Cotización Red* y *Validar Cotización Red*). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Filtros y Grilla Principal | [Filtros y grilla principal.png](assets/Filtros%20y%20grilla%20principal.png) | Corrobora título `BANDEJA CONSULTA COTIZACION DE RED`, los 7 filtros en 2 filas (`SITUACION` / `Seleccionar Tipo`, `ITEMPLAN` / `Itemplan`, `EMPRESA COLABORADORA` / `TODAS`, `Proyecto` / `Seleccionar Proyecto`, `SubProyecto` / `Seleccionar SubProyecto`, `FECHA INICIO` ej. `01/01/2026`, `FECHA FIN` ej. `21/12/2026`), botón `CONSULTAR`, buscador `"Buscar registros..."`, paginador `15 Registros`, 3 utilitarios (Imprimir, Pantalla Completa, Descarga) y las columnas `ACCIONES` a `ESTADO PLAN` con montos formateados con separador de miles `,` y 2 decimales `.` (ej. `55.20` + `13,895.59` = `13,950.79`). |
| Columnas Finales y Brecha `USUARIO COTIZACION` | [Campos.png](assets/Campos.png) | Corrobora el extremo final de las 15 columnas (`MONTO MO` hasta `FECHA COTIZACION`, incluyendo `FECHA CREACION` en formato `dd/mm/aaaa`) y evidencia la incidencia As-Is: registros en `PDT. VALIDAR` aparecen con `USUARIO COTIZACION` y `FECHA COTIZACION` vacíos, mientras registros en `APROBADO` exhiben usuarios Gestores TDP (`ZANACLETO`, `JSANTACRUZ`, `CPURISACA`, `VTAMAY`, `MHEREDIA`), confirmando la regla correctiva To-Be. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `dtp`, `pnl`, `spn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosConsultaCotizacionRed` | Formulario Reactivo | Sí | Agrupa los 7 filtros superiores literales y valida el rango de fechas (`onSubmit`). | Dispara carga inicial automática al montar la vista usando `dtpFechaInicio` y `dtpFechaFin` precargados. | ✅ Entregado |
| `cboSituacion` | Selector con Buscador | No | Filtro literal As-Is `SITUACION` (To-Be: `SITUACIÓN`), placeholder `Seleccionar Tipo` (`onChange`). | **6 opciones exactas:** `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`. | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ITEMPLAN`, placeholder `Itemplan` (`onInput`). | Búsqueda puntual por código identificador del ItemPlan (ej. `26-9999699704`). | ✅ Entregado |
| `cboEmpresaColaboradora` | Selector con Buscador | No | Filtro literal `EMPRESA COLABORADORA`, placeholder `TODAS` (`onChange`). | Lista EECC de Planta Fija (ej. `COBRA`, `COMFICA`, `LARI`, `TECHTRONIC`, `DOMINION`). En sesión EECC se fija y bloquea a su propia empresa (`RN-FIJ-018`). | ✅ Entregado |
| `cboProyecto` | Selector con Buscador | No | Filtro literal As-Is `Proyecto` (To-Be: `PROYECTO`), placeholder `Seleccionar Proyecto` (`onChange`). | Lista proyectos de Planta Fija y dispara carga asíncrona en cascada sobre `cboSubProyecto` (`RN-FIJ-020`). | ✅ Entregado |
| `cboSubProyecto` | Selector Dependiente | No | Filtro literal As-Is `SubProyecto` (To-Be: `SUBPROYECTO`), placeholder `Seleccionar SubProyecto` (`onChange`). | Filtra dinámicamente los subproyectos correspondientes al `cboProyecto` elegido. Emite `MSG-FIJ-070` si falla la carga. | ✅ Entregado |
| `dtpFechaInicio` | Selector de Fecha | Sí | Filtro literal `FECHA INICIO`, formato `dd/mm/aaaa` (`onChange`). | Precargado por defecto (ej. `01/01/2026`). Bloquea fechas futuras (`MSG-FIJ-065`) y valida `<= dtpFechaFin` (`MSG-FIJ-066`). | ✅ Entregado |
| `dtpFechaFin` | Selector de Fecha | Sí | Filtro literal `FECHA FIN`, formato `dd/mm/aaaa` (`onChange`). | Precargado por defecto con la fecha actual de consulta (ej. `21/12/2026`). Bloquea fechas futuras (`MSG-FIJ-065`) y valida `>= dtpFechaInicio` (`MSG-FIJ-066`). | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"` (`onClick`). | Valida coherencia de fechas, muestra `spnCargaConsulta` y refresca `tblConsultaCotizacionRed`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en tiempo real (debounce 300 ms) sobre las columnas visibles de la tabla. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas por página (`onChange`). | Por defecto **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Abre la vista de impresión del navegador sobre la grilla (`onClick`). | Excluye menús laterales y columna de botones. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de las 15 columnas. | ✅ Entregado |
| `btnExportExcel` | Botón Utilitario | No | Exporta la tabla filtrada en formato `Excel (.xlsx)` (`onClick`). | Descarga planilla `.xlsx` con los registros filtrados activos. | ✅ Entregado |
| `btnExportCsv` | Botón Utilitario | No | Exporta la tabla filtrada en formato `CSV (.csv)` (`onClick`). | Descarga archivo `.csv` UTF-8 con los registros filtrados activos. | ✅ Entregado |
| `tblConsultaCotizacionRed` | Grilla DataTable (15 Col.) | Sí | Despliega las 15 columnas exactas con ordenamiento, pie `Showing X to Y of Z entries` y paginación numérica. | Columnas en orden exacto (literales As-Is sin tilde en `SITUACION`, `FECHA CREACION`, `USUARIO COTIZACION`, `FECHA COTIZACION`; normalizar tildes en To-Be): `ACCIONES`, `SITUACION`, `ITEMPLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL`, `PROYECTO`, `SUBPROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA CREACION`, `USUARIO COTIZACION`, `FECHA COTIZACION`. | ✅ Entregado |
| `btnVerHistorial` | Botón de Fila (Col. `ACCIONES`) | Sí | Primera acción de fila: consulta de historial/log (`onClick`). | Visible en **todos los estados** (incluido `PDT. COTIZAR`). Abre modal `"Historial de acciones"` (`HU-FIJ-299`). | ✅ Entregado |
| `btnVerEvidencia` | Botón de Fila (Col. `ACCIONES`) | Condicional | Segunda acción de fila: descarga en `.zip` de evidencias de cotización (`onClick`). | Visible únicamente en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION`; **oculto en `PDT. COTIZAR`**. Delega la descarga controlada en `.zip` a `HU-FIJ-299`. | ✅ Entregado |
| `bdgSituacion` | Badge de Estado | Sí | Columna `SITUACION` (`PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`). | Diferencia claramente `COTIZADO` de `PDT. VALIDAR`. | ✅ Entregado |
| `lblMontoMo` / `lblMontoMat` / `lblMontoTotal` | Celdas Moneda | Sí | Columnas `MONTO MO`, `MONTO MAT` y `MONTO TOTAL`. | Formato numérico con separador de miles `,` y 2 decimales `.` (ej. `55.20` + `13,895.59` = `13,950.79`). `MONTO TOTAL` = `MONTO MO` + `MONTO MAT` (`RN-FIJ-019`); en `PDT. COTIZAR` pueden mostrar `0.00` o monto flash/referencial heredado. | ✅ Entregado |
| `lblEstadoPlan` | Celda Estado | Sí | Columna `ESTADO PLAN`: ej. `PRE REGISTRO`, `CANCELADO`, `CERTIFICADO`, `EN OBRA`, `TERMINADO`. | Estado operativo general del ItemPlan, independiente de `SITUACION`. | ✅ Entregado |
| `lblFechaCreacion` | Celda Fecha | Sí | Columna `FECHA CREACION`: formato `dd/mm/aaaa` (ej. `30/01/2026`, `18/12/2026`). | Valor solo lectura. | ✅ Entregado |
| `lblUsuarioCotizacion` | Celda Solo Lectura (Corrección TO-BE) | No | Columna `USUARIO COTIZACION`. | **Regla TO-BE (`RN-FIJ-018`):** se pobla exactamente al enviar formalmente la EECC a validación (`PDT. VALIDAR`) mostrando **exclusivamente al usuario de la EECC** (coherente en `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` y tras reenvíos); corrige el defecto As-Is donde queda vacío en `PDT. VALIDAR` y muestra al Gestor TDP en `APROBADO`. Vacío en `PDT. COTIZAR` y `COTIZADO`. | ✅ Entregado |
| `lblFechaCotizacion` | Celda Fecha | No | Columna `FECHA COTIZACION`: formato `dd/mm/aaaa` (ej. `27/07/2026`). | Registrada exactamente al ejecutar el envío formal de la EECC hacia validación (`PDT. VALIDAR`). Vacío en `PDT. COTIZAR` y `COTIZADO`. | ✅ Entregado |
| `lblPieRegistros` | Etiqueta Pie de Grilla | Sí | Muestra contador `Showing X to Y of Z entries` y paginación numérica. | Recalcula dinámicamente al filtrar o cambiar `cboPaginacion`. | ✅ Entregado |
| `spnCargaConsulta` | Spinner de Carga | No | Indicador durante la carga inicial y consultas filtradas. | Activo mientras responde el backend. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Muestra validaciones de fechas, error de cascada o ausencia de datos. | Despliega `MSG-FIJ-065`, `MSG-FIJ-066`, `MSG-FIJ-068`, `MSG-FIJ-070`, `MSG-FIJ-077`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Dual (Solo Lectura) | Acceso habilitado a perfiles TDP (`fija:consulta_cotizacion_red:read`) y EECC (`fija:eecc_consulta_cotizacion_red:read`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad de Auditoría y Trazabilidad | Preserva sin alteración la trazabilidad del ciclo de 6 estados reflejado en la grilla y en el historial. | Auditoría |
| `RN-FIJ-001` | Distinción de `SITUACIÓN` (6 Estados) y `ESTADO PLAN` | Separa `COTIZADO` (EECC cargó montos y archivo pero aún no envió al Gestor TDP) de `PDT. VALIDAR` (enviado formalmente a *Validar Cotización Red*) y expone `DEVUELTO` como rollback y `CANCELAR COTIZACION` como rechazo. | Negocio / Integridad |
| `RN-FIJ-002` | Visualización de Montos Referenciales y Cotizados | En `PDT. COTIZAR` muestra `0.00` o monto flash/referencial heredado; a partir de `COTIZADO` muestra los importes registrados por la EECC (`> 0` o por partidas). | Negocio |
| `RN-FIJ-017` | Carácter Estrictamente No Mutacional | Prohíbe cotizar, aprobar, devolver o rechazar desde esta consola. | Seguridad / Bloqueante |
| `RN-FIJ-018` | Aislamiento EECC y Corrección TO-BE de `USUARIO COTIZACION` | En sesión EECC filtra por `custom:eecc_id`. En TO-BE, `USUARIO COTIZACION` y `FECHA COTIZACION` se disparan exactamente al envío formal de la EECC a validación y muestran **exclusivamente al usuario EECC** del último envío (incluso tras devoluciones `DEVUELTO`), nunca al Gestor TDP. | Corrección TO-BE / ABAC |
| `RN-FIJ-019` | Integridad de Sumatoria Presupuestal | `MONTO TOTAL` debe equivaler exactamente a `MONTO MO` + `MONTO MAT`. | Integridad |
| `RN-FIJ-020` | Carga Inicial Automática y Cascada `PROYECTO` → `SUBPROYECTO` | Carga automática inicial por rango de fechas (`FECHA INICIO` y `FECHA FIN` no futuras y `FECHA INICIO <= FECHA FIN`) y filtrado dinámico de `cboSubProyecto` al cambiar `cboProyecto`. | Validación / UX |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-FIJ-068`  
  *Texto oficial:* `"Consulta de cotizaciones de Red Fija completada con éxito."`
* **Mensajes de Validación y Bloqueo:**
  * `MSG-GLO-001`: `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."`
  * `MSG-GLO-002`: `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."`
  * `MSG-FIJ-065`: `"No se permiten fechas futuras."`
  * `MSG-FIJ-066`: `"La fecha inicio no puede ser mayor a la fecha fin."`
  * `MSG-FIJ-070`: `"No se pudo obtener los subproyectos."`
  * `MSG-FIJ-077`: `"No se encontraron cotizaciones de red que coincidan con los filtros seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de columnas y comportamientos.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosConsultaCotizacionRed` y `frmFiltrosConsultaCotizacionRed` (Panel de 7 Filtros + `CONSULTAR`):**
  * *Función Operativa:* Gestiona los 7 filtros literales (`cboSituacion`, `txtItemplan`, `cboEmpresaColaboradora`, `cboProyecto`, `cboSubProyecto` dependiente, `dtpFechaInicio`, `dtpFechaFin`) y el botón `btnConsultar`.
  * *Evento / Acción Disparadora:* `onInit` dispara automáticamente la carga del rango precargado; `onChange` en `cboProyecto` actualiza `cboSubProyecto`; `onClick` en `btnConsultar` re-ejecuta la búsqueda.
  * *Validación y Reglas Asociadas:* Valida `dtpFechaInicio <= dtpFechaFin` (`MSG-FIJ-066`), prohíbe fechas futuras (`MSG-FIJ-065`) y fija `cboEmpresaColaboradora` en sesiones EECC (`RN-FIJ-018`).
  * *Feedback Visual al Usuario:* Spinner `spnCargaConsulta` durante el refresco y notificaciones `tstNotificacionAlerta` ante fechas inválidas o fallo de cascada.
* **`tblConsultaCotizacionRed` (Grilla de 15 Columnas) y Controles Utilitarios:**
  * *Función Operativa:* Presenta las 15 columnas exactas con visibilidad condicional de `btnVerEvidencia` (oculto en `PDT. COTIZAR`, visible desde `COTIZADO`) y visibilidad permanente de `btnVerHistorial`, más `txtBuscarRegistros`, `cboPaginacion` (`15 Registros` por defecto, `30`, `45`, `Todo`), `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv` y pie `Showing X to Y of Z entries`.
  * *Evento / Acción Disparadora:* `onInput` en `txtBuscarRegistros`, `onChange` en `cboPaginacion` y `onClick` en botones utilitarios o de fila.
  * *Validación y Reglas Asociadas:* Garantiza la exhibición exclusiva del usuario EECC en `lblUsuarioCotizacion` (corrección TO-BE) y `MONTO TOTAL = MONTO MO + MONTO MAT`.
  * *Feedback Visual al Usuario:* Badges por situación en `bdgSituacion`, contador `lblPieRegistros` actualizado en tiempo real y descarga inmediata `.xlsx`/`.csv`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página titulada `BANDEJA CONSULTA COTIZACION DE RED` con (1) panel superior de 7 filtros y botón `CONSULTAR`, y (2) tarjeta principal con barra utilitaria, grilla responsiva de 15 columnas y pie `Showing X to Y of Z entries`.
* **Manejo de Estado Reactivo:** `FormGroup` con suscripción reactiva `valueChanges` en `cboProyecto` para poblar `cboSubProyecto`, validadores de rango de fechas, Angular Signals para carga automática inicial, búsqueda rápida y paginación, y directiva `*hasPermission`.
* **Flujo de Interacción:** Al abrir la vista, el usuario ve inmediatamente los registros del rango de fechas predeterminado; puede refinar seleccionando cualquiera de los 7 filtros y pulsando `CONSULTAR`, filtrar localmente con `"Buscar registros..."`, exportar a Excel/CSV o accionar los botones de la columna `ACCIONES` (`HU-FIJ-299`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-039 @smoke @happy_path
Escenario: Carga inicial automática, cascada PROYECTO -> SUBPROYECTO y grilla de 15 columnas
  Dado que un Gestor TDP o usuario EECC autenticado con scope autorizado ingresa a "BANDEJA CONSULTA COTIZACION DE RED"
  Entonces el sistema carga automáticamente "tblConsultaCotizacionRed" con las 15 columnas exactas para el rango "dtpFechaInicio" y "dtpFechaFin" predeterminado sin pulsar "btnConsultar"
  Cuando selecciona un proyecto en "cboProyecto"
  Entonces "cboSubProyecto" filtra dinámicamente los subproyectos correspondientes a ese proyecto
  Cuando selecciona "PDT. VALIDAR" en "cboSituacion" y pulsa "btnConsultar"
  Entonces la grilla se actualiza paginada en "15 Registros" por defecto mostrando el pie "Showing X to Y of Z entries" y controles de impresión, pantalla completa, Excel y CSV.

@HU-FIJ-039 @happy_path @to_be_fix
Escenario: Corrección TO-BE de USUARIO COTIZACION tras envío inicial y reenvío posterior a devolución
  Dado que un Gestor TDP derivó un ItemPlan a la EECC y posteriormente ejecutó una devolución ("DEVUELTO")
  Cuando un usuario de la EECC vuelve a enviar formalmente la cotización a validación ("PDT. VALIDAR")
  Entonces en "tblConsultaCotizacionRed" la columna "USUARIO COTIZACION" muestra exclusivamente el nombre del usuario de la EECC que ejecutó el envío y nunca al Gestor TDP
  Y "FECHA COTIZACION" refleja la fecha exacta de dicho envío formal.

@HU-FIJ-039 @negative @validation
Escenario: Bloqueo de consulta por rango de fechas inconsistente o fecha futura
  Dado que el usuario ingresa en "dtpFechaInicio" una fecha posterior a "dtpFechaFin"
  Cuando acciona "btnConsultar"
  Entonces el sistema bloquea la petición y muestra el mensaje "MSG-FIJ-066": "La fecha inicio no puede ser mayor a la fecha fin."
  Cuando ingresa una fecha futura en "dtpFechaFin"
  Entonces el sistema emite la advertencia "MSG-FIJ-065": "No se permiten fechas futuras."

@HU-FIJ-039 @negative @business_rule
Escenario: Aislamiento ABAC por Empresa Colaboradora y distinción entre PDT. COTIZAR y COTIZADO
  Dado que un usuario EECC consulta la bandeja
  Entonces "cboEmpresaColaboradora" queda fijado a su propia empresa y solo visualiza sus expedientes
  Y para una fila en "PDT. COTIZAR" la columna "ACCIONES" oculta "btnVerEvidencia" y deja vacías "USUARIO COTIZACION" y "FECHA COTIZACION"
  Y para una fila en "COTIZADO" la columna "ACCIONES" habilita "btnVerEvidencia" aunque aún no haya sido enviada a validación.

@HU-FIJ-039 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando el conjunto filtrado sin mutar registros
  Dado que el usuario filtró localmente la grilla escribiendo un código en "txtBuscarRegistros"
  Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
  Entonces la grilla restaura de inmediato todos los registros de la consulta vigente manteniendo el carácter estrictamente de solo lectura.
```

---

## 🔍 Checklist Poka-Yoke del Borrador Generado

- [x] NO se modificó ni tocó ningún archivo en `05_historias/`.
- [x] La microhistoria representa una única capacidad operativa independiente (INVEST).
- [x] Cero menciones a controladores PHP, métodos físicos o SQL en la narrativa funcional.
- [x] El rol `Como` proviene de los perfiles oficiales SSOT del dominio.
- [x] Se especificó el perfilamiento de seguridad mediante Scopes OAuth2 y atributos ABAC.
- [x] Todos los mensajes fueron verificados contra el catálogo SSOT para evitar duplicidades.
- [x] Evidencias visuales As-Is contrastadas y enlazadas de forma estrictamente relativa en la Sección 2.1; diseño funcional To-Be descrito exhaustivamente.
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `dtp`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-039` en estado `Draft`.
