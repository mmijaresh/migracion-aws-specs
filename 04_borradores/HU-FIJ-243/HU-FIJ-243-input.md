---
id: "HU-FIJ-243"
title: "Consulta y Filtrado Reactivo de Cartera PIN en Bandeja de Cotización"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJACOTIZACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-017"
  - "RN-FIJ-020"
legacy_reference:
  route: "/bandejaCotizacion"
  permission_db_id: 96
  endpoint: "controllers/cf_plantaInterna/C_bandeja_cotizacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-243`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJACOTIZACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-243` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Reactivo de Cartera PIN en Bandeja de Cotización (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Cotización PIN (`/bandejaCotizacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Operador de Empresa Colaboradora (EECC) y Gestor de Integratel (TDP) (Perfiles técnicos autorizados con Permiso DB ID 96: `TERRITORIO_INGENIERIA_CONTRATAS` [127], `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_JEFE` [132], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de cotización de Planta Interna, delimitar los planes de obra asignados mediante 4 filtros relacionales superiores y un buscador reactivo en tiempo real, y visualizar una grilla paginada de 11 columnas operativas con aislamiento territorial por contrata y paginación fija configurable de 15 registros por vista, (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar rápidamente las obras de Planta Interna pendientes de formulación económica, supervisar sus fechas clave de ejecución y disponer de un punto de acceso directo para la auditoría de trazabilidad y la carga de cotizaciones. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Operador de la contrata titular asignada. Visualiza únicamente sus obras (`RN-FIJ-017`).
  * `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`, scope `fija:pin:gestor`): Gestor titular de Planta Interna (visibilidad transversal nacional).
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial zonal TDP.
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor de redes fijas TDP.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`) y `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefaturas de área TDP.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y TI.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:cotizacion_pin:read` (homologado con Permiso DB ID `96`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:eecc_id` (para aislamiento mandatorio de contrata si el usuario es EECC).
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado mediante `*hasPermission="'fija:cotizacion_pin:read'"`. Si el token carece del scope, se bloquea la vista con toast `MSG-FIJ-722`. Si es usuario EECC sin contrata vinculada en el token, se alerta con `MSG-FIJ-721`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/cotizaciones` protegido por `@PreAuthorize("hasAuthority('fija:cotizacion_pin:read')")`. Si el usuario tiene rol EECC, el backend inyecta automáticamente el filtro `eecc_id = token.getClaim("eecc_id")` impidiendo la fuga de información inter-contrata.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), una vez registrada el alta de la obra en el Hito 9.1 (`registro_individual_planta_interna.md`), el Itemplan ingresa al Hito 9.2 (Cotización de la Obra). Esta historia provee la bandeja centralizada donde la EECC monitorea sus obras asignadas y los gestores fiscalizan el avance de la cartera.
* **Paso previo en la operación:** El Gestor TDP da de alta el Itemplan en el formulario modal "AGREGAR PLAN OBRA" (`registro_individual_planta_interna.md`) o la cotización es devuelta por rechazo desde la Bandeja de Aprobación PIN (`HU-FIJ-242`).
* **Paso posterior en la operación:** El operador pulsa el ícono de ojo para auditar la trazabilidad (`HU-FIJ-244`) o hace clic en el código rojo del Itemplan para ingresar a `/detalleIP` y registrar partidas de cotización en la estación PIN (`HU-FIJ-245`).
* **Premisas de Estado:** La bandeja lista expedientes en estados operativos de formulación: `PRE REGISTRO` o `PRE-DISEÑO` (As-Is ID `1`).
* 🚫 **Fuera de Alcance:** La apertura y consumo de las pestañas del modal de trazabilidad (cubierto en `HU-FIJ-244`), y la formulación técnica, cálculo de baremos y envío de cotizaciones de la estación PIN (cubierto en `HU-FIJ-245`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `lnk`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubproyecto` | Selector Desplegable | No | Filtra por subproyecto PIN (ej. `PIN MODERNIZACION CENTRALES`, `OBRAS PUBLICAS`). Dispara `onChange`. | Catálogo de subproyectos de Planta Interna. Actualiza reactivamente la consulta de grilla. | ✅ Entregado |
| `cboZonal` | Selector Desplegable | No | Filtra por demarcación territorial de la central técnica. Dispara `onChange`. | Despliega zonales activas (Lima, Piura, Ica, Trujillo, etc.). | ✅ Entregado |
| `cboMesPrevisto` | Selector Desplegable | No | Filtra por mes calendario programado para inicio de obra. Dispara `onChange`. | 12 meses cronológicos (Enero a Diciembre). | ✅ Entregado |
| `cboUsuario` | Selector Desplegable | No | Filtra por usuario responsable o gestor TDP asignado. Dispara `onChange`. | Lista usuarios gestores registrados en el sistema. | ✅ Entregado |
| `txtBuscadorRapido` | Cuadro de Texto | No | Búsqueda dinámica en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Placeholder "Buscar registros...". Coincidencia parcial insensible a mayúsculas/minúsculas en todas las columnas. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Selector de registros por vista. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones: 15, 30, 50, 100. | ✅ Entregado |
| `btnImprimir` | Botón de Acción | No | Imprime la tabla formateada. Dispara `onClick`. | Abre diálogo de impresión del navegador con estilos adaptados para reporte. | ✅ Entregado |
| `btnPantallaCompleta` | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Oculta barras laterales y expande el área de trabajo para visualización intensiva. | ✅ Entregado |
| `btnExportarExcel` | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Genera archivo Excel con metadatos y fechas preservadas. | ✅ Entregado |
| `btnExportarCsv` | Botón de Acción | No | Exporta los datos a formato `.csv` delimitado por comas. Dispara `onClick`. | Descarga codificada en UTF-8 para procesamiento analítico. | ✅ Entregado |
| `tblBandejaCotizacionPin` | Grilla DataTable | Sí | Grilla principal de 11 columnas operativas. Soporta ordenamiento y selección. | Columnas: ITEMPLAN, PROYECTO, SUBPROYECTO, NOMBRE, RESPONSABLE, ZONAL, EECC, FEC. REGISTRO, FEC. PREV. EJECUCIÓN, ESTADO, ACCIÓN. | ✅ Entregado |
| `lnkItemplan` | Enlace / Botón | Sí | Código de Itemplan formateado en enlace de texto rojo. Dispara `onClick`. | Redirige al Detalle de Obra (`/detalleIP?item=...`) para la cotización de la estación PIN (`HU-FIJ-245`). | ✅ Entregado |
| `bdgEstadoObra` | Insignia / Badge | Sí | Visualización del estado del Itemplan. | Renderiza insignias descriptivas (ej. `PRE REGISTRO`, `PRE-DISEÑO`). | ✅ Entregado |
| `btnAuditoriaTrazabilidad` | Botón de Ícono | Sí | Botón con ícono de ojo en columna ACCIÓN. Dispara `onClick`. | Dispara la apertura del modal interactivo de auditoría y trazabilidad en 3 pestañas (`HU-FIJ-244`). | ✅ Entregado |
| `spnCargaBandeja` | Spinner de Progreso | No | Indicador de carga asíncrona de la grilla. | Se muestra activo mientras se descargan las obras desde el microservicio. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido a los 9 perfiles técnicos autorizados con Permiso DB ID 96. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda consulta preserva la estampa de auditoría y no altera el estado de la obra. | Auditoría |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La grilla lista expedientes en estado apto para cotización (`PRE REGISTRO` / `PRE-DISEÑO`). | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obras de infraestructura interna sin requerimiento de licencias municipales. | Regla de Dominio |
| `RN-FIJ-017` | Aislamiento Territorial y Seguridad por Contrata | Los operadores de EECC solo pueden consultar obras asignadas a su propia empresa (`eeccSession`). | Seguridad / Filtro Mandatorio |
| `RN-FIJ-020` | Enlace Bidireccional con Detalle de Obra | El código de Itemplan en la grilla actúa como enlace directo hacia `/detalleIP?item=...`. | Navegabilidad / UX |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-721`: `"Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada."` (Usuario EECC sin contrata asociada en claims).
  * `MSG-FIJ-722`: `"Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."` (Perfil sin permiso DB 96).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope en token).
* **Mensaje Informativo de Grilla:**
  * `MSG-FIJ-723`: `"No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."` (Búsqueda sin coincidencias).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboZonal`, `cboMesPrevisto`, `cboUsuario` (Filtros de Búsqueda):**
  * *Función Operativa:* Acotar la cartera de obras por subproyecto técnico, ubicación geográfica, mes previsto de ejecución o gestor responsable.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar cualquier opción.
  * *Validación y Reglas Asociadas:* Filtros acumulativos; combinan sus parámetros en la petición al backend.
  * *Feedback Visual al Usuario:* La grilla activa el spinner `spnCargaBandeja` y refresca los registros inmediatamente.

