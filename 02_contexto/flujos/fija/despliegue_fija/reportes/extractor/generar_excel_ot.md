---
title: "Flujo de Proceso - Extractor Reporte de OT Detalle (info_ot.csv)"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-11-03"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-067"
  business_rules:
    - "RN-GLO-001"
    - "RN-GLO-002"
    - "RN-FIJ-001"
legacy_trace:
  route: "/generar_excel_ot"
  permission_db_id: 28
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte de OT Detalle (`/generar_excel_ot`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_OT_DETALLE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio:** `despliegue_fija` | **Categoría:** `reportes`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Ruta Canónica:** `/generar_excel_ot` | **Permisos Requeridos:** Extractor General de Datos (`Permiso ID: 28`)  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control Operativo de Red Fija)  
> **Historia Hija Entregable:** `HU-FIJ-067` (Extracción y Seguimiento Operativo de Órdenes de Trabajo Sirope)  
> **Reglas de Negocio Vinculadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado Operacional:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo de proceso norma, gobierna y describe exhaustivamente la extracción masiva y descarga en flujo continuo (*streaming*) del reporte integral de Órdenes de Trabajo (OT) de infraestructura de Red Fija (`info_ot.csv`), vinculadas al ecosistema transaccional Sirope y PlanObra.

El servicio consolida las órdenes de trabajo asociadas a cada proyecto u obra (`planobra`), vinculando el estado operativo actual de la obra (`estadoplan`) con el histórico de tramas y eventos sincronizados desde Sirope (`log_tramas_sirope`). Discrimina y estructura de forma paralela la información técnica para las tres naturalezas de red:
1. **Fibra Óptica (FO):** Código unívoco de OT Sirope, estado operativo, fecha de envío del registro y fecha de transición al estado 4 (aprobación/liquidación técnica).
2. **Red Coaxial (COAX):** Código unívoco de OT Sirope coaxial, estado operativo, fecha de envío y fecha de transición al estado 4.
3. **Acceso de Cliente / Acometida (AC):** Código unívoco de OT Sirope de cliente, estado operativo, fecha de envío y marca de fecha de liquidación técnica.

La información consolidada es transferida inmediatamente al cliente mediante descarga directa en formato plano delimitado por tabulaciones (`\t`), culminando con el registro institucional de auditoría y trazabilidad en la bitácora transaccional (`log_tracking`) bajo la tipología `EXTRACTOR/REPORTE OP`.

### 1.2 Matriz RACI
La gobernanza del proceso de extracción y auditoría operativa de órdenes de trabajo Sirope se articula a través de los siguientes perfiles organizativos autorizados:

| Actividad Operativa / Fase del Proceso | Gestor de Obra PEX | Jefe de Obra EECC | Validador de Paquetizados (PQT) | Gestor de Vale de Reserva (VR) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Invocación de la ruta de extracción y solicitud de descarga** | **A / R** | R | R | R | **S** |
| **2. Verificación de identidad, sesión y privilegios de acceso** | I | I | I | I | **A / R** |
| **3. Extracción de correlación de OTs FO, COAX y AC en repositorio maestro** | I | I | I | I | **A / R** |
| **4. Formateo y transmisión en flujo continuo del archivo CSV (`info_ot.csv`)** | I | I | I | I | **A / R** |
| **5. Registro formal de bitácora institucional y auditoría transaccional** | I | I | I | I | **A / R** |

*Definiciones de roles RACI:* **R** = Responsable de la ejecución; **A** = Aprobador / Rendidor de cuentas final (*Accountable*); **C** = Consultado para lineamientos técnicos; **I** = Informado del resultado; **S** = Soporte orquestador automatizado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación Institucional Obligatoria:** El usuario operador debe mantener una sesión activa y autenticada en la plataforma HubLean / PlanObra 2.0, portando un token de seguridad institucional válido (`RN-GLO-001`).
2. **Privilegios de Acceso Autorizados:** El operador debe tener asignado el perfil correspondiente con acceso al Extractor General de Datos (`Permiso ID: 28` - `extrac`).
3. **Existencia de Obras y Planes Registrados:** Deben existir expedientes de obra registrados en la tabla `planobra` con identificador único de Itemplan de 13 dígitos (`RN-FIJ-001`) y estado operativo catalogado en `estadoplan`.
4. **Disponibilidad de Tramas Sirope Sincronizadas:** Deben existir registros de tramas procesadas exitosamente (`estado = 1`) en `log_tramas_sirope` correspondientes a las tecnologías FO, COAX o AC vinculadas a los proyectos de Red Fija.
5. **Disponibilidad del Repositorio de Base de Datos:** Disponibilidad operativa del motor de base de datos relacional para procesar la consulta agrupada por Itemplan (`getDataOTAll`).

