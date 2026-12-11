---
flow_id: "FL-FIJ-RT-GETROBOTPANWEBPO"
name: "Flujo Oficial de Cobertura CV (Robot Pangeo Web PO)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 377
permission_parent_id: 233
module_id: 2
route: "/getRobotPanWebPo"
legacy_controller: "cf_robot/C_robot_pangeo_web_po"
legacy_view: "vf_robot/v_robot_pangeo_web_po"
legacy_model: "mf_plantaInterna/m_cotizacion_pin_sisego"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-055"
participants:
  - "GESTOR DE OBRA / DESPLIEGUE (ID: 92)"
  - "VALIDADOR PQT (ID: 51)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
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
  route: "/getRobotPanWebPo"
  controller: "{'name': 'C_robot_pangeo_web_po.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_robot_C_robot_pangeo_web_po_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_robot/C_robot_pangeo_web_po.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['cargarExcelRobotPanWebPo', 'getFiltroArea', 'getObjRespuesta', 'index', 'tablaResultado'], 'post_inputs': ['flgTipo'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession', 'zonasSession'], 'libraries_loaded': ['excel', 'lib_utils', 'map_utils/coordenadas_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['tbPlanObra'], 'dynamic_table_columns': ['NRO', 'NOMBRE', 'TIPO PROYECTO', 'COD EDIFICIO', 'UIP', 'DIRECCION', 'ZONA2', 'ITEMPLAN', 'LONGITUD', 'LATITUD', 'DISTRITO', 'CODIGO AREA CTO.', 'CODIGO DIVICAU', 'CODIGO OLT', 'HORIZONTAL', 'VERTICAL', 'CODIGO NODO', 'CODIGO TAP', 'CODIGO TROBA', 'CODIGO TROBA PANGEACO', 'CODIGO DIVICAU PANGEACO', 'RESPUESTA'], 'dynamic_onclick_events': [], 'dynamic_data_attributes': []}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:43:20'}"
  method: "getRobotPanWebPo"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_robot/v_robot_pangeo_web_po', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_robot/v_robot_pangeo_web_po.php', 'encoding': 'UTF-8', 'modals': ['mdlFiltrar'], 'forms': ['formFiltrar', 'import_form'], 'tables': ['tbPlanObra'], 'inputs': ['changeFrontSize', 'fileArchivo', 'import', 'menu_open', 'pac-input'], 'ajax_endpoints': ['Int8', 'cargarExcelRobotPanWebPo', 'getDataCentralByCoordenadas', 'getFiltroArea'], 'doc_md_path': 'views/view_vf_robot_v_robot_pangeo_web_po.md', 'updated_at': '2026-10-19 22:43:21'}]
---