* **`txtBuscadorRapido` (Búsqueda Dinámica en Grilla):**
  * *Función Operativa:* Búsqueda interactiva en tiempo real sobre los datos presentados.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Búsqueda por subcadenas en columnas clave (Itemplan, Proyecto, Subproyecto, Local, Responsable, Zonal, EECC).
  * *Feedback Visual al Usuario:* Filtra filas en tiempo real. Si no hay coincidencias, despliega la fila vacía con `MSG-FIJ-723`.

* **`tblBandejaCotizacionPin` y `cboPaginacion` (Grilla de 11 Columnas con Paginador Fijo):**
  * *Función Operativa:* Presentar el portafolio consolidado de obras con paginación establecida por defecto en 15 registros.
  * *Evento / Acción Disparadora:* Inicialización de vista o cambio de página / tamaño.
  * *Validación y Reglas Asociadas:* Aislamiento de contrata (`RN-FIJ-017`): el operador EECC solo ve las filas donde `EECC == eeccUsuario`.
  * *Feedback Visual al Usuario:* Formato tabular limpio, filas alternadas con hover, columna Itemplan destacada en texto rojo y badges de estado descriptivos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con tarjeta de filtros responsiva (`mat-card`), barra utilitaria de exportación y grilla reactiva (`mat-table`) con paginador `MatPaginator` configurado en [15, 30, 50, 100].
