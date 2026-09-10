---
id: HU-SIT-001
title: HU-SIT-001 - Funcional
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-001
  - RN-GLO-003
---

### 2.3 Delimitación estricta de alcance

#### Alcance Incluido (Scope In)
1. Visualización inicial de pantalla en modo compacto y alternancia al modo extendido mediante botón `: MÁS`.
2. Ejecución de consultas combinadas con uno o múltiples filtros activos.
3. Deshabilitación y limpieza automática de selectores de fecha al marcar las casillas de fechas nulas (`Fecha Tráfico (Nulos)`, `Fecha P.E.S (Nulos)`).
4. Paginación de resultados con indicador de totales y navegación entre páginas.
5. Aplicación estricta de la regla de confidencialidad y segregación por empresa (`RN-SIT-005`).
6. Exportación de resultados a formatos Excel (`.xlsx`) y CSV (`.csv`).
7. Manejo de estados de grilla vacía y mensajes informativos.

#### Alcance Excluido (Scope Out)
1. El formulario y proceso de registro o creación de nuevas estaciones (botón `NUEVO`), el cual corresponde a la historia de alta de sitios.
2. La edición o modificación directa de atributos de las estaciones desde la grilla.
3. La ejecución o derivación de los trámites específicos contenidos en el menú `Acción (⋮)` de cada fila (*Ver Detalle*, *Ver Celdas*, *Fichas Técnicas*, *Editar Código*, *Log de Código*).
4. Procesos de baja, desmantelamiento o reubicación de sitios.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código RN | Tipo de Regla | Descripción de la Regla de Negocio | Impacto Operativo |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | Validación | **Situación de un código único:** Un sitio posee un `Estado Global` (`Activo`/`Inactivo`) y una `Operatividad Global` (`Operativo`/`Inoperativo`). Pueden presentarse válidamente en combinaciones independientes: `Activo/Operativo` (sitio existente con servicio activo), `Activo/Inoperativo` (sitio constituido físicamente pero temporalmente inoperativo por mantenimiento o suspensión) e `Inactivo/Inoperativo` (sitio retirado o desmantelado). | La grilla y los filtros permiten combinar ambos atributos sin bloquear búsquedas. |
| **`RN-SIT-005`** | Bloqueante / Seguridad | **Segregación y confidencialidad por empresa:** Los gestores internos de Integratel con rol global consultan la totalidad del inventario nacional. Las empresas colaboradoras (EECC), contratistas y proveedores externos únicamente pueden visualizar aquellas estaciones donde su empresa esté registrada como titular/propietario de la infraestructura. | Los resultados devueltos se filtran automáticamente en el servidor según la identidad corporativa del usuario. |
| **`RN-SIT-006`** | Validación | **Identificación unívoca de Código Único y Nombre:** Cada estación del inventario está asociada a un código único irrepetible bajo la nomenclatura nacional y a un nombre de estación normalizado. | No pueden existir dos filas con el mismo código único en la grilla. |
| **`RN-SIT-007`** | Validación | **Independencia entre Estado Administrativo y Operatividad:** La condición legal y contractual del predio (`Estado Global`) no condiciona mecánicamente su disponibilidad técnica (`Operatividad Global`). Un sitio formalmente activo puede encontrarse inoperativo. | Se visualizan etiquetas independientes para ambos conceptos en la grilla. |
| **`RN-SIT-008`** | Validación | **Hitos operativos de Puesta en Servicio y Tráfico:** Una estación en etapas de búsqueda, saneamiento o construcción puede figurar en el inventario antes de cursar tráfico o de contar con fecha de Puesta en Servicio (P.E.S.). | El sistema admite y permite filtrar explícitamente sitios con fechas nulas en dichos hitos. |

### Catálogo de Mensajería del Sistema

| Código MSG | Tipo de Mensaje | Texto Oficial del Mensaje | Momento de Presentación |
| :--- | :--- | :--- | :--- |
| **`MSG-SIT-INF-001`** | Informativo | *No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados.* | Cuando la búsqueda no arroja registros que satisfagan los filtros aplicados. |
| **`MSG-SIT-INF-002`** | Informativo | *Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve.* | Al presionar el botón `EXCEL` o la opción de exportar a `CSV`. |
| **`MSG-SIT-ERR-002`** | Error de Sistema | *No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.* | Ante fallas de comunicación, timeout o indisponibilidad del servicio de consulta. |
| **`MSG-ERR-012`** | Validación | *Los criterios de búsqueda ingresados contienen caracteres o formatos no válidos.* | Al ingresar formatos de fecha inconsistentes o caracteres incompatibles. |

---

## 4. Flujo Operativo y Proceso End-to-End

El siguiente diagrama modela el flujo de interacción del operador con el módulo de consulta y listado de códigos únicos:

```mermaid
flowchart TD
    Inicio([Inicio: Usuario Autenticado]) --> Acceso[Navegar a Sites Inventory > Códigos Únicos]
    Acceso --> CargaInicial[Carga inicial: Consulta automática de primeros 10 registros]
    
    CargaInicial --> Segregacion{¿Rol del usuario?}
    Segregacion -- Gestor Integratel Global --> UniversoGlobal[Carga inventario completo]
    Segregacion -- Contratista / EECC --> UniversoEmpresa[Filtra por empresa asociada al usuario RN-SIT-005]
    
    UniversoGlobal --> PresentaGrilla[Presenta grilla en vista compacta con 10 registros y paginador]
    UniversoEmpresa --> PresentaGrilla
    
    PresentaGrilla --> AccionUsuario{Acción del usuario}
    
    AccionUsuario -- Alternar vista de filtros --> ToggleFiltros[Presiona botón : MÁS]
    ToggleFiltros --> DespliegaAvanzados[Expande panel con filtros detallados]
    DespliegaAvanzados --> AccionUsuario
    
    AccionUsuario -- Marcar Fecha Nula --> CheckNulo[Marca casilla Fecha Tráfico o PES Nulos]
    CheckNulo --> DeshabilitaSelector[Deshabilita selector de fecha correspondiente RN-SIT-008]
    DeshabilitaSelector --> AccionUsuario
    
    AccionUsuario -- Aplicar Filtros --> ClickFiltrar[Presiona botón FILTRAR]
    ClickFiltrar --> ValidarCriterios{¿Criterios válidos?}
    ValidarCriterios -- No --> MuestraErrorVal[Presenta alerta MSG-ERR-012]
    MuestraErrorVal --> AccionUsuario
    ValidarCriterios -- Sí --> EjecutarConsulta[Ejecuta búsqueda con criterios aplicados]
    
    EjecutarConsulta --> EvaluarResultados{¿Existen registros?}
    EvaluarResultados -- No --> PresentaVacio[Muestra tabla vacía con mensaje MSG-SIT-INF-001]
    PresentaVacio --> AccionUsuario
    EvaluarResultados -- Sí --> RenderizaResultados[Actualiza grilla en página 1 con nuevos registros y totales]
    RenderizaResultados --> AccionUsuario
    
    AccionUsuario -- Navegar Paginación --> ClickPagina[Presiona botón de página siguiente o anterior]
    ClickPagina --> ConsultaPagina[Carga bloque de 10 registros manteniendo filtros activos]
    ConsultaPagina --> RenderizaResultados
    
    AccionUsuario -- Exportar a Excel --> ClickExcel[Presiona botón EXCEL]
    ClickExcel --> NotificaDescarga[Muestra mensaje informativo MSG-SIT-INF-002]
    NotificaDescarga --> DescargaExcel[Genera y descarga archivo .xlsx con registros filtrados]
    DescargaExcel --> AccionUsuario
    
    AccionUsuario -- Exportar a CSV --> ClickCSV[Selecciona opción CSV en menú ...]
    ClickCSV --> NotificaDescargaCSV[Muestra mensaje informativo MSG-SIT-INF-002]
    NotificaDescargaCSV --> DescargaCSV[Genera y descarga archivo .csv con registros filtrados]
    DescargaCSV --> AccionUsuario
    
    AccionUsuario -- Salir / Finalizar --> Fin([Fin de la consulta])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### 5.1 Vista Compacta Inicial (Filtros Colapsados)
* La pantalla inicia con un encabezado con el título del módulo (`Códigos Únicos`).
* Los filtros rápidos visibles son:
  * Campo de búsqueda: `Códigos únicos` (lista desplegable con buscador).
  * Campo de texto: `Nombre estación`.
* Botones alineados: `: MÁS` (para alternar a la vista extendida), `FILTRAR`, `NUEVO`, `EXCEL` y `...` (opciones adicionales).
* Grilla de resultados desplegada inmediatamente debajo, mostrando las columnas principales y la barra de paginación al pie.

### 5.2 Vista Extendida (Filtros Completos Desplegados)
Al pulsar el botón `: MÁS`, el formulario de búsqueda se expande en dos filas de controles:
* **Fila 1:** `Códigos únicos`, `Nombre estacion`, `Tipo de estacion`, `Fecha Tráfico`, casilla `Fecha Tráfico (Nulos)`, `Renta`.
* **Fila 2:** `Estado Sitio`, `Operatividad Sitio`, `Disolución contractual`, `Propietario servicio`, `Fecha P.E.S`, casilla `Fecha P.E.S (Nulos)`.
* Al marcar `Fecha Tráfico (Nulos)`, el campo `Fecha Tráfico` se deshabilita visualmente y borra cualquier fecha previamente seleccionada.
* Al marcar `Fecha P.E.S (Nulos)`, el campo `Fecha P.E.S` se deshabilita visualmente y borra cualquier fecha seleccionada.

### 5.3 Estados de la Grilla de Resultados
1. **Estado de Carga:** Se presenta un indicador de procesamiento (esqueleto de tabla) mientras se resuelven los datos.
2. **Estado con Registros:** Tabla con 10 filas, presentando en `Estado global` y `Operatividad global` distintivos semánticos para `ACTIVO` / `INACTIVO` y `OPERATIVO` / `INOPERATIVO`.
3. **Estado sin Coincidencias:** Tabla con encabezados visibles y una fila central que indica: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados"* (`MSG-SIT-INF-001`).
4. **Estado de Error:** Notificación superior con el mensaje `MSG-SIT-ERR-002` y opción de reintento.

---

## 6. Posibles Escenarios Operativos

### Matriz de Escenarios

| ID Escenario | Caso de Uso | Criterios Aplicados | Comportamiento Esperado |
| :--- | :--- | :--- | :--- |
| **ESC-01** | Consulta general inicial | Sin filtros ingresados | Despliega los primeros 10 sitios del inventario ordenados por código único, con total de registros y páginas. |
| **ESC-02** | Búsqueda por Código Único | `Códigos únicos = PI00900` | Despliega únicamente la estación `PI00900`, con paginador indicando 1 registro. |
| **ESC-03** | Búsqueda por Nombre Parcial | `Nombre estación = TORRE` | Despliega estaciones cuyo nombre contenga la palabra `TORRE` (ej: `LA_TORRE_REEM`). |
| **ESC-04** | Filtro de Tipología y Nulo | `Tipo estación = HBTS` y `Fecha Tráfico (Nulos) = Activado` | Despliega estaciones `HBTS` que aún no cuenten con fecha de tráfico registrada. |
| **ESC-05** | Filtro de Inoperatividad | `Operatividad Sitio = INOPERATIVO` y `Estado Sitio = ACTIVO` | Despliega estaciones activas administrativamente pero no disponibles técnicamente (`RN-SIT-002`). |
| **ESC-06** | Consulta de Contratista | Usuario de empresa `EECC_LIMA` consulta inventario | Despliega únicamente las estaciones pertenecientes a `EECC_LIMA` (`RN-SIT-005`). |
| **ESC-07** | Búsqueda sin Resultados | Criterio de búsqueda inexistente | Presenta grilla limpia con mensaje `MSG-SIT-INF-001`. |
| **ESC-08** | Exportación de Resultados | Criterios activos y clic en botón `EXCEL` | Notifica aviso `MSG-SIT-INF-002` y descarga archivo `.xlsx` con todas las filas que cumplen los filtros. |

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
@HU-SIT-001 @smoke @happy_path
Scenario: Consulta y listado inicial en vista compacta
  Given el usuario con perfil de consulta está autenticado en la plataforma
  When accede a la sección "Códigos Únicos" en Sites Inventory
  Then el sistema presenta la pantalla en modalidad de filtros compacta
  And despliega los primeros 10 registros del inventario en la grilla de resultados
  And muestra el control de paginación con el total de registros y páginas calculadas

@HU-SIT-001 @smoke @happy_path
Scenario: Alternancia a la vista extendida de filtros mediante botón MÁS
  Given el usuario se encuentra en la pantalla de Códigos Únicos en modalidad compacta
  When presiona el botón ": MÁS"
  Then el panel de búsqueda se expande desplegando los campos avanzados "Tipo de estacion", "Fecha Tráfico", "Renta", "Estado Sitio", "Operatividad Sitio", "Disolución contractual", "Propietario servicio" y "Fecha P.E.S"
  And la grilla de resultados se mantiene visible sin reiniciarse

@HU-SIT-001 @smoke @happy_path
Scenario: Filtrado por estación HBTS con fecha de tráfico no registrada
  Given el usuario expandió los filtros avanzados
  When selecciona en "Tipo de estacion" el valor "HBTS"
  And activa la casilla de verificación "Fecha Tráfico (Nulos)"
  Then el sistema deshabilita el selector de "Fecha Tráfico"
  When presiona el botón "FILTRAR"
  Then la grilla refresca sus resultados desde la página 1
  And muestra únicamente sitios del tipo "HBTS" cuya fecha de tráfico no esté registrada

@HU-SIT-001 @security @happy_path
Scenario: Restricción de visibilidad para usuario de empresa contratista externa
  Given un usuario autenticado perteneciente a la empresa colaboradora "EECC_SUR"
  When ejecuta una búsqueda sin ingresar filtros restrictivos
  Then el sistema aplica automáticamente la segregación de confidencialidad de la regla "RN-SIT-005"
  And devuelve únicamente los registros donde el campo propietario corresponde a "EECC_SUR"
  And no muestra ninguna estación asociada a otros contratistas o empresas

@HU-SIT-001 @validation @negative
Scenario: Búsqueda sin coincidencias en el inventario
  Given el usuario ingresa un código único que no existe en el sistema
  When presiona el botón "FILTRAR"
  Then la grilla de resultados se presenta vacía
  And despliega el mensaje informativo "MSG-SIT-INF-001"
  And el contador de páginas indica 0 páginas disponibles

@HU-SIT-001 @export @happy_path
Scenario: Descarga de resultados filtrados en formato Excel
  Given el usuario aplicó un filtro y visualiza registros en la grilla
  When hace clic sobre el botón "EXCEL"
  Then el sistema muestra la notificación informativa "MSG-SIT-INF-002"
  And genera y descarga un archivo en formato ".xlsx" conteniendo el conjunto total de registros coincidentes con el filtro

@HU-SIT-001 @export @happy_path
Scenario: Descarga de resultados filtrados en formato CSV
  Given el usuario aplicó un filtro y visualiza registros en la grilla
  When despliega el menú "..." y selecciona la opción de exportar a CSV
  Then el sistema muestra la notificación informativa "MSG-SIT-INF-002"
  And genera y descarga un archivo en formato ".csv" conteniendo los datos delimitados
```

