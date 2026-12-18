---
id: "HU-FIJ-042"
title: "Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-VALCOTI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-validar_cotizacion_red.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-302"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-VAL-04"
legacy_reference:
  route: "/valCoti"
  permission_db_id: 115
  endpoint: "controllers/cf_cotizacion/C_validar_cotizacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-042`  
> **Flujo Origen:** `FL-FIJ-RT-VALCOTI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-042` (✅ Entregado)
* **Título de la Historia:** Consulta Exclusiva TDP, 4 Filtros en Cascada y Grilla de 14 Columnas con EVIDENCIA y ACCIONES en Validar Cotización Red (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Validar Cotización Red (`VALIDAR COTIZACION`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`DESPLIEGUE_APAGADOS_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_VERTICAL_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `SEGOPE_SOD_ANALISTA`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder de forma exclusiva como Gestor TDP a `VALIDAR COTIZACION`, filtrar las cotizaciones enviadas por las Empresas Colaboradoras mediante los 4 filtros literales (`ItemPlan`, `EECC`, `Proyecto` y `SubProyecto` dependiente) accionando `BUSCAR`, visualizar la grilla de 14 columnas incorporando explícitamente los encabezados TO-BE **`EVIDENCIA`** (Columna 1) y **`ACCIONES`** (Columna 14) junto con `USUARIO ENVIO` y `FECHA ENVIO` exactos de la EECC, y operar el buscador `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), pie `Showing X to Y of Z entries` / `Ningún dato disponible en esta tabla`, impresión, pantalla completa y exportación en `Excel (.xlsx)` y `CSV (.csv)` (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar, priorizar y auditar con segregación estricta de funciones (bloqueando todo acceso EECC) las cotizaciones de Red Fija pendientes de dictamen técnico-presupuestal, asegurando trazabilidad exacta del usuario y fecha de envío (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP, 17 perfiles):**
  * `DESPLIEGUE_APAGADOS_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_VERTICAL_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `OYM_CENTROLIMA_GESTOR`, `OYM_NORORIENTE_GESTOR`, `OYM_JEFE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `SEGOPE_SOD_ANALISTA`.
  * **Exclusión Mandatoria:** La Empresa Colaboradora (EECC) **no tiene acceso** a este módulo.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:validar_cotizacion_red:write` (o `fija:admin:soporte` / `fija:sod_validar_cotizacion:audit`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (rechazo inmediato cuando `custom:tipo_actor == "EECC"`).
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y `*hasPermission="['fija:validar_cotizacion_red:write', 'fija:admin:soporte', 'fija:sod_validar_cotizacion:audit']"`. Los perfiles de auditoría SoD ven la grilla sin controles mutacionales si no poseen scope de escritura.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/cotizaciones-red/validacion` y `GET /api/v1/fija/catalogos/proyectos/{proyectoId}/subproyectos` protegidos con `@PreAuthorize` validando `custom:tipo_actor == 'TDP'`. Retorna HTTP `401` (`MSG-FIJ-841`) y HTTP `403` (`MSG-FIJ-842`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que la EECC envía formalmente una cotización desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`), el expediente desaparece de la bandeja de registro para TDP e ingresa automáticamente a `VALIDAR COTIZACION` para su revisión por el Gestor de Integratel. En el AS-IS las columnas 1 y 14 carecen de encabezado; en el modelo TO-BE se nombran explícitamente **`EVIDENCIA`** y **`ACCIONES`**. Asimismo, `USUARIO ENVIO` (ej. `BMESA3`) y `FECHA ENVIO` (`DD/MM/YYYY`) exhiben la autoría exacta de la EECC y deben mantenerse 100% coherentes con el historial y con `Consulta Cotización Red`. (✅ Entregado)
* **Paso previo en la operación:** La EECC envió la cotización en Etapa 4 desde `REGISTRAR COTIZACIÓN` (`HU-FIJ-302`). (✅ Entregado)
* **Paso posterior en la operación:** Desde las 14 columnas de la grilla, el Gestor TDP revisa la evidencia adjunta (`HU-FIJ-304`) y ejecuta uno de los 3 dictámenes excluyentes en `ACCIONES`: Aprobar con control CAPEX/OPEX y Solicitud OC (`HU-FIJ-305`), Devolver como rollback (`HU-FIJ-306`) o Rechazar (`HU-FIJ-307`). (✅ Entregado)
* **Premisas de Estado:** Solo ingresan obras en `Pre Registro` con cotización enviada a validación (proyectos generales de Red Fija; los proyectos `MAYORISTA` se enrutan a `VALIDAR COTIZACIÓN MAYORISTA`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La descarga/apertura de la evidencia de la Columna 1 (`HU-FIJ-304`).
  * Los dictámenes de Aprobación CAPEX/OPEX + OC (`HU-FIJ-305`), Devolución (`HU-FIJ-306`) y Rechazo (`HU-FIJ-307`). (✅ Entregado)

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosValidarCotizacion` | Formulario Reactivo | Sí | Agrupa los 4 filtros superiores y dispara la consulta (`onSubmit`). | Mantiene filtros activos sin recargar la página. | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ItemPlan`, placeholder `ItemPlan` (`onInput`). | Búsqueda directa por código de ItemPlan. | ✅ Entregado |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC`, placeholder `Seleccionar EECC` (`onChange`). | Lista Empresas Colaboradoras remitentes (`DOMINION`, `TECHTRONIC`, `LARI`, `COMFICA`, etc.). | ✅ Entregado |
| `cboProyecto` | Selector Desplegable | No | Filtro literal `Proyecto`, placeholder `Seleccionar Proyecto` (`onChange`). | Filtra por proyecto macro y dispara la carga dependiente de `cboSubProyecto`. | ✅ Entregado |
| `cboSubProyecto` | Selector Dependiente | No | Filtro literal `SubProyecto`, placeholder `Seleccionar SubProyecto` (`onChange`). | **Dependiente de `cboProyecto`:** lista dinámicamente los subproyectos del proyecto seleccionado. | ✅ Entregado |
| `btnBuscar` | Botón de Acción Principal | Sí | Rotulado `"BUSCAR"` con ícono de lupa (`onClick`). | Muestra `spnCargaGrilla` y refresca `tblValidarCotizacionRed`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en vivo (debounce 300 ms) sobre las columnas visibles. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas por página (`onChange`). | Inicializado en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` / `btnPantallaCompleta` / `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Imprimir pantalla, Full Screen y exportación `Excel (.xlsx)` / `CSV (.csv)` (`onClick`). | Operan sobre el conjunto filtrado activo excluyendo botones de acción. | ✅ Entregado |
| `tblValidarCotizacionRed` | Grilla DataTable (14 Col.) | Sí | Despliega exactamente las **14 columnas** con pie `Showing X to Y of Z entries` y aviso vacío `Ningún dato disponible en esta tabla`. | Orden exacto con normalización TO-BE: `EVIDENCIA` (Col. 1), `ITEM PLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL`, `PROYECTO`, `SUB PROYECTO`, `EECC`, `JEFATURA`, `REGION`, `ESTADO PLAN`, `FECHA ENVIO`, `USUARIO ENVIO`, `ACCIONES` (Col. 14). | ✅ Entregado |
| `btnVerEvidencia` | Botón de Fila (Col. `EVIDENCIA`) | Sí | Abre/descarga el archivo de evidencia remitido por la EECC (`onClick` → `HU-FIJ-304`). | Columna 1 renombrada explícitamente como `EVIDENCIA` en TO-BE. | ✅ Entregado |
| `lblItemplan` / `lblMontoMo` / `lblMontoMat` / `lblMontoTotal` | Celdas Solo Lectura | Sí | `ITEM PLAN`, `MONTO MO`, `MONTO MAT`, `MONTO TOTAL` (`MO + MAT`). | Formateo monetario a 2 decimales. | ✅ Entregado |
| `lblProyecto` / `lblSubProyecto` / `lblEecc` / `lblJefatura` / `lblRegion` / `lblEstadoPlan` | Celdas Solo Lectura | Sí | Metadatos (`PLAN MONETIZACION 2023`, `CUENTA AJENA`, `EMERGENCIAS LIMA`, `Pre Registro`, etc.). | Solo lectura. | ✅ Entregado |
| `lblFechaEnvio` / `lblUsuarioEnvio` | Celdas de Trazabilidad | Sí | `FECHA ENVIO` (`DD/MM/YYYY`, ej. `18/12/2026`) y `USUARIO ENVIO` (usuario EECC, ej. `BMESA3`). | Consistencia SSOT exacta con `Historial de acciones` y `Consulta Cotización Red`. | ✅ Entregado |
| `btnDevolverCotizacion` / `btnAceptarCotizacion` / `btnRechazarCotizacion` | 3 Botones de Fila (Col. `ACCIONES`) | Sí | Disparan respectivamente Devolver (`HU-FIJ-306`), Aceptar (`HU-FIJ-305`) y Rechazar (`HU-FIJ-307`) (`onClick`). | Columna 14 renombrada explícitamente como `ACCIONES` en TO-BE. | ✅ Entregado |
| `spnCargaGrilla` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de carga y alertas de sesión/acceso (`MSG-FIJ-841`, `MSG-FIJ-842`). | Activo durante consultas. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige `custom:tipo_actor == "TDP"` y scope `fija:validar_cotizacion_red:write` (o soporte/SoD); bloquea todo perfil EECC con HTTP `403` (`MSG-FIJ-842`). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad de `USUARIO ENVIO` y `FECHA ENVIO` | Exhibe exactamente al usuario EECC remitente y la fecha de envío (`DD/MM/YYYY`), coincidiendo con `Historial de acciones` y `Consulta Cotización Red`. | Auditoría |
| `RN-FIJ-001` | Cartera en `Pre Registro` Pendiente de Validación | Lista únicamente obras enviadas por EECC desde `REGISTRAR COTIZACIÓN` pendientes de dictamen (retirándose inmediatamente al ser devueltas, aprobadas o rechazadas). | Negocio |
| `RN-VAL-04` | Estandarización TO-BE de Encabezados `EVIDENCIA` y `ACCIONES` | Nombra explícitamente las Columnas 1 (`EVIDENCIA`) y 14 (`ACCIONES`) en la grilla de 14 columnas. | Usabilidad / TO-BE |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-841`: `"Su sesión ha expirado, ingrese nuevamente!!"`
  * `MSG-FIJ-842`: `"Acceso denegado: Se requiere autorización exclusiva para Gestores de Integratel (TDP) en Validar Cotización Red."`
* **Texto de Tabla Vacía:**
  * `"Ningún dato disponible en esta tabla"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosValidarCotizacion` (`txtItemplan`, `cboEecc`, `cboProyecto`, `cboSubProyecto`, `btnBuscar`):**
  * *Función Operativa:* Permite filtrar la cartera pendiente por código, EECC, proyecto y subproyecto en cascada.
  * *Evento / Acción Disparadora:* `onChange` en `cboProyecto` puebla dinámicamente `cboSubProyecto`; `onClick` en `btnBuscar` actualiza la grilla.
  * *Validación y Reglas Asociadas:* Acceso exclusivo TDP (`RN-GLO-001`).
  * *Feedback Visual al Usuario:* Spinner `spnCargaGrilla` y texto `"Ningún dato disponible en esta tabla"` cuando no hay registros.
* **`tblValidarCotizacionRed` (14 Columnas con `EVIDENCIA` y `ACCIONES`):**
  * *Función Operativa:* Despliega los 14 atributos normativos junto a `txtBuscarRegistros`, `cboPaginacion` (`15 Registros` por defecto, `30`, `45`, `Todo`), impresión, Full Screen, exportación `.xlsx`/`.csv` y pie `Showing X to Y of Z entries`.
  * *Evento / Acción Disparadora:* `onClick` en `btnVerEvidencia`, `btnDevolverCotizacion`, `btnAceptarCotizacion`, `btnRechazarCotizacion` y barra utilitaria.
  * *Validación y Reglas Asociadas:* `MONTO TOTAL = MONTO MO + MONTO MAT`; consistencia exacta de `USUARIO ENVIO` y `FECHA ENVIO`.
  * *Feedback Visual al Usuario:* Encabezados visibles `EVIDENCIA` y `ACCIONES` y remoción reactiva de filas procesadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Consola titulada `VALIDAR COTIZACION` con tarjeta superior de 4 filtros en cascada + `BUSCAR` y grilla responsiva de 14 columnas con scroll horizontal controlado.
* **Manejo de Estado Reactivo:** `FormGroup` con carga reactiva de `cboSubProyecto`, Angular Signals para paginación/búsqueda local y directiva `*hasPermission`.
* **Flujo de Interacción:** El Gestor TDP filtra por proyecto/subproyecto o EECC, pulsa `BUSCAR`, audita `USUARIO ENVIO` / `FECHA ENVIO` y montos, abre la evidencia (`HU-FIJ-304`) y ejecuta el dictamen en `ACCIONES` (`HU-FIJ-305`, `HU-FIJ-306` o `HU-FIJ-307`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-042 @smoke @happy_path
Escenario: Consulta con cascada Proyecto -> SubProyecto y grilla de 14 columnas con encabezados TO-BE
  Dado que un Gestor de Integratel (TDP) con scope "fija:validar_cotizacion_red:write" accede a "VALIDAR COTIZACION"
  Cuando selecciona un proyecto en "cboProyecto"
  Entonces "cboSubProyecto" lista dinámicamente únicamente los subproyectos asociados a ese proyecto
  Cuando pulsa "btnBuscar" ("BUSCAR")
  Entonces "tblValidarCotizacionRed" despliega 14 columnas incluyendo "EVIDENCIA" (Columna 1) y "ACCIONES" (Columna 14) paginadas en "15 Registros"
  Y muestra "USUARIO ENVIO" (EECC) y "FECHA ENVIO" exactos junto con los botones de impresión, Full Screen, Excel y CSV.

@HU-FIJ-042 @negative @validation
Escenario: Visualización de estado vacío cuando los filtros no arrojan coincidencias
  Dado que el Gestor TDP ingresa un código inexistente en "txtItemplan" y pulsa "btnBuscar"
  Entonces la grilla despliega el texto "Ningún dato disponible en esta tabla" y el pie en 0 registros.

@HU-FIJ-042 @negative @business_rule
Escenario: Bloqueo absoluto de acceso para usuarios de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado posee "custom:tipo_actor" igual a "EECC"
  Cuando intenta ingresar a "VALIDAR COTIZACION" o invocar el endpoint de consulta
  Entonces el sistema deniega el acceso con HTTP 403 Forbidden y muestra "MSG-FIJ-842".

@HU-FIJ-042 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando los registros pendientes
  Dado que el Gestor TDP filtró visualmente la tabla escribiendo en "txtBuscarRegistros"
  Cuando borra el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
  Entonces la tabla restaura inmediatamente todos los expedientes pendientes sin alterar su estado.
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
- [x] La nomenclatura de controles UI cumple estrictamente el estándar Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, etc.).
- [x] Se detalló la función operativa, evento disparador y comportamiento reactivo de cada control.
- [x] La Sección 7 incluye escenarios `@happy_path`, `@validation`, `@business_rule` y `@cancel`.
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-042` en estado `Draft`.
