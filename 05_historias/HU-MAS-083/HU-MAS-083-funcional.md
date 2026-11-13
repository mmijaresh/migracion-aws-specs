# Especificación Funcional: HU-MAS-083

## Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel

---

## 1. Identificación y Metadatos de Negocio

* **Código de Historia:** `HU-MAS-083`
* **Título:** Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel
* **Sistema:** HubLean / GESOSIS (+Despliegue)
* **Módulo:** Administrativo / Presupuesto y Finanzas OPEX
* **Bounded Context:** Presupuesto
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** `FLUJO-MAS-ADM-PRE-PROV` (`02_contexto/flujos/mas_despliegue/administrativo/presupuesto.md`)
* **Estado del Entregable:** Generado (`Generated`)
* **Prioridad de Negocio:** Alta
* **Estimación:** 12.00 Story Points (40.00 horas totales)
* **Responsable:** Carlos Alvarado

---

## 2. Alcance, Contexto Operativo y Actores

### 2.1 Contexto de Negocio
Durante el cierre y apertura de periodos fiscales anuales o ante renovaciones masivas de contratos marco de obras y mantenimiento para el despliegue de infraestructura, la Gerencia Técnica (GETEC) y el área de Finanzas deben configurar cientos de vinculaciones entre Promotores de inversión, Líneas de Gasto Operativo (OPEX), Empresas Colaboradoras (contratas) y sub-líneas autorizadas. 

Realizar esta labor de forma individual mediante registros unitarios resultaría ineficiente y susceptible a errores manuales de digitación. Por ello, la plataforma dispone de un módulo de **importación y procesamiento masivo por archivo de hoja de cálculo**, que permite:
1. Proveer al usuario una plantilla estandarizada con formato oficial.
2. Analizar el archivo cargado antes de cualquier persistencia definitiva, verificando que cada fila cumpla las reglas de negocio, consistencia de catálogos y unicidad cuádrupla.
3. Desplegar una consola de observabilidad diagnóstica que aísle visualmente los registros aptos de las filas que presenten inconsistencias.
4. Persistir atómicamente el lote de registros aprobados, garantizando la trazabilidad inmutable de auditoría (`RN-GLO-001`) y habilitando de inmediato el consumo de gasto en órdenes de compra downstream (`RN-MAS-022`).

### 2.2 Actores y Roles Involucrados
* **Analista GETEC (Finanzas):** Descarga el formato, recopila los acuerdos contractuales en la hoja de cálculo, realiza la carga masiva y analiza las observaciones del sistema.
* **Supervisor de Finanzas:** Audita los volúmenes de asignación cargados, revisa las excepciones detectadas y ratifica la aprobación de lotes extensos.
* **Administrador del Sistema:** Brinda soporte operativo ante discrepancias de catálogos y supervisa el correcto rendimiento del procesamiento por lotes.

### 2.3 Límites de Alcance
* **Dentro del Alcance:**
  * Generación y descarga bajo demanda de la plantilla estructurada oficial en formato de hoja de cálculo (`.xlsx`).
  * Zona interactiva de subida de archivos con validación inmediata de extensión (`.xlsx`, `.xls`) y tamaño máximo permitido (10 MB).
  * Motor de análisis que evalúa sintaxis, completitud de campos, existencia de promotores, líneas y contratas, y unicidad de la tupla cuádrupla.
  * Grilla de diagnóstico fila por fila con distinción de registros válidos y detalle textual de errores.
  * Panel de métricas con contadores analíticos (total de filas, filas conformes, errores encontrados).
  * Diálogo de confirmación previa con resumen cuantitativo antes de la persistencia en el sistema.
  * Persistencia atómica en bloque de los registros aprobados con registro de auditoría de usuario y marca de tiempo.
* **Fuera del Alcance:**
  * Edición o suspensión unitaria de registros ya existentes (atendido en `HU-MAS-082`).
  * Carga masiva de partidas de inversión de capital (CAPEX) correspondientes a proyectos, PEPs o grafos.
  * Alta automática de empresas colaboradoras no registradas previamente en el catálogo corporativo.

---

