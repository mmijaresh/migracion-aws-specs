---
id: "HU-FIJ-044"
title: "Especificación Funcional: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-22"
---

# HU-FIJ-044 — Especificación Funcional: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Especialistas de Calidad (QA).  
> **Módulo:** HubLean → Despliegue Fija → Cotización → `CONSULTA SISEGO` (`/getConsultaCotizacionInd`)  
> **Flujo Origen:** [`FL-FIJ-RT-GETCONSULTACOTIZACIONIND`](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md)  
> **Épica Relacionada:** `HL-133` (Despliegue Fija — Cotización)  
> **Estado:** `Validado_Funcional`  
> **Última Actualización:** 2026-12-22  
> **Documentos Relacionados:** [HU-FIJ-044.md](HU-FIJ-044.md) | [HU-FIJ-044-tecnica.md](HU-FIJ-044-tecnica.md)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) con autorización vigente para la consulta histórica de cotizaciones de Sisegos,
* **Quiero:** Consultar históricamente todas las cotizaciones de Sisegos en `CONSULTA SISEGO` mediante los **10 filtros literales** (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN` [`VALIDADO`/`RECHAZADO`], `ITEMPLAN`, `Fecha Inicio` y `Fecha Fin`) accionando `Consultar`, visualizar la grilla de **25 columnas** con las cabeceras TO-BE corregidas (`METROS TENDIDO AÉREO` y `METROS TENDIDO SUBTERRÁNEO`) y **sin el control AS-IS de edición de EECC**, y operar `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`,
* **Para:** Auditar de extremo a extremo la evolución histórica de las cotizaciones de Sisegos desde su recepción desde Sisego Web / Web Smart hasta su aprobación final con generación de `ITEMPLAN`, asegurando el carácter 100% de solo lectura del módulo en TO-BE.

---

## 2. Necesidad de Negocio, Alcance y Matriz de Campos

### 2.1 Contexto Operativo y Alcance

La consola **`CONSULTA SISEGO`** actúa como repositorio histórico de **solo lectura** que consolida todo el ciclo de vida de las cotizaciones de Sisegos (pendientes de cotización, pendientes de confirmación, rechazadas, pendientes de aprobación o aprobadas con generación de `ITEMPLAN`). Un requerimiento ingresa desde Sisego Web / Web Smart y recorre previamente `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033` / `HU-FIJ-034`) y `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037` / `HU-FIJ-298`), consolidándose en esta bandeja para trazabilidad y auditoría transversal.

* **Depuraciones Mandatorias TO-BE:**
  1. **Eliminación definitiva de la edición de EECC (`RN-GLO-002`):** En la versión actual AS-IS existe en la columna `ACCIÓN` un control de edición (lápiz) para actualizar la Empresa Colaboradora asignada. En el modelo objetivo TO-BE este control se **elimina definitivamente**, garantizando que `CONSULTA SISEGO` sea una consola 100% de consulta y trazabilidad histórica sin mutación de datos.
  2. **Homologación ortográfica de cabeceras (`RN-FIJ-019`):** Se corrigen las cabeceras AS-IS `"METREO TENDIDO AEREO"` y `"METREO TENDIDO SUBTERRANEO"` hacia **`"METROS TENDIDO AÉREO"`** y **`"METROS TENDIDO SUBTERRÁNEO"`**, así como la acentuación de **`"USUARIO ENVÍO COTIZACIÓN"`** y **`"FECHA ENVÍO COTIZACIÓN"`**.
* **Comportamiento Operativo Corroborado en Pantalla Real:**
  * **Estado inicial vacío:** Al ingresar al módulo se muestra el encabezado `CONSULTA SISEGO`, el panel superior de 10 filtros en 3 filas con el botón `Consultar`, la barra utilitaria y la grilla vacía (`No data available in table` / `Showing 0 to 0 of 0 entries`) hasta ejecutar `Consultar`.
  * **Consistencia de `ITEMPLAN` y costos en `PDT COTIZACIÓN`:** Mientras el expediente no alcance `APROBADO` en Web Smart (`PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN`), la columna `ITEMPLAN` permanece vacía (`RN-FIJ-001`). En `PDT COTIZACIÓN`, los costos `COSTO MAT.` y `COSTO MO` figuran en `0`, `PAQUETIZADO` muestra `NO`, los metrados y fechas de envío permanecen vacíos, y el control de descarga de adjuntos `.zip` permanece oculto al no existir evidencias cargadas aún.
  * **Validación cronológica:** Si el operador ingresa un rango temporal donde `Fecha Inicio` supera a `Fecha Fin`, el sistema bloquea la ejecución y emite `MSG-FIJ-854`.
* **Dentro del Alcance:**
  * Control de acceso dual (Gestor TDP multizonal y EECC con aislamiento obligatorio a su propia contrata).
  * Panel de 10 filtros literales, validación de rango temporal y botón principal `Consultar`.
  * Grilla paginada de 25 columnas exactas con cabeceras TO-BE corregidas y sin botón de editar EECC.
  * Exposición de los únicos 4 controles de solo lectura en `ACCIÓN` como puntos de entrada hacia las historias hijas (`HU-FIJ-309`, `HU-FIJ-310`, `HU-FIJ-311`).
  * Barra utilitaria: buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)`.
* **Fuera del Alcance:**
  * Edición o reasignación de Empresa Colaboradora (EECC) — **eliminada definitivamente en TO-BE**.
  * El contenido interno del modal `DETALLE COTIZACIÓN` con sus 4 secciones / 33 campos (`HU-FIJ-309`).
  * El contenido interno del modal `LOG COTIZACIÓN` de 7 columnas (`HU-FIJ-310`).
  * La lógica de empaquetado/descarga `.zip` y el simulador cartográfico `OPTIMAL ROUTE` (`HU-FIJ-311`).

### 2.2 Matriz de Controles de Cabecera y Utilidades

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Regla de Validación |
| :--- | :--- | :---: | :--- | :--- |
| `frmFiltrosConsultaSisego` | Formulario Reactivo | Sí | Agrupa los 10 filtros literales y ejecuta validación cruzada de fechas (`onSubmit`). | Impide la consulta si `dtpFechaInicio > dtpFechaFin` mostrando `MSG-FIJ-854`. |
| `txtSisego` | Cuadro de Texto | No | Filtro literal `SISEGO` (`onInput`). | Búsqueda puntual o parcial por código Sisego (ej. `2026-11-384732`, `2026-08-377607`). |
| `txtCodigoCotizacion` | Cuadro de Texto | No | Filtro literal `CÓDIGO COTIZACIÓN` (`onInput`). | Búsqueda directa por identificador `CL` (ej. `CL-487462`, `CL-484223`). |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Lista los subproyectos aplicables del catálogo vigente de Red Fija. |
| `cboSituacion` | Selector con Buscador | No | Filtro literal `SITUACIÓN` (`onChange`). | Buscador interno con **4 opciones exactas**: `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `APROBADOS`, `PDT CONFIRMACIÓN`. |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC` (`onChange`). | Lista las Empresas Colaboradoras de Planta Fija. En sesiones EECC permanece fijado y bloqueado a su propia empresa (`RN-FIJ-017`). |
| `cboJefatura` | Selector Desplegable | No | Filtro literal `JEFATURA` (`onChange`). | Lista las jefaturas territoriales para acotar la demarcación geográfica. |
| `cboStatusBandejaConfirmacion` | Selector Desplegable | No | Filtro literal `STATUS BANDEJA CONFIRMACIÓN` (`onChange`). | **2 opciones exactas:** `VALIDADO`, `RECHAZADO`. Verifica el dictamen emitido por el Gestor TDP en la bandeja de confirmación. |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ITEMPLAN` (`onInput`). | Filtra por código de obra generado tras aprobación en Web Smart (ej. `26-9910074112`). |
| `dtpFechaInicio` / `dtpFechaFin` | Selectores de Fecha | No | Filtros literales `Fecha Inicio` y `Fecha Fin` en formato `dd/mm/aaaa` (`onChange`). | Valida coherencia cronológica `dtpFechaInicio <= dtpFechaFin`; ante incumplimiento emite `MSG-FIJ-854`. |
| `btnConsultar` | Botón de Acción Principal | Sí | Botón principal rotulado `"Consultar"` (`onClick`). | Muestra `spnCargaConsulta`, previene envíos duplicados y actualiza `tblConsultaSisego`. |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en vivo (debounce 300 ms) sobre las 25 columnas visibles del conjunto cargado. |
| `cboPaginacion` | Selector de Paginación | Sí | Configura la cantidad de registros por página (`onChange`). | Inicializado por defecto en **`15 Registros`** (en vista As-Is poblada rotulado `15 Filas`; estandarizado en To-Be a `15 Registros`), ampliable a **`30`**, **`45`** o **`Todo`**. |
| `btnImprimir` / `btnPantallaCompleta` | Botones Utilitarios | No | Vista limpia de impresión y modo pantalla completa (`onClick`). | Facilita la auditoría e impresión de la grilla de 25 columnas excluyendo menús laterales. |
| `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Exportación de resultados en `Excel (.xlsx)` y `CSV (.csv)` (`onClick`). | Descarga el dataset filtrado respetando el aislamiento EECC y las cabeceras corregidas TO-BE; notifica `MSG-FIJ-856` ante fallo técnico. |
| `spnCargaConsulta` / `tstNotificacionAlerta` | Indicador de Carga y Notificación | No | Feedback de procesamiento y alertas operativas (`MSG-FIJ-851` a `MSG-FIJ-854`, `MSG-FIJ-856`). | Control reactivo de estado de consulta y avisos al usuario. |

### 2.3 Matriz de Columnas de la Grilla Principal (`tblConsultaSisego` — 25 Columnas Exactas)

| N° | Cabecera Oficial TO-BE (Referencia As-Is si difiere) | Identificador Control | Tipo / Formato | Ejemplo Real y Comportamiento Funcional |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`ACCIÓN`** | `btnDescargarAdjuntos` / `btnSimuladorOptimalRoute` / `btnVerDetalleCotizacion` / `btnVerLogCotizacion` | 4 botones de solo lectura | Únicos 4 controles válidos en TO-BE: descarga de evidencias `.zip` (`HU-FIJ-311`, visible solo en registros ya cotizados con adjuntos y oculto en `PDT COTIZACIÓN`), simulador `OPTIMAL ROUTE` (`HU-FIJ-311`), modal `DETALLE COTIZACIÓN` (`HU-FIJ-309`) y modal `LOG COTIZACIÓN` (`HU-FIJ-310`). **Se elimina definitivamente el control AS-IS de edición de EECC (`RN-GLO-002`).** |
| **2** | **`CÓDIGO`** | `lblCodigo` | Alfanumérico | Código `CL` de cotización (ej. `CL-487462`, `CL-486953`, `CL-484223`). |
| **3** | **`ITEMPLAN`** | `lblItemplan` | Alfanumérico o vacío | Código de obra generado tras aprobación de Web Smart (ej. `26-9910074112`). Vacío en `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN` y `PDT APROBACIÓN` (`RN-FIJ-001`). |
| **4** | **`SISEGO`** | `lblSisego` | Alfanumérico | Identificador único del requerimiento Sisego (ej. `2026-11-384732`, `2025-11-371715`). |
| **5** | **`CLIENTE`** | `lblCliente` | Texto | Razón social del cliente corporativo (ej. `VOLCAN COMPANIA MINERA S.A.A.`, `CORPORACION ACEROS AREQUIPA S.A.`). |
| **6** | **`DESCRIPCIÓN`** | `lblDescripcion` | Texto largo | Detalle técnico comercial enviado desde Sisego Web / Web Smart. |
| **7** | **`FECHA REGISTRO`** | `lblFechaRegistro` | Fecha y hora (`YYYY-MM-DD HH:MM:SS`) | Marca temporal de ingreso de la solicitud (ej. `2026-11-13 11:05:19`, `2026-08-18 10:01:32`). |
| **8** | **`LON`** | `lblLon` | Decimal geográfico | Coordenada de longitud (ej. `-76.517736`, `-76.810768788889`). |
| **9** | **`LAT`** | `lblLat` | Decimal geográfico | Coordenada de latitud (ej. `-11.153502`, `-12.269118140706`). |
| **10** | **`DEPARTAMENTO`** | `lblDepartamento` | Texto | Departamento geográfico de ubicación (ej. `Lima`). |
| **11** | **`SEGMENTO`** | `lblSegmento` | Texto | Segmento comercial del requerimiento (ej. `Empresas`). |
| **12** | **`ESTADO`** | `bdgEstado` | Indicador de Estado | Estado actual de la cotización (`PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACIÓN`, `APROBADO`). |
| **13** | **`TIPO REQ.`** | `lblTipoReq` | Texto | Tipo de requerimiento técnico/comercial (ej. `Fibra Optica`). |
| **14** | **`EECC`** | `lblEecc` | Texto | Empresa Colaboradora asignada (ej. `LARI`, `COBRA`, `COMFICA`). |
| **15** | **`METROS TENDIDO AÉREO`** *(As-Is: `METREO TENDIDO AEREO`)* | `lblMetrosTendidoAereo` | Numérico | Metros de tendido aéreo cotizados; corrige errata ortográfica `"METREO"` a `"METROS"` (`RN-FIJ-019`). Vacío en `PDT COTIZACIÓN`. |
| **16** | **`METROS TENDIDO SUBTERRÁNEO`** *(As-Is: `METREO TENDIDO SUBTERRANEO`)* | `lblMetrosTendidoSubterraneo` | Numérico | Metros de tendido subterráneo cotizados; corrige errata ortográfica `"METREO"` a `"METROS"` (`RN-FIJ-019`). Vacío en `PDT COTIZACIÓN`. |
| **17** | **`COSTO MAT.`** *(Desc. larga: `COSTO MATERIALES`)* | `lblCostoMat` | Moneda / Numérico | Importe de materiales cotizado (`0` en `PDT COTIZACIÓN`). |
| **18** | **`COSTO MO`** | `lblCostoMo` | Moneda / Numérico | Importe de mano de obra cotizado (`0` en `PDT COTIZACIÓN`). |
| **19** | **`COSTO DISEÑO`** | `lblCostoDiseno` | Moneda / Numérico | Importe de diseño cotizado. |
| **20** | **`COSTO EXP. SEIA`** *(Desc. larga: `COSTO EXPEDIENTE EIA / CIRA`)* | `lblCostoExpSeia` | Moneda / Numérico | Importe de expediente ambiental / arqueológico (SEIA / EIA / CIRA). |
| **21** | **`COSTO ADICIONAL RURAL`** | `lblCostoAdicionalRural` | Moneda / Numérico | Importe adicional por zona rural. |
| **22** | **`COSTO TOTAL`** | `lblCostoTotal` | Moneda / Numérico | Sumatoria total consolidada de los rubros económicos de la cotización (`RN-FIJ-019`). |
| **23** | **`PAQUETIZADO`** | `lblPaquetizado` | Indicador (`SI` / `NO`) | Señaliza si la cotización corresponde a modalidad paquetizada (`NO` / `SI`). |
| **24** | **`USUARIO ENVÍO COTIZACIÓN`** *(As-Is: `USUARIO ENVIO COTIZACIÓN`)* | `lblUsuarioEnvioCotizacion` | Texto | Usuario responsable del envío/confirmación de la cotización (vacío en `PDT COTIZACIÓN`). |
| **25** | **`FECHA ENVÍO COTIZACIÓN`** *(As-Is: `FECHA ENVIO COTIZACIÓN`)* | `lblFechaEnvioCotizacion` | Fecha y hora | Marca temporal en que se envió la cotización (vacía en `PDT COTIZACIÓN`). |

---

## 3. Actores y Matriz de Responsabilidades (SoD)

### 3.1 Perfiles Oficiales Autorizados (Acceso Dual: 8 Perfiles TDP + 1 Perfil EECC)

Conforme al catálogo oficial de perfiles del dominio Red Fija para la capacidad funcional **`Consultar Cotización Sisegos`**, los **9 perfiles autorizados** operan bajo acceso estrictamente de solo lectura:

| ID Perfil | Nombre Oficial del Perfil (SSOT) | Familia Funcional | Actor / Tipo | Scope OAuth2 Target | Responsabilidad y Atribuciones (Solo Lectura TO-BE) |
| :---: | :--- | :--- | :---: | :---: | :--- |
| `131` | **`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta histórica multizonal de todas las EECC, auditoría económica de 25 columnas, exportación y acceso a acciones de solo lectura. |
| `111` | **`IMPLANTACION_SISEGOS_GESTOR`** | Implantación y Sisegos | Gestor TDP | `fija:consulta_sisego:read` | Seguimiento integral desde la recepción de Sisego Web / Web Smart hasta la aprobación y generación de `ITEMPLAN`. |
| `145` | **`TERRITORIO_INGENIERIA_GESTOR`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Auditoría territorial de estados, costos totales y verificación de dictámenes (`VALIDADO` / `RECHAZADO`). |
| `126` | **`TERRITORIO_INGENIERIA_SOPORTE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Soporte operativo, verificación de registros históricos y derivación a trazabilidad de detalle y log. |
| `132` | **`TERRITORIO_INGENIERIA_JEFE`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Supervisión ejecutiva de la cartera histórica y análisis comparativo de costos por segmento y EECC. |
| `151` | **`TERRITORIO_PEX_HFC_OPERACIONES`** | Territorio e Ingeniería PEX | Gestor TDP | `fija:consulta_sisego:read` | Consulta técnica de metrados aéreos/subterráneos, ubicación geográfica y evidencias de Planta Externa / HFC. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Soporte Operativo y Despliegue | Gestor TDP | `fija:consulta_sisego:read` | Soporte transversal del ciclo de cotización y auditoría histórica de expedientes. |
| `149` | **`TI_SOPORTE`** | Soporte, Auditoría y SoD | Gestor TDP | `fija:admin:soporte` | Auditoría técnica integral y verificación transversal de trazabilidad sin facultades de mutación. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresas Colaboradoras | **EECC** | `fija:eecc_consulta_sisego:read` | Consulta histórica, inspección de las 25 columnas y exportación acotada exclusivamente a su propia empresa colaboradora. |

### 3.2 Matriz de Segregación de Funciones (SoD)

* **Inmutabilidad Absoluta y Eliminación de Edición de EECC (`RN-GLO-001`, `RN-GLO-002`):** Ninguno de los 9 perfiles autorizados (incluyendo perfiles de soporte o jefatura TDP) puede modificar estados, montos ni reasignar la Empresa Colaboradora desde `CONSULTA SISEGO`. La edición de EECC existente en AS-IS queda erradicada definitivamente en TO-BE para proteger la segregación entre gestión operativa y repositorio histórico de auditoría.
* **Aislamiento Estricto entre Contratistas (`RN-FIJ-017`):** Los usuarios pertenecientes a `TERRITORIO_INGENIERIA_CONTRATAS` visualizan `cboEecc` bloqueado a su empresa en sesión y quedan impedidos de consultar o exportar cotizaciones asignadas a otras contratistas.
* **Control Perimetral de Acceso (`RN-GLO-001`):** Cualquier operador sin los scopes `fija:consulta_sisego:read`, `fija:eecc_consulta_sisego:read` o `fija:admin:soporte` es bloqueado con el mensaje oficial `MSG-FIJ-852`.

---

## 4. Reglas de Negocio y Catálogo de Mensajes (SSOT)

### 4.1 Reglas de Negocio Aplicables

| Código Regla | Nombre | Condición de Negocio | Tipo de Control |
| :--- | :--- | :--- | :---: |
| `RN-GLO-001` | Control RBAC Dual e Inmutabilidad Histórica | Exige sesión vigente y scope `fija:consulta_sisego:read` (o `fija:admin:soporte`) para TDP o `fija:eecc_consulta_sisego:read` para EECC. Toda la grilla de 25 columnas opera estrictamente en modo solo lectura. | Seguridad / Bloqueante |
| `RN-GLO-002` | Depuración TO-BE — Eliminación de Edición de EECC | Elimina definitivamente el control AS-IS de edición (lápiz) de EECC en la columna `ACCIÓN` y bloquea cualquier operación de actualización o reasignación de EECC desde `CONSULTA SISEGO`. | Seguridad / TO-BE |
| `RN-FIJ-001` | Consistencia de `ITEMPLAN` según `ESTADO` | La columna `ITEMPLAN` permanece vacía en `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`, poblándose únicamente cuando la solicitud alcanza `APROBADO` en Web Smart. | Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | En sesiones EECC, el sistema filtra mandatoriamente por la empresa del operador autenticado y fija `cboEecc` en solo lectura impidiendo consultas cruzadas. | Seguridad / ABAC |
| `RN-FIJ-019` | Desglose Económico y Homologación `"METROS"` (TO-BE) | Exhibe los 6 rubros económicos (`COSTO MAT.`, `COSTO MO`, `COSTO DISEÑO`, `COSTO EXP. SEIA`, `COSTO ADICIONAL RURAL`, `COSTO TOTAL`) y corrige las cabeceras As-Is `"METREO TENDIDO AEREO"` / `"METREO TENDIDO SUBTERRANEO"` a `"METROS TENDIDO AÉREO"` / `"METROS TENDIDO SUBTERRÁNEO"`. | Integridad / TO-BE |

### 4.2 Catálogo Oficial de Mensajes

| Código Mensaje | Severidad | Texto Oficial en Pantalla | Contexto de Activación |
| :--- | :---: | :--- | :--- |
| `MSG-FIJ-851` | Seguridad | `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."` | Expiración de sesión al navegar, consultar o exportar. |
| `MSG-FIJ-852` | Seguridad | `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."` | Acceso sin scope autorizado o intento de consulta sobre otra EECC. |
| `MSG-FIJ-853` | Informativo | `"No se encontraron cotizaciones de Sisegos que coincidan con los filtros seleccionados."` | Consulta válida ejecutada sin registros coincidentes. |
| `MSG-FIJ-854` | Validación | `"La Fecha Inicio no puede ser mayor a la Fecha Fin."` | Inconsistencia cronológica entre `dtpFechaInicio` y `dtpFechaFin`. |
| `MSG-FIJ-856` | Error | `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."` | Fallo técnico durante la consulta o exportación `Excel`/`CSV`. |

---

## 5. Flujo Operativo Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso Dual (Gestor TDP y EECC) y Panel de 10 Filtros"]
        A(["🟢 Inicio: Usuario accede a CONSULTA SISEGO"]) --> B{"¿Sesión activa y autorización vigente?"}
        B -- "No" --> C["🔴 Bloqueo de Acceso: MSG-FIJ-851 / MSG-FIJ-852"]
        B -- "Sí" --> D{"¿El actor pertenece a EECC?"}
        D -- "Sí" --> E["Fijar cboEecc a empresa en sesión y mostrar grilla inicial vacía"]
        D -- "No (Gestor TDP)" --> F["Habilitar filtros multizonales y mostrar grilla inicial vacía"]
        E --> G["Ingresar criterios en hasta 10 filtros: SISEGO, CÓDIGO COTIZACIÓN, SUB PROYECTO, SITUACIÓN (4), EECC, JEFATURA, STATUS BANDEJA CONFIRMACIÓN (2), ITEMPLAN, Fecha Inicio / Fin"]
        F --> G
        G --> H{"¿Fecha Inicio <= Fecha Fin (cuando aplica)?"}
        H -- "No" --> I["Bloquear búsqueda y mostrar MSG-FIJ-854"]
        I --> G
        H -- "Sí" --> J["Accionar botón principal Consultar (btnConsultar)"]
    end

    subgraph S2 ["2. Grilla de 25 Columnas Corregida (Sin Edición EECC) y Exportación"]
        J --> K{"¿Existen cotizaciones coincidentes?"}
        K -- "No" --> L["Mostrar estado vacío con MSG-FIJ-853"]
        K -- "Sí" --> M["Desplegar grilla de 25 columnas con METROS corregido (15 Registros | Buscar registros | Imprimir / Full Screen / Excel / CSV)"]
        M --> N{"¿Operación del usuario?"}
        N -- "Buscar o cambiar paginación" --> O["Filtrar localmente en vivo o ajustar a 15 / 30 / 45 / Todo"]
        N -- "Exportar Excel o CSV" --> P["Generar descarga tabular con cabeceras TO-BE (MSG-FIJ-856 si falla)"]
        N -- "Acción solo lectura en fila" --> Q["Derivar a HU-FIJ-309 (Detalle), HU-FIJ-310 (Log) o HU-FIJ-311 (ZIP si cotizado / Optimal Route)"]
        O --> M
        P --> M
        Q --> R(["🔴 Fin: Auditoría Histórica Solo Lectura"])
    end

    C --> S(["🔴 Fin: Acceso Denegado"])
    L --> G
```

---

## 6. Prototipo Conceptual y Estados de Pantalla (To-Be)

* **Estado Inicial de Ingreso:** Despliega el encabezado `CONSULTA SISEGO`, la tarjeta de 10 filtros distribuidos en 3 filas (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`; `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`, `ITEMPLAN`; `Fecha Inicio`, `Fecha Fin` y botón principal `Consultar`), la barra utilitaria (`"Buscar registros..."`, `15 Registros`, impresión, pantalla completa y exportación) y la grilla vacía (`No data available in table` / `Showing 0 to 0 of 0 entries`) sin consultas pesadas automáticas.
* **Estado Error de Validación de Fechas:** Si `dtpFechaInicio > dtpFechaFin`, deshabilita el envío o detiene la ejecución desplegando `MSG-FIJ-854` junto a los controles de fecha.
* **Estado Cargando:** Al pulsar `btnConsultar`, bloquea envíos repetidos y activa `spnCargaConsulta` hasta recibir respuesta.
* **Estado con Resultados (25 Columnas):** Renderiza `tblConsultaSisego` con scroll horizontal fluido sobre las 25 columnas, cabeceras normalizadas (`METROS TENDIDO AÉREO`, `METROS TENDIDO SUBTERRÁNEO`, `USUARIO ENVÍO COTIZACIÓN`, `FECHA ENVÍO COTIZACIÓN`), paginador en `15 Registros` y exclusivamente los controles de solo lectura permitidos en `ACCIÓN` (ocultando el control de descarga `.zip` en `PDT COTIZACIÓN` y omitiendo por completo el botón de edición de EECC).
* **Estado Sin Resultados / Error Técnico:** Ante cero coincidencias limpia la tabla y muestra `MSG-FIJ-853`; ante un fallo en consulta o descarga muestra `MSG-FIJ-856` preservando los criterios vigentes.
* **Estado Sesión Expirada / Acceso Denegado:** Bloquea la consola mostrando `MSG-FIJ-851` o `MSG-FIJ-852`.

