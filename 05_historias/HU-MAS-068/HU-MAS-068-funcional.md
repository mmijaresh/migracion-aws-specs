---
id: "HU-MAS-068-funcional"
code: "HU-MAS-068"
title: "Especificación Funcional: Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
flow_reference: "FLUJO-MAS-ADM-PRE-LINEA-FASE"
---

# HU-MAS-068: Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel

> **Documento:** Especificación Funcional de Detalle  
> **Sistema Destino:** Plan Obra 2.1 / HubLean / Más Despliegue  
> **Módulo:** Administrativo / Presupuesto y Finanzas OPEX  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`)  

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal (Como / Quiero / Para)
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Descargar una plantilla estructurada en formato Excel (`.xlsx`), subir un archivo con múltiples asignaciones de presupuesto anualizado indicando la Línea OPEX, el año de la Fase y el Monto Presupuestal, previsualizar en una grilla de análisis la consistencia de los datos fila por fila con indicación visual de filas aptas o rechazadas, y confirmar la persistencia en lote de las filas válidas,
* **Para:** Agilizar la apertura y actualización del techo presupuestario anual de todas las líneas operativas del dominio Más Despliegue al inicio de cada ejercicio contable, mitigando errores de digitación manual y garantizando la integridad de los fondos operativos (`RN-MAS-022`).

### 1.2 Justificación de Negocio
Al inicio de cada ejercicio operativo anual y tras la aprobación del Plan Financiero Anual de Telefónica del Perú, el equipo de Planificación Financiera y GETEC debe registrar los techos presupuestarios correspondientes a decenas de líneas de gasto corriente (OPEX). Realizar este procedimiento de manera unitaria genera una elevada carga operativa y riesgos de errores tipográficos. La importación estructurada por lotes proporciona un mecanismo ágil, asistido y seguro, con previsualización analítica inmediata y diagnóstico comprensible previo al guardado final.

---

## 2. Alcance Operativo y Contexto de Uso

### 2.1 Contexto de Uso Operativo
1. **Punto de Entrada:** El usuario ingresa a la consola principal de *Mantenimiento de Línea OPEX por Fase y Transferencias* (`HU-MAS-065`) y presiona el botón de acción secundaria *Carga Masiva* (`btnAbrirModalCargaMasiva`).
2. **Interacción con el Asistente de Importación:** Se despliega el diálogo modal interactivo `mdlImportacionPresupuestoFase` estructurado en 3 fases secuenciales:
   - **Paso 1: Selección y Carga:** El usuario puede descargar la plantilla oficial (`formato_presupuesto_linea_fase.xlsx`) o arrastrar un archivo ya completado en la zona interactiva de carga.
   - **Paso 2: Análisis y Previsualización:** El sistema procesa el archivo, contrastando cada fila contra los catálogos maestros y evaluando la validez de los montos económicos. Despliega una grilla con el diagnóstico específico de cada registro.
   - **Paso 3: Confirmación y Cierre:** El operador revisa el resumen estadístico (total de filas, registros aptos, registros rechazados e importe global apto) y confirma la importación de las filas aprobadas.
3. **Punto de Salida:** El modal se cierra automáticamente, emite una notificación emergente de confirmación y refresca de forma inmediata la grilla principal de presupuestos anuales.

### 2.2 Delimitación del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance:**
  - Descarga directa de la plantilla homologada `.xlsx` con cabeceras protegidas.
  - Carga mediante mecanismo interactivo de arrastrar y soltar (*drag & drop*) o selección desde explorador local.
  - Validación de extensiones (`.xlsx`), peso máximo permitido (10 MB) y estructura de columnas.
  - Validación cruzada contra el catálogo maestro de Líneas OPEX y Fases activas.
  - Evaluación financiera bloqueante: montos numéricos mayores a cero y no reducción por debajo del consumo acumulado.
  - Grilla de previsualización con indicadores semánticos de estado (`APTO` en verde / `RECHAZADO` en rojo) y detalle de motivo.
  - Confirmación selectiva de registros aptos, omitiendo automáticamente las filas con incidencias.
* 🚫 **Fuera del Alcance:**
  - Asignación manual unitaria o edición individual interactiva de presupuestos (cubierto en `HU-MAS-066`).
  - Transferencias o compensaciones presupuestales entre líneas y fases (cubierto en `HU-MAS-067`).
  - Imputación de líneas de inversión o partidas de gasto capitalizable CAPEX.

---

## 3. Matriz de Componentes de Interfaz y Comportamiento UI

> Todos los identificadores de control se adhieren rigurosamente a la nomenclatura canónica de prefijos (`mdl`, `btn`, `fup`, `tbl`, `bdg`, `lbl`, `spn`, `tst`).

| Identificador Control | Tipo de Control UI | ¿Obligatorio? | Función Operativa y Evento | Comportamiento y Validación Reactiva |
| :--- | :---: | :---: | :--- | :--- |
| `mdlImportacionPresupuestoFase` | Diálogo Modal (MatDialog) | **Sí** | Contenedor interactivo del asistente de importación por lotes. | Despliegue centrado con bloqueo de backdrop. Se inicializa en Paso 1 (Carga). |
| `btnDescargarFormatoFase` | Botón Secundario | **Sí** | Descarga la plantilla oficial en formato Excel (`.xlsx`). Evento `onClick`. | Descarga inmediata del archivo `formato_presupuesto_linea_fase.xlsx` con columnas protegidas y datos demostrativos. |
| `fupPlantillaPresupuestoFase` | File Uploader (Drag & Drop) | **Sí** | Área interactiva para depositar o examinar el archivo local. Eventos `change`, `drop`. | Valida extensión estricta `.xlsx` y tamaño $\le 10$ MB. Muestra tarjeta de archivo cargado con tamaño en KB. |
| `btnProcesarArchivoExcelFase` | Botón Principal | **Sí** | Inicia el análisis y diagnóstico del archivo cargado. Evento `onClick`. | Se habilita únicamente al detectar un archivo válido adjunto. Activa indicador de análisis. |
| `tblPrevisualizacionLoteFase` | Grilla de Datos (MatTable) | **Sí** | Despliega el resultado del análisis fila por fila con diagnósticos. | 6 columnas: Fila, Línea OPEX, Fase, Presupuesto Propuesto (S/), Diagnóstico de Validación y Estado. |
| `lblResumenLoteFase` | Panel Informativo | **Sí** | Muestra el resumen cuantitativo del lote procesado. | Despliega 4 métricas en vivo: Total Registros, Filas Aptas, Filas Rechazadas e Importe Total Apto en Soles. |
| `bdgEstadoFilaFase` | Badge Semántico | **Sí** | Señalizador visual de la aptitud de cada fila procesada. | Badge verde para `APTO` y badge rojo para `RECHAZADO`. |
| `btnConfirmarImportacionFase` | Botón Transaccional | **Sí** | Ejecuta la incorporación definitiva de las filas válidas. Evento `onClick`. | Deshabilitado si el conteo de filas aptas es igual a cero. Solicita confirmación previa. |
| `btnCancelarImportacionFase` | Botón de Descarte | **No** | Cancela el proceso y cierra el modal sin alterar la información. Evento `onClick`. | Cierra el diálogo modal y restablece los valores del asistente a su estado inicial. |
| `spnProcesandoArchivoFase` | Indicador de Carga | **No** | Bloquea la interfaz mientras se procesa el archivo o se confirma el lote. | Overlay con animación giratoria y mensaje de estado. |
| `tstResultadoImportacionFase` | Notificación Toast | **No** | Notifica el resultado del procesamiento en la esquina superior derecha. | Muestra mensajes oficiales de éxito (`MSG-MAS-SUC-068`) o advertencia (`MSG-MAS-LNF-004`). |

---

## 4. Reglas de Negocio Oficiales y Mensajería de Error

### 4.1 Catálogo Oficial de Reglas Aplicables

1. **`RN-MAS-010` — Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX:**
   - La totalidad de las líneas parametrizadas en el archivo deben pertenecer formalmente al catálogo de gasto operativo (**OPEX**). Cualquier registro asociado a líneas de inversión o partidas de capitalización directa será marcado como no apto.
2. **`RN-MAS-022` — Validación Presupuestal OPEX y Consistencia de Montos en Lote:**
   - **Existencia en Catálogo de Líneas:** La denominación de la Línea OPEX debe coincidir exactamente con una línea activa en el catálogo maestro.
   - **Existencia en Catálogo de Fases:** El año de la fase debe encontrarse previamente registrado y habilitado en el sistema.
   - **Monto Numérico Mayor a Cero:** El presupuesto propuesto debe ser un valor numérico estrictamente positivo ($> 0.00$).
   - **Respeto a Consumos Preexistentes:** Si una combinatoria de Línea y Fase ya cuenta con asignación en el sistema y registra ejecución (consumo real o proyecciones comprometidas), el nuevo presupuesto propuesto no podrá ser inferior a dicho importe consumido acumulado.
3. **`RN-GLO-001` — Auditoría Inmutable y Registro de Trazabilidad:**
   - Todas las incorporaciones o actualizaciones masivas persisten el identificador del usuario responsable autenticado, la marca de tiempo oficial del servidor y su estado operativo habilitado.
4. **`RN-GLO-002` — Prerrequisito de Autenticación y Rol Activo:**
   - Requiere sesión de usuario vigente con roles autorizados (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`).