### 2.2 Roles Autorizados y Mapeo de Perfiles
Conforme a la matriz oficial de perfiles y permisos de Red Fija (`fija_catalogo_permisos_y_perfiles.md`), los roles facultados para generar y explotar este extractor son:

| Perfil Organizativo Formal | Denominación en Catálogo SSOT | Alcance de Operación y Responsabilidad |
|---|---|---|
| **Gestor de Obra PEX** | `GESTOR DE OBRA` (Perfil Histórico Legado) / `TERRITORIO_PEX_HFC_OPERACIONES` | Supervisión y liquidación de órdenes de trabajo en planta externa de Red Fija. |
| **Jefe de Obra EECC** | `JEFE DE OBRA EECC` (Perfil Histórico Legado) / `CONTRATISTA_LIDER_PEX` | Seguimiento operativo y control de ejecución de OTs asignadas a la contratista colaboradora. |
| **Validador de Paquetizados** | `VALIDADOR PQT` (Perfil Histórico Legado) / `BANDEJA_VALIDACION_PQT` | Aprobación técnica de partidas paquetizadas y revisión de avances en tramas de red. |
| **Gestor de Vales de Reserva** | `GESTOR VR` (Perfil Histórico Legado) / `LOGISTICA_VR_GESTOR` | Control de materiales y reservas logísticas asociadas a las órdenes de trabajo activas. |
| **Administrador de Seguridad y Auditoría** | `SEGOPE_SOD_ANALISTA` | Auditoría de extracciones masivas y supervisión de trazabilidad institucional. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija
El despliegue de infraestructura fija y la generación de órdenes de trabajo asociadas a cada Itemplan operan sobre el Catálogo Maestro de las **28 Estaciones Técnicas de Red Fija** registradas en el sistema:

| N° | Estación Técnica de Red Fija | Clasificación y Alcance Operativo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería básica y de detalle previa al despliegue |
| 02 | `COAXIAL` | Red de distribución y transporte en cable coaxial (HFC) |
| 03 | `OC COAXIAL` | Obra civil asociada a canalizaciones y postes de red coaxial |
| 04 | `FUENTE` | Fuentes de poder y respaldo eléctrico para nodos de red |
| 05 | `FO` | Tendido, empalme y conexionado de Fibra Óptica |
| 06 | `OC FO` | Obra civil, zanjado y ductería para tendido de fibra óptica |
| 07 | `ENERGIA` | Acometidas de energía comercial y grupos electrógenos |
| 08 | `MULTIPAR` | Red de pares de cobre tradicional para telefonía y xDSL |
| 09 | `INST. TROBA` | Instalación física de gabinete y equipamiento de troba |
| 10 | `INTEGRACION TROBA` | Puesta en servicio e integración lógica de troba a la red |
| 11 | `PIN` | Planta Interna en centrales y cabeceras de red |
| 12 | `PART. OPTICA` | Partidores ópticos y divisores de señal (*splitters*) |
| 13 | `UM` | Última Milla de conexión y acometida hacia el abonado |
| 14 | `AT. CLIENTE` | Infraestructura de atención y soporte directo al cliente |
| 15 | `FO_ALIM` | Fibra Óptica de Alimentación principal desde cabecera |
| 16 | `FO_DIST` | Fibra Óptica de Distribución secundaria hacia cajas terminales |
| 17 | `ODF` | Bastidores de distribución óptica (*Optical Distribution Frame*) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de cableado aéreo en desuso o saturado |
| 19 | `RUTA FO` | Canalización y tendido troncal de fibra óptica de larga distancia |
| 20 | `LICENCIA` | Gestión y obtención de licencias municipales y permisos ambientales |
| 21 | `ADICIONALES_EXTRA` | Trabajos complementarios no previstos en el baremo estándar |
| 22 | `MANTENIMIENTO` | Trabajos correctivos y preventivos sobre infraestructura existente |
| 23 | `RUTA COAX` | Canalización troncal para transporte de señales coaxiales |
| 24 | `TRANSPORTE` | Enlaces troncales de transporte y transmisión de alta capacidad |
| 25 | `POSTE` | Izado, plantado y mantenimiento de postes de soporte aéreo |
| 26 | `INFRAESTRUCTURA` | Edificaciones, cámaras subterráneas y soportes mayores |
| 27 | `SIN TAPA` | Regularización y reposición de buzones o cámaras sin tapa |
| 28 | `TAPA DAÑADA` | Mantenimiento y sustitución de tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Extracción Directa y Transmisión en Flujo Continuo (Streaming)
El extractor opera como un servicio transaccional atómico y especializado de descarga de órdenes de trabajo:

1. **Paso 1: Solicitud de Generación desde la Consola:**
   - El operador con privilegios accede al módulo de extractores o presiona el enlace de descarga correspondiente a "OT Detalle" invocando la ruta canónica `/generar_excel_ot`.
   - La petición es recibida por el orquestador backend en el controlador general de extractores (`C_extractor.php`).

2. **Paso 2: Validación de Autenticación y Autorización:**
   - El sistema comprueba la existencia de la sesión activa del usuario solicitante.
   - Se valida que el perfil cuente con privilegios de extracción de información de Red Fija (`RN-GLO-002`).
   - Si la sesión no es válida o ha caducado, se interrumpe la operación y se deniega la descarga.

3. **Paso 3: Configuración de Flujo Binario y Ejecución de Consulta:**
   - El orquestador backend configura los encabezados HTTP para la descarga de un archivo binario adjunto denominado `info_ot.csv`.
   - Se abre el flujo de salida estándar (`php://output`) para emitir los registros directamente a la red sin sobrecargar la memoria del servidor.
   - Se invoca el método del modelo `getDataOTAll()` para consultar las obras de Red Fija y su correlación con las OTs Sirope de FO, COAX y AC.

4. **Paso 4: Escritura de Encabezados y Transferencia de Registros:**
   - Si la consulta arroja resultados, se escribe la fila de encabezados con las 14 columnas oficiales delimitadas por tabulaciones (`\t`).
   - Se itera secuencialmente sobre el conjunto de resultados, decodificando los campos a formato limpio y emitiendo cada registro mediante `fputcsv` con delimitador tabulación.

