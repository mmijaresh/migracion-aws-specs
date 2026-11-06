---
id: "HU-FIJ-240"
title: "Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-APROBINTERNA"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
legacy_reference:
  route: "/aprobInterna"
  permission_db_id: 59
  endpoint: "controllers/cf_plantaInterna/C_aprobacion_interna.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Draft"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-240`  
> **Flujo Origen:** `FL-FIJ-RT-APROBINTERNA`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-240` (✅ Entregado)
* **Título de la Historia:** Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Aprobación PIN (`/aprobInterna`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 59: `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `MAYORISTA_GESTOR` [113], `TERRITORIO_INGENIERIA_JEFE` [132], `DESPLIEGUE_REDES_JEFE` [119], `CALIDAD_JEFE` [158], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de aprobación de Planta Interna, delimitar las obras pendientes mediante 6 filtros relacionales y un buscador dinámico en tiempo real, visualizar una grilla paginada de 13 columnas con normalización del estado a insignias descriptivas, e inspeccionar el desglose financiero de partidas en el modal de detalle con cálculos automáticos de Mano de Obra y Materiales, (✅ Entregado)
* **Valor / Beneficio (Para):** Fiscalizar integralmente los costos y metrados de las propuestas económicas formuladas por las empresas colaboradoras antes de emitir cualquier dictamen, garantizando la consistencia tarifaria y previniendo sobrecostos presupuestales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`, scope `fija:pin:gestor`): Gestor titular de Planta Interna.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial zonal.
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor de redes de acceso y transporte.
  * `MAYORISTA_GESTOR` (ID `113`, scope `fija:mayorista:gestor`): Gestor de proyectos mayoristas y coubicación.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`) y `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefaturas de ingeniería y despliegue.
  * `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`): Equipo de aseguramiento de calidad y baremos.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`): Soporte operativo y TI.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Acceso estrictamente prohibido bajo la regla de Segregación de Funciones (`RN-GLO-001`). Las contratas formulan cotizaciones pero no pueden auditar ni auto-aprobarse propuestas económicas.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:aprobacion_pin:read` (homologado con Permiso DB ID `59`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado por la directiva estructural `*hasPermission="'fija:aprobacion_pin:read'"`. Si el usuario carece del scope, se bloquea la vista y se notifica el mensaje `MSG-FIJ-711`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/planta-interna/cotizaciones-pendientes` y `GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/detalle` protegidos mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:read')")`. Responde con `HTTP 403 Forbidden` ante solicitudes no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el flujo macro de Planta Interna (`planta_interna.md`), tras el registro de la obra y la formulación técnica de la cotización por parte de la contratista en `bandeja_cotizacion_pin.md`, el expediente ingresa al Hito 9.3 (Validación de Cotización). Esta historia proporciona la consola de consulta, filtrado y auditoría analítica de partidas para los gestores técnicos de TDP.
* **Paso previo en la operación:** La EECC culmina el registro de partidas y envía la cotización desde la Bandeja de Cotización Planta Interna (`bandeja_cotizacion_pin.md`).
* **Paso posterior en la operación:** Con la información auditada, el Gestor de Integratel resuelve el dictamen mediante la aprobación (`HU-FIJ-241`) o el rechazo motivado (`HU-FIJ-242`).
* **Premisas de Estado:** La grilla lista expedientes en estado de cotización pendiente de dictamen (As-Is ID `2`, normalizado To-Be como `DISEÑO / COTIZADO`).
* 🚫 **Fuera de Alcance:** La persistencia de dictámenes de aprobación o rechazo (atendidos en `HU-FIJ-241` y `HU-FIJ-242`), la edición o adición de partidas por la contrata, y la gestión de compras ante SAP ERP / ROBOTOC.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `mdl`, `lbl`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubproyecto` | Selector Desplegable | No | Filtra por subproyecto técnico de PIN. Dispara `onChange`. | Carga asíncrona de subproyectos activos de Planta Interna. Actualiza reactivamente la grilla. | ✅ Entregado |
| `cboEmpresaColaboradora` | Selector Desplegable | No | Filtra por contrata asignada (EECC). Dispara `onChange`. | Carga el catálogo maestro de contratas activas de Red Fija. | ✅ Entregado |
| `cboZonal` | Selector Desplegable | No | Filtra por demarcación territorial de la central. Dispara `onChange`. | Despliega zonas operativas (Lima y zonales provinciales). | ✅ Entregado |
| `cboMesPrevisto` | Selector Desplegable | No | Filtra por mes previsto de ejecución de la obra. Dispara `onChange`. | Lista fija de 12 meses cronológicos (Enero a Diciembre). | ✅ Entregado |
| `cboArea` | Selector Desplegable | No | Segmenta por tipo de presupuesto (`MAT` o `MO`). Dispara `onChange`. | Opciones: `TODOS`, `MAT` (Materiales), `MO` (Mano de Obra). | ✅ Entregado |
| `cboUsuario` | Selector Desplegable | No | Filtra por usuario gestor registrado. Dispara `onChange`. | Despliega usuarios activos asociados a los perfiles con Permiso 59. | ✅ Entregado |
| `txtBuscadorRapido` | Cuadro de Texto | No | Filtrado dinámico en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Placeholder "Buscar registros...". Filtra por coincidencia en ItemPlan, Proyecto, Subproyecto, PTR o EECC. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Define la cantidad de registros por página. Dispara `onChange`. | Opciones configurables: 10, 25, 50, 100 registros. Por defecto 25. | ✅ Entregado |
| `btnImprimir` | Botón de Acción | No | Imprime la vista de la grilla formateada. Dispara `onClick`. | Lanza diálogo de impresión del navegador con estilos optimizados para reporte. | ✅ Entregado |
| `btnPantallaCompleta` | Botón de Acción | No | Alterna la visualización a modo pantalla completa. Dispara `onClick`. | Maximiza el contenedor de la grilla ocultando barras laterales para auditoría. | ✅ Entregado |
| `btnExportarExcel` | Botón de Acción | No | Exporta los registros filtrados a archivo `.xlsx`. Dispara `onClick`. | Genera archivo Excel con columnas numéricas formateadas y fórmulas preservadas. | ✅ Entregado |
| `btnExportarCsv` | Botón de Acción | No | Exporta los registros a archivo `.csv` en UTF-8. Dispara `onClick`. | Descarga masiva para conciliación analítica sin pérdida de caracteres especiales. | ✅ Entregado |
| `tblCotizacionesPin` | Grilla DataTable | Sí | Grilla principal de 13 columnas operativas. Soporta ordenamiento y selección. | Columnas: Acción, PTR, Itemplan, Proyecto, Subproyecto, Zonal, EECC, Área, Fecha Prevista, Valor MAT, Valor MO, Total, Estado. | ✅ Entregado |
| `bdgEstadoCotizacion` | Insignia / Badge | Sí | Visualización descriptiva del estado de la obra. | Traduce ID numérico As-Is a insignias To-Be: ID 1 (`PRE-DISEÑO`), ID 2 (`DISEÑO / COTIZADO`), ID 8 (`PENDIENTE OC`), ID 3 (`EN OBRA`). | ✅ Entregado |
| `btnDetalleCotizacion` | Botón de Ícono | Sí | Botón "$" en columna Acción de cada fila. Dispara `onClick`. | Abre el modal interactivo `mdlDetalleCotizacion` cargando el desglose analítico de partidas. | ✅ Entregado |
| `mdlDetalleCotizacion` | Modal Emergente | No | Contenedor modal del desglose analítico de partidas. | Backdrop bloqueante. Permite revisar actividades, baremos, precios y costos calculados. | ✅ Entregado |
| `tblPartidasCotizacion` | Grilla DataTable | Sí | Grilla de 8 columnas al interior de `mdlDetalleCotizacion`. | Columnas: Actividad, Precio, Baremo, Cantidad, Costo MO Total, Precio Kit, Costo Material, Total. | ✅ Entregado |
| `lblSumaMoTotal` | Etiqueta Numérica | Sí | Totalizador acumulado de Mano de Obra al pie del modal. | Calcula reactivamente la sumatoria de Costo MO Total: coincide con columna Valor MO. | ✅ Entregado |
| `lblSumaMatTotal` | Etiqueta Numérica | Sí | Totalizador acumulado de Materiales al pie del modal. | Calcula reactivamente la sumatoria de Costo Material: coincide con columna Valor MAT. | ✅ Entregado |
| `lblImporteTotalGeneral` | Etiqueta Numérica | Sí | Total consolidado general de la cotización al pie del modal. | Suma total: Costo MO Total + Costo Material. Coincide con columna Total de grilla. | ✅ Entregado |
| `btnCerrarModalDetalle` | Botón de Acción | Sí | Cierra el modal de detalle sin realizar cambios. Dispara `onClick`. | Cierra `mdlDetalleCotizacion` y retorna el foco a la fila consultada. | ✅ Entregado |
| `spnCargaCotizaciones` | Spinner de Progreso | No | Indicador de carga asíncrona de datos. | Se muestra mientras se consumen los endpoints de grilla o detalle. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido al universo de 14 perfiles técnicos TDP con Permiso DB ID 59. Prohibición expresa a contratas EECC (IDs 127 y 107). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría y exportaciones de datos deben preservar la integridad y estampa de auditoría. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La grilla lista cotizaciones en estado pendiente de evaluación técnica. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las obras corresponden a recintos internos (centrales, salas técnicas, MDFs) sin requerimiento de licencias municipales en esta fase. | Dominio Operativo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Intento de acceso por perfil de contrata o sin permiso DB 59).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT expirado o inválido).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Ausencia de scope en token).
* **Mensaje Informativo de Grilla:**
  * `MSG-GLO-004`: `"No se encontraron cotizaciones pendientes con los criterios de búsqueda seleccionados."` (Resultado de búsqueda vacío en grilla).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboEmpresaColaboradora`, `cboZonal`, `cboMesPrevisto`, `cboArea`, `cboUsuario` (Selectores de Cabecera):**
  * *Función Operativa:* Permitir al gestor acotar la cola de trabajo por tipología técnica, contrata, región geográfica, programación mensual, tipo de recurso o gestor asignado.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar cualquier valor.
  * *Validación y Reglas Asociadas:* Selección no excluyente; los filtros operan de forma aditiva en la consulta backend.
  * *Feedback Visual al Usuario:* Al cambiar cualquier filtro, la grilla se bloquea temporalmente mostrando `spnCargaCotizaciones` y refresca los resultados de inmediato.

* **`txtBuscadorRapido` (Buscador Dinámico en Tiempo Real):**
  * *Función Operativa:* Búsqueda rápida interactiva por texto libre sobre los registros cargados en memoria o en paginación reactiva.
  * *Evento / Acción Disparadora:* Evento `onInput` con operador de desaceleración `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Coincidencia parcial insensible a mayúsculas/minúsculas en columnas clave (Itemplan, PTR, Proyecto, Subproyecto, EECC).
  * *Feedback Visual al Usuario:* Filtrado inmediato de filas en la tabla; si no hay coincidencias, renderiza la fila vacía con `MSG-GLO-004`.

* **`tblCotizacionesPin` y `bdgEstadoCotizacion` (Grilla de 13 Columnas con Normalización To-Be):**
  * *Función Operativa:* Presentar el inventario ordenado de cotizaciones con montos financieros de MO y Materiales.
  * *Evento / Acción Disparadora:* Carga inicial de vista o eventos de paginación / ordenamiento.
  * *Validación y Reglas Asociadas:* Normalización del estado numérico legacy: ID 1 se visualiza como badge gris `PRE-DISEÑO`, ID 2 como badge ámbar `DISEÑO / COTIZADO`, ID 8 como badge azul `PENDIENTE OC`, ID 3 como badge verde `EN OBRA`.
  * *Feedback Visual al Usuario:* Filas alternadas con efecto hover; montos monetarios alineados a la derecha y formateados en moneda nacional (`S/ #,##0.00`).

* **`btnDetalleCotizacion` y `mdlDetalleCotizacion` (Modal de Desglose Financiero "$"):**
  * *Función Operativa:* Permitir la auditoría granular de actividades, precios unitarios de contrato, factores de baremo y paquetes de kits de materiales.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono "$" de la fila seleccionada.
  * *Validación y Reglas Asociadas:* Ejecuta las fórmulas canónicas de liquidación:
    * $\text{Costo MO Total} = \text{Precio} \times \text{Baremo} \times \text{Cantidad}$
    * $\text{Costo Material} = \text{Precio Kit} \times \text{Cantidad}$
    * $\text{Total Partida} = \text{Costo MO Total} + \text{Costo Material}$
  * *Feedback Visual al Usuario:* Despliega modal `mdlDetalleCotizacion` con tabla interna de 8 columnas y bloque consolidado al pie con `lblSumaMoTotal`, `lblSumaMatTotal` y `lblImporteTotalGeneral` resaltados en negrita.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con barra de herramientas de filtros en tarjeta superior (`pnlFiltros`), grilla principal con paginación reactiva y modal analítico modal flotante (`mat-dialog`).
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` para los filtros con observables combinados mediante `combineLatest` y `debounceTime`. Las filas de la grilla se gestionan mediante una Angular Signal `cotizacionesSignal` que alimenta el `MatTableDataSource`.
* **Flujo de Interacción:**
  1. El Gestor TDP autenticado accede a la ruta `/aprobInterna`.
  2. El sistema valida el scope `fija:aprobacion_pin:read` y carga las cotizaciones pendientes.
  3. El usuario aplica filtros (ej. Zonal: `LIMA`, Subproyecto: `PIN MODERNIZACION CENTRALES`).
  4. La tabla se actualiza mostrando las 13 columnas operativas con sus montos y badges normalizados.
  5. El usuario pulsa el botón "$" de una fila; el modal `mdlDetalleCotizacion` se abre instantáneamente mostrando el detalle de partidas y cálculos totalizadores al pie.
  6. El usuario audita la información y cierra el modal mediante `btnCerrarModalDetalle` para retornar a la grilla principal.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-240 @smoke @happy_path
Escenario: Carga exitosa, aplicación de filtros combinados y visualización de cotizaciones
  Dado que el usuario con rol "TERRITORIO_INGENIERIA_PIN_GESTOR" y scope "fija:aprobacion_pin:read" está autenticado
  Y existen cotizaciones de Planta Interna registradas en estado "DISEÑO / COTIZADO"
  Cuando accede a la ruta "/aprobInterna" y selecciona el Subproyecto "PIN MODERNIZACION CENTRALES" y Zonal "LIMA"
  Entonces el sistema consulta las cotizaciones que cumplen ambos criterios
  Y renderiza la grilla "tblCotizacionesPin" mostrando las 13 columnas operativas
  Y la columna Estado muestra la insignia visual "DISEÑO / COTIZADO" en lugar del ID numérico
  Y los montos de "Valor MAT", "Valor MO" y "Total" se presentan formateados en moneda nacional.

@HU-FIJ-240 @happy_path @modal
Escenario: Inspección analítica de partidas y verificación de fórmulas en modal "$"
  Dado que el gestor visualiza en la grilla el Itemplan "26-6993469121" con Valor MAT "S/ 1,450.00" y Valor MO "S/ 2,830.00"
  Cuando hace clic en el botón "$" de la columna Acción
  Entonces el sistema abre el modal interactivo "mdlDetalleCotizacion"
  Y lista las partidas técnicas en la tabla "tblPartidasCotizacion" detallando Actividad, Precio, Baremo, Cantidad, Costo MO Total, Precio Kit, Costo Material y Total
  Y calcula en el pie del modal la sumatoria de Mano de Obra en "S/ 2,830.00", Materiales en "S/ 1,450.00" y Total General en "S/ 4,280.00"
  Y al hacer clic en "btnCerrarModalDetalle" el modal se cierra preservando la vista de la grilla.

@HU-FIJ-240 @negative @security
Escenario: Bloqueo de acceso por perfil no autorizado o contratista EECC (SoD)
  Dado que un usuario autenticado con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/aprobInterna"
  Cuando el sistema evalúa sus permisos y scopes
  Entonces bloquea el acceso en frontend y backend por política de segregación de funciones (SoD)
  Y muestra la notificación de seguridad "MSG-FIJ-711" impidiendo la visualización de datos de cotización.

@HU-FIJ-240 @alternative @export
Escenario: Exportación de datos de la grilla a formato Excel y CSV
  Dado que el gestor cuenta con 45 cotizaciones filtradas en la grilla "tblCotizacionesPin"
  Cuando presiona el botón "btnExportarExcel"
  Entonces el sistema genera y descarga un archivo ".xlsx" con las 13 columnas y los valores financieros íntegros
  Y cuando presiona "btnExportarCsv" descarga el archivo ".csv" con codificación UTF-8 sin truncamiento de información.
```\n