### 4.2 Matriz de Mensajería Oficial (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Comportamiento en Pantalla |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-068` | Éxito | *"Se importaron exitosamente {total} presupuestos de Líneas OPEX por Fase."* | Notificación Toast verde. Cierra el modal y refresca la grilla principal. |
| `MSG-MAS-LNF-004` | Advertencia | *"Error en las filas de la plantilla de carga masiva."* | Banner amarillo en cabecera de la grilla de previsualización. Permite confirmar filas aptas restantes. |
| `MSG-MAS-ERR-068` | Error Bloqueante | *"El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido."* | Toast rojo o mensaje de alerta en zona de carga. Bloquea el avance al paso de confirmación. |
| `MSG-MAS-CNF-068` | Confirmación | *"¿Está seguro de procesar el archivo Excel e importar los {total_aptos} presupuestos válidos?"* | Diálogo emergente de confirmación interactiva previo al guardado definitivo. |

---

## 5. Flujo Operativo y Diagrama de Navegación de Usuario

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura y Descarga de Plantilla"]
        start_node(["🟢 Inicio: Clic en Carga Masiva"]) --> open_modal["📋 Desplegar Modal: mdlImportacionPresupuestoFase"]
        open_modal --> check_template{"❓ ¿Requiere plantilla oficial?"}
        check_template -- "Sí" --> click_download["📥 Clic en btnDescargarFormatoFase: Obtener formato_presupuesto_linea_fase.xlsx"]
        click_download --> select_file["📂 Completar plantilla localmente y seleccionar archivo"]
        check_template -- "No" --> select_file
    end

    subgraph S2 ["2. Carga y Análisis del Archivo"]
        select_file --> drag_drop["📤 Arrastrar o examinar archivo en fupPlantillaPresupuestoFase"]
        drag_drop --> validate_file_format{"❓ ¿Extensión .xlsx y peso <= 10 MB?"}
        validate_file_format -- "No" --> show_err_format["⚠️ Error: Formato no soportado o tamaño excedido"]
        show_err_format --> drag_drop
        validate_file_format -- "Sí" --> click_analyze["👆 Clic en btnProcesarArchivoExcelFase"]
        click_analyze --> analyze_rows["⚙️ Sistema procesa filas, valida catálogos y consistencia de montos"]
    end

    subgraph S3 ["3. Previsualización y Diagnóstico"]
        analyze_rows --> check_has_valid{"❓ ¿Existe al menos una fila con formato apto?"}
        check_has_valid -- "No" --> show_err_empty["🔴 Error MSG-MAS-ERR-068: Archivo sin registros válidos"]
        show_err_empty --> open_modal
        check_has_valid -- "Sí" --> render_grid["📊 Desplegar tblPrevisualizacionLoteFase y lblResumenLoteFase"]
        render_grid --> check_has_errors{"❓ ¿Existen filas observadas?"}
        check_has_errors -- "Sí" --> show_banner_warn["⚠️ Mostrar banner MSG-MAS-LNF-004: Errores detectados en filas"]
        check_has_errors -- "No" --> enable_confirm["✅ Habilitar botón btnConfirmarImportacionFase"]
        show_banner_warn --> enable_confirm
    end

    subgraph S4 ["4. Confirmación o Cancelación"]
        enable_confirm --> user_decision{"❓ ¿Confirmar o Cancelar?"}
        user_decision -- "Cancelar" --> click_cancel["❌ Clic en btnCancelarImportacionFase"]
        click_cancel --> close_modal_cancel["🚪 Cerrar modal sin persistir datos"]
        user_decision -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarImportacionFase"]
        click_confirm --> show_confirm_dialog["❓ Diálogo MSG-MAS-CNF-068: Confirmar importación de registros aptos"]
        show_confirm_dialog -- "Acepta" --> persist_batch["⚙️ Registrar e incorporar presupuestos válidos"]
        show_confirm_dialog -- "Cancela" --> render_grid
        persist_batch --> show_toast_success["🎉 Desplegar MSG-MAS-SUC-068: Importación completada"]
        show_toast_success --> refresh_main_grid["🔄 Actualizar consola principal de presupuestos"]
        refresh_main_grid --> end_node(["🔴 Fin: Proceso Finalizado"])
        close_modal_cancel --> end_node
    end
