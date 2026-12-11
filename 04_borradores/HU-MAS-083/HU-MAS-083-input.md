---
id: "HU-MAS-083"
title: "Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-PROV"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-080"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getCargaMasivaLineaOpexProveedor"
  permission_db_id: 342
  endpoint: "/getCargaMasivaLineaOpexProveedor"
target_architecture:
  frontend: "Angular 18+ (Material Stepper / Drag-and-Drop File Upload / Observability Table)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-083`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-PROV`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-083` (✅ Entregado)
* **Título de la Historia:** Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC (Finanzas) / Supervisor de Finanzas (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla Excel estandarizada, cargar un archivo con múltiples asignaciones de líneas OPEX por contratista, pre-visualizar en una grilla de observabilidad los registros válidos y las inconsistencias detectadas, y confirmar la persistencia atómica en bloque del lote aprobado (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar masivamente la configuración presupuestal anual y las renegociaciones contractuales de Más Despliegue, garantizando que ninguna asignación inconsistente o duplicada ingrese al sistema operativo (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):**
  * **Importación y Carga Masiva:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_opex_proveedor:import`.
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Pantalla dedicada con asistente por pasos (Stepper), área interactiva de drag-and-drop para archivos `.xlsx`/`.xls`, panel de métricas de pre-validación y grilla con código de colores según el estado de cada fila. Botón de aprobación masiva habilitado únicamente si existen registros válidos listos para persistir.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/plantilla` (GET para descarga) y `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/procesar` (POST multipart) protegidos con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:import')")`. Valida sintaxis, existencia en catálogos y unicidad de cada fila. El endpoint `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/confirmar` ejecuta la inserción batch atómica bajo `@Transactional` garantizando ACID total.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Al inicio de cada periodo fiscal o tras la adjudicación de contratos marco de obras móviles, finanzas debe cargar cientos de combinatorias contractuales. La importación manual unitaria resultaría ineficiente; por ello se dispone de esta capacidad de ingesta por lote con pre-validación exhaustiva.
* **Paso previo en la operación:** Descarga de la plantilla estructurada oficial y diligenciamiento por parte del analista financiero.
* **Paso posterior en la operación:** Auditoría en la grilla principal (`HU-MAS-080`) y habilitación inmediata de techos presupuestales para órdenes de compra (`RN-MAS-022`).
* **Premisas de Estado:** Archivo Excel válido con las 4 columnas canónicas requeridas: `PROMOTOR`, `LINEA OPEX ORIGEN`, `PROVEEDOR`, `LINEA OPEX PROVEEDOR`.
* 🚫 **Fuera de Alcance:**
  * Modificación unitaria de asignaciones individuales (atendido en `HU-MAS-082`).
  * Carga masiva de obras o partidas CAPEX (PEPs y Grafos).
  * Creación automática de nuevas empresas colaboradoras no homologadas previamente.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`pnl`, `lbl`, `txt`, `cbo`, `btn`, `tbl`, `mdl`, `frm`, `dlg`, `spn`, `tst`, `icn`, `fup`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `pnlCargaMasiva` | Panel Contenedor | **Sí** | Agrupa la zona de carga, métricas y grilla de observaciones. | Tarjeta con elevación y flujo visual secuencial (Stepper). | ✅ Entregado |
| `btnDescargarPlantillaExcel` | Botón de Descarga | **No** | Genera y descarga el formato oficial Excel. Dispara `onClick`. | Invoca endpoint de descarga binaria de la plantilla (`.xlsx`). | ✅ Entregado |
| `fupArchivoExcel` | Control de Carga Multipart | **Sí** | Zona drag-and-drop o explorador para seleccionar el archivo. Dispara `change`, `drop`. | Valida extensiones `.xlsx` y `.xls`, y tamaño máximo (10 MB). Rechazo si es inválido (`MSG-MAS-PRV-015`). | ✅ Entregado |
| `lblNombreArchivoSeleccionado` | Etiqueta Informativa | **No** | Muestra el nombre y peso del archivo cargado. | Formato tipográfico destacado con icono de hoja de cálculo. | ✅ Entregado |
| `btnProcesarArchivoExcel` | Botón de Acción Principal | **Sí** | Transmite el archivo para su análisis y pre-validación. Dispara `onClick`. | Activa spinner de procesamiento batch y despliega resultados. | ✅ Entregado |
| `pnlResumenPrevalidacion` | Panel de Métricas / Chips | **No** | Despliega contadores resumen del procesamiento del archivo. | Chips informativos: Total Filas, Válidas (verde), Inconsistentes (rojo). | ✅ Entregado |
| `lblTotalFilas` | Etiqueta Numérica | **No** | Cantidad total de registros analizados en la hoja. | Conteo total calculado por el backend. | ✅ Entregado |
| `lblFilasValidas` | Etiqueta Numérica | **No** | Cantidad de registros conformes listos para inserción. | Destacado en color verde. | ✅ Entregado |
| `lblFilasInconsistentes` | Etiqueta Numérica | **No** | Cantidad de registros que presentan observaciones o errores. | Destacado en color rojo. | ✅ Entregado |
| `tblObservacionesCarga` | Grilla de Datos (MatTable) | **Sí** | Despliega fila por fila el diagnóstico del archivo analizado (`#tbObservacion`). | Grilla paginada con fondos condicionales (verde: conforme, rosado: error). | ✅ Entregado |
| `lblFilaExcelNumero` | Etiqueta en Fila | **Sí** | Número de fila física correspondiente en el Excel. | Formato ordinal (ej. Fila #2, Fila #3). | ✅ Entregado |
| `lblPromotorExcel` | Etiqueta en Fila | **Sí** | Promotor leído en la fila analizada. | Texto descriptivo validado contra catálogo. | ✅ Entregado |
| `lblLineaOrigenExcel` | Etiqueta en Fila | **Sí** | Línea OPEX Origen leída en la fila. | Texto descriptivo validado contra `lineaopex_fase`. | ✅ Entregado |
| `lblProveedorExcel` | Etiqueta en Fila | **Sí** | Razón social de la contrata leída en la fila. | Validado contra catálogo activo de `empresacolab`. | ✅ Entregado |
| `lblLineaProvExcel` | Etiqueta en Fila | **Sí** | Sub-línea leída en la fila. | Validado contra catálogo de sub-líneas autorizadas. | ✅ Entregado |
| `lblEstadoFilaBadge` | Badge en Fila | **Sí** | Indica si la fila es apta o rechazada. | `REGISTRO VÁLIDO` (verde) o `ERROR DETECTADO` (rojo). | ✅ Entregado |
| `lblDetalleObservacion` | Etiqueta de Observación | **Sí** | Detalle exhaustivo de las inconsistencias encontradas. | Mensajes normalizados de validación (`MSG-MAS-PRV-016`). | ✅ Entregado |
| `dlgConfirmarCargaMasiva` | Diálogo de Confirmación | **Sí** | Solicita confirmación explícita para persistir el lote válido. | Mensaje `MSG-MAS-CNF-083` indicando el volumen de filas a guardar. | ✅ Entregado |
| `btnAprobarLoteMasivo` | Botón de Acción Definitiva | **Sí** | Persiste atómicamente el lote de registros conformes. Dispara `onClick`. | Deshabilitado si el lote contiene 0 filas válidas o si se detectan inconsistencias bloqueantes. | ✅ Entregado |
| `btnDescartarLote` | Botón de Acción Secundaria | **No** | Cancela la pre-validación y limpia la pantalla. Dispara `onClick`. | Restablece el asistente y permite cargar un nuevo archivo. | ✅ Entregado |
| `spnProcesandoBatch` | Indicador de Progreso | **No** | Informa el procesamiento sincrónico/asincrónico del lote. | Spinner de carga durante el análisis y la persistencia en base de datos. | ✅ Entregado |
| `tstNotificacionMasiva` | Notificación Toast | **No** | Alerta visual tras persistencia exitosa o errores de formato. | Notificación temporal en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El lote procesado gobierna exclusivamente partidas operativas (**OPEX**); cualquier mención a estructuras de capital es rechazada. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | Cada contrata incluida en el archivo debe existir y encontrarse activa en `empresacolab`; de lo contrario, la fila es marcada con error (`MSG-MAS-PRV-016`). | Gobernanza Contractual Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | La persistencia masiva registra en bloque cada tupla con el usuario autenticado (`id_usuario_registro`) y timestamp del servidor. | Auditoría y Trazabilidad Transaccional |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y posesión del scope `mas_despliegue:presupuesto:linea_opex_proveedor:import` (equivalente a permiso DB 342 bajo módulo padre 54). | Seguridad y Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-083`  
  *Texto oficial:* `"Carga masiva de Líneas OPEX por Proveedor procesada exitosamente."`
* **Mensaje de Confirmación:** `MSG-MAS-CNF-083`  
  *Texto oficial:* `"¿Está seguro de persistir las {totalFilas} asignaciones válidas procesadas desde el archivo Excel?"`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PRV-001`: `"Su sesión ha expirado, ingrese nuevamente."`
  * `MSG-MAS-PRV-003`: `"Acceso denegado: no cuenta con privilegios para la Carga Masiva de Línea OPEX Proveedor."`
  * `MSG-MAS-PRV-014`: `"Debe seleccionar un archivo para procesar data!!"`
  * `MSG-MAS-PRV-015`: `"Sólo puede subir archivos de tipo excel (.xls , .xlsx)!!"`
  * `MSG-MAS-PRV-016`: `"Se encontraron inconsistencias en el archivo. Verifique la grilla de observaciones."`
  * `MSG-MAS-PRV-017`: `"CARGA MASIVA DE LINEA OPEX PROVEEDOR, EXITOSO."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarPlantillaExcel` (Descarga Estructurada):**
  * *Función Operativa:* Genera al vuelo un archivo `.xlsx` que contiene las cabeceras predefinidas: `PROMOTOR`, `LINEA OPEX ORIGEN`, `PROVEEDOR`, `LINEA OPEX PROVEEDOR`.
  * *Comportamiento:* Permite al analista disponer de la plantilla limpia sin alterar nombres de columnas.
* **`fupArchivoExcel` y `btnProcesarArchivoExcel` (Ingesta):**
  * *Función Operativa:* Recepciona el archivo, valida su extensión MIME y lo envía en un payload multipart al endpoint de pre-procesamiento.
* **`tblObservacionesCarga` (Grilla de Diagnóstico):**
  * *Función Operativa:* Despliega cada tupla evaluada, aplicando estilos visuales inmediatos:
    - *Fondo Verde:* Registro validado contra catálogos y sin duplicidad.
    - *Fondo Rosado / Texto Rojo:* Registro con observaciones. Muestra mensajes exactos como:
      - `"LA COMBINATORIA INGRESADA YA EXISTE."`
      - `"EL PROVEEDOR INGRESADO NO ES VÁLIDO."`
      - `"DEBE INGRESAR UN PROMOTOR."`
* **`btnAprobarLoteMasivo` (Commit Transaccional):**
  * *Función Operativa:* Dispara el diálogo de confirmación `dlgConfirmarCargaMasiva` y envía la instrucción de inserción batch definitiva al backend, asegurando consistencia atómica mediante `trans_begin` / `trans_commit`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Pantalla completa accesible desde la consola principal o el menú de presupuesto. Contiene cabecera con botón de retorno, tarjeta superior de subida y descarga de plantilla, panel de contadores analíticos y grilla de observabilidad inferior.
* **Manejo de Estado Reactivo:** Modelo reactivo que gestiona el ciclo de vida de la importación (`EstadoCarga: INITIAL -> VALIDATING -> REVIEW -> COMMITTING -> FINISHED`).
* **Flujo de Interacción:**
  1. El usuario accede a la consola de carga masiva (`/presupuesto/linea-opex-proveedor/carga-masiva`).
  2. Si requiere el formato, pulsa "Descargar Plantilla".
  3. Arrastra o selecciona el archivo Excel diligenciado en `fupArchivoExcel` y pulsa "Procesar Archivo".
  4. El backend parsea las filas y devuelve el diagnóstico estructurado.
  5. La interfaz renderiza `tblObservacionesCarga` y actualiza los contadores en `pnlResumenPrevalidacion`.
  6. Si existen registros válidos, el analista pulsa "Aprobar Lote Masivo", revisa el diálogo confirmatorio y procede al guardado.
  7. El backend persiste el lote, emite el toast `MSG-MAS-SUC-083` y redirige a la consola principal actualizada.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-083 @smoke @happy_path @download
Escenario: Descarga exitosa de plantilla oficial Excel para carga masiva
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_opex_proveedor:import" está autenticado
  Cuando accede a la consola de carga masiva y pulsa el botón "btnDescargarPlantillaExcel"
  Entonces el sistema genera y descarga un archivo Excel binario
  Y el archivo contiene las cuatro cabeceras oficiales "PROMOTOR", "LINEA OPEX ORIGEN", "PROVEEDOR" y "LINEA OPEX PROVEEDOR"

@HU-MAS-083 @happy_path @batch_upload
Escenario: Procesamiento y aprobación masiva exitosa de lote 100% válido
  Dado que el operador seleccionó un archivo Excel con 15 registros correctamente formateados y sin inconsistencias
  Cuando pulsa el botón "btnProcesarArchivoExcel"
  Entonces el sistema procesa el archivo y despliega la grilla "tblObservacionesCarga"
  Y todas las filas se muestran con fondo verde y etiqueta "REGISTRO VÁLIDO"
  Y el chip "lblFilasValidas" indica "15" y "lblFilasInconsistentes" indica "0"
  Cuando el operador pulsa "btnAprobarLoteMasivo" y confirma en el diálogo "dlgConfirmarCargaMasiva"
  Entonces el sistema persiste atómicamente las 15 asignaciones en "lineaopex_proveedor"
  Y registra la auditoría inmutable de cada fila según "RN-GLO-001"
  Y muestra la notificación de éxito "MSG-MAS-SUC-083"

@HU-MAS-083 @negative @inconsistencies
Escenario: Detección y diagnóstico de filas con inconsistencias en el archivo Excel
  Dado que el archivo cargado contiene una fila con un proveedor inexistente y otra fila con una combinatoria ya existente
  Cuando el analista pulsa el botón "btnProcesarArchivoExcel"
  Entonces el sistema analiza el archivo y puebla la grilla de observaciones
  Y resalta las dos filas inconsistentes con fondo rosado y badge "ERROR DETECTADO"
  Y despliega los mensajes "EL PROVEEDOR INGRESADO NO ES VÁLIDO." y "LA COMBINATORIA INGRESADA YA EXISTE."
  Y el contador "lblFilasInconsistentes" refleja "2 errores detectados"
  Y el botón "btnAprobarLoteMasivo" solo permite aprobar los registros válidos o permanece bloqueado según la política de importación

@HU-MAS-083 @negative @invalid_file_type
Escenario: Bloqueo de archivo con formato no permitido
  Dado que el operador intenta subir un archivo con extensión ".pdf" o ".csv"
  Cuando selecciona el archivo en el control "fupArchivoExcel"
  Entonces el sistema rechaza la carga en cliente de inmediato
  Y despliega la alerta "MSG-MAS-PRV-015"
  Y el botón de procesamiento permanece inhabilitado

@HU-MAS-083 @negative @empty_file_upload
Escenario: Intento de procesar sin haber seleccionado un archivo
  Dado que el usuario se encuentra en la pantalla de carga masiva
  Cuando intenta presionar el botón "btnProcesarArchivoExcel" sin adjuntar ningún archivo
  Entonces el sistema bloquea el evento
  Y muestra el mensaje de validación "MSG-MAS-PRV-014"

@HU-MAS-083 @negative @security @rbac
Escenario: Bloqueo de acceso a usuario sin privilegios de importación masiva
  Dado que un usuario autenticado carece del scope "mas_despliegue:presupuesto:linea_opex_proveedor:import"
  Cuando intenta acceder a la consola de carga masiva
  Entonces el sistema deniega el acceso con código HTTP 403 Forbidden
  Y muestra el mensaje "MSG-MAS-PRV-003"
```
