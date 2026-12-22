---
id: "HU-FIJ-039"
title: "Especificación Funcional: Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACIONRED"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md"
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
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-039 — Especificación Funcional: Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `BANDEJA CONSULTA COTIZACION DE RED` (`/bandejaCotizacionRed`)  
> **Flujo Origen:** [`FL-FIJ-RT-BANDEJACOTIZACIONRED`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-039.md](HU-FIJ-039.md) | [HU-FIJ-039-tecnica.md](HU-FIJ-039-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) con consulta transversal o Empresa Colaboradora (EECC) con consulta acotada a su propia contrata,
* **Quiero:** Ingresar a la bandeja de solo lectura `BANDEJA CONSULTA COTIZACION DE RED` con carga inicial automática sobre el rango de fechas preestablecido (`FECHA INICIO` y `FECHA FIN`), aplicar los 7 filtros literales (incluyendo la cascada `PROYECTO` → `SUBPROYECTO` y las 6 opciones exactas de `SITUACIÓN`) mediante `CONSULTAR`, visualizar la grilla de 15 columnas garantizando la corrección TO-BE de **`USUARIO COTIZACION`** (exclusivamente el usuario EECC que envió la cotización), y operar el buscador `"Buscar registros..."`, paginación (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries`, impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Dar visibilidad y trazabilidad integral al ciclo de cotización de red de Planta Fija desde el envío a la EECC hasta su aprobación, devolución o cancelación, diferenciando con precisión `COTIZADO` de `PDT. VALIDAR` y garantizando la atribución exacta de autoría EECC sin riesgo de mutación operativa.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo, Ciclo de 6 Situaciones y Corrección TO-BE

Las cotizaciones de red de Planta Fija transitan entre los módulos *Registro Cotización Red* y *Validar Cotización Red* atravesando exactamente **6 situaciones operativas**: `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` (rollback) y `CANCELAR COTIZACION` (rechazo).

En la operación actual (AS-IS) se corroboró en pantalla real un defecto crítico de atribución de autoría: los registros en `PDT. VALIDAR` aparecen con `USUARIO COTIZACION` y `FECHA COTIZACION` vacíos, y al avanzar a `APROBADO` la columna `USUARIO COTIZACION` muestra erróneamente al Gestor TDP (ej. `ZANACLETO`, `JSANTACRUZ`, `CPURISACA`, `VTAMAY`, `MHEREDIA`) en lugar del usuario de la Empresa Colaboradora (EECC) que realizó y envió formalmente la cotización (ej. `BRIGITTE ANELY SOTO MEZA`). Esta historia formaliza la consola de consulta TO-BE de solo lectura con carga inicial automática, 7 filtros en cascada y corrección definitiva de `USUARIO COTIZACION` y `FECHA COTIZACION`.

* **Comportamiento Funcional por Situación (Ciclo de 6 Estados):**
  * **Carga inicial automática predeterminada:** Al ingresar a la pantalla, el sistema ejecuta automáticamente la consulta con el rango preestablecido en `FECHA INICIO` y `FECHA FIN` sin requerir pulsar previamente el botón principal `CONSULTAR`.
  * **`PDT. COTIZAR`:** El Gestor TDP derivó el ItemPlan a la EECC. Los montos muestran `0.00` o un monto flash/referencial heredado; `USUARIO COTIZACION` y `FECHA COTIZACION` permanecen vacías. En la columna `ACCIONES` únicamente se habilita el control de consulta de historial (`btnVerHistorial`), ocultando el control de descarga de evidencias (`btnVerEvidencia`).
  * **`COTIZADO`:** La EECC registró montos (`> 0` o jalados automáticamente desde partidas) y adjuntó su archivo de sustento, **pero aún no ha enviado formalmente la cotización al Gestor TDP** (no aparece todavía en *Validar Cotización Red*). En `ACCIONES` se habilita `btnVerEvidencia` junto a `btnVerHistorial`; `USUARIO COTIZACION` y `FECHA COTIZACION` permanecen vacías hasta el envío formal.
  * **`PDT. VALIDAR`:** La EECC envió formalmente la cotización a *Validar Cotización Red*. Este evento dispara y actualiza **`USUARIO COTIZACION`** (exclusivamente el usuario EECC) y **`FECHA COTIZACION`** (manteniéndose coherente tras eventuales reenvíos luego de `DEVUELTO`). Ambos controles de `ACCIONES` permanecen habilitados.
  * **`APROBADO` / `DEVUELTO` (rollback) / `CANCELAR COTIZACION` (rechazo):** Reflejan el dictamen emitido por el Gestor TDP en *Validar Cotización Red*, conservando el registro en modo estrictamente de solo lectura, con ambos controles de `ACCIONES` disponibles y preservando en `USUARIO COTIZACION` al último usuario EECC que envió la cotización.
* **Dentro del Alcance:**
  * Acceso dual de solo lectura (Gestor TDP transversal y EECC acotada a su empresa).
  * Carga inicial automática por rango de fechas preestablecido y panel superior de 7 filtros literales con cascada `PROYECTO` → `SUBPROYECTO` y botón principal `CONSULTAR`.
  * Grilla de 15 columnas exactas con visibilidad condicional de acciones por fila, sumatoria verificada de montos y corrección TO-BE de `USUARIO COTIZACION` y `FECHA COTIZACION`.
  * Barra utilitaria (`"Buscar registros..."`, paginador `15 Registros` / `30` / `45` / `Todo`, impresión, pantalla completa, exportación `Excel (.xlsx)` y `CSV (.csv)`) y pie `Showing X to Y of Z entries`.
* **Fuera del Alcance:**
  * La descarga controlada en archivo `.zip` de las evidencias adjuntas y el detalle de 4 columnas del modal `"Historial de acciones"` (cubiertos de forma nuclear en `HU-FIJ-299`).
  * Operaciones mutacionales de cotizar, enviar a validación, aprobar, devolver o cancelar cotizaciones (corresponden a *Registro Cotización Red* y *Validar Cotización Red*).

### 2.2 Matriz de Controles de Filtros, Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosConsultaCotizacionRed` | Formulario Reactivo | Sí | Agrupa los 7 filtros superiores literales y valida el rango cronológico (`onSubmit`). | Dispara carga inicial automática al montar la vista usando `dtpFechaInicio` y `dtpFechaFin` precargados. |
| `cboSituacion` | Selector con Buscador | No | Filtro literal As-Is `SITUACION` (To-Be: `SITUACIÓN`), placeholder `Seleccionar Tipo` (`onChange`). | **6 opciones exactas:** `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`. |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ITEMPLAN`, placeholder `Itemplan` (`onInput`). | Búsqueda directa por código identificador del ItemPlan (ej. `26-9999699704`). |
| `cboEmpresaColaboradora` | Selector con Buscador | No | Filtro literal `EMPRESA COLABORADORA`, placeholder `TODAS` (`onChange`). | Lista EECC de Planta Fija (`COBRA`, `COMFICA`, `LARI`, `TECHTRONIC`, `DOMINION`, etc.). En sesión EECC se fija y bloquea a su propia empresa (`RN-FIJ-018`). |
| `cboProyecto` | Selector con Buscador | No | Filtro literal As-Is `Proyecto` (To-Be: `PROYECTO`), placeholder `Seleccionar Proyecto` (`onChange`). | Lista proyectos de Planta Fija y dispara carga asíncrona en cascada sobre `cboSubProyecto` (`RN-FIJ-020`). |
| `cboSubProyecto` | Selector Dependiente | No | Filtro literal As-Is `SubProyecto` (To-Be: `SUBPROYECTO`), placeholder `Seleccionar SubProyecto` (`onChange`). | Filtra dinámicamente los subproyectos correspondientes al `cboProyecto` elegido. Emite `MSG-FIJ-070` si falla la carga. |
| `dtpFechaInicio` | Selector de Fecha | Sí | Filtro literal `FECHA INICIO`, formato `dd/mm/aaaa` (`onChange`). | Precargado por defecto (ej. `01/01/2026`). Bloquea fechas futuras (`MSG-FIJ-065`) y valida `<= dtpFechaFin` (`MSG-FIJ-066`). |
| `dtpFechaFin` | Selector de Fecha | Sí | Filtro literal `FECHA FIN`, formato `dd/mm/aaaa` (`onChange`). | Precargado por defecto con la fecha actual de consulta (ej. `21/12/2026`). Bloquea fechas futuras (`MSG-FIJ-065`) y valida `>= dtpFechaInicio` (`MSG-FIJ-066`). |
| `btnConsultar` | Botón de Acción Principal | Sí | Botón principal `CONSULTAR` (`onClick`). | Valida coherencia de fechas, muestra `spnCargaConsulta` y refresca `tblConsultaCotizacionRed`. |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en tiempo real (debounce 300 ms) sobre las columnas visibles de la tabla. |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas por página (`onChange`). | Por defecto **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` | Botón Utilitario | No | Abre la vista de impresión del navegador sobre la grilla (`onClick`). | Excluye menús laterales y columna de botones. |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de las 15 columnas para lectura amplia. |
| `btnExportExcel` | Botón Utilitario | No | Exporta el conjunto filtrado en `Excel (.xlsx)` (`onClick`). | Descarga planilla `.xlsx` con los registros filtrados activos respetando el aislamiento por rol. |
| `btnExportCsv` | Botón Utilitario | No | Exporta el conjunto filtrado en `CSV (.csv)` (`onClick`). | Descarga archivo `.csv` UTF-8 con los registros filtrados activos respetando el aislamiento por rol. |
| `lblPieRegistros` | Etiqueta Pie de Grilla | Sí | Contador `Showing X to Y of Z entries` y paginación numérica. | Recalcula dinámicamente al filtrar o cambiar `cboPaginacion`. |
| `spnCargaConsulta` | Indicador de Carga | No | Indicador activo durante la carga inicial y consultas filtradas. | Impide envíos duplicados mientras responde la consulta. |
| `tstNotificacionAlerta` | Notificación Toast | No | Muestra validaciones de fechas, error de cascada o ausencia de datos. | Despliega `MSG-FIJ-065`, `MSG-FIJ-066`, `MSG-FIJ-068`, `MSG-FIJ-070`, `MSG-FIJ-077`. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblConsultaCotizacionRed` — 15 Columnas Exactas)

| N° | Cabecera Oficial (As-Is / Normalización To-Be) | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIONES`** | `btnVerHistorial` / `btnVerEvidencia` | Controles de fila (Solo Lectura) | `btnVerHistorial` visible en **todos los estados** (incluido `PDT. COTIZAR`) para abrir `"Historial de acciones"` (`HU-FIJ-299`). `btnVerEvidencia` visible únicamente en `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` (**oculto en `PDT. COTIZAR`**) para descarga en `.zip` (`HU-FIJ-299`). |
| **2** | **`SITUACION`** *(To-Be: `SITUACIÓN`)* | `bdgSituacion` | Estado / Etiqueta | 6 valores exactos: `PDT. COTIZAR`, `COTIZADO`, `PDT. VALIDAR`, `APROBADO`, `DEVUELTO`, `CANCELAR COTIZACION`. Diferencia claramente `COTIZADO` de `PDT. VALIDAR`. |
| **3** | **`ITEMPLAN`** | `lblItemplan` | Alfanumérico | Ej. `26-9999699704`, `26-9998694805`, `26-9995679546`. Identificador único de la obra de Red Fija. |
| **4** | **`MONTO MO`** | `lblMontoMo` | Moneda / Decimal | Formato con separador de miles `,` y 2 decimales `.` (ej. `73,802.80`, `55.20`). En `PDT. COTIZAR` muestra `0.00` o monto flash/referencial heredado. |
| **5** | **`MONTO MAT`** | `lblMontoMat` | Moneda / Decimal | Formato con separador de miles `,` y 2 decimales `.` (ej. `0.00`, `13,895.59`). En `PDT. COTIZAR` muestra `0.00` o monto referencial heredado. |
| **6** | **`MONTO TOTAL`** | `lblMontoTotal` | Moneda / Decimal | Sumatoria exacta `MONTO MO` + `MONTO MAT` (`RN-FIJ-019`), ej. `55.20` + `13,895.59` = `13,950.79`. |
| **7** | **`PROYECTO`** | `lblProyecto` | Texto | Ej. `OPEX DESPLIEGUE`, `EMERGENCIA ROBO`, `MAYORISTA`, `EMERGENCIAS DANO - STC`. |
| **8** | **`SUBPROYECTO`** | `lblSubproyecto` | Texto | Ej. `RUTA APAGADO COBRE - 26`, `CAMARA SIN TAPA`, `HL MAYORISTA OPEX`, `DANO EN RED HFC DESCONOCIDO - STC`. |
| **9** | **`EECC`** | `lblEecc` | Texto | Razón social de la Empresa Colaboradora (`COBRA`, `COMFICA`, `LARI`, `TECHTRONIC`, `DOMINION`). |
| **10** | **`JEFATURA`** | `lblJefatura` | Texto | Ej. `LIMA`, `PIURA`, `TRUJILLO`, `CHICLAYO`. |
| **11** | **`REGION`** *(To-Be: `REGIÓN`)* | `lblRegion` | Texto | Ej. `LIMA`, `NOR ORIENTE`, `NOR CENTRO`. |
| **12** | **`ESTADO PLAN`** | `lblEstadoPlan` | Estado Operativo | Estado general del ItemPlan (ej. `PRE REGISTRO`, `CANCELADO`, `CERTIFICADO`, `EN OBRA`, `TERMINADO`), independiente de `SITUACIÓN`. |
| **13** | **`FECHA CREACION`** *(To-Be: `FECHA CREACIÓN`)* | `lblFechaCreacion` | Fecha (`dd/mm/aaaa`) | Ej. `30/01/2026`, `18/06/2026`, `18/12/2026`. Valor de solo lectura. |
| **14** | **`USUARIO COTIZACION`** *(To-Be: `USUARIO COTIZACIÓN`)* | `lblUsuarioCotizacion` | Texto (Corrección TO-BE) | **Regla TO-BE (`RN-FIJ-018`):** se pobla exactamente al envío formal de la EECC a validación (`PDT. VALIDAR`) mostrando **exclusivamente al usuario EECC** (ej. `BRIGITTE ANELY SOTO MEZA`), coherente en `PDT. VALIDAR`, `APROBADO`, `DEVUELTO` y `CANCELAR COTIZACION` y tras reenvíos. Vacío en `PDT. COTIZAR` y `COTIZADO`. Corrige la incidencia As-Is donde figura vacío en `PDT. VALIDAR` y exhibe Gestores TDP en `APROBADO`. |
| **15** | **`FECHA COTIZACION`** *(To-Be: `FECHA COTIZACIÓN`)* | `lblFechaCotizacion` | Fecha (`dd/mm/aaaa`) | Ej. `27/07/2026`, `11/03/2026`. Registrada exactamente al envío formal de la EECC hacia validación (`PDT. VALIDAR`) y actualizada ante reenvíos posteriores a `DEVUELTO`. Vacío en `PDT. COTIZAR` y `COTIZADO`. |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual de Solo Lectura: TDP Transversal y EECC Acotada)

