---
id: "HU-FIJ-252"
title: "Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-BANDEJAVALIDACION"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
legacy_reference:
  route: "/bandejaValidacion"
  permission_db_id: 99
  endpoint: "controllers/cf_plantaInterna/C_bandeja_validacion.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-252`  
> **Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-252` (✅ Entregado)
* **Título de la Historia:** Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Validación PIN (`/bandejaValidacion`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_GESTOR` [145], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `CALIDAD_JEFE` [158], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de validación de Planta Interna, delimitar expedientes mediante los filtros superiores de Itemplan y Subproyecto, y visualizar una grilla paginada de 13 columnas operativas que filtre de forma estricta y exclusiva las obras en estado "Pre Liquidado" (ocultando obras finalizadas en "Terminado") con paginación configurable de 15 registros por vista, (✅ Entregado)
* **Valor / Beneficio (Para):** Disponer de una cola de trabajo limpia y sin ruidos visuales para auditar oportunamente las liquidaciones de campo enviadas por las contratistas, evitando dobles validaciones de expedientes ya concluidos. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor titular de redes y validación.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefatura de Despliegue.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial zonal.
  * `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`), `CALIDAD_JEFE` (ID `158`): Equipo de aseguramiento de calidad y auditoría de baremos.
  * `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y TI.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Acceso estrictamente prohibido (`RN-GLO-001`). Las contratistas que preliquidan no pueden auditar ni validar sus propias liquidaciones.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:validacion_pin:read` (homologado con Permiso DB ID `99`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado mediante `*hasPermission="'fija:validacion_pin:read'"`. Si el usuario no cuenta con el scope, el sistema bloquea la vista con toast `MSG-FIJ-754`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `GET /api/v1/fija/planta-interna/validaciones` protegido con `@PreAuthorize("hasAuthority('fija:validacion_pin:read')")`. El servicio inyecta mandatoriamente en la consulta SQL/JPA la condición `idEstadoPlan = 9` (Pre-Liquidado).

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el macro-flujo de Planta Interna (`planta_interna.md`), tras la preliquidación manual y de gestión registrada por la contrata en el Hito 9.6, el expediente ingresa al Hito 9.7 (Validación de la Obra). La regla To-Be corrige la inconsistencia legacy que mezclaba registros terminados con pendientes.
* **Paso previo en la operación:** La EECC culmina la instalación física y preliquida la obra adjuntando protocolos de prueba e informes técnicos.
* **Paso posterior en la operación:** El gestor inspecciona las partidas preliquidadas y evidencias documentales (`HU-FIJ-253`) para resolver el dictamen de aprobación o rechazo (`HU-FIJ-254`).
* **Premisas de Estado:** La grilla lista **únicamente expedientes en estado `Pre Liquidado`** (`ID 9`).
* 🚫 **Fuera de Alcance:** La apertura de modales de detalle de partidas y descarga de evidencias (cubierto en `HU-FIJ-253`), y la persistencia transaccional del dictamen aprobatorio o de rechazo (cubierto en `HU-FIJ-254`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`txt`, `cbo`, `btn`, `tbl`, `lnk`, `bdg`, `spn`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `txtItemplan` | Cuadro de Texto | No | Filtrado directo por código de Itemplan. Dispara `onInput` / `onBlur`. | Permite búsqueda exacta por código de 10 caracteres. | ✅ Entregado |
| `cboSubproyecto` | Selector Desplegable | No | Filtra por subproyecto técnico de PIN. Dispara `onChange`. | Carga catálogo de subproyectos activos de Planta Interna. | ✅ Entregado |
| `btnFiltrar` | Botón de Acción Primaria | Sí | Ejecuta la consulta de búsqueda en grilla. Dispara `onClick`. | Activa spinner `spnCargaValidacion` y consulta expedientes Pre-Liquidados. | ✅ Entregado |
| `txtBuscadorRapido` | Cuadro de Texto | No | Filtrado reactivo en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300ms. | Placeholder "Buscar registros...". Búsqueda rápida en memoria por cualquier columna. | ✅ Entregado |
| `cboPaginacion` | Selector Desplegable | Sí | Selector de registros por vista. Dispara `onChange`. | Por defecto en "15 Registros". Opciones configurables: 15, 30, 45, Todo. | ✅ Entregado |
| `btnPantallaCompleta` | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Expande el contenedor de la grilla ocultando barras laterales de navegación. | ✅ Entregado |
| `btnImprimir` | Botón de Acción | No | Genera vista de impresión de la grilla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador optimizado para reporte tabular. | ✅ Entregado |
| `btnExportarExcel` | Botón de Acción | No | Exporta la relación a archivo `.xlsx`. Dispara `onClick`. | Descarga documento Excel preservando fechas y datos de las 13 columnas. | ✅ Entregado |
| `btnExportarCsv` | Botón de Acción | No | Exporta los datos a formato `.csv` en UTF-8. Dispara `onClick`. | Descarga de texto plano delimitado por comas sin truncamiento de información. | ✅ Entregado |
| `tblValidacionPin` | Grilla DataTable | Sí | Grilla principal de 13 columnas operativas. Soporta ordenamiento y selección. | Columnas: ACCIÓN, ITEMPLAN, SUBPROYECTO, INDICADOR, ESTADO, CENTRAL, F. PRELIQUIDACIÓN, F. VALIDACIÓN, F. FIN PREV, COMPROMISO, F. INICIO PREV, EECC, JEFATURA. | ✅ Entregado |
| `lnkItemplanDetalle` | Enlace / Botón | Sí | Código de Itemplan en enlace de texto rojo. Dispara `onClick`. | Navega a la vista integral de detalle de obra conservando contexto. | ✅ Entregado |
| `bdgEstadoPreLiquidado` | Insignia / Badge | Sí | Visualización del estado en grilla. | Muestra exclusivamente la insignia `Pre Liquidado` (`RN-FIJ-001`). Oculta obras en `Terminado`. | ✅ Entregado |
| `spnCargaValidacion` | Spinner de Progreso | No | Indicador visual de carga asíncrona. | Se activa mientras el backend resuelve la consulta de preliquidados. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Roles | Acceso exclusivo a perfiles técnicos TDP con Permiso DB ID 99. Prohibición tajante a contratas EECC. | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría preservan estampa de acceso sin alterar estados operativos. | Trazabilidad Pasiva |
| `RN-FIJ-001` | Validación de Itemplan y Filtrado Exclusivo To-Be | La bandeja en arquitectura To-Be procesa y lista **exclusivamente obras en estado `Pre Liquidado` (ID 9)**, excluyendo obras ya validadas (`Terminado`, ID 4). | **Regla Calidad de Datos** |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obras de infraestructura interna sin afectación de vía pública ni licencias municipales. | Dominio Operativo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Seguridad y Acceso:**
  * `MSG-FIJ-754`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Intento de acceso por contratista o sin permiso DB 99).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT caducado).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Falta de scope en token).
