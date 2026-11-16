---
id: "HU-FIJ-249"
title: "Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDPENDIENTES"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandPendientes"
  permission_db_id: 65
  endpoint: "controllers/cf_plantaInterna/C_bandeja_pendientes.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-249`  
> **Flujo Origen:** `FL-FIJ-RT-BANDPENDIENTES`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-249` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Interna Pendiente (`/bandPendientes`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) (Perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de órdenes de Planta Interna en ejecución (`EN OBRA`), consultar y filtrar peticiones de trabajo mediante selectores superiores de Proyecto, Subproyecto autocompletable y/o código de Itemplan (eliminando el selector redundante de Tipo Planta), y visualizar una grilla paginada de 11 columnas operativas con cabecera `MDF/NODO` y el código de Itemplan en texto plano inmutable sin hipervínculos, (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear con exactitud la cartera viva de órdenes en salas técnicas y centrales MDF, localizando de forma inmediata las PTRs asignadas y optimizando la interfaz mediante la eliminación de controles obsoletos y navegación accidental fuera de la auditoría. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de supervisión de órdenes en centrales y nodos.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Operador de Empresa Colaboradora. Consulta órdenes asignadas a su contrata (`custom:eecc_id`).
  * `DESPLIEGUE_SOPORTE` (ID `106`) y `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y TI.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:ptr_pendiente_pin:read` (homologado con Permiso DB ID `65`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado por la directiva estructural `*hasPermission="'fija:ptr_pendiente_pin:read'"`. Si el usuario no cuenta con el scope, el enrutador bloquea la vista y muestra la notificación `MSG-FIJ-742`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/pendientes` protegido por `@PreAuthorize("hasAuthority('fija:ptr_pendiente_pin:read')")`. El microservicio fija de manera inmutable `idTipoPlanta = 2` (Planta Interna) en la consulta SQL/JPA sin admitir parámetros externos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Dentro del ciclo de vida de Planta Interna (`planta_interna.md`), una vez aprobada la cotización (Hito 9.3) y asignada la Orden de Compra (Hito 9.5), las obras pasan al estado `EN OBRA`. Esta historia implementa el tablero de consulta pasiva donde se monitorean las órdenes en ejecución física antes de su preliquidación (Hito 9.6).