---

## 7. Escenarios Operativos de Referencia

1. **Auditoría Histórica Integral por Gestor TDP:** Un `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` ingresa a `CONSULTA SISEGO`, selecciona `SITUACIÓN = APROBADOS`, `STATUS BANDEJA CONFIRMACIÓN = VALIDADO` y un rango de fechas válido en `Fecha Inicio` / `Fecha Fin`, pulsa `Consultar`, verifica el código `ITEMPLAN` generado, los 6 rubros de costo y las columnas corregidas `METROS TENDIDO AÉREO` y `METROS TENDIDO SUBTERRÁNEO`, confirma que no existe control de edición de EECC y exporta el reporte en `Excel (.xlsx)`.
2. **Seguimiento Aislado por Empresa Colaboradora (EECC):** Un operador de `LARI` (`TERRITORIO_INGENIERIA_CONTRATAS`) accede a la consola, observa `cboEecc` fijado a su contrata, filtra `SITUACIÓN = PDT COTIZACIÓN`, visualiza los expedientes pendientes (ej. `CL-487462` / `2026-11-384732` y `CL-486953` / `2025-11-371715`) con `ITEMPLAN` vacío, `COSTO MAT. = 0`, `COSTO MO = 0` y sin botón de descarga `.zip`, y utiliza el buscador rápido `"Buscar registros..."` para localizar a `VOLCAN COMPANIA MINERA S.A.A.`.
3. **Bloqueo por Rango de Fechas Invertido:** El operador ingresa `Fecha Inicio = 20/12/2026` y `Fecha Fin = 01/12/2026` y pulsa `Consultar`; el sistema detiene la búsqueda y notifica `MSG-FIJ-854` sin disparar consultas innecesarias.

