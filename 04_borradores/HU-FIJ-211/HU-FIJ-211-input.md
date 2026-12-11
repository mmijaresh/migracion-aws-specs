---
id: "HU-FIJ-211"
title: "Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad (liqui)"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
prerequisites:
  - "HU-USR-001"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-005"
legacy_reference:
  route: "/liqui"
  permission_db_id: 11
  endpoint: "controllers/cf_liquidacion/C_liquidacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-211`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-211` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Multicriterio en Bandeja de Aprobación CAPEX con Triple Condición de Visibilidad (`liqui`) (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Gestión VR / Bandeja de Aprobación CAPEX (`/liqui`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles oficiales autorizados: `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_PEX_GESTOR`, `TERRITORIO_PEX_CERTIFICADOR`, `TERRITORIO_PEX_HFC_OPERACIONES`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la consola `/liqui`, consultar la grilla consolidada de órdenes de trabajo (PTR/PO) de materiales pertenecientes a proyectos de inversión CAPEX que satisfagan simultáneamente la triple condición de visibilidad (PEP 2 asignada, Grafo técnico asociado y estado Pre-aprobado), aplicando filtros de cabecera TO BE (Subproyecto, EECC, Fase, Zonal, Mes Previsto, Año), utilizando el buscador reactivo interno, paginación configurable y utilitarios de exportación e impresión, (✅ Entregado)
* **Valor / Beneficio (Para):** Auditar, fiscalizar y priorizar ágilmente las órdenes de materiales elegibles para asignación de Vale de Reserva (VR), identificando además quiebres o trazas de procesamiento del robot RPA (`RPASAPUSER`) para asegurar la oportuna ejecución física en campo. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):** Perfiles activos en producción con Permiso DB ID 11 (`Bandeja Aprob`):
  * `TERRITORIO_INGENIERIA_GESTOR` (ID: 145 - Operador Principal)
  * `TERRITORIO_PEX_GESTOR` (ID: 124 - Gestor Territorial)
  * `TERRITORIO_PEX_CERTIFICADOR` (ID: 150 - Certificador PEX)
  * `TERRITORIO_PEX_HFC_OPERACIONES` (ID: 151 - Operaciones HFC)
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID: 126 - Soporte Zonal)
  * `DESPLIEGUE_SOPORTE` (ID: 106 - Soporte Despliegue)
  * `TI_SOPORTE` (ID: 149 - Soporte TI Central)
  * `ADMINISTRADOR` (ID: 4 - Gobierno Global)
* **Segregación de Funciones Estricta (SoD):** Bloqueo perimetral HTTP 403 Forbidden para usuarios de Empresas Colaboradoras (`JEFE DE OBRA EECC` ID 91/92, `TECNICO EECC` ID 37/62) y `CONSULTOR COTIZACIONES` (ID 35) bajo regla `SOD-FIJ-001`. Las contratas no tienen visibilidad ni facultades de auditoría sobre esta bandeja.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:capex:approve`, `fija:materiales:audit`
  * **Claims Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:jefatura` (restringe a demarcaciones territoriales permitidas para el gestor).
