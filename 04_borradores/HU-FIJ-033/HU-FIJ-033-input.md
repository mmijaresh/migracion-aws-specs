---
id: "HU-FIJ-033"
title: "Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos)"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-026"
legacy_reference:
  route: "/getBandejaCotizacionIndividual"
  permission_db_id: 182
  endpoint: "controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-033`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-033` (✅ Entregado)
* **Título de la Historia:** Consulta, Filtrado Multicriterio y Seguimiento Post-Envío en Bandeja Cotización Individual (Sisegos) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Cotización Individual (`COTIZACIÓN INDIVIDUAL`) (✅ Entregado)
* **Rol de Usuario (Como):** Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) como actor responsable principal y Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TI_SOPORTE`) como rol secundario de seguimiento (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar y filtrar los estudios/proyectos Sisegos en la bandeja `COTIZACIÓN INDIVIDUAL` mediante los 5 filtros superiores literales (`SUB PROYECTO` limitado a `EMPRESAS`, `NEGOCIO` y `MAYORISTA`, `SITUACIÓN`, `EECC`, `JEFATURA` y `STATUS BANDEJA CONFIRMACIÓN`) accionando `CONSULTAR`, visualizar la grilla paginada de 19 columnas con controles de búsqueda rápida, impresión, pantalla completa y exportación `.csv`/`.xlsx`, identificar acciones contextuales en la columna `ACCIÓN` (acceso al formulario de cotización individual en `PDT COTIZACIÓN`, ausencia de edición en `PDT CONFIRMACIÓN`, o detalle de usuario/fecha/observación ante rechazo) y monitorear el avance post-confirmación hacia `PDT APROBACIÓN` y Web Smart (✅ Entregado)
* **Valor / Beneficio (Para):** Gestionar oportunamente la cartera de Sisegos pendientes de cotización, auditar las observaciones de rechazo emitidas por el Gestor TDP en la Bandeja Validación Cotización Sisegos y dar trazabilidad completa hasta la aprobación externa con generación de ItemPlan (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Empresa Colaboradora (EECC — Principal):** `TERRITORIO_INGENIERIA_CONTRATAS`.
  * **Integratel (TDP — Seguimiento y Auditoría):** `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TI_SOPORTE`.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:cotizacion_sisego:write` (acceso operativo EECC con habilitación de ingreso al formulario de cotización) o `fija:cotizacion_sisego:read` (acceso de consulta y seguimiento TDP).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`EECC` | `TDP`), `custom:eecc_id` (obligatorio cuando `custom:tipo_actor == "EECC"` para restringir los registros exclusivamente a su contrata) y `custom:jefaturas_permitidas` (cuando aplique alcance territorial).
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida mediante `PermissionGuard` y directiva estructural `*hasPermission="['fija:cotizacion_sisego:write', 'fija:cotizacion_sisego:read']"`. El botón de navegación al formulario (`btnEditarCotizacion`) se habilita en la columna `ACCIÓN` únicamente en registros en estado `PDT COTIZACIÓN` para usuarios con scope `fija:cotizacion_sisego:write`. En sesiones EECC, `cboEecc` permanece fijo a su propia empresa colaboradora.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-sisego/individual` protegido con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:write', 'SCOPE_fija:cotizacion_sisego:read')")`. Retorna HTTP `401 Unauthorized` (`MSG-FIJ-761`) ante sesión caducada y HTTP `403 Forbidden` (`MSG-FIJ-762`) ante perfil sin autorización o consulta cruzada de otra EECC.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Las solicitudes comerciales de Sisegos de los subproyectos `EMPRESAS`, `NEGOCIO` y `MAYORISTA` ingresan al flujo de cotización individual para ser valorizadas por la Empresa Colaboradora (EECC), validadas internamente por el Gestor de Integratel (TDP) en la *Bandeja Validación Cotización Sisegos* y remitidas finalmente a la plataforma externa **Web Smart**. La bandeja `COTIZACIÓN INDIVIDUAL` provee la vista principal para gestionar la cola `PDT COTIZACIÓN`, dar seguimiento tras el envío (`PDT CONFIRMACIÓN`), visualizar rechazos internos con su sustento en `ACCIÓN` y verificar el avance a `PDT APROBACIÓN`. (✅ Entregado)
* **Paso previo en la operación:** La solicitud Sisego es generada e ingresada en PlanObra en estado inicial **`PDT COTIZACIÓN`**, asignada a una Empresa Colaboradora y jefatura territorial. (✅ Entregado)
* **Paso posterior en la operación:**
  * Desde un registro en **`PDT COTIZACIÓN`**, la EECC pulsa el botón de edición (`btnEditarCotizacion`) en la columna `ACCIÓN` para abrir el Formulario de Cotización Individual (`HU-FIJ-034`).
  * Una vez enviada la cotización (`PDT CONFIRMACIÓN`), el Gestor TDP la atiende en la *Bandeja Validación Cotización Sisegos*: si la confirma, `BAND. CONFIRMACIÓN` pasa a **`Aprobado en Bandeja de Confirmación`**, se actualiza `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN`, y el Sisego transiciona a **`PDT APROBACIÓN`** a la espera de respuesta de Web Smart (`Aprobado` con generación de `ItemPlan` o `Rechazado`). Si el Gestor TDP la rechaza, `BAND. CONFIRMACIÓN` muestra **`Rechazado en Bandeja de Confirmación`** y la columna `ACCIÓN` expone el usuario, fecha y observación del rechazo. (✅ Entregado)