5. **Paso 5: Cierre de Flujo y Registro de Auditoría:**
   - Una vez finalizada la transferencia, se cierra el descriptor del archivo.
   - Se registra inmediatamente el evento de auditoría en la tabla `log_tracking` bajo la descripción `EXTRACTOR/REPORTE OP`, garantizando la trazabilidad de la operación.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgraph_Solicitud [" 1. Fase de Solicitud Operativa "]
        A["🟢 Inicio: Invocación de Ruta /generar_excel_ot"] --> B["Validar Sesión Activa y Permiso Institucional (Permiso ID: 28)"]
        B --> C{"¿Usuario Autenticado y Autorizado?"}
    end

    subgraph Subgraph_Seguridad [" 2. Control de Seguridad y Accesos "]
        C -- "No Autorizado / Sesión Expirada" --> D["Interrumpir Operación y Denegar Descarga"]
        D --> E["🔴 Fin con Bloqueo de Seguridad"]
    end

    subgraph Subgraph_Extraccion [" 3. Procesamiento y Extracción de Datos "]
        C -- "Autorizado" --> F["Configurar Cabeceras HTTP para Descarga de info_ot.csv"]
        F --> G["Inicializar Flujo de Transmisión Continua en php://output"]
        G --> H["Consultar Obras y Órdenes de Trabajo Sirope FO, COAX y AC"]
        H --> I{"¿Existen Registros para Exportar?"}
    end

    subgraph Subgraph_Emision [" 4. Generación y Trazabilidad "]
        I -- "Sin Registros" --> J["Cerrar Descriptor de Salida"]
        I -- "Con Registros" --> K["Escribir Encabezado de 14 Columnas con Tabulaciones"]
        K --> L["Iterar y Emitir Filas de Datos FO, COAX y AC en Flujo Continuo"]
        L --> M["Finalizar Transmisión de Stream CSV"]
        J --> N["Registrar Evento de Control en Bitácora Institucional (log_tracking)"]
        M --> N
        N --> O["🟢 Descarga Exitosa de info_ot.csv en Estación de Trabajo"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador Autorizado de Red Fija
    participant Consola as Consola Web HubLean
    participant Orquestador as Orquestador de Extracción
    participant Modelo as Repositorio Maestro de Obras
    participant Auditoria as Servicio de Auditoría y Trazabilidad

    Operador->>Consola: Solicita descarga de reporte de OT Detalle
    Consola->>Orquestador: Invoca servicio de extracción (/generar_excel_ot)
    Orquestador->>Orquestador: Valida sesión activa y privilegios de extracción (Permiso ID: 28)
    alt Sesión expirada o permisos insuficientes
        Orquestador-->>Consola: Retorna denegación de acceso institucional
        Consola-->>Operador: Notifica bloqueo de permisos y solicita inicio de sesión
    else Acceso autorizado
        Orquestador->>Orquestador: Configura cabeceras binarias (filename: info_ot.csv)
        Orquestador->>Orquestador: Abre descriptor de flujo continuo en php://output
        Orquestador->>Modelo: Ejecuta extracción de obras y correlación de OTs Sirope
        Modelo-->>Orquestador: Retorna conjunto de datos agrupados por Itemplan
        opt Existen registros de obras y OTs
            Orquestador->>Orquestador: Escribe línea de encabezados tabulados (14 columnas)
            loop Por cada obra y órdenes de trabajo asociadas
                Orquestador->>Orquestador: Decodifica datos a UTF-8 y aplica delimitador de tabulación
                Orquestador-->>Consola: Transmite fragmento de datos en flujo continuo
            end
        end
        Orquestador->>Orquestador: Concluye transmisión y cierra descriptor de salida
        Orquestador->>Auditoria: Registra transacción institucional (EXTRACTOR/REPORTE OP)
        Auditoria-->>Orquestador: Confirma persistencia del registro de auditoría
        Consola-->>Operador: Entrega archivo info_ot.csv en la estación de trabajo
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación del Servicio HTTP
El endpoint `/generar_excel_ot` se implementa como un servicio atómico de descarga directa sin requerir el envío de formularios ni parámetros dinámicos por URL:

| Componente / Parámetro | Tipo de Parámetro | Método de Envío | Condición Operativa | Descripción Funcional y Regla de Negocio |
|---|---|:---:|:---:|---|
| **Ruta del Servicio** | Endpoint URL (`/generar_excel_ot`) | `GET / POST` | Obligatorio | Punto de entrada unificado para iniciar la generación y descarga directa del reporte de órdenes de trabajo. |
| **Token de Sesión de Usuario** | Cabecera / Cookie de Sesión | Cabecera HTTP | Obligatorio | Valida la identidad institucional del operador y sus permisos asignados al extractor (`RN-GLO-001`, `RN-GLO-002`). |

### 5.2 Estructura y Especificación de Columnas del Archivo CSV Generado
El archivo emitido `info_ot.csv` cuenta con delimitador de tabulación (`\t`) y contiene estrictamente las siguientes **14 columnas reales** verificadas en la lógica del código fuente de extracción:

| N° | Columna Oficial en Archivo CSV | Campo Origen en el Repositorio | Tipo de Dato | Definición Funcional y Significado de Negocio |
|:---:|---|---|---|---|
| **01** | `ITEMPLAN` | `po.itemplan` | Alfanumérico (13) | Código identificador unívoco de la obra en el ecosistema PlanObra de Red Fija (`RN-FIJ-001`). |
| **02** | `ESTADO` | `e.estadoPlanDesc` | Texto | Descripción del estado operativo actual de la obra (ej. En Obra, Liquidada, Pre-Liquidada). |
| **03** | `CODIGO OT FO` | `po.ult_codigo_sirope` | Alfanumérico (30) | Código unívoco de la Orden de Trabajo de Fibra Óptica registrado en Sirope. |
| **04** | `ESTADO OT FO` | `po.ult_estado_sirope` | Texto | Estado operativo de la OT de Fibra Óptica en la plataforma Sirope. |
| **05** | `FECHA REGISTRO OT FO` | `fecha_registro_ot_fo` | Fecha y Hora | Fecha y hora en que se envió y registró la OT de Fibra Óptica en la trama Sirope. |
| **06** | `FECHA ESTADO 4 OT FO` | `po.has_sirope_fecha` | Fecha y Hora | Fecha en que la OT de Fibra Óptica alcanzó el estado 4 (aprobación / validación técnica). |
| **07** | `CODIGO OT COAX` | `po.ult_codigo_sirope_coax` | Alfanumérico (30) | Código unívoco de la Orden de Trabajo de Red Coaxial registrado en Sirope. |
| **08** | `ESTADO OT COAX` | `po.ult_estado_sirope_coax` | Texto | Estado operativo de la OT de Coaxial en la plataforma Sirope. |
| **09** | `FECHA REGISTRO OT COAX` | `fecha_registro_ot_coax` | Fecha y Hora | Fecha y hora en que se envió y registró la OT de Coaxial en la trama Sirope. |
| **10** | `FECHA ESTADO 4 OT COAX` | `po.has_sirope_fecha_coax` | Fecha y Hora | Fecha en que la OT de Coaxial alcanzó el estado 4 (aprobación / validación técnica). |
| **11** | `CODIGO OT AC` | `po.utilmo_codigo_sirope_ac` | Alfanumérico (30) | Código unívoco de la Orden de Trabajo de Acceso / Acometida de Cliente en Sirope. |
| **12** | `ESTADO OT AC` | `po.ultimo_estado_sirope_ac` | Texto | Estado operativo de la OT de Acceso / Acometida en la plataforma Sirope. |
| **13** | `FECHA REGISTRO OT AC` | `fecha_registro_ot_ac` | Fecha y Hora | Fecha y hora en que se envió y registró la OT de Acceso / Acometida en Sirope. |
| **14** | `FECHA ESTADO 4 OT AC` | `po.has_sirope_ac` | Fecha y Hora | Fecha en que la OT de Acceso / Acometida alcanzó el estado 4 en Sirope. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario ausente o caducada** | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad y Accesos | Bloqueo de la descarga y redirección inmediata al portal de acceso | "Su sesión ha expirado o no cuenta con autorización para acceder al extractor." |
| **Privilegios insuficientes para extracción** | `MSG-FIJ-002` | `FORBIDDEN_RESOURCE` | Seguridad y Accesos | Denegación de acceso al recurso y registro de evento de seguridad | "No dispone de los privilegios requeridos para descargar el reporte de OT Detalle." |
| **Error interno durante la generación del archivo plano** | `MSG-FIJ-003` | `EXIT_ERROR` | Soporte y Operaciones TI | Captura de excepción y respuesta de error controlado | "Error interno, al crear archivo" |
| **Ausencia de registros de obras u órdenes de trabajo** | `MSG-FIJ-004` | `NO_DATA_FOUND` | Operaciones de Red Fija | Generación de archivo únicamente con cabeceras tabuladas | "No se encontraron órdenes de trabajo registradas para los criterios evaluados." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Políticas de Seguridad y Control de Accesos (RBAC)
- **Autenticación Estricta (`RN-GLO-001`):** Todo acceso a la ruta `/generar_excel_ot` exige la presencia de un token de sesión válido emitido por el sistema central de autenticación de Telefónica.
- **Autorización por Perfil (`RN-GLO-002`):** La descarga está restringida exclusivamente a perfiles que cuenten con el permiso operativo de extracción (`Permiso ID: 28`). Los intentos no autorizados se rechazan sin comprometer datos.

### 7.2 Transaccionalidad y Manejo de Recursos en Streaming
- **Manejo Eficiente de Memoria:** La exportación utiliza `php://output` en flujo continuo, evitando acumular matrices masivas de datos en la memoria RAM del servidor de aplicaciones.
- **Delimitación Limpia de Datos:** Los registros se formatean mediante tabulaciones (`\t`), garantizando compatibilidad nativa al abrir el archivo en herramientas ofimáticas y procesadores de datos sin deformar textos ni fechas.

### 7.3 Trazabilidad y Auditoría Operacional
- **Registro en Bitácora Transaccional:** Cada invocación exitosa o intento de descarga registra un asiento en `log_tracking` con la etiqueta `EXTRACTOR/REPORTE OP`, capturando el identificador del usuario, marca temporal y contexto de la operación.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Seguimiento Operativo de Órdenes de Trabajo Sirope (HU-FIJ-067)
* **Propósito Operativo:** Proporcionar a los gestores de obra, jefes de cuadrilla de contratas y validadores técnicos un reporte consolidado que correlacione en tiempo real cada obra de Red Fija con sus órdenes de trabajo en Sirope para las tecnologías FO, COAX y AC, facilitando el seguimiento del avance físico y la liquidación técnica.
* **Criterios de Entrada:** Operador debidamente autenticado con el permiso `Permiso ID: 28` que solicita la descarga del archivo a través de la ruta `/generar_excel_ot`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar las credenciales de sesión activa del operador y verificar los permisos RBAC (`RN-GLO-001`, `RN-GLO-002`).
  - Consultar en el repositorio maestro `planobra` y `estadoplan` las obras registradas, vinculándolas mediante subconsulta con las tramas procesadas exitosamente (`estado = 1`) en `log_tramas_sirope` (`RN-FIJ-001`).
  - Discriminar y proyectar los atributos técnicos de las órdenes de trabajo según la tecnología identificada en el código de OT (`FO`, `COAX`, `AC`).
  - Configurar las cabeceras HTTP de respuesta binaria con nombre de archivo `info_ot.csv`.
  - Escribir la cabecera canónica de 14 columnas delimitadas por tabulaciones.
  - Iterar el conjunto de resultados, decodificando los campos y emitiendo los datos en flujo continuo hacia el cliente.
  - Registrar el evento transaccional en la bitácora de trazabilidad `log_tracking` con la descripción `EXTRACTOR/REPORTE OP`.
* **Resultado y Efecto de Negocio:** Entrega inmediata del archivo `info_ot.csv` en la computadora del usuario con la trazabilidad completa de órdenes de trabajo asociadas a cada Itemplan, permitiendo identificar cuellos de botella en validaciones de contratas y estados pendientes de liquidación.
* 📌 *Traza Legacy de Verificación:* Método `generar_excel_ot()` en `controllers/cf_extractor/C_extractor.php`, consumiendo `getDataOTAll()` en `models/mf_extractor/m_extractor.php` y registrando bitácora con `logTrack('EXTRACTOR/REPORTE OP')`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Control de Gestión y Gobernanza Operativa:** El dataset extraído permite a la gerencia de planta externa conciliar el estado de avance físico reportado por las contratas en Sirope contra los hitos contractuales en PlanObra.
2. **Liquidación y Certificación de Obra:** Facilita la identificación de OTs que alcanzaron el estado 4 para proceder con la preliquidación de mano de obra y materiales en los módulos de certificación.
3. **Gestión de Incidencias y Regularización Técnica:** Permite detectar obras que presentan desfases entre la aprobación de la fibra óptica y las redes de coaxial o accesos de cliente.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación Exitosa del Reporte de OT Detalle con Datos Existentes (Happy Path)
* **Dado que** un Gestor de Obra o Jefe de Obra EECC con permisos válidos cuenta con sesión iniciada en la plataforma,
* **Cuando** solicita la generación del reporte accediendo a la ruta `/generar_excel_ot`,
* **Entonces** el sistema inicia la descarga inmediata del archivo `info_ot.csv` con cabecera oficial de 14 columnas tabuladas, entregando todas las obras con sus respectivas órdenes de trabajo FO, COAX y AC, y registra la acción en la bitácora de trazabilidad con la etiqueta `EXTRACTOR/REPORTE OP`.

#### Escenario 2: Intento de Acceso sin Autenticación o con Sesión Expirada (Excepción de Seguridad)
* **Dado que** un usuario intenta acceder a la ruta `/generar_excel_ot` sin mantener una sesión activa o habiendo caducado su token de autenticación,
* **Cuando** el orquestador backend procesa la solicitud,
* **Entonces** el sistema interrumpe la ejecución, no emite ningún archivo de datos y notifica la denegación de acceso con el mensaje de control `MSG-FIJ-001`.

#### Escenario 3: Ejecución de la Extracción sin Registros Disponibles (Control de Consulta Vacía)
* **Dado que** en el repositorio maestro no existen obras con órdenes de trabajo sincronizadas al momento de la consulta,
* **Cuando** el usuario autorizado ejecuta la descarga del reporte,
* **Entonces** el sistema emite el archivo `info_ot.csv` conteniendo exclusivamente la línea de cabeceras oficiales sin filas de datos, cierra la conexión de forma segura y completa el registro de auditoría institucional sin emitir fallas no controladas.

### 8.4 Bitácora de Control de Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificación y Alcance de Homologación |
|:---:|:---:|:---|:---|
| `1.0.0` | 2026-11-03 | CoE Arquitectura & Desarrollo / Antigravity AI | Homologación integral Docs-as-Code conforme a SKILL.md: eliminación de secciones falsas y erradicación de Sección 9, adopción de frontmatter canónico con parent_epic `HL-133` y child_story `HU-FIJ-067`, estructuración rigurosa de 8 secciones, diagramas Mermaid con lenguaje 100% gerencial, especificación precisa de las 14 columnas reales emitidas por `generar_excel_ot()`, tabulación completa del catálogo maestro de las 28 estaciones técnicas de Red Fija en la Sección 2, matriz RACI con roles traducidos, matriz de excepciones con códigos `MSG-FIJ-XXX`, y criterios BDD INVEST completos. |