* **Manejo de Estado Reactivo:** Implementado mediante `FormGroup` reactivo y Angular Signals. Las señales `obrasSignal` y `totalRegistrosSignal` alimentan reactivamente la tabla y el indicador de paginación.
* **Flujo de Interacción:**
  1. El usuario autenticado (EECC o Gestor TDP) ingresa a `/bandejaCotizacion`.
  2. El sistema valida el scope `fija:cotizacion_pin:read` y aplica el filtro automático de contrata si corresponde.
  3. El usuario aplica filtros superiores o escribe en el buscador rápido.
  4. La grilla actualiza sus 11 columnas con la paginación de 15 registros por vista.
  5. Desde aquí, el operador puede auditar el historial en modal con el botón de ojo (`HU-FIJ-244`) o navegar al detalle de obra pulsando sobre el código rojo del Itemplan (`HU-FIJ-245`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-243 @smoke @happy_path
Escenario: Consulta y filtrado de obras asignadas a la Empresa Colaboradora
  Dado que el operador de la EECC "COBRA" con scope "fija:cotizacion_pin:read" accede a "/bandejaCotizacion"
  Cuando selecciona el Subproyecto "PIN MODERNIZACION CENTRALES" y el Mes "OCTUBRE"
  Entonces el sistema consulta las obras pendientes aplicando el aislamiento automático de contrata
  Y despliega únicamente los Itemplans donde la contrata asignada es "COBRA"
  Y renderiza la tabla "tblBandejaCotizacionPin" con sus 11 columnas operativas
  Y la paginación muestra exactamente 15 registros por vista por defecto
  Y el código de Itemplan se presenta en enlace de texto rojo clickeable.

@HU-FIJ-243 @happy_path @tdp_view
Escenario: Supervisión transversal de cartera por Gestor de Integratel TDP
  Dado que un Gestor TDP con rol "TERRITORIO_INGENIERIA_PIN_GESTOR" accede a la bandeja
  Cuando consulta las obras sin seleccionar contrata
  Entonces el sistema despliega el universo multizonal y multicontrata de obras de Planta Interna
  Y permite auditar el portafolio completo a nivel nacional.

@HU-FIJ-243 @negative @security
Escenario: Bloqueo de acceso por omisión de permiso DB 96
  Dado que un usuario sin el permiso DB 96 ni el scope "fija:cotizacion_pin:read" intenta ingresar a "/bandejaCotizacion"
  Cuando el sistema valida las credenciales en frontend y backend
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden
  Y presenta la notificación de seguridad "MSG-FIJ-722".

@HU-FIJ-243 @alternative @empty_search
Escenario: Búsqueda sin coincidencias en los criterios aplicados
  Dado que el operador ingresa un término no existente en "txtBuscadorRapido"
  Cuando transcurre el tiempo de debounce de 300ms
  Entonces la grilla se actualiza mostrando una fila informativa con el mensaje "MSG-FIJ-723".
```\n