---
flow_id: "FL-FIJ-RT-GETDESCARGAROBOTCV"
name: "Flujo Oficial de Pre-diseño Digital CV (Robot CV)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 306
permission_parent_id: 233
module_id: 2
route: "/getDescargaRobotCv"
legacy_controller: "cf_tranferencias/C_descarga_robot_cv"
legacy_view: "vf_tranferencias/v_descarga_robot_cv"
legacy_model: "mf_utils/m_utils"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-059"
participants:
  - "DISEÑADOR DE RED FO (ID: 9)"
  - "GESTOR VIP (ID: 10)"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-035"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/getDescargaRobotCv"
  controller: "{'name': 'C_descarga_robot_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_tranferencias_C_descarga_robot_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_tranferencias/C_descarga_robot_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['getCoordCTOEdificios', 'getCoordMDF', 'getInfoRobotCV', 'getPostesMap', 'getTablaRobotCv', 'index', 'insertDataSimuladorCv'], 'post_inputs': [], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession', 'zonasSession'], 'libraries_loaded': ['excel', 'lib_utils', 'zip'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['NRO', 'ITEMPLAN', 'LATITUD', 'LONGITUD', 'FACILIDAD', 'DISTANCIA LINEAL', 'TENDIDO', 'ESTATUS VIA METRO.', 'TIPO'], 'dynamic_onclick_events': [], 'dynamic_data_attributes': []}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 23:02:25'}"
  method: "getDescargaRobotCv"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_tranferencias/v_descarga_robot_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_tranferencias/v_descarga_robot_cv.php', 'encoding': 'UTF-8', 'modals': [], 'forms': ['import_form'], 'tables': ['data-table'], 'inputs': ['codigo_fac', 'fileExcelKit', 'import', 'pac-input', 'poste'], 'ajax_endpoints': ['getCtosNormalSimu', 'getDataByCodigoCotizacion', 'getDataInfoCotiCentral', 'getDataSimulacion', 'getEbcSimu', 'getFiltrarCostoPaquetizadoSimu', 'getInfoRobotCV', 'getPostesMap', 'getReservaSimu', 'getSitiosArqueologicos'], 'doc_md_path': 'views/view_vf_tranferencias_v_descarga_robot_cv.md', 'updated_at': '2026-10-19 23:02:26'}]
---