# Flujo Oficial de Cobertura CV (Robot Pangeo Web PO) (`/getRobotPanWebPo`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETROBOTPANWEBPO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_robot/C_robot_pangeo_web_po.php`  
> **Permiso ID:** `377` (`Cobertura CV / Robot Pangeo Web PO`, Padre: `233`, Módulo: `2`) | **Ruta:** `/getRobotPanWebPo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-055`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-035`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la consulta interactiva y el diagnóstico masivo geoespacial de huella de cobertura de red de fibra óptica para proyectos de **Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21)** e infraestructura mayorista neutra PangeaCo. A través de la consola unificada `/getRobotPanWebPo` (denominada en interfaz *Robot | Pangeo - Movistar*), el Gestor de Obra y el Analista GIS realizan dos operaciones complementarias:

1. **Modalidad 1 (Visualizador Interactivo y Activador de Capas GIS):** Carga dinámica de hasta 10 capas cartográficas KMZ/GeoJSON sobre el contenedor Google Maps (`#divMapCoordenadas`) mediante el modal `#mdlFiltrar`, accionado desde el menú flotante circular (`#menu_open` -> `openModalFiltrar()`). Permite activar o desactivar independientemente polígonos de límites distritales, cobertura PangeaCo, áreas CTO, cuencas OLT, zonas Divicau, nodos troncales, derivadores TAP, trobas ópticas y presencia de fibra horizontal/vertical FTTH, asistido por el buscador de direcciones Google Places (`#pac-input`).
2. **Modalidad 2 (Extractor Masivo por Lote Excel):** Ingesta masiva multipart (`#import_form`) de una plantilla estructurada de 13 columnas (`ejemplo_cobertura.xlsx`), controlada visualmente por un widget de progreso EasyPieChart (`#valuePieTab2`). El motor espacial backend procesa cada coordenada WGS84 $(X, Y)$ mediante algoritmos punto-en-polígono (`getObjRespuesta()`), contrastándola con las 10 capas cartográficas y generando como salida la grilla de diagnóstico `#tbPlanObra` con 22 atributos de negocio, exportable a formatos ofimáticos e inyectando simultáneamente marcadores georreferenciados de edificios (`edificio.png`) y cajas terminales ópticas (`cto.png`) sobre el mapa interactivo.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / Despliegue (ID: 92) | Validador PQT (ID: 51) | Jefe de Obra EECC (ID: 91) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Cobertura** | **A / R** | C | I | **S** (Valida Permiso DB 377 y renderiza mapa Google Maps) |
| **2. Selección y Superposición de Capas GIS** | **A / R** | **R** | I | **S** (Recupera geometrías vectoriales y renderiza polígonos sobre el mapa) |
| **3. Carga y Diagnóstico Masivo Excel** | **A / R** | C | I | **R** (Ejecuta algoritmo punto-en-polígono y construye grilla de cobertura) |
| **4. Exportación y Visualización Cartográfica** | **A / R** | C | I | **S** (Inyecta grilla de resultados y marcadores en mapa) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer una sesión activa y contar con el **Permiso DB ID: 377** (`Cobertura CV / Robot Pangeo Web PO`), dependiente del menú `C. Vertical` (**Nodo Padre DB: 233**), dentro del Módulo Paquetizado.
2. Para la carga masiva en lote, el archivo Excel debe estructurarse obligatoriamente con las 13 columnas oficiales requeridas por el controlador (desde columna 0 a 12), con coordenadas Lat/Lng expresadas en formato WGS84 dentro del territorio nacional.
3. Para la visualización interactiva de capas, el navegador debe permitir la carga del API de Google Maps y librerías auxiliares de georreferenciación.

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Diagnóstico de Cobertura |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CRECIMIENTO VERTICAL)** | Identificación de factibilidad de cobertura y despliegue de infraestructura vertical en predios multifamiliares (MDU). |

#### Catálogo de Capas Cartográficas GIS Disponibles (`flgTipo`)
El motor de capas resuelve dinámicamente las siguientes geometrías espaciales:
| ID (`flgTipo`) | Etiqueta en Pantalla (`#mdlFiltrar`) | Tipo de Geometría | Función Backend Asociada | Significado Operativo de Negocio |
|:---:|---|---|---|---|
| **1** | **Limites Distritales** | Polígono GeoJSON / KMZ | `_getKmzLimitDistrital()` | Delimitación político-administrativa de distritos y provincias a nivel nacional. |
| **2** | **Pangeaco 2022** | Polígono GeoJSON / KMZ | `_getKmzPangeaco2022()` | Huella de cobertura mayorista de red neutra PangeaCo 2022. |
| **3** | **Area CTO** | Polígono GeoJSON / KMZ | `_getKmzAreaCto()` | Polígono de cobertura asignado a cada Caja Terminal Óptica (código `AICODAI`). |
| **4** | **Area Divicau** | Polígono GeoJSON / KMZ | `_getKmzAreaDivicau()` | Zona de distribución de cable de alimentación óptica (código `COD_PLA`). |
| **5** | **Area Olt** | Polígono GeoJSON / KMZ | `_getKmzAreaOlt()` | Cuenca de cobertura atendida por terminal de línea óptica (código `CO_NOD`). |
| **6** | **Tipo Horizontal** | Polígono GeoJSON / KMZ | `_getKmzTipoHorizontal()` | Factibilidad de red FTTH horizontal existente (`SI` / `NO`). |
| **7** | **Tipo Vertical** | Polígono GeoJSON / KMZ | `_getKmzTipoVertical()` | Edificios y predios con infraestructura vertical FTTH habilitada (`SI` / `NO`). |
| **8** | **Area Nodo** | Polígono GeoJSON / KMZ | `_getKmzAreaNodo()` | Delimitación técnica de área por nodo de distribución troncal (`CO_NOD`). |
| **9** | **Area TAP** | Polígono GeoJSON / KMZ | `_getKmzAreaTap()` | Puntos de derivación y derivadores TAP (`AICODAI`). |
| **10** | **Area Troba** | Polígono GeoJSON / KMZ | `_getKmzAreaTroba()` | Zona de cobertura asignada a troba óptica / HFC (`COD_PLA`). |