* **Comportamiento en Frontend (Angular 18+):** Control de acceso por directiva `*hasPermission="'fija:capex:approve'"`. Si no cuenta con el permiso, redirige a vista de error 403 emitiendo `MSG-FIJ-617`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `@PreAuthorize("hasAuthority('SCOPE_fija:capex:approve')")`. Retorna HTTP 403 ante tokens sin atribución.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En proyectos de infraestructura financiados bajo gasto de capital (CAPEX), las órdenes de materiales (PTR/PO) requieren validación previa de imputación a Elementos PEP de nivel 2 y Grafos SAP. Esta consola es la ventanilla única donde el Gestor de Integratel filtra y prioriza las órdenes pre-aprobadas para certificar su consistencia antes de la asignación formal de VR.
* **Paso previo en la operación:** La contrata o proyectista generó la PO de materiales vinculada a un ItemPlan con PEP 2 y Grafo ya asignados, quedando en estado "Pre-aprobado" (`Pre` / `estado_po = 2`).
* **Paso posterior en la operación:** El gestor audita el detalle de materiales descargando el Excel en layout SAP (`HU-FIJ-212`) o inicia el flujo de asignación del Vale de Reserva en modal asistido (`HU-FIJ-213`) para su aprobación definitiva (`HU-FIJ-214`).
* **Premisas de Estado y Triple Condición Obligatoria de Visibilidad:**
  * 1) **PEP 2 Asociada:** `po.pep2 IS NOT NULL AND po.pep2 != ''` y no igual a `'SIN CONFIGURACIÓN'`.
  * 2) **Grafo Asociado:** `po.grafo IS NOT NULL AND po.grafo != ''`.
  * 3) **Estado Operativo de la PO:** La PO debe encontrarse **estrictamente en estado `Pre-aprobado` (`2`)**. Toda orden listada cumple mandatoriamente esta condición.
  * **Variabilidad del Estado del ItemPlan (NO confundir con estado de PTR/PO):** A diferencia de la PO (obligatoriamente `Pre-aprobado`), el estado del ItemPlan asociado puede corresponder a **cualquier estado operativo que no sea posterior a `"En Obra"`** (`Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`), visible en la columna `ESTADO PLAN` (al pasar a `"Pre-Liquidado"`, el sistema valida automáticamente que no existan VR ni materiales pendientes de aprobación).
  * *Poka-Yoke de Exclusión:* Si la PO carece de cualquiera de estas 3 condiciones, el motor de consultas la excluye automáticamente del dataset.
