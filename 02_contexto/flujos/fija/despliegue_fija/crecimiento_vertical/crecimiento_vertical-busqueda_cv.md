---
flow_id: "FL-FIJ-RT-GETBUSQUEDACV"
name: "Flujo Oficial de Búsqueda y Cruce Geográfico CV"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 319
permission_parent_id: 233
module_id: 2
route: "/getBusquedaCv"
legacy_controller: "cf_crecimiento_vertical/C_busqueda_cv"
legacy_view: "vf_crecimiento_vertical/v_busqueda_cv"
legacy_model: "mf_utils/m_utils"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-054"
participants:
  - "GESTOR COMERCIAL / DESPLIEGUE (ID: 92)"
  - "SUPERVISOR EECC / CAMPO (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-008"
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
  route: "/getBusquedaCv"
  controller: "{'name': 'C_busqueda_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_busqueda_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_busqueda_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['getBusquedaItemsCV', 'getDataBusquedaCodigo', 'getDataBusquedaMasivaCodigo', 'getTablaBusquedaMasiva', 'getTablaRegistroBusqueda', 'index', 'tablaBusqueda'], 'post_inputs': ['codigoBusq'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession', 'zonasSession'], 'libraries_loaded': ['excel', 'lib_utils', 'zip'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table', 'tbBusquedaMasiva', 'tb_busqueda'], 'dynamic_table_columns': ['NRO', 'CODIGO BUSQ.', 'CANALES', 'NOM. SUPERVISOR', 'NOM. GESTOR DNI', 'CONTACTO TDP', 'COD. EDIFICIO', 'NOM. EDIFICIO', 'LATITUD', 'LONGITUD', 'DIRECCIÓN', 'ITEMPLAN', 'ESTADO', 'FECHA PRELIQUIDACIÓN', 'DISTANCIA', 'TIPO PROY.', 'SITUACIÓN', 'LATITUD ITEMPLAN', 'LONGITUD ITEMPLAN', 'LONGITUD COMERCIANTE', 'LATITUD COMERCIANTE', 'DIRECCIÓN CV', 'DIRECCIÓN COMERCIANTE', 'LATITUD ITEM', 'LONGITUD ITEM'], 'dynamic_onclick_events': [], 'dynamic_data_attributes': []}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:40:49'}"
  method: "getBusquedaCv"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_busqueda_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_busqueda_cv.php', 'encoding': 'UTF-8', 'modals': [], 'forms': ['import_form', 'import_form_3'], 'tables': ['data-table', 'tbBusquedaMasiva', 'tb_busqueda'], 'inputs': ['codigoBusqueda', 'fileExcelKit', 'fileExcelMasivo', 'import'], 'ajax_endpoints': ['getBusquedaItemsCV', 'getDataBusquedaCodigo', 'getDataBusquedaMasivaCodigo'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_busqueda_cv.md', 'updated_at': '2026-10-19 22:40:51'}]
---

