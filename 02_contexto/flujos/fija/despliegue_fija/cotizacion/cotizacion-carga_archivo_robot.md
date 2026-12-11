---
flow_id: "FL-FIJ-RT-GETCARGAARCHIVOROBOT"
name: "Carga Archivo Robot RPA V2"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 291
permission_parent_id: 230
module_id: 2
route: "/getCargaArchivoRobot"
legacy_controller: "cf_cotizacion/C_carga_archivo_robot"
legacy_view: "vf_cotizacion/v_carga_archivo_robot"
legacy_model: "mf_cotizacion/m_carga_archivo_robot"
parent_epic: "HL-133"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_01_ingesta_masiva_cto_exterior.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_02_ingesta_masiva_reservas_fo.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_03_ingesta_masiva_estaciones_base_celular.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_04_ingesta_masiva_cto_edificaciones.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_05_ingesta_smart_robot_cto.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/carga_archivo_robot/subflujo_06_ingesta_masiva_cms_factor_porcentual.md"
child_stories:
  - "HU-FIJ-038-01"
  - "HU-FIJ-038-02"
  - "HU-FIJ-038-03"
  - "HU-FIJ-038-04"
  - "HU-FIJ-038-05"
  - "HU-FIJ-038-06"
participants:
  - "OPERADOR ROBOT RPA Perfil Operador Robot Ingesta [105]"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "GESTOR DE OBRA Perfil Gestor de Cotizaciones / TDP [92]"
  - "VALIDADOR PQT Perfil Jefatura Regional [51]"
  - "HUBLEAN CORE / ORQUESTADOR"
  - "ROBOT AUTOMATIZADO RPA"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/getCargaArchivoRobot"
  controller: "C_carga_archivo_robot"
  method: "getCargaArchivoRobot"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Carga Archivo Robot RPA V2 (`/getCargaArchivoRobot`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETCARGAARCHIVOROBOT`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_carga_archivo_robot.php`  
> **Permiso ID:** `291` (Padre: `230`, Módulo: `2`) | **Ruta:** `/getCargaArchivoRobot`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-038-01`, `HU-FIJ-038-02`, `HU-FIJ-038-03`, `HU-FIJ-038-04`, `HU-FIJ-038-05`, `HU-FIJ-038-06`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Carga Archivo Robot RPA V2** (`/getCargaArchivoRobot`) norma la ingesta, validación estructural y persistencia masiva de insumos geoespaciales y elementos físicos de red (Cajas Terminales Ópticas - CTO, Reservas de Fibra Óptica, Estaciones Base Celular - EBC y CTO en Edificaciones) indispensables para la cotización automática y cálculo de alcances ejecutados por los bots RPA de Red Fija y Sisegos.

Permite a los operadores de automatización RPA, administradores y gestores de obra cargar planillas masivas en formatos `.xlsx` o `.csv`, validar su consistencia dimensional y geográfica (coordenadas XY, tecnologías, ocupación de hilos y demarcación de centrales), registrar los componentes aprobados en las tablas maestras de facilidades y fusionar las fuentes operativas (base SIROPE vs vista SMART) en el repositorio consolidado `a_carga_ftp_fusion`.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación en plataforma con Permiso DB 291 y acceso a la consola de carga multimodal `/getCargaArchivoRobot`.
- **Fin del Flujo:** Inserción en bloque de terminales/reservas/EBC en base de datos transaccional con bandera robot (`flg_robot = 1`), asiento en bitácoras de trazabilidad y consolidación de datos Smart CTO.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Operador Robot RPA [ID: 105] / Administrador [ID: 4]** | **X** | **X** | | | Prepara y ejecuta la subida de planillas masivas por modalidad operativa. |
| **Gestor de Obra TDP [ID: 92] / Validador PQT [ID: 51]** | | | **X** | **X** | Supervisa la disponibilidad de facilidades de red para las cotizaciones. |
| **Robot Automatizado RPA** | **X** | | | **X** | Consume las facilidades de red cargadas para cotizar estudios automáticamente. |
| **Sistema PlanObra / Core Fija** | | | | **X** | Valida esquemas de archivo, ejecuta transacciones atómicas y genera bitácoras. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 291` (`Carga Cto - Robot`).
- **Permiso Agrupador Padre:** `ID: 230` (Gestión de Cotizaciones).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado en el sistema con Permiso DB 291 activo.
2. Archivos de entrada en formato estructurado Excel (`.xls`, `.xlsx`) o delimitado por comas (`.csv`).
3. Definición de subproyectos y estaciones disponibles para filtrado de kits de materiales.

### 2.2 Estructura y Mapeo Canónico de Archivos de Ingesta

#### 2.2.1 Modalidad CTO Exterior (`import_form_cto` -> `insertCtoMasivo`)
| Columna Excel | Campo BD Destino (`a_carga_ftp_cto`) | Tipo de Dato | Lógica y Restricción Funcional |
| :---: | :--- | :--- | :--- |
| A (Col 0) | `id_terminal` | VARCHAR(100) | Identificador unívoco del terminal en red. |
| B (Col 1) | `codigo` | VARCHAR(100) | Código normativo de la CTO. |
| C (Col 2) | `ubicacion_cto` | VARCHAR(255) | Dirección o referencia física de instalación. |
| D (Col 3) | `longitud` | VARCHAR(50) | Coordenada geográfica longitud (WGS84). |
| E (Col 4) | `latitud` | VARCHAR(50) | Coordenada geográfica latitud (Obligatorio, no nulo). |
| F (Col 5) | `tecnologia` | VARCHAR(50) | Tecnología de red (GPON, HFC, etc.). |
| G (Col 6) | `segmento` | VARCHAR(50) | Segmento de red o clúster. |
| H (Col 7) | `ocupacion_hilos` | INT | Cantidad de hilos actualmente asignados. |
| I (Col 8) | `total_hilos` | INT | Capacidad total de hilos del borne (1 a 16). |

#### 2.2.2 Modalidad Reservas de Fibra Óptica (`import_form_reservas` -> `insertReservaMasivo`)
| Columna Excel | Campo BD Destino | Tipo de Dato | Lógica y Restricción Funcional |
| :---: | :--- | :--- | :--- |
| A (Col 0) | `id_terminal` | VARCHAR(100) | Identificador del terminal o nodo de reserva. |
| B (Col 1) | `codigo` | VARCHAR(100) | Código de la reserva técnica. |
| C (Col 2) | `ubicacion_reserva` | VARCHAR(255) | Ubicación o cámara donde reside la reserva. |
| D (Col 3) | `longitud` | VARCHAR(50) | Longitud geográfica decimal. |
| E (Col 4) | `latitud` | VARCHAR(50) | Latitud geográfica decimal. |
| F (Col 5) | `cable` | VARCHAR(100) | Identificador del cable de alimentación/distribución. |
| G (Col 6) | `hilos_disponibles` | INT | Hilos ópticos libres para derivación. |

#### 2.2.3 Modalidad EBC Edificaciones (`import_form_ebc` -> `insertEbcEdifMasivo`)
| Columna Excel | Campo BD Destino | Tipo de Dato | Lógica y Restricción Funcional |
| :---: | :--- | :--- | :--- |
| A (Col 0) | `codigo` | VARCHAR(100) | Código único de Estación Base Celular. |
| B (Col 1) | `nom_estacion` | VARCHAR(150) | Nombre comercial o técnico de la estación. |
| C (Col 2) | `propietario` | VARCHAR(100) | Propietario de la infraestructura o torre. |
| D (Col 3) | `latitud` | VARCHAR(50) | Coordenada de latitud de la estación. |
| E (Col 4) | `longitud` | VARCHAR(50) | Coordenada de longitud de la estación. |
| F-J (Cols 5-9) | `departamento`, `provincia`, `distrito`, `direccion`, `zona` | VARCHAR | Demarcación territorial completa del emplazamiento. |

#### 2.2.4 Modalidad CTO Edificaciones (`import_form_cto_edif` -> `insertCtoEdifMasivo`)
| Columna Excel | Campo BD Destino | Tipo de Dato | Lógica y Restricción Funcional |
| :---: | :--- | :--- | :--- |
| A-D (Columnas A a D) | `id_terminal`, `ubicacion_cto`, `tipo_t`, `codigo` | VARCHAR | Datos identificadores y tipo de terminal interior. |
| E-F (Cols 4-5) | `pa_id`, `tipo_pa` | VARCHAR | Punto de acceso y tipología asociada. |
| G-H (Cols 6-7) | `longitud`, `latitud` | VARCHAR | Coordenadas geográficas obligatorias. |
| I-L (Cols 8-11) | `tecnologia`, `tipo`, `ocupacion_hilos`, `total_hilos` | MIXTO | Capacidad y ocupación del terminal interno. |

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Impacto Transaccional y Fusión |
| :--- | :--- | :--- | :--- |
| Archivo en cola local | Envío y validación estructural | `CARGA_EXITOSA` | Inserción en lote en tablas temporales/maestras con `flg_robot = 1`. |
| Registros con anomalías | Detección de filas sin coordenadas | `DESCARTE_LOG` | Descarte de registros y notificación en respuesta JSON. |
| Datos en `a_carga_ftp_cto` | Ejecución de `clear_smart_cto` | `CONSOLIDADO_FUSION` | Fusión de base SIROPE y SMART en `a_carga_ftp_fusion` con tipificación (`CTO EDIFICIO` / `CTO EXTERNOS`). |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Pestaña 1: Ingesta Masiva de CTO Exterior (`#masivo_cto`)
1. El usuario accede a la pestaña `#masivo_cto`.
2. Selecciona un archivo Excel mediante `#fileExcelCto` (activa indicador `#valuePieTab2`).
3. Envía el formulario `#import_form_cto` al backend (`insertCtoCotizacion`).
4. El sistema parsea la planilla en memoria, evalúa latitud no nula y ejecuta `insertCtoMasivo`.
5. Al concluir al 100%, emite alerta de éxito y actualiza el gráfico de progreso.

### 3.2 Pestaña 2: Ingesta Masiva de Reservas de Fibra Óptica (`#masivo_reserva`)
1. El usuario ingresa a la pestaña `#masivo_reserva`.
2. Carga la planilla de reservas mediante `#fileExcelReservas` (activa `#valuePieTabR`).
3. Dispara la petición a `insertReservasCotizacion`.
4. El motor extrae los 7 campos normativos e invoca `insertReservaMasivo`.
5. Se muestra confirmación con total de reservas registradas.

### 3.3 Pestaña 3: Ingesta Masiva de Estaciones Base Celular (`#masivo_ebc`)
1. El usuario navega a la pestaña `#masivo_ebc`.
2. Carga la planilla con `#fileExcelEbc` (activa `#valuePieTabEbc`).
3. Envía el formulario `#import_form_ebc` al backend (`insertEbcCotizacion`).
4. El sistema analiza las 10 columnas territoriales y ejecuta `insertEbcEdifMasivo`.

### 3.4 Pestaña 4: Ingesta Masiva de CTO en Edificaciones (`#masivo_cto_edif`)
1. El usuario selecciona `#masivo_cto_edif`.
2. Sube la planilla de verticales mediante `#fileExcelCtoEdif` (activa `#valuePieTab3`).
3. Dispara la petición a `insertCtoCotizacionEdif`.
4. El backend recorre las 12 columnas e inserta mediante `insertCtoEdifMasivo`.

### 3.5 Pestaña 5: Ingesta y Cruce Inteligente Smart Robot CTO (`#masivo_cto_edif_prueba`)
1. El usuario ingresa a `#masivo_cto_edif_prueba`.
2. Sube el dataset mediante `#txt_file_excel` y envía formulario `#btn_insert_smart_cto`.
3. El backend convierte codificación de caracteres e invoca `insert_smart_cto`.
4. Se ejecuta el proceso `clear_smart_cto`, consolidando en `a_carga_ftp_fusion` el cruce entre SIROPE y SMART.

### 3.6 Pestaña 6: Ingesta Masiva CMS y Factor Porcentual (`#masivo_cto_edif_cms`)
1. El usuario accede a `#masivo_cto_edif_cms`.
2. Carga archivo de operaciones mediante `#archivo` y pulsa `#btnProcesar` (`procesarData`).
3. Permite parametrizar el factor en `#modalCantValorPorcentual` (`#cantidadKit`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Carga Archivo Robot"]) --> Auth["Verificar Autenticación y Perfil de Operador RPA"]
    Auth --> SelectorPestana{"¿Qué Tipo de Elemento de Red se Ingestará?"}
    
    SelectorPestana -- "CTO Exterior" --> CtoExt["Pestaña CTO Exterior: Seleccionar Excel (#fileExcelCto)"]
    SelectorPestana -- "Reservas Fibra" --> ResFibra["Pestaña Reservas: Seleccionar Excel (#fileExcelReservas)"]
    SelectorPestana -- "EBC Cobertura" --> EbcCob["Pestaña EBC: Seleccionar Excel (#fileExcelEbc)"]
    SelectorPestana -- "CTO Edificios" --> CtoEdif["Pestaña Edificaciones: Seleccionar Excel (#fileExcelCtoEdif)"]
    SelectorPestana -- "Smart Robot CTO" --> SmartCTO["Pestaña Smart Robot: Subir Dataset (#txt_file_excel)"]
    SelectorPestana -- "CMS Factor" --> CmsFactor["Pestaña CMS: Cargar Archivo (#archivo)"]
    
    CtoExt --> PostCto["Enviar Formulario a insertCtoCotizacion"]
    ResFibra --> PostRes["Enviar Formulario a insertReservasCotizacion"]
    EbcCob --> PostEbc["Enviar Formulario a insertEbcCotizacion"]
    CtoEdif --> PostEdif["Enviar Formulario a insertCtoCotizacionEdif"]
    SmartCTO --> PostSmart["Enviar Formulario a insert_smart_cto y clear_smart_cto"]
    CmsFactor --> PostCMS["Enviar Formulario a procesarDataCMS"]
    
    PostCto --> ValidarFilas{"¿Filas Contienen Latitud y Coordenadas Válidas?"}
    PostRes --> ValidarFilas
    PostEbc --> ValidarFilas
    PostEdif --> ValidarFilas
    PostSmart --> ValidarFilas
    PostCMS --> ValidarFilas
    
    ValidarFilas -- "Sí" --> Persistir["Persistir Lote en Tablas Maestras con flg_robot = 1"]
    ValidarFilas -- "No" --> Descartar["Descartar Filas Nulas y Registrar Incidencia"]
    
    Persistir --> ConsolidarFila["Actualizar Gráfico de Progreso al 100% y Emitir Alerta de Éxito"]
    Descartar --> ConsolidarFila
    ConsolidarFila --> Fin(["🔴 Fin: Elementos de Red Ingestados para Cotización Robot"])
```

### 4.2 Diagrama de Secuencia E2E de Ingesta Multimodal
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador Robot RPA / Administrador
    participant UI as Consola Web (/getCargaArchivoRobot)
    participant Backend as Servidor Backend HubLean
    participant Parser as Motor de Procesamiento Excel
    participant DB as Repositorio Base de Datos Transaccional

    Operador->>UI: Accede a la consola de carga masiva
    UI->>Backend: Verificar sesión activa y privilegios de carga masiva
    Backend->>DB: Verificar credenciales en módulo paquetizado
    DB-->>Backend: Permiso confirmado
    Backend-->>UI: Renderizar pestañas de ingesta multimodal
    
    Operador->>UI: Selecciona pestaña (ej. CTO Exterior) y sube archivo Excel
    UI->>Backend: Transmitir archivo multipart (insertCtoCotizacion)
    Backend->>Parser: Cargar hojas de cálculo en memoria (PHPExcel / POI)
    
    loop Por cada fila del archivo
        Parser->>Backend: Extraer columnas (código, coordenadas XY, tecnología, hilos)
        alt Coordenadas válidas
            Backend->>Backend: Acumular registro en lote para persistencia
        else Coordenadas nulas
            Backend->>Backend: Omitir fila y marcar descarte
        end
    end
    
    Backend->>DB: Persistir lote consolidado en a_carga_ftp_cto y planobra_cluster
    
    opt Cruce Smart Robot CTO
        Backend->>DB: Ejecutar consolidación automática clasificando CTO EDIFICIO y CTO EXTERNOS en a_carga_ftp_fusion
    end
    
    Backend-->>UI: Retornar resultado con total de registros cargados y métricas de procesamiento
    UI-->>Operador: Actualizar barra circular al 100% y mostrar alerta de éxito
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Pestañas y Componentes de Subida de Archivos
- `#masivo_cto`: Pestaña para carga masiva de CTO Exterior (`#fileExcelCto`, `#import_form_cto`).
- `#masivo_reserva`: Pestaña para reservas de fibra óptica (`#fileExcelReservas`, `#import_form_reservas`).
- `#masivo_ebc`: Pestaña para Estaciones Base Celular (`#fileExcelEbc`, `#import_form_ebc`).
- `#masivo_cto_edif`: Pestaña para CTO en edificaciones (`#fileExcelCtoEdif`, `#import_form_cto_edif`).
- `#masivo_cto_edif_prueba`: Pestaña de procesamiento Smart Robot CTO (`#txt_file_excel`, `#btn_insert_smart_cto`).
- `#masivo_cto_edif_cms`: Pestaña para ingesta de archivos CMS (`#archivo`, `#btnProcesar`).

### 5.2 Diálogos Modales y Controles de Progreso
- `#modalCantValorPorcentual`: Modal de ajuste de cantidad y factor porcentual de materiales (`#cantidadKit`).
- `#valuePieTab2`, `#valuePieTabR`, `#valuePieTabEbc`, `#valuePieTab3`: Indicadores circulares EasyPieChart de porcentaje de subida.
- `#loadGif1`: Indicador visual de procesamiento asíncrono.

### 5.3 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_carga_archivo_robot.php`
- **Vista Legacy:** `vf_cotizacion/v_carga_archivo_robot.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_carga_archivo_robot.php`
- **Operaciones:**
  - `index()`: Valida sesión, permisos y renderiza la consola multimodal.
  - `insertCtoCotizacion()`: Procesa y persiste lote de CTOs exteriores en `a_carga_ftp_cto`.
  - `insertReservasCotizacion()`: Procesa y persiste lote de reservas de fibra óptica.
  - `insertEbcCotizacion()`: Procesa y persiste lote de Estaciones Base Celular.
  - `insertCtoCotizacionEdif()`: Procesa y persiste lote de CTOs en edificaciones interiores.
  - `insert_smart_cto()` y `clear_smart_cto()`: Fusiona y clasifica facilidades de red en `a_carga_ftp_fusion`.
  - `procesarDataCMS()`: Procesa planilla de contratos y factor de materiales CMS.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario | `MSG-FIJ-801` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "La sesión ha expirado, recargue la página." |
| Perfil sin permiso asignado para carga robot | `MSG-FIJ-802` | `Perfil sin autorización para carga masiva robot` | Seguridad y Accesos | Deniega el acceso a la consola de carga masiva | "Acceso denegado: Se requiere Permiso DB 291 para cargar archivos Robot." |
| Archivo con formato no permitido | `MSG-FIJ-803` | `VAL_INVALID_FILE_TYPE` | Validación Funcional | Bloquea la ingesta y exige formatos autorizados | "El archivo seleccionado no tiene un formato válido. Debe ser .xlsx, .xls o .csv." |
| Archivo vacío o sin registros válidos | `MSG-FIJ-804` | `VAL_EMPTY_DATASET` | Validación Funcional | Emite advertencia y no altera la base de datos | "El archivo cargado está vacío o no contiene registros en la hoja principal." |
| Fallo en la lectura o corrupción de planilla | `MSG-FIJ-805` | `ERR_PARSER_CORRUPTION` | Integraciones de Archivo | Cancela el procesamiento y emite alerta de error | "Error de integridad: La estructura del archivo no pudo ser procesada." |
| Ingesta y persistencia completada con éxito | `MSG-FIJ-806` | `BATCH_UPLOAD_SUCCESS` | Gestión de Operaciones | Actualiza progreso al 100% y confirma persistencia | "Archivo procesado con éxito. Se registraron los elementos de red correctamente." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 291 bajo el permiso agrupador 230.
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda subida de archivo debe registrar usuario, fecha, nombre de archivo y total de filas procesadas.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las facilidades de red alimentan los algoritmos de cotización respetando la máquina de estados de Red Fija.
- **RN-FIJ-002 (Control de Presupuesto y Precios Baremos):** Las cantidades de materiales y kits asociados respetan los baremos normativos.
- **RN-FIJ-015 (Validación Obligatoria de Coordenadas Geográficas):** Todo terminal, reserva o EBC debe contener coordenadas geográficas (latitud/longitud) para ser elegible en la cotización robot.
- **RN-FIJ-016 (Auditoría y Segregación de Inconsistencias):** Filas con latitud nula o formato incorrecto se omiten sin abortar el procesamiento del resto del lote.
- **RN-FIJ-017 (Asignación Automática de Bandera Robot):** Todo elemento registrado a través de esta consola se marca indefectiblemente con `flg_robot = 1`.
- **RN-FIJ-018 (Consistencia de Demarcación Zonal):** Las centrales y zonas consignadas en las planillas deben coincidir con la demarcación de red existente.
- **RN-FIJ-019 (Integridad Atómica por Lote):** La persistencia masiva de facilidades de red por planilla garantiza la consistencia del lote, asegurando que ante un fallo de inserción el sistema preserve la integridad de las tablas maestras sin dejar registros parciales.
- **RN-FIJ-020 (Consolidación y Cruce Smart Robot):** Los terminales procesados se clasifican obligatoriamente entre `CTO EDIFICIO` y `CTO EXTERNOS` en `a_carga_ftp_fusion`.

---

## 8. Criterios de Aceptación y Modelo INVEST

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente macro-flujo se descompone en seis (6) capacidades operativas atómicas:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta Masiva de CTO Exterior [`HU-FIJ-038-01`]
* **Propósito Operativo:** Permitir la carga y persistencia masiva de Cajas Terminales Ópticas exteriores mediante archivos Excel/CSV, validando formato de columnas, integridad de coordenadas XY y asignación de bandera robot.
* **Criterios de Entrada:** Usuario con Permiso DB 291 en pestaña `#masivo_cto`. Planilla estructurada con 9 columnas canónicas.
* **Lógica de Decisión y Reglas de Negocio:** Aplica `RN-FIJ-015` (latitud/longitud obligatorias), `RN-FIJ-016` (descarte de nulos) y `RN-FIJ-017` (`flg_robot = 1`), persistiendo en `a_carga_ftp_cto`.
* **Resultado y Efecto de Negocio:** Habilitación de facilidades CTO para el cálculo geográfico de alcances en la cotización automática.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_01_ingesta_masiva_cto_exterior.md`](carga_archivo_robot/subflujo_01_ingesta_masiva_cto_exterior.md) (Ruta `/insertCtoCotizacion`).

#### Capacidad 2: Ingesta Masiva de Reservas de Fibra Óptica [`HU-FIJ-038-02`]
* **Propósito Operativo:** Administrar la carga masiva de reservas de fibra en cámaras y tramos troncales para alimentar la asignación automática de hilos ópticos libres.
* **Criterios de Entrada:** Usuario en pestaña `#masivo_reserva` con planilla de reservas (7 columnas normativas).
* **Lógica de Decisión y Reglas de Negocio:** Extrae identificadores, cables, coordenadas y valida que los hilos disponibles sean numéricos enteros mayores a cero. Persiste con trazabilidad de usuario y fecha.
* **Resultado y Efecto de Negocio:** Disponibilidad de puntos de empalme y reserva para proyectos de extensión de red fija.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_02_ingesta_masiva_reservas_fo.md`](carga_archivo_robot/subflujo_02_ingesta_masiva_reservas_fo.md) (Ruta `/insertReservasCotizacion`).

#### Capacidad 3: Ingesta Masiva de Estaciones Base Celular [`HU-FIJ-038-03`]
* **Propósito Operativo:** Ingestar masivamente emplazamientos EBC con demarcación territorial completa (departamento, provincia, distrito, zona y coordenadas) para proyectos móviles y enlaces fija-móvil.
* **Criterios de Entrada:** Pestaña `#masivo_ebc` con archivo Excel de 10 columnas.
* **Lógica de Decisión y Reglas de Negocio:** Valida consistencia geográfica de coordenadas WGS84, valida no duplicidad de códigos de estación e inserta en lote maestro.
* **Resultado y Efecto de Negocio:** Cobertura de red celular actualizada para cotizaciones convergentes.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_03_ingesta_masiva_estaciones_base_celular.md`](carga_archivo_robot/subflujo_03_ingesta_masiva_estaciones_base_celular.md) (Ruta `/insertEbcCotizacion`).

#### Capacidad 4: Ingesta Masiva de CTO en Edificaciones [`HU-FIJ-038-04`]
* **Propósito Operativo:** Proveer la carga masiva de terminales interiores y puntos de acceso (PA) en edificios multifamiliares y corporativos.
* **Criterios de Entrada:** Pestaña `#masivo_cto_edif` con archivo de 12 columnas canónicas.
* **Lógica de Decisión y Reglas de Negocio:** Comprueba ocupación de hilos, total de borneras y coordenadas físicas interiores antes de insertar en el padrón de verticales.
* **Resultado y Efecto de Negocio:** Inventario de facilidades interiores para viabilidad inmediata de clientes en inmuebles conectados.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_04_ingesta_masiva_cto_edificaciones.md`](carga_archivo_robot/subflujo_04_ingesta_masiva_cto_edificaciones.md) (Ruta `/insertCtoCotizacionEdif`).

#### Capacidad 5: Ingesta Inteligente y Cruce Smart Robot CTO [`HU-FIJ-038-05`]
* **Propósito Operativo:** Ejecutar la ingesta de datasets combinados y disparar la consolidación y cruce de datos entre fuentes SIROPE y SMART en el repositorio `a_carga_ftp_fusion`.
* **Criterios de Entrada:** Pestaña `#masivo_cto_edif_prueba` con subida multipart y activación de disparador asíncrono.
* **Lógica de Decisión y Reglas de Negocio:** Aplica `RN-FIJ-020`, segregando automáticamente terminales en `CTO EDIFICIO` y `CTO EXTERNOS` en tabla de fusión.
* **Resultado y Efecto de Negocio:** Fuente unificada de facilidades para el algoritmo del bot de cotización Sisegos.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_05_ingesta_smart_robot_cto.md`](carga_archivo_robot/subflujo_05_ingesta_smart_robot_cto.md) (Ruta `/insert_smart_cto`).

#### Capacidad 6: Ingesta Masiva CMS y Parametrización de Factor Porcentual [`HU-FIJ-038-06`]
* **Propósito Operativo:** Permitir la subida de planillas de control de materiales/contratos y el ajuste dinámico de factores porcentuales en modal interactivo.
* **Criterios de Entrada:** Pestaña `#masivo_cto_edif_cms` con archivo de operaciones y modal `#modalCantValorPorcentual`.
* **Lógica de Decisión y Reglas de Negocio:** Parametriza `#cantidadKit` y factores baremados, aplicando porcentajes de tolerancia sobre las cantidades estándar.
* **Resultado y Efecto de Negocio:** Ajuste fino de cotizaciones y dimensionamiento económico por kit de despliegue.
* 📌 **Traza Legacy de Verificación:** [`carga_archivo_robot/subflujo_06_ingesta_masiva_cms_factor_porcentual.md`](carga_archivo_robot/subflujo_06_ingesta_masiva_cms_factor_porcentual.md) (Ruta `/procesarDataCMS`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Motor de Cotización Robot Sisego (`C_integracion_sisego_web` / `C_prueba_google_maps`):** Consume los terminales y reservas cargados para calcular alcances, costos y viabilidad comercial.
2. **Bandeja de Validación de Cotizaciones Sisegos (`/getBandejaValidCotizacion`):** Valida las cotizaciones generadas con los elementos de red provistos por este módulo.
3. **Módulo de Mantenimiento de Facilidades de Red:** Refleja en el inventario operativo las nuevas CTOs y postes ingresados.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Ingesta Masiva y Consolidación Exitosa de Inventario de Red
* **Dado que** el Operador RPA accede a cualquiera de las pestañas de carga masiva (`#masivo_cto`, `#masivo_reserva`, `#masivo_ebc`, `#masivo_cto_edif`, `#fusion_cto`, `#masivo_cto_edif_cms`) con un archivo debidamente estructurado en formato tabular o de texto plano,
* **Cuando** confirma la ejecución del procesamiento masivo en el sistema,
* **Entonces** el sistema valida la estructura del archivo, persiste los registros en las tablas temporales y consolidadas de inventario de red (`cto_ubicacion`, `reservas_ubicacion`, `ebc_ubicacion`, `cto_ubicacion_edificio`, `a_carga_ftp_fusion`), registra la trazabilidad en la bitácora de auditoría y notifica la finalización exitosa del lote.

#### Escenario 2: Bloqueo y Control Preventivo ante Ausencia de Archivo o Estructura Inválida
* **Dado que** el operador acciona el botón de procesamiento sin haber seleccionado un archivo o adjunta un archivo con nomenclatura o delimitadores no conformes,
* **Cuando** el sistema evalúa la solicitud de carga,
* **Entonces** interrumpe inmediatamente el procesamiento sin alterar las tablas de producción, preserva la integridad transaccional y emite una alerta operativa notificando el requisito de adjuntar un archivo válido para procesar.