---

## 8. Criterios de Aceptación BDD (Gherkin)

```gherkin
# language: es
@HU-FIJ-044 @cotizacion @consulta_sisego
Característica: Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida y Exportación en CONSULTA SISEGO
  Como Gestor de Integratel (TDP) o Empresa Colaboradora (EECC) autorizado
  Quiero consultar históricamente cotizaciones de Sisegos con 10 filtros, visualizar 25 columnas corregidas en solo lectura y exportar resultados
  Para auditar de extremo a extremo la evolución de cada cotización hasta la generación de ITEMPLAN

  @smoke @happy_path
  Escenario: Consulta histórica con 10 filtros, 25 columnas corregidas y sin botón de editar EECC
    Dado que un Gestor TDP o usuario EECC con scope autorizado accede a "CONSULTA SISEGO"
    Entonces visualiza inicialmente los 10 filtros literales y "tblConsultaSisego" vacía ("No data available in table")
    Cuando selecciona "APROBADOS" en "cboSituacion", "VALIDADO" en "cboStatusBandejaConfirmacion" y un rango válido en "dtpFechaInicio" / "dtpFechaFin" y pulsa "btnConsultar"
    Entonces "tblConsultaSisego" despliega 25 columnas paginadas en "15 Registros" por defecto
    Y presenta las cabeceras corregidas "METROS TENDIDO AÉREO" y "METROS TENDIDO SUBTERRÁNEO"
    Y en la columna "ACCIÓN" no renderiza ningún control de edición de EECC.

  @happy_path @read_only_states
  Escenario: Consistencia de ITEMPLAN vacío y ocultamiento de descarga de adjuntos en PDT COTIZACIÓN
    Dado que un usuario autorizado consulta cotizaciones filtrando "PDT COTIZACIÓN" en "cboSituacion"
    Cuando acciona "btnConsultar"
    Entonces los registros en estado "PDT COTIZACIÓN" muestran "ITEMPLAN" vacío, "COSTO MAT." en 0 y "COSTO MO" en 0
    Y la columna "ACCIÓN" oculta el control "btnDescargarAdjuntos" manteniendo visibles únicamente los controles de solo lectura aplicables.

  @negative @validation
  Escenario: Bloqueo de búsqueda cuando Fecha Inicio supera a Fecha Fin o consulta sin coincidencias
    Dado que el usuario ingresa en "dtpFechaInicio" una fecha mayor a "dtpFechaFin"
    Cuando acciona "btnConsultar"
    Entonces el sistema bloquea la consulta y muestra "MSG-FIJ-854": "La Fecha Inicio no puede ser mayor a la Fecha Fin."
    Y si los filtros válidos no arrojan registros muestra "MSG-FIJ-853".

  @negative @business_rule
  Escenario: Aislamiento ABAC por EECC y rechazo de acceso sin scope autorizado
    Dado que un usuario EECC consulta "CONSULTA SISEGO"
    Entonces "cboEecc" permanece restringido a su propia empresa y solo visualiza sus cotizaciones
    Y un usuario sin scopes "fija:consulta_sisego:read" ni "fija:eecc_consulta_sisego:read" recibe bloqueo de acceso con "MSG-FIJ-852".

  @alternative @cancel
  Escenario: Limpieza del buscador rápido interno y cambio de paginación restaurando el conjunto consultado
    Dado que el usuario filtró localmente la tabla mediante "txtBuscarRegistros"
    Cuando limpia el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "45" registros
    Entonces la grilla restaura todos los registros obtenidos manteniendo la consola estrictamente en solo lectura.
```

