---
id: "HU-MAS-051"
title: "Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/presupuesto/importBolsaPep"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / File Uploader / Batch Validation Table)"
  backend: "Genesis / Spring Boot 3 (Java 21+ / Apache POI)"
status: Validado_Funcional
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-MAS-051`  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-BOLSA-PEP`  
> **Estado:** Validado Funcional  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-MAS-051` (✅ Entregado)
* **Título de la Historia:** Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (✅ Entregado)
* **Módulo Funcional:** Administrativo / Presupuesto y Finanzas CAPEX (✅ Entregado)
* **Rol de Usuario (Como):** Analista GETEC / Supervisor Financiero CAPEX (✅ Entregado)
* **Acción / Necesidad (Quiero):** Descargar la plantilla Excel oficial estructurada y cargar masivamente archivos de bolsas presupuestales PEP, procesando y validando fila por fila la consistencia de códigos PEP 1, fechas de vigencia y existencia en catálogos de Subproyectos, Fases, Estaciones y Tipos de PEP antes de la inserción transaccional definitiva en base de datos (✅ Entregado)
* **Valor / Beneficio (Para):** Cargar de forma masiva cientos de asignaciones presupuestales al inicio de cada año fiscal o ciclo de inversión en pocos segundos, garantizando la integridad referencial y reduciendo el error humano derivado de registros manuales individuales (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:import`
  * **Claims / Atributos Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Comportamiento en Frontend (Angular 18+):** El botón `btnAbrirModalCargaMasiva` abre el diálogo `mdlImportacionBolsaPep`. Integra un visor previo de resultados `tblResultadoValidacionBatch` que exhibe errores específicos por número de fila.
* **Comportamiento en Backend (Spring Boot 3):** Endpoint multipart POST protegido mediante `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:import')")`. Parser de hojas de cálculo con Apache POI que valida cada fila contra catálogos maestros; si el archivo contiene errores detiene el commit y retorna el informe detallado de inconsistencias; si es 100% conforme ejecuta la inserción masiva `@Transactional`.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** Al arrancar nuevos planes anuales de inversión (Plan Obras CAPEX), Finanzas recibe de SAP PS hojas consolidadas con cientos de elementos PEP y sus asignaciones por territorio y subproyecto. La importación masiva permite alimentar el sistema de forma ágil y homogénea.
* **Paso previo en la operación:** Descarga de la plantilla estructurada oficial y preparación del archivo de datos por el analista.
* **Paso posterior en la operación:** Las bolsas importadas exitosamente quedan en estado `ACTIVO` y pasan a estar disponibles de inmediato en la consola de bolsas PEP (`HU-MAS-049`) y en los procesos de cotización y compras.
* **Premisas de Estado:** El archivo debe tener formato `.xlsx` o `.xls` y estructurarse conforme a la plantilla oficial.
* 🚫 **Fuera de Alcance:**
  * Importación de bolsas OPEX (manejadas mediante líneas presupuestarias de gasto corriente).
  * Registro unitario interactivo (atendido en `HU-MAS-050`).
  * Cancelación o inactivación masiva de bolsas existentes.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles usan la convención canónica de prefijos Java/.NET (`lbl`, `btn`, `fup`, `tbl`, `mdl`, `pnl`, `spn`, `tst`).

| Identificador Control (Estándar Java/.NET) | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) | Estado Auditoría |
|---|---|:---:|---|---|:---:|
| `mdlImportacionBolsaPep` | Diálogo Modal Emergente (MatDialog) | **Sí** | Contenedor principal de la herramienta de importación masiva. | Modal centrado con backdrop estático. | ✅ Entregado |
| `lblTituloModalImportacion` | Etiqueta de Encabezado | **Sí** | Muestra el título: "Importación Masiva de Bolsas PEP". | Texto destacado con icono de hoja de cálculo. | ✅ Entregado |
| `btnDescargarPlantillaExcel` | Botón de Acción / Descarga | **No** | Descarga el archivo de ejemplo `formato_import_bolsa_pep.xlsx`. Dispara `onClick`. | Invoca el endpoint de plantilla del backend sin recargar página. | ✅ Entregado |
| `fupArchivoExcelBolsaPep` | Cargador de Archivos (File Uploader) | **Sí** | Permite seleccionar el archivo Excel diligenciado. Dispara `change`. | Restricción estricta a extensiones `.xlsx` y `.xls`. Tamaño máx. 5 MB. | ✅ Entregado |
| `lblNombreArchivoExcel` | Etiqueta de Feedback | **No** | Muestra el nombre y peso del archivo seleccionado. | Visible tras seleccionar un archivo válido. | ✅ Entregado |
| `tblResultadoValidacionBatch` | Grilla de Resultados / Errores | **No** | Presenta el desglose de filas con observaciones en caso de rechazo del archivo. | Columnas: `Fila`, `Subproyecto`, `Fase`, `Estación`, `PEP 1`, `Error / Observación`. | ✅ Entregado |
| `btnProcesarImportacion` | Botón de Acción Principal | **Sí** | Dispara la carga y validación batch del archivo en el servidor. Dispara `onClick`. | Deshabilitado si no se ha seleccionado archivo. Activa `spnProcesandoImportacionBatch`. | ✅ Entregado |
| `btnCerrarModalImportacion` | Botón de Cierre / Descarte | **Sí** | Cierra el modal de importación masiva. Dispara `onClick`. | Cierra el diálogo y limpia el archivo cargado en memoria. | ✅ Entregado |
| `spnProcesandoImportacionBatch` | Indicador de Progreso | **No** | Rueda animada de espera durante el procesamiento y parsing del archivo. | Visible durante la ejecución de la petición HTTP. | ✅ Entregado |

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | El parser valida que las filas del archivo correspondan a proyectos y subproyectos de inversión CAPEX. | Clasificación Presupuestal |
| `RN-MAS-013` | Gobernanza de Bolsas Presupuestales PEP | Cada fila válida genera un registro en `bolsa_pep` con `estado = 1` (ACTIVO). | Integridad Presupuestal |
| `RN-MAS-016` | Control de Días Operativos y Vencimiento | La fecha de programación de cada fila debe ser estrictamente válida en formato `YYYY-MM-DD` y posterior a la fecha actual (`RN-MAS-016`). | Validación Temporal |
| **Validación de Catálogos Maestros** | Validación Fila a Fila contra Catálogos | Cada fila debe contener nombres exactos y existentes de Subproyecto (`MSG-MAS-PEP-005`), Fase (`MSG-MAS-PEP-006`), Estación (`MSG-MAS-PEP-007`) y Tipo de PEP (`MSG-MAS-PEP-008`). | Consistencia Referencial |
| **Atomicidad del Procesamiento Batch** | Integridad Total del Lote Importado | Si al menos una fila del archivo presenta inconsistencias de catálogo o formato, el sistema no inserta ningún registro, aborta la transacción y devuelve el detalle de filas fallidas para corrección. | Integridad Transaccional |
| `RN-GLO-001` | Auditoría Inmutable | Los registros insertados persisten usuario de sesión y timestamp de registro. | Trazabilidad y Auditoría |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión válida y scope `mas_despliegue:presupuesto:bolsa_pep:import`. | Seguridad / Autorización |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensaje de Éxito:** `MSG-MAS-SUC-051`  
  *Texto oficial:* `"El archivo fue procesado exitosamente. Se insertaron {total} nuevas bolsas PEP."`
* **Mensajes de Validación y Bloqueo:**  
  * `MSG-MAS-PEP-003`: `"Archivo no recibido."`
  * `MSG-MAS-PEP-004`: `"Fecha incorrecta en la fila {fila}."`
  * `MSG-MAS-PEP-005`: `"No existe el subproyecto: {subproyecto} en nuestro catalogo."`
  * `MSG-MAS-PEP-006`: `"No existe la fase: {fase} en nuestro catalogo."`
  * `MSG-MAS-PEP-007`: `"No existe la estación: {estacion} en nuestro catalogo."`
  * `MSG-MAS-PEP-008`: `"No existe el tipo de PEP: {tipo} en nuestro catalogo."`
  * `MSG-MAS-PEP-009`: `"La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."`

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)
* **`btnDescargarPlantillaExcel` (Botón de Descarga):**
  * *Función Operativa:* Provee al analista el formato estructurado con las columnas oficiales: `SUBPROYECTO`, `FASE`, `ESTACION`, `PEP1`, `FECHA_PROGRAMACION`, `TIPO_PEP`.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Descarga automática del archivo Excel en la carpeta local del usuario.