* **Paso previo en la operación:** La cotización de la obra fue aprobada en la Bandeja de Aprobación PIN (`bandeja_aprobacion_interna_pin.md`), se generó la Solicitud de OC ante SAP/ROBOTOC y la orden adquirió estatus de ejecución activa.
* **Paso posterior en la operación:** Los auditores verifican los importes y fechas previstas en la grilla (`HU-FIJ-250`) o exportan el reporte a formatos analíticos (`HU-FIJ-251`).
* **Premisas de Estado:** Las órdenes listadas pertenecen a Planta Interna, con el **Itemplan en estado `EN OBRA` (`ID 3`)** y la **PTR en estado activo (`estado_ptr = 1`, código numérico `1` mostrado en la columna `ESTADO`)**.
* 🚫 **Fuera de Alcance:**  
  * La auditoría financiera profunda de fórmulas de costos y control de fechas previstas (atendida en `HU-FIJ-250`).  
  * Las herramientas utilitarias de exportación a Excel (.xlsx), CSV e impresión formateada (atendida en `HU-FIJ-251`).  
  * Cualquier acción operativa de mutación, edición de partidas o alteración transaccional de estados.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `tbl`, `lbl`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/Bandeja PTR Interna Pendiente.png`).

### 3.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA PTR INTERNA PENDIENTE                                                                                                                           [EECC / TDP] [X]|
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA:                                                                                                                                         |
| [TIPO PLANTA: (As-Is legado)]      PROYECTO:                       SUB PROYECTO:                                                   ITEMPLAN:                            |
| [ PLANTA INTERNA (Fijado)    |v]   [ Todos los Proyectos       |v] [ OBRAS B2B CAPEX C.T.                                      |v] [ 25-5476731912                    ] |
| (Deprecado/Omitido en To-Be)       (#cboProyecto)                  (#cboSubproyecto - con autocompletado en caliente)              (#txtItemplan)                       |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                                                  |
| [Q Buscar registros...                     ]                                                   [= 15 Registros |v]   [Imprimir]  [Pantalla Completa]  [Descargar XLS/CSV] |
| (#txtBuscadorRapido)                                                                           (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)     (#btnExportar)     |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE ÓRDENES EN EJECUCIÓN (tblPtrsPendientesPin - 11 Columnas de Solo Lectura):                                                                          |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | ITEMPLAN      | PTR            | SUBPROYECTO                | MDF/NODO            | ZONAL      | EECC     | FEC. EJEC. | COSTO MAT | COSTO MO  | TOTAL     | ESTADO | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | 25-5476731912 | 2025-960600001 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-03 |  9,450.00 | 30,041.60 | 39,491.60 |      1 | |
| | 25-5843130906 | 2025-951300205 | OBRAS B2B CAPEX C.RI.      | CA-CALLAO           | LIMA OESTE | DOMINION | 2026-02-24 |  1,470.00 |  2,347.00 |  3,817.00 |      1 | |
| | 25-6493886972 | 2025-960600002 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-14 |      0.00 | 20,090.32 | 20,090.32 |      1 | |
| | 25-7733413445 | 2025-1580100002| MICROONDAS CAPEX 2026      | ICPI-PISCO          | ICA        | DOMINION | 2026-01-27 |  5,976.00 | 13,941.18 | 19,917.18 |      1 | |
| | 25-9123310680 | 2025-961200004 | OBRAS MAYORISTA OPEX C.T.  | LOIQ-IQUITOS-IQUITOS| IQUITOS    | LARI     | 2025-12-28 |  1,061.32 | 15,705.85 | 16,767.17 |      1 | |
| | 25-9770851729 | 2025-1581500002| MICROONDAS CAPEX 2026      | PICH-CHULUCANAS     | PIURA      | DOMINION | 2026-01-27 |  5,706.00 | 13,377.90 | 19,083.90 |      1 | |
| | 26-1011215798 | 2026-1701300097| OBRAS SERVIDORES CACHE     | ARAR-AREQUIPA PRX   | AREQUIPA   | DOMINION | 2026-06-30 |  1,442.08 |  3,825.61 |  5,267.69 |      1 | |
| | 26-1030621542 | 2026-1691300051| OBRAS OPEX CT MAGDALENA ...| MAU2-SAN MIGUEL LIM | LIMA OESTE | DOMINION | 2026-05-17 |      0.00 |  1,408.20 |  1,408.20 |      1 | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| Leyenda de diseño Poka-Yoke:                                                                                                                                            |
| [Columna 1: ITEMPLAN en texto plano sin enlace clickeable] | [Columna 4: Cabecera oficial MDF/NODO (central o nodo técnico)]                                            |
| [Columna 7: FEC. EJEC. = Fecha Prevista de Ejecución]      | [Columna 11: ESTADO = Código numérico PTR (estado_ptr='1'; Itemplan EN OBRA [3])] |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

---

### 3.2 Matriz de Campos y Catálogo de Componentes UI

> **Aclaración de Modelado y Trazabilidad de Campos (Poka-Yoke):**  
> * **Filtros de Cabecera:** Permiten acotar la consulta macro (`cboProyecto`, `cboSubproyecto`, `txtItemplan`). El código de `PTR` no cuenta con input individual en la cabecera del As-Is de producción (`assets/Bandeja PTR Interna Pendiente.png`); cualquier búsqueda puntual por PTR se efectúa directamente a través del buscador rápido de grilla (`txtBuscadorRapido`).  
> * **Columnas de la Grilla (11 Columnas Oficiales):** En borradores preliminares, `ITEMPLAN`, `PTR` y `SUBPROYECTO` se encontraban agrupados dentro de la definición global del contenedor `tblPtrsPendientesPin` y solo se desglosó `lblItemplanPlano` por su regla de texto plano sin enlaces (`RN-FIJ-017`). En esta versión homologada, se desglosan explícitamente todas las 11 columnas con su correspondiente cabecera oficial (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `ESTADO`), tipo de dato y comportamiento reactivo.

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `cboProyecto` | `PROYECTO` | Selector Desplegable | No | Filtra las órdenes por proyecto corporativo macro. Dispara `onChange`. | Carga asíncrona de proyectos autorizados de Red Fija. Actualiza reactivamente la grilla. |
| `cboSubproyecto` | `SUB PROYECTO` | Selector con Autocompletado | No | Selector de subproyecto PIN con caja de búsqueda integrada. Dispara `onChange`. | Permite autocompletar nombres largos de subproyectos (ej. `OBRAS B2B CAPEX C.T.`, `MICROONDAS CAPEX 2026`). |
| `txtItemplan` | `ITEMPLAN` | Cuadro de Texto | No | Campo de texto para filtrar por código unívoco de obra. Dispara `onInput` / `onBlur`. | Búsqueda alfanumérica exacta por código de Itemplan (ej. `25-5476731912`). |
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Filtrado reactivo en tiempo real sobre los registros cargados. Dispara `onInput` con debounce de 300ms. | Coincidencia parcial insensible a mayúsculas/minúsculas sobre cualquier columna visible. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Control del número de registros desplegados por vista. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones: 15, 30, 50, 100. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador formateado para reporte tabular. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Expande la grilla ocultando barras laterales para auditoría intensiva. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Descarga archivo Excel preservando formatos numéricos y financieros. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Exporta los datos a archivo `.csv` en codificación UTF-8. Dispara `onClick`. | Descarga masiva estructurada para procesamiento analítico. |
| `tblPtrsPendientesPin` | Grilla de Órdenes | Grilla DataTable | Sí | Contenedor tabular principal de 11 columnas operativas de solo lectura. | Renderiza el listado paginado (15 reg/página) de órdenes activas de Planta Interna. Permite ordenamiento y búsqueda reactiva. |
| `lblItemplanPlano` | `ITEMPLAN` | Etiqueta de Texto | Sí | Código de Itemplan renderizado en texto plano. | **Sin hipervínculos.** Formato inmutable para preservar la naturaleza de solo lectura (`RN-FIJ-017`). |
| `lblPtr` | `PTR` | Etiqueta de Texto | Sí | Código unívoco de la Petición de Trabajo (ej. `2025-960600001`). | Solo lectura en texto estándar. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Nombre descriptivo de la línea de inversión técnica (ej. `OBRAS B2B CAPEX C.T.`). | Solo lectura. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Código y denominación de la central técnica o sala MDF (ej. `CUYA-YAURI`, `CA-CALLAO`). | Solo lectura. Representa la ubicación física de la infraestructura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Demarcación territorial operativa (ej. `CUZCO`, `LIMA OESTE`). | Solo lectura. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Razón social de la Empresa Colaboradora asignada (ej. `LARI`, `DOMINION`). | Solo lectura. En usuario EECC coincide con su propia razón social. |
| `lblFecEjec` | `FEC. EJEC.` | Fecha (`YYYY-MM-DD`) | Sí | **Fecha Prevista de Ejecución:** Fecha programada para el desarrollo de los trabajos (ej. `2025-11-03`). | Solo lectura (`RN-FIJ-018`). No corresponde a la fecha de pase a obra. |
| `lblCostoMat` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Importe valorizado acumulado de materiales asignados a la PTR (ej. `9,450.00`). | Solo lectura con separador de miles y dos decimales. |
| `lblCostoMo` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Importe valorizado de mano de obra según partidas y baremos (ej. `30,041.60`). | Solo lectura con separador de miles y dos decimales. |
| `lblTotal` | `TOTAL` | Decimal Moneda (PEN) | Sí | Importe consolidado de la orden: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$ (ej. `39,491.60`). | Solo lectura matemática (`RN-FIJ-019`). |
| `lblEstado` | `ESTADO` | Numérico Entero | Sí | Identificador numérico interno del estado de la PTR en base de datos (`estado_ptr = 1`, con Itemplan en `EN OBRA` [`ID 3`]). | Solo lectura en texto plano. |
| `spnCargaPendientes` | Spinner de Progreso | Spinner UI | No | Indicador visual de espera durante la descarga de órdenes desde el microservicio. | Se activa mientras el backend resuelve la consulta de base de datos. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC | Acceso reservado a los 5 perfiles técnicos autorizados con Permiso DB ID 65. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan estampa de acceso sin alterar registros. | Auditoría Pasiva |
| `RN-FIJ-001` | Validación de Itemplan y Existencia Operativa | Las órdenes deben pertenecer a Itemplans válidos en el maestro de obras de Red Fija. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Peticiones de trabajo asociadas a centrales y salas técnicas cerradas sin licencias municipales. | Dominio Operativo |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Todas las órdenes listadas pertenecen exclusivamente a Planta Interna (`idTipoPlanta = 2`). El selector legacy "TIPO PLANTA" queda formalmente deprecado y eliminado de la interfaz To-Be. | Optimización Arquitectural |
| `RN-FIJ-017` | Carácter Estrictamente Informativo | La bandeja opera como un tablero de solo lectura. Queda prohibida la inclusión de hipervínculos navegables en Itemplan o botones de mutación. | Poka-Yoke de Interfaz |
| `RN-FIJ-018` | Semántica Temporal de Fecha Prevista | La columna `FEC. EJEC.` refleja la fecha prevista de culminación programada en cronograma, no la fecha transaccional de pase a obra. | Integridad Temporal |
| `RN-FIJ-019` | Consistencia Matemática de Costos | El monto total de cada orden debe satisfacer: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$. | Validación Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-742`: `"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."` (Perfil sin atribuciones).
  * `MSG-FIJ-741`: `"Su sesión ha caducado, recargue la página nuevamente."` (Expiración del token JWT).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Sesión caducada).