# Flujo Oficial de Pre-diseño Digital CV (Robot CV) (`/getDescargaRobotCv`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETDESCARGAROBOTCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_tranferencias/C_descarga_robot_cv.php`  
> **Permiso ID:** `306` (`PRE-DISEÑO DIGITAL CV`, Padre `233` - `Crecimiento Vertical`, Módulo: `2`) | **Ruta:** `/getDescargaRobotCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-059`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-035`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la simulación asistida, geocálculo de factibilidad espacial y pre-diseño digital automatizado de acometidas de fibra óptica para predios del proyecto **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)**. A través de la consola unificada `/getDescargaRobotCv`, los Diseñadores de Red, Analistas GIS y Supervisores de Ingeniería ejecutan el análisis espacial multicapa dividiendo la operatoria en dos modalidades complementarias:

1. **Pestaña CTOS (Ingesta Masiva y Procesamiento Robot, `#tab_ctos`):** Permite procesar archivos Excel (`.xls`, `.xlsx`) con listas masivas de Itemplans y coordenadas geográficas WGS84 (`latitud`, `longitud`). El motor algorítmico backend calcula la distancia geodésica mediante la fórmula de Haversine (`atan2`), proyecta un 30% adicional por curvatura de tendido (`distancia * 1.30`), detecta cruces con vías metropolitanas (`ST_Intersects` en `vias_metropolitanas_ubicacion`), evalúa la disponibilidad de hilos en cajas CTO de edificio P2P/GPON (`cto_ubicacion_edificio`) y almacena los resultados en la tabla de sesión `cv_robot_pedido`, renderizando la grilla `#data-table` de 9 columnas para auditoría técnica inmediata.
2. **Pestaña GOOGLE MAPS (Inspección Cartográfica Interactiva, `#tab_google_maps`):** Despliega un mapa GIS interactivo centrado en el territorio metropolitano (`#divMapCoordenadas`) con marcadores espaciales de Nodos/MDF (`edificio3.png`, tabla `pqt_central`) y cajas terminales CTO (`cto_edif_2.png` o `cto_edif_2_red.png` según saturación de hilos en `cto_ubicacion_edificio`). Permite superponer capas espaciales de infraestructura de Postes sobre `poste_ubicacion`, reservas de cable (`reservas_ubicacion`), trazar polígonos geográficos de búsqueda (`google.maps.Polygon`) e identificar la facilidad más cercana en tiempo real autocompletando `#codigo_fac` y `#poste`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Diseñador FO / Diseñador (ID: 9) | Gestor VIP (ID: 10) | Administrador [Perfil Administrador] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola Pre-diseño** | **A / R** | C | I | **S** (Valida Permiso DB 306, purga tabla temporal y carga capas GIS) |
| **2. Carga Masiva de Coordenadas Excel** | **A / R** | C | I | **S** (Parsea archivo de predios y procesa simulación espacial) |
| **3. Cálculo Espacial y Cruce de Red** | **A / R** | C | I | **S** (Aplica Haversine, 30% holgura de tendido y cruce de vías metropolitanas) |
| **4. Inspección Cartográfica y Análisis de Capas GIS** | **A / R** | **R** | I | **S** (Renderiza capas de CTOs, MDFs, Postes y Reservas en Google Maps) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe contar con sesión activa y poseer el **Permiso DB ID: 306** (`PRE-DISEÑO DIGITAL CV`), dependiente del menú `C. Vertical` (**Nodo Padre DB: 233**), dentro del Módulo Paquetizado (`2`).
2. Al ingresar a la consola, el sistema purga automáticamente la tabla temporal de simulación previa para garantizar una sesión limpia.
3. El archivo Excel a importar debe respetar estrictamente la plantilla modelo (`modelo_pre_diseno_digital_cv.xlsx`), estructurado con 3 columnas a partir de la fila 2: **Columna A: Itemplan, Columna B: Latitud WGS84, Columna C: Longitud WGS84**, con valores literales numéricos sin fórmulas matemáticas.
4. Las coordenadas registradas deben enmarcarse estrictamente en el territorio nacional peruano según la regla de geocercado (`RN-FIJ-035`).

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Pre-diseño Digital |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CV)** | Proyectos de infraestructura vertical interna en edificios donde se evalúa el punto de acceso óptico exterior (CTO). |

#### Parámetros del Motor de Decisión Espacial Robot CV
| Variable / Algoritmo | Fórmula / Regla Técnica | Interpretación de Negocio |
|---|---|---|
| **Distancia Geodésica Lineal** | Fórmula de Haversine: `atan2(sqrt(a), b) * 6371000` | Distancia euclidiana en línea recta desde las coordenadas del predio a la CTO más cercana. |
| **Metraje de Tendido Proyectado** | `distancia + (distancia * 0.30)` | Proyección real de cable drop con holgura del 30% por curvas, acometidas y vanos de fachada. |
| **Filtro de Selección CTO** | `disponible_hilos > 1` AND `tecnologia = 'P2P'` AND `tipo_pa IN ('0 - Site Holder', '10 - Fachada', '11 - Punto de acceso de edificio', '4 - Punto de acceso genérico')` | Se seleccionan las 3 CTOs más cercanas con hilos disponibles en puntos de acceso de edificios o fachada. |
| **Alerta Cruce Vía Metropolitana** | `ST_Intersects(coordenadas_vias, LINESTRING)` | Detecta si el tendido proyectado intersecta autopistas o avenidas metropolitanas protegidas, condicionando licencias ediles. |
| **Saturación de Caja CTO** | `(total_hilos - ocupacion_hilos) == 0` | Marcador cartográfico rojo (`cto_edif_2_red.png`), denotando saturación que exige ampliación o CTO adicional. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Ingesta Masiva y Cálculo Robot (`#tab_ctos`)
1. **Acceso Inicial:** El operador visualiza la pestaña `CTOS`. El sistema limpia la tabla de trabajo previa y carga la grilla `#data-table` en estado inicial vacío.
2. **Selección del Archivo Excel:** El operador selecciona el archivo `.xls` o `.xlsx` en el control `#fileExcelKit` y pulsa *"Aceptar"*.
3. **Indicador de Progreso Dinámico:** El widget EasyPieChart `#valuePieTab2` avanza progresivamente al 40%, 70% y 100% durante el procesamiento asíncrono.
4. **Procesamiento Algorítmico de Simulación:**
   - El sistema purga ficheros temporales previos de trabajo.
   - Lee fila por fila recuperando el código de obra, latitud y longitud.
   - Por cada predio ejecuta la simulación: consulta las 3 cajas terminales CTO más próximas en inventario, calcula la distancia geodésica, proyecta el tendido con holgura (+30%) y evalúa el cruce de vías metropolitanas protegidas.
   - Inserta en lote los registros de la simulación en la base de datos.
