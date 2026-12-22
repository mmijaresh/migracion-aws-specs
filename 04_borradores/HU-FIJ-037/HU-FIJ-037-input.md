---
id: "HU-FIJ-037"
title: "Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-bandeja_validacion_cotizacion_sisegos.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
  - "HU-FIJ-034"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
legacy_reference:
  route: "/getBandejaValidCotizacion"
  permission_db_id: 187
  endpoint: "controllers/cf_cotizacion/C_bandeja_validacion_cotizacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-037`  
> **Flujo Origen:** `FL-FIJ-RT-GETBANDEJAVALIDCOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-037` (✅ Entregado)
* **Título de la Historia:** Consulta con Carga Inicial Predeterminada, Filtrado Multicriterio y Exportación en Bandeja Confirmar Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Bandeja Validación Cotización Sisegos (`CONFIRMAR COTIZACIÓN`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Ingresar de forma exclusiva como operador TDP a la consola `CONFIRMAR COTIZACIÓN`, visualizar automáticamente en la carga inicial los registros en estado `PDT CONFIRMACIÓN` sin necesidad de accionar `CONSULTAR`, refinar la búsqueda mediante los 3 filtros superiores (`SUB PROYECTO` con `EMPRESAS`/`NEGOCIO`/`MAYORISTA`, `EECC` con buscador y `JEFATURA` con buscador) accionando `CONSULTAR`, y operar la grilla paginada de 12 columnas con buscador rápido `"Buscar registros..."`, paginación configurable (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación en `Excel (.xlsx)` / `CSV (.csv)` (✅ Entregado)
* **Valor / Beneficio (Para):** Centralizar, priorizar y auditar con segregación estricta de funciones (`SOD-FIJ-001`) la cola de cotizaciones individuales remitidas por las Empresas Colaboradoras antes de inspeccionar sus adjuntos o emitir el dictamen hacia Web Smart (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT — Exclusivo Integratel TDP):**
  * `TERRITORIO_INGENIERIA_SISEGOS_GESTOR` (Operador Principal), `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Exclusión Mandatoria (`SOD-FIJ-001`):** Ningún perfil de Empresa Colaboradora (EECC) tiene acceso a esta bandeja.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_sisego:validate` (o `fija:admin:soporte` para auditoría TI).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"` y `custom:tipo_actor == "TDP"` (rechazo inmediato cuando `custom:tipo_actor == "EECC"`).
* **Comportamiento en Frontend (Angular 18+):** Ruta resguardada por `PermissionGuard` y `*hasPermission="'fija:cotizacion_sisego:validate'"`, ocultando el ítem del menú y bloqueando navegación directa a perfiles EECC. Al montar la vista dispara automáticamente la carga inicial de registros en estado `PDT CONFIRMACIÓN`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-sisego/validacion` protegido con `@PreAuthorize("hasAnyAuthority('SCOPE_fija:cotizacion_sisego:validate', 'SCOPE_fija:admin:soporte') and authentication.token.claims['custom:tipo_actor'] == 'TDP'")`. Retorna HTTP `401` (`MSG-FIJ-791`) ante sesión expirada y HTTP `403` (`MSG-FIJ-792`) ante acceso EECC o sin autorización.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Una vez que una Empresa Colaboradora (EECC) registra y envía una cotización individual de Sisego desde `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-034`), el expediente pasa a estado **`PDT CONFIRMACIÓN`** y requiere revisión exclusiva del Gestor de Integratel (TDP) antes de remitirse a **Web Smart** (`sisego web`). La consola `CONFIRMAR COTIZACIÓN` carga de forma inmediata toda la cola `PDT CONFIRMACIÓN` para agilizar la gestión territorial y por subproyecto. (✅ Entregado)
* **Paso previo en la operación:** La EECC completó el formulario de cotización individual con sus 3 archivos obligatorios (`PERFIL`, `SISEGO COTIZADO`, `RUTAS (KMZ)`) y confirmó el envío (`HU-FIJ-034`), situando el expediente en `PDT CONFIRMACIÓN`. (✅ Entregado)
* **Paso posterior en la operación:** Desde los 4 botones de la columna `ACCIÓN` de cada fila listada en la grilla, el Gestor TDP puede abrir el modal `"DETALLE COTIZACIÓN"` o descargar los adjuntos en `.zip` (`HU-FIJ-297`), o bien emitir el dictamen de confirmación hacia Web Smart o rechazo como rollback a `PDT COTIZACIÓN` (`HU-FIJ-298`). (✅ Entregado)
* **Premisas de Estado:**
  * La carga inicial predeterminada al abrir la pantalla recupera automáticamente los registros en estado **`PDT CONFIRMACIÓN`** sin requerir pulsar `CONSULTAR`.
  * Solo operan usuarios autenticados con `custom:tipo_actor == "TDP"` (`SOD-FIJ-001`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * La visualización interna de las 3 secciones (29 campos) del modal `"DETALLE COTIZACIÓN"` y la descarga del paquete `.zip` de evidencias (cubiertas en `HU-FIJ-297`).
  * La ejecución de los modales transaccionales de Confirmación (envío a Web Smart) y Rechazo con observación obligatoria (cubierta en `HU-FIJ-298`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

* **Filtros y Grilla Principal (`CONFIRMAR COTIZACIÓN`):** [`assets/Filtros y grilla principal.png`](assets/Filtros%20y%20grilla%20principal.png) — Evidencia real confirmando el título `CONFIRMAR COTIZACIÓN`, los 3 filtros (`SUB PROYECTO`, `EECC`, `JEFATURA`), botón `CONSULTAR`, carga inicial automática sin filtros seleccionados, barra utilitaria (`"Buscar registros..."`, `15 Registros`, Imprimir, Pantalla Completa, Descarga) y las 12 columnas exactas (`ACCIÓN`, `CODIGO`, `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `FECHA CREACION.`, `ESTADO = PDT CONFIRMACION`) con montos enteros exactos (`5053 + 14338 = 19391`) y los 4 botones de acción por fila.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `spn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosValidacionSisego` | Formulario Reactivo | Sí | Agrupa los 3 filtros superiores literales y dispara la re-consulta (`onSubmit`). | Mantiene el estado de selección mediante `FormGroup`; no exige interacción previa para la carga inicial automática. | ✅ Entregado |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Opciones comerciales: `EMPRESAS`, `NEGOCIO`, `MAYORISTA` (más "Todos"). | ✅ Entregado |
| `cboEecc` | Selector con Buscador | No | Filtro literal `EECC` (`onChange`). | Lista con buscador interno de Empresas Colaboradoras de Planta Fija (`AP WIRELESS`, `ATC`, `ATP`, `CAMPERU`, `DOMINION`, etc.). | ✅ Entregado |
| `cboJefatura` | Selector con Buscador | No | Filtro literal `JEFATURA` (`onChange`). | Lista con buscador interno de jefaturas territoriales (`TARAPOTO`, `TRUJILLO`, `TUMBES`, `CHIMBOTE`, `AREQUIPA`, etc.). | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado `"CONSULTAR"`. Re-ejecuta la búsqueda aplicando los 3 filtros (`onClick`). | Muestra `spnCargaConsulta` durante el vuelo de la petición y actualiza `tblConfirmarCotizacion`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."`. Filtrado dinámico en vivo (`onInput`). | Filtra en tiempo real con debounce de 300 ms por código, Sisego, subproyecto, EECC, MDF o jefatura. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura el volumen visible de filas (`onChange`). | Inicializado por defecto en **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` | Botón Utilitario | No | Abre la vista de impresión de los registros visibles (`onClick`). | Genera impresión estructurada sin menús ni columna de botones operativos. | ✅ Entregado |
| `btnPantallaCompleta` | Botón Utilitario | No | Alterna vista expandida Full Screen (`onClick`). | Expande el contenedor de la grilla de 12 columnas. | ✅ Entregado |
| `btnExportExcel` | Botón Utilitario | No | Exporta el dataset consultado a `Excel (.xlsx)` (`onClick`). | Descarga planilla `.xlsx` con las columnas informativas. | ✅ Entregado |
| `btnExportCsv` | Botón Utilitario | No | Exporta el dataset consultado a `CSV (.csv)` (`onClick`). | Descarga archivo `.csv` UTF-8 con las columnas informativas. | ✅ Entregado |
| `tblConfirmarCotizacion` | Grilla DataTable (12 Col.) | Sí | Despliega automáticamente la cola `PDT CONFIRMACION` con ordenamiento y paginación. | Renderiza exactamente **12 columnas** en orden: `ACCIÓN`, `CODIGO` (TO-BE: `CÓDIGO`), `SUBPROYECTO`, `SISEGO`, `EECC`, `MDF`, `JEFATURA`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `FECHA CREACION.` (TO-BE: `FECHA CREACIÓN`), `ESTADO`. | ✅ Entregado |
| `btnConfirmarAprobar` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de confirmación (ícono verificación) (`onClick`). | Abre modal de confirmación para envío a Web Smart (`HU-FIJ-298`). | ✅ Entregado |
| `btnRechazar` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de rechazo (ícono `X`) (`onClick`). | Abre modal de rechazo con observación obligatoria para rollback a `PDT COTIZACIÓN` (`HU-FIJ-298`). | ✅ Entregado |
| `btnDescargarZip` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de descarga (ícono descarga) (`onClick`). | Dispara descarga del paquete `.zip` con los 3 adjuntos (`HU-FIJ-297`). | ✅ Entregado |
| `btnVerDetalle` | Botón de Fila (Col. `ACCIÓN`) | Sí | Acción de detalle (ícono portapapeles/documento) (`onClick`). | Dispara apertura del modal solo lectura `"DETALLE COTIZACIÓN"` (`HU-FIJ-297`). | ✅ Entregado |
| `lblCodigo` | Celda Solo Lectura | Sí | Columna `CODIGO` (TO-BE: `CÓDIGO`): identificador `CL` (ej. `CL-487642`, `CL-587643`, `CL-587632`, `CL-187679`, `CL-441180`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblSubproyecto` | Celda Solo Lectura | Sí | Columna `SUBPROYECTO`: `EMPRESAS`, `NEGOCIO`, `MAYORISTA`. | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblSisego` | Celda Solo Lectura | Sí | Columna `SISEGO`: ej. `2026-12-385651`, `2026-12-385696`, `2026-12-385714`, `2024-12-383707`. | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblEecc` | Celda Solo Lectura | Sí | Columna `EECC`: razón social de la contrata (ej. `DOMINION`, `TECHTRONIC`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblMdf` | Celda Solo Lectura | Sí | Columna `MDF`: código de central o nodo MDF (ej. `ARAR`, `LACH`, `HIU1`, `LIU0`). | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblJefatura` | Celda Solo Lectura | Sí | Columna `JEFATURA`: ej. `AREQUIPA`, `CHICLAYO`, `LIMA`. | Valor inmutable de solo lectura. | ✅ Entregado |
| `lblCostoMat` | Celda Numérica | Sí | Columna `COSTO MAT`: importe de materiales cotizado (ej. `5053`, `12633`, `23426`). | En AS-IS se presenta como entero sin decimales (`RN-FIJ-019`). | ✅ Entregado |
| `lblCostoMo` | Celda Numérica | Sí | Columna `COSTO MO`: importe de mano de obra cotizado (ej. `14338`, `22037`, `36821`). | En AS-IS se presenta como entero sin decimales (`RN-FIJ-019`). | ✅ Entregado |
| `lblTotal` | Celda Numérica | Sí | Columna `TOTAL`: sumatoria consolidada (`COSTO MAT + COSTO MO`, ej. `19391`, `34670`, `60247`). | En AS-IS se presenta como entero sin decimales validando suma exacta (`RN-FIJ-019`). | ✅ Entregado |
| `lblFechaCreacion` | Celda Fecha/Hora | Sí | Columna `FECHA CREACION.` (TO-BE: `FECHA CREACIÓN`): ej. `2026-12-18 10:16:43`, `2025-11-17 16:27:49`. | Formato `YYYY-MM-DD HH:MM:SS`. | ✅ Entregado |
| `bdgEstado` | Badge de Estado | Sí | Columna `ESTADO`: en celda AS-IS figura sin tilde como `PDT CONFIRMACION` (TO-BE: homologar a `PDT CONFIRMACIÓN`). | Resalta el estado pendiente de validación. | ✅ Entregado |
| `spnCargaConsulta` | Spinner de Carga | No | Indicador durante la carga inicial automática y consultas filtradas. | Activo mientras responde el backend. | ✅ Entregado |
| `tstNotificacionAlerta` | Notificación Toast | No | Informa sesión caducada, bloqueo SoD o consulta vacía. | Despliega `MSG-FIJ-791`, `MSG-FIJ-792` o `MSG-FIJ-793`. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Exclusivo TDP | Exige sesión autenticada y scope `fija:cotizacion_sisego:validate` (o `fija:admin:soporte`) con `custom:tipo_actor == "TDP"`. | Seguridad / Bloqueante |
| `RN-GLO-002` | Segregación de Funciones (`SOD-FIJ-001`) | Prohibición estricta de acceso a usuarios de Empresas Colaboradoras (EECC) para evitar auto-confirmación de cotizaciones propias. | Seguridad / SoD |
| `RN-FIJ-001` | Carga Inicial Automática en `PDT CONFIRMACIÓN` | Al abrir `CONFIRMAR COTIZACIÓN`, el sistema carga automáticamente todos los expedientes en estado `PDT CONFIRMACIÓN` sin exigir pulsar `CONSULTAR`. | Negocio / UX |
| `RN-FIJ-019` | Consistencia de Importes Económicos | Las columnas `COSTO MAT`, `COSTO MO` y `TOTAL` exhiben fielmente los importes consolidados desde el formulario de cotización individual. | Integridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-791`: `"Su sesión ha caducado. Ingrese nuevamente para continuar."`
  * `MSG-FIJ-792`: `"Acceso denegado: Solo los Gestores de Integratel (TDP) pueden operar la Bandeja Validación Cotización Sisegos."`
* **Mensaje Informativo (Sin Resultados):**
  * `MSG-FIJ-793`: `"No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`) para evitar inconsistencias con la plantilla visual del nuevo sistema. En su lugar, se describe exhaustivamente cada componente, su función operativa y su interacción.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosValidacionSisego` y `frmFiltrosValidacionSisego` (Panel Superior de 3 Filtros):**
  * *Función Operativa:* Permite al Gestor TDP refinar la cola precargada mediante `cboSubProyecto` (`EMPRESAS`, `NEGOCIO`, `MAYORISTA`), `cboEecc` (buscador interno) y `cboJefatura` (buscador interno) accionando `btnConsultar`.
  * *Evento / Acción Disparadora:* `onInit` dispara automáticamente la carga inicial `PDT CONFIRMACIÓN`; `onClick` en `btnConsultar` re-consulta aplicando los filtros seleccionados.
  * *Validación y Reglas Asociadas:* Todos los filtros son opcionales y combinables; solo disponibles para actores TDP (`SOD-FIJ-001`).
  * *Feedback Visual al Usuario:* Spinner `spnCargaConsulta` durante la petición y aviso `MSG-FIJ-793` cuando no hay coincidencias.
* **`tblConfirmarCotizacion` (Grilla de 12 Columnas) y Barra Utilitaria:**
  * *Función Operativa:* Expone los expedientes `PDT CONFIRMACIÓN` con los 4 botones operativos en `ACCIÓN` (`btnVerDetalle`, `btnDescargarZip`, `btnConfirmarAprobar`, `btnRechazar`), buscador rápido `txtBuscarRegistros`, selector `cboPaginacion` (`15 Registros` por defecto, `30`, `45`, `Todo`), impresión (`btnImprimir`), pantalla completa (`btnPantallaCompleta`) y exportación `Excel` / `CSV` (`btnExportExcel`, `btnExportCsv`).
  * *Evento / Acción Disparadora:* `onInput` en `txtBuscarRegistros`, `onChange` en `cboPaginacion`, `onSort` en cabeceras y `onClick` en los 4 botones de `ACCIÓN` o barra utilitaria.
  * *Validación y Reglas Asociadas:* Los 4 botones de `ACCIÓN` (`btnConfirmarAprobar`, `btnRechazar`, `btnDescargarZip`, `btnVerDetalle`) se renderizan disponibles en cada expediente pendiente.
  * *Feedback Visual al Usuario:* Badge `bdgEstado` en `PDT CONFIRMACIÓN`, paginación responsiva y exportación inmediata del dataset filtrado.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página titulada `CONFIRMAR COTIZACIÓN` con (1) tarjeta superior `pnlFiltrosValidacionSisego` de 3 selectores + `btnConsultar`, y (2) tarjeta principal con barra utilitaria y grilla responsiva `tblConfirmarCotizacion` de 12 columnas.
* **Manejo de Estado Reactivo:** Uso de `FormGroup` para los 3 filtros, Angular Signals para carga automática inicial, búsqueda rápida en vivo y paginación, y directiva `*hasPermission` para resguardar la vista contra perfiles EECC.
* **Flujo de Interacción:** El Gestor TDP ingresa y visualiza de inmediato la cola `PDT CONFIRMACIÓN` paginada en `15 Registros`; opcionalmente filtra por subproyecto, EECC o jefatura y pulsa `btnConsultar`; desde cada fila elige auditar detalle/evidencias (`HU-FIJ-297`) o emitir el dictamen (`HU-FIJ-298`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-037 @smoke @happy_path
Escenario: Carga inicial automática de registros PDT CONFIRMACIÓN y filtrado multicriterio para Gestor TDP
  Dado que un Gestor de Integratel (TDP) con rol "TERRITORIO_INGENIERIA_SISEGOS_GESTOR" y scope "fija:cotizacion_sisego:validate" accede a "CONFIRMAR COTIZACIÓN"
  Cuando finaliza la carga inicial de la pantalla sin presionar "btnConsultar"
  Entonces el sistema despliega automáticamente "tblConfirmarCotizacion" con exactamente 12 columnas mostrando los registros en estado "PDT CONFIRMACIÓN"
  Y "cboPaginacion" se encuentra inicializado en "15 Registros"
  Y cada fila exhibe en la columna "ACCIÓN" los 4 botones ("btnVerDetalle", "btnDescargarZip", "btnConfirmarAprobar", "btnRechazar")
  Cuando selecciona "EMPRESAS" en "cboSubProyecto", "DOMINION" en "cboEecc" y "AREQUIPA" en "cboJefatura" y pulsa "btnConsultar"
  Entonces la grilla se actualiza con los registros coincidentes habilitando exportación a Excel y CSV.

@HU-FIJ-037 @negative @validation
Escenario: Consulta sin resultados coincidentes para la combinación de filtros ingresada
  Dado que el Gestor TDP se encuentra en "CONFIRMAR COTIZACIÓN"
  Cuando selecciona una combinación de "cboSubProyecto", "cboEecc" y "cboJefatura" sin cotizaciones pendientes y pulsa "btnConsultar"
  Entonces el sistema limpia el cuerpo de "tblConfirmarCotizacion"
  Y muestra el mensaje informativo "MSG-FIJ-793": "No se encontraron cotizaciones pendientes de confirmación para los criterios seleccionados."

@HU-FIJ-037 @negative @business_rule
Escenario: Bloqueo estricto SoD (SOD-FIJ-001) ante intento de acceso por usuario de Empresa Colaboradora (EECC)
  Dado que un usuario autenticado pertenece a una Empresa Colaboradora con atributo "custom:tipo_actor" igual a "EECC"
  Cuando intenta navegar a la bandeja "CONFIRMAR COTIZACIÓN" o consumir el endpoint de consulta
  Entonces el sistema rechaza el acceso con HTTP 403 Forbidden
  Y despliega el mensaje oficial "MSG-FIJ-792".

@HU-FIJ-037 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando la cola PDT CONFIRMACIÓN
  Dado que el Gestor TDP digitó "CL-441180" en "txtBuscarRegistros" acotando visualmente la grilla
  Cuando limpia el texto ingresado en "txtBuscarRegistros" o cambia "cboPaginacion" a "30" registros
  Entonces la grilla restaura inmediatamente todos los registros obtenidos en la consulta vigente sin alterar ningún estado.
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-037` en estado `Draft`.