---

## 8. Evidencias Visuales y Referencias As-Is

Las evidencias visuales capturadas del sistema de origen (*Sites Inventory / Plan de Obras*) se encuentran resguardadas en el directorio local `assets/`:

1. **Pantalla Principal con Filtros Expandidos:**
   * **Archivo:** `assets/consulta_codigos_unicos_expandido.png`
   * **Descripción:** Muestra la vista con el panel de búsqueda desplegado en dos filas tras accionar `: MÁS`, los selectores de fechas con sus casillas de nulos y la tabla de resultados de 10 filas con etiquetas de estado.
2. **Pantalla Principal con Filtros Colapsados:**
   * **Archivo:** `assets/consulta_codigos_unicos_colapsado.png`
   * **Descripción:** Muestra la vista inicial simplificada que contiene únicamente los filtros rápidos `Códigos únicos` y `Nombre estacion`.
3. **Menú de Acciones por Sitio:**
   * **Archivo:** `assets/consulta_codigos_unicos_acciones_por_sitio.png`
   * **Descripción:** Detalle del menú contextual vertical (`⋮`) disponible en cada fila para acceder a opciones específicas de cada estación.

---

## 9. Dependencias Funcionales

* **Módulo de Usuarios y Autenticación:** Provee la identidad del usuario, su rol operativo y la empresa colaboradora asociada para la aplicación de la regla `RN-SIT-005`.
* **Catálogos Maestros:** Catálogos oficiales de tipologías de estación (`EBC`, `HBTS`, etc.), empresas propietarias y tipos de renta.
* **Historias Relacionadas Posteriores:**
  * Alta y Registro de Nuevo Sitio (asociada al botón `NUEVO`).
  * Detalle y Ficha Técnica de Sitio (asociada a la opción de fila `Ver Detalle`).
  * Gestión de Celdas de Estación (asociada a la opción de fila `Ver Celdas`).

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR Funcional)
- [x] La necesidad de negocio y el objetivo operativo se encuentran claramente delimitados.
- [x] Se definieron todos los campos de entrada, tipos de datos, obligatoriedad y comportamientos de pantalla.
- [x] Las reglas de negocio (`RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-007`, `RN-SIT-008`) se encuentran catalogadas y validadas contra el glosario oficial.
- [x] El catálogo de mensajes (`MSG-SIT-INF-001`, `MSG-SIT-INF-002`, `MSG-SIT-ERR-002`, `MSG-ERR-012`) está definido y formalizado.
- [x] El flujo operativo integral cuenta con diagrama Mermaid interactivo.
- [x] Los escenarios de aceptación en sintaxis Gherkin BDD cubren happy path, validaciones, seguridad y exportación.
- [x] Las capturas visuales de referencia As-Is están resguardadas en la carpeta local `assets/`.

### Definition of Done (DoD Funcional)
- [ ] La interfaz web To-Be en Angular 17+ implementa la vista colapsada y extendida de filtros.
- [ ] La grilla renderiza 10 registros por página y navega fluidamente conservando los filtros activos.
- [ ] La regla de confidencialidad y segregación por empresa (`RN-SIT-005`) ha sido probada con usuarios de distintos perfiles y empresas.
- [ ] La exportación a Excel y CSV genera archivos íntegros que abren correctamente en herramientas de hojas de cálculo.
- [ ] Todos los escenarios BDD han sido automatizados por el equipo de QA en el framework de pruebas funcionales y se ejecutan en verde.
- [ ] Aprobación formal del Product Owner del dominio Sites Inventory.