#### Estructura de Entrada Oficial del Archivo Excel (`ejemplo_cobertura.xlsx`)
| Índice Columna | Encabezado Oficial en Plantilla | Tipo de Dato | Obligatoriedad | Validación Operativa |
|:---:|---|---|:---:|---|
| **0** | `fecha` | Fecha / Texto | Opcional | Fecha de prospección o registro de la solicitud. |
| **1** | `Tipo de Proyecto` | Alfanumérico | Obligatorio | Tipología de obra (ej. *Edificio*, *Condominio*). |
| **2** | `Código del Edificio / Condominio` | Alfanumérico | Opcional | Identificador patrimonial o catastral del predio. |
| **3** | `Nombre del Edificio / Condominio` | Alfanumérico | Obligatorio | Denominación comercial del inmueble para marcadores de mapa. |
| **4** | `UIP` | Alfanumérico | Opcional | Código de Unidad Inmobiliaria Predial. |
| **5** | `Direccion` | Texto | Obligatorio | Vía, avenida o jirón del predio evaluado. |
| **6** | `Numero` | Alfanumérico | Opcional | Numeración municipal o lote. |
| **7** | `Distrito` | Alfanumérico | Obligatorio | Distrito declarado de ubicación. |
| **8** | `Zona 2` | Alfanumérico | Opcional | Zonificación comercial o técnica. |
| **9** | `Proyecto y Cobertura` | Alfanumérico | Opcional | Clasificación de despliegue (ej. *Overlay*, *Black*). |
| **10** | `ItemPlan` | Alfanumérico | Opcional | Código de obra asignado en Red Fija (si existiera previamente). |
| **11** | `Coordenada X2` | Numérico Decimal | **Mandatorio** | Longitud geográfica en grados decimales (Elipsoide WGS84). |
| **12** | `Coordenada Y3` | Numérico Decimal | **Mandatorio** | Latitud geográfica en grados decimales (Elipsoide WGS84). |