5. **Despliegue de Resultados:** Retorna la tabla HTML `#data-table` mostrando 9 columnas: correlativo (NRO), Itemplan, Latitud, Longitud, Facilidad (Código CTO), Distancia Lineal (m), Tendido Proyectado (m), Estatus Vía Metropolitana y Tipo de Facilidad.

### Modalidad 2: Exploración Cartográfica Interactiva (`#tab_google_maps`)
1. **Navegación al Visor GIS:** Al activar la pestaña `GOOGLE MAPS`, se inicializa el contenedor `#divMapCoordenadas` centrado en Lima Metropolitana (`-12.04318, -77.02824`) con nivel de zoom 15.
2. **Carga de Marcadores:** Se posicionan los marcadores de Nodos/MDFs y CTOs con sus infowindows de atributos técnicos (Código, Hilos Disponibles, Total Hilos, Cantidad de Cotizaciones Aprobadas, Tecnología GPON/P2P, Ubicación).
3. **Capa de Postes:** Al marcar la casilla *"POSTES"*, el sistema solicita las coordenadas de postes de infraestructura disponibles y los proyecta sobre el mapa interactivo.
4. **Búsqueda Geocodificada (`SearchBox`):** El operador puede ingresar una dirección en `#pac-input`. El visor centra el pin en la posición geocodificada y determina automáticamente la facilidad y poste más cercanos desplegándolos en `#codigo_fac` y `#poste`.
5. **Polígono de Búsqueda y Geoposicionamiento:** Permite arrastrar marcadores y dibujar polígonos espaciales (`google.maps.Polygon`) para delimitar áreas de cobertura para nuevos despliegues de acometida.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Acceso y Carga de la Consola de Pre-diseño"]
        A["🟢 Inicio: Acceso a Consola de Pre-diseño Digital CV"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Cargar Coordenadas de Nodos MDF y Cajas Terminales CTO"]
        D_purga["Limpiar Sesión de Simulación Previa en Base de Datos"] --> E["Renderizar Consola con Pestañas de Simulación y Mapa GIS"]
        C --> D_purga
    end

    subgraph SUB_PROCESAMIENTO["Fase 2: Procesamiento Masivo Robot CV (#tab_ctos)"]
        E --> F["Seleccionar Archivo Excel (.xls, .xlsx) con Coordenadas"]
        F --> G["Clic en Aceptar -> Disparar Progreso Visual (40% -> 70%)"]
        G --> H["Transmitir Archivo de Predios para Simulación Espacial"]
        H --> I["Iterar Filas: Extraer Código de Obra, Latitud y Longitud WGS84"]
        I --> J["Calcular Haversine, Holgura de Tendido (+30%) y Cruce de Vías"]
        J --> K["Registrar Resultados de Simulación por Lote en Base de Datos"]
        K --> L["Actualizar Indicador al 100% y Renderizar Grilla de Resultados"]
    end

    subgraph SUB_CARTOGRAFIA["Fase 3: Exploración Cartográfica Interactiva (#tab_google_maps)"]
        E --> M["Cambiar a Pestaña GOOGLE MAPS"]
        M --> N["Inicializar Visor Cartográfico con Nodos y Cajas CTO"]
        N --> O{"❓ ¿Operador activa Capa de Infraestructura?"}
        O -- "Activar Postes" --> P["Solicitar Coordenadas de Postes y Dibujar Marcadores"]
        O -- "Búsqueda Dirección" --> Q["Ingresar Dirección en Buscador de Lugares"]
        Q --> R["Geocodificar Dirección y Centrar Ubicación en el Mapa"]
        R --> S["Calcular Facilidad Terminal y Poste más Cercanos"]
        S --> T["Autocompletar Controles de Facilidad y Poste Cercano"]
    end

    L --> U["🔴 Fin de Simulación Robot"]
    T --> U
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Diseñador as Diseñador FO / Diseñador (ID: 9)
    participant UI as Consola Web (/getDescargaRobotCv)
    participant Ctr as Controlador de Pre-diseño CV
    participant ModUtils as Motor de Geoprocesamiento y Red
    participant DB as Base de Datos

    Diseñador->>UI: 1. Ingresa a la consola de pre-diseño digital
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr->>Ctr: 3. Valida sesión activa y permisos RBAC
    Ctr->>ModUtils: 4. Purgar tabla temporal de simulación previa
    Ctr->>ModUtils: 5. Recuperar capas espaciales de centrales y terminales CTO
    ModUtils-->>Ctr: 6. Retorna geometrías y ubicaciones de red
    Ctr-->>UI: 7. Renderiza vista interactiva con formulario y mapa

    alt Ingesta Masiva y Cálculo Robot
        Diseñador->>UI: 8. Carga archivo Excel de coordenadas y pulsa "Aceptar"
        UI->>UI: 9. Actualiza indicador visual al 40% y 70%
        UI->>Ctr: 10. Transmitir archivo de predios para cálculo masivo
        Ctr->>Ctr: 11. Extraer filas y coordenadas del documento
        loop Por cada obra con coordenadas
            Ctr->>ModUtils: 12. Evaluar terminales CTO más cercanas por Haversine
            ModUtils->>DB: 13. Consultar terminales con hilos disponibles y cruce vial
            DB-->>ModUtils: 14. Retorna top 3 CTOs elegibles
            Ctr->>Ctr: 15. Calcular metraje de tendido con factor de holgura (+30%)
        end
        Ctr->>ModUtils: 16. Persistir resultados calculados por lote
        ModUtils->>DB: 17. Insertar registros en tabla de simulación
        ModUtils-->>Ctr: 18. Confirmación de persistencia y dataset generado
        Ctr-->>UI: 19. Retorna grilla estructurada de resultados
        UI->>UI: 20. Actualiza indicador visual al 100% y refresca grilla
    else Exploración Cartográfica en Mapa GIS
        Diseñador->>UI: 21. Cambia a pestaña GOOGLE MAPS y activa casilla "Postes"
        UI->>Ctr: 22. Solicitar capa de postes de infraestructura
        Ctr->>ModUtils: 23. Consultar catálogo espacial de postes
        ModUtils-->>Ctr: 24. Retorna coordenadas de postes
        Ctr-->>UI: 25. Retorna geometrías y datos de postes
        UI->>UI: 26. Renderiza marcadores de postes y calcula cercanía en mapa
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Pestaña CTOS** | `a[href='#tab_ctos']` | Tab Selector | Navegación Bootstrap | Conmuta a la interfaz de carga masiva Excel y grilla robot. |
| **Pestaña Google Maps** | `a[href='#tab_google_maps']` | Tab Selector | Navegación Bootstrap | Conmuta al mapa cartográfico interactivo multicapa. |
| **Progreso PieChart** | `#valuePieTab2` | Widget Dinámico | EasyPieChart Plugin | Refleja el porcentaje de avance de la importación (0%, 40%, 70%, 100%). |
| **Selector Archivo** | `#fileExcelKit` | Input File | Extensiones `.xls, .xlsx` | Permite adjuntar el archivo Excel de coordenadas. |
| **Botón Aceptar** | `input[name='import']` | Botón Submit | Formulario `#import_form` | Transmite el archivo de coordenadas y activa el indicador de progreso. |
| **Grilla Resultados Robot** | `#data-table` | DataTables | Dataset de simulación | Despliega 9 columnas con resultados del análisis espacial. |
| **Mapa GIS** | `#divMapCoordenadas` | Contenedor Cartográfico | Google Maps JavaScript API | Visor espacial para análisis visual de red y marcadores. |
| **Buscador de Direcciones** | `#pac-input` | Input Autocomplete | Google Places SearchBox | Permite ubicar predios por dirección o coordenadas geográficas. |
| **Checkbox Postes** | `input[onchange='getPostesMap();']` | Toggle Checkbox | Capa Espacial `poste_ubicacion` | Solicita y superpone los marcadores de postes sobre el mapa interactivo. |
| **Facilidad Cercana** | `#codigo_fac` | Input Texto | Cálculo espacial Euclidiano | Autocompleta el código de la CTO o reserva más próxima. |
| **Poste Cercano** | `#poste` | Input Texto | Cálculo espacial Euclidiano | Autocompleta el código del poste más cercano al predio. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario caducada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo transaccional | La sesión a expirado, recargue la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `Acceso no autorizado` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a `/login` |
| **Archivo no adjuntado** | `MSG-FIJ-059A` | `Archivo ausente` | Validación de Entrada / UI | Cero acción | No se ejecuta procesamiento y permanece en espera |
| **Formato de archivo inválido** | `MSG-FIJ-059B` | `Formato no soportado` | Integridad de Insumos | Rechazo en cliente | Formato no admitido; exige documento Excel válido |
| **Coordenadas fuera de territorio** | `MSG-FIJ-035` | `Punto fuera de huella` | Calidad Cartográfica / GIS | Descarte espacial | Coordenadas no intersectan facilidades de red |
| **CTO cruza vía metropolitana** | `MSG-FIJ-059C` | `Intersección con vía protegida` | Ingeniería de Red / Permisos | Alerta informativa en grilla | LA CTO CRUZA UNA VIA METROPOLITANA |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso al simulador y a sus operaciones de cálculo espacial requiere el Permiso DB `306` (`PRE-DISEÑO DIGITAL CV`), dependiente de Crecimiento Vertical (**Nodo Padre DB: 233**, Módulo `2`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Se verifica la identidad del usuario en cada transacción de subida y procesamiento.
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica a expedientes del proyecto **Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)**.
* **`RN-FIJ-016` (Parámetros y Control de Gestión en Cableado de Edificios):** La ingeniería de pre-diseño debe contemplar la selección de CTOs edificio con hilos disponibles P2P/GPON, aplicando el estándar de holgura técnica de tendido (+30%).
* **`RN-FIJ-035` (Geocercado Bounding Box Perú para Coordenadas Geográficas):** Todas las coordenadas procesadas por el Robot CV deben situarse dentro del marco geográfico nacional (-18.35 a -0.038 Lat, -81.33 a -68.65 Long).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Pre-diseño Digital Automatizado de Acometidas CV y Cartografía Espacial Multicapa [HU-FIJ-059]
* **Propósito Operativo:** Proveer una consola centralizada de simulación e ingeniería asistida para el proyecto Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21), permitiendo procesar masivamente coordenadas de edificios para calcular distancias geodésicas, metrajes de tendido con factor de holgura (+30%), asignación óptima de terminales CTO y detección de cruces con vías metropolitanas, así como explorar interactivamente la red física en Google Maps con marcadores de saturación de hilos, infraestructura de postes y reservas.
* **Criterios de Entrada:** Usuario autenticado con rol Diseñador FO o Diseñador con Permiso DB `306`. Archivo Excel (`.xls`, `.xlsx`) con 3 columnas (Itemplan, Latitud, Longitud) en pestaña `CTOS`, o interacción espacial con búsqueda de direcciones (`#pac-input`) y filtros de capas en pestaña `GOOGLE MAPS`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Ingesta Masiva y Motor Algorítmico Robot CV (`#tab_ctos`):** Purga la tabla de sesión temporal al iniciar. Lee el archivo Excel fila por fila, descartando registros nulos o fuera de rango geográfico (`RN-FIJ-035`). Calcula la distancia geodésica mediante fórmula Haversine (`atan2(sqrt(a), b) * 6371000`), proyecta el tendido real aplicando factor de holgura (+30%), evalúa el cruce con vías metropolitanas mediante `ST_Intersects` (`vias_metropolitanas_ubicacion`), y selecciona hasta 3 cajas CTO edificio (`cto_ubicacion_edificio`) con hilos disponibles (`disponible_hilos > 1`) y tecnología P2P. Inserta por lotes en la base de datos y renderiza la grilla `#data-table` con 9 columnas informativas, avanzando el widget EasyPieChart (`#valuePieTab2`) de 0% a 40%, 70% y 100%.
  - **Eje 2: Exploración Cartográfica Interactiva y Análisis Multicapa GIS (`#tab_google_maps`):** Renderiza en el contenedor `#divMapCoordenadas` los marcadores de Nodos/MDFs (`pqt_central`) y CTOs de edificios, diferenciando con ícono rojo las cajas saturadas (`hilos_disponibles == 0`). Permite superponer la capa de postes de infraestructura e interactuar con la caja de búsqueda `Google Places SearchBox` (`#pac-input`), autocompletando la facilidad y el poste más cercanos mediante cálculo de distancia mínima en `#codigo_fac` y `#poste`.