* **Mensaje Informativo de Grilla:**
  * `MSG-FIJ-751`: `"No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."` (Búsqueda sin coincidencias).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`txtItemplan`, `cboSubproyecto`, `btnFiltrar` (Cabecera de Filtros):**
  * *Función Operativa:* Permitir al gestor consultar expedientes preliquidados por código unívoco o clasificados por línea técnica de inversión.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el botón "Filtrar".
  * *Validación y Reglas Asociadas:* Ejecuta la llamada combinando los parámetros; el backend fuerza la condición de que el estado sea estrictamente `Pre Liquidado`.
  * *Feedback Visual al Usuario:* Bloqueo reactivo de grilla con spinner `spnCargaValidacion` y renderizado de resultados conformes.

* **`txtBuscadorRapido` (Buscador Dinámico):**
  * *Función Operativa:* Filtrado instantáneo por texto libre sobre las filas cargadas en memoria.
  * *Evento / Acción Disparadora:* Evento `onInput` con desaceleración `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Búsqueda por subcadena en Itemplan, Subproyecto, Nodo, Central, EECC o Jefatura.
  * *Feedback Visual al Usuario:* Filtrado inmediato de filas; si no hay coincidencias muestra la alerta informativa `MSG-FIJ-751`.

* **`tblValidacionPin` y `bdgEstadoPreLiquidado` (Grilla de 13 Columnas To-Be):**
  * *Función Operativa:* Presentar el inventario de obras preliquidadas pendientes de dictamen.
  * *Evento / Acción Disparadora:* Carga de vista y paginación.
  * *Validación y Reglas Asociadas:* En la columna ESTADO muestra de forma exclusiva insignias descriptivas de `Pre Liquidado`. Cualquier registro en estado `Terminado` queda automáticamente oculto en la arquitectura To-Be (`RN-FIJ-001`).
  * *Feedback Visual al Usuario:* Filas alternadas con efecto hover, fechas en formato ISO (`YYYY-MM-DD`) y columna ACCIÓN con sus 4 botones interactivos operativos.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con tarjeta de filtros `mat-card`, barra utilitaria de exportación y grilla reactiva `mat-table` con paginador `MatPaginator` configurado en [15, 30, 45, Todo].
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` administrado con Angular Signals para la lista de obras preliquidadas (`obrasPreliquidadasSignal`).
* **Flujo de Interacción:**
  1. El gestor TDP accede a `/bandejaValidacion`.
  2. El sistema valida el scope `fija:validacion_pin:read` y carga la lista de obras en estado `Pre Liquidado`.
  3. El usuario aplica filtros por Subproyecto o Itemplan y pulsa "Filtrar".
  4. La grilla presenta las 13 columnas operativas, mostrando exclusivamente obras pendientes de validación.
  5. Desde aquí, el gestor procede a la auditoría técnica de partidas y evidencias (`HU-FIJ-253`) o resuelve el dictamen de validación (`HU-FIJ-254`).

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-252 @smoke @happy_path
Escenario: Filtrado exclusivo de obras en estado Pre-Liquidado (Regla To-Be)
  Dado que el Gestor de Integratel con scope "fija:validacion_pin:read" accede a "/bandejaValidacion"
  Cuando selecciona un Subproyecto y presiona el botón "btnFiltrar"
  Entonces el microservicio backend consulta y devuelve únicamente expedientes en estado "Pre Liquidado"
  Y la grilla oculta de forma automática cualquier obra que se encuentre en estado "Terminado"
  Y renderiza la tabla "tblValidacionPin" estructurada en 13 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN despliega los 4 botones operativos (Detalle $, Evidencia, Aprobar y Rechazar).

@HU-FIJ-252 @negative @security
Escenario: Bloqueo de acceso para personal de contratas (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/bandejaValidacion"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-754".

@HU-FIJ-252 @alternative @export
Escenario: Exportación de obras preliquidadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de obras preliquidadas
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 13 columnas y el formato numérico y de fechas íntegro
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```\n