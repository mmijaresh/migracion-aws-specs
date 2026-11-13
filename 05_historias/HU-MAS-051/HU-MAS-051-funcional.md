# HU-MAS-051 -- Especificación Funcional: Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel

> **Identificador:** `HU-MAS-051-funcional`  
> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Módulo:** Presupuesto - Gestión de Bolsas PEP  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Historia Relacionada:** [`HU-MAS-051.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-051/HU-MAS-051.md)  
> **Estado:** Generado  

---

## 1. Identificación y Control del Documento

| Atributo | Detalle |
|---|---|
| **Código de Requerimiento** | `HU-MAS-051` |
| **Nombre Funcional** | Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel |
| **Sistema / Aplicativo** | Plan Obra 2.1 / HubLean / Más Despliegue |
| **Épica Principal** | `HL-134` (Mantenimiento de Proyectos y Presupuesto) |
| **Prerrequisito Funcional** | `HU-MAS-049` (Consola y Grilla de Bolsas PEP) |
| **Responsable Funcional** | Analista GETEC / Supervisor Financiero CAPEX |
| **Fecha de Especificación** | 2026-11-11 |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Propósito Operativo
Proveer al equipo de Gestión Técnica (GETEC) y Finanzas de Más Despliegue un mecanismo ágil, masivo y automatizado para dar de alta cientos de asignaciones presupuestales PEP correspondientes a proyectos de inversión de capital (**CAPEX**) mediante la carga de una plantilla de cálculo Excel estructurada.

### 2.2 Beneficios de Negocio
1. **Reducción Drástica del Tiempo Operativo:** La carga de 100 o más bolsas presupuestales pasa de tardar horas de tipeo individual a completarse en pocos segundos mediante un único archivo Excel.
2. **Eliminación del Error Humano:** El sistema valida contra los catálogos oficiales de negocio (Subproyectos, Fases, Estaciones y Tipos de PEP) antes de autorizar cualquier registro.
3. **Integridad Presupuestal Estricta (All-or-Nothing):** Si el archivo contiene una sola fila con error de catálogo o fecha vencida, se rechaza el lote completo, garantizando que nunca ingresen cargas incompletas o inconsistentes.
4. **Disponibilidad Inmediata para Compras:** Al procesarse exitosamente, las bolsas quedan activas y listas para vincularse a cotizaciones y órdenes de compra de materiales o mano de obra.

---

## 3. Actores, Roles y Permisos en la Interfaz (OAuth2 / ABAC)

| Rol de Usuario | Permisos Funcionales | Nivel de Acceso | Condición de Negocio |
|---|---|---|---|
| **Analista GETEC** | Descargar plantilla oficial, subir archivo Excel, procesar importación batch, consultar errores por fila. | Operativo Total | Debe pertenecer al segmento Más Despliegue con perfil financiero activo. |
| **Supervisor Financiero CAPEX** | Descargar plantilla, procesar importación batch y supervisar resultados en consola principal. | Aprobador / Supervisor | Autorizado para certificar la vigencia y carga del plan presupuestal anual. |
| **Gestor de Compras / Consulta** | Solo lectura en la consola principal; el botón de importación permanece oculto o deshabilitado. | Consulta Restringida | No cuenta con facultades de alta presupuestal. |

---

## 4. Diagrama del Flujo de Interacción Funcional (Mermaid Nativo)

```mermaid
flowchart TD
    start_import(["🟢 Inicio: Clic en Carga Masiva"]) --> check_template{"❓ ¿Cuenta con la Plantilla Oficial?"}
    
    check_template -- "No" --> click_download["📥 Clic en Descargar Plantilla Excel"]
    click_download --> download_file["📄 Descarga local de formato_import_bolsa_pep.xlsx"]
    download_file --> fill_excel["📝 Diligenciar filas en Excel según instrucciones"]
    fill_excel --> select_file
    
    check_template -- "Sí" --> select_file["📂 Seleccionar archivo Excel diligenciado (.xlsx / .xls)"]
    select_file --> validate_file_client{"❓ ¿Archivo Válido en Formato y Tamaño?"}
    
    validate_file_client -- "No (Inválido / > 5MB)" --> alert_client["⚠️ Alerta en Pantalla: Extensión o peso no admitido"]
    alert_client --> select_file
    
    validate_file_client -- "Sí" --> click_process["👆 Clic en Procesar Archivo"]
    click_process --> show_spinner["⏳ Desplegar indicador: Procesando lote de bolsas..."]
    show_spinner --> backend_validation{"❓ ¿Resultado de Validación Batch del Servidor?"}
    
    backend_validation -- "Inconsistencias Detectadas (>= 1 fila)" --> display_errors["📋 Desplegar Tabla de Errores con detalle por fila"]
    display_errors --> user_review["👀 Analista revisa inconsistencias de catálogo o fechas"]
    user_review --> fix_excel["✏️ Corregir archivo local y reintentar carga"]
    fix_excel --> select_file
    
    backend_validation -- "Lote 100% Conforme" --> show_success["✅ Toast de Éxito: Se insertaron N nuevas bolsas PEP"]
    show_success --> close_modal["🔒 Cierre automático del diálogo modal"]
    close_modal --> refresh_console["🔄 Refrescar grilla de la consola principal con bolsas activas"]
    refresh_console --> end_flow(["🔴 Fin: Carga Masiva Completada"])
```

---

## 5. Especificación Detallada de Componentes de Interfaz de Usuario (UI)

### 5.1 Diálogo Modal de Carga Masiva (`mdlImportacionBolsaPep`)
* **Ubicación:** Se superpone como ventana modal centrada sobre la consola principal de Bolsas PEP al presionar el botón `btnOpenImportModal`.
* **Dimensiones:** Diálogo modal amplio (ancho 800px) con fondo sombreado (*backdrop*) no cerrable por clic accidental fuera del área.

### 5.2 Botón de Descarga de Plantilla (`btnDescargarPlantillaExcel`)
* **Etiqueta Visual:** "Descargar Plantilla Excel" acompañada de un icono de hoja de cálculo.
* **Comportamiento:** Al pulsarse, descarga directamente en el navegador el archivo `formato_import_bolsa_pep.xlsx` con los encabezados oficiales preformateados.
* **Estructura de la Plantilla:**
  * Columna A: `SUBPROYECTO` (Texto descriptivo del subproyecto de inversión).
  * Columna B: `FASE` (Año fiscal o fase operativa, ej. `FASE 2026`).
  * Columna C: `ESTACION` (Nombre de la estación técnica o zonal).
  * Columna D: `PEP1` (Código WBS de SAP PS, ej. `P-12345678-01-01`).
  * Columna E: `FECHA_PROGRAMACION` (Fecha límite de vigencia, formato `YYYY-MM-DD`).
  * Columna F: `TIPO_PEP` (Modalidad de imputación: `MAT`, `MO` o `MAT Y MO`).

### 5.3 Selector y Cargador de Archivos (`fupArchivoExcelBolsaPep`)
* **Tipo:** Zona interactiva de arrastrar y soltar (*Drag and Drop*) y botón de exploración local de archivos.
* **Restricciones:** Extensiones aceptadas estrictamente `.xlsx` y `.xls`. Tamaño máximo permitido: 5 MB.
* **Feedback Inmediato:** Al seleccionar un archivo, muestra el nombre del archivo y tamaño en KB/MB. Si el archivo excede el tamaño, muestra mensaje de error inline y limpia el campo.

### 5.4 Grilla de Resultados y Errores Batch (`tblResultadoValidacionBatch`)
* **Visibilidad:** Oculta por defecto. Se visualiza únicamente si el servidor detecta inconsistencias en una o más filas del archivo cargado.
* **Columnas de la Grilla de Errores:**
  1. `N° Fila`: Número correlativo de fila en la hoja de cálculo donde se detectó el error.
  2. `Subproyecto`: Valor ingresado en la columna de subproyecto.
  3. `Fase`: Valor ingresado en la columna de fase.
  4. `Estación`: Valor ingresado en la columna de estación.
  5. `PEP 1`: Código WBS ingresado.
  6. `Observación / Motivo de Rechazo`: Mensaje explicativo exacto del error (ej. catálogo inexistente, fecha pasada, duplicidad).

### 5.5 Botón de Acción Principal (`btnProcesarImportacion`)
* **Etiqueta:** "Procesar Archivo".
* **Estado Inicial:** Deshabilitado hasta que el usuario seleccione un archivo válido en el cargador.
* **Acción al Clic:** Deshabilita los controles del modal, activa el spinner animado `spnProcesandoImportacionBatch` y envía el lote al servidor para validación e inserción atómica.

### 5.6 Botón de Cancelación / Cierre (`btnCerrarModalImportacion`)
* **Etiqueta:** "Cerrar" o "Cancelar".
* **Acción:** Cierra el diálogo modal y reinicia el estado del cargador de archivos y la tabla de errores en memoria.

---

## 6. Matriz de Comportamiento Dinámico y Validaciones de Entrada

| Control / Campo UI | Evento Disparador | Validación / Comportamiento | Mensaje / Feedback Visual en Pantalla |
|---|---|---|---|
| `btnDescargarPlantillaExcel` | Clic | Descarga el archivo de ejemplo estructurado desde el servidor. | Inicio de descarga local del archivo Excel. |
| `fupArchivoExcelBolsaPep` | Selección / Drop | Valida que la extensión sea `.xlsx` o `.xls` y que el tamaño no exceda 5 MB. | Exhibe nombre y tamaño; resalta en rojo si formato es inválido. |
| `btnProcesarImportacion` | Clic (Sin archivo) | Verifica presencia de archivo. Si no hay archivo seleccionado, bloquea la acción. | `"Archivo no recibido."` (`MSG-MAS-PEP-003`). |
| `btnProcesarImportacion` | Clic (Con archivo) | Deshabilita botones del modal y muestra rueda de espera animada durante el análisis del servidor. | Spinner visible con texto `"Procesando lote de bolsas PEP..."`. |
| `tblResultadoValidacionBatch` | Respuesta con error | Se dibuja en la parte inferior del modal listando cada fila con problema de catálogo o formato. | Tabla de errores con fondo de fila destacado en advertencia/error. |
| Respuesta de éxito | Cierre de batch | El modal se cierra automáticamente, emite notificación flotante verde y actualiza la consola de bolsas. | `"El archivo fue procesado exitosamente. Se insertaron {total} nuevas bolsas PEP."` (`MSG-MAS-SUC-051`). |

---

## 7. Reglas de Negocio Funcionales y Políticas de Operación

* **`RN-MAS-010` (Clasificación Exclusiva CAPEX):** El archivo Excel debe contener únicamente asignaciones presupuestales de proyectos de inversión CAPEX de Más Despliegue. No se permite mezclar imputaciones de gasto corriente (OPEX).
* **`RN-MAS-013` (Alta en Estado Activo):** Toda bolsa que cumpla los criterios de validación se registra con estado operativo `ACTIVO`, quedando lista de inmediato para recibir imputaciones en cotizaciones y órdenes de compra.
* **`RN-MAS-016` (Vigencia Operativa Estrictamente Futura):** La fecha límite de programación (`FECHA_PROGRAMACION`) indicada en cada fila debe ser estrictamente posterior a la fecha actual. No se admiten fechas pasadas ni la fecha del día actual, garantizando que toda nueva bolsa nazca con días operativos vigentes ($> 0$).
* **Integridad Transaccional del Lote (All-or-Nothing):** La importación funciona bajo el principio de todo o nada: si de un archivo de 200 filas falla tan solo 1 fila por subproyecto no encontrado o fecha inválida, ninguna de las 200 filas se registra en el sistema.
* **Validación contra Catálogos Vigentes:**
  * El Subproyecto debe coincidir exactamente con el nombre de un subproyecto activo en el catálogo corporativo.
  * La Fase debe existir en el maestro de fases anuales de inversión.
  * La Estación debe existir en el catálogo de estaciones técnicas zonales.
  * El Tipo de PEP debe ser obligatoriamente uno de los tres valores permitidos: `MAT` (Materiales), `MO` (Mano de Obra) o `MAT Y MO` (Materiales y Mano de Obra).
* **Control de No Duplicidad:** Si una combinatoria de `PEP 1` + `Subproyecto` + `Fase` + `Estación` ya se encuentra activa en el sistema o se repite dentro del mismo archivo Excel, el sistema rechaza el lote emitiendo la alerta `MSG-MAS-PEP-009`.

---

## 8. Catálogo Oficial de Mensajes del Sistema

| Código de Mensaje | Tipo | Texto Literal Oficial | Contexto de Aparición |
|---|:---:|---|---|
| `MSG-MAS-SUC-051` | Éxito | `"El archivo fue procesado exitosamente. Se insertaron {total} nuevas bolsas PEP."` | Notificación toast verde tras importar y registrar exitosamente el lote completo. |
| `MSG-MAS-PEP-003` | Error / Bloqueo | `"Archivo no recibido."` | Se intenta procesar la importación sin haber adjuntado un archivo Excel. |
| `MSG-MAS-PEP-004` | Validación | `"Fecha incorrecta en la fila {fila}."` | La fecha de programación de la fila indicada es inválida, tiene formato no reconocido o es menor o igual a la fecha actual. |
| `MSG-MAS-PEP-005` | Validación | `"No existe el subproyecto: {subproyecto} en nuestro catalogo."` | El subproyecto especificado en la fila no existe en el catálogo maestro. |
| `MSG-MAS-PEP-006` | Validación | `"No existe la fase: {fase} en nuestro catalogo."` | La fase anual especificada en la fila no existe en el catálogo maestro. |
| `MSG-MAS-PEP-007` | Validación | `"No existe la estación: {estacion} en nuestro catalogo."` | La estación técnica especificada en la fila no existe en el catálogo maestro. |
| `MSG-MAS-PEP-008` | Validación | `"No existe el tipo de PEP: {tipo} en nuestro catalogo."` | El tipo de PEP especificado no coincide con `MAT`, `MO` ni `MAT Y MO`. |
| `MSG-MAS-PEP-009` | Validación | `"La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada."` | La combinatoria ya existe activa en el sistema o se encuentra repetida dentro de la hoja Excel. |

---

## 9. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
# language: es
@HU-MAS-051 @funcional @bdd
Característica: Importación Masiva de Bolsas PEP CAPEX vía Excel

  Criterio 1: Carga y procesamiento exitoso de lote conforme (Happy Path)
    Dado que el analista financiero abre el diálogo modal "mdlImportacionBolsaPep"
    Y selecciona un archivo Excel "bolsas_capex_2026.xlsx" con 50 registros correctamente diligenciados
    Cuando hace clic en el botón "btnProcesarImportacion"
    Entonces el sistema valida la existencia de todos los Subproyectos, Fases, Estaciones y Tipos de PEP
    Y verifica que todas las fechas de programación sean mayores a la fecha actual
    Y registra las 50 nuevas bolsas en estado "ACTIVO"
    Y cierra el diálogo modal mostrando el mensaje de éxito "MSG-MAS-SUC-051" indicando 50 bolsas insertadas
    Y la consola principal de bolsas PEP actualiza automáticamente su listado

  Criterio 2: Rechazo atómico por subproyecto inexistente en catálogo
    Dado que el archivo Excel contiene en la fila 12 el subproyecto "SUBP_INEXISTENTE"
    Cuando el usuario pulsa "btnProcesarImportacion"
    Entonces el sistema no registra ninguna bolsa del archivo
    Y despliega en la tabla "tblResultadoValidacionBatch" la fila 12 con el error "MSG-MAS-PEP-005": "No existe el subproyecto: SUBP_INEXISTENTE en nuestro catalogo."
    Y el modal permanece abierto permitiendo al usuario revisar las observaciones

  Criterio 3: Rechazo por fecha de programación inválida o vencida
    Dado que el archivo Excel contiene en la fila 24 una fecha anterior a la fecha del día
    Cuando el usuario pulsa "btnProcesarImportacion"
    Entonces el sistema rechaza el lote completo emitiendo "MSG-MAS-PEP-004": "Fecha incorrecta en la fila 24."
    Y no se inserta ningún registro en el sistema

  Criterio 4: Rechazo por combinatoria de bolsa PEP duplicada
    Dado que la fila 5 del archivo contiene una combinación ("PEP1_EXISTENTE", "SUBP_01", "FASE_2026", "ESTACION_01") previamente activa
    Cuando el usuario pulsa "btnProcesarImportacion"
    Entonces el sistema rechaza la importación con el mensaje "MSG-MAS-PEP-009"
    Y la tabla de validación batch señala la fila 5 por colisión de registros

  Criterio 5: Descarga de plantilla oficial estructurada
    Dado que el usuario se encuentra dentro del diálogo modal de importación
    Cuando hace clic en "btnDescargarPlantillaExcel"
    Entonces el sistema descarga el archivo "formato_import_bolsa_pep.xlsx" con las seis columnas oficiales preformateadas
```

---

## 10. Matriz de Trazabilidad Funcional

| Código de Requerimiento | Componente UI | Regla de Negocio | Mensaje del Sistema | Escenario BDD |
|---|---|---|---|---|
| `HU-MAS-051-REQ-01` | `btnDescargarPlantillaExcel` | Catálogo Oficial | N/A | Criterio 5 (Descarga plantilla) |
| `HU-MAS-051-REQ-02` | `fupArchivoExcelBolsaPep` | `RN-GLO-002` | `MSG-MAS-PEP-003` | Criterio 1 (Carga archivo) |
| `HU-MAS-051-REQ-03` | `tblResultadoValidacionBatch` | Catálogos Maestros | `MSG-MAS-PEP-005`..`008` | Criterio 2 (Rechazo catálogo) |
| `HU-MAS-051-REQ-04` | `tblResultadoValidacionBatch` | `RN-MAS-016` | `MSG-MAS-PEP-004` | Criterio 3 (Rechazo fecha) |
| `HU-MAS-051-REQ-05` | `btnProcesarImportacion` | `RN-MAS-010`, `RN-MAS-013` | `MSG-MAS-PEP-009` | Criterio 4 (Duplicidad) |
| `HU-MAS-051-REQ-06` | `mdlImportacionBolsaPep` | Atomicidad Batch | `MSG-MAS-SUC-051` | Criterio 1 (Éxito lote completo) |