## 3. Flujo de Navegación e Interacción Paso a Paso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Operador accede a Consola de Carga Masiva"]) --> DescargaOpcional{"¿Requiere plantilla oficial?"}
    
    DescargaOpcional -- "Sí" --> ClickDescargar["Operador presiona 'Descargar Plantilla Excel'"]
    ClickDescargar --> GenerarPlantilla["Sistema genera y entrega archivo .xlsx con cabeceras oficiales"]
    GenerarPlantilla --> SeleccionarArchivo
    
    DescargaOpcional -- "No" --> SeleccionarArchivo["Operador arrastra o selecciona archivo Excel en fupArchivoExcel"]
    
    SeleccionarArchivo --> ValidaFormatoCliente{"¿Archivo válido?<br>(.xlsx / .xls, ≤ 10 MB)"}
    ValidaFormatoCliente -- "No" --> AlertaFormato["Alerta inmediata MSG-MAS-PRV-015 y rechazo de archivo"]
    AlertaFormato --> SeleccionarArchivo
    
    ValidaFormatoCliente -- "Sí" --> MuestraNombre["Exhibe nombre y peso de archivo; habilita 'Procesar'"]
    MuestraNombre --> ClickProcesar["Operador presiona 'btnProcesarArchivoExcel'"]
    
    ClickProcesar --> AnalisisBatch["Backend analiza sintaxis, catálogos y colisión de unicidad"]
    AnalisisBatch --> RenderObservaciones["Despliega tblObservacionesCarga y actualiza pnlResumenPrevalidacion"]
    
    RenderObservaciones --> EvaluaResultados{"¿Existen filas válidas para persistir?"}
    EvaluaResultados -- "0 Filas Válidas" --> BloqueoAprobacion["Botón de aprobación permanece inhabilitado"]
    BloqueoAprobacion --> DescartarOReiniciar["Operador descarta lote o carga nuevo archivo corregido"]
    
    EvaluaResultados -- "≥ 1 Fila Válida" --> HabilitarAprobacion["Habilita botón 'btnAprobarLoteMasivo'"]
    HabilitarAprobacion --> ClickAprobar["Operador pulsa 'btnAprobarLoteMasivo'"]
    
    ClickAprobar --> AbrirModalConfirmacion["Despliega dlgConfirmarCargaMasiva con resumen cuantitativo"]
    AbrirModalConfirmacion --> DecisionOperador{"¿Confirma la persistencia masiva?"}
    
    DecisionOperador -- "Cancelar" --> RenderObservaciones
    DecisionOperador -- "Confirmar" --> PersistenciaLote["Ejecuta inserción en bloque con auditoría inmutable"]
    
    PersistenciaLote --> Exito["Notificación MSG-MAS-SUC-083 y confirmación definitiva"]
    Exito --> RedireccionGrilla["Redirección a consola de consulta HU-MAS-080 con datos actualizados"]
    RedireccionGrilla --> Fin(["🔴 Fin del Proceso"])