---

## 9. Evidencias Visuales de Referencia (AS-IS Corroborado)

### 9.1 Panel de 10 Filtros y Estado Inicial Vacío
![Panel de 10 Filtros y Estado Inicial - CONSULTA SISEGO](assets/Filtros.png)

### 9.2 Grilla Principal (Columnas 1 a 12 — `ACCIÓN` a `ESTADO`)
![Grilla Principal Columnas 1 a 12 - CONSULTA SISEGO](assets/Grilla.png)

### 9.3 Grilla Principal (Columnas 13 a 25 — `TIPO REQ.` a `FECHA ENVIO COTIZACIÓN`)
![Grilla Principal Columnas 13 a 25 - CONSULTA SISEGO](assets/Campos%20derecha.png)

* **Hallazgos Corroborados en las 3 Capturas:**
  * Encabezado literal `CONSULTA SISEGO`, 10 filtros distribuidos en 3 filas (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`, `ITEMPLAN`, `Fecha Inicio`, `Fecha Fin`), botón `Consultar` y tabla inicial vacía (`No data available in table` / `Showing 0 to 0 of 0 entries`).
  * Barra utilitaria con buscador `"Buscar registros..."`, selector de paginación (`15 Registros` / `15 Filas`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación.
  * Registros en estado `PDT COTIZACIÓN` (`CL-487462` / `VOLCAN COMPANIA MINERA S.A.A.` y `CL-486953` / `CORPORACION ACEROS AREQUIPA S.A.`) con `ITEMPLAN` vacío, coordenadas `LON`/`LAT`, `COSTO MAT. = 0`, `COSTO MO = 0`, `PAQUETIZADO = NO`, control de descarga `.zip` oculto en `PDT COTIZACIÓN` y presencia AS-IS del control de edición de EECC (depurado definitivamente en TO-BE).
  * Erratas ortográficas AS-IS verificadas en columnas 15 y 16 (`METREO TENDIDO AEREO` / `METREO TENDIDO SUBTERRANEO`) y columnas 24 y 25 (`USUARIO ENVIO COTIZACIÓN` / `FECHA ENVIO COTIZACIÓN`), normalizadas en TO-BE según `RN-FIJ-019`.

---

## 10. Dependencias y Trazabilidad

* **Prerrequisitos:** `HU-USR-001` (Autenticación SSO / OAuth2 y gestión de perfiles RBAC).
* **Historias Previas del Ciclo:** `HU-FIJ-033` / `HU-FIJ-034` (`COTIZACIÓN INDIVIDUAL`), `HU-FIJ-037` / `HU-FIJ-298` (`CONFIRMAR COTIZACIÓN`).
* **Historias Hijas Consumidoras desde `ACCIÓN`:** `HU-FIJ-309` (Modal `DETALLE COTIZACIÓN` de 4 secciones / 33 campos con `Datos Extra`), `HU-FIJ-310` (Modal `LOG COTIZACIÓN` de 7 columnas) y `HU-FIJ-311` (Descarga `.zip` y Simulador `OPTIMAL ROUTE`).
* **Flujo Origen:** [sisegos-consultar_cotizacion.md](../../02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md).
* **Glosarios y Reglas SSOT:** [fija.md](../../01_glosario/dominios/fija.md), [reglas_negocio/fija.md](../../01_glosario/reglas_negocio/fija.md), [reglas_negocio/globales.md](../../01_glosario/reglas_negocio/globales.md) y [usuarios.md](../../01_glosario/dominios/usuarios.md).

---

## 11. Quality Gates Funcionales y Control de Cambios

### 11.1 Checklist de Calidad Funcional
- [x] Acceso dual estrictamente solo lectura documentado para los 9 perfiles oficiales SSOT (8 TDP + 1 EECC con aislamiento `RN-FIJ-017`).
- [x] 10 filtros literales, validación cronológica (`MSG-FIJ-854`) y 25 columnas exactas corroboradas contra evidencias reales.
- [x] Depuraciones TO-BE explicitadas: eliminación definitiva del control de edición de EECC (`RN-GLO-002`) y corrección ortográfica `"METROS"` (`RN-FIJ-019`).
- [x] Frontera funcional respetada: redactada exclusivamente en vocabulario de negocio e interfaz operativa, sin detalles técnicos de persistencia ni estética visual.
- [x] Cero rutas absolutas; las 3 evidencias visuales están enlazadas de forma 100% relativa (`assets/`).

### 11.2 Control de Cambios

| Versión | Fecha | Autor / Rol | Naturaleza del Cambio |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-12-21 | Antigravity AI (Analista Docs-as-Code) | Generación inicial oficial (Cold Generation) de la especificación funcional `HU-FIJ-044` basada en `HU-FIJ-044-input.md`, flujo `FL-FIJ-RT-GETCONSULTACOTIZACIONIND` y las 3 evidencias corroboradas (`Filtros.png`, `Grilla.png`, `Campos derecha.png`). |
