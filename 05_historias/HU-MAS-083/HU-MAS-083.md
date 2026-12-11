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
  backend: "Genesis / Spring Boot 3 (Java 21+ Virtual Threads / Apache POI Streaming)"
status: Validado_Funcional
priority: "High"
estimate_story_points: 12.00
effort_hours:
  frontend: 16.00
  qa: 4.00
  backend: 8.00
  total: 40.00
assigned_to: "Carlos Alvarado"
---

# HU-MAS-083: Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel

## 1. Resumen Ejecutivo y Metadatos de Negocio

La presente Historia de Usuario formaliza la digitalización y modernización del flujo de ingesta masiva por lote para asignaciones de **Línea de Gasto Operativo (OPEX) por Empresa Colaboradora** (módulo legacy `getCargaMasivaLineaOpexProveedor`, acción `/getCargaMasivaLineaOpexProveedor`, permiso DB 342). Mediante una consola interactiva con asistente por pasos (Stepper), área de subida drag-and-drop para archivos `.xlsx`/`.xls`, motor de parsing streaming con Apache POI y grilla de observabilidad con código de colores, el personal de Finanzas (GETEC) puede validar masivamente cientos de combinatorias cuádruplas (`Promotor + Línea Origen + Contrata + Sublínea`), aislar inconsistencias antes de la inserción y confirmar la persistencia atómica en bloque de los registros válidos (`RN-GLO-001`), acelerando la habilitación presupuestal para órdenes de compra (`RN-MAS-022`).

```mermaid
flowchart LR
    subgraph S1 ["1. Descarga e Ingesta"]
        A["Descarga Plantilla Excel<br>GET /carga-masiva/plantilla"] --> B["Carga Archivo .xlsx<br>Control fupArchivoExcel"]
        B --> C["Pre-procesamiento Batch<br>POST /carga-masiva/procesar"]
    end
    subgraph S2 ["2. Análisis y Diagnóstico"]
        C --> D["Motor POI Streaming<br>Valida sintaxis, catálogos y unicidad"]
        D --> E["tblObservacionesCarga<br>Grilla con código de colores"]
    end
    subgraph S3 ["3. Métricas y Revisión"]
        E --> F["pnlResumenPrevalidacion<br>Chips: Total, Válidos, Errores"]
        F --> G{"¿Existen Filas Válidas?"}
        G -- No --> H["Botón Aprobar Deshabilitado"]
        G -- Sí --> I["dlgConfirmarCargaMasiva<br>MSG-MAS-CNF-083"]
    end
    subgraph S4 ["4. Persistencia Atómica"]
        I --> J["POST /carga-masiva/confirmar<br>Inserción Batch @Transactional"]
        J --> K["Toast MSG-MAS-SUC-083<br>Redirección a HU-MAS-080"]
    end
```

---

## 2. Especificación Funcional de Alto Nivel y Alcance

* **Como:** Analista GETEC (Finanzas) / Supervisor de Finanzas.
* **Quiero:** Descargar la plantilla Excel estandarizada, cargar un archivo con múltiples asignaciones de líneas OPEX por contratista, pre-visualizar en una grilla de observabilidad los registros válidos y las inconsistencias detectadas, y confirmar la persistencia atómica en bloque del lote aprobado.
* **Para:** Agilizar masivamente la configuración presupuestal anual y las renegociaciones contractuales de Más Despliegue, garantizando que ninguna asignación inconsistente o duplicada ingrese al sistema operativo.

### Matriz de Controles y Acciones UI (Estándar Canónico)