```

### 3.1 Descripción de Etapas del Proceso
1. **Acceso y Preparación:** El operador ingresa al módulo de carga masiva desde la consola de consulta (`HU-MAS-080`). Si no cuenta con el formato oficial, descarga la plantilla limpia generada por el sistema.
2. **Selección y Validación Primaria:** El usuario adjunta su archivo mediante la zona de carga. La interfaz valida en cliente la extensión (`.xlsx` o `.xls`) y que el peso no sobrepase los 10 megabytes.
3. **Análisis y Pre-validación:** Al presionar "Procesar Archivo", el sistema ejecuta un barrido completo del contenido, validando fila a fila:
   * Completitud de las cuatro columnas obligatorias.
   * Correspondencia del Promotor con el catálogo institucional activo.
   * Correspondencia de la Línea OPEX Origen con las partidas vigentes.
   * Existencia y estado activo de la Empresa Colaboradora (`RN-MAS-022`).
   * Validación de que la sub-línea no colisione con una asignación activa existente.
4. **Inspección Diagnóstica:** La pantalla despliega los contadores de control y la grilla de diagnóstico:
   * Las filas sin observaciones se señalan como aptas para persistencia.
   * Las filas con inconsistencias se destacan con detalle textual explicativo (ej. proveedor no homologado, combinatoria ya existente, campos vacíos).
5. **Confirmación y Persistencia:** El operador revisa el balance general y presiona "Aprobar Lote Masivo". Un diálogo confirmatorio resume la cantidad exacta de registros a insertar. Al aceptar, el sistema inserta las asignaciones de forma atómica bajo el estado `ACTIVO`, registra la auditoría inmutable de usuario y marca de tiempo (`RN-GLO-001`), emite el mensaje de éxito y redirecciona a la bandeja principal.

---

## 4. Matriz de Componentes UI y Controles Funcionales

Todos los identificadores de controles se apegan a la convención canónica de interfaces (`pnl`, `btn`, `fup`, `lbl`, `tbl`, `dlg`, `spn`, `tst`).

| Identificador Control | Tipo de Elemento | Obligatorio | Estado Inicial | Comportamiento y Validación Funcional |
|---|---|:---:|:---:|---|
| `pnlCargaMasiva` | Panel Contenedor | Sí | Visible | Contenedor principal estructurado en secciones: Carga de Archivo, Métricas de Diagnóstico y Grilla de Observaciones. |
| `btnDescargarPlantillaExcel` | Botón de Acción | No | Habilitado | Desencadena la generación y descarga inmediata de la plantilla estandarizada oficial (`.xlsx`) con cabeceras bloqueadas. |
| `fupArchivoExcel` | Control de Archivos | Sí | Habilitado | Zona drag-and-drop y explorador de archivos. Acepta solo `.xlsx` y `.xls` hasta 10 MB. Emite `MSG-MAS-PRV-015` ante archivos no conformes. |
| `lblNombreArchivoSeleccionado` | Etiqueta de Texto | No | Oculto | Exhibe el nombre del archivo seleccionado y su tamaño formateado tras superar la validación preliminar. |
| `btnProcesarArchivoExcel` | Botón de Acción | Sí | Deshabilitado | Se activa una vez cargado un archivo válido. Dispara el análisis y diagnóstico exhaustivo. Emite `MSG-MAS-PRV-014` si se invoca en vacío. |
| `pnlResumenPrevalidacion` | Panel de Métricas | No | Oculto | Presenta tarjetas resumen con contadores: Total de Filas, Registros Válidos (verde) e Inconsistencias (rojo). |
| `lblTotalFilas` | Etiqueta Numérica | No | Oculto | Muestra el recuento total de tuplas analizadas en la hoja de cálculo. |
| `lblFilasValidas` | Etiqueta Numérica | No | Oculto | Muestra la cantidad de registros conformes listos para incorporación al sistema. |
| `lblFilasInconsistentes` | Etiqueta Numérica | No | Oculto | Muestra el volumen de filas que contienen errores de negocio o formato. |
| `tblObservacionesCarga` | Grilla de Datos | Sí | Oculta | Tabla diagnóstica paginada que expone el resultado fila por fila del archivo. Aplica distintivos de color según el estado de la fila. |
| `lblEstadoFilaBadge` | Distintivo en Fila | Sí | Dinámico | Etiqueta visual contextual: `REGISTRO VÁLIDO` (verde) o `ERROR DETECTADO` (rojo). |
| `lblDetalleObservacion` | Etiqueta en Fila | Sí | Dinámico | Texto explicativo de la inconsistencia detectada (ej. combinatoria existente, proveedor no válido). |
| `dlgConfirmarCargaMasiva` | Diálogo de Confirmación | Sí | Oculto | Ventana modal emergente que solicita confirmación explícita indicando el número exacto de filas a persistir (`MSG-MAS-CNF-083`). |
| `btnAprobarLoteMasivo` | Botón Acción Definitiva | Sí | Deshabilitado | Se habilita únicamente si el diagnóstico arroja al menos un registro válido. Desencadena la apertura de confirmación. |
| `btnDescartarLote` | Botón Secundario | No | Habilitado | Cancela la operación, limpia los resultados de la grilla y reinicia el control de archivo. |
| `spnProcesandoBatch` | Indicador de Progreso | No | Oculto | Spinner de carga durante el análisis preliminar y durante la persistencia en lote. |
| `tstNotificacionMasiva` | Notificación Flotante | No | Oculto | Alerta temporal de éxito o advertencia en la esquina superior de la pantalla. |

---

## 5. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica y Validación Funcional | Impacto Operativo |
|---|---|---|---|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La carga masiva procesa con exclusividad asignaciones de gasto operativo (OPEX). Cualquier mención o estructura de cuentas de capital de inversión es rechazada. | Evita inconsistencias de imputación entre cuentas de gasto corriente y capital. |
| `RN-MAS-022` | Validación de Disponibilidad Presupuestal y Vigencia de Contrato Marco | Las empresas colaboradoras incluidas en el archivo deben encontrarse registradas y activas en el catálogo corporativo. Filas con contratas no homologadas se marcan con error. | Garantiza que solo proveedores formalmente autorizados puedan ser habilitados para órdenes de compra. |
| `RN-GLO-001` | Auditoría Inmutable y Trazabilidad Transaccional | La persistencia del lote registra en bloque cada asignación con el identificador del usuario autenticado y la marca de tiempo oficial del servidor. | Cumplimiento normativo y trazabilidad completa ante auditorías de presupuesto. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | La ejecución de la carga masiva exige poseer sesión activa y el privilegio funcional específico de importación masiva OPEX. | Seguridad y control de acceso restringido a roles financieros autorizados. |

---

## 6. Catálogo de Mensajes del Sistema (SSOT)

| Código Mensaje | Tipo | Texto Oficial del Mensaje | Desencadenante / Acción Requerida |
|---|:---:|---|---|
| `MSG-MAS-SUC-083` | Éxito | `"Carga masiva de Líneas OPEX por Proveedor procesada exitosamente."` | Desplegado tras la persistencia atómica definitiva del lote de asignaciones válidas. |
| `MSG-MAS-CNF-083` | Confirmación | `"¿Está seguro de persistir las {totalFilas} asignaciones válidas procesadas desde el archivo Excel?"` | Diálogo confirmatorio previo a la inserción en bloque. |
| `MSG-MAS-PRV-001` | Error / Sesión | `"Su sesión ha expirado, ingrese nuevamente."` | Caducidad de credenciales de seguridad antes o durante la interacción. |
| `MSG-MAS-PRV-003` | Error / Seguridad | `"Acceso denegado: no cuenta con privilegios para la Carga Masiva de Línea OPEX Proveedor."` | Intento de acceso sin contar con el rol financiero requerido. |
| `MSG-MAS-PRV-014` | Validación / UI | `"Debe seleccionar un archivo para procesar data!!"` | Pulsar el botón de procesamiento sin haber adjuntado un archivo en el control. |
| `MSG-MAS-PRV-015` | Validación / Formato | `"Sólo puede subir archivos de tipo excel (.xls , .xlsx)!!"` | Selección de archivos con extensiones no autorizadas (ej. PDF, CSV, TXT). |
| `MSG-MAS-PRV-016` | Advertencia / Negocio | `"Se encontraron inconsistencias en el archivo. Verifique la grilla de observaciones."` | Alerta informativa cuando el análisis detecta una o más filas no conformes en la hoja. |
| `MSG-MAS-PRV-017` | Éxito Alterno | `"CARGA MASIVA DE LINEA OPEX PROVEEDOR, EXITOSO."` | Mensaje legacy informativo homologado para retrocompatibilidad. |

---

## 7. Casos de Uso y Escenarios de Prueba Gherkin (BDD Exhaustivos)

```gherkin
@HU-MAS-083 @smoke @happy_path @download
Escenario: Descarga exitosa de plantilla oficial Excel para carga masiva
  Dado que el operador con rol "ROLE_ANALISTA_GETEC" y privilegio de importación masiva está autenticado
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
  Entonces el sistema persiste atómicamente las 15 asignaciones bajo estado activo
  Y registra la auditoría inmutable de cada fila según "RN-GLO-001"
  Y muestra la notificación de éxito "MSG-MAS-SUC-083"

