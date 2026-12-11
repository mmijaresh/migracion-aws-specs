---
id: "HU-MAS-063"
title: "Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-CONF-SUBPROY"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase_subproyecto.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-058"
  - "HU-MAS-061"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getLineaOpexFaseSubproyecto"
  permission_db_id: 319
  endpoint: "/linea-opex/subproyecto/import"
target_architecture:
  frontend: "Angular 18+ (MatDialog / File Uploader / Batch Preview Grid)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI Streaming)"
status: Validado_Funcional
priority: "Medium"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-063`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-CONF-SUBPROY`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-063` (✅ Entregado)
* **Título de la Historia:** Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas OPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero OPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla estructurada Excel de asignación de subproyectos, subir un archivo con múltiples enlaces de Subproyecto, Línea OPEX, Fase y Combinatoria Contable, auditar en una grilla previa la consistencia contra catálogos maestros y la no-duplicidad de relaciones, y confirmar la inserción por lotes en la base de datos (✅ Entregado)
* **Valor / Beneficio (Para):** Agilizar la parametrización masiva de líneas de financiamiento operativo al inicio de cada año fiscal o ante nuevos convenios contractuales, minimizando el esfuerzo administrativo y asegurando la integridad referencial en bloque (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:subproyecto_linea:import`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "OPEX"`
* **Comportamiento en Frontend (Angular 18+):** Apertura de modal reactivo `mdlImportacionSubproyectoLinea` con cargador drag & drop de hojas de cálculo (`.xlsx`), procesamiento con previsualización fila por fila y botón de confirmación condicionado a la existencia de filas aptas.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint `/api/v1/mas-despliegue/presupuesto/subproyectos-lineas/importar` protegido con `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:subproyecto_linea:import')")`. Parser mediante Apache POI Streaming, resolución de identificadores contra catálogos maestros (`subproyecto`, `lineaopex_fase`, `combinatoria_opex`), validación de no-duplicidad e inserción batch atómica con transacción gestionada.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** La gestión presupuestaria anual de Más Despliegue requiere asociar de forma masiva decenas de subproyectos a sus nuevas líneas de gasto por fase. El procesamiento por lotes permite a GETEC realizar esta configuración de manera automatizada garantizando que ninguna obra quede sin cobertura presupuestal.
* **Paso previo en la operación:** Acceso a la consola de enlaces Subproyecto - Línea OPEX (`HU-MAS-061`) y pulsación de `btnAbrirModalImportacion`.
* **Paso posterior en la operación:** Disponibilidad inmediata de las vinculaciones en la grilla y habilitación de creación de obras en `Registro Obra Pin`.
* **Premisas de Estado:** Archivo Excel con cabeceras requeridas (`SUBPROYECTO`, `LINEA_OPEX`, `FASE`, `CECO`, `CUENTA`, `AREA_FUNCIONAL`) y catálogos maestros previamente cargados.
* 🚫 **Fuera de Alcance:**
  * Asignación unitaria interactiva (cubierto en `HU-MAS-062`).
  * Desvinculación de relaciones (cubierto en `HU-MAS-064`).
  * Enlaces para proyectos CAPEX (gobernados por Bolsas PEP).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`mdl`, `lbl`, `btn`, `fup`, `tbl`, `bdg`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlImportacionSubproyectoLinea` | Diálogo Modal (MatDialog) | **Sí** | Contenedor emergente amplio para el flujo de carga masiva. | Bloquea backdrop; organizado en 3 fases (Carga $\rightarrow$ Previsualización $\rightarrow$ Persistencia). | ✅ Entregado |
| `btnDescargarFormatoSubproyecto` | Botón de Acción Secundaria | **Sí** | Descarga la plantilla oficial Excel (`formato_subproyecto_linea_opex.xlsx`). Dispara `onClick`. | Descarga directa con 6 columnas cabecera bloqueadas y filas de ejemplo. | ✅ Entregado |
| `fupPlantillaSubproyectoLinea` | Cargador de Archivos (Drag & Drop) | **Sí** | Permite arrastrar o examinar el archivo `.xlsx` a procesar. Dispara `change`, `drop`. | Valida extensión obligatoria (`.xlsx`) y peso máximo (10 MB). | ✅ Entregado |
| `btnProcesarArchivoExcelSubproyecto` | Botón de Acción Principal | **Sí** | Envía el archivo para parsing y validación contra catálogos maestros. Dispara `onClick`. | Habilitado solo cuando existe archivo adjunto; activa spinner de análisis. | ✅ Entregado |
| `tblPrevisualizacionLoteSubproyecto` | Grilla de Datos (MatTable) | **Sí** | Despliega los resultados de la validación fila por fila. Dispara `pageChange`, `sortChange`. | Presenta 8 columnas: Nro Fila, Subproyecto, Línea OPEX, Fase, Combinatoria (CECO/Cuenta/Área), Diagnóstico, Badge Estado. | ✅ Entregado |
| `lblResumenLoteSubproyecto` | Etiqueta Informativa de Resumen | **Sí** | Muestra el balance general: Total Filas, Total Aptas, Duplicadas / Rechazadas. | Actualización reactiva inmediata tras el análisis del backend. | ✅ Entregado |
| `bdgEstadoFilaSubproyecto` | Badge de Estado en Fila | **Sí** | Refleja la aptitud de cada fila para su inserción. | Verde para `APTO`; Rojo para `RECHAZADO`; Ámbar para `DUPLICADO`. | ✅ Entregado |
| `btnConfirmarImportacionSubproyecto` | Botón de Acción Transaccional | **Sí** | Ejecuta la inserción definitiva de las filas aptas en base de datos. Dispara `onClick`. | Habilitado solo si existe al menos una fila en estado `APTO`. | ✅ Entregado |
| `btnCancelarImportacionSubproyecto` | Botón de Descarte | **No** | Cancela el proceso y cierra el modal sin alterar la base de datos. Dispara `onClick`. | Limpia archivo y grilla previa; retorna al estado original. | ✅ Entregado |
| `spnProcesandoArchivoSubproyecto` | Indicador de Progreso | **No** | Visualiza el estado de parsing y persistencia en base de datos. | Overlay modal con spinner y mensaje de espera. | ✅ Entregado |
| `tstResultadoImportacionSubproyecto` | Notificación Toast | **No** | Emite notificaciones emergentes tras el procesamiento del lote. | Toast de éxito (`MSG-MAS-SUC-063`) o advertencia en pantalla. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Toda vinculación importada debe corresponder a subproyectos operativos vinculados a líneas de gasto corriente y combinatorias contables válidas. | Clasificación Presupuestaria |
| `RN-MAS-022` | Validación Presupuestal OPEX y Unicidad de Enlaces | El sistema audita la no-duplicidad de la relación (`subproyecto`, `lineaopex_fase`, `combinatoria_opex`). Filas duplicadas o con entidades inexistentes en catálogos maestros son rechazadas. | Unicidad / Control Bloqueante |
| `RN-GLO-001` | Auditoría Inmutable | Todo enlace insertado en lote se persiste con el usuario responsable (`id_usuario_registro`), timestamp del servidor y estado `1: ACTIVO`. | Auditoría y Seguridad |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y posesión del scope `mas_despliegue:presupuesto:subproyecto_linea:import`. | Control de Acceso |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-063`  
  *Texto oficial:* `"Se importaron exitosamente {total} configuraciones de subproyecto y línea OPEX."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-CFS-004`: `"No existe el subproyecto o línea en el catálogo maestro."`
  * `MSG-MAS-ERR-063`: `"El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido."`