# Flujo Oficial de Búsqueda y Cruce Geográfico CV (`/getBusquedaCv`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBUSQUEDACV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_busqueda_cv.php`  
> **Permiso ID:** `319` (`Búsqueda CV`, Padre: `233`, Módulo: `2`) | **Ruta:** `/getBusquedaCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-054`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-008`, `RN-FIJ-035`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la ingesta masiva de solicitudes de prospección inmobiliaria, la generación de códigos correlativos de búsqueda (`CV-YYYY-MM-XXXXXXX`) y la ejecución del motor de proximidad trigonométrica (fórmula de Haversine) para identificar coincidencias geográficas de obras de **Cableado de Edificios (Crecimiento Vertical - CV)** en un radio de hasta **100 metros** respecto a las coordenadas del predio consultado.

A través de la consola operativa, el Gestor Comercial, el Administrador de Catastro CV y el Analista de Despliegue operan tres capacidades funcionales organizadas por pestañas:
1. **Pestaña 1 (REGISTRO):** Carga masiva mediante archivo Excel de 27 columnas (`modelo_busqueda_cv.xlsx`) conteniendo datos del canal de ventas, supervisor, gestor comercial, características físicas del edificio (pisos, bloques, departamentos), contacto y coordenadas geográficas (Lat/Lng WGS84). Por cada fila válida se genera un código único en `busqueda_cv` y se despliega la grilla de control `#data-table`.
2. **Pestaña 2 (BÚSQUEDA INDIVIDUAL):** Consulta puntual por código de búsqueda (`#codigoBusqueda`). Ejecuta el cruce espacial de Haversine contra las obras del proyecto **Cableado de Edificios / Crecimiento Vertical (`idProyecto: 21`)** a una distancia métrica $\le 100\text{ m}$, clasificando el predio según su proximidad y estado operativo de obra:
   - Obra a $\le 20\text{ m}$ y en fase activa de verticalización (**Diseño [2], En Obra [3], En Licencia [19] o En Aprobación [20]**): Clasificación `"EDIFICIO EN CONSTRUCCION"`.
   - Obra a $\le 20\text{ m}$ con obra culminada o en otro estado activo (**Pre Liquidado [9], Certificado [23], Terminado [4] o Cerrado [5] con liquidación**): Clasificación `"EDIFICIO IMPLEMENTADO"`.
   - Obra entre $21\text{ m}$ y $100\text{ m}$ en fase activa (**Diseño [2], En Obra [3], En Licencia [19] o En Aprobación [20]**): Clasificación `"POSIBLE EDIFICIO EN CONSTRUCCION"`.
   - Obra entre $21\text{ m}$ y $100\text{ m}$ en obra culminada/operativa: Clasificación `"POSIBLE EDIFICIO IMPLEMENTADO"`.
3. **Pestaña 3 (BÚSQUEDA MASIVA):** Carga masiva en lote de múltiples códigos de búsqueda mediante plantilla Excel (`modelo_codigo_masivo_cv.xlsx`), consolidando el reporte tabular `#tbBusquedaMasiva` con distancias métricas, direcciones de catastro y comerciantes B2B asociados.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor Comercial / Despliegue (ID: 92) | Supervisor EECC / Campo (ID: 91) | Validador PQT (ID: 51) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Búsqueda** | **A / R** | C | I | **S** (Valida Permiso DB 319 y renderiza pestañas) |
| **2. Ingesta Masiva de Solicitudes de Predios** | **A / R** | C | I | **R** (Parsea 27 columnas, genera correlativo inmutable e inserta en prospección) |
| **3. Cruce Espacial Individual de Proximidad** | **A / R** | **R** | I | **S** (Ejecuta algoritmo Haversine hasta 100 metros sobre el plan de obra) |
| **4. Cruce Espacial Masivo por Lote** | **A / R** | **R** | I | **S** (Procesa archivo de códigos y consolida grilla de coincidencias) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** El usuario debe poseer una sesión activa y contar con el **Permiso DB ID: 319** (`Búsqueda CV`, dependiente del nodo padre `233 - C. Vertical`, Módulo Paquetizado).
2. **Estructura Oficial de Ingesta:** Para la carga de prospección, el archivo debe cumplir la estructura oficial de 27 columnas sin fórmulas activas en las celdas de Latitud y Longitud.
3. **Georreferenciación WGS84 (`RN-FIJ-035`):** Las coordenadas deben corresponder al elipsoide WGS84 dentro del territorio nacional peruano.

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Código / Nombre del Proyecto | Descripción Operativa de Negocio |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CRECIMIENTO VERTICAL)** | Despliegue de infraestructura de red de fibra óptica vertical en edificios residenciales y corporativos (MDU). |

