---
id: "HU-FIJ-246"
title: "Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJARECHAZADOS"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-015"
  - "RN-FIJ-019"
legacy_reference:
  route: "/bandejaRechazados"
  permission_db_id: 103
  endpoint: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-246`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Estado:** Borrador Funcional Nuclear Homologado  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-246` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de PTR Rechazadas (`/bandejaRechazados`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 103: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de PTRs rechazadas de Planta Interna, consultar y filtrar órdenes mediante la matriz superior de 6 selectores relacionales (organizados en 2 filas por 3 columnas) y un buscador dinámico reactivo, visualizar una grilla paginada de 12 columnas operativas limpias donde el código numérico crudo de estado `01` se normalice a una insignia visual legible (`RECHAZADA`), eliminando cualquier input residual en blanco y disponiendo de accesos directos de valorización y edición, (✅ Entregado)
* **Valor / Beneficio (Para):** Monitorear con exactitud técnica y financiera las peticiones de trabajo desestimadas de Planta Interna que requieren corrección de partidas y montos, garantizando una interfaz depurada, trazable y sin controles disfuncionales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de mantenimiento correctivo de redes.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue de Red Fija.
  * `DESPLIEGUE_SOPORTE` (ID `106`, scope `fija:admin:soporte`): Soporte operativo de despliegue y auditoría.
* **Perfiles Excluidos por Política SoD (Segregación de Funciones):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`): Acceso estrictamente denegado. Aunque figuraba en tablas legacy por inconsistencia histórica, las empresas colaboradoras no operan esta bandeja bajo la política institucional de Segregación de Funciones (`RN-GLO-001`).
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:po_rechazadas:read` (homologado con Permiso DB ID `103`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado mediante la directiva `*hasPermission="'fija:po_rechazadas:read'"`. Si el usuario no cuenta con el scope, el enrutador bloquea la vista y emite la alerta `MSG-FIJ-731`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/rechazadas` protegido con `@PreAuthorize("hasAuthority('fija:po_rechazadas:read')")`. Retorna `HTTP 403 Forbidden` ante solicitudes no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La Bandeja de PO Rechazadas actúa como una consola de mantenimiento técnico/económico excepcional para órdenes de trabajo (PTR) que fueron rechazadas en Planta Interna. Esta historia implementa la interfaz de consulta, clasificación y visualización limpia de los registros.
* **Paso previo en la operación:** Una PTR u orden de trabajo de Planta Interna es rechazada durante el ciclo de vida operativo, adquiriendo en base de datos el código de estado `01`.
* **Paso posterior en la operación:** El gestor selecciona una orden en la grilla y presiona el botón "Editar PTR" (`btnEditarPtr` con ícono de lápiz) para reconfigurar partidas y adjuntar sustentos (`HU-FIJ-247`).
* **Premisas de Estado:** La grilla lista registros en estado de rechazo (código interno `01`).
* 🚫 **Fuera de Alcance:**  
  * La modificación de partidas, adición/eliminación de actividades o recálculo de montos (atendida en `HU-FIJ-247`).  
  * El disparo de solicitudes de exceso y la salvaguarda anti-orfandad en obras cerradas (atendida en `HU-FIJ-248`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `lbl`, `bdg`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/Bandeja PTR Rechazadas.png`).

### 3.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE PTR RECHAZADAS                                                                                                                               [GESTOR TDP] [X]|
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA (Matriz 2 Filas x 3 Columnas):                                                                                                           |
| [Fila 1]                                                                                                                                                                |
| SUB PROYECTO:                                  EECC:                                           ZONAL:                                                                   |
| [ Todos los Subproyectos PIN               |v] [ Todas las Contratas                       |v] [ Todas las Zonales                         |v]                          |
| (#cboSubproyecto)                              (#cboEmpresaColaboradora)                       (#cboZonal)                                                              |
| [Fila 2]                                                                                                                                                                |
| MES PREVISTO EJECUCION:                        AREA:                                           USUARIO:                                                                 |
| [ Todos los Meses                          |v] [ Todos (MO_PIN / MAT_PIN)                  |v] [ Todos los Gestores                        |v]                          |
| (#cboMesPrevisto)                              (#cboArea)                                      (#cboUsuario)                                                            |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                                                  |
| [Q Buscar registros...                     ]                                                   [= 15 Registros |v]   [Imprimir]  [Pantalla Completa]  [Descargar XLS/CSV] |
| (#txtBuscadorRapido)                                                                           (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)     (#btnExportar)     |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE ÓRDENES RECHAZADAS (tblPtrsRechazadas):                                                                                                             |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+-----------+------------+------------+ |
| | ACCIÓN | PTR           | ITEM PLAN     | SUB PROY                  | ZONAL      | EECC   | DES. AREA| FEC.PREV.  | VALOR MAT  | VALOR MO  | TOTAL      | ESTADO     | |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+-----------+------------+------------+ |
| |[$][Pnc]| 2019-25060013 | 19-2520600013 | ADECUACIONES INDOOR/OUT...| ICA        | LARI   | MO_PIN   | 2020-01-01 |       0.00 |    129.57 |     129.57 | RECHAZADA  | |
| |[$][Pnc]| 2019-26110103 | 19-2611100110 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,168.50 |    453.50 |   4,622.00 | RECHAZADA  | |
| |[$][Pnc]| 2019-26110104 | 19-2611100113 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,367.00 |    475.09 |   4,842.09 | RECHAZADA  | |
| |[$][Pnc]| 2019-26110105 | 19-2611100112 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,565.50 |    496.68 |   5,062.18 | RECHAZADA  | |
| |[$][Pnc]| 2019-26110106 | 19-2611100114 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,764.00 |    518.28 |   5,282.28 | RECHAZADA  | |
| |[$][Pnc]| 2019-26110107 | 19-2611100115 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |     794.00 |    405.99 |   1,199.99 | RECHAZADA  | |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+-----------+------------+------------+ |
| Leyenda de componentes:                                                                                                                                                 |
| [ACCIÓN: [$] = btnValorizacion (Ícono verde) | [Pnc] = btnEditarPtr (Ícono de lápiz de edición)]                                                                        |
| [ESTADO: bdgEstadoPtr (As-Is: código crudo '01' / To-Be: Badge visual descriptivo 'RECHAZADA')]                                                                          |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

### 3.2 Matriz de Campos y Catálogo de Componentes UI

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Selector Desplegable | No | Filtra por subproyecto técnico de Planta Interna (ej. `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`). Dispara `onChange`. | Carga catálogo de subproyectos activos de PIN. Actualiza reactivamente la consulta de grilla. |
| `cboEmpresaColaboradora` | `EECC` | Selector Desplegable | No | Filtra por empresa colaboradora asignada a la orden (ej. `LARI`, `COBRA`). Dispara `onChange`. | Carga lista maestra de Empresas Colaboradoras de Red Fija. |
| `cboZonal` | `ZONAL` | Selector Desplegable | No | Filtra por demarcación territorial de la central o nodo (ej. `ICA`, `LIMA OESTE`). Dispara `onChange`. | Despliega zonales operativas de Planta Interna. |
| `cboMesPrevisto` | `MES PREVISTO EJECUCION` | Selector Desplegable | No | Filtra por mes previsto de ejecución programado. Dispara `onChange`. | 12 meses cronológicos (Enero a Diciembre). |
| `cboArea` | `AREA` | Selector Desplegable | No | Discrimina órdenes por área presupuestal (`MO_PIN`, `MAT_PIN`). Dispara `onChange`. | Opciones: `TODOS`, `MO_PIN` (Mano de Obra PIN), `MAT_PIN` (Materiales PIN). |
| `cboUsuario` | `USUARIO` | Selector Desplegable | No | Filtra por usuario gestor asignado a la orden. Dispara `onChange`. | Despliega catálogo de cuentas autorizadas en el sistema. |
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Filtrado dinámico en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Coincidencia parcial insensible a mayúsculas/minúsculas en PTR, Itemplan, Subproyecto o EECC. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Control de registros por vista. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones: 15, 30, 45, Todos. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador formateado para reporte tabular. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Expande la grilla ocultando barras laterales para auditoría intensiva. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Descarga archivo Excel preservando formatos numéricos y financieros. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Exporta los datos a archivo `.csv` en codificación UTF-8. Dispara `onClick`. | Descarga masiva estructurada para procesamiento analítico. |
| `tblPtrsRechazadas` | Grilla DataTable | Sí | Grilla principal de 12 columnas operativas. Soporta ordenamiento y selección. | Despliega columnas: ACCIÓN, PTR, ITEM PLAN, SUB PROY, ZONAL, EECC, DES. AREA, FEC. PREVISTA, VALOR MAT, VALOR MO, TOTAL, ESTADO. |
| `btnValorizacion` | Ícono `[$]` verde en `ACCIÓN` | Botón de Ícono | No | Visualización de la cotización y detalle de importes base de la orden. Dispara `onClick`. | Abre diálogo informativo de consulta rápida de partidas presupuestadas. |
| `btnEditarPtr` | Ícono Lápiz en `ACCIÓN` | Botón de Acción | Sí | Disparador principal de edición de orden rechazada. Dispara `onClick`. | Redirige a la pantalla/modal de edición de partidas de la PTR (`HU-FIJ-247`). En To-Be se erradica definitivamente cualquier input en blanco residual. |
| `lblPtr` | `PTR` | Etiqueta de Texto | Sí | Código identificador de la PTR rechazada (ej. `2019-25060013`). | Solo lectura. |
| `lblItemplan` | `ITEM PLAN` | Etiqueta de Texto | Sí | Código unívoco del plan de obra vinculado (ej. `19-2520600013`). | Solo lectura en texto plano. |
| `lblSubproyecto` | `SUB PROY` | Etiqueta de Texto | Sí | Denominación del subproyecto técnico (ej. `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`). | Solo lectura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Demarcación zonal operativa (ej. `ICA`, `LIMA OESTE`). | Solo lectura. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Razón social de la contrata (ej. `LARI`, `COBRA`). | Solo lectura. |
| `lblDesArea` | `DES. AREA` | Etiqueta de Texto | Sí | Clasificación técnica del área presupuestal (ej. `MO_PIN`). | Solo lectura. |
| `lblFecPrevista` | `FEC. PREVISTA` | Fecha (`YYYY-MM-DD`) | Sí | Fecha prevista de ejecución programada (ej. `2020-01-01`, `2019-12-28`). | Solo lectura. |
| `lblValorMat` | `VALOR MAT` | Decimal Moneda (PEN) | Sí | Importe acumulado de materiales (ej. `0.00`, `4,168.50`). | Solo lectura formateado con 2 decimales y separador de miles. |
| `lblValorMo` | `VALOR MO` | Decimal Moneda (PEN) | Sí | Importe acumulado de mano de obra (ej. `129.57`, `453.50`). | Solo lectura formateado con 2 decimales y separador de miles. |
| `lblTotal` | `TOTAL` | Decimal Moneda (PEN) | Sí | Monto total consolidado de la PTR (ej. `129.57`, `4,622.00`). | Solo lectura: $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$. |
| `bdgEstadoPtr` | `ESTADO` | Insignia / Badge | Sí | Estado operativo de la PTR rechazada. | **As-Is:** Código crudo `01`. **To-Be:** Renderiza una insignia visual estilizada (`mat-chip`) con texto legible **`RECHAZADA`** y color distintivo de alerta (rojo/ámbar). |
| `spnCargaRechazadas` | Spinner de Progreso | Spinner UI | No | Indicador de espera durante la descarga reactiva de registros. | Se activa mientras el microservicio procesa la consulta de grilla. |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido exclusivamente a personal de Redes TDP con Permiso DB ID 103. Prohibición tajante a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan la estampa de tiempo y usuario gestor sin alterar estados. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | Las órdenes deben pertenecer a Itemplans registrados de Red Fija en Planta Interna. | Integridad de Entidad |
| `RN-FIJ-015` | Segmentación PIN | La bandeja lista exclusivamente peticiones de trabajo correspondientes a Planta Interna (`idTipoPlanta = 2`). | Dominio Operativo |
| `RN-FIJ-019` | Formulación de Totales | El importe consolidado debe respetar estrictamente: $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$. | Validación Matemática |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-731`: `"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."` (Intento de acceso por perfil de contrata o sin permiso DB 103).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope `fija:po_rechazadas:read`).
* **Mensaje Informativo de Grilla:**
  * `MSG-GLO-004`: `"No se encontraron PTRs rechazadas que coincidan con los criterios de búsqueda aplicados."` (Búsqueda sin coincidencias).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboEmpresaColaboradora`, `cboZonal`, `cboMesPrevisto`, `cboArea`, `cboUsuario` (Cabecera de Filtros 2x3):**
  * *Función Operativa:* Delimitar la cola de órdenes rechazadas por subproyecto técnico, contrata asignada, ámbito territorial, mes programado, área técnica (`MO_PIN` / `MAT_PIN`) o usuario gestor.
  * *Evento / Acción Disparadora:* Evento `onChange` en cualquiera de los selectores.
  * *Validación y Reglas Asociadas:* Filtros relacionales combinados mediante operadores lógicos en la consulta backend.
  * *Feedback Visual al Usuario:* Bloqueo reactivo de la grilla mostrando `spnCargaRechazadas` y actualización inmediata de resultados.

* **`txtBuscadorRapido` (Buscador Dinámico):**
  * *Función Operativa:* Filtrado instantáneo por texto sobre los registros cargados en memoria.
  * *Evento / Acción Disparadora:* Evento `onInput` con `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Búsqueda por coincidencia parcial en PTR, Itemplan, Subproyecto y EECC.
  * *Feedback Visual al Usuario:* Depuración fluida de filas; si no hay coincidencias muestra la alerta `MSG-GLO-004`.

* **`tblPtrsRechazadas`, Columna ACCIÓN y Normalización de ESTADO (Dictamen To-Be):**
  * *Función Operativa:* Presentar la grilla de 12 columnas operativas en formato limpio y accesible.
  * *Evento / Acción Disparadora:* Carga de vista y paginación.
  * *Validación y Reglas Asociadas:*
    1. En la columna `ACCIÓN` **se erradica definitivamente el campo de texto en blanco disfuncional del sistema legacy**, manteniendo únicamente el botón informativo de valorización `btnValorizacion` y el botón de edición `btnEditarPtr`.
    2. En la columna `ESTADO` **se sustituye el código crudo `01` por el badge visual `bdgEstadoPtr` (`RECHAZADA`)**, aportando comprensión inmediata al operador.
  * *Feedback Visual al Usuario:* Grilla estructurada, filas alternadas con hover, montos numéricos alineados a la derecha y formateados en moneda nacional (`S/ #,##0.00`).

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera institucional con tarjeta de filtros `mat-card`, barra de herramientas de exportación y grilla reactiva `mat-table` con paginador `MatPaginator` configurable en [15, 30, 45, Todos].
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` para los filtros con Angular Signals administrando el estado de la grilla (`ptrsSignal`).
* **Flujo de Interacción:**
  1. El gestor TDP accede a la ruta `/bandejaRechazados`.
  2. El sistema valida el scope `fija:po_rechazadas:read` y descarga las PTRs en estado rechazado (`estado = '01'`).
  3. El usuario aplica filtros (ej. Subproyecto: `VIDEO DIGITAL`, Zonal: `LIMA OESTE`).
  4. La grilla actualiza las 12 columnas mostrando las órdenes filtradas sin inputs residuales y con el badge `RECHAZADA`.
  5. El gestor presiona el botón "Editar PTR" (`btnEditarPtr`) para proceder con el mantenimiento correctivo de partidas (`HU-FIJ-247`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-246 @smoke @happy_path
Escenario: Filtrado de PTRs rechazadas y visualización limpia de grilla To-Be
  Dado que el Gestor de Integratel con scope "fija:po_rechazadas:read" accede a "/bandejaRechazados"
  Cuando aplica filtros por Subproyecto "VIDEO DIGITAL" y Zonal "LIMA OESTE"
  Entonces el sistema consulta las órdenes en estado rechazado que cumplen ambos criterios
  Y renderiza la tabla "tblPtrsRechazadas" estructurada en 12 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN presenta los botones de acción sin ningún campo de texto en blanco
  Y la columna ESTADO muestra la insignia "RECHAZADA" en lugar del código numérico "01"
  Y los montos de VALOR MAT, VALOR MO y TOTAL se muestran formateados con decimales y separador de miles.

@HU-FIJ-246 @functional @data_integrity
Escenario: Carga de registro de producción y verificación de totales
  Dado que la grilla carga la orden "2019-26110103" perteneciente al Itemplan "19-2611100110"
  Entonces verifica que el Subproyecto sea "VIDEO DIGITAL" y la EECC sea "COBRA"
  Y el área corresponda a "MO_PIN" con fecha prevista "2019-12-28"
  Y el VALOR MAT sea "4,168.50" y el VALOR MO sea "453.50"
  Y el TOTAL compute exactamente "4,622.00" cumpliendo la regla RN-FIJ-019.

@HU-FIJ-246 @negative @security
Escenario: Bloqueo de acceso para empresas colaboradoras (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/bandejaRechazados"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-731".

@HU-FIJ-246 @alternative @export
Escenario: Exportación de datos de PTRs rechazadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de órdenes en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 12 columnas y la integridad de metadatos
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Bandeja PTR Rechazadas.png`](assets/Bandeja%20PTR%20Rechazadas.png) | Captura de pantalla real de la Bandeja de PTR Rechazadas en producción (`/bandejaRechazados`). | Valida la cuadrícula de 6 filtros superiores (2x3), los botones utilitarios (impresora, pantalla completa, descarga), la grilla de 12 columnas (`ACCIÓN`, `PTR`, `ITEM PLAN`, `SUB PROY`, `ZONAL`, `EECC`, `DES. AREA`, `FEC. PREVISTA`, `VALOR MAT`, `VALOR MO`, `TOTAL`, `ESTADO`) y el valor numérico `01` en la columna ESTADO normalizado a `bdgEstadoPtr`. |