* **Resultado y Efecto de Negocio:** Reducción radical del tiempo de gabinete en la elaboración de pre-diseños y expedientes técnicos de fibra óptica vertical, previniendo quiebres operacionales por saturación de hilos o contingencias en cruces de avenidas de alto tránsito.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `getInfoRobotCV()`, `insertDataSimuladorCv()`, `getTablaRobotCv()`, `getCoordMDF()`, `getCoordCTOEdificios()` y `getPostesMap()` en `controllers/cf_tranferencias/C_descarga_robot_cv.php`, vista `views/vf_tranferencias/v_descarga_robot_cv.php`, scripts `public/js/js_transferencia/jsDescargaRobotCv.js` y modelo `mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja CV Diseño (`/getBandejaDisenoCV`):** Los metrajes y facilidades calculados por el Robot CV alimentan la creación de la PO de diseño y el expediente técnico.
2. **Generación de Cotización de Obra (`/cotizacion`):** Determina el costo proyectado de mano de obra y cable drop según el metraje de tendido calculado.
3. **Módulo de Permisos Edilicios y Licencias:** La detección preventiva de cruces con vías metropolitanas dispara la solicitud de permisos especiales ante municipios provinciales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Procesamiento Masivo Exitoso de Coordenadas de Edificios (Happy Path)
* **Dado que** un Diseñador con Permiso DB `306` accede a la pestaña `CTOS` de la consola de pre-diseño,
* **Cuando** adjunta un archivo Excel con `"10"` Itemplans y coordenadas válidas y pulsa *"Aceptar"*,
* **Entonces** el sistema activa el widget de progreso avanzando al 40%, 70% y 100%, procesa el geocálculo en backend y renderiza la grilla `#data-table` con las 10 filas detallando la facilidad CTO asignada, la distancia lineal, el tendido proyectado (+30%) y el estatus de cruce de vía metropolitana.

#### Escenario 2: Detección Automática de Cruce de Vía Metropolitana
* **Dado que** un edificio se ubica al margen de una avenida troncal protegida (ej. Vía Expresa / Javier Prado),
* **Cuando** el Robot CV ejecuta el análisis espacial mediante `ST_Intersects`,
* **Entonces** el sistema detecta la colisión geométrica y marca el campo *ESTATUS VIA METRO.* con la leyenda: `"LA CTO CRUZA UNA VIA METROPOLITANA"`.

#### Escenario 3: Inspección Cartográfica y Consulta de Postes Cercanos
* **Dado que** el diseñador se encuentra en la pestaña `GOOGLE MAPS`,
* **Cuando** activa la casilla *"POSTES"*,
* **Entonces** el sistema solicita la capa de postes, recupera las coordenadas de infraestructura y dibuja sobre el mapa los marcadores de postes habilitados para el tendido aéreo.

#### Escenario 4: Bloqueo de Operación por Sesión Expirada
* **Dado que** la sesión del operador ha caducado por límite de tiempo,
* **Cuando** intenta subir el archivo de coordenadas o interactuar con el mapa,
* **Entonces** el sistema detiene la ejecución y notifica: `"La sesión a expirado, recargue la página"`.

---