#### Catálogo de Estados del Itemplan en Cruce Espacial
| ID Estado | Nombre de Estado (`estadoPlan`) | Rol en el Algoritmo Espacial | Interpretación de Negocio |
|---|---|---|---|
| **2** | **Diseño** | Fase En Construcción / Activa | Obra en etapa de elaboración/aprobación de ingeniería de detalle. |
| **3** | **En Obra** | Fase En Construcción / Activa | Obra civil y tendido de cableado vertical en ejecución física de campo. |
| **19** | **En Licencia** | Fase En Construcción / Activa | Tramitación de permisos y anuencias municipales o de administración del edificio. |
| **20** | **En Aprobación** | Fase En Construcción / Activa | Validación presupuestal y técnica previa al inicio constructivo. |
| **4** | **Terminado** | Condicionado a Liquidación | Obra finalizada físicamente; solo evaluada si posee fecha de pre-liquidación (`fechaPreLiquidacion`). |
| **5** | **Cerrado** | Condicionado a Liquidación | Obra administrativamente concluida con pre-liquidación registrada. |
| **9** | **Pre Liquidado** | Fase Implementada | Obra concluida con infraestructura lista y en proceso de cierre de valorizaciones. |
| **23** | **Certificado** | Fase Implementada | Infraestructura auditada y aceptada formalmente por calidad de red. |

#### Catálogo de Estados Excluidos de la Evaluación (`idEstadoPlan NOT IN`)
Para evitar falsos positivos o vincular predios con proyectos fallidos o preliminares, el motor espacial descarta estrictamente:
* **Pre Diseño (`1`)** y **Pre Registro (`8`)**: Ideas o registros sin expediente técnico formal.
* **Cancelado (`6`)** y **Trunco (`10`)**: Obras abortadas por inviabilidad técnica o comercial.
* **Suspendido (`18`)**: Obras detenidas temporalmente por controversias vecinales o de permisos.
* **En Certificación (`22`)**: Estado transitorio contable sin habilitación operativa final.
* **Terminado sin liquidación (`4` sin `fechaPreLiquidacion`)**: Registros sin confirmación de culminación real.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Pestaña REGISTRO - Ingesta Masiva de Predios (`#tab_registro`)
1. **Acceso y Preparación:** El operador ingresa a la pestaña *REGISTRO*. Opcionalmente descarga la plantilla oficial `modelo_busqueda_cv.xlsx`.
2. **Carga del Archivo:** Selecciona el archivo en `#fileExcelKit` y envía el formulario `#import_form`.
3. **Procesamiento de Ingesta:**
   - Valida la sesión activa del usuario.
   - Extrae las 27 columnas de negocio: fecha envío, canales, nombres, tipo de proyecto, datos estructurales (bloques, pisos, departamentos, habitados, clientes interesados), dirección, longitud, latitud, distrito, zona, tecnología actual, áreas comunes, competencia y contactos.
   - Por cada fila con coordenadas válidas, genera el código correlativo oficial (ej. `CV-2026-10-854012`).
   - Registra la prospección en la base de datos vinculando los atributos del predio.
4. **Respuesta Visual:** El sistema actualiza el gráfico interactivo de progreso de 0% a 100% y renderiza el dataset de registros procesados en la grilla `#data-table` (`#tbRobotCv`).