```

---

## 6. Prototipos de Pantalla y Estados de Interfaz To-Be

### 6.1 Estado Inicial: Asistente en Paso 1 (Carga de Archivo)
* **Encabezado:** Título *"Importación Masiva de Presupuestos OPEX por Fase"*, botón de descarga de plantilla en esquina superior derecha y texto explicativo del procedimiento.
* **Zona de Carga:** Cuadro con borde discontinuo (*drop-zone*), icono representativo de Excel y mensaje *"Arrastre su archivo .xlsx aquí o examine su equipo"*.
* **Botones Inferiores:** Botón *"Procesar Archivo"* deshabilitado por ausencia de documento y botón *"Cancelar"* habilitado.

### 6.2 Estado Intermedio: Grilla de Previsualización y Diagnóstico (Paso 2)
* **Barra de Resumen (`lblResumenLoteFase`):** 4 tarjetas métricas con fondos diferenciados:
  - Total Procesado: `10`
  - Filas Aptas: `8` (Verde)
  - Filas Rechazadas: `2` (Rojo)
  - Monto Total Apto: `S/ 1,450,000.00`
* **Banner de Alerta:** Aviso descriptivo `"Se detectaron 2 filas observadas que serán excluidas de la importación"` (`MSG-MAS-LNF-004`).
* **Tabla de Resultados (`tblPrevisualizacionLoteFase`):** Grilla interactiva con filas coloreadas según diagnóstico y badges semánticos (`APTO` / `RECHAZADO`).
* **Botones Inferiores:** Botón *"Confirmar Importación"* habilitado reflejando el conteo de filas aptas (`"Confirmar 8 Registros"`).

### 6.3 Estado Final: Confirmación y Cierre
* Diálogo de confirmación interactivo (`MSG-MAS-CNF-068`).
* Overlay de carga con mensaje *"Persistiendo presupuestos por lote..."*.
* Retorno a la pantalla principal con notificación Toast verde (`MSG-MAS-SUC-068`) y grilla principal actualizada.

---

## 7. Casos de Uso y Escenarios Operativos Detallados

### 7.1 Caso de Uso CU-01: Apertura Anual Completa sin Errores (Happy Path)
* **Actor:** Analista GETEC.
* **Precondición:** Se aprobó el presupuesto anual y el analista dispone de la plantilla con 15 líneas OPEX para el año 2026.
* **Flujo Principal:**
  1. El analista pulsa *Carga Masiva*.
  2. Arrastra el archivo `presupuestos_2026_final.xlsx`.
  3. Pulsa *Procesar Archivo*.
  4. El sistema valida las 15 filas como `APTO`.
  5. El analista pulsa *Confirmar Importación*.
  6. El sistema guarda las 15 asignaciones, cierra el modal y muestra `MSG-MAS-SUC-068`.

### 7.2 Caso de Uso CU-02: Carga Parcial con Detección de Líneas Inexistentes o Montos Menores al Consumo
* **Actor:** Supervisor Financiero.
* **Escenario:** El archivo contiene 20 registros; 2 de ellos hacen referencia a líneas no existentes y 1 propone un techo de S/ 50,000.00 para una línea que ya registra un consumo acumulado de S/ 85,000.00.
* **Comportamiento del Sistema:**
  1. El sistema procesa el archivo y marca 17 filas como `APTO` y 3 como `RECHAZADO`.
  2. Muestra los diagnósticos: *"Línea OPEX no encontrada en catálogo"* y *"El nuevo monto no puede ser inferior al monto comprometido (S/ 85,000.00)"*.
  3. Despliega el aviso `MSG-MAS-LNF-004`.
  4. Habilita el botón *Confirmar Importación* únicamente para las 17 filas válidas.
  5. Al confirmar, solo se incorporan las 17 filas aptas, dejando registro inmutable de auditoría.

---

## 8. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-MAS-068 @smoke @happy_path
Escenario: Carga e importación masiva exitosa de presupuestos OPEX por Fase
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y scope "mas_despliegue:presupuesto:linea_fase:import" está autenticado
  Y dispone de un archivo Excel con 10 asignaciones presupuestales válidas
  Cuando carga el archivo en "fupPlantillaPresupuestoFase" y presiona "btnProcesarArchivoExcelFase"
  Entonces el sistema procesa el lote y muestra las 10 filas en "tblPrevisualizacionLoteFase" con badge "APTO"
  Y al presionar "btnConfirmarImportacionFase"
  Entonces el backend persiste 10 registros presupuestales con estado ACTIVO
  Y cierra el modal de importación
  Y despliega la confirmación oficial "MSG-MAS-SUC-068"
  Y actualiza la grilla principal con los nuevos techos presupuestales

@HU-MAS-068 @negative @validation
Escenario: Detección y rechazo de filas con líneas inexistentes o montos inferiores al consumo
  Dado que el archivo Excel contiene 7 filas válidas, 2 con nombres de línea inexistentes y 1 con presupuesto menor a lo consumido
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
  Y no se realiza ninguna modificación en los presupuestos registrados
```