Conforme al catálogo oficial de perfiles del dominio Red Fija para la consola `BANDEJA CONSULTA COTIZACION DE RED`, los **10 perfiles autorizados** (9 perfiles Integratel TDP + 1 perfil Empresa Colaboradora EECC) son:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones (Solo Lectura) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `104` | **`DESPLIEGUE_APAGADOS_GESTOR`** | Despliegue y Apagados | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta transversal de cotizaciones de red, filtrado multicriterio, exportación y acceso a acciones de solo lectura (`HU-FIJ-299`). |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Seguimiento de cotizaciones de red, auditoría de montos MO/MAT y verificación de estados. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Supervisión territorial de expedientes derivados a EECC y control de devoluciones o rechazos. |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte operativo, contraste de estados `COTIZADO` vs. `PDT. VALIDAR` y descarga de reportes. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Control ejecutivo de cartera cotizada, montos totales y atribución de envíos por EECC. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta de presupuestos cotizados de Planta Externa / HFC y contraste con `ESTADO PLAN`. |
| `114` | **`OYM_CENTROLIMA_GESTOR`** | Operación y Mantenimiento | Gestor TDP | `fija:consulta_cotizacion_red:read` | Consulta y trazabilidad de cotizaciones de red en jurisdicción de operación y mantenimiento. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_cotizacion_red:read` | Soporte transversal de flujo, verificación de autoría EECC y exportación `Excel` / `CSV`. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría integral de trazabilidad y soporte técnico de plataforma en modo solo lectura. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_cotizacion_red:read` | Consulta, filtrado, exportación y seguimiento acotado estrictamente a los expedientes de su propia empresa colaboradora. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Prohibición Total de Mutación en Consola de Consulta (`RN-FIJ-017`):** Ninguno de los 10 perfiles autorizados puede cotizar, enviar a validación, aprobar, devolver ni cancelar expedientes desde `BANDEJA CONSULTA COTIZACION DE RED`. Las mutaciones se ejecutan exclusivamente en *Registro Cotización Red* (derivación TDP y formulación/envío EECC) y *Validar Cotización Red* (dictamen TDP).
* **Aislamiento Estricto por Empresa Colaboradora (`RN-FIJ-018`):** Los usuarios con perfil `TERRITORIO_INGENIERIA_CONTRATAS` visualizan `cboEmpresaColaboradora` fijado y bloqueado a su propia contrata, quedando imposibilitados de consultar o exportar cotizaciones pertenecientes a otras EECC.
* **Separación de Autoría en `USUARIO COTIZACION` (`RN-FIJ-018`):** Las acciones de derivación, aprobación, devolución o rechazo ejecutadas por un Gestor TDP jamás sobrescriben la autoría de cotización; `USUARIO COTIZACION` atribuye exclusivamente al usuario de la EECC que ejecutó el envío formal hacia validación.
* **Bloqueo Perimetral (`RN-GLO-001`):** Cualquier sesión vencida recibe `MSG-GLO-001` y cualquier usuario sin scope autorizado recibe `MSG-GLO-002`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Condición Lógica / Comportamiento de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Dual (Solo Lectura) | Acceso habilitado únicamente a perfiles TDP (`fija:consulta_cotizacion_red:read` o `fija:admin:soporte`) y EECC (`fija:eecc_consulta_cotizacion_red:read`) con sesión vigente. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad de Auditoría y Trazabilidad | Preserva sin alteración la trazabilidad del ciclo de 6 situaciones reflejado en la grilla y en el historial cronológico. | Auditoría |
| `RN-FIJ-001` | Distinción de `SITUACIÓN` (6 Estados) y `ESTADO PLAN` | Separa `COTIZADO` (EECC cargó montos y archivo pero aún no envió al Gestor TDP) de `PDT. VALIDAR` (enviado formalmente a *Validar Cotización Red*) y distingue `DEVUELTO` (rollback) y `CANCELAR COTIZACION` (rechazo) respecto al `ESTADO PLAN` general del ItemPlan. | Negocio / Integridad |
| `RN-FIJ-002` | Visualización de Montos Referenciales y Cotizados | En `PDT. COTIZAR` muestra `0.00` o monto flash/referencial heredado; a partir de `COTIZADO` muestra los importes registrados por la EECC (`> 0` o calculados por partidas). | Negocio |
| `RN-FIJ-017` | Carácter Estrictamente No Mutacional | Prohíbe cotizar, enviar, aprobar, devolver o rechazar desde esta consola. | Seguridad / Bloqueante |
| `RN-FIJ-018` | Aislamiento EECC y Corrección TO-BE de `USUARIO COTIZACION` | En sesión EECC filtra únicamente por la empresa colaboradora del usuario. En TO-BE, `USUARIO COTIZACION` y `FECHA COTIZACION` se disparan exactamente al envío formal de la EECC a validación (`PDT. VALIDAR`) y muestran **exclusivamente al usuario EECC** del último envío (incluso tras devoluciones `DEVUELTO`), nunca al Gestor TDP. | Corrección TO-BE / ABAC |
| `RN-FIJ-019` | Integridad de Sumatoria Presupuestal | `MONTO TOTAL` debe equivaler exactamente a `MONTO MO` + `MONTO MAT`. | Integridad |
| `RN-FIJ-020` | Carga Inicial Automática y Cascada `PROYECTO` → `SUBPROYECTO` | Carga automática inicial por rango de fechas (`FECHA INICIO` y `FECHA FIN` no futuras y `FECHA INICIO <= FECHA FIN`) y filtrado dinámico de `cboSubProyecto` al cambiar `cboProyecto`. | Validación / UX |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-068` | Éxito | `"Consulta de cotizaciones de Red Fija completada con éxito."` | Carga inicial o ejecución de `CONSULTAR` completada con resultados válidos. |
| `MSG-GLO-001` | Seguridad | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` | Sesión expirada al ingresar o al ejecutar una consulta/exportación. |
| `MSG-GLO-002` | Seguridad | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` | Usuario sin perfil/scope autorizado o intento de lectura de otra EECC. |
| `MSG-FIJ-065` | Validación | `"No se permiten fechas futuras."` | Selección de una fecha posterior a la fecha actual en `dtpFechaInicio` o `dtpFechaFin`. |
| `MSG-FIJ-066` | Validación | `"La fecha inicio no puede ser mayor a la fecha fin."` | Intento de consultar cuando `dtpFechaInicio > dtpFechaFin`. |
| `MSG-FIJ-070` | Alerta | `"No se pudo obtener los subproyectos."` | Incidencia al cargar la cascada de `cboSubProyecto` tras seleccionar `cboProyecto`. |
| `MSG-FIJ-077` | Informativo | `"No se encontraron cotizaciones de red que coincidan con los filtros seleccionados."` | Consulta ejecutada sin registros coincidentes en la grilla. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Dual (TDP / EECC) y Carga Inicial Automática"]
        A(["🟢 Inicio: Usuario ingresa a BANDEJA CONSULTA COTIZACION DE RED"]) --> B{"¿Sesión vigente y scope autorizado?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-GLO-001 / MSG-GLO-002"]
        B -- "Sí" --> D{"¿El actor pertenece a EECC?"}
        D -- "Sí" --> E["Fijar cboEmpresaColaboradora a su propia EECC (RN-FIJ-018)"]
        D -- "No (Gestor TDP)" --> F["Habilitar consulta transversal sobre todas las EECC"]
        E --> G["Ejecutar carga inicial automática con FECHA INICIO y FECHA FIN predeterminadas"]
        F --> G
        G --> H["Desplegar grilla de 15 columnas con corrección TO-BE de USUARIO COTIZACION y pie Showing X to Y of Z entries"]
    end

    subgraph S2 ["2. Filtrado Multicriterio (7 Filtros con Cascada PROYECTO -> SUBPROYECTO)"]
        H --> I{"¿Desea refinar filtros o exportar?"}
        I -- "Cambiar PROYECTO" --> J["Cargar dinámicamente cboSubProyecto según cboProyecto"]
        J --> K{"¿Cascada exitosa?"}
        K -- "No" --> L["Mostrar alerta MSG-FIJ-070 y restablecer cboSubProyecto"]
        L --> I
        K -- "Sí" --> M["Aplicar criterios y accionar botón principal CONSULTAR"]
        I -- "Aplicar filtros" --> M
        M --> N{"¿Fechas no futuras y FECHA INICIO <= FECHA FIN?"}
        N -- "No" --> O["Bloquear consulta y notificar MSG-FIJ-065 / MSG-FIJ-066"]
        O --> I
        N -- "Sí" --> P{"¿Existen registros coincidentes?"}
        P -- "No" --> Q["Limpiar grilla y desplegar MSG-FIJ-077"]
        Q --> I
        P -- "Sí" --> H
    end

    subgraph S3 ["3. Utilitarios y Delegación de Acciones por Fila (Solo Lectura)"]
        I -- "Buscar / Paginar / Exportar" --> R["Operar Buscar registros..., paginación (15/30/45/Todo), Imprimir, Full Screen, Excel (.xlsx) o CSV (.csv)"]
        R --> H
        I -- "Accionar columna ACCIONES" --> S{"¿Situación del registro?"}
        S -- "PDT. COTIZAR" --> T["Habilitar solo btnVerHistorial (btnVerEvidencia oculto) -> HU-FIJ-299"]
        S -- "COTIZADO en adelante" --> U["Habilitar btnVerHistorial y btnVerEvidencia -> HU-FIJ-299"]
        T --> V(["🔴 Fin: Trazabilidad en Solo Lectura"])
        U --> V
    end

    C --> W(["🔴 Fin: Acceso Denegado"])
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial de Ingreso (Carga Automática):** Presenta el encabezado `BANDEJA CONSULTA COTIZACION DE RED`, el panel `pnlFiltrosConsultaCotizacionRed` con los 7 filtros en 2 filas (`SITUACIÓN`, `ITEMPLAN`, `EMPRESA COLABORADORA`, `PROYECTO` en fila superior; `SUBPROYECTO`, `FECHA INICIO`, `FECHA FIN` y botón principal `CONSULTAR` en fila inferior), y carga automáticamente la tarjeta de resultados para el rango predeterminado sin requerir interacción previa.
* **Estado Cargando:** Durante la carga inicial y cada ejecución de `btnConsultar`, despliega `spnCargaConsulta` y deshabilita temporalmente el botón principal para evitar envíos duplicados.
* **Estado con Resultados:** Muestra la barra utilitaria (`txtBuscarRegistros`, `cboPaginacion` en `15 Registros`, `btnImprimir`, `btnPantallaCompleta`, `btnExportExcel`, `btnExportCsv`), la grilla responsiva `tblConsultaCotizacionRed` de 15 columnas exactas con montos alineados (`MONTO TOTAL` = `MONTO MO` + `MONTO MAT`) y el pie `Showing X to Y of Z entries` con paginación numérica.
* **Estado de Validación / Sin Resultados:** Bloquea la consulta cuando `dtpFechaInicio > dtpFechaFin` (`MSG-FIJ-066`) o ante fechas futuras (`MSG-FIJ-065`), notifica fallos de cascada (`MSG-FIJ-070`) y limpia la grilla mostrando `MSG-FIJ-077` si no existen coincidencias.
* **Estado de Sesión Expirada / Sin Permisos:** Bloquea la vista mostrando `MSG-GLO-001` o `MSG-GLO-002`.

---

## 7. Escenarios Operativos de Referencia

1. **Seguimiento Transversal por Gestor TDP con Cascada de Proyecto:** Un Gestor TDP ingresa a `BANDEJA CONSULTA COTIZACION DE RED`, visualiza de inmediato los expedientes del año en curso (`01/01/2026` a `21/12/2026`), selecciona `PROYECTO = OPEX DESPLIEGUE`, elige `SUBPROYECTO = RUTA APAGADO COBRE - 26` cargado dinámicamente, filtra `SITUACIÓN = PDT. VALIDAR`, pulsa `CONSULTAR`, comprueba `MONTO TOTAL = MONTO MO + MONTO MAT` y verifica en `USUARIO COTIZACION` el nombre exacto del usuario EECC que envió la cotización.
2. **Verificación de Corrección TO-BE tras Devolución (`DEVUELTO`) y Reenvío:** Un Gestor TDP devolvió un ItemPlan a `COMFICA` registrando su observación; posteriormente el usuario de `COMFICA` (`BRIGITTE ANELY SOTO MEZA`) reenvía la cotización a validación (`PDT. VALIDAR`). Al consultar la bandeja, `USUARIO COTIZACION` muestra `BRIGITTE ANELY SOTO MEZA` (nunca al Gestor TDP que devolvió o derivó) y `FECHA COTIZACION` refleja la fecha exacta del último envío.
3. **Consulta Acotada y Exportación por EECC:** Un operador de `COBRA` accede a la bandeja verificando que `cboEmpresaColaboradora` se encuentra fijado a `COBRA`, busca el expediente `26-9999699704` mediante `"Buscar registros..."`, constata que en `COTIZADO` el control `btnVerEvidencia` está habilitado mientras `USUARIO COTIZACION` permanece vacío por no haberse enviado aún a validación, y exporta su cartera filtrada en `Excel (.xlsx)` y `CSV (.csv)`.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-039 @cotizacion @consulta_cotizacion_red
Característica: Consulta con Carga Inicial, 7 Filtros en Cascada, Corrección USUARIO COTIZACION y Exportación en Consulta Cotización de Red
  Como Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizado
  Quiero consultar, filtrar y exportar las cotizaciones de red en BANDEJA CONSULTA COTIZACION DE RED
  Para dar visibilidad integral al ciclo de 6 situaciones garantizando la atribución exacta del usuario EECC en modo solo lectura

  @smoke @happy_path
  Escenario: Carga inicial automática, cascada PROYECTO -> SUBPROYECTO y grilla de 15 columnas
    Dado que un Gestor TDP o usuario EECC autenticado con scope autorizado ingresa a "BANDEJA CONSULTA COTIZACION DE RED"
    Entonces el sistema carga automáticamente "tblConsultaCotizacionRed" con las 15 columnas exactas para el rango "dtpFechaInicio" y "dtpFechaFin" predeterminado sin pulsar "btnConsultar"
    Cuando selecciona un proyecto en "cboProyecto"
    Entonces "cboSubProyecto" filtra dinámicamente los subproyectos correspondientes a ese proyecto
    Cuando selecciona "PDT. VALIDAR" en "cboSituacion" y pulsa "btnConsultar"
    Entonces la grilla se actualiza paginada en "15 Registros" por defecto mostrando el pie "Showing X to Y of Z entries" y controles de impresión, pantalla completa, Excel y CSV.

  @happy_path @to_be_fix
  Escenario: Corrección TO-BE de USUARIO COTIZACION tras envío inicial y reenvío posterior a devolución
    Dado que un Gestor TDP derivó un ItemPlan a la EECC y posteriormente ejecutó una devolución ("DEVUELTO")
    Cuando un usuario de la EECC vuelve a enviar formalmente la cotización a validación ("PDT. VALIDAR")
    Entonces en "tblConsultaCotizacionRed" la columna "USUARIO COTIZACION" muestra exclusivamente el nombre del usuario de la EECC que ejecutó el envío y nunca al Gestor TDP
    Y "FECHA COTIZACION" refleja la fecha exacta de dicho envío formal.

  @negative @validation
  Escenario: Bloqueo de consulta por rango de fechas inconsistente o fecha futura
    Dado que el usuario ingresa en "dtpFechaInicio" una fecha posterior a "dtpFechaFin"
    Cuando acciona "btnConsultar"
    Entonces el sistema bloquea la petición y muestra el mensaje "MSG-FIJ-066": "La fecha inicio no puede ser mayor a la fecha fin."
    Cuando ingresa una fecha futura en "dtpFechaFin"
    Entonces el sistema emite la advertencia "MSG-FIJ-065": "No se permiten fechas futuras."

  @negative @business_rule
  Escenario: Aislamiento ABAC por Empresa Colaboradora y distinción entre PDT. COTIZAR y COTIZADO
    Dado que un usuario EECC consulta la bandeja
    Entonces "cboEmpresaColaboradora" queda fijado a su propia empresa y solo visualiza sus expedientes
    Y para una fila en "PDT. COTIZAR" la columna "ACCIONES" oculta "btnVerEvidencia" y deja vacías "USUARIO COTIZACION" y "FECHA COTIZACION"
    Y para una fila en "COTIZADO" la columna "ACCIONES" habilita "btnVerEvidencia" aunque aún no haya sido enviada a validación.

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno restaurando el conjunto filtrado sin mutar registros
    Dado que el usuario filtró localmente la grilla escribiendo un código en "txtBuscarRegistros"
    Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
    Entonces la grilla restaura de inmediato todos los registros de la consulta vigente manteniendo el carácter estrictamente de solo lectura.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Filtros Superiores y Grilla Principal (`BANDEJA CONSULTA COTIZACION DE RED`)
![Filtros y grilla principal - BANDEJA CONSULTA COTIZACION DE RED](assets/Filtros%20y%20grilla%20principal.png)

### 9.2 Columnas Finales y Evidencia de Incidencia AS-IS en `USUARIO COTIZACION`
![Columnas finales y brecha USUARIO COTIZACION](assets/Campos.png)

* **Hallazgos Corroborados en las 2 Capturas Reales:**
  * Título literal `BANDEJA CONSULTA COTIZACION DE RED`, 7 filtros superiores dispuestos en 2 filas (`SITUACION` / `Seleccionar Tipo`, `ITEMPLAN` / `Itemplan`, `EMPRESA COLABORADORA` / `TODAS`, `Proyecto` / `Seleccionar Proyecto`, `SubProyecto` / `Seleccionar SubProyecto`, `FECHA INICIO` ej. `01/01/2026`, `FECHA FIN` ej. `21/12/2026`) y botón principal `CONSULTAR`.
  * Barra utilitaria con buscador `"Buscar registros..."`, selector `15 Registros` y controles de impresión, pantalla completa y exportación/descarga.
  * Grilla de 15 columnas exactas con montos formateados con separador de miles `,` y 2 decimales `.` (ej. `55.20` + `13,895.59` = `13,950.79`) y fechas `dd/mm/aaaa` (ej. `30/01/2026`, `27/07/2026`).
  * Corroboración directa del defecto As-Is: los registros en `PDT. VALIDAR` exhiben `USUARIO COTIZACION` y `FECHA COTIZACION` vacíos, mientras los registros en `APROBADO` muestran usuarios Gestores TDP (`ZANACLETO`, `JSANTACRUZ`, `CPURISACA`, `VTAMAY`, `MHEREDIA`), sustentando la regla correctiva obligatoria TO-BE (`RN-FIJ-018`).

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
* **Historias Relacionadas:** `HU-FIJ-299` (Descarga controlada en `.zip` de evidencias por estado y modal `"Historial de acciones"` de 4 columnas), `HU-FIJ-040` (Registro Cotización Red) y `HU-FIJ-042` (Validar Cotización Red).
* **Flujo Origen y Relacionados:** [cotizacion-consulta_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-consulta_cotizacion_red.md), [cotizacion-registro_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md) y [cotizacion-validar_cotizacion_red.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual de solo lectura (9 perfiles TDP + 1 perfil EECC con aislamiento `RN-FIJ-018`) y segregación SoD documentados.
- [x] Carga inicial automática, 7 filtros en cascada (`PROYECTO` → `SUBPROYECTO`), 6 situaciones exactas y 15 columnas corroboradas contra evidencias visuales reales.
- [x] Corrección obligatoria TO-BE de `USUARIO COTIZACION` y `FECHA COTIZACION` especificada sin ambigüedades, incluyendo reenvíos tras `DEVUELTO`.
- [x] Cero referencias a esquemas físicos de persistencia, lenguaje técnico de consultas, código fuente o estética visual de interfaz.
- [x] Cero rutas absolutas; las 2 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Modo Limpio) de la especificación funcional `HU-FIJ-039` basada en `HU-FIJ-039-input.md`, flujo `FL-FIJ-RT-BANDEJACOTIZACIONRED` y las 2 evidencias corroboradas (`Filtros y grilla principal.png`, `Campos.png`). |