#### Estructura de Salida de la Grilla de Diagnóstico (`#tbPlanObra`)
| Posición | Encabezado en Grilla | Campo Origen Backend | Significado Operativo del Diagnóstico |
|:---:|---|---|---|
| **1** | `NRO` | Correlativo (`$cont`) | Número secuencial de fila procesada. |
| **2** | `NOMBRE` | `nom_edificio` | Nombre del predio o condominio evaluado. |
| **3** | `TIPO PROYECTO` | `tipo_proyecto` | Modalidad de despliegue solicitada. |
| **4** | `COD EDIFICIO` | `cod_edificio` | Código catastral del edificio. |
| **5** | `UIP` | `uip` | Unidad Inmobiliaria Predial. |
| **6** | `DIRECCION` | `direccion` | Dirección física de campo. |
| **7** | `ZONA2` | `zona2` | Zona geográfica de atención. |
| **8** | `ITEMPLAN` | `itemplan` | Código Itemplan vinculado. |
| **9** | `LONGITUD` | `longitud` | Coordenada X (WGS84) procesada. |
| **10** | `LATITUD` | `latitud` | Coordenada Y (WGS84) procesada. |
| **11** | `DISTRITO` | `distrito` | Distrito oficial obtenido tras intersección espacial distrital. |
| **12** | `CODIGO AREA CTO.` | `codigoAreaCto` | Código de área de cobertura CTO (`AICODAI`). |
| **13** | `CODIGO DIVICAU` | `codigoDivicau` | Código de zona de cable de alimentación Divicau (`COD_PLA`). |
| **14** | `CODIGO OLT` | `codigoOlt` | Código de central o cabecera OLT de servicio (`CO_NOD`). |
| **15** | `HORIZONTAL` | `codigoTipoH` | Presencia de red FTTH horizontal existente (`SI` / `NO`). |
| **16** | `VERTICAL` | `codigoTipoV` | Presencia de red FTTH vertical en edificio (`SI` / `NO`). |
| **17** | `CODIGO NODO` | `codigoNodo` | Código de nodo de distribución troncal (`CO_NOD`). |
| **18** | `CODIGO TAP` | `codigoTap` | Identificador de derivador TAP (`AICODAI`). |
| **19** | `CODIGO TROBA` | `codigoTroba` | Código de troba de acceso (`COD_PLA`). |
| **20** | `CODIGO TROBA PANGEACO`| `trobaPan` | Código de troba asignada en huella PangeaCo. |
| **21** | `CODIGO DIVICAU PANGEACO`| `divicauPan` | Código Divicau de red neutra PangeaCo (`DIVICAU`). |
| **22** | `RESPUESTA` | `respuesta` | Dictamen de negocio: `"NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."` o conforme (vacío). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Visualización Interactiva y Activación de Capas GIS (`#mdlFiltrar`)
1. **Acceso Inicial:** El operador ingresa a la consola de cobertura. El sistema valida el árbol de permisos confirmando el Permiso DB `377`.
2. **Carga del Mapa Base:** Se inicializa el contenedor Google Maps `#divMapCoordenadas` centrado en coordenadas metropolitanas, habilitando el buscador de direcciones `#pac-input`.
3. **Apertura del Modal de Filtros:** El usuario acciona el botón flotante circular (`#menu_open`), seleccionando la opción *"Filtrar"* (`openModalFiltrar()`), desplegando la ventana modal `#mdlFiltrar`.
4. **Activación de Capas Cartográficas:** Marca las casillas correspondientes a las capas de interés (valores `1` al `10`). Cada selección solicita al servidor la geometría espacial asociada al tipo de capa elegido.
5. **Renderizado de Geometrías:** El servidor resuelve los vectores de coordenadas GeoJSON/KMZ y el visor dibuja los polígonos perimetrales correspondientes sobre el mapa.

### Modalidad 2: Extractor y Diagnóstico Masivo por Archivo Excel
1. **Preparación y Descarga:** El operador puede descargar la plantilla oficial `ejemplo_cobertura.xlsx` desde el enlace disponible en pantalla. El archivo contiene 13 columnas mandatorias sin fórmulas en las celdas de coordenadas.
2. **Carga del Archivo:** En el formulario `#import_form`, adjunta el archivo en `#fileArchivo` y presiona el botón *"Aceptar"* (`button[name='import']`).
3. **Control Visual del Progreso:** El frontend eleva el indicador visual de progreso (`#valuePieTab2`) de 0% a 40% y despliega el mensaje de espera, transmitiendo el archivo de predios para su evaluación cartográfica en el servidor.
4. **Procesamiento Algorítmico Backend:**
   - Valida la existencia de sesión activa del usuario.
   - Lee el archivo mediante utilitarios de hoja de cálculo desde la fila 2.
   - Si el archivo carece de registros con coordenadas válidas, interrumpe con `MSG-FIJ-055A`.
   - Por cada fila con coordenadas (`latitud`, `longitud`), evalúa los límites distritales:
     - Si la coordenada cae fuera del perímetro distrital nacional, fija en la columna `RESPUESTA` el texto `"NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."` (`MSG-FIJ-055B`).
     - Si intersecta con un distrito válido, resuelve secuencialmente las entidades de red:
       * Área CTO: Recupera el código de área CTO (`AICODAI`).
       * Área Divicau: Recupera el código de Divicau (`COD_PLA`).
       * Área OLT: Recupera el código OLT (`CO_NOD`).
       * Factibilidad Horizontal: Asigna `'SI'` o `'NO'`.
       * Factibilidad Vertical: Asigna `'SI'` o `'NO'`.
       * Área Nodo: Recupera el código de nodo (`CO_NOD`).
       * Área TAP: Recupera el código TAP (`AICODAI`).
       * Área Troba: Recupera el código de troba (`COD_PLA`).
       * Cobertura PangeaCo: Recupera el código Divicau PangeaCo (`DIVICAU`).
