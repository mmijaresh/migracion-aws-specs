---
flow_id: "FL-FIJ-RT-GETPRUEBAGOOGLEMAPS"
name: "Consola de Simulación Cartográfica y Evaluación de Pre-Diseño"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getPruebaGoogleMaps"
  permission_db_id: 395
  controller: "controllers/C_prueba_google_maps.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-006"
---

# Consola de Simulación Cartográfica y Evaluación de Pre-Diseño (`getPruebaGoogleMaps`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETPRUEBAGOOGLEMAPS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/C_prueba_google_maps.php`  
> **Permiso ID:** `395` | **Ruta:** `getPruebaGoogleMaps`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-006`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Gobernar la interacción funcional y las validaciones de negocio en la consola de **Simulación Cartográfica y Evaluación de Pre-Diseño** (`getPruebaGoogleMaps`). Este módulo permite a los ingenieros de pre-diseño y gestores de obra simular la viabilidad técnica, trazar la ruta óptima de tendido de fibra óptica hacia facilidades técnicas (Cajas Terminales Ópticas - CTO, Centrales MDF y Nodos EBC), computar penalidades por distancia geográfica, superponer capas cartográficas vectoriales KMZ/KML de restricciones normativas (zonas arqueológicas protegidas, avenidas metropolitanas, distritos con moratoria municipal y áreas naturales reservadas) y estructurar el expediente preliminar de ingeniería para el dimensionamiento del presupuesto y cotización del cliente.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Diseñador / Ingeniero de Pre-Diseño | Gestor de Obra | Validador Técnico PQT | HubLean Core (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Autenticación y Carga de Consola Cartográfica** | **A / R** | C | I | **S** (Valida Permiso DB 395) |
| **2. Búsqueda y Precarga de Clúster / Obra** | **A / R** | C | I | **S** (Consulta parámetros geográficos) |
| **3. Simulación de Ruta Óptima y Cálculo de Metrados** | **A / R** | C | C | **S** (Ejecuta algoritmo de distancia y nodos) |
| **4. Superposición y Validación de Capas Restrictivas KMZ** | **A / R** | C | C | **S** (Calcula cruces con capas protegidas) |
| **5. Consolidación de Costos y Emisión de Expediente KML** | **A / R** | **A** | C | **S** (Genera expediente descargable) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Credenciales y Rol Activo:** El operador debe contar con una sesión válida y perfil autorizado con acceso al permiso DB `395` (`Pre-Diseño`).
2. **Georreferenciación Válida:** Las coordenadas geográficas ingresadas (Latitud/Longitud) deben situarse estrictamente dentro del territorio nacional peruano.
3. **Parámetros Comerciales:** Para simulaciones de cotización, debe suministrarse la Clasificación del cliente (`clasificacion`) y el Tipo de Cliente (`tipo_cliente`), así como el Subproyecto técnico asociado.

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas del Dominio Fija
El análisis y viabilidad evaluado en la fase de pre-diseño determina los requerimientos técnicos y materiales para las estaciones operativas del despliegue:

| N° | Estación Operativa | Denominación Oficial | Ámbito Operativo / Alcance Técnico |
|:---:|---|---|---|
| 01 | **1. Pre Diseño** | `DISEÑO` | Ingeniería preliminar, simulación cartográfica y expediente técnico |
| 02 | **2. Coaxial** | `COAXIAL` | Red Coaxial HFC (tendido, amplificadores y divisores) |
| 03 | **3. Solicitud OC Coaxial** | `OC COAXIAL` | Solicitud y emisión de Orden de Compra para infraestructura coaxial |
| 04 | **4. Fuente** | `FUENTE` | Alimentación de energía en campo y fuentes de poder |
| 05 | **5. Fibra Óptica** | `FO` | Tendido de cable óptico troncal/distribución y empalmes |
| 06 | **6. Solicitud OC FO** | `OC FO` | Solicitud y emisión de Orden de Compra para fibra óptica |
| 07 | **7. Energía** | `ENERGIA` | Sistemas de fuerza, rectificadores y tableros eléctricos |
| 08 | **8. Multipar** | `MULTIPAR` | Red de cobre tradicional y pares de abonado |
| 09 | **9. Instalación Troba** | `INST. TROBA` | Montaje físico y conexión de nodos ópticos y trobas HFC |
| 10 | **10. Integración Troba** | `INTEGRACION TROBA` | Balanceo, pruebas de portadora y comisionamiento de troba |
| 11 | **11. Planta Interna** | `PIN` | Infraestructura en salas de MDF, ODF y cabeceras centrales |
| 12 | **12. Partida Óptica** | `PART. OPTICA` | Pruebas reflectométricas OTDR y medición de potencia óptica |
| 13 | **13. Última Milla** | `UM` | Acometida final de fibra óptica hacia predio o cliente corporativo |
| 14 | **14. Atención Cliente** | `AT. CLIENTE` | Adecuaciones civiles y canalizaciones interiores de cliente |
| 15 | **15. FO Alimentadora** | `FO_ALIM` | Enlace primario de fibra óptica desde central hacia anillo |
| 16 | **16. FO Distribuidora** | `FO_DIST` | Red de dispersión secundaria hacia terminales de distribución |
| 17 | **17. Distribuidor Óptico** | `ODF` | Bastidores y paneles de conectorización en estación |
| 18 | **18. Retiro de Cable** | `RETIRO_CABLE` | Desmonte y saneamiento de cables coaxiales o cobre en desuso |
| 19 | **19. Ruta Fibra Óptica** | `RUTA FO` | Postería, canalizaciones subterráneas y tendidos aéreos de FO |
| 20 | **20. Gestión Licencias** | `LICENCIA` | Tramitación de permisos municipales y viales ante entidades |
| 21 | **21. Adicionales Extra** | `ADICIONALES_EXTRA` | Obras civiles complementarias y eventos de fuerza mayor |
| 22 | **22. Mantenimiento** | `MANTENIMIENTO` | Intervenciones correctivas y preventivas sobre la red física |
| 23 | **23. Ruta Coaxial** | `RUTA COAX` | Infraestructura de soporte canalizada para tendido coaxial |
| 24 | **24. Transporte** | `TRANSPORTE` | Enlaces metropolitanos de alta capacidad y anillos DWDM |
| 25 | **25. Postería** | `POSTE` | Suministro, plantado y aplomado de postes de concreto o madera |
| 26 | **26. Infraestructura Civil** | `INFRAESTRUCTURA` | Construcción de cámaras de empalme, zanjas y ducterías |
| 27 | **27. Buzón Sin Tapa** | `SIN TAPA` | Regularización y aseguramiento de cámaras subterráneas abiertas |
| 28 | **28. Tapa Dañada** | `TAPA DAÑADA` | Reparación o sustitución de marcos y tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Simulación Geográfica Individual (Modalidad Prediseño y Trazado de Ruta)
1. **Paso 1 (Contextualización e Ingreso de Parámetros):** El diseñador accede a la consola e introduce el Código de Clúster (`cl`) o el Identificador de Obra (`itemplan`). De contar con un expediente en curso, la consola autocompleta la clasificación comercial, el tipo de cliente, las coordenadas geográficas de origen y el subproyecto técnico. De tratarse de un nuevo estudio, el operador introduce manualmente la Latitud y Longitud del punto de atención.
2. **Paso 2 (Exploración de Nodos y Facilidades):** Al accionar la búsqueda, el motor cartográfico ejecuta la identificación espacial de Cajas Terminales Ópticas (CTO) existentes, centrales telefónicas (MDF) y nodos de soporte en un radio geográfico predefinido. Se descartan elementos sin hilos disponibles y se grafican marcadores diferenciados según su capacidad remanente.
3. **Paso 3 (Trazado de Ruta Óptima y Cálculo de Metrados):** El sistema computa la ruta óptima de tendido evaluando la distancia física entre el punto del cliente y la CTO seleccionada. El trazado proyecta las canalizaciones subterráneas y tendidos aéreos requeridos, totalizando los metros lineales proyectados.

### 3.2 Operativa de Superposición de Restricciones Vectoriales (Modalidad Control de Capas KMZ)
1. **Paso 1 (Activación de Capas Normativas):** El operador activa selectivamente en el panel de control lateral las capas geográficas vectoriales: Sitios Arqueológicos, Vías Metropolitanas con restricción municipal de zanja, Distritos Restrictivos y Áreas Naturales Protegidas.
2. **Paso 2 (Análisis de Intersección e Impacto):** El visor evalúa si el vector proyectado de la ruta cruza polígonos de zonas restringidas. De existir intersección con avenidas de alto tránsito o zonas patrimoniales, se alerta al diseñador para el recálculo de costos de canalización o zanja abierta.
3. **Paso 3 (Generación del Expediente KML/KMZ):** Concluida la evaluación técnica, el operador acciona la exportación del expediente geográfico. El sistema compila las polilíneas de ruta, marcadores de nodos y atributos técnicos en un archivo comprimido KML/KMZ apto para descarga y revisión en herramientas SIG corporativas.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Diseñador / Ingeniero de Pre-Diseño"]
        node_start(["Inicio: Acceso a Consola de Simulación Cartográfica"]) --> node_auth{"¿Cuenta con Permiso DB 395 Autorizado?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Ingresar Parámetros: Código Clúster, Clasificación, Tipo Cliente y Coordenadas Geográficas"]
    end

    subgraph sub_robot_coti ["2. Motor de Cotización y Cálculo de Ruta Óptima"]
        node_form --> node_exec_search["Accionar Búsqueda de Nodos y Facilidades Técnicas"]
        node_exec_search --> node_calc["Buscar Nodos Cercanos (EBC, MDF, CTO) y Evaluar Hilos Disponibles"]
        node_calc --> node_route["Calcular Metrado y Trazado de Ruta Óptima de Tendido"]
        node_route --> node_build_view["Consolidar Información de Facilidad Técnica y Metrados"]
    end

    subgraph sub_mapa_capas ["3. Visor Geográfico y Control de Capas KMZ"]
        node_build_view --> node_render_map["Desplegar Trazado de Ruta sobre Mapa Interactivo"]
        node_render_map --> node_layers{"Superponer Capas de Restricción Geográfica (Opcional):"}
        
        node_layers -- "Zonas Arqueológicas" --> node_layer_arq["Activar Capa SITIOS ARQUEOLÓGICOS"]
        node_layers -- "Avenidas Principales" --> node_layer_vias["Activar Capa VÍAS METROPOLITANAS"]
        node_layers -- "Moratoria Municipal" --> node_layer_dist["Activar Capa DISTRITOS RESTRICTIVOS"]
        node_layers -- "Reservas Naturales" --> node_layer_nat["Activar Capa ÁREAS NATURALES"]

        node_layer_arq --> node_export_kml["Generar y Exportar Expediente KML/KMZ de Pre-Diseño"]
        node_layer_vias --> node_export_kml
        node_layer_dist --> node_export_kml
        node_layer_nat --> node_export_kml
        node_export_kml --> node_end(["Fin: Ruta Óptima y Expediente KMZ Generado Exitosamente"])
        node_login --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Diseñador Pre-Diseño
    participant UI as Consola Cartográfica (v_prueba_google_maps)
    participant JS as Motor Cartográfico Cliente (js_pre_diseno.js / js_predise_kmz.js)
    participant C as Orquestador de Pre-Diseño (C_prueba_google_maps)
    participant MAPS as Servicio de Mapas y Cartografía

    U->>UI: Ingresa Código Clúster / Obra y selecciona Buscar
    UI->>C: Solicitar coordenadas y datos de cotización (itemplan, clasificacion, subproyecto)
    C->>C: Evaluar matriz de puntajes y facilidades de red técnica
    C-->>UI: Retornar facilidades técnicas, CTO con hilos disponibles y distancias
    UI->>JS: Inicializar componentes de mapa con origen y destino técnico
    JS->>MAPS: Renderizar polilínea de ruta óptima proyectada
    U->>UI: Activar capas normativas (Sitios Arqueológicos, Vías, Distritos, Áreas Naturales)
    UI->>JS: Cargar coordenadas vectoriales de zonas restringidas
    JS->>MAPS: Superponer polígonos de restricción sobre el visor cartográfico
    U->>JS: Solicitar compilación de expediente cartográfico
    JS->>JS: Estructurar capas, trazados y nodos en formato KML estándar
    JS-->>U: Descarga final de archivo KML/KMZ consolidado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|:---|:---|:---|:---|
| `#txtItemplan` | Input Texto | Identificador de obra en Red Fija | Alfanumérico opcional; permite precargar coordenadas registradas previamente. |
| `#txtCodigoCL` | Input Texto | Código de Clúster de origen | Alfanumérico de clúster técnico; autocompleta parámetros comerciales. |
| `#selectClasificacion` | Dropdown Select | Catálogo de Segmento Comercial | Obligatorio; opciones Corporativo, Negocios, Residencial, Mayorista. |
| `#selectTipoCliente` | Dropdown Select | Catálogo Comercial de Tipo de Cliente | Obligatorio; determina el perfil de servicio y redundancia óptica requerida. |
| `#cmbProyecto` | Dropdown Select | Catálogo de Proyectos (`proyecto`) | Desplegable de macroproyectos de infraestructura en curso. |
| `#cmbSubSimu` | Dropdown Select | Catálogo de Subproyectos (`subproyecto`) | Desplegable filtrado de subproyectos técnicos del dominio. |
| `#inputCoordX1` | Input Numérico | Longitud geográfica en grados decimales | Coordenada X válida; debe pertenecer al ámbito del territorio nacional. |
| `#inputCoordY1` | Input Numérico | Latitud geográfica en grados decimales | Coordenada Y válida; debe pertenecer al ámbito del territorio nacional. |
| `#btnBuscar` | Botón Primario | Disparador de cálculo de ruta | Ejecuta la simulación espacial y trazado vectorial en pantalla. |
| `#inputCto` | Campo de Solo Lectura | Identificador de la Caja Terminal Óptica | Visualiza el identificador de la CTO óptima asignada con capacidad libre. |
| `#h_disponible` | Campo de Solo Lectura | Conteo numérico de hilos libres | Muestra la disponibilidad de hilos ópticos en la facilidad detectada. |
| `#checkSitiosArq` | Checkbox de Control | Capa vectorial KML de Sitios Arqueológicos | Alterna la visibilidad de áreas patrimoniales protegidas por normativa. |
| `#checkViaMetro` | Checkbox de Control | Capa vectorial KML de Vías Metropolitanas | Alterna la visualización de avenidas principales con restricción de obra civil. |
| `#btnExportarKml` | Botón de Acción | Compilación de expediente KML | Empaqueta el trazado vectorial y atributos de ingeniería en un archivo KML descargable. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---:|:---:|:---:|:---|:---|
| Coordenada ingresada fuera del territorio nacional peruano | `MSG-FIJ-001` | `VAL_GEO_NACIONAL` | PRE-DISEÑO | Alerta Modal / Bloqueo | "Debe ingresar una coordenada válida dentro del territorio nacional." |
| Búsqueda de cotización sin seleccionar Clasificación comercial | `MSG-FIJ-002` | `VAL_CLASIF_REQUERIDA` | PRE-DISEÑO | Alerta Modal / Bloqueo | "Seleccionar clasificación, verificar." |
| Consulta de expediente sin código de cotización registrado | `MSG-FIJ-003` | `VAL_COTI_NO_INGRESADA` | PRE-DISEÑO | Alerta Modal / Bloqueo | "Ingresar el código de cotización." |
| No se detectaron facilidades técnicas o CTOs con hilos disponibles en el radio | `MSG-FIJ-004` | `VAL_SIN_FACILIDAD` | PRE-DISEÑO | Advertencia en Visor | "No se encontraron facilidades técnicas con hilos disponibles en el radio de búsqueda." |
| Intento de acceso sin permisos autorizados de simulación cartográfica | `MSG-FIJ-005` | `VAL_ACCESO_DENEGADO` | SEGURIDAD | Redirección Login | "Usuario no autorizado para realizar simulaciones de pre-diseño cartográfico." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** Las simulaciones de pre-diseño constituyen un estudio técnico de viabilidad previo al alta definitiva de la obra; no modifican unilateralmente el estado del expediente hasta la aprobación de la cotización formal.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** El acceso al visor cartográfico y motor de rutas exige validación de identidad y concesión expresa del permiso DB `395` en el perfil del usuario.
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda asociación de coordenadas a un Itemplan existente verifica su vigencia operativa y consistencia de datos de cabecera técnica.
* **RN-FIJ-006 (Validación de Trama Técnica y Factibilidad Óptica):** La factibilidad técnica de la ruta calculada requiere verificar la existencia de hilos libres en la CTO destino y el cumplimiento de distancias máximas permisibles para asegurar niveles adecuados de potencia óptica.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Simulación Cartográfica y Evaluación de Ruta Óptima de Pre-Diseño [HU-FIJ-001]
* **Propósito Operativo:** Proporcionar al diseñador una herramienta geográfica interactiva para calcular distancias, identificar facilidades técnicas (CTO/MDF/EBC) con capacidad disponible y proyectar la ruta óptima de tendido de fibra óptica.
* **Criterios de Entrada:** Coordenadas X/Y georreferenciadas, Código Clúster o Itemplan, Clasificación comercial, Tipo de Cliente y Subproyecto técnico.
* **Lógica de Decisión y Reglas de Negocio:** Validar pertenencia territorial en Perú, evaluar disponibilidad de hilos en nodos cercanos, aplicar penalizaciones de distancia para el trazado vectorial y permitir la superposición de capas normativas de restricción municipal y ambiental.
* **Resultado y Efecto de Negocio:** Despliegue en pantalla del trazado proyectado de red con sus metrados lineales calculados y generación de expediente cartográfico KML/KMZ descargable.
* 📌 *Traza Legacy de Verificación:* Controlador `C_prueba_google_maps.php` (métodos `index`, `getDataCoordObraMaps`, `getDataCotizacionPreDiseno`, `getCTOAllGoogleMaps`, `getPostesMapGoogleMaps`, `getCantidadCanalizados`, `getDatoLicenciaPreDiseno`, `getSimularRobot`), vista `v_prueba_google_maps.php`, scripts `js_pre_diseno.js` y `js_predise_kmz.js`.