* **Mensaje Informativo de Grilla:**
  * `MSG-FIJ-743`: `"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."` (Búsqueda sin coincidencias).
* **Mensaje de Éxito:**
  * `MSG-FIJ-746`: `"Consulta de órdenes de Planta Interna en ejecución completada con éxito."` (Recuperación conforme).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboProyecto`, `cboSubproyecto`, `txtItemplan` (Filtros de Cabecera):**
  * *Función Operativa:* Permitir al gestor TDP o contratista EECC delimitar las PTRs pendientes por proyecto macro, línea de subproyecto o código específico de obra.
  * *Evento / Acción Disparadora:* Evento `onChange` en combos y `onInput` / `onBlur` en el campo de texto de Itemplan.
  * *Validación y Reglas Asociadas:* En `cboSubproyecto` se incluye autocompletado reactivo en caliente para agilizar la búsqueda de subproyectos de PIN. Se erradica de la interfaz el selector legacy "TIPO PLANTA" al ser fijado de manera transparente en backend (`idTipoPlanta = 2`).
  * *Feedback Visual al Usuario:* Al cambiar cualquier filtro, la grilla activa el spinner `spnCargaPendientes` y refresca los resultados de inmediato.

* **`txtBuscadorRapido` (Buscador Reactivo en Grilla):**
  * *Función Operativa:* Búsqueda interactiva en tiempo real sobre los datos cargados en memoria.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Coincidencia parcial insensible a mayúsculas/minúsculas en cualquier columna (Itemplan, PTR, Subproyecto, MDF/NODO, Zonal, EECC).
  * *Feedback Visual al Usuario:* Filtra instantáneamente las filas; si no hay coincidencias muestra el mensaje `MSG-FIJ-743`.

* **`tblPtrsPendientesPin`, `lblItemplanPlano` y `lblMdfNodo` (Grilla Read-Only de 11 Columnas):**
  * *Función Operativa:* Desplegar la relación de órdenes en ejecución de solo lectura con paginación fija de 15 registros.
  * *Evento / Acción Disparadora:* Carga de vista y paginación.
  * *Validación y Reglas Asociadas:*
    1. La columna ITEMPLAN renderiza texto plano estricto (`lblItemplanPlano`), garantizando que el usuario no pueda navegar accidentalmente fuera del entorno de auditoría (`RN-FIJ-017`).
    2. La columna `MDF/NODO` refleja la identificación unívoca de la central o sala técnica (ej. `CUYA-YAURI`, `CA-CALLAO`).
  * *Feedback Visual al Usuario:* Filas alternadas con efecto hover, sin cursor de enlace en las celdas y montos financieros alineados a la derecha con separador de miles.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con tarjeta de filtros `mat-card` optimizada a 3 controles, grilla reactiva `mat-table` con paginador `MatPaginator` fijo por defecto en 15 registros y barra utilitaria superior.
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` con observables enlazados a una Angular Signal `ptrsPendientesSignal`.
* **Flujo de Interacción:**
  1. El gestor TDP o contratista accede a `/bandPendientes`.
  2. El sistema valida el scope `fija:ptr_pendiente_pin:read` y carga las órdenes activas inyectando `idTipoPlanta = 2`.
  3. El usuario aplica filtros (ej. Subproyecto: `OBRAS B2B CAPEX C.T.`, Zonal: `CUZCO`).
  4. La grilla actualiza las 11 columnas con el código de Itemplan en texto plano y la cabecera oficial `MDF/NODO`.
  5. El usuario audita los montos y fechas en la grilla (`HU-FIJ-250`) o exporta la información (`HU-FIJ-251`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-249 @smoke @happy_path
Escenario: Consulta y filtrado de PTRs por Subproyecto con cabecera MDF/NODO y texto plano
  Dado que el usuario autenticado con scope "fija:ptr_pendiente_pin:read" accede a "/bandPendientes"
  Cuando selecciona el Subproyecto "OBRAS B2B CAPEX C.T."
  Entonces el microservicio backend consulta las órdenes activas inyectando automáticamente idTipoPlanta = 2
  Y la interfaz no renderiza ningún selector para "TIPO PLANTA"
  Y despliega la tabla "tblPtrsPendientesPin" estructurada en 11 columnas con paginación de 15 registros por vista
  Y la columna 4 presenta la cabecera oficial "MDF/NODO" mostrando identificadores como "CUYA-YAURI"
  Y la columna ITEMPLAN presenta el código en texto plano inmutable sin enlaces clickeables.

@HU-FIJ-249 @functional @data_verification
Escenario: Verificación de datos de producción y consistencia de montos
  Dado que la grilla carga la orden "2025-960600001" vinculada al Itemplan "25-5476731912"
  Entonces verifica que el Subproyecto sea "OBRAS B2B CAPEX C.T."
  Y el MDF/NODO corresponda a "CUYA-YAURI", la Zonal sea "CUZCO" y la EECC sea "LARI"
  Y la columna "FEC. EJEC." muestre "2025-11-03" como fecha prevista de ejecución
  Y el COSTO MAT sea "9,450.00" y el COSTO MO sea "30,041.60"
  Y el TOTAL compute exactamente "39,491.60" cumpliendo la regla RN-FIJ-019
  Y el ESTADO muestre el código numérico "1".

@HU-FIJ-249 @negative @security
Escenario: Bloqueo de acceso por omisión de Permiso DB 65
  Dado que un usuario sin el permiso DB 65 ni scope "fija:ptr_pendiente_pin:read" intenta ingresar a "/bandPendientes"
  Cuando el sistema evalúa sus credenciales
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y presenta la notificación de seguridad "MSG-FIJ-742".

@HU-FIJ-249 @alternative @itemplan_search
Escenario: Búsqueda unívoca por código de Itemplan
  Dado que el operador requiere auditar una obra específica
  Cuando ingresa en "txtItemplan" el código "25-5843130906"
  Entonces la grilla se filtra instantáneamente mostrando únicamente la PTR "2025-951300205"
  Y visualiza en MDF/NODO el valor "CA-CALLAO" y Zonal "LIMA OESTE".
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Bandeja PTR Interna Pendiente.png`](assets/Bandeja%20PTR%20Interna%20Pendiente.png) | Captura de pantalla real de la Bandeja PTR Interna Pendiente en producción (`/bandPendientes`). | Valida los 4 filtros superiores de cabecera (`TIPO PLANTA`, `PROYECTO`, `SUB PROYECTO`, `ITEMPLAN`), las herramientas utilitarias de cabecera (buscador, paginador de 15 registros, impresora, fullscreen, descarga) y la grilla de 11 columnas (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `ESTADO`). |