5. **Despliegue y Marcación Cartográfica:**
   - Eleva el indicador visual al 100% y cierra el cuadro de espera.
   - Inyecta el contenido de la grilla `#tbPlanObra` (22 columnas) dentro del contenedor `#contTablaRespuesta`.
   - Inicializa el componente de visualización tabular con opciones de ordenamiento y exportación.
   - Inserta marcadores cartográficos distinguiendo edificios e infraestructura terminal de CTO, vinculando ventanas de información contextual al hacer clic sobre cada elemento.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_ACCESO["Fase 1: Acceso a Consola de Cobertura CV y Red Neutra"]
        A["🟢 Inicio: Acceso a Consola de Cobertura CV"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C["Cargar Consola con Visor Cartográfico Google Maps"]
        C --> D{"❓ ¿Qué operación requiere ejecutar el Gestor de Obra?"}
    end

    subgraph SUB_INTERACTIVO["Fase 2: Visualización y Filtrado de Capas GIS (#mdlFiltrar)"]
        D -- "Inspección Cartográfica" --> E["Clic en Botón Flotante para Abrir Filtro de Capas"]
        E --> F["Seleccionar Casilla de Capa Cartográfica (1 al 10)"]
        F --> G["Solicitar Geometrías Vectoriales de la Capa Seleccionada"]
        G --> H["Recuperar Polígonos y Delimitaciones Espaciales"]
        H --> I["Dibujar Polígonos Vectoriales sobre el Mapa Interactivo"]
        I --> J["Uso opcional de Buscador de Direcciones Google Places"]
    end

    subgraph SUB_MASIVO["Fase 3: Diagnóstico Masivo por Lote Excel"]
        D -- "Diagnóstico Masivo de Predios" --> K["Descargar Plantilla Oficial de Cobertura (13 Columnas)"]
        K --> L["Adjuntar Archivo de Predios y Presionar Aceptar"]
        L --> M["UI actualiza Indicador al 40% y despliega Mensaje de Espera"]
        M --> N["Transmitir Archivo para Evaluación Espacial Punto-en-Polígono"]
        N --> O["Iterar Filas desde Fila 2 y Parsear Coordenadas WGS84"]
        O --> P["Evaluar Pertenencia Espacial en Límites Distritales"]
        P --> Q{"❓ ¿Punto dentro de límites distritales nacionales?"}
        Q -- No --> R["Asignar RESPUESTA: NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES"]
        Q -- Sí --> S["Resolver Códigos: Área CTO, Divicau, OLT, Nodo, Troba, PangeaCo y H/V FTTH"]
        R --> T["Consolidar Grilla de Diagnóstico #tbPlanObra (22 Columnas)"]
        S --> T
        T --> U["UI actualiza Indicador al 100% e inyecta Grilla de Resultados"]
        U --> V["Renderizar Marcadores de Edificio y Terminales CTO en Mapa"]
    end

    J --> W["🔴 Fin de Visualización Cartográfica"]
    V --> X["🔴 Fin de Diagnóstico Masivo de Cobertura"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra (ID: 92)
    participant UI as Consola Web (/getRobotPanWebPo)
    participant Ctr as Controlador de Cobertura CV
    participant MapLib as Motor Espacial y Capas Cartográficas
    participant MapsAPI as API de Mapas

    Gestor->>UI: 1. Ingresa a la consola de cobertura y red neutra
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr-->>UI: 3. Renderiza vista interactiva con mapa inicializado

    alt Modalidad A: Activación Dinámica de Capas GIS
        Gestor->>UI: 4. Abre modal de filtros y selecciona capa cartográfica
        UI->>Ctr: 5. Solicitar geometrías vectoriales de la capa elegida
        Ctr->>MapLib: 6. Extraer coordenadas poligonales de la capa
        MapLib-->>Ctr: 7. Retorna delimitaciones vectoriales
        Ctr-->>UI: 8. Entrega capas geométricas estructuradas
        UI->>MapsAPI: 9. Dibujar polígonos perimetrales sobre el visor
        MapsAPI-->>Gestor: 10. Despliega capas cromáticas perimetrales en mapa
    else Modalidad B: Carga y Diagnóstico Masivo por Archivo Excel
        Gestor->>UI: 11. Adjunta archivo Excel de 13 columnas y pulsa "Aceptar"
        UI->>UI: 12. Actualiza indicador visual al 40% y muestra espera
        UI->>Ctr: 13. Transmitir archivo para procesamiento de cobertura
        loop Por cada fila del Excel (fila 2 a N)
            Ctr->>MapLib: 14. Evaluar intersección distrital de coordenadas
            MapLib-->>Ctr: 15. Retorna departamento, provincia y distrito
            alt Si punto interseca con distrito válido
                Ctr->>MapLib: 16. Evaluar CTO, Divicau, OLT, Nodos, Troba y PangeaCo
                MapLib-->>Ctr: 17. Retorna códigos espaciales de infraestructura
            else Si punto cae fuera de territorio nacional
                Ctr->>Ctr: 18. Fija RESPUESTA = "NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."
            end
        end
        Ctr->>Ctr: 19. Generar grilla de diagnóstico de 22 columnas
        Ctr-->>UI: 20. Retorna dataset de diagnóstico y marcadores cartográficos
        UI->>UI: 21. Actualiza indicador visual al 100% e inyecta grilla
        UI->>MapsAPI: 22. Inyectar marcadores de edificios y terminales CTO
        UI-->>Gestor: 23. Despliega tabla de diagnóstico y marcadores en mapa
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Contenedor Mapa** | `#divMapCoordenadas` | Mapa Interactivo | Google Maps JavaScript API | Canvas interactivo donde se renderizan polígonos y marcadores. |
| **Buscador de Lugares** | `#pac-input` | Input Texto Autocomplete | Google Places Autocomplete API | Permite centrar el visor mediante direcciones y nombres de vías. |
| **Botón Menú Flotante** | `#menu_open` | Checkbox Toggle | `<input type="checkbox" id="menu_open">` | Despliega menú contextual de accesos directos circulares en pantalla. |
| **Botón de Filtro** | `a[onclick*='openModalFiltrar']` | Botón Acción | `onclick="openModalFiltrar()"` | Abre la ventana modal `#mdlFiltrar`. |
| **Modal de Filtros** | `#mdlFiltrar` | Ventana Modal | Formulario `#formFiltrar` | Contiene las 10 casillas independientes (`flgTipo: 1..10`). |
| **Enlace Plantilla** | `a[href*='ejemplo_cobertura.xlsx']` | Enlace Descarga | Ruta de archivo oficial | Permite descargar la plantilla oficial con las 13 columnas mandatorias. |
| **Widget EasyPieChart** | `#valuePieTab2` (`#contProgres`) | Gráfico Dinámico | Indicador visual de progreso | Muestra progreso visual (0% inicial, 40% al enviar, 100% al completar). |
| **Input File Excel** | `#fileArchivo` | Input File | Atributo `accept=".xls, .xlsx"` | Selector de archivo con restricción obligatoria de formato Excel. |
| **Botón Aceptar** | `button[name='import']` | Botón Submit | Formulario `#import_form` | Transmite la planilla de predios para su evaluación geoespacial en el servidor. |
| **Contenedor Grilla** | `#contTablaRespuesta` | Div Dinámico | Inyección DOM | Recibe el bloque estructurado de la tabla de resultados. |
| **Grilla de Diagnóstico** | `#tbPlanObra` | Tabla Dinámica DataTables | Componente tabular de datos | Despliega 22 columnas con opciones de ordenamiento y exportación. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario caducada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo de importación | `"La sesión a expirado, recargue la página"` |
| **Archivo Excel sin datos o vacío** | `MSG-FIJ-055A` | `Planilla sin datos` | Validación de Entrada / Gestor | Bloqueo de transacción | `"No ingreso ningun dato, verificar que la información este correcta."` |
| **Coordenada fuera de límites distritales** | `MSG-FIJ-055B` | `Punto fuera de huella` | Validación Geoespacial / GIS | Marcado en grilla | `"NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."` |
| **Fila sin coordenadas Lat/Lng** | `MSG-FIJ-035` | `Georreferencia ausente` | Calidad de Datos / Catastro | Omisión de fila | Omite el cálculo espacial y pasa a la siguiente fila del Excel |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la consola de cobertura y a las operaciones de superposición de capas y diagnóstico masivo requiere contar con el Permiso DB `377` (`Cobertura CV`), dependiente de Crecimiento Vertical (**Nodo Padre DB: 233**).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda carga y consulta de diagnóstico valida la existencia de sesión activa de usuario antes de procesar cálculos cartográficos.
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** Aplica a la prospección y factibilidad de obras del proyecto **Cableado de Edificios / Crecimiento Vertical (Proyecto ID: 21)**.
* **`RN-FIJ-035` (Validación Espacial de Huella de Cobertura y Factibilidad FTTH):**
  1. Las coordenadas geográficas deben expresarse bajo el elipsoide WGS84 dentro del territorio nacional peruano.
  2. El punto evaluado debe intersectar con un polígono distrital válido; de lo contrario, se clasifica formalmente como fuera de huella territorial.
  3. Se determina factibilidad afirmativa de fibra óptica si la coordenada se ubica dentro de un polígono de área CTO o cobertura vertical/horizontal activa.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Diagnóstico Geoespacial de Cobertura CV y Verificación de Huella PangeaCo (Robot Web PO) [HU-FIJ-055]
* **Propósito Operativo:** Proveer una plataforma integral de geodiagnóstico y verificación cartográfica para proyectos de Cableado de Edificios (Crecimiento Vertical - CV, Proyecto ID: 21) e infraestructura mayorista PangeaCo, permitiendo tanto la inspección visual interactiva de 10 capas cartográficas KMZ/GeoJSON vectorizadas sobre Google Maps, como la evaluación algorítmica masiva en lote por archivo Excel de 13 columnas mediante intersección espacial punto-en-polígono para determinar límites distritales, áreas CTO, OLT, Divicau, Nodos, Trobas, TAP y presencia horizontal/vertical FTTH con generación de grilla de 22 columnas (`#tbPlanObra`) y marcadores dinámicos.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obra / Despliegue o Validador PQT y Permiso DB `377` (Padre `233`, Módulo `2`). Selección de capa cartográfica (`flgTipo: 1..10`) en `#mdlFiltrar` o archivo Excel estructurado de 13 columnas (`#fileArchivo`) en `#import_form`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Visualización Interactiva y Carga Dinámica de Capas GIS:** Valida la sesión activa y el permiso RBAC `377`. A través del modal de filtros, recibe el selector de capa (1: Límites Distritales, 2: Pangeaco 2022, 3: Area CTO, 4: Area Divicau, 5: Area Olt, 6: Tipo Horizontal, 7: Tipo Vertical, 8: Area Nodo, 9: Area TAP, 10: Area Troba). Resuelve las geometrías vectoriales y las proyecta en el visor cartográfico con estilos perimetrales cromáticos.
  - **Eje 2: Ingesta Masiva de Archivo Excel y Extracción de Coordenadas:** Recibe el formulario multipart con el archivo `.xls`/`.xlsx`. Valida la presencia de datos; si está vacío, interrumpe con `MSG-FIJ-055A`. Procesa desde la fila 2 extrayendo las 13 columnas mandatorias (Fecha, Tipo de Proyecto, Código del Edificio, Nombre del Edificio, UIP, Dirección, Número, Distrito, Zona 2, Proyecto y Cobertura, ItemPlan, Coordenada X2 Longitud WGS84, Coordenada Y3 Latitud WGS84). Si una fila carece de coordenadas, se omite según `MSG-FIJ-035`.
  - **Eje 3: Motor Algorítmico Punto-en-Polígono y Cruce de Factibilidad FTTH:** Para cada par de coordenadas WGS84, evalúa la pertenencia espacial contra las capas cartográficas:
    * Intersección Distrital: Si el punto no interseca con ningún polígono distrital nacional, asigna como respuesta de negocio: `"NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."` (`MSG-FIJ-055B`).
    * En caso afirmativo distrital, evalúa Área CTO (`AICODAI`), Divicau (`COD_PLA`), OLT (`CO_NOD`), Tipo Horizontal FTTH (`SI`/`NO`), Tipo Vertical FTTH (`SI`/`NO`), Área Nodo (`CO_NOD`), Área TAP (`AICODAI`), Área Troba (`COD_PLA`) y Cobertura PangeaCo (`DIVICAU`).
  - **Eje 4: Consolidación Tabular y Renderizado Cartográfico Dinámico:** Construye la grilla estructurada con 22 atributos de salida y genera las colecciones de marcadores en el visor cartográfico distinguiendo visualmente edificios y cajas terminales CTO, habilitando exportación en formatos ofimáticos estándar.
* **Resultado y Efecto de Negocio:** Determinación automatizada, inmediata y fehaciente de la viabilidad técnica y cobertura de fibra óptica para expansiones de Cableado de Edificios y huella PangeaCo, evitando desplazamientos innecesarios a campo y acelerando el diseño de ingeniería.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /getRobotPanWebPo`, `POST /getFiltroArea` y `POST /cargarExcelRobotPanWebPo` en `controllers/cf_robot/C_robot_pangeo_web_po.php`, vista `views/vf_robot/v_robot_pangeo_web_po.php`, utilitarios espaciales `libraries/map_utils/coordenadas_utils.php` y modelo `models/mf_plantaInterna/m_cotizacion_pin_sisego.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Cotizaciones CV (`/regCotizacionMasivo` / `/cotizacion`):** Los códigos de área CTO, OLT y Divicau obtenidos alimentan el pre-diseño y dimensionamiento de costos.
2. **Plataforma Comercial PangeaCo:** Provee el reporte de viabilidad técnica para la comercialización de servicios sobre red mayorista neutra.
3. **Módulo de Búsqueda CV (`/getBusquedaCv`):** Complementa la búsqueda por dirección física con la validación de polígonos de huella.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Activación Exitosa de Capa de Área CTO en el Mapa (Happy Path)
* **Dado que** un Gestor de Obra con Permiso DB `377` accede a la consola de cobertura,
* **Cuando** abre el modal `#mdlFiltrar`, marca la casilla `Area CTO` y solicita la capa,
* **Entonces** el sistema solicita las geometrías de la capa, recupera los polígonos vectoriales de cajas CTO y los dibuja sobre el mapa interactivo.

#### Escenario 2: Diagnóstico Masivo Exitoso de Cobertura con Coordenadas Conformes
* **Dado que** el operador dispone de un archivo Excel con 15 predios ubicados en distritos con cobertura,
* **Cuando** adjunta el archivo en `#fileArchivo` y presiona *"Aceptar"*,
* **Entonces** el sistema eleva el indicador visual al 40%, procesa cada coordenada, resuelve los códigos de área CTO, OLT, Divicau y estado vertical/horizontal, eleva el indicador al 100%, renderiza la tabla `#tbPlanObra` con 22 columnas e inyecta los 15 marcadores de edificio en el mapa.

#### Escenario 3: Detección de Predio Fuera de Límites Distritales
* **Dado que** una fila del archivo Excel contiene coordenadas correspondientes a zona marítima o fuera de delimitación distrital,
* **Cuando** el motor ejecuta la evaluación de pertenencia distrital,
* **Entonces** la fila en la tabla de resultados refleja en la columna `RESPUESTA` el texto literal `"NO SE ENCUENTRA DENTRO DE LOS LIMITES DISTRITALES."`, dejando los códigos de red en blanco.

#### Escenario 4: Bloqueo por Carga de Archivo Vacío
* **Dado que** el archivo cargado no contiene registros con coordenadas válidas,
* **Cuando** el usuario envía el formulario de importación,
* **Entonces** el sistema captura la excepción, bloquea el procesamiento y notifica en pantalla: `"No ingreso ningun dato, verificar que la información este correcta."`.

---
