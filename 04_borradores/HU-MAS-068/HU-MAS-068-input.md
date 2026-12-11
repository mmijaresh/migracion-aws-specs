---
id: "HU-MAS-068"
title: "Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-065"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFase"
  permission_db_id: 319
  endpoint: "/linea-opex/fase/import"
target_architecture:
  frontend: "Angular 18+ (MatDialog / File Uploader / Batch Preview Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-068`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-068` (✅ Entregado)
* **Título de la Historia:** Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada Excel, subir un archivo con múltiples asignaciones de presupuesto anualizado (`Línea OPEX`, `Fase` y `Monto Presupuesto`), auditar en una grilla de previsualización la consistencia de datos y la validez contra catálogos, y confirmar la inserción/actualización por lotes en la base de datos (✅ Entregado)
* **Valor / Beneficio (Para):** Cargar de forma automatizada la apertura presupuestaria anual de todas las líneas operativas de Más Despliegue, reduciendo drásticamente el tiempo operativo y evitando discrepancias de tipeo manual (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:linea_fase:import`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `mdlImportacionPresupuestoFase` con zona de carga drag & drop, validación de tipo de archivo (`.xlsx`), procesamiento con previsualización fila por fila y botón de confirmación condicionado a la existencia de filas aptas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/lineas-fases/importar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:import')")`. Parser mediante Apache POI Streaming, resolución de IDs contra catálogos maestros (`linea_opex`, `fase`), validación de importes $> 0$ e inserción o actualización batch (`upsert`) gestionada en transacción única.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Al cierre de cada ejercicio contable y aprobación del nuevo Plan Operativo de Telefónica, GETEC debe registrar simultáneamente los presupuestos de decenas de líneas OPEX para el nuevo año fiscal. El cargador masivo garantiza que los techos anuales queden homologados e inicializados antes del inicio del periodo operativo.
* **Paso previo en la operación:** Acceso a la consola de presupuestos OPEX (`HU-MAS-065`) y pulsación de `btnAbrirModalCargaMasiva`.
* **Paso posterior en la operación:** Disponibilidad de los nuevos saldos anuales en la grilla maestra y asignación a subproyectos en `linea_opex_fase_subproyecto.md`.
* **Premisas de Estado:** Archivo Excel con cabeceras requeridas (`LINEA_OPEX`, `FASE`, `PRESUPUESTO`) y montos numéricos válidos.
* 🚫 **Fuera de Alcance:**
  * Asignación unitaria interactiva (cubierto en `HU-MAS-066`).
  * Transferencias entre líneas (cubierto en `HU-MAS-067`).
  * Presupuestos de inversión CAPEX.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlImportacionPresupuestoFase` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente para el flujo de importación por lote. | Bloquea backdrop; estructurado en 3 pasos (Carga $\rightarrow$ Previsualización $\rightarrow$ Persistencia). | ✅ Entregado |
| `btnDescargarFormatoFase` | Botón de Acción Secundaria | **Sí** | Descarga la plantilla oficial Excel (`formato_presupuesto_linea_fase.xlsx`). Dispara `onClick`. | Descarga directa con 3 columnas cabecera bloqueadas y filas de ejemplo. | ✅ Entregado |
| `fupPlantillaPresupuestoFase` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite arrastrar o examinar el archivo `.xlsx` a procesar. Dispara `change`, `drop`. | Valida extensión obligatoria (`.xlsx`) y peso máximo (10 MB). | ✅ Entregado |
| `btnProcesarArchivoExcelFase` | Botón de Acción Principal | **Sí** | Envía el archivo para parsing y validación previa de montos. Dispara `onClick`. | Habilitado solo cuando existe archivo adjunto; activa spinner de análisis. | ✅ Entregado |
| `tblPrevisualizacionLoteFase` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila por fila. Dispara `pageChange`, `sortChange`. | Presenta 6 columnas: Nro Fila, Línea OPEX, Fase, Presupuesto Base (S/), Diagnóstico, Badge Estado. | ✅ Entregado |
| `lblResumenLoteFase` | Etiqueta Informativa de Resumen | **Sí** | Muestra el resumen del lote: Total Filas, Total Aptas, Rechazadas y Presupuesto Total S/. | Actualización reactiva inmediata tras el análisis del backend. | ✅ Entregado |
| `bdgEstadoFilaFase` | Badge de Estado en Fila | **Sí** | Refleja la aptitud de cada fila para su inserción/actualización. | Verde para `APTO`; Rojo para `RECHAZADO` (detalle en diagnóstico). | ✅ Entregado |
| `btnConfirmarImportacionFase` | Botón de Acción Transaccional | **Sí** | Ejecuta la inserción definitiva de las filas aptas en base de datos. Dispara `onClick`. | Habilitado solo si existe al menos una fila en estado `APTO`. | ✅ Entregado |
| `btnCancelarImportacionFase` | Botón de Descarte | **No** | Cancela el proceso y cierra el modal sin alterar la base de datos. Dispara `onClick`. | Limpia archivo y grilla previa; retorna al estado original. | ✅ Entregado |
| `spnProcesandoArchivoFase` | Indicador de Progreso | **No** | Visualiza el estado de parsing y persistencia en base de datos. | Overlay modal con spinner y mensaje de espera. | ✅ Entregado |
| `tstResultadoImportacionFase` | Notificación Toast | **No** | Emite notificaciones emergentes tras el procesamiento del lote. | Toast de éxito (`MSG-MAS-SUC-068`) o advertencia en pantalla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda línea presupuestada por lote debe corresponder estrictamente a gasto operativo corriente (**OPEX**). | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Consistencia de Montos en Lote | Las filas deben contener líneas y fases existentes en los catálogos maestros y montos numéricos estrictamente mayores a cero ($> 0$). Si una fila corresponde a un registro preexistente con consumo, el nuevo presupuesto no puede ser inferior a lo ya comprometido. | Control Financiero Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo presupuesto insertado o actualizado en lote se persiste con el usuario responsable (`id_usuario_registro`), timestamp del servidor y estado `1: ACTIVO`. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:presupuesto:linea_fase:import`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-068`  
  *Texto oficial:* `"Se importaron exitosamente {total} presupuestos de Líneas OPEX por Fase."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-LNF-004`: `"Error en las filas de la plantilla de carga masiva."`
  * `MSG-MAS-ERR-068`: `"El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-068`: `"¿Está seguro de procesar el archivo Excel e importar los {total_aptos} presupuestos válidos?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormatoFase` (Botón de Acción):**
  * *Función Operativa:* Proporciona la plantilla `.xlsx` oficial con las cabeceras requeridas.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga inmediata del archivo estructurado.
* **`fupPlantillaPresupuestoFase` (Cargador de Archivos):**
  * *Función Operativa:* Zona de arrastre y selección del archivo a importar.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida extensión `.xlsx` y peso $\le 10$ MB.
  * *Feedback Visual:* Muestra tarjeta con icono de Excel, nombre de archivo y peso en KB.
* **`tblPrevisualizacionLoteFase` (Grilla de Previsualización):**
  * *Función Operativa:* Presenta el diagnóstico detallado fila a fila antes del guardado.
  * *Columnas:*
    1. *Fila:* Número de fila en el archivo original.
    2. *Línea OPEX:* Nombre o código de la línea extraído.
    3. *Fase:* Año fiscal correspondiente.
    4. *Presupuesto:* Importe monetario propuesto.
    5. *Diagnóstico:* Motivo de no aptitud (ej. "Línea no existe", "Fase inexistente", "Monto menor a lo comprometido").
    6. *Estado:* Badge verde `APTO` o rojo `RECHAZADO`.
  * *Feedback Visual:* Paginador integrado y resaltado semántico por fila.
* **`btnConfirmarImportacionFase` (Botón de Acción):**
  * *Función Operativa:* Persiste únicamente las filas clasificadas como `APTO`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si no existen filas aptas. Excluye automáticamente filas observadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal estructurado en 3 pasos: (1) Carga y descarga de plantilla, (2) Tabla de previsualización y diagnóstico, (3) Confirmación e inserción batch.
* **Manejo de Estado Reactivo:** Uso de Signals para almacenar el archivo, el array de resultados de validación y contadores calculados (`aptosCount = computed(...)`).
* **Flujo de Interacción:**
  1. El analista pulsa "Carga Masiva" en la consola principal.
  2. Se abre `mdlImportacionPresupuestoFase`. Si es necesario, descarga la plantilla de ejemplo.
  3. Sube el archivo `.xlsx` completado y pulsa `btnProcesarArchivoExcelFase`.
  4. El backend parsea el archivo y valida la existencia de líneas, fases y consistencia de montos.
  5. La grilla muestra las filas aptas para inserción y marca en rojo las filas con error.
  6. El analista revisa el resumen y pulsa `btnConfirmarImportacionFase`.
  7. El backend ejecuta la persistencia atómica en `lineaopex_fase`.
  8. El modal se cierra, se despliega el toast `MSG-MAS-SUC-068` y la grilla principal se recarga mostrando los nuevos balances.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-068 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de presupuestos OPEX por Fase
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:import" está autenticado
  Y dispone de un archivo Excel con 10 asignaciones presupuestales válidas
  Cuando carga el archivo en "fupPlantillaPresupuestoFase" y presiona "btnProcesarArchivoExcelFase"
  Entonces el sistema procesa el lote y muestra las 10 filas en "tblPrevisualizacionLoteFase" con badge "APTO"
  Y al presionar "btnConfirmarImportacionFase"
  Entonces el backend persiste 10 registros en "lineaopex_fase" con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-068"
  Y actualiza la grilla principal con los nuevos techos presupuestales

@HU-MAS-068 @negative @validation
Escenario: Detección y rechazo de filas con líneas inexistentes o montos negativos
  Dado que el archivo Excel contiene 7 filas válidas, 2 con nombres de línea inexistentes y 1 con presupuesto negativo
  Cuando el usuario procesa el archivo
  Entonces la grilla clasifica 7 filas como "APTO" y 3 filas como "RECHAZADO" con diagnósticos descriptivos
  Y emite la advertencia oficial "MSG-MAS-LNF-004": "Error en las filas de la plantilla de carga masiva."
  Y permite confirmar la importación exclusivamente para las 7 filas aptas

@HU-MAS-068 @negative @file_format
Escenario: Rechazo de archivo que no cumple con el formato estructurado requerido
  Dado que el usuario carga un archivo no soportado o con columnas desordenadas
  Cuando presiona "btnProcesarArchivoExcelFase"
  Entonces el sistema detiene el análisis
  Y despliega el mensaje de error "MSG-MAS-ERR-068"
  Y mantiene la grilla vacía sin persistir cambios

@HU-MAS-068 @alternative @cancel
Escenario: Cancelación de la importación y descarte del lote analizado
  Dado que el usuario procesó un archivo y visualiza la grilla de previsualización
  Cuando hace clic en "btnCancelarImportacionFase"
  Entonces el modal se cierra y descarta todos los datos analizados
  Y no se realiza ninguna modificación en la base de datos
```
