---
id: "HU-MAS-060"
title: "Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-COMBINATORIA"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexCombinatoria"
  permission_db_id: 319
  endpoint: "/linea-opex/combinatoria/import"
target_architecture:
  frontend: "Angular 18+ (MatDialog / File Uploader / Batch Preview Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-060`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-COMBINATORIA`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-060` (✅ Entregado)
* **Título de la Historia:** Importación y Procesamiento Batch Masivo de Combinatorias Contables OPEX vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada de ejemplo, cargar un archivo Excel conteniendo múltiples ternas contables (`CECO`, `Cuenta Contable` y `Área Funcional`), auditar en una grilla de previsualización que los registros no presenten duplicidades ni inconsistencias de formato, y confirmar la inserción por lotes en la base de datos (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar la parametrización masiva de estructuras contables al inicio de cada año fiscal o ante despliegues de nuevos contratos corporativos, evitando el registro manual individual y garantizando la carga limpia y homologada en el catálogo maestro (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:combinatoria_opex:import`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal interactivo `mdlImportacionCombinatorias` con zona de carga de archivos drag & drop, validación de tipo de archivo (`.xlsx`), procesamiento previo con despliegue de resultados fila por fila y botón de confirmación condicionado a la existencia de filas aptas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/combinatorias-opex/importar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:combinatoria_opex:import')")`. Parser mediante Apache POI Streaming, auditoría concurrente de no-duplicidad contra la tabla `combinatoria_opex` e inserción masiva transaccional atómica con commit único para los registros válidos.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Cuando se homologan nuevos contratos marco (como SBE u operaciones de campo) o se reestructuran los centros de responsabilidad financiera de Telefónica, se generan decenas de nuevas combinatorias contables que deben ser cargadas de forma masiva. Este módulo asegura un procesamiento por lotes seguro, tolerante a fallos y con auditoría previa.
* **Paso previo en la operación:** Acceso a la consola de Combinatorias OPEX (`HU-MAS-058`) y pulsación de `btnAbrirModalImportacion`.
* **Paso posterior en la operación:** Disponibilidad inmediata de las nuevas ternas contables en la grilla maestra y asignación a líneas operativas.
* **Premisas de Estado:** Archivo en formato `.xlsx` estructurado con cabeceras `CECO`, `CUENTA` y `AREA_FUNCIONAL`.
* 🚫 **Fuera de Alcance:**
  * Alta unitaria de combinatorias (cubierto en `HU-MAS-059`).
  * Asignación de combinatorias a subproyectos (atendido en la bandeja de líneas OPEX).
  * Importación de bolsas de proyectos CAPEX (gobernado por importación de Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlImportacionCombinatorias` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente de gran tamaño para el flujo de importación masiva. | Bloquea backdrop; diseño de pasos (Carga $\rightarrow$ Previsualización $\rightarrow$ Confirmación). | ✅ Entregado |
| `btnDescargarFormatoEjemplo` | Botón de Acción Secundaria | **Sí** | Descarga el archivo de plantilla Excel (`formato_combinatoria_opex.xlsx`). Dispara `onClick`. | Descarga directa con 3 columnas cabecera bloqueadas y filas de ejemplo. | ✅ Entregado |
| `fupPlantillaCombinatorias` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite arrastrar o seleccionar el archivo `.xlsx` a importar. Dispara `change`, `drop`. | Valida tipo MIME, extensión `.xlsx` y tamaño máximo de 10 MB. | ✅ Entregado |
| `btnProcesarArchivoExcel` | Botón de Acción Principal | **Sí** | Envía el archivo para parsing y validación previa de registros. Dispara `onClick`. | Habilitado solo cuando existe archivo adjunto; activa spinner de análisis. | ✅ Entregado |
| `tblPrevisualizacionLote` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila a fila del archivo. Dispara `pageChange`, `sortChange`. | Presenta 6 columnas: Nro Fila, CECO, Cuenta Contable, Área Funcional, Diagnóstico, Badge Estado. | ✅ Entregado |
| `lblResumenLote` | Etiqueta Informativa de Resumen | **Sí** | Muestra el resumen del lote: Total Filas, Filas Aptas, Duplicadas / Rechazadas. | Actualización reactiva inmediata al culminar el análisis del parser. | ✅ Entregado |
| `bdgEstadoFila` | Badge de Estado en Fila | **Sí** | Indica la viabilidad de cada fila para su inserción. | Verde para `APTO`; Rojo para `RECHAZADO`; Ámbar para `DUPLICADO EN CATÁLOGO`. | ✅ Entregado |
| `btnConfirmarImportacionLote` | Botón de Acción Transaccional | **Sí** | Ejecuta la inserción definitiva de las filas aptas en base de datos. Dispara `onClick`. | Habilitado solo si existe al menos una fila en estado `APTO`. | ✅ Entregado |
| `btnCancelarImportacion` | Botón de Descarte | **No** | Cancela el proceso y cierra el modal sin alterar la base de datos. Dispara `onClick`. | Limpia archivo y grilla previa; retorna al estado original. | ✅ Entregado |
| `spnProcesandoArchivoExcel` | Indicador de Progreso | **No** | Se visualiza durante el parsing del archivo y la persistencia transaccional. | Overlay modal con spinner y mensaje de espera. | ✅ Entregado |
| `tstResultadoImportacion` | Notificación Toast | **No** | Emite notificaciones emergentes tras el procesamiento del lote. | Toast de éxito (`MSG-MAS-SUC-060`) o alerta en esquina superior derecha. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda combinatoria importada debe estructurarse con los 3 campos obligatorios de gasto operativo (`CECO`, `Cuenta`, `Área Funcional`). | Validación de Estructura de Datos |
| `RN-MAS-022` | Validación Presupuestal OPEX y Unicidad de Combinatorias | El parser evalúa duplicidades tanto internas dentro del archivo Excel como contra la base de datos existente. Las ternas duplicadas son excluidas de la inserción. | Unicidad / Control Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Cada registro insertado en lote se persiste con el identificador del usuario responsable (`id_usuario_registro`), timestamp del servidor y estado `1: ACTIVO`. | Auditoría y Trazabilidad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:presupuesto:combinatoria_opex:import`. | Control de Acceso y Seguridad |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-060`  
  *Texto oficial:* `"Se importaron exitosamente {total} combinatorias contables OPEX."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CMB-003`: `"Inconsistencia en los datos contables del archivo Excel."`
  * `MSG-MAS-ERR-060`: `"El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-060`: `"¿Está seguro de procesar el archivo Excel e importar las {total_aptas} combinatorias contables válidas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormatoEjemplo` (Botón de Acción):**
  * *Función Operativa:* Descarga el archivo de plantilla `.xlsx` oficial con las cabeceras `CECO`, `CUENTA` y `AREA_FUNCIONAL`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga inmediata sin recarga de pantalla.
* **`fupPlantillaCombinatorias` (Cargador de Archivos):**
  * *Función Operativa:* Zona interactiva para soltar o explorar el archivo a procesar.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida extensión `.xlsx` y peso $\le 10$ MB.
  * *Feedback Visual:* Muestra tarjeta con icono de Excel, nombre de archivo y peso en KB.
* **`tblPrevisualizacionLote` (Grilla de Previsualización):**
  * *Función Operativa:* Presenta el diagnóstico detallado fila a fila antes del commit.
  * *Columnas:*
    1. *Fila:* Número de fila en el Excel original.
    2. *CECO:* Centro de Costos extraído.
    3. *Cuenta:* Cuenta contable analizada.
    4. *Área Funcional:* Área funcional extraída.
    5. *Diagnóstico:* Motivo de rechazo o advertencia (ej. "Terna ya existe en catálogo", "Cuenta debe ser numérica", "CECO vacío").
    6. *Estado:* Badge verde `APTO`, rojo `RECHAZADO` o ámbar `DUPLICADO`.
  * *Feedback Visual:* Paginador integrado y resaltado condicional por fila.
* **`btnConfirmarImportacionLote` (Botón de Acción):**
  * *Función Operativa:* Persiste únicamente las filas clasificadas como `APTO`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si no existen filas aptas. Excluye automáticamente filas con error o duplicadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal amplio estructurado en 3 pasos: (1) Carga y descarga de formato, (2) Tabla de previsualización y diagnóstico, (3) Confirmación e inserción por lote.
* **Manejo de Estado Reactivo:** Uso de Signals para almacenar el archivo, el array de resultados de validación `batchRows = signal<CombinatoriaRowValidation[]>([])` y contadores calculados (`aptosCount = computed(...)`).
* **Flujo de Interacción:**
  1. El analista pulsa "Carga Masiva" en la consola principal.
  2. Se abre `mdlImportacionCombinatorias`. Si es necesario, descarga la plantilla de ejemplo.
  3. Carga el archivo `.xlsx` completado y pulsa `btnProcesarArchivoExcel`.
  4. El backend parsea el archivo y valida la unicidad de cada terna contra la base de datos.
  5. La grilla muestra las filas aptas para inserción y marca en rojo o ámbar las filas duplicadas o con error.
  6. El analista revisa el resumen (ej. 30 registros aptos de 35) y pulsa `btnConfirmarImportacionLote`.
  7. El backend inserta en bloque las 30 filas válidas con estado `1` y retorna confirmación.
  8. El modal se cierra, se despliega el toast `MSG-MAS-SUC-060` y la grilla de la consola principal se recarga mostrando los nuevos registros.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-060 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de combinatorias contables OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:combinatoria_opex:import" está autenticado
  Y dispone de un archivo Excel con 15 combinatorias contables válidas y no duplicadas
  Cuando carga el archivo en "fupPlantillaCombinatorias" y hace clic en "btnProcesarArchivoExcel"
  Entonces el sistema procesa el lote y muestra las 15 filas en "tblPrevisualizacionLote" con badge "APTO"
  Y al presionar "btnConfirmarImportacionLote"
  Entonces el backend persiste 15 registros en "combinatoria_opex" con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-060"
  Y actualiza la grilla principal con las combinatorias importadas

@HU-MAS-060 @negative @validation
Escenario: Detección y descarte de filas con inconsistencias contables o duplicidades
  Dado que el archivo Excel contiene 8 combinatorias válidas, 2 con cuentas no numéricas y 3 ya existentes en el catálogo
  Cuando el usuario procesa el archivo
  Entonces la grilla clasifica 8 filas como "APTO", 2 como "RECHAZADO" (diagnóstico: "Cuenta contable inválida") y 3 como "DUPLICADO" (diagnóstico: "Ya registrada")
  Y el resumen muestra "Aptas: 8 | Observadas: 5"
  Y habilita la confirmación exclusivamente para las 8 filas aptas

@HU-MAS-060 @negative @file_format
Escenario: Rechazo de archivo que no cumple con el formato estructurado requerido
  Dado que el usuario carga un archivo que no corresponde a una hoja de cálculo Excel o carece de las cabeceras requeridas
  Cuando intenta procesar el archivo
  Entonces el sistema detiene el análisis
  Y despliega el mensaje de error oficial "MSG-MAS-CMB-003": "Inconsistencia en los datos contables del archivo Excel."
  Y mantiene la grilla vacía sin persistir cambios

@HU-MAS-060 @alternative @cancel
Escenario: Cancelación de la importación y descarte del lote analizado
  Dado que el usuario procesó un archivo y visualiza la grilla de previsualización
  Cuando hace clic en "btnCancelarImportacion"
  Entonces el modal se cierra y descarta todos los datos analizados
  Y no se realiza ninguna modificación en la base de datos
```