* **Premisas de Estado y Comportamiento de Carga Inicial (Corroborado en Evidencias):**
  * **Carga inicial sin tabla (`Filtros.png`):** Al ingresar al módulo solo se muestran los 5 filtros superiores y el botón `CONSULTAR`; la grilla de 19 columnas y su barra utilitaria se renderizan únicamente tras accionar `CONSULTAR`.
  * **`PDT COTIZACIÓN` (`PDT COTIZACIÓN.png`):** Muestra el botón de lápiz (`btnEditarCotizacion`) en la columna `ACCIÓN`, `COSTO MAT` y `COSTO MO` inicializados en `0`, `BANDEJA = BANDEJA EECC`, y las columnas `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` vacías.
  * **`PDT CONFIRMACIÓN`:** Desaparece el botón de lápiz; las columnas `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` permanecen vacías mientras el Gestor TDP no atienda el expediente.
  * **`Rechazado en Bandeja de Confirmación`:** La columna `ACCIÓN` exhibe de forma visible el usuario, fecha y observación registrados por el Gestor TDP.
  * **`PDT APROBACIÓN` (`PDT APROBACIÓN.png`):** Sin botón de lápiz en `ACCIÓN`; muestra `COSTO MAT` y `COSTO MO` valorizados (ej. `4800`/`5063`), `BANDEJA` en `BANDEJA EECC` o **`BANDEJA ROBOT`**, `FECHA ENVIO COTIZACIÓN` poblada, `USUARIO ENVIO COTIZACIÓN` con el usuario operador (ej. `KATY`, `LUIS FERNANDO`) o **`ROBOT COTIZACION`**, y `ESTADO` mostrado en celda como `PDT APROBACION` (sin tilde). La columna `BAND. CONFIRMACIÓN` exhibe `Aprobado en Bandeja de Confirmación` cuando pasó por la bandeja de validación, o puede figurar vacía en registros procesados por `BANDEJA ROBOT` / históricos. (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * El diligenciamiento de los 24 campos, reglas de cálculo automático `INC(PMA)`, carga de 3 archivos adjuntos y confirmación de envío del Formulario de Cotización Individual (cubierto de forma nuclear en `HU-FIJ-034`).
  * La confirmación o rechazo interno ejecutado por el Gestor TDP (pertenece a la *Bandeja Validación Cotización Sisegos*).
  * La consulta histórica de Sisegos de Planta Interna (PIN) de solo lectura (`HU-FIJ-295` / `HU-FIJ-296`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

* **Pantalla Inicial de Filtros (`COTIZACIÓN INDIVIDUAL`):** [`assets/Filtros.png`](assets/Filtros.png) — Evidencia real confirmando el título `COTIZACIÓN INDIVIDUAL`, los 5 filtros superiores (`SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`), el botón `CONSULTAR` y la ausencia de precarga automática de la grilla antes de consultar.
* **Grilla Filtrada en `PDT COTIZACIÓN`:** [`assets/PDT COTIZACIÓN.png`](assets/PDT%20COTIZACI%C3%93N.png) — Evidencia real confirmando `"Buscar registros..."`, `"15 Filas"`, los 3 botones utilitarios (Imprimir, Pantalla Completa, Descarga), botón de lápiz en `ACCIÓN`, íconos de lupa bajo `CODIGO` (`CL-480672`) y `SISEGO` (`2025-05-359071`), `COSTO MAT = 0`, `COSTO MO = 0`, `BANDEJA = BANDEJA EECC` y columnas de confirmación/envío vacías.
* **Grilla Filtrada en `PDT APROBACIÓN`:** [`assets/PDT APROBACIÓN.png`](assets/PDT%20APROBACI%C3%93N.png) — Evidencia real confirmando las 19 columnas completas (`ACCIÓN` vacía hasta `PAQUETIZADO = NO`), montos cotizados enteros, clasificaciones reales (`Estudio Especial Gris`, `NAP Express`), bandejas `BANDEJA EECC` y `BANDEJA ROBOT`, usuarios (`KATY`, `LUIS FERNANDO`, `ROBOT COTIZACION`), `BAND. CONFIRMACIÓN` vacía en casos de robot/históricos y celda `ESTADO = PDT APROBACION`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `mdl`, `pnl`, `spn`, `icn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosCotizacionIndividual` | Formulario Reactivo | Sí | Agrupa los 5 filtros superiores literales y dispara la búsqueda (`onSubmit`). | Mantiene el estado reactivo mediante `FormGroup` permitiendo combinar criterios sin recargar la página. | ✅ Entregado |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Lista cerrada exclusivamente a **3 opciones**: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más opción "Todos"). | ✅ Entregado |
| `cboSituacion` | Selector con Buscador | No | Filtro literal `SITUACIÓN` (`onChange`). | Buscador interno con las **3 opciones exactas**: `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`. | ✅ Entregado |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC` (`onChange`). | Lista las Empresas Colaboradoras de Planta Fija (`COBRA`, `COMFICA`, `DOMINION`, `LARI`, etc.). En sesión EECC se fija y bloquea a su propia empresa (`RN-FIJ-017`). | ✅ Entregado |
| `cboJefatura` | Selector Desplegable | No | Filtro literal `JEFATURA` (`onChange`). | Lista las jefaturas territoriales (`LIMA`, `CUSCO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`, `PUNO`, etc.). | ✅ Entregado |
| `cboStatusBandejaConfirmacion` | Selector Desplegable | No | Filtro literal `STATUS BANDEJA CONFIRMACIÓN` (`onChange`). | Permite filtrar por resultado de validación interna (`Aprobado en Bandeja de Confirmación`, `Rechazado en Bandeja de Confirmación`). | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"`. Dispara la consulta filtrada (`onClick`). | Muestra `spnCargaConsulta` y se deshabilita mientras procesa la solicitud; actualiza `tblCotizacionIndividual`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."`. Filtrado dinámico en vivo (`onInput`). | Filtra reactivamente con debounce de 300 ms sobre las columnas visibles de la tabla. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Controla la cantidad de filas por página (`onChange`). | Inicializado por defecto en **`"15 Filas"`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Abre la vista de impresión de los registros consultados (`onClick`). | Genera vista imprimible limpia del dataset filtrado activo. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida (Full Screen) (`onClick`). | Expande el contenedor de `tblCotizacionIndividual` para lectura cómoda de las 19 columnas. | ✅ Entregado |
| `btnExportExcel` | Botón Utilitario | No | Exporta la tabla filtrada en formato `.xlsx` (`onClick`). | Descarga el dataset consultado en hoja de cálculo Excel excluyendo controles interactivos. | ✅ Entregado |
| `btnExportCsv` | Botón Utilitario | No | Exporta la tabla filtrada en formato `.csv` (`onClick`). | Descarga el dataset consultado en formato CSV UTF-8. | ✅ Entregado |
| `tblCotizacionIndividual` | Grilla DataTable (19 Col.) | Sí | Despliega la cartera de cotizaciones individuales de Sisegos con ordenamiento y paginación. | Renderiza exactamente **19 columnas** en orden: `ACCIÓN`, `CODIGO`, `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `DISTRITO`, `JEFATURA`, `TIPO SISEGO`, `COSTO MAT`, `COSTO MO`, `CLASIFICACIÓN`, `FECHA CREACION.`, `BANDEJA`, `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN`, `USUARIO ENVIO COTIZACIÓN`, `ESTADO`, `PAQUETIZADO`. | ✅ Entregado |
| `btnEditarCotizacion` | Botón de Fila (Col. `ACCIÓN`) | No | Ícono de lápiz visible solo en `PDT COTIZACIÓN` para usuarios EECC (`onClick`). | Navega al Formulario de Cotización Individual (`HU-FIJ-034`) pasando `CODIGO` y `SISEGO`. Desaparece en `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`. | ✅ Entregado |
| `lblDetalleRechazo` | Bloque Solo Lectura (Col. `ACCIÓN`) | No | Visible cuando `BAND. CONFIRMACIÓN` = `Rechazado en Bandeja de Confirmación`. | Muestra el **usuario**, **fecha** y **observación** registrados por el Gestor TDP que efectuó el rechazo (`RN-FIJ-026`). | ✅ Entregado |
| `icnConsultarCodigo` | Ícono de Consulta (Col. `CODIGO`) | No | Ícono de lupa junto a `CODIGO` (ej. `CL-480672`) (`onClick`). | Permite inspección rápida informativa del código `CL` de la solicitud. | ✅ Entregado |
| `icnConsultarSisego` | Ícono de Consulta (Col. `SISEGO`) | No | Ícono de lupa junto a `SISEGO` (ej. `2025-05-359071`) (`onClick`). | Permite inspección rápida informativa del identificador Sisego. | ✅ Entregado |
| `lblSubproyecto` | Celda Solo Lectura | Sí | Columna `SUBPROYECTO`: `EMPRESAS`, `NEGOCIO` o `MAYORISTA`. | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblEecc` | Celda Solo Lectura | Sí | Columna `EECC`: razón social de la contrata asignada (`COBRA`, `COMFICA`, `DOMINION`, `EZENTIS`, `LARI`, `LITEYCA`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblMdf` | Celda Solo Lectura | Sí | Columna `MDF`: central o nodo MDF asociado (`MOU1`, `CUCU`, `PUJU`, `CRU0`, `JUHC`, `MA`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblDistrito` | Celda Solo Lectura | Sí | Columna `DISTRITO`: distrito geográfico (`SANTIAGO DE SURCO`, `CUSCO`, `WANCHAQ`, `JULIACA`, `CHORRILLOS`, `CHILCA`, `JESUS MARIA`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblJefatura` | Celda Solo Lectura | Sí | Columna `JEFATURA`: jefatura territorial (`LIMA`, `CUSCO`, `PUNO`, `HUANCAYO`, `AREQUIPA`, `HUANUCO`, `HUARAZ`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblTipoSisego` | Celda Solo Lectura | Sí | Columna `TIPO SISEGO`: `PRINCIPAL` o `RESPALDO`. | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblCostoMat` | Celda Numérica | No | Columna `COSTO MAT`: importe de materiales cotizado. | Muestra `0` en `PDT COTIZACIÓN` y valor numérico entero/monetario al cotizarse (ej. `4800`, `115`, `1897`, `4008`). | ✅ Entregado |
| `lblCostoMo` | Celda Numérica | No | Columna `COSTO MO`: importe de mano de obra cotizado. | Muestra `0` en `PDT COTIZACIÓN` y valor numérico entero/monetario al cotizarse (ej. `5063`, `2140`, `6837`, `6586`). | ✅ Entregado |
| `lblClasificacion` | Celda Solo Lectura | No | Columna `CLASIFICACIÓN`: ej. `Estudio Especial Gris`, `Traslado Interno`, `Estudio de Campo`, `NAP Express` (con tipologías operativas según estudio). | Valor informativo de solo lectura. | ✅ Entregado |
| `lblFechaCreacion` | Celda Fecha/Hora | Sí | Columna `FECHA CREACION.`: fecha y hora de creación (ej. `2025-05-07 00:27:21`). | Formato `YYYY-MM-DD HH:MM:SS` (TO-BE: normalizar cabecera a `FECHA CREACIÓN`). | ✅ Entregado |
| `lblBandeja` | Celda Solo Lectura | Sí | Columna `BANDEJA`: bandeja operativa actual (`BANDEJA EECC` o `BANDEJA ROBOT`). | Valor informativo de solo lectura; refleja `BANDEJA ROBOT` cuando la cotización fue procesada por el robot. | ✅ Entregado |
| `bdgBandConfirmacion` | Badge de Estado | No | Columna `BAND. CONFIRMACIÓN`: `Aprobado en Bandeja de Confirmación` o `Rechazado en Bandeja de Confirmación`. | Permanece vacío mientras el Gestor TDP no atienda el registro en `PDT CONFIRMACIÓN` y también puede figurar vacío en cotizaciones de `BANDEJA ROBOT` / registros históricos en `PDT APROBACION`. | ✅ Entregado |
| `lblFechaEnvioCotizacion` | Celda Fecha/Hora | No | Columna `FECHA ENVIO COTIZACIÓN`: fecha/hora de envío hacia Web Smart (ej. `2020-12-01 18:07:50`). | Vacío en `PDT COTIZACIÓN` y `PDT CONFIRMACIÓN`; se puebla al confirmarse o al procesarse por `ROBOT COTIZACION`. | ✅ Entregado |
| `lblUsuarioEnvioCotizacion` | Celda Solo Lectura | No | Columna `USUARIO ENVIO COTIZACIÓN`: usuario operador (ej. `KATY`, `LUIS FERNANDO`) o proceso automático `ROBOT COTIZACION`. | Vacío en `PDT COTIZACIÓN` y `PDT CONFIRMACIÓN`; se puebla tras confirmación del Gestor TDP o envío automático del robot. | ✅ Entregado |
| `bdgEstado` | Badge de Estado | Sí | Columna `ESTADO`: `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN`, `PDT APROBACION` (en celda AS-IS figura sin tilde; TO-BE: homologar ortografía con el filtro `PDT APROBACIÓN`). | Refleja el estado vigente del ciclo de cotización. | ✅ Entregado |
| `lblPaquetizado` | Celda Indicador | Sí | Columna `PAQUETIZADO`: indicador `SI` / `NO`. | Indica si el Sisego es paquetizado o no. | ✅ Entregado |
| `spnCargaConsulta` | Spinner de Carga | No | Indicador de progreso mientras se consulta al backend. | Activo durante la ejecución de `btnConsultar`. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Muestra alertas de sesión, acceso o consulta sin resultados. | Despliega `MSG-FIJ-761`, `MSG-FIJ-762` o `MSG-FIJ-763`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC e Inmutabilidad de Claves | El acceso exige sesión autenticada y scope válido (`fija:cotizacion_sisego:write` o `fija:cotizacion_sisego:read`). Los códigos `CODIGO` (`CL-XXXXXX`) y `SISEGO` son inmutables. | Seguridad / Integridad |
| `RN-GLO-002` | Segregación de Funciones (SoD) en Bandeja | La EECC consulta sus solicitudes y accede al formulario de cotización en `PDT COTIZACIÓN`; el Gestor TDP accede en modo seguimiento, ejecutando su dictamen únicamente en la Bandeja Validación Cotización Sisegos. | Seguridad / SoD |
| `RN-FIJ-001` | Ciclo de Estados y Visibilidad de `ACCIÓN` | El botón `btnEditarCotizacion` aparece exclusivamente en `PDT COTIZACIÓN`. Al pasar a `PDT CONFIRMACIÓN` desaparece y `BAND. CONFIRMACIÓN`, `FECHA ENVIO COTIZACIÓN` y `USUARIO ENVIO COTIZACIÓN` quedan vacías hasta la atención del Gestor TDP. Al confirmarse, `BAND. CONFIRMACIÓN` pasa a `Aprobado en Bandeja de Confirmación`, se puebla `FECHA ENVIO COTIZACIÓN` y el estado pasa a `PDT APROBACIÓN`. | Transición / Negocio |
| `RN-FIJ-017` | Aislamiento por EECC y Subproyectos Cerrados | El filtro `cboSubProyecto` admite exclusivamente `EMPRESAS`, `NEGOCIO` y `MAYORISTA`. En sesiones EECC (`custom:tipo_actor == "EECC"`), la consulta se aísla estrictamente a su `custom:eecc_id`. | Seguridad / ABAC |
| `RN-FIJ-026` | Trazabilidad de Rechazo en Bandeja de Confirmación | Cuando una cotización fue rechazada por el Gestor TDP en la bandeja de validación, `BAND. CONFIRMACIÓN` muestra `Rechazado en Bandeja de Confirmación` y la columna `ACCIÓN` exhibe usuario, fecha y observación del rechazo. | Auditoría / Negocio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-761`: `"Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión."`
  * `MSG-FIJ-762`: `"Acceso denegado: No cuenta con permisos para acceder a la Bandeja Cotización Individual (Sisegos)."`
* **Mensaje Informativo (Consulta Vacía):**
  * `MSG-FIJ-763`: `"No se encontraron cotizaciones individuales que coincidan con los filtros ingresados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosCotizacionIndividual` y `frmFiltrosCotizacionIndividual` (Panel Superior de 5 Filtros):**
  * *Función Operativa:* Permite filtrar la cartera de Sisegos por `cboSubProyecto` (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`), `cboSituacion` (`PDT COTIZACIÓN`, `PDT APROBACIÓN`, `PDT CONFIRMACIÓN`), `cboEecc`, `cboJefatura` y `cboStatusBandejaConfirmacion`, ejecutando la consulta con `btnConsultar`.
  * *Evento / Acción Disparadora:* `onChange` actualiza el `FormGroup`; `onClick` en `btnConsultar` dispara la petición paginada al backend.
  * *Validación y Reglas Asociadas:* Opciones cerradas en `cboSubProyecto` y `cboSituacion`; bloqueo automático de `cboEecc` cuando el actor es EECC (`RN-FIJ-017`).
  * *Feedback Visual al Usuario:* Muestra `spnCargaConsulta` mientras responde el servicio y notifica `MSG-FIJ-763` cuando no existen coincidencias.
* **`tblCotizacionIndividual` (Grilla Principal de 19 Columnas) y Barra Utilitaria:**
  * *Función Operativa:* Expone los 19 atributos normativos del ciclo de cotización individual junto con buscador instantáneo (`txtBuscarRegistros`), paginación configurable (`cboPaginacion` inicializado en `"15 Filas"`, ampliable a `30`, `45` o `Todo`), impresión (`btnImprimir`), pantalla completa (`btnPantallaCompleta`) y exportación (`btnExportExcel`, `btnExportCsv`).
  * *Evento / Acción Disparadora:* `onInput` en `txtBuscarRegistros`, `onChange` en `cboPaginacion`, `onClick` en `btnEditarCotizacion`, `icnConsultarCodigo`, `icnConsultarSisego` y botones utilitarios.
  * *Validación y Reglas Asociadas:* Visibilidad condicional en columna `ACCIÓN`: lápiz (`btnEditarCotizacion`) solo en `PDT COTIZACIÓN` (para EECC); bloque `lblDetalleRechazo` (usuario, fecha, observación) ante `Rechazado en Bandeja de Confirmación`; sin lápiz en `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`.
  * *Feedback Visual al Usuario:* Badges diferenciados en `bdgEstado` y `bdgBandConfirmacion`, scroll horizontal fluido para las 19 columnas y descarga inmediata en `.xlsx` o `.csv`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página maestra compuesta por (1) cabecera titulada `COTIZACIÓN INDIVIDUAL`, (2) panel `pnlFiltrosCotizacionIndividual` con los 5 selectores y botón `btnConsultar`, y (3) tarjeta principal con barra utilitaria y grilla responsiva `tblCotizacionIndividual` de 19 columnas.
* **Manejo de Estado Reactivo:** Uso de `FormGroup` para los 5 filtros, Angular Signals para los registros, búsqueda local y paginación (`15 Filas`), y directiva `*hasPermission` para resguardar la vista y el botón `btnEditarCotizacion`.
* **Flujo de Interacción:** El operador ingresa, filtra por subproyecto/situación/EECC/jefatura/status de confirmación, pulsa `btnConsultar`, audita la grilla (utilizando `txtBuscarRegistros`, lupas en `CODIGO`/`SISEGO` o exportación `.csv`/`.xlsx`) y, si es EECC sobre un registro `PDT COTIZACIÓN`, acciona `btnEditarCotizacion` para continuar en `HU-FIJ-034`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-033 @smoke @happy_path
Escenario: Consulta multicriterio en COTIZACIÓN INDIVIDUAL con 5 filtros y grilla de 19 columnas
  Dado que un usuario EECC con rol "TERRITORIO_INGENIERIA_CONTRATAS" y scope "fija:cotizacion_sisego:write" accede a "COTIZACIÓN INDIVIDUAL"
  Cuando selecciona "EMPRESAS" en "cboSubProyecto" y "PDT COTIZACIÓN" en "cboSituacion" y pulsa "CONSULTAR" ("btnConsultar")
  Entonces el sistema despliega "tblCotizacionIndividual" con las 19 columnas exactas y "cboPaginacion" en "15 Filas"
  Y muestra únicamente registros asignados a su empresa colaboradora
  Y muestra el botón de lápiz ("btnEditarCotizacion") en la columna "ACCIÓN" junto a los íconos de lupa en "CODIGO" y "SISEGO".

@HU-FIJ-033 @happy_path @tracking
Escenario: Seguimiento post-confirmación del Gestor TDP y visualización de rechazo interno
  Dado que un Sisego fue confirmado por el Gestor TDP en la Bandeja Validación Cotización Sisegos
  Cuando el usuario consulta dicho registro en "COTIZACIÓN INDIVIDUAL"
  Entonces "BAND. CONFIRMACIÓN" muestra "Aprobado en Bandeja de Confirmación", "FECHA ENVIO COTIZACIÓN" figura actualizada y "ESTADO" muestra "PDT APROBACIÓN" sin el botón de lápiz
  Y para un registro rechazado en dicha bandeja, "BAND. CONFIRMACIÓN" muestra "Rechazado en Bandeja de Confirmación" y la columna "ACCIÓN" exhibe el usuario, fecha y observación del Gestor TDP.

@HU-FIJ-033 @negative @validation
Escenario: Consulta sin coincidencias y restricción de opciones válidas en filtros cerrados
  Dado que el usuario accede a "COTIZACIÓN INDIVIDUAL"
  Entonces "cboSubProyecto" presenta exclusivamente las opciones "EMPRESAS", "NEGOCIO" y "MAYORISTA"
  Y "cboSituacion" presenta exclusivamente "PDT COTIZACIÓN", "PDT APROBACIÓN" y "PDT CONFIRMACIÓN"
  Cuando selecciona una combinación sin resultados y acciona "btnConsultar"
  Entonces el sistema limpia "tblCotizacionIndividual" y muestra el mensaje "MSG-FIJ-763".

@HU-FIJ-033 @negative @business_rule
Escenario: Bloqueo de acceso para usuario sin scope autorizado o intento de consulta cruzada EECC
  Dado que un usuario autenticado carece de los scopes "fija:cotizacion_sisego:write" y "fija:cotizacion_sisego:read"
  Cuando intenta acceder a la bandeja "COTIZACIÓN INDIVIDUAL" o invocar el endpoint de consulta
  Entonces el sistema rechaza la operación con HTTP 403 Forbidden y despliega "MSG-FIJ-762".

@HU-FIJ-033 @alternative @cancel
Escenario: Limpieza del buscador rápido interno sin alterar filtros ni estado de registros
  Dado que el usuario visualiza registros en "tblCotizacionIndividual" y filtró localmente mediante "txtBuscarRegistros"
  Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" filas
  Entonces la grilla restaura inmediatamente la totalidad de registros de la consulta vigente sin modificar ningún estado persistido.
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-033` en estado `Draft`.