| Identificador Control | Tipo de Control UI | Obligatorio | Función Operativa y Evento Disparador | Comportamiento Reactivo y Validación (Angular 18+) |
|---|---|:---:|---|---|
| `pnlCargaMasiva` | Panel Contenedor | Sí | Contenedor principal de la interfaz de carga masiva. | Estructurado con asistente por pasos (Stepper). |
| `btnDescargarPlantillaExcel` | Botón de Acción | No | Genera y descarga el archivo plantilla `.xlsx`. Dispara `onClick`. | Descarga binaria al vuelo con las cuatro cabeceras requeridas. |
| `fupArchivoExcel` | Control de Carga | Sí | Zona drag-and-drop y selector de archivos. Dispara `change`/`drop`. | Valida extensiones `.xlsx`/`.xls` y tamaño menor a 10 MB. Alerta `MSG-MAS-PRV-015`. |
| `lblNombreArchivoSeleccionado` | Etiqueta Informativa | No | Muestra nombre y peso del archivo adjunto. | Tipografía destacada con icono de hoja de cálculo. |
| `btnProcesarArchivoExcel` | Botón Acción Principal | Sí | Envía el archivo para análisis y pre-validación. Dispara `onClick`. | Bloqueado si no hay archivo (`MSG-MAS-PRV-014`). Activa spinner batch. |
| `pnlResumenPrevalidacion` | Panel de Métricas | No | Despliega contadores de diagnóstico del lote. | Contadores dinámicos: Total Filas, Válidas (verde), Inconsistentes (rojo). |
| `tblObservacionesCarga` | Grilla de Datos | Sí | Grilla de diagnóstico detallado fila por fila. | Filas con fondos condicionales: verde (apto) o rosado/rojo (inconsistente). |
| `lblEstadoFilaBadge` | Badge en Fila | Sí | Distintivo visual del estado de validación. | `REGISTRO VÁLIDO` (verde) o `ERROR DETECTADO` (rojo). |
| `lblDetalleObservacion` | Etiqueta en Fila | Sí | Muestra el diagnóstico exacto de inconsistencias. | Mensajes normalizados de validación (`MSG-MAS-PRV-016`). |
| `dlgConfirmarCargaMasiva` | Diálogo Confirmación | Sí | Solicita ratificación previa a la persistencia definitiva. | Mensaje `MSG-MAS-CNF-083` con total de filas a insertar. |
| `btnAprobarLoteMasivo` | Botón Acción Definitiva | Sí | Persiste atómicamente el lote de registros válidos. Dispara `onClick`. | Habilitado solo si existen filas válidas analizadas. |
| `btnDescartarLote` | Botón Secundario | No | Cancela el análisis y reinicia la pantalla. Dispara `onClick`. | Limpia archivo cargado, contadores y grilla de observaciones. |
| `spnProcesandoBatch` | Indicador Progreso | No | Visualiza estado de procesamiento batch sincrónico/asincrónico. | Spinner de alta visibilidad durante el análisis y la persistencia. |
| `tstNotificacionMasiva` | Notificación Toast | No | Mensaje flotante de resultado de la operación. | Toast verde de éxito (`MSG-MAS-SUC-083`) o rojo de error. |

---

## 3. Criterios de Aceptación (Gherkin BDD)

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
  Y el botón "btnAprobarLoteMasivo" permite persistir únicamente las filas válidas excluyendo los errores

@HU-MAS-083 @negative @invalid_file_type
Escenario: Bloqueo de archivo con formato no permitido
  Dado que el operador intenta subir un archivo con extensión ".pdf" o ".csv"
  Cuando selecciona el archivo en el control "fupArchivoExcel"
  Entonces el sistema rechaza la carga en cliente de inmediato
  Y despliega la alerta "MSG-MAS-PRV-015"
  Y el botón de procesamiento permanece inhabilitado
```

---

## 4. Arquitectura de Integración y Servicios To-Be

* **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084).
* **Contratos REST:**
  * `GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/plantilla`: Descarga dinámica de la plantilla `.xlsx` con validaciones de datos en celdas.
  * `POST /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/procesar`: Ingesta multipart/form-data, parseo streaming con Apache POI y diagnóstico en memoria/caché.
  * `POST /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/confirmar`: Persistencia batch atómica bajo `@Transactional` de las tuplas convalidadas.
* **Seguridad y Autorización:**
  * Scope: `mas_despliegue:presupuesto:linea_opex_proveedor:import`.
  * Roles RBAC: `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Persistencia y Entidad BD:** Tabla `presupuesto.lineaopex_proveedor` en PostgreSQL Aurora con inserción por lotes y auditoría automática (`usuario_registro`, `fecha_registro`).

---

## 5. Matriz de Trazabilidad y Dependencias

| Código Requerimiento | Descripción | Tipo | Estado | Dependencia |
|---|---|:---:|:---:|---|
| `HU-MAS-080` | Consola de Consulta y Filtrado Multicriterio de Líneas OPEX por Proveedor | Prerrequisito | Formalizada | Brinda acceso a la consola de carga masiva y refleja el lote insertado. |
| `HU-MAS-081` | Registro Unitario Interactivo de Asignación Cuádrupla Promotor-Línea-Proveedor | Hermana | Formalizada | Comparte catálogo de sublíneas y entidad relacional. |
| `HU-MAS-082` | Edición y Suspensión Lógica (Soft Delete) de Asignación Línea OPEX Proveedor | Hermana | Formalizada | Permite la posterior modificación de las asignaciones creadas en lote. |
| `HU-MAS-083` | Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Excel | Actual | **Generated** | Ingesta masiva batch por archivo Excel. |
| `HU-MAS-084` | Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues | Sucesora | Draft | Hub central de navegación presupuestal. |

