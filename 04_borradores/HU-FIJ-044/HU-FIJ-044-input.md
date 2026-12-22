---
id: "HU-FIJ-044"
title: "Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO"
epic: "HL-133"
domain: "fija"
bounded_context: "cotizacion"
parent_flow: "FL-FIJ-RT-GETCONSULTACOTIZACIONIND"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/cotizacion/sisegos-consultar_cotizacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-017"
  - "RN-FIJ-019"
legacy_reference:
  route: "/getConsultaCotizacionInd"
  permission_db_id: 185
  endpoint: "controllers/cf_cotizacion/C_consulta_cotizacion_individual.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-044`  
> **Flujo Origen:** `FL-FIJ-RT-GETCONSULTACOTIZACIONIND`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-044` (✅ Entregado)
* **Título de la Historia:** Consulta Histórica Multicriterio (10 Filtros), Grilla de 25 Columnas Corregida (Sin Lápiz EECC) y Exportación en CONSULTA SISEGO (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Despliegue Fija — Cotización — Consultar Cotización Sisegos (`CONSULTA SISEGO`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (`TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`) y Empresa Colaboradora (EECC) (`TERRITORIO_INGENIERIA_CONTRATAS`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Consultar históricamente todas las cotizaciones de Sisegos en `CONSULTA SISEGO` mediante los **10 filtros literales** (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN` [`VALIDADO`/`RECHAZADO`], `ITEMPLAN`, `Fecha Inicio` y `Fecha Fin`) accionando `Consultar`, visualizar la grilla de **25 columnas** con las cabeceras TO-BE corregidas (`METROS TENDIDO AÉREO` y `METROS TENDIDO SUBTERRÁNEO`) y **sin el ícono AS-IS de lápiz de actualización de EECC**, y operar `"Buscar registros..."`, paginador (`15 Registros`, `30`, `45`, `Todo`), impresión, pantalla completa y exportación `Excel (.xlsx)` / `CSV (.csv)` (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar de extremo a extremo la evolución histórica de las cotizaciones de Sisegos desde su recepción desde Sisego Web / Web Smart hasta su aprobación final con generación de `ITEMPLAN`, asegurando el carácter 100% de solo lectura del módulo en TO-BE (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * **Integratel (TDP — 8 perfiles):** `TERRITORIO_INGENIERIA_SISEGOS_GESTOR`, `IMPLANTACION_SISEGOS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_PEX_HFC_OPERACIONES`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`.
  * **Empresa Colaboradora (EECC — 1 perfil):** `TERRITORIO_INGENIERIA_CONTRATAS`.
* **Contrato de Seguridad OAuth2:**
  * **Scopes Requeridos:** `fija:consulta_sisego:read` (o `fija:admin:soporte`) para TDP y `fija:eecc_consulta_sisego:read` para EECC.
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:tipo_actor` (`TDP` | `EECC`) y `custom:eecc_id` (mandatorio cuando `custom:tipo_actor == "EECC"` para restringir resultados exclusivamente a su propia contrata).
* **Comportamiento en Frontend (Angular 18+):** Ruta protegida por `PermissionGuard` y `*hasPermission="['fija:consulta_sisego:read', 'fija:eecc_consulta_sisego:read', 'fija:admin:soporte']"`. **Depuración TO-BE:** no existe ni se renderiza ningún botón/ícono de lápiz para actualizar EECC. En sesiones EECC, `cboEecc` queda bloqueado a su empresa.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/cotizaciones-sisego/consulta` protegido con `@PreAuthorize` (sin exponer endpoint alguno de actualización de EECC en este módulo). Valida `Fecha Inicio <= Fecha Fin` (`MSG-FIJ-854`), retorna HTTP `401` (`MSG-FIJ-851`) y HTTP `403` (`MSG-FIJ-852`).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** `CONSULTA SISEGO` actúa como repositorio histórico de solo lectura sobre todo el ciclo de cotización de Sisegos (pendientes, confirmadas, rechazadas o aprobadas con generación de `ITEMPLAN`). En TO-BE se incorporan dos depuraciones obligatorias: (1) **eliminación definitiva del ícono de lápiz AS-IS para actualizar EECC**, preservando la consola 100% de solo lectura, y (2) corrección ortográfica de las cabeceras `"METREO TENDIDO AÉREO"` / `"METREO TENDIDO SUBTERRANEO"` hacia **`"METROS TENDIDO AÉREO"`** y **`"METROS TENDIDO SUBTERRÁNEO"`**. (✅ Entregado)
* **Paso previo en la operación:** Un Sisego ingresa desde Sisego Web / Web Smart y recorre `COTIZACIÓN INDIVIDUAL` (`HU-FIJ-033` / `HU-FIJ-034`) y `CONFIRMAR COTIZACIÓN` (`HU-FIJ-037` / `HU-FIJ-298`). (✅ Entregado)
* **Paso posterior en la operación:** Desde las acciones solo lectura de la columna `ACCIÓN` de cada fila, el usuario puede abrir `DETALLE COTIZACIÓN` con su 4ª sección `Datos Extra` (`HU-FIJ-309`), abrir `LOG COTIZACIÓN` de 7 columnas (`HU-FIJ-310`), o descargar los adjuntos `.zip` y consultar el simulador `OPTIMAL ROUTE` (`HU-FIJ-311`). (✅ Entregado)
* **Premisas de Estado:** Al ingresar, la grilla inicia vacía (`No data available in table` / `Showing 0 to 0 of 0 entries`) hasta ejecutar `Consultar`. `ITEMPLAN` permanece vacío mientras no alcance `APROBADO` en Web Smart; rango temporal válido (`Fecha Inicio <= Fecha Fin`). (✅ Entregado)
* 🚫 **Fuera de Alcance:**
  * Edición o reasignación de Empresa Colaboradora (EECC) — **eliminada definitivamente en TO-BE**.
  * El modal `DETALLE COTIZACIÓN` (`HU-FIJ-309`), el modal `LOG COTIZACIÓN` (`HU-FIJ-310`) y la descarga `.zip` / simulador `OPTIMAL ROUTE` (`HU-FIJ-311`). (✅ Entregado)

### 2.1 Evidencias Visuales Vinculadas (Corroboradas)

| Evidencia | Archivo Relativo | Alcance Corroborado en Pantalla Real |
|---|---|---|
| Panel de 10 Filtros y Estado Inicial | [Filtros.png](assets/Filtros.png) | Corrobora título `CONSULTA SISEGO`, los 10 filtros en 3 filas (`SISEGO`, `CÓDIGO COTIZACIÓN`, `SUB PROYECTO`, `SITUACIÓN`, `EECC`, `JEFATURA`, `STATUS BANDEJA CONFIRMACIÓN`, `ITEMPLAN`, `Fecha Inicio`, `Fecha Fin`), botón `Consultar`, buscador `"Buscar registros..."`, `15 Registros`, 3 utilitarios y estado inicial vacío (`No data available in table` / `Showing 0 to 0 of 0 entries`). |
| Grilla Principal (Columnas 1 a 12) | [Grilla.png](assets/Grilla.png) | Corrobora las columnas `ACCIÓN` a `ESTADO` sobre registros `PDT COTIZACIÓN` (`CL-487462`, `CL-486953`) con `ITEMPLAN` vacío, coordenadas `LON`/`LAT`, presencia del botón de edición EECC en As-Is (a eliminar en To-Be) y ocultamiento de descarga `.zip` en estado `PDT COTIZACIÓN`. |
| Grilla Principal (Columnas 13 a 25) | [Campos derecha.png](assets/Campos%20derecha.png) | Corrobora las columnas finales As-Is exactas: `TIPO REQ.`, `EECC`, `METREO TENDIDO AEREO`, `METREO TENDIDO SUBTERRANEO` (a corregir a `METROS` en To-Be), `COSTO MAT.`, `COSTO MO`, `COSTO DISEÑO`, `COSTO EXP. SEIA`, `COSTO ADICIONAL RURAL`, `COSTO TOTAL`, `PAQUETIZADO`, `USUARIO ENVIO COTIZACIÓN` y `FECHA ENVIO COTIZACIÓN`. |

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan obligatoriamente la convención de prefijos Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `dtp`, `pnl`, `spn`, `bdg`, `frm`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `frmFiltrosConsultaSisego` | Formulario Reactivo | Sí | Agrupa los 10 filtros literales y valida rango de fechas (`onSubmit`). | Impide consulta si `dtpFechaInicio > dtpFechaFin` (`MSG-FIJ-854`). | ✅ Entregado |
| `txtSisego` | Cuadro de Texto | No | Filtro literal `SISEGO` (`onInput`). | Búsqueda puntual o parcial por código Sisego (ej. `2026-08-377607`). | ✅ Entregado |
| `txtCodigoCotizacion` | Cuadro de Texto | No | Filtro literal `CÓDIGO COTIZACIÓN` (`onInput`). | Búsqueda directa por código `CL` (ej. `CL-484223`). | ✅ Entregado |
| `cboSubProyecto` | Selector Desplegable | No | Filtro literal `SUB PROYECTO` (`onChange`). | Filtra por subproyecto aplicable. | ✅ Entregado |
| `cboSituacion` | Selector con Buscador | No | Filtro literal `SITUACIÓN` (`onChange`). | **4 opciones exactas:** `PDT COTIZACIÓN`, `PDT APROBACIÓN`, `APROBADOS`, `PDT CONFIRMACIÓN`. | ✅ Entregado |
| `cboEecc` | Selector Desplegable | No | Filtro literal `EECC` (`onChange`). | Lista EECC de Planta Fija; fijo a su propia empresa en sesiones EECC (`RN-FIJ-017`). | ✅ Entregado |
| `cboJefatura` | Selector Desplegable | No | Filtro literal `JEFATURA` (`onChange`). | Filtra por jefatura territorial. | ✅ Entregado |
| `cboStatusBandejaConfirmacion` | Selector Desplegable | No | Filtro literal `STATUS BANDEJA CONFIRMACIÓN` (`onChange`). | **2 opciones exactas:** `VALIDADO`, `RECHAZADO`. Verifica si el Gestor TDP validó o rechazó la cotización. | ✅ Entregado |
| `txtItemplan` | Cuadro de Texto | No | Filtro literal `ITEMPLAN` (`onInput`). | Filtra por obra generada (ej. `26-9910074112`) cuando ya fue aprobado. | ✅ Entregado |
| `dtpFechaInicio` / `dtpFechaFin` | Selectores de Fecha | No | Filtros literales `Fecha Inicio` y `Fecha Fin` (`dd/mm/aaaa`, `onChange`). | Valida `dtpFechaInicio <= dtpFechaFin` (`MSG-FIJ-854`). | ✅ Entregado |
| `btnConsultar` | Botón de Acción Principal | Sí | Rotulado **`Consultar`** (`onClick`). | Muestra `spnCargaConsulta` y actualiza `tblConsultaSisego`. | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Buscador | No | Placeholder `"Buscar registros..."` (`onInput`). | Filtrado dinámico en vivo (debounce 300 ms) sobre las 25 columnas visibles. | ✅ Entregado |
| `cboPaginacion` | Selector de Paginación | Sí | Configura filas visibles (`onChange`). | Por defecto **`15 Registros`**, ampliable a **`30`**, **`45`** o **`Todo`**. | ✅ Entregado |
| `btnImprimir` / `btnPantallaCompleta` / `btnExportExcel` / `btnExportCsv` | Botones Utilitarios | No | Imprimir, Full Screen y exportación `Excel (.xlsx)` / `CSV (.csv)` (`onClick`). | Notifica `MSG-FIJ-856` ante fallo de exportación. | ✅ Entregado |
| `tblConsultaSisego` | Grilla DataTable (25 Col.) | Sí | Inicia vacía (`No data available in table`) hasta accionar `Consultar`; despliega las **25 columnas** con corrección `"METROS"` y **sin edición EECC**. | Orden exacto TO-BE (literales As-Is en paréntesis cuando difieren): `ACCIÓN`, `CÓDIGO`, `ITEMPLAN`, `SISEGO`, `CLIENTE`, `DESCRIPCIÓN`, `FECHA REGISTRO`, `LON`, `LAT`, `DEPARTAMENTO`, `SEGMENTO`, `ESTADO`, `TIPO REQ.`, `EECC`, **`METROS TENDIDO AÉREO`** (`METREO TENDIDO AEREO`), **`METROS TENDIDO SUBTERRÁNEO`** (`METREO TENDIDO SUBTERRANEO`), `COSTO MAT.` (`COSTO MATERIALES`), `COSTO MO`, `COSTO DISEÑO`, **`COSTO EXP. SEIA`** (`COSTO EXPEDIENTE EIA / CIRA`), `COSTO ADICIONAL RURAL`, `COSTO TOTAL`, `PAQUETIZADO`, `USUARIO ENVÍO COTIZACIÓN` (`USUARIO ENVIO COTIZACIÓN`), `FECHA ENVÍO COTIZACIÓN` (`FECHA ENVIO COTIZACIÓN`). | ✅ Entregado |
| `btnDescargarAdjuntos` / `btnSimuladorOptimalRoute` / `btnVerDetalleCotizacion` / `btnVerLogCotizacion` | 4 Botones Solo Lectura (Col. `ACCIÓN`) | Sí | Únicas 4 acciones válidas en TO-BE (`onClick`). | `btnDescargarAdjuntos` se muestra solo en registros ya cotizados/con adjuntos (oculto en `PDT COTIZACIÓN`); `btnSimuladorOptimalRoute` (`HU-FIJ-311`), `btnVerDetalleCotizacion` (`HU-FIJ-309`) y `btnVerLogCotizacion` (`HU-FIJ-310`) están disponibles en las filas consultadas. **No existe botón de editar EECC en TO-BE.** | ✅ Entregado |
| `spnCargaConsulta` / `tstNotificacionAlerta` | Spinner y Toast | No | Feedback de consulta y alertas (`MSG-FIJ-851` a `MSG-FIJ-854`, `MSG-FIJ-856`). | Control de estado reactivo. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control RBAC Dual e Inmutabilidad Histórica | Exige scope `fija:consulta_sisego:read` o `fija:eecc_consulta_sisego:read`; toda la grilla de 25 columnas es estrictamente de solo lectura. | Seguridad / Bloqueante |
| `RN-GLO-002` | Depuración TO-BE — Eliminación de Edición de EECC | Elimina definitivamente el ícono AS-IS de lápiz y bloquea cualquier endpoint de actualización de EECC desde `CONSULTA SISEGO`. | Seguridad / TO-BE |
| `RN-FIJ-001` | Consistencia de `ITEMPLAN` según `ESTADO` | `ITEMPLAN` permanece vacío en `PDT COTIZACIÓN`, `PDT CONFIRMACIÓN` y `PDT APROBACIÓN`, poblándose al alcanzar `APROBADO`. | Integridad |
| `RN-FIJ-017` | Aislamiento ABAC por Empresa Colaboradora | En sesión EECC filtra mandatoriamente por `custom:eecc_id` y fija `cboEecc` en solo lectura. | Seguridad / ABAC |
| `RN-FIJ-019` | Desglose Económico y Homologación `"METROS"` (TO-BE) | Exhibe los 6 rubros económicos (`COSTO MAT.`, `COSTO MO`, `COSTO DISEÑO`, `COSTO EXP. SEIA`, `COSTO ADICIONAL RURAL`, `COSTO TOTAL`) y corrige las etiquetas As-Is `"METREO TENDIDO AEREO"` / `"METREO TENDIDO SUBTERRANEO"` a `"METROS TENDIDO AÉREO"` / `"METROS TENDIDO SUBTERRÁNEO"`. | Integridad / TO-BE |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Bloqueo:**
  * `MSG-FIJ-851`: `"Su sesión ha caducado. Ingrese nuevamente para consultar cotizaciones."`
  * `MSG-FIJ-852`: `"Acceso denegado: No cuenta con autorización para consultar esta cotización de Sisego."`
* **Mensajes de Validación e Informativos:**
  * `MSG-FIJ-853`: `"No se encontraron cotizaciones de Sisegos que coincidan con los filtros seleccionados."`
  * `MSG-FIJ-854`: `"La Fecha Inicio no puede ser mayor a la Fecha Fin."`
  * `MSG-FIJ-856`: `"Ocurrió un error al procesar la consulta o descarga solicitada. Intente nuevamente."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** El diseño funcional To-Be describe exhaustivamente cada componente, su función operativa y su interacción; las evidencias visuales As-Is de referencia quedan vinculadas de forma relativa en la Sección 2.1 únicamente para respaldo de contraste de filtros y columnas.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosConsultaSisego` y `frmFiltrosConsultaSisego` (10 Filtros + `Consultar`):**
  * *Función Operativa:* Permite filtrar por `txtSisego`, `txtCodigoCotizacion`, `cboSubProyecto`, `cboSituacion` (4 opciones), `cboEecc`, `cboJefatura`, `cboStatusBandejaConfirmacion` (`VALIDADO`/`RECHAZADO`), `txtItemplan`, `dtpFechaInicio` y `dtpFechaFin`.
  * *Evento / Acción Disparadora:* `onChange` en fechas valida coherencia cronológica (`MSG-FIJ-854`); `onClick` en `btnConsultar` dispara la consulta.
  * *Validación y Reglas Asociadas:* Aislamiento EECC (`RN-FIJ-017`) y validación `Fecha Inicio <= Fecha Fin`.
  * *Feedback Visual al Usuario:* Spinner `spnCargaConsulta` y aviso `MSG-FIJ-853` cuando no hay coincidencias.
* **`tblConsultaSisego` (25 Columnas Corregidas + Barra Utilitaria):**
  * *Función Operativa:* Expone el desglose técnico-económico de 25 columnas con cabeceras corregidas `"METROS TENDIDO AÉREO"` / `"METROS TENDIDO SUBTERRÁNEO"`, únicamente 4 botones de solo lectura en `ACCIÓN` (sin lápiz de EECC), buscador `"Buscar registros..."`, `15 Registros` (`30`, `45`, `Todo`), Imprimir, Pantalla Completa y exportación `.xlsx`/`.csv`.
  * *Evento / Acción Disparadora:* `onInput` en `txtBuscarRegistros`, `onChange` en `cboPaginacion` y `onClick` en botones de fila o exportación.
  * *Validación y Reglas Asociadas:* Ningún control permite editar EECC ni mutar estados (`RN-GLO-002`).
  * *Feedback Visual al Usuario:* Scroll horizontal fluido sobre 25 columnas y descarga directa `.xlsx`/`.csv`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Página titulada `CONSULTA SISEGO` con tarjeta superior de 10 filtros en grilla responsiva + `Consultar`, seguida de tabla paginada de 25 columnas con barra utilitaria completa.
* **Manejo de Estado Reactivo:** `FormGroup` con validador cruzado de rango de fechas, Angular Signals para carga y filtrado local, y `*hasPermission`.
* **Flujo de Interacción:** El operador selecciona cualquiera de los 10 filtros, pulsa `Consultar`, audita las 25 columnas (verificando si ya existe `ITEMPLAN` o el estado de confirmación) y acciona alguno de los 4 botones de solo lectura (`HU-FIJ-309`, `HU-FIJ-310`, `HU-FIJ-311`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-FIJ-044 @smoke @happy_path
Escenario: Consulta histórica con 10 filtros, 25 columnas corregidas y sin botón de editar EECC
  Dado que un Gestor TDP o usuario EECC con scope autorizado accede a "CONSULTA SISEGO"
  Cuando selecciona "APROBADOS" en "cboSituacion", "VALIDADO" en "cboStatusBandejaConfirmacion" y un rango válido en "dtpFechaInicio" / "dtpFechaFin" y pulsa "btnConsultar"
  Entonces "tblConsultaSisego" despliega 25 columnas paginadas en "15 Registros" por defecto
  Y presenta las cabeceras corregidas "METROS TENDIDO AÉREO" y "METROS TENDIDO SUBTERRÁNEO"
  Y en la columna "ACCIÓN" no renderiza ningún ícono de lápiz para actualizar EECC.

@HU-FIJ-044 @negative @validation
Escenario: Bloqueo de búsqueda cuando Fecha Inicio supera a Fecha Fin o consulta sin coincidencias
  Dado que el usuario ingresa en "dtpFechaInicio" una fecha mayor a "dtpFechaFin"
  Cuando acciona "btnConsultar"
  Entonces el sistema bloquea la consulta y muestra "MSG-FIJ-854": "La Fecha Inicio no puede ser mayor a la Fecha Fin."
  Y si los filtros válidos no arrojan registros muestra "MSG-FIJ-853".

@HU-FIJ-044 @negative @business_rule
Escenario: Aislamiento ABAC por EECC y rechazo de acceso sin scope autorizado
  Dado que un usuario EECC consulta "CONSULTA SISEGO"
  Entonces "cboEecc" permanece restringido a su propia empresa y solo visualiza sus cotizaciones
  Y un usuario sin scopes "fija:consulta_sisego:read" ni "fija:eecc_consulta_sisego:read" recibe HTTP 403 ("MSG-FIJ-852").

@HU-FIJ-044 @alternative @cancel
Escenario: Limpieza del buscador rápido interno restaurando el conjunto histórico consultado
  Dado que el usuario filtró localmente la tabla mediante "txtBuscarRegistros"
  Cuando limpia el texto de "txtBuscarRegistros" o cambia "cboPaginacion" a "45" registros
  Entonces la grilla restaura todos los registros obtenidos manteniendo la consola estrictamente en solo lectura.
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
- [x] El flujo origen y la matriz `matriz_fija.csv` quedan sincronizados con `HU-FIJ-044` en estado `Draft`.