* **Mensaje de Confirmación:**  
  * `MSG-MAS-CNF-063`: `"¿Está seguro de procesar el archivo Excel e importar las {total_aptas} configuraciones válidas?"`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarFormatoSubproyecto` (Botón de Acción):**
  * *Función Operativa:* Proporciona la plantilla `.xlsx` oficial con las cabeceras requeridas.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga inmediata del archivo estructurado.
* **`fupPlantillaSubproyectoLinea` (Cargador de Archivos):**
  * *Función Operativa:* Zona de arrastre y selección del archivo a importar.
  * *Evento / Acción Disparadora:* `change`, `drop`.
  * *Validación y Reglas Asociadas:* Valida extensión `.xlsx` y peso $\le 10$ MB.
  * *Feedback Visual:* Muestra tarjeta con icono de Excel, nombre de archivo y peso en KB.
* **`tblPrevisualizacionLoteSubproyecto` (Grilla de Previsualización):**
  * *Función Operativa:* Presenta el diagnóstico detallado fila a fila antes del guardado.
  * *Columnas:*
    1. *Fila:* Número de fila en el archivo original.
    2. *Subproyecto:* Nombre o código del subproyecto extraído.
    3. *Línea OPEX:* Nombre de la línea presupuestaria.
    4. *Fase:* Año fiscal.
    5. *Combinatoria:* Terna contable (`CECO` / `Cuenta` / `Área`).
    6. *Diagnóstico:* Motivo de no aptitud (ej. "Subproyecto no existe", "Línea OPEX no encontrada", "Relación ya existente").
    7. *Estado:* Badge verde `APTO`, rojo `RECHAZADO` o ámbar `DUPLICADO`.
  * *Feedback Visual:* Paginador integrado y resaltado semántico por fila.
* **`btnConfirmarImportacionSubproyecto` (Botón de Acción):**
  * *Función Operativa:* Persiste únicamente las filas clasificadas como `APTO`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Validación y Reglas Asociadas:* Deshabilitado si no existen filas aptas. Excluye automáticamente filas observadas.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Modal estructurado en 3 pasos: (1) Carga y descarga de plantilla, (2) Tabla de previsualización y diagnóstico, (3) Confirmación e inserción batch.
* **Manejo de Estado Reactivo:** Uso de Signals para almacenar el archivo, el array de resultados de validación y contadores calculados (`aptosCount = computed(...)`).
* **Flujo de Interacción:**
  1. El analista pulsa "Carga Masiva" en la consola principal.
  2. Se abre `mdlImportacionSubproyectoLinea`. Si es necesario, descarga la plantilla de ejemplo.
  3. Sube el archivo `.xlsx` completado y pulsa `btnProcesarArchivoExcelSubproyecto`.
  4. El backend parsea el archivo y valida la existencia de subproyectos, líneas y combinatorias en los catálogos maestros.
  5. La grilla muestra las filas aptas para inserción y marca en rojo las filas con error y en ámbar las relaciones ya existentes.
  6. El analista revisa el resumen y pulsa `btnConfirmarImportacionSubproyecto`.
  7. El backend inserta en bloque las filas válidas en `subproyecto_lineaopex_combinatoria`.
  8. El modal se cierra, se despliega el toast `MSG-MAS-SUC-063` y la grilla principal se recarga mostrando las nuevas asignaciones.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-063 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de enlaces Subproyecto - Línea OPEX
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:subproyecto_linea:import" está autenticado
  Y dispone de un archivo Excel con 12 enlaces válidos contra los catálogos maestros
  Cuando carga el archivo en "fupPlantillaSubproyectoLinea" y presiona "btnProcesarArchivoExcelSubproyecto"
  Entonces el sistema procesa el lote y muestra las 12 filas en "tblPrevisualizacionLoteSubproyecto" con badge "APTO"
  Y al presionar "btnConfirmarImportacionSubproyecto"
  Entonces el backend persiste 12 registros en "subproyecto_lineaopex_combinatoria" con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-063"
  Y actualiza la grilla principal con las nuevas configuraciones

@HU-MAS-063 @negative @validation
Escenario: Detección y clasificación de filas con entidades inexistentes en catálogo maestro
  Dado que el archivo Excel contiene 8 enlaces válidos y 3 filas con subproyectos no registrados en el sistema
  Cuando el usuario procesa el archivo
  Entonces la grilla clasifica 8 filas como "APTO" y 3 filas como "RECHAZADO" con diagnóstico "No existe el subproyecto o línea en el catálogo maestro"
  Y emite la advertencia "MSG-MAS-CFS-004"
  Y permite confirmar la importación exclusivamente para las 8 filas válidas

@HU-MAS-063 @negative @business_rule
Escenario: Detección y exclusión de enlaces previamente registrados
  Dado que el archivo Excel incluye 2 filas cuya relación Subproyecto, Línea y Combinatoria ya se encuentra activa en base de datos
  Cuando el sistema ejecuta la validación de unicidad según "RN-MAS-022"
  Entonces marca dichas filas con badge "DUPLICADO" y diagnóstico "Enlace ya registrado previamente"
  Y las excluye del lote a insertar

@HU-MAS-063 @alternative @cancel
Escenario: Cancelación de la importación y descarte del lote analizado
  Dado que el usuario procesó un archivo y visualiza la grilla de previsualización
  Cuando hace clic en "btnCancelarImportacionSubproyecto"
  Entonces el modal se cierra y descarta todos los datos analizados
  Y no se realiza ninguna modificación en la base de datos
```