* 🚫 **Fuera de Alcance:** La descarga del archivo Excel de materiales con layout SAP (cubierta en `HU-FIJ-212`), el modal de ingreso y validación del código VR (cubierto en `HU-FIJ-213`), la aprobación transaccional y orquestación externa a SIOM/SISEGO (cubierta en `HU-FIJ-214`), y las órdenes de mano de obra (MO) que operan en consolas independientes.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles siguen la convención Java/.NET (`txt`, `lbl`, `btn`, `cbo`, `tbl`, `pnl`, `bdg`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `cboSubProyecto` | Selector Desplegable (`Select2`) | No | Filtra por subproyecto técnico, dispara onChange | Carga reactiva de catálogo de subproyectos activos de Planta Fija | ✅ Entregado |
| `cboEecc` | Selector Desplegable (`Select2`) | No | Filtra por Empresa Colaboradora, dispara onChange | Despliega catálogo de 13 contratas (COBRA, LARI, DOMINION, etc.) | ✅ Entregado |
| `cboFase` | Selector Desplegable (`Select2`) | No | Filtra por fase/año de obra, dispara onChange | Lista años presupuestales activos (ej. 2026) | ✅ Entregado |
| `cboZonal` | Selector Desplegable (`Select2`) | No | Filtra por demarcación territorial, dispara onChange | Catálogo de Zonales técnicas (Lima Norte, Arequipa, Chiclayo, etc.) | ✅ Entregado |
| `cboMesPrevisto` | Selector Desplegable (`Select2`) | No | Filtra por mes programado, dispara onChange | Despliega meses del año (`ENE` a `DIC`) | ✅ Entregado |
| `cboAnio` | Selector Desplegable (`Select2`) | No | Filtra por año de registro, dispara onChange | Serie cronológica anual | ✅ Entregado |
| `btnBuscar` | Botón de Acción Principal | Sí | Ejecuta consulta HTTP/AJAX, dispara onClick | Aplica combinación de filtros y recarga la grilla reactiva | ✅ Entregado |
| `txtBuscarRegistros` | Cuadro de Texto / Input | No | Filtro de texto libre, dispara onInput / debounce 300ms | Filtra en caliente sobre las columnas visibles de la grilla en el cliente | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Cambia tamaño de página, dispara onChange | Opciones: 15 (defecto), 30, 45, Todo. Recalcula paginado activo | ✅ Entregado |
| `btnPrint` | Botón de Acción | No | Genera reporte de impresión, dispara onClick | Abre diálogo de impresión del navegador con estilos optimizados | ✅ Entregado |
| `btnFullScreen` | Botón de Acción | No | Alterna pantalla completa, dispara onClick | Maximiza el contenedor de la grilla ocultando paneles laterales | ✅ Entregado |
| `btnExportExcel` | Botón de Acción | No | Exporta grilla activa, dispara onClick | Descarga archivo `.xlsx` con los registros filtrados en pantalla | ✅ Entregado |
| `tblAprobacionCapex` | Grilla DataTable | Sí | Despliega POs elegibles, ordenamiento reactivo | Grilla interactiva de 24 columnas TO BE con ordenamiento por cabecera | ✅ Entregado |
| `colAccion` / `pnlAccion` | Columna de Tabla / Celda | Sí | Columna 1 de la grilla principal. En el AS IS la cabecera se encontraba vacía (sin texto identificador, visible en assets); en el TO BE debe llamarse formalmente como **"ACCIÓN"**. Contiene dos botones operativos interactivos por registro | Columna fija anclada a la izquierda con diseño dual de botones (`btnAprobarVr` superior y `btnDescargarEvidencia` inferior) | ✅ Entregado |
| `btnAprobarVr` | Botón de Acción / Ícono en Fila | Sí | Botón superior de la columna ACCIÓN: Inicia el flujo de aprobación formal de la orden CAPEX y asignación de Vale de Reserva (VR). Dispara `onClick` | Abre la ventana modal `mdlIngresoVR` para captura y validación del código VR de exactamente 7 dígitos numéricos (`RN-FIJ-023` / `HU-FIJ-213`). Disponible para gestores TDP con permiso DB 11 | ✅ Entregado |
| `btnDescargarEvidencia` | Botón de Acción / Ícono en Fila | Sí | Botón inferior de la columna ACCIÓN: Dispara la descarga del reporte y detalle de materiales de la PTR/PO en Excel. Dispara `onClick` | Ejecuta la extracción asíncrona y descarga de archivo `.xlsx` estructurado en 16 columnas con layout logístico SAP y Centro fijo `PR02` (`HU-FIJ-212`) | ✅ Entregado |
| `lblPtr` | Etiqueta / Texto | Sí | Muestra código de PO/PTR | Columna 2 de la tabla: Código unívoco de la orden (solo lectura) | ✅ Entregado |
| `lblItemPlan` | Etiqueta / Texto | Sí | Muestra código de obra (13 car.) | Columna 3 de la tabla: Formato `XX-XXXXXXXXXX` | ✅ Entregado |
| `bdgEstadoPlan` | Badge Informativo | Sí | Estado del ItemPlan asociado | Columna 4 de la tabla: cualquier estado no posterior a `En Obra` (`Pre Registro`, `Diseño`, `En Licencia`, `En Aprobación`, `En Obra`) | ✅ Entregado |
| `lblPep2` | Etiqueta / Texto | Sí | Muestra código Elemento PEP 2 | Columna 5 de la tabla: Código financiero SAP garantizado | ✅ Entregado |
| `lblGrafo` | Etiqueta / Texto | Sí | Muestra código Grafo SAP | Columna 6 de la tabla: Identificador de estructura de red SAP | ✅ Entregado |
| `lblSubProyecto` | Etiqueta / Texto | Sí | Muestra subproyecto de la obra | Columna 7 de la tabla: Solo lectura | ✅ Entregado |
| `lblZonal` | Etiqueta / Texto | Sí | Muestra demarcación territorial | Columna 8 de la tabla: Solo lectura | ✅ Entregado |
| `lblEecc` | Etiqueta / Texto | Sí | Muestra contratista asignada | Columna 9 de la tabla: Razón social de la EECC | ✅ Entregado |
| `lblFase` | Etiqueta / Numérico | Sí | Muestra año operativo | Columna 10 de la tabla: Solo lectura (ej. 2026) | ✅ Entregado |
| `lblPer` | Etiqueta / Texto | No | Dato de plan heredado | Columna 11 de la tabla: Solo lectura | ✅ Entregado |
| `lblFecSol` | Etiqueta / Fecha | Sí | Fecha de registro de la PO | Columna 12 de la tabla: Formato `DD/MM/AAAA HH:MM` | ✅ Entregado |
| `lblTipoEsp` | Etiqueta / Texto | No | Especialidad técnica heredada | Columna 13 de la tabla: Solo lectura | ✅ Entregado |
| `lblMesPrevisto` | Etiqueta / Texto | Sí | Mes programado de ejecución | Columna 14 de la tabla: Mes del calendario (`ENE` a `DIC`) | ✅ Entregado |
| `lblAnioPrevisto` | Etiqueta / Numérico | Sí | Año programado de ejecución | Columna 15 de la tabla: Año numérico | ✅ Entregado |
| `lblArea` | Etiqueta / Texto | Sí | Especialidad de materiales | Columna 16 de la tabla: Código de área (ej. `MAT_FO`) | ✅ Entregado |
| `lblTipo` | Etiqueta / Texto | Sí | Tipo de recurso | Columna 17 de la tabla: Fijo `MAT` (Materiales) | ✅ Entregado |
| `lblValorMat` | Etiqueta / Moneda | Sí | Valor monetario de materiales | Columna 18 de la tabla: Formato moneda (`S/ #,##0.00`) | ✅ Entregado |
| `bdgEstado` | Badge de Estado | Sí | Estado operativo de la PO | Columna 19 de la tabla: Fijo `Pre` (Pre-aprobado) | ✅ Entregado |
| `bdgPriorizado` | Badge Booleano | Sí | Prioridad comercial / estratégica | Columna 20 de la tabla: `SÍ` (rojo) / `NO` (gris) | ✅ Entregado |
| `bdgNuevoModelo` | Badge Booleano | Sí | Metodología de costeo | Columna 21 de la tabla: `SÍ` / `NO` | ✅ Entregado |
| `bdgConLicencia` | Badge Booleano | Sí | Permisos municipales requeridos | Columna 22 de la tabla: `SÍ` / `NO` | ✅ Entregado |
| `lblFEnvioRobot` | Etiqueta / Fecha | No | Marca temporal de atención bot | Columna 23 de la tabla: `DD/MM/AAAA HH:MM:SS` (auditoría RPA) | ✅ Entregado |
| `lblUltimoMsgRobot` | Etiqueta / Texto | No | Traza diagnóstica de robot RPA | Columna 24 de la tabla: Log retornado por el bot SAP (`RPASAPUSER`) | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Inmutabilidad de Identificadores | Los códigos de ItemPlan, PTR/PO, PEP 2 y Grafo no pueden alterarse en la grilla. | Bloqueante / Integridad |
| `RN-GLO-002` | Segregación SoD | Acceso exclusivo a usuarios con Permiso DB 11. Bloqueo perimetral a EE.CC. | Seguridad / Bloqueante |
| `RN-FIJ-001` | Integridad de Expediente | Toda PO listada pertenece a un ItemPlan formalmente registrado en PlanObra. | Consistencia |
| `RN-FIJ-005` | Triple Condición de Visibilidad | Solo se listan órdenes con PEP 2 != null, Grafo != null y estado_po = 'Pre'. | Filtro / Negocio |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Error de Seguridad:**  
  * `MSG-FIJ-617`: `"Acceso denegado: El usuario no cuenta con el permiso para la Bandeja de Aprobación."`
* **Mensaje de Sesión Caducada:**  
  * `MSG-FIJ-612`: `"Su sesión ha caducado, actualizar la página"`
* **Mensaje Informativo de Búsqueda sin Resultados:**  
  * `MSG-FIJ-INF-001`: `"No se encontraron órdenes CAPEX que cumplan con los criterios de búsqueda seleccionados."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

> **Lineamiento Arquitectural:** Prohibida la inclusión de capturas de pantalla As-Is (`assets/*.png`). La interfaz se describe exhaustivamente para su implementación en Angular 18+.

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`pnlFiltrosSuperiores` (Panel de Filtros TO BE):**
  * *Función Operativa:* Agrupa los selectores de Subproyecto, EECC, Fase, Zonal, Mes Previsto y Año para acotar la consulta.
  * *Depuración TO BE:* Elimina los controles obsoletos del AS IS (`CON ITEM PLAN`, `ESTADO`, `ÁREA`) por redundancia operativa.
  * *Evento Disparador:* Al hacer clic en `btnBuscar`, emite solicitud HTTP GET al backend enviando los query params configurados.
* **`txtBuscarRegistros` (Input de Búsqueda Rápida):**
  * *Función Operativa:* Filtrado dinámico en memoria cliente a medida que el operador tipea texto.
  * *Comportamiento:* Implementa operador `debounceTime(300)` para optimizar rendimiento sobre la colección activa.
* **`tblAprobacionCapex` (Grilla Principal de 24 Columnas TO BE):**
  * *Función Operativa:* Presenta el listado tabular de órdenes pre-aprobadas con soporte de sorting en cabeceras y renderizado condicional.
  * *Depuración TO BE:* Elimina la columna `VALOR MO` (que mostraba siempre S/. 0.00 en el sistema legado) concentrándose exclusivamente en materiales.
  * *Columnas de Diagnóstico RPA:* Las columnas `lblFEnvioRobot` y `lblUltimoMsgRobot` permiten auditar el estado del procesamiento desatendido ejecutado por `RPASAPUSER`.
* **`colAccion` / Columna 1 de la Grilla (Normalización de Cabecera "ACCIÓN"):**
  * *Contexto AS IS vs TO BE:* En la interfaz legacy (AS IS, evidenciado en `assets/Grilla principal.png` y `assets/Filtros.png`), la cabecera de la primera columna se encontraba visualmente vacía (sin texto o rótulo identificador). Para el modelo objetivo (TO BE), se titula obligatoriamente como **`"ACCIÓN"`**, garantizando accesibilidad, usabilidad y cumplimiento de estándares UI.
  * *Disposición UI:* Celda fija anclada a la izquierda que aloja dos botones operativos interactivos (`btnAprobarVr` superior y `btnDescargarEvidencia` inferior).
* **`btnAprobarVr` (Botón de Aprobación y Asignación de VR - Superior):**
  * *Función Operativa:* Iniciar el trámite de validación y pase a obra de la orden de materiales CAPEX seleccionada.
  * *Evento Disparador:* `onClick`.
  * *Validación y Reglas Asociadas:* Permite abrir el modal `mdlIngresoVR` para el ingreso del Vale de Reserva de exactamente 7 dígitos numéricos (`RN-FIJ-023` / `HU-FIJ-213`).
  * *Feedback Visual:* Ícono interactivo representativo (check circular en el AS-IS) con tooltip explicativo *"Aprobar y Asignar Vale de Reserva"*.
* **`btnDescargarEvidencia` (Botón de Descarga de Evidencias de Materiales - Inferior):**
  * *Función Operativa:* Solicitar al backend la extracción y generación asíncrona del detalle consolidado de materiales y partidas asociados a la PTR/PO seleccionada.
  * *Evento Disparador:* `onClick`.
  * *Validación y Reglas Asociadas:* Despacha la descarga automática del archivo Excel (`.xlsx`) estructurado en 16 columnas normalizadas con layout logístico SAP y Centro logístico fijo `PR02` (`HU-FIJ-212`).
  * *Feedback Visual:* Ícono interactivo de descarga (flecha hacia bandeja) con tooltip *"Descargar Detalle de Materiales (.xlsx)"*, mostrando micro-spinner en el botón durante la generación del stream binario.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Encabezado con título del módulo, panel superior de filtros en grid responsivo (3 columnas en desktop), barra de herramientas de tabla (buscador a la izquierda, botones utilitarios a la derecha) y grilla principal con scroll horizontal fluido y sticky header.
* **Manejo de Estado Reactivo:** Implementado con Angular Signals para la colección de registros y filtros activos. El estado de carga activa un skeleton loader o spinner central `spnCargaGrilla`.
* **Segregación:** Enrutamiento protegido por Guard `PermissionGuard` validando el scope `fija:capex:approve`.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-211 @smoke @happy_path
Escenario: Consulta exitosa de órdenes CAPEX bajo la triple condición obligatoria de visibilidad
  Dado que el Gestor de Integratel (TDP) con permiso DB 11 y scope "fija:capex:approve" accede a "/liqui"
  Cuando el sistema consulta el repositorio de órdenes de trabajo
  Entonces despliega la grilla "tblAprobacionCapex" con 24 columnas operativas
  Y la primera columna se titula formalmente como "ACCIÓN" alojando los botones duales de aprobación ("btnAprobarVr") y descarga de evidencias ("btnDescargarEvidencia")
  Y la tabla incluye únicamente órdenes que satisfacen simultáneamente:
    | Condicion | Regla de Validación |
    | PEP 2 | po.pep2 no es nulo, no está vacío y no es "SIN CONFIGURACIÓN" |
    | Grafo | po.grafo no es nulo y no está vacío |
    | Estado PO | estado_po es igual a "Pre" (Pre-aprobado) |
  Y muestra los controles superiores de paginación fija con 15 registros por defecto.

@HU-FIJ-211 @filtering @multicriterio
Escenario: Filtrado multicriterio superior y búsqueda rápida en tiempo real
  Dado que el gestor se encuentra en la bandeja "/liqui" con órdenes cargadas
  Cuando selecciona el subproyecto "FTTH BARRANCA" en "cboSubProyecto"
  Y selecciona la contrata "COBRA" en "cboEecc"
  Y presiona el botón "btnBuscar"
  Entonces el sistema actualiza la grilla mostrando únicamente las órdenes coincidentes
  Cuando el gestor escribe "2026-10" en "txtBuscarRegistros"
  Entonces la tabla filtra en tiempo real sin recargar la página mostrando las filas que contienen dicho texto.

@HU-FIJ-211 @rpa @diagnostico
Escenario: Monitoreo y trazabilidad diagnóstica del robot RPA en grilla
  Dado que existen órdenes procesadas por el bot "RPASAPUSER"
  Cuando el gestor examina la grilla principal
  Entonces visualiza en la columna "lblFEnvioRobot" la fecha y hora exacta del intento de atención
  Y en la columna "lblUltimoMsgRobot" la traza de diagnóstico emitida por el robot
  Permitiendo identificar quiebres operativos para intervención manual.

@HU-FIJ-211 @negative @security_sod
Escenario: Bloqueo perimetral a usuarios de Empresas Colaboradoras (SoD)
  Dado que un usuario con perfil "JEFE DE OBRA EECC" o "TECNICO EECC" intenta acceder a "/liqui"
  Cuando emite la solicitud de acceso a la vista o invoca el endpoint backend
  Entonces el API Gateway intercepta la llamada por carecer del scope "fija:capex:approve"
  Y retorna código HTTP 403 Forbidden
  Y el frontend despliega el mensaje de seguridad "MSG-FIJ-617" impidiendo la carga de datos.
```\n