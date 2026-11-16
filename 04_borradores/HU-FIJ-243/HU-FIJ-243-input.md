---
id: "HU-FIJ-243"
title: "Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN"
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
status: "Validado_Funcional"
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
* **Título de la Historia:** Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Cotización PIN (`/bandejaCotizacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Operador de Empresa Colaboradora (EECC) y Gestor de Integratel (TDP) (Perfiles técnicos autorizados con Permiso DB ID 96: `TERRITORIO_INGENIERIA_CONTRATAS` [127], `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_JEFE` [132], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de cotización de Planta Interna, delimitar los planes de obra asignados mediante 4 filtros relacionales superiores y un buscador reactivo en tiempo real, visualizar la grilla paginada de 15 registros por vista que presenta la columna inicial de Evidencia (archivo preliminar de alta), las 11 columnas con cabecera y la columna final VER LOG con ícono de lupa, permitiendo la descarga directa de archivos adjuntos y el aislamiento mandatorio por contrata, (✅ Entregado)
* **Valor / Beneficio (Para):** Identificar rápidamente las obras de Planta Interna pendientes de formulación económica, descargar oportunamente los archivos de sustento técnico preliminar cargados en el alta y disponer de un punto de acceso directo para la auditoría de trazabilidad y la carga de cotizaciones. (✅ Entregado)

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
* **Paso posterior en la operación:** El operador pulsa el ícono de lupa en la columna **VER LOG** para auditar la trazabilidad (`HU-FIJ-244`) o hace clic en el código del Itemplan para ingresar a `/detalleIP` y registrar partidas de cotización en la estación PIN (`HU-FIJ-245`).
* **Premisas de Estado:** La bandeja lista expedientes en estado `PRE-DISEÑO` (`ID 1`) pendientes de cotización inicial, o en `DISEÑO` (`ID 2`) cuya cotización/PTR fue rechazada desde la Bandeja de Aprobación PIN y requiere re-cotización.
* 🚫 **Fuera de Alcance:** La apertura y consumo de las pestañas del modal de trazabilidad (cubierto en `HU-FIJ-244`), y la formulación técnica, cálculo de baremos y envío de cotizaciones de la estación PIN (cubierto en `HU-FIJ-245`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `lnk`, `bdg`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las pruebas funcionales de producción (`media_1793996757759_e45c0fba.png`).

### 3.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE COTIZACIÓN PLANTA INTERNA (PIN)                                                                                                  [EECC / TDP] [X] |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA:                                                                                                                              |
| SUB PROYECTO:                       ZONAL:                             MES PREVISTO EJECUCIÓN:            USUARIO:                                           |
| [ OBRAS CAPEX CT CERCADO REDES |v]  [ LIMA ESTE                    |v] [ NOVIEMBRE                     |v] [ Todos los Gestores               |v]            |
| (#cboSubproyecto)                   (#cboZonal)                        (#cboMesPrevisto)                  (#cboUsuario)                                      |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                                       |
| [Q Buscar registros...                      ]                         [= 15 Registros |v]   [Imprimir]  [Pantalla Completa]  [Descargar Excel/CSV]             |
| (#txtBuscadorRapido)                                                  (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)     (#btnExportar)                  |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE OBRAS (tblBandejaCotizacionPin):                                                                                                         |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| |    | ITEMPLAN     | PROYECTO      | SUBPROYECTO        | NOMBRE                  | MDF/NODO      | ZONAL    | EECC     | FEC.INICIO | FEC.PREV.  | ESTADO|AD|VER| |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| |[v] |26-9913427334 | APAGADOS 2026 | OBRAS CAPEX CT C...| VILLA EL SALVADOR - M...| VSU0-VILLA ...| LIMA ESTE| DOMINION | 17/08/2026 | 15/11/2026 |Pre Dis|NO|[Q]| |
| |    |26-9913427335 | APAGADOS 2026 | OBRAS CAPEX CT C...| SAN JUAN - SALA BANDA ..| SJU0-SAN JUAN | LIMA ESTE| DOMINION | 20/08/2026 | 30/11/2026 |Pre Dis|NO|[Q]| |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| Leyenda de columnas:                                                                                                                                         |
| [Col 0: Evidencia (En blanco As-Is / To-Be: Evidencia) - Enlace/ícono de archivo si se cargó en registro_individual_planta_interna.md]                       |
| [Col 1: ITEMPLAN (Enlace a /detalleIP)] | [Col 11: AD = ADELANTO FEC] | [Col 12: VER = VER LOG con ícono de lupa ([Q])]                                      |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

### 3.2 Matriz de Campos y Catálogo de Componentes UI

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Selector Desplegable | No | Filtra por subproyecto PIN (ej. `APAGADOS 2026`, `OBRAS CAPEX CT CERCADO REDES IP`). Dispara `onChange`. | Catálogo de subproyectos de Planta Interna. Actualiza reactivamente la consulta de grilla. |
| `cboZonal` | `ZONAL` | Selector Desplegable | No | Filtra por demarcación territorial de la central técnica. Dispara `onChange`. | Despliega zonales activas (Lima Este, Lima Oeste, Arequipa, etc.). |
| `cboMesPrevisto` | `MES PREVISTO EJECUCIÓN` | Selector Desplegable | No | Filtra por mes calendario programado para inicio de obra. Dispara `onChange`. | 12 meses cronológicos (Enero a Diciembre). |
| `cboUsuario` | `USUARIO` | Selector Desplegable | No | Filtra por usuario responsable o gestor TDP asignado. Dispara `onChange`. | Lista usuarios gestores registrados en el sistema. |
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Búsqueda dinámica en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Coincidencia parcial insensible a mayúsculas/minúsculas en todas las columnas. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Selector de registros por vista. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones: 15, 30, 50, 100. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Imprime la tabla formateada. Dispara `onClick`. | Abre diálogo de impresión del navegador con estilos adaptados para reporte. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Oculta barras laterales y expande el área de trabajo para visualización intensiva. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Genera archivo Excel con metadatos y fechas preservadas. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Exporta los datos a formato `.csv` delimitado por comas. Dispara `onClick`. | Descarga codificada en UTF-8 para procesamiento analítico. |
| `tblBandejaCotizacionPin` | Grilla de Obras | Grilla DataTable | Sí | Grilla principal de obras de Planta Interna. Soporta ordenamiento y selección. | Despliega columna de Evidencia inicial, 11 columnas con cabecera y columna final VER LOG. |
| `lnkDescargaEvidencia` | Columna inicial `[Evidencia]` | Enlace / Ícono | No | Muestra el archivo adjunto subido en el alta de obra (`regindPI`). Dispara `onClick`. | Si la obra cuenta con archivo cargado, renderiza el ícono de descarga directa desde S3; si no cuenta con archivo, se muestra en blanco. |
| `lnkItemplan` | `ITEMPLAN` | Enlace de Texto | Sí | Código de Itemplan (ej. `26-9913427334`). Dispara `onClick`. | Redirige al Detalle de Obra (`/detalleIP?item=...`) para la cotización de la estación PIN (`HU-FIJ-245`). |
| `lblProyecto` | `PROYECTO` | Etiqueta de Texto | Sí | Código o nombre del macro-proyecto (ej. `APAGADOS 2026`). | Solo lectura. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Subproyecto técnico (ej. `OBRAS CAPEX CT CERCADO REDES IP`). | Solo lectura. |
| `lblNombrePlan` | `NOMBRE` | Etiqueta de Texto | Sí | Nombre concatenado del plan (`Central - Lugar`). | Solo lectura. Ej. `VILLA EL SALVADOR - MIRAFLORES - VSU0-VILLA EL SALVADOR`. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Central técnica o nodo (ej. `VSU0-VILLA EL SALVADOR`). | Solo lectura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Demarcación zonal (ej. `LIMA ESTE`). | Solo lectura. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Empresa colaboradora asignada (ej. `DOMINION`). | Solo lectura. En usuario EECC coincide con su razón social. |
| `lblFecInicio` | `FEC. INICIO` | Fecha (`DD/MM/YYYY`) | Sí | Fecha programada de arranque (ej. `17/08/2026`). | Solo lectura. |
| `lblFecPrevEjecucion` | `FEC. PREV. EJECUCION` | Fecha (`DD/MM/YYYY`) | Sí | Fecha comprometida de fin de obra (ej. `15/11/2026`). | Solo lectura. |
| `bdgEstadoObra` | `ESTADO` | Insignia / Badge | Sí | Visualización del estado del Itemplan (ej. `Pre Diseño`, o `Diseño` con cotización rechazada). | Solo lectura con estilo visual distintivo. |
| `lblAdelantoFec` | `ADELANTO FEC` | Etiqueta de Texto | Sí | Indicador de solicitud de adelanto de fecha (`NO` / `SI`). | Solo lectura. |
| `btnVerLog` | `VER LOG` | Botón de Ícono | Sí | Botón con **ícono de lupa**. Dispara `onClick`. | Abre el modal interactivo de auditoría y trazabilidad histórica estructurado en 2 pestañas: "DETALLE IP" y "PLAN DE OBRA" (`HU-FIJ-244`). |
| `spnCargaBandeja` | Spinner de Progreso | Spinner UI | No | Indicador de carga asíncrona de la grilla. | Se muestra activo mientras se descargan las obras desde el microservicio. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido a los 9 perfiles técnicos autorizados con Permiso DB ID 96. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Toda consulta preserva la estampa de auditoría y no altera el estado de la obra. | Auditoría |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La grilla lista expedientes en estado `PRE-DISEÑO` (`ID 1`), o en `DISEÑO` (`ID 2`) con cotización/PTR rechazada. | Integridad de Datos |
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
  * `MSG-FIJ-725`: `"El archivo de evidencia técnica no se encuentra disponible para descarga."` (Fallo en la resolución del archivo físico o URL firmada).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboZonal`, `cboMesPrevisto`, `cboUsuario` (Filtros de Búsqueda):**
  * *Función Operativa:* Acotar la cartera de obras por subproyecto técnico, ubicación geográfica, mes previsto de ejecución o gestor responsable.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar cualquier opción.
  * *Validación y Reglas Asociadas:* Operan de manera combinada aditiva.
  * *Feedback Visual al Usuario:* Bloqueo temporal con spinner `spnCargaBandeja` y refresco reactivo de la tabla.

* **`txtBuscadorRapido` (Búsqueda Reactiva en Memoria):**
  * *Función Operativa:* Filtrado instantáneo por coincidencia en cualquier columna visible.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Feedback Visual al Usuario:* Reducción dinámica de filas en la tabla.

* **`lnkDescargaEvidencia` (Columna Inicial "Evidencia"):**
  * *Función Operativa:* Descarga directa del archivo de sustento técnico adjuntado en el alta de obra (`regindPI`).
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono de archivo.
  * *Validación y Reglas Asociadas:* Si el registro no cuenta con archivo adjunto, la celda permanece en blanco sin interacción.

* **`btnVerLog` (Columna "VER LOG"):**
  * *Función Operativa:* Disparar la apertura del modal interactivo de auditoría y bitácora histórica (`HU-FIJ-244`).
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón con **ícono de lupa**.
  * *Feedback Visual al Usuario:* Apertura del modal centrado en pantalla mostrando las dos pestañas oficiales: "DETALLE IP" y "PLAN DE OBRA".

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-243 @smoke @happy_path
Escenario: Carga inicial de la bandeja y despliegue de columnas operativas con aislamiento de EECC
  Dado que el operador de la EECC "DOMINION" con Permiso DB ID 96 accede a la ruta "/bandejaCotizacion"
  Cuando el sistema resuelve la sesión del usuario autenticado
  Entonces consulta únicamente las obras de Planta Interna asignadas a la empresa "DOMINION"
  Y renderiza la grilla "tblBandejaCotizacionPin" mostrando la columna inicial de Evidencia y las columnas:
    | ITEMPLAN | PROYECTO | SUBPROYECTO | NOMBRE | MDF/NODO | ZONAL | EECC | FEC. INICIO | FEC. PREV. EJECUCION | ESTADO | ADELANTO FEC | VER LOG |
  Y la columna "VER LOG" presenta un botón interactivo con ícono de lupa
  Y la paginación se establece por defecto en 15 registros por vista.

@HU-FIJ-243 @happy_path @download
Escenario: Descarga conforme de archivo de evidencia preliminar desde la primera columna
  Dado que el operador visualiza el Itemplan "26-9913427334" que cuenta con archivo de sustento técnico preliminar
  Cuando hace clic sobre el ícono de archivo en la columna "Evidencia"
  Entonces el sistema solicita la URL firmada al microservicio de almacenamiento S3
  Y dispara la descarga del documento en el navegador sin alterar la vista de la grilla.

@HU-FIJ-243 @negative @security
Escenario: Bloqueo de acceso a usuario sin permiso DB ID 96
  Dado que un usuario sin Permiso DB ID 96 intenta acceder a "/bandejaCotizacion"
  Cuando el sistema valida los scopes del token JWT
  Entonces bloquea el acceso a la vista
  Y despliega la notificación de seguridad "MSG-FIJ-722" impidiendo la carga de la bandeja.
```
