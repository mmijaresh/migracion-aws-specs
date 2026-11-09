---
id: "HU-FIJ-252"
title: "Especificación Funcional: Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
status: Generated
priority: High
last_updated: "2026-11-09"
---

# Especificación Funcional: HU-FIJ-252 — Consulta y Filtrado Exclusivo de Obras Pre-Liquidadas en Planta Interna

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) debidamente acreditado con Permiso DB ID 99 (`DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_GESTOR`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `CALIDAD_JEFE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de validación de Planta Interna (`/bandejaValidacion`), acotar la cartera de proyectos mediante los filtros superiores de Itemplan y selectores de cabecera (`cboProyecto`, `cboSubproyecto`, `cboZonal`, `cboMesPrevisto`), y visualizar una grilla paginada de 13 columnas operativas con paginación configurable de 15 registros por vista y columna ACCIÓN en cuadrícula 2x2, aplicando de forma estricta y excluyente el filtrado de obras en estado "Pre Liquidado" (ocultando automáticamente cualquier obra terminada).
* **Para:** Disponer de una cola de trabajo ágil, libre de ruidos visuales y enfocada en expedientes pendientes de auditoría técnica y económica, evitando dobles validaciones de obras concluidas y acelerando la resolución de dictámenes conforme al Hito 9.7 del ciclo de vida de Planta Interna.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el macro-proceso de despliegue y mantenimiento de Planta Interna (PIN), cuando las empresas colaboradoras (EECC) concluyen la instalación física y pruebas reflectométricas en salas técnicas, proceden con el registro de la preliquidación en campo (Hito 9.6). En este instante, el expediente adquiere el estado operativo `Pre Liquidado` y queda transferido a la tutela de Telefónica / Integratel para su fiscalización y dictamen final (Hito 9.7).

En la arquitectura legacy de Plan Obra, la bandeja de validación presentaba una deficiencia crítica de calidad de datos: listaba conjuntamente las obras pendientes de validar (`Pre Liquidado`) con obras que ya habían sido aprobadas (`Terminado`). Esta mezcla saturaba la vista del gestor, generaba riesgos de doble validación y ralentizaba el seguimiento de expedientes prioritarios.

La presente especificación establece la solución To-Be, donde la bandeja opera como una cola de fiscalización limpia y exclusiva para expedientes `Pre Liquidado`, complementada con selectores de cabecera relacionales, herramientas utilitarias de exportación y una grilla interactiva de 13 columnas operativas.

### 2.1 Matriz de Componentes de Interfaz (Estándar Java/.NET)

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|:---:|---|---|
| `txtItemplan` | Cuadro de Texto | No | Filtrado directo por código unívoco de Itemplan. Dispara `onInput` / `onBlur`. | Permite búsqueda exacta de 10 caracteres alfanuméricos. Limpia espacios en blanco. |
| `cboProyecto` | Selector Desplegable | No | Filtra por macro-proyecto de inversión. Dispara `onChange`. | Carga catálogo de proyectos activos de Planta Interna. Habilita filtrado en cascada. |
| `cboSubproyecto` | Selector Desplegable | No | Filtra por subproyecto técnico de PIN. Dispara `onChange`. | Carga subproyectos asociados al proyecto seleccionado o catálogo general. |
| `cboZonal` | Selector Desplegable | No | Filtra por demarcación zonal operativa. Dispara `onChange`. | Carga zonales activas (ej: LIMA, NORTE, SUR). Permite seleccionar zonal o "Todos". |
| `cboMesPrevisto` | Selector Desplegable | No | Filtra por mes calendario programado para la ejecución. Dispara `onChange`. | Despliega los 12 meses cronológicos (Enero a Diciembre) o la opción "Todos". |
| `btnFiltrar` | Botón de Acción Primaria | Sí | Ejecuta la consulta de búsqueda en la grilla. Dispara `onClick`. | Activa spinner `spnCargaValidacion` y consulta expedientes Pre-Liquidados coincidentes. |
| `txtBuscadorRapido` | Cuadro de Texto | No | Filtrado reactivo en tiempo real sobre la grilla. Dispara `onInput` con debounce de 300 ms. | Placeholder "Buscar registros...". Búsqueda rápida en memoria sobre las 13 columnas. |
| `cboPaginacion` | Selector Desplegable | Sí | Selector de registros por vista. Dispara `onChange`. | Por defecto en "15 Registros". Opciones configurables: 15, 30, 45, Todo. |
| `btnPantallaCompleta` | Botón de Acción | No | Maximiza el área de la grilla a pantalla completa. Dispara `onClick`. | Alterna la visualización maximizada para auditorías extensas de expedientes. |
| `btnImprimir` | Botón de Acción | No | Genera la vista de impresión de la grilla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador optimizado para reporte tabular. |
| `btnExportarExcel` | Botón de Acción | No | Exporta la relación a archivo de hoja de cálculo `.xlsx`. Dispara `onClick`. | Descarga documento Excel preservando formato de fechas y datos de las 13 columnas. |
| `btnExportarCsv` | Botón de Acción | No | Exporta los datos a formato de texto plano `.csv`. Dispara `onClick`. | Descarga archivo UTF-8 delimitado por comas sin truncamiento de información. |
| `tblValidacionPin` | Grilla DataTable | Sí | Grilla principal de 13 columnas operativas. Soporta ordenamiento y selección. | Despliega las 13 columnas oficiales de la bandeja de validación PIN. |
| `lnkItemplanDetalle` | Enlace / Botón | Sí | Código de Itemplan en enlace de texto rojo. Dispara `onClick`. | Navega a la vista integral de detalle de obra (`/detalleIP?item=...`) conservando contexto. |
| `bdgEstadoPreLiquidado` | Insignia / Badge | Sí | Visualización del estado operativo en la grilla. | Muestra de forma exclusiva la insignia "Pre Liquidado". Oculta obras en "Terminado". |
| `spnCargaValidacion` | Spinner de Progreso | No | Indicador visual de carga asíncrona. | Se activa mientras el backend resuelve la consulta de preliquidados. |

### 2.2 Estructura de la Grilla Principal (13 Columnas Operativas)

1. **ACCIÓN:** Componente interactivo estructurado en cuadrícula 2x2 de íconos:
   - Fila Superior: Botón rojo `btnVerPartidas` (Ícono `$`) para auditoría de partidas en modal de solo lectura, y Botón gris `btnVerEvidencias` (Ícono Carpeta) para consulta y descarga de sustentos técnicos.
   - Fila Inferior: Botón verde `btnAprobar` (Ícono Check) para confirmación de aprobación y pase a `Terminado`, y Botón rojo/gris `btnRechazar` (Ícono Tacho) para advertencia de rechazo y reversión a `En Obra`.
2. **ITEMPLAN:** Código identificador unívoco de la obra (10 caracteres) renderizado como enlace interactivo en texto rojo (`lnkItemplanDetalle`).
3. **SUBPROYECTO:** Denominación técnica de la línea de inversión o subproyecto de Planta Interna.
4. **INDICADOR:** Identificador del nodo, local o estación donde se ejecutaron los trabajos.
5. **ESTADO:** Insignia descriptiva `bdgEstadoPreLiquidado` que en arquitectura To-Be expone exclusivamente `Pre Liquidado`.
6. **CENTRAL:** Denominación de la central telefónica o sala de transmisión intervenida.
7. **F. PRELIQUIDACIÓN:** Fecha formal en que la contratista completó la preliquidación de obra (`YYYY-MM-DD`).
8. **F. VALIDACIÓN:** Fecha efectiva en que el Gestor TDP evalúa y dictamina el expediente (`YYYY-MM-DD`).
9. **F. FIN PREV:** Fecha programada límite de ejecución técnica (`YYYY-MM-DD`).
10. **COMPROMISO:** Fecha contractual acordada para el cumplimiento de hitos (`YYYY-MM-DD`).
11. **F. INICIO PREV:** Fecha programada de inicio de actividades en sitio (`YYYY-MM-DD`).
12. **EMPRESA COLABORADORA:** Razón social de la contratista (EECC) responsable de los trabajos de campo.
13. **JEFATURA:** Jefatura técnica organizacional de Telefónica / Integratel responsable de la demarcación.

---

## 3. Reglas de Negocio Oficiales y Mensajería (SSOT)

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Roles - SoD):** El acceso a la Bandeja de Validación PIN está reservado estrictamente a perfiles técnicos de Integratel/TDP con Permiso DB ID 99 (`Bandeja Validación PIN`). Las empresas colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127] y `DESPLIEGUE_REDES_CONTRATAS` [ID 107]) tienen expresamente prohibido el acceso bajo el principio de Segregación de Funciones (SoD), dado que la parte que ejecuta y preliquida en campo no puede auditar ni dictaminar sus propias liquidaciones. Si un usuario no autorizado intenta ingresar, el sistema bloquea el acceso con `MSG-FIJ-754` o `MSG-FIJ-692`. Si la sesión caduca, emite `MSG-FIJ-691`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta a la bandeja, aplicación de filtros de búsqueda y descarga de reportes registra la estampa de auditoría pasiva (identificador de usuario, rol, dirección IP y fecha/hora) sin modificar el estado ni los datos de los expedientes.
* **`RN-FIJ-001` (Filtrado Exclusivo de Obras Pre-Liquidadas - Regla To-Be):** En la arquitectura To-Be, la bandeja procesa y despliega **exclusivamente expedientes en estado `Pre Liquidado`**. Cualquier obra que se encuentre en estado `Terminado` o en cualquier otro estado previo queda automáticamente excluida y oculta de la grilla. Si los criterios de búsqueda no arrojan registros en estado `Pre Liquidado`, el sistema emite el mensaje informativo `MSG-FIJ-751`.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las obras de Planta Interna se circunscriben a infraestructura física interna dentro de centrales y nodos de transmisión, por lo que no requieren tramitaciones de vía pública ni permisos municipales. Una vez validada la preliquidación, la obra avanza directamente hacia el circuito de cierre técnico y órdenes de compra.

### 3.2 Mensajería Oficial del Sistema

* `MSG-FIJ-751`: *"No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."* (Búsqueda sin registros coincidentes en estado Pre-Liquidado).
* `MSG-FIJ-754`: *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* (Intento de acceso por personal de contrata o usuarios sin Permiso DB ID 99).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Caducidad del token de sesión JWT).
* `MSG-FIJ-692`: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* (Falta de privilegios de lectura para el módulo).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor TDP accede a /bandejaValidacion"]) --> EvalAuth{"¿Usuario cuenta con Permiso DB ID 99 y scope fija:validacion_pin:read?"}

    EvalAuth -->|"No / Perfil EECC (SoD)"| DenyAccess["🚫 Bloquear acceso bajo RN-GLO-001: Emitir alerta MSG-FIJ-754 y registrar evento de seguridad"]
    DenyAccess --> EndDenied(["🔴 Fin: Acceso denegado"])

    EvalAuth -->|"Sí / Perfil TDP Autorizado"| LoadView["Inicializar Bandeja de Validación PIN: Cargar catálogos de filtros y poblar selectores cboProyecto, cboSubproyecto, cboZonal, cboMesPrevisto"]
    LoadView --> UserFilters["Gestor ingresa filtros opcionales (Itemplan, Proyecto, Subproyecto, Zonal, Mes) y pulsa btnFiltrar"]

    UserFilters --> ExecQuery["Ejecutar consulta backend aplicando estrictamente idEstadoPlan = 5 (Pre-Liquidado)"]
    ExecQuery --> EvalResults{"¿Se obtuvieron registros coincidentes?"}

    EvalResults -->|"No"| ShowEmpty["Ocultar filas de grilla y desplegar mensaje informativo MSG-FIJ-751"]
    ShowEmpty --> StandbyFilters["Gestor modifica filtros y vuelve a consultar"]
    StandbyFilters --> UserFilters

    EvalResults -->|"Sí"| RenderGrid["Renderizar tabla tblValidacionPin de 13 columnas: Paginación por defecto de 15 registros por vista y estado exclusivamente Pre Liquidado"]
    RenderGrid --> RenderActions["Desplegar columna ACCIÓN en cuadrícula 2x2 de íconos: Fila 1 (Ver Partidas '$' y Evidencias 'Carpeta') y Fila 2 (Aprobar 'Check' y Rechazar 'Tacho')"]

    RenderActions --> UserAction{"¿Qué acción realiza el Gestor?"}

    UserAction -->|"Búsqueda Rápida en Grilla"| LiveFilter["Filtrar reactivamente en memoria sobre txtBuscadorRapido con debounce 300 ms"]
    LiveFilter --> RenderGrid

    UserAction -->|"Exportación de Datos"| DownloadReport["Generar descarga de archivo Excel (.xlsx) o CSV en codificación UTF-8"]
    DownloadReport --> RenderGrid

    UserAction -->|"Clic en Itemplan (Texto Rojo)"| NavigateDetail["Navegar a /detalleIP conservando contexto de obra"]
    NavigateDetail --> EndNav(["🟢 Fin: Transición a Detalle de Obra"])

    UserAction -->|"Accionar Auditoría o Dictamen"| HandOffAudit["Derivar a modales de auditoría (HU-FIJ-253) o dictamen resolutivo (HU-FIJ-254)"]
    HandOffAudit --> EndFlow(["🟢 Fin: Expediente en proceso de validación"])
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual y Layout Institucional

El diseño de la pantalla se organiza en tres bloques principales que garantizan máxima usabilidad y cumplimiento ergonómico:

1. **Cabecera Institucional y Título del Módulo:**
   - Logotipo institucional de Movistar / Telefónica en la barra superior.
   - Título central del módulo: **BANDEJA DE VALIDACIÓN** en tipografía destacada y estilo institucional.

2. **Panel Superior de Filtros Relacionales:**
   - Fila 1: Campo de texto `txtItemplan` ("ITEMPLAN") y selector desplegable `cboProyecto` ("PROYECTO").
   - Fila 2: Selector desplegable `cboSubproyecto` ("SUB PROYECTO"), selector `cboZonal` ("ZONAL") y selector `cboMesPrevisto` ("MES PREVISTO EJECUCION").
   - Fila 3: Botón de acción primaria `btnFiltrar` ("Filtrar") con fondo azul institucional.

3. **Barra Utilitaria de Grilla:**
   - Extremo izquierdo: Barra interactiva `txtBuscadorRapido` con ícono de lupa y placeholder *"Buscar registros..."*.
   - Extremo derecho: Selector de paginación `cboPaginacion` desplegando *"15 Registros"* (con ícono de lista), seguido por los botones de acción utilitaria: Pantalla Completa `btnPantallaCompleta`, Imprimir `btnImprimir`, y Descargar `btnExportarExcel` / `btnExportarCsv`.

4. **Grilla Principal de 13 Columnas Operativas (`tblValidacionPin`):**
   - Encabezado con fondo azul marino y texto en mayúsculas blancas.
   - Filas de datos con diseño alternado y efecto hover para facilitar la lectura visual.
   - Columna **ACCIÓN** con distribución en cuadrícula 2x2:
     - Cuadrante superior izquierdo: Ícono rojo con símbolo de dólar (**`$`**), rotulado operativamente como "Auditoría de Partidas PTR" (sin el término "EDITAR").
     - Cuadrante superior derecho: Ícono gris con silueta de carpeta documental para consulta y descarga de sustentos técnicos.
     - Cuadrante inferior izquierdo: Ícono verde con símbolo de check para aprobación formal y pase a `Terminado`.
     - Cuadrante inferior derecho: Ícono gris/rojo con silueta de tacho de basura para rechazo de preliquidación y reversión a `En Obra`.
   - Columna **ITEMPLAN** en enlace de texto rojo clickeable (`lnkItemplanDetalle`).
   - Columna **ESTADO** mostrando de forma unívoca y uniforme el badge **Pre Liquidado**, garantizando que ninguna obra terminada aparezca en la lista.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Consulta y Filtrado Relacional por Subproyecto y Zonal
1. El Gestor de Redes de Integratel accede a la ruta `/bandejaValidacion`.
2. El sistema valida las credenciales y renderiza el formulario de filtros y la grilla.
3. El usuario despliega `cboSubproyecto` y selecciona el subproyecto `APAGADO CERCADO`, y en `cboZonal` selecciona `LIMA`.
4. Hace clic en el botón `btnFiltrar`.
5. El sistema activa el spinner `spnCargaValidacion`, consulta al backend y despliega los expedientes en estado `Pre Liquidado` que coinciden con los criterios.
6. La grilla muestra los registros paginados a 15 elementos, con la columna ACCIÓN habilitada para cada fila.

### Escenario 2: Filtrado Exclusivo de Obras Pre-Liquidadas (Regla To-Be)
1. El Gestor realiza una consulta general sin filtros o por un subproyecto de alta demanda.
2. En el sistema As-Is legacy, la grilla presentaba obras en estado `Terminado` junto con obras `Pre Liquidado`.
3. En la solución To-Be, el microservicio filtra internamente por `idEstadoPlan = 5`, retornando únicamente obras preliquidadas pendientes de revisión.
4. El gestor verifica que todas las filas de la columna ESTADO exponen la etiqueta `Pre Liquidado`, certificando una cola de trabajo limpia y sin expedientes concluidos.

### Escenario 3: Bloqueo de Acceso para Personal de Contrata (Segregación SoD)
1. Un operador perteneciente a una Empresa Colaboradora externa (`TERRITORIO_INGENIERIA_CONTRATAS`) intenta ingresar directamente a `/bandejaValidacion`.
2. El sistema evalúa el token de autenticación y comprueba que carece del Permiso DB ID 99 y scope `fija:validacion_pin:read`.
3. El frontend y backend interceptan la petición, deniegan el acceso emitiendo HTTP 403 Forbidden y presentan la notificación `MSG-FIJ-754`:
   > *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."*
4. No se revelan datos de obras ni opciones de dictamen.

### Escenario 4: Búsqueda Rápida en Memoria y Exportación a Formatos Tabulares
1. El Gestor cuenta con 35 registros preliquidados cargados en la bandeja.
2. Ingresa en el cuadro `txtBuscadorRapido` el término `LINCE`.
3. Tras una pausa de 300 ms, la grilla filtra instantáneamente las filas mostrando únicamente aquellas que contienen `LINCE` en la central, indicador o subproyecto.
4. El gestor hace clic en `btnExportarExcel`.
5. El sistema genera de inmediato el archivo de hoja de cálculo conteniendo las 13 columnas completas y lo descarga en el equipo local del usuario.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-252 @smoke @happy_path
Escenario: Filtrado exclusivo de obras en estado Pre-Liquidado (Regla To-Be)
  Dado que el Gestor de Integratel con scope "fija:validacion_pin:read" y Permiso DB ID 99 accede a "/bandejaValidacion"
  Cuando selecciona un Subproyecto en "cboSubproyecto" y presiona el botón "btnFiltrar"
  Entonces el microservicio backend consulta y devuelve únicamente expedientes en estado "Pre Liquidado"
  Y la grilla oculta de forma automática cualquier obra que se encuentre en estado "Terminado"
  Y renderiza la tabla "tblValidacionPin" estructurada en 13 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN despliega la cuadrícula 2x2 de íconos operativos:
    | Fila 1 | Ícono "$" (Auditoría de Partidas PTR) | Ícono Carpeta (Evidencias) |
    | Fila 2 | Ícono Check (Aprobar)                 | Ícono Tacho (Rechazar)     |
  Y muestra el código de Itemplan en enlace de texto rojo ("lnkItemplanDetalle") hacia "/detalleIP".

@HU-FIJ-252 @negative @security
Escenario: Bloqueo de acceso para personal de contratas (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta ingresar a "/bandejaValidacion"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-754": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."

@HU-FIJ-252 @validation @empty_search
Escenario: Búsqueda sin coincidencias en estado Pre-Liquidado
  Dado que el Gestor ingresa un Itemplan inexistente en "txtItemplan" y presiona "btnFiltrar"
  Cuando el microservicio ejecuta la consulta de preliquidados
  Entonces la grilla oculta las filas de datos
  Y despliega el mensaje informativo "MSG-FIJ-751": "No se encontraron obras de Planta Interna en estado Pre-Liquidado con los filtros ingresados."

@HU-FIJ-252 @alternative @quick_search
Escenario: Búsqueda dinámica reactiva en grilla mediante txtBuscadorRapido
  Dado que la grilla tiene registros cargados en pantalla
  Cuando el Gestor digita un texto en "txtBuscadorRapido"
  Entonces el sistema aplica un debounce de 300 ms y filtra las filas en tiempo real
  Y si no existen coincidencias con el texto digitado despliega "MSG-FIJ-751".

@HU-FIJ-252 @alternative @export
Escenario: Exportación de obras preliquidadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de obras preliquidadas en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 13 columnas y el formato numérico y de fechas íntegro
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Evidencia Visual Oficial de la Pantalla Legacy

La siguiente captura de producción documenta la interfaz de la Bandeja de Validación en el sistema original:

![Bandeja de Validación](assets/Bandeja%20de%20Validaci%C3%B3n.png)

### 8.2 Análisis Crítico y Comparativa As-Is vs To-Be

* **Ruta Legacy Identificada:** `/bandejaValidacion` (Permiso DB ID 99).
* **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_validacion.php::index`, `getBandejaValidacion` y vista `V_bandeja_validacion.php`.
* **Problema As-Is Detectado:** Tal como se aprecia en la evidencia visual (`assets/Bandeja de Validación.png`), la tabla de la bandeja mostraba múltiples filas con estado `Terminado` (fechas de validación concluidas en noviembre 2026), coexistiendo con obras pendientes de validación. Esto demostraba que la consulta legacy no filtraba adecuadamente por estado operativo pendiente.
* **Mejora To-Be Implementada:**
  * En la solución To-Be, el microservicio Spring Boot 3 inyecta obligatoriamente la cláusula de filtrado por estado `Pre Liquidado` (`idEstadoPlan = 5`).
  * Las obras que ya fueron validadas y transicionaron a `Terminado` son automáticamente excluidas de la vista, convirtiendo la bandeja en una cola limpia de trabajo pendiente.
  * Se normaliza la cuadrícula 2x2 de la columna ACCIÓN garantizando accesibilidad y respuesta táctil homogénea.

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Flujo Maestro:** `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_validacion_pin.md)).
* **Hito de Proceso Asociado:** Hito 9.7 (Validación de la Obra) dentro del flujo macro de Planta Interna.
* **Historias Previas en el Ciclo de Vida:**
  * Hito 9.6: Preliquidación de obra registrada en campo por la empresa colaboradora (EECC).
* **Historias Hijas Complementarias del Módulo:**
  * `HU-FIJ-253` (Capacidad 2): Auditoría Técnica de Partidas y Descarga de Evidencias en Validación PIN (abre los modales interactivos del botón `$` y botón carpeta).
  * `HU-FIJ-254` (Capacidad 3): Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC (ejecuta la aprobación o rechazo de los botones check y tacho).
* **Dependencias Transversales:**
  * Módulo `usuarios` para resolución de roles, perfiles y evaluación del Permiso DB ID 99.
  * Consola centralizada de Detalle de Obra (`/detalleIP`) para navegación contextual desde `lnkItemplanDetalle`.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional (Definition of Ready):**
  - [x] Controles y eventos de interfaz normalizados bajo nomenclatura estándar Java/.NET (`txt`, `cbo`, `btn`, `tbl`, `lnk`, `bdg`, `spn`).
  - [x] Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`) y mensajes oficiales desduplicados (`MSG-FIJ-751`, `MSG-FIJ-754`, `MSG-FIJ-691`, `MSG-FIJ-692`).
  - [x] Diagrama Mermaid nativo validado con sintaxis poka-yoke (nodos estadio con comillas, sin caracteres especiales inválidos).
  - [x] Criterios BDD Gherkin exhaustivos que cubren el camino feliz, restricciones de seguridad SoD, búsquedas vacías y exportación.
  - [x] Cero mención a entidades SQL, tablas o esquemas de base de datos en la especificación funcional.

* **DoD Funcional (Definition of Done):**
  - [ ] Bandeja de Validación desplegada en Angular 18+ con selectores superiores reactivos y paginación fija de 15 registros.
  - [ ] Grilla renderizada con 13 columnas operativas y columna ACCIÓN en cuadrícula 2x2.
  - [ ] Comprobación fehaciente de que la grilla muestra exclusivamente obras en estado `Pre Liquidado`.
  - [ ] Restricción SoD validada con perfiles de contrata recibiendo bloqueo 403 Forbidden.
  - [ ] Exportadores a Excel y CSV validados con descarga conforme de datos en UTF-8.