---

## 9. Dependencias Funcionales y Trazabilidad de Procesos

* **Historias Antecesoras / Prerrequisitos:**
  - `HU-MAS-065`: Consola de Consulta y Monitoreo de Presupuestos OPEX por Fase Anual (pantalla base contenedora).
* **Historias Sucesoras / Complementarias:**
  - `HU-MAS-061`: Mantenimiento y Configuración de Enlaces Subproyecto - Línea OPEX.
  - `HU-MAS-067`: Transferencia y Rebalanceo Presupuestal entre Líneas y Fases OPEX.
* **Trazabilidad Macro:** Épica `HL-134` (Mantenimiento de Presupuestos OPEX) en `02_contexto/matrices/matriz_mas_despliegue.csv`.

---

## 10. Métricas de Éxito y Quality Gates Funcionales

1. **Eficiencia Operativa:** Reducción del tiempo de registro del presupuesto anual de 4 horas a menos de 5 minutos mediante procesamiento en lote.
2. **Cero Discrepancias Presupuestales:** Imposibilidad de cargar líneas inexistentes o presupuestos inferiores a los fondos ya comprometidos.
3. **Usabilidad y Claridad:** Diagnóstico explícito y comprensible para el 100% de las filas observadas antes de persistir los cambios.
4. **Accesibilidad UI:** Cumplimiento con las pautas WCAG 2.1 AA en contrastes de badges, foco navegable por teclado y soporte de lectores de pantalla.