### Modalidad 2: Pestaña BÚSQUEDA INDIVIDUAL - Cruce de Proximidad Haversine (`#tab_busqueda`)
1. **Captura de Código:** El operador navega a la pestaña *BÚSQUEDA INDIVIDUAL* e ingresa en `#codigoBusqueda` un código previamente generado (ej. `CV-2026-10-854012`).
2. **Disparo de Consulta:** Presiona el botón *"Buscar"*, ejecutando la búsqueda individual.
3. **Cálculo Espacial de Proximidad:**
   - El motor recupera la latitud y longitud del predio desde la entidad de prospección.
   - Aplica la fórmula trigonométrica de Haversine cruzando con todos los proyectos activos de Cableado de Edificios / Crecimiento Vertical (Proyecto 21):
     $$\text{distancia} = 6\,371\,000 \times \text{atan2}\left(\sqrt{a},\, b\right)$$
   - Filtra exclusivamente las obras a una distancia métrica menor o igual a 100 metros.
   - Tipifica la situación del predio evaluando la distancia métrica y el estado operativo de la obra:
     - Si $\text{distancia} \le 20\text{ m}$ y el estado de la obra está en fase constructiva activa (**Diseño [2], En Obra [3], En Licencia [19] o En Aprobación [20]**) $\rightarrow$ `"EDIFICIO EN CONSTRUCCION"`.
     - Si $\text{distancia} \le 20\text{ m}$ y el estado de la obra es operativo/liquidado (**Pre Liquidado [9], Certificado [23], Terminado [4] o Cerrado [5]**) $\rightarrow$ `"EDIFICIO IMPLEMENTADO"`.
     - Si $20\text{ m} < \text{distancia} \le 100\text{ m}$ y la obra está en fase constructiva activa (**Diseño [2], En Obra [3], En Licencia [19] o En Aprobación [20]**) $\rightarrow$ `"POSIBLE EDIFICIO EN CONSTRUCCION"`.
     - Si $20\text{ m} < \text{distancia} \le 100\text{ m}$ con obra operativa/liquidada $\rightarrow$ `"POSIBLE EDIFICIO IMPLEMENTADO"`.
4. **Despliegue Tabular:** Renderiza la tabla `#tb_busqueda` con el Itemplan coincidente, estado de plan, fecha de preliquidación, distancia métrica redondeada, dirección física del edificio y coordenadas del comerciante.

### Modalidad 3: Pestaña BÚSQUEDA MASIVA - Cruce en Lote (`#tab_busqueda_masiva`)
1. **Carga de Archivo de Códigos:** El usuario adjunta en `#fileExcelMasivo` un archivo Excel conteniendo una columna con la lista de códigos de búsqueda (`modelo_codigo_masivo_cv.xlsx`) y envía el formulario `#import_form_3`.
2. **Procesamiento en Lote:**
   - Itera cada fila extrayendo el código de búsqueda.
   - Ejecuta el análisis de proximidad Haversine para cada código recuperando los cruces espaciales dentro de los 100 metros.
   - Consolida los resultados en la estructura de datos tabular.
3. **Despliegue Tabular:** Actualiza el indicador visual de progreso y despliega la grilla consolidada `#tbBusquedaMasiva` en `#contTablaBusquedaMasiva`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_SELECCION["Fase 1: Acceso y Selección de Modalidad de Búsqueda"]
        A["🟢 Inicio: Acceso a Consola de Búsqueda CV"] --> B["Validar Sesión y Permiso RBAC de Crecimiento Vertical"]
        B --> C{"❓ ¿Qué modalidad de operación requiere el Gestor?"}
    end

    subgraph SUB_REGISTRO["Fase 2: Ingesta Masiva de Predios (#tab_registro)"]
        C -- "Carga Masiva de Predios" --> D["Adjuntar Plantilla Excel de 27 columnas"]
        D --> E["Enviar Formulario de Ingesta Masiva"]
        E --> F["Parsear Celdas y Generar Código Correlativo Oficial"]
        F --> G["Registrar Prospección en Base de Datos (Coordenadas WGS84)"]
        G --> H["Actualizar Gráfico de Progreso y Renderizar Grilla de Control"]
    end

    subgraph SUB_INDIVIDUAL["Fase 3: Búsqueda Espacial Individual (#tab_busqueda)"]
        C -- "Consulta Individual" --> I["Ingresar Código de Búsqueda (#codigoBusqueda)"]
        I --> J["Presionar Botón Buscar para Consulta Individual"]
        J --> K["Recuperar Coordenadas Geográficas de la Prospección"]
        K --> L["Ejecutar Cálculo Haversine contra Obras de CV (Proyecto 21)"]
        L --> M{"❓ ¿Distancia <= 100 metros?"}
        M -- No --> N["Sin Coincidencias en Radio de 100m"]
        M -- Sí --> O["Clasificar Situación:<br>En Construcción (Diseño/Obra/Licencia/Aprob.)<br>o Implementado (Liquidado/Certificado)"]
        O --> P["Renderizar Grilla de Coincidencias Espaciales"]
    end

    subgraph SUB_MASIVA["Fase 4: Búsqueda Espacial Masiva (#tab_busqueda_masiva)"]
        C -- "Cruce en Lote de Códigos" --> Q["Adjuntar Plantilla de Códigos de Búsqueda"]
        Q --> R["Enviar Formulario de Procesamiento Masivo"]
        R --> S["Iterar Códigos y Ejecutar Cálculo de Haversine por cada uno"]
        S --> T["Consolidar Grilla Tabular con Cruces Espaciales"]
    end

    H --> U["🔴 Fin del Proceso de Registro"]
    P --> V["🔴 Fin de Búsqueda Individual"]
    N --> V
    T --> W["🔴 Fin de Búsqueda Masiva"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Comercial / Despliegue
    participant UI as Consola Web (/getBusquedaCv)
    participant Ctr as Controlador de Búsqueda CV
    participant Utils as Motor de Utilidades y Geocálculo
    participant DB as Base de Datos

    Gestor->>UI: 1. Ingresa a la consola de búsqueda y cruce geográfico
    UI->>Ctr: 2. Solicitar carga inicial de la consola
    Ctr->>Utils: 3. Purgar registros temporales no consolidados
    Ctr-->>UI: 4. Renderiza consola con las 3 modalidades operativas

    alt Opción A: Registro Masivo de Predios (Pestaña 1)
        Gestor->>UI: 5. Adjunta Excel de 27 columnas y presiona "Registrar"
        UI->>Ctr: 6. Transmitir archivo de prospección para procesamiento
        loop Por cada fila del Excel
            Ctr->>Utils: 7. Generar código correlativo de búsqueda
            Utils->>DB: 8. Obtener correlativo consecutivo por año y mes
            DB-->>Utils: 9. Retorna código correlativo generado
            Ctr->>Utils: 10. Persistir datos del predio y coordenadas
            Utils->>DB: 11. Asentar registro de prospección en base de datos
        end
        Ctr-->>UI: 12. Retorna grilla renderizada de predios ingresados
        UI-->>Gestor: 13. Actualiza indicador de progreso y despliega tabla de control
    else Opción B: Búsqueda Individual por Código (Pestaña 2)
        Gestor->>UI: 14. Ingresa código de búsqueda y pulsa "Buscar"
        UI->>Ctr: 15. Solicitar evaluación de proximidad para el código
        Ctr->>Utils: 16. Ejecutar cruce espacial de Haversine
        Utils->>DB: 17. Consultar obras de CV en radio menor o igual a 100 metros
        DB-->>Utils: 18. Retorna obras coincidentes con distancias métricas
        Utils-->>Ctr: 19. Entrega registros ordenados por distancia ascendente
        Ctr->>Ctr: 20. Clasificar situación operativa y construir grilla
        Ctr-->>UI: 21. Retorna datos estructurados y tabla renderizada
        UI-->>Gestor: 22. Despliega grilla con situación (EN CONSTRUCCIÓN / IMPLEMENTADO)
    else Opción C: Búsqueda Masiva por Lote de Códigos (Pestaña 3)
        Gestor->>UI: 23. Adjunta Excel con lote de códigos y solicita búsqueda
        UI->>Ctr: 24. Transmitir lote de códigos para cruce masivo
        loop Por cada código en el lote
            Ctr->>Utils: 25. Calcular proximidad trigonométrica de Haversine
            Utils->>DB: 26. Consultar obras de CV en radio menor o igual a 100 metros
            DB-->>Utils: 27. Retorna cruce espacial del código
        end
        Ctr->>Ctr: 28. Consolidar reporte de coincidencias espaciales
        Ctr-->>UI: 29. Retorna grilla consolidada de cruces masivos
        UI-->>Gestor: 30. Despliega grilla de resultados con distancias y direcciones
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Pestaña Registro** | `#tab_registro` | Tab Navigation | Panel Pestaña 1 | Despliega formulario de carga masiva de predios. |
| **Input File Predios** | `#fileExcelKit` | Input File | Extensiones `.xls, .xlsx` | Archivo con 27 columnas obligatorias; máx. 40MB. |
| **Widget PieChart P1** | `#valuePieTab2` | Gráfico Dinámico | EasyPieChart | Muestra porcentaje visual de avance de carga (0% a 100%). |
| **Tabla Predios Ingestados**| `#data-table` (`#tbRobotCv`)| Tabla Dinámica | Dataset de predios | Grilla de predios registrados con código correlativo generado. |
| **Pestaña Búsqueda Individual**| `#tab_busqueda` | Tab Navigation | Panel Pestaña 2 | Despliega formulario de consulta por código de prospección. |
| **Input Código Búsqueda** | `#codigoBusqueda` | Input Texto | Formato `CV-YYYY-MM-XXXXXXX` | Código correlativo generado en el registro. |
| **Botón Buscar Individual** | `button[onclick*='getDataBusquedaCodigo']` | Botón Acción | Criterio de búsqueda | Ejecuta la búsqueda de proximidad por código y actualiza la tabla de coincidencias. |
| **Tabla Cruce Individual** | `#tb_busqueda` | Tabla Dinámica | Dataset de proximidad | Despliega Itemplans a $\le 100\text{ m}$ con distancias y situación. |
| **Pestaña Búsqueda Masiva** | `#tab_busqueda_masiva`| Tab Navigation | Panel Pestaña 3 | Despliega formulario de carga masiva de códigos. |
| **Input File Códigos** | `#fileExcelMasivo` | Input File | Extensiones `.xls, .xlsx` | Archivo con lista de códigos de búsqueda. |
| **Widget PieChart P3** | `#valuePieTab3` | Gráfico Dinámico | EasyPieChart | Progreso visual de consulta en lote. |
| **Tabla Cruce Masivo** | `#tbBusquedaMasiva` | Tabla Dinámica | Dataset consolidado | Grilla consolidada de cruces espaciales multi-código. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada en registro** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo de importación | `"La sesión ha expirado, recargue la página"` |
| **Sesión expirada en búsqueda masiva** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo de importación | `"La sesión ha expirado, recargue la página"` |
| **Archivo Excel sin datos o vacío** | `MSG-FIJ-054A` | `Planilla sin datos` | Validación de Entrada / Gestor | Bloqueo de transacción | `"No ingreso ningun dato, verificar que la información este correcta."` |
| **Fallo en generación de código correlativo**| `MSG-FIJ-054B` | `Error en correlativo` | Base de Datos / Secuencia | Omisión de fila | Omite la persistencia de la fila no identificada |
| **Coordenadas Lat/Lng no informadas**| `MSG-FIJ-035` | `Georreferencia incompleta` | Validación Geoespacial / GIS | Omisión de georreferencia | Omite inserción del predio no georreferenciado |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja de búsqueda y a las operaciones de ingesta y cruce espacial exige contar con el Permiso DB `319` (`Búsqueda CV`), dependiente de Crecimiento Vertical (`Padre 233`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda carga de prospección vincula inmutablemente el identificador de usuario (`id_usuario_reg`) y la fecha actual en `busqueda_cv`.
* **`RN-FIJ-001` (Validación de Ítem Plan y Proyecto Operativo):** El motor de cruce espacial evalúa exclusivamente obras activas del proyecto **Cableado de Edificios / Crecimiento Vertical (`idProyecto: 21`)**, excluyendo proyectos de planta externa troncal, obras públicas o mantenimientos de red no verticales.
* **`RN-FIJ-008` (Consolidación y Jerarquía de Predios MDU en Crecimiento Vertical):** La prospección captura la granularidad de departamentos, pisos y bloques para dimensionar la demanda potencial de fibra óptica en el edificio.
* **`RN-FIJ-035` (Geocercado WGS84, Proximidad Haversine y Clasificación por Estados de Obra):**
  1. Las coordenadas geográficas deben expresarse en grados decimales válidos bajo el sistema WGS84 dentro del territorio nacional.
  2. El motor de consulta evalúa un radio de proximidad estricto de **100 metros** ($\text{distancia} \le 100\text{ m}$) respecto al punto consultado.
  3. Toda obra ubicada a $\le 20\text{ metros}$ en fase constructiva activa (**Diseño [2], En Obra [3], En Licencia [19] o En Aprobación [20]**) se tipifica como `"EDIFICIO EN CONSTRUCCION"`.
  4. Toda obra ubicada a $\le 20\text{ metros}$ en estado concluido/operativo (**Pre Liquidado [9], Certificado [23], Terminado [4] o Cerrado [5] con liquidación**) se clasifica como `"EDIFICIO IMPLEMENTADO"`.
  5. Toda obra situada entre $21$ y $100\text{ metros}$ en fase constructiva se clasifica como `"POSIBLE EDIFICIO EN CONSTRUCCION"`, y en estado concluido/operativo como `"POSIBLE EDIFICIO IMPLEMENTADO"`.
  6. Se descartan de la consulta los estados no operativos o preliminares: **Pre Diseño (1), Pre Registro (8), Cancelado (6), Trunco (10), Suspendido (18)** y **En Certificación (22)**.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Prospección Inmobiliaria, Ingesta de Predios y Motor Espacial Haversine CV [HU-FIJ-054]
* **Propósito Operativo:** Proveer una plataforma integral estructurada en 3 modalidades operativas para la gestión comercial y técnica de prospección inmobiliaria en Crecimiento Vertical (Cableado de Edificios - Proyecto 21), permitiendo la ingesta masiva de predios desde plantillas Excel de 27 atributos con asignación de códigos correlativos únicos (`CV-YYYY-MM-XXXXXXX`), la evaluación automatizada de proximidad trigonométrica de Haversine individual en un radio $\le 100\text{ m}$ clasificando la situación del predio según su cercanía ($\le 20\text{ m}$ vs $21-100\text{ m}$) y ciclo de vida de obra en `planobra`, y el procesamiento masivo de consultas espaciales en lote mediante archivo de códigos.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor Comercial / Despliegue y Permiso DB `319`. Archivo Excel estructurado de 27 columnas (`#fileExcelKit`) o código correlativo de búsqueda (`#codigoBusqueda`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Ingesta Masiva y Catalogación Correlativa:** Parsea la matriz de 27 columnas desde la fila 2; para cada fila con coordenadas Lat/Lng WGS84 válidas genera el correlativo inmutable y persiste el registro en `busqueda_cv` vinculando usuario auditor. Actualiza el gráfico de progreso al 100% y despliega `#data-table`.
  - **Eje 2: Motor Espacial Haversine Individual ($\le 100\text{ m}$):** Recupera las coordenadas del código desde `busqueda_cv`. Aplica la fórmula esférica de Haversine contra las obras de Crecimiento Vertical (`Parámetro de Catálogo`) descartando estados no operativos (`1, 8, 6, 10, 22, 18, 4 sin preliquidación`). Filtra registros a $\le 100\text{ m}$ y clasifica la situación:
    * Distancia $\le 20\text{ m}$ + estado en fase activa (`2, 3, 19, 20`) $\rightarrow$ `"EDIFICIO EN CONSTRUCCION"`.
    * Distancia $\le 20\text{ m}$ + estado operativo/liquidado (`9, 23, 4, 5`) $\rightarrow$ `"EDIFICIO IMPLEMENTADO"`.
    * Distancia $21-100\text{ m}$ + estado en fase activa $\rightarrow$ `"POSIBLE EDIFICIO EN CONSTRUCCION"`.
    * Distancia $21-100\text{ m}$ + estado operativo/liquidado $\rightarrow$ `"POSIBLE EDIFICIO IMPLEMENTADO"`.
    Renderiza la grilla `#tb_busqueda` con distancias métricas y direcciones de catastro.
  - **Eje 3: Cruce Espacial Masivo en Lote:** Procesa archivos de lista de códigos (`#fileExcelMasivo`), ejecutando en bucle optimizado el análisis de proximidad Haversine y consolidando la grilla `#tbBusquedaMasiva` con los cruces espaciales acumulados.
* **Resultado y Efecto de Negocio:** Diagnóstico inmediato de viabilidad técnica y cobertura de fibra óptica para predios prospectados, acelerando el ciclo de ventas B2B y evitando duplicidades de proyectos.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /getBusquedaCv`, `POST /getBusquedaItemsCV`, `POST /getDataBusquedaCodigo` y `POST /getDataBusquedaMasivaCodigo` en `controllers/cf_crecimiento_vertical/C_busqueda_cv.php`, vista `views/vf_crecimiento_vertical/v_busqueda_cv.php` y modelo `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Registro de Itemplan CV (`/regIPMCVIntegral` / `/registro_masivo_cv`):** Si la búsqueda arroja ausencia de cobertura o confirma un nuevo predio sin obra previa, habilita la creación de un nuevo Itemplan.
2. **Plataforma Comercial B2B:** Provee certeza técnica inmediata al equipo de ventas sobre si un edificio cuenta con facilidades de fibra óptica construidas o requiere nuevo proyecto.
3. **Módulo de Robot Pangeo (`/coberturaCV`):** Se integra con los robots de verificación de huella para automatizar la prospección masiva de expedientes.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Ingesta Exitosa de Archivo de Predios (Happy Path)**
  * **Dado que** un Gestor Comercial con Permiso DB `319` accede a la pestaña *REGISTRO*,
  * **Cuando** adjunta un archivo Excel con 10 predios válidos y presiona *"Registrar"*,
  * **Entonces** el sistema valida las coordenadas, genera 10 códigos correlativos `CV-2026-10-XXXXXXX`, persiste los registros en `busqueda_cv`, actualiza el gráfico de progreso al 100% y despliega la grilla `#data-table` con las filas procesadas.

* **Escenario 2: Identificación de Edificio Existente a Menos de 20 Metros**
  * **Dado que** un predio registrado cuenta con coordenadas situadas a 12 metros de una obra en estado `Terminado (4)` con pre-liquidación o `Pre Liquidado (9)`,
  * **Cuando** el usuario consulta su código en la pestaña *BÚSQUEDA INDIVIDUAL*,
  * **Entonces** el sistema ejecuta el cruce Haversine y despliega la fila en `#tb_busqueda` indicando distancia `"12"`, estado `"TERMINADO"` o `"PRE LIQUIDADO"` y Situación `"EDIFICIO IMPLEMENTADO"`.

* **Escenario 3: Identificación de Posible Edificio en Construcción entre 21m y 100m**
  * **Dado que** las coordenadas del predio distan 65 metros de un Itemplan en estado `En Obra (3)` o `Diseño (2)`,
  * **Cuando** el usuario ejecuta la búsqueda por código,
  * **Entonces** la grilla `#tb_busqueda` refleja la distancia `"65"`, estado `"EN OBRA"` y clasifica la situación como `"POSIBLE EDIFICIO EN CONSTRUCCION"`.

* **Escenario 4: Cruce Masivo de Códigos mediante Excel**
  * **Dado que** el analista dispone de un Excel con 25 códigos de búsqueda,
  * **Cuando** sube el archivo en la pestaña *BÚSQUEDA MASIVA* y presiona *"Buscar"*,
  * **Entonces** el sistema procesa el lote de consultas, calcula las distancias métricas de cada código y renderiza la grilla `#tbBusquedaMasiva` con los cruces espaciales consolidados.

---