@HU-MAS-083 @negative @inconsistencies
Escenario: Detección y diagnóstico de filas con inconsistencias en el archivo Excel
  Dado que el archivo cargado contiene una fila con un proveedor inexistente y otra fila con una combinatoria ya existente
  Cuando el analista pulsa el botón "btnProcesarArchivoExcel"
  Entonces el sistema analiza el archivo y puebla la grilla de observaciones
  Y resalta las dos filas inconsistentes con fondo rosado y distintivo "ERROR DETECTADO"
  Y despliega los mensajes "EL PROVEEDOR INGRESADO NO ES VÁLIDO." y "LA COMBINATORIA INGRESADA YA EXISTE."
  Y el contador "lblFilasInconsistentes" refleja "2 errores detectados"
  Y el botón "btnAprobarLoteMasivo" permite persistir únicamente las filas válidas excluyendo los errores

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
  Dado que un usuario autenticado carece del privilegio de importación masiva
  Cuando intenta acceder a la consola de carga masiva
  Entonces el sistema deniega el acceso y muestra el mensaje "MSG-MAS-PRV-003"
```

---

## 8. Interacciones con Otros Módulos y Dependencias

* **Módulo Precedente:** `HU-MAS-080` (Consola de Consulta y Filtrado Multicriterio). Es la consola matriz desde la cual se invoca la importación masiva y que recibe el lote insertado para su posterior visualización.
* **Módulos Hermanos:**
  * `HU-MAS-081` (Alta Unitaria): Comparte las mismas reglas de validación cuádrupla de negocio.
  * `HU-MAS-082` (Edición y Soft Delete): Permite la edición o suspensión individual de las asignaciones creadas en lote.
* **Módulos Downstream Impactados:**
  * Bandeja de Emisión de Órdenes de Compra OPEX: Las asignaciones importadas en estado activo quedan habilitadas de inmediato para la asignación y consumo presupuestal en proyectos de despliegue (`RN-MAS-022`).

---

## 9. Validaciones de Datos y Tratamiento de Errores

| Escenario de Error | Condición Disparadora | Comportamiento del Sistema | Mensaje Mostrado |
|---|---|---|---|
| Formato de archivo inválido | El archivo seleccionado posee una extensión distinta a `.xlsx` o `.xls`. | Bloqueo en cliente; no se envía petición al servidor. | `MSG-MAS-PRV-015` |
| Archivo no seleccionado | Intento de pulsar "Procesar Archivo" sin adjuntar documento. | Bloqueo en cliente con alerta visual. | `MSG-MAS-PRV-014` |
| Exceso de tamaño | Archivo adjunto supera el límite de 10 megabytes. | Bloqueo preliminar informando sobre el límite máximo de peso permitido. | Alerta visual de validación |
| Cabeceras no coincidentes | La hoja de cálculo no contiene las 4 columnas canónicas requeridas. | Rechazo total del archivo con diagnóstico informativo sobre la discrepancia de formato. | `MSG-MAS-PRV-016` |
| Datos en conflicto o nulos | Filas con celdas requeridas en blanco, proveedores inactivos o duplicidades. | Identificación precisa en grilla diagnóstica con badge de error y mensaje explicativo. | Diagnóstico detallado por fila |
| Sesión expirada | Pérdida de validez de las credenciales durante el proceso. | Bloqueo y redirección a login corporativo. | `MSG-MAS-PRV-001` |

---

## 10. Glosario de Términos de Negocio

* **Carga Masiva (Batch Ingestion):** Procedimiento de incorporación concurrente de múltiples registros de negocio mediante un único archivo estructurado.
* **Grilla de Observaciones:** Consola diagnóstica de observabilidad que presenta el resultado preliminar de la validación antes de confirmar la persistencia.
* **Plantilla Estandarizada:** Documento base en formato de hoja de cálculo con columnas predefinidas y bloqueadas para garantizar la uniformidad en la captura de datos.
* **Tupla Cuádrupla Contractual:** Combinación irrepetible compuesta por: Promotor + Línea OPEX Origen + Contrata + Sub-línea de gasto.
* **Persistencia Atómica en Bloque:** Compromiso transaccional donde el conjunto de registros aprobados se guarda íntegramente bajo consistencia total en el sistema.