* **`fupArchivoExcelBolsaPep` (Cargador de Archivos):**
  * *Función Operativa:* Área para arrastrar y soltar o explorar el archivo diligenciado.
  * *Evento / Acción Disparadora:* `change` / `drop`.
  * *Validación y Reglas Asociadas:* Valida formato `.xlsx` o `.xls`. Si el usuario pulsa procesar sin archivo, dispara `MSG-MAS-PEP-003`.
  * *Feedback Visual:* Nombre del archivo seleccionado y peso en pantalla.
* **`tblResultadoValidacionBatch` (Grilla de Inconsistencias):**
  * *Función Operativa:* Despliega los errores encontrados durante el parsing en el backend.
  * *Evento / Acción Disparadora:* Se renderiza automáticamente si el servidor responde con errores de validación.
  * *Validación y Reglas Asociadas:* Permite al usuario revisar qué filas corregir en su archivo local antes de reintentar.
  * *Feedback Visual:* Fila resaltada en rojo con mensaje claro de error.
* **`btnProcesarImportacion` (Botón de Acción):**
  * *Función Operativa:* Envía el `FormData` con el archivo Excel al servicio backend.
  * *Evento / Acción Disparadora:* `onClick`.
  * *Feedback Visual:* Muestra spinner `spnProcesandoImportacionBatch` y texto "Procesando lote de bolsas PEP...".

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)
* **Estructura y Layout:** Diálogo modal amplio (800px) dividido en dos secciones: zona superior de carga/descarga y zona inferior de resultados y previsualización.
* **Flujo de Interacción:**
  1. El analista pulsa "Carga Masiva" en la consola principal.
  2. Si no tiene la plantilla, hace clic en "Descargar Plantilla Excel".
  3. Diligencia las filas en Excel y sube el archivo a través de `fupArchivoExcelBolsaPep`.
  4. Pulsa "Procesar Archivo".
  5. El backend analiza el contenido. Si alguna fila falla, despliega `tblResultadoValidacionBatch` indicando el error exacto (ej. subproyecto o fase inexistente).
  6. Si todo el archivo es conforme, persiste las bolsas, cierra el modal y emite el toast de éxito `MSG-MAS-SUC-051`, refrescando la grilla de la consola principal.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-051 @smoke @happy_path
Escenario: Importación masiva exitosa de archivo Excel con bolsas PEP conformes
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:bolsa_pep:import" abre el modal de importación
  Y selecciona un archivo Excel válido "bolsas_capex_2026.xlsx" con 50 registros conformes
  Cuando pulsa el botón "Procesar Archivo"
  Entonces el backend procesa el archivo con Apache POI validando todas las filas contra los catálogos maestros
  Y ejecuta la inserción masiva en la tabla "bolsa_pep" bajo transacción atómica
  Y cierra el diálogo modal mostrando el mensaje de éxito "MSG-MAS-SUC-051"
  Y la consola principal exhibe las 50 nuevas bolsas registradas

@HU-MAS-051 @negative @catalog_validation
Escenario: Rechazo de archivo Excel por subproyecto inexistente en catálogo
  Dado que el usuario carga un archivo Excel donde la fila 15 contiene el subproyecto "SUBPROYECTO_INEXISTENTE"
  Cuando presiona "Procesar Archivo"
  Entonces el backend detiene el procesamiento sin insertar ninguna fila
  Y responde con el error "MSG-MAS-PEP-005" señalando la fila 15
  Y la interfaz despliega la grilla de inconsistencias "tblResultadoValidacionBatch" reportando el detalle para corrección

@HU-MAS-051 @negative @invalid_date
Escenario: Rechazo de archivo por formato de fecha incorrecto en fila
  Dado que el archivo Excel contiene en la fila 8 una fecha con formato inválido o texto libre
  Cuando el parser del backend procesa dicha fila
  Entonces rechaza el lote y emite la alerta "MSG-MAS-PEP-004" indicando la fila afectada

@HU-MAS-051 @alternative @template_download
Escenario: Descarga exitosa de plantilla estructurada de ejemplo
  Dado que el usuario se encuentra en el modal de importación masiva
  Cuando hace clic en el enlace o botón "Descargar Plantilla Excel"
  Entonces el sistema genera y descarga el archivo "formato_import_bolsa_pep.xlsx" conteniendo los encabezados oficiales
```
