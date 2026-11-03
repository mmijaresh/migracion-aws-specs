---
title: "Flujo de Proceso - Extractor CSV Detalle Plan CIO"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-270"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/excelCio"
  controller: "cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor CSV Detalle Plan CIO (`/excelCio`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_DETALLE_PLAN_CIO`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes y Extracción  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php` (Método: `crearCSVDetallePlanCIO`)  
> **Módulo / Permiso Legacy:** Permiso DB `28` (`extrac`) | **Ruta Legacy:** `/excelCio`  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos) | **Historia Hija Oficial:** `HU-FIJ-270`  
> **Reglas de Negocio Asociadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece la especificación funcional y técnica del servicio de extracción analítica masiva **Detalle Plan CIO** (Centro Integrado de Operaciones), accesible a través de la ruta `/excelCio` del módulo Extractor de Red Fija. 

Su propósito central es consolidar, procesar y transmitir en tiempo de ejecución un archivo plano delimitado (`Extrator_CIO.csv`) que cruza la información maestra de obras (`planobra`), sus órdenes de trabajo desagregadas (`detalleplan`), la liquidación y validación de expedientes de obra (`itemplan_expediente`), la conformidad de liquidación técnica (`ficha_tecnica`), los datos operacionales de infraestructura unificada (`web_unificada`) y los metadatos de zonales, proyectos y áreas de red fija.

Este insumo operativo permite a los analistas de control de gestión, jefaturas de supervisión de contratistas y coordinadores de liquidación del Centro Integrado de Operaciones fiscalizar el ciclo de vida completo de cada obra desde su fecha de preliquidación, auditando los montos de mano de obra y materiales valorizados, el cumplimiento de hitos de ejecución y la consistencia técnica de las firmas de liquidación antes de autorizar el cierre contable definitivo.

### 1.2 Alcance Operacional
El alcance cubre desde la invocación del comando de generación en la consola web del extractor, la ejecución de los filtros restrictivos de consistencia de liquidación, la compilación streaming en memoria del archivo delimitado, el registro de auditoría en la bitácora unificada de descargas y la entrega fluida del archivo al equipo de cómputo del operador sin saturación de recursos.

### 1.3 Matriz RACI de Gobernanza Operativa

| Actividad Operativa / Fase | Analista de Control de Gestión | Gestor de Territorio PEX | Jefe de Obras e Inspección | HubLean Core / Orquestador |
|---|:---:|:---:|:---:|:---:|
| **1. Invocación de Generación del Reporte CIO** | **A / R** | C | I | **S** |
| **2. Validación de Permisos y Control de Sesión** | I | I | I | **A / R** |
| **3. Extracción y Compilación de Registros de Obra** | I | I | I | **A / R** |
| **4. Registro de Trazabilidad y Descarga de Archivo** | **R** | I | I | **A / S** |
| **5. Conciliación y Auditoría de Obras Preliquidadas** | **A / R** | **R** | C | **S** |

*Definiciones RACI: **R** = Responsable de la ejecución, **A** = Aprobador último de la actividad, **C** = Consultado para aclaraciones, **S** = Soporte tecnológico del sistema orquestador, **I** = Informado de los resultados.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Criterios de Elegibilidad
Para que una obra y sus órdenes de trabajo sean extraídas en el reporte CIO, el registro maestro debe satisfacer copulativamente las siguientes condiciones funcionales de negocio:

1. **Sesión Autenticada y Rol Autorizado:** El operador debe contar con una sesión activa en el sistema y tener asignado un rol con autorización sobre el módulo Extractor (Permiso DB `28`), tal como los perfiles de la Familia Despliegue Red Fija y Móvil (`DESPLIEGUE_APAGADOS_GESTOR`, `DESPLIEGUE_APAGADOS_JEFE`, `DESPLIEGUE_ENERGIA_GESTOR`, entre otros roles operativos).
2. **Corte Temporal de Preliquidación:** La obra debe registrar una fecha formal de preliquidación igual o posterior al 07 de julio de 2018 (`DATE(po.fechaPreliquidacion) >= '2018-07-07'`). Obras previas a este hito corresponden al ciclo de liquidación histórica y no son gestionadas bajo el estándar CIO.
3. **Expediente Activo y Finalizado:** La obra debe contar con un expediente formal registrado en estado `ACTIVO` y con estado final `FINALIZADO` en la tabla maestra de expedientes (`itemplan_expediente`).
4. **Ficha Técnica Validada:** La obra debe poseer una ficha técnica activa (`flg_activo = 1`) y formalmente validada (`estado_validacion = 1`) por la inspección de obra, coincidente en la estación técnica de ejecución del expediente (`ft.id_estacion = ie.idEstacion`).
5. **Fase Operativa Válida:** La obra no debe pertenecer a la Fase de Liquidación Histórica Excluida (Fase ID diferente de 4).
6. **Exclusión de Obras Inoperativas:** El estado del plan de obra no debe encontrarse en estado Cancelado [6] ni Trunco [10].

### 2.2 Catálogo Maestro de Estados de Plan de Obra

Las obras elegibles para extracción transitan por los siguientes estados operacionales de negocio:

| Código Estado | Nombre del Estado Operativo | Descripción y Alcance en el Ciclo de Vida |
|:---:|:---|:---|
| `1` | Pre Diseño | Obra registrada en etapa preliminar de dimensionamiento. |
| `2` | Diseño | Proyecto en proceso de ingeniería de detalle y planos constructivos. |
| `3` | En Obra | Obra con asignación presupuestal y despliegue físico activo en terreno. |
| `4` | Terminado | Trabajos físicos concluidos a la espera de liquidación integral. |
| `5` | Cerrado | Obra administrativamente concluida y contablemente liquidada. |
| `6` | Cancelado | Obra anulada definitivamente por inviabilidad técnica o comercial (Excluido de CIO). |
| `9` | Pre Liquidado | Obra culminada físicamente con documentación ingresada a validación CIO. |
| `10` | Trunco | Obra paralizada con corte abrupto sin liquidación regular (Excluido de CIO). |
| `19` | En Licencia | Obra a la espera de autorizaciones municipales o gubernamentales. |
| `20` | En Aprobación | Obra con partidas y costos pendientes de visado por jefatura. |
| `23` | Certificado | Obra valorizada con acta de conformidad y certificación financiera emitida. |

### 2.3 Catálogo Maestro de Estaciones Técnicas de Red Fija

El universo de órdenes de trabajo desagregadas (`detalleplan`) extraídas en el reporte se vincula a las 28 Estaciones Técnicas oficiales de la infraestructura de Red Fija:

| N° | Código Estación | Nombre de la Estación Técnica | Ámbito de Infraestructura y Especialidad |
|:---:|:---:|:---|:---|
| 01 | `1` | DISEÑO | Ingeniería, planos de trazado y dimensionamiento de red |
| 02 | `2` | COAXIAL | Tendido, empalme y conexionado de red coaxial HFC |
| 03 | `3` | OC COAXIAL | Obra civil para canalizaciones y ducterías de red coaxial |
| 04 | `4` | FUENTE | Instalación y balanceo de fuentes de poder y respaldo eléctrico |
| 05 | `5` | FO | Tendido, empalme, conectorización y pruebas de fibra óptica |
| 06 | `6` | OC FO | Canalización, zanjado y buzones para cables de fibra óptica |
| 07 | `7` | ENERGIA | Acometidas de energía comercial, tableros y rectificadores |
| 08 | `8` | MULTIPAR | Red de pares de cobre tradicional y armarios de distribución |
| 09 | `9` | INST. TROBA | Instalación física de nodos ópticos y trobas en campo |
| 10 | `10` | INTEGRACION TROBA | Pruebas de integración RF, niveles ópticos y puesta en marcha |
| 11 | `11` | PIN | Planta Interna, bastidores y equipamiento en central |
| 12 | `12` | PART. OPTICA | Partición óptica y divisores de haz en cabecera |
| 13 | `13` | UM | Última Milla, derivación de acometida hacia clientes |
| 14 | `14` | AT. CLIENTE | Infraestructura en predios de abonados y adecuaciones finales |
| 15 | `15` | FO_ALIM | Red de fibra óptica de alimentación primaria |
| 16 | `16` | FO_DIST | Red de fibra óptica de distribución secundaria |
| 17 | `17` | ODF | Repartidor óptico principal en salas de telecomunicaciones |
| 18 | `18` | RETIRO_CABLE | Desmonte, bobinado y devolución de cable excedente o en desuso |
| 19 | `19` | RUTA FO | Canalizaciones de largo alcance y servidumbres de paso FO |
| 20 | `20` | LICENCIA | Trámites municipales, permisos de vía pública y servidumbres |
| 21 | `21` | ADICIONALES_EXTRA | Trabajos no paquetizados o partidas extraordinarias autorizadas |
| 22 | `22` | MANTENIMIENTO | Mantenimiento preventivo, correctivo y reemplazo de enlaces |
| 23 | `23` | RUTA COAX | Obras civiles y canalizaciones de red coaxial troncal |
| 24 | `24` | TRANSPORTE | Red troncal de transporte interprovincial y larga distancia |
| 25 | `25` | POSTE | Hincado, aplomado y retenidas de postes de soporte aéreo |
| 26 | `26` | INFRAESTRUCTURA | Cámaras subterráneas, zócalos, casetas y cerramientos |
| 27 | `27` | SIN TAPA | Regularización de buzones sin cobertura de protección |
| 28 | `28` | TAPA DAÑADA | Sustitución y resane de tapas de registro deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Extracción Masiva del Detalle Plan CIO
El proceso opera bajo una modalidad única de extracción y descarga asíncrona streaming, ejecutada a demanda desde la consola general de reportes del sistema. La operativa se desglosa en los siguientes pasos secuenciales:

1. **Paso 1 (Acceso al Centro de Descargas):** El operador autenticado navega a la consola del Extractor (`/extrac`), donde se presenta la grilla de accesos directos a los reportes operacionales del dominio Red Fija.
2. **Paso 2 (Invocación del Extractor CIO):** El operador selecciona el icono o enlace rotulado **CIO** (`generarCSVCIO()`). La interfaz activa de inmediato el envío de la solicitud hacia la ruta `/excelCio`.
3. **Paso 3 (Aseguramiento de Contexto y Permisos):** El sistema orquestador intercepta la petición, verifica la existencia de la sesión y confirma la asignación de permisos sobre el catálogo de extracción.
4. **Paso 4 (Ejecución del Motor de Filtro de Consistencia):** El motor de datos ejecuta la selección multi-tabla cruzando únicamente las obras que cuenten con fecha de preliquidación válida, expediente con estado finalizado y ficha técnica con validación conforme.
5. **Paso 5 (Compilación y Streaming en Memoria):** El backend abre un flujo de salida continuo (`php://output`), emite las cabeceras de transporte binario con el nombre oficial `Extrator_CIO.csv` y escribe la fila de cabecera con los 27 títulos descriptivos.
6. **Paso 6 (Transmisión Registro a Registro):** El sistema itera sobre el cursor de resultados, formateando cada valor en texto delimitado, aplicando normalización de caracteres especiales y transmitiendo los bloques directamente hacia el navegador del cliente.
7. **Paso 7 (Registro de Auditoría de Trazabilidad):** Una vez concluida la transmisión del cursor, el sistema registra un evento formal de auditoría en la bitácora de seguimiento bajo la etiqueta `EXTRACTOR/EXTRACTOR CIO`, asociando el identificador del usuario, la fecha y la hora exacta de la descarga.
8. **Paso 8 (Recepción y Cierre en Navegador):** El navegador del usuario recibe el archivo en su bandeja de descargas local, quedando disponible para su apertura en hojas de cálculo o ingesta en tableros analíticos de control.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial con Subgrafos)

```mermaid
flowchart TD
    subgraph Subgraph_Acceso [" 1. Consola de Operación y Selección "]
        N_Inicio(["Inicio: Ingreso a Consola Extractor de Red Fija"]) --> N_SelReporte["Operador selecciona opción de reporte Extractor CIO"]
        N_SelReporte --> N_Disparo["Invocación de generación de archivo (/excelCio)"]
    end

    subgraph Subgraph_Validacion [" 2. Verificación de Seguridad y Sesión "]
        N_Disparo --> N_CheckSesion{"¿Sesión de usuario activa y válida?"}
        N_CheckSesion -- "No" --> N_ErrAuth["Redirigir a ventana de inicio de sesión"]
        N_CheckSesion -- "Sí" --> N_CheckPerm{"¿Usuario posee autorización de Extractor?"}
        N_CheckPerm -- "No" --> N_ErrPerm["Presentar advertencia de acceso denegado"]
        N_CheckPerm -- "Sí" --> N_InicioExtraccion["Autorizar inicio de consulta analítica"]
    end

    subgraph Subgraph_Procesamiento [" 3. Compilación de Datos de Liquidación CIO "]
        N_InicioExtraccion --> N_ConsultaDatos["Consultar obras con preliquidación, expediente y ficha técnica validada"]
        N_ConsultaDatos --> N_EvalResultados{"¿Existen registros que cumplen las condiciones?"}
        N_EvalResultados -- "No" --> N_SinDatos["Generar archivo vacío con encabezados de columnas"]
        N_EvalResultados -- "Sí" --> N_ConfigStream["Configurar flujo de salida con nombre Extrator_CIO.csv"]
        N_ConfigStream --> N_EscrituraCabecera["Escribir fila de cabecera con 27 columnas oficiales"]
        N_EscrituraCabecera --> N_StreamingRegistros["Transmitir secuencialmente registros de obras y órdenes de trabajo"]
    end

    subgraph Subgraph_Auditoria [" 4. Trazabilidad y Entrega Final "]
        N_SinDatos --> N_RegTracking["Registrar trazabilidad de descarga en bitácora de control"]
        N_StreamingRegistros --> N_RegTracking
        N_RegTracking --> N_CierreFlujo["Cerrar flujo de transmisión y completar descarga en navegador"]
        N_CierreFlujo --> N_FinOk(["Fin: Archivo disponible en el equipo del operador"])
        N_ErrAuth --> N_FinErr(["Fin: Operación Interrumpida por Seguridad"])
        N_ErrPerm --> N_FinErr
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram con Actores y Sistemas)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Control CIO
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador de Extracción
    participant MotorDatos as Repositorio Central de Obras

    Operador->>Consola: Selecciona opción de descarga Extractor CIO
    Consola->>Orquestador: Transmite solicitud de descarga (/excelCio)
    Orquestador->>Orquestador: Valida estado de sesión activa y autorizaciones del operador
    
    alt Sesión Invalida o Sin Permisos
        Orquestador-->>Consola: Notifica bloqueo por seguridad o sesión vencida
        Consola-->>Operador: Muestra alerta de acceso no autorizado
    else Autorización Conforme
        Orquestador->>MotorDatos: Solicita información de obras preliquidadas con ficha técnica validada
        MotorDatos-->>Orquestador: Entrega registros de obras, órdenes de trabajo y valorizaciones
        
        Orquestador->>Consola: Envía encabezados de descarga binaria (Extrator_CIO.csv)
        Orquestador->>Consola: Escribe línea de títulos con las 27 columnas de negocio
        
        loop Para cada orden de trabajo obtenida
            Orquestador->>Consola: Transmite fila formateada con datos de obra y contratista
        end
        
        Orquestador->>MotorDatos: Registra evento en bitácora de trazabilidad de descargas
        Consola-->>Operador: Finaliza recepción del archivo CSV descargado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación y Controles de Interfaz
Al tratarse de una extracción analítica a demanda, el servicio no requiere el diligenciamiento previo de formularios complejos, operando a través de los siguientes componentes del entorno visual:

| Componente UI | Tipo Funcional | Ubicación / Origen de Datos | Comportamiento y Validación |
|---|---|---|---|
| `formGenerarCIO` | Formulario Oculto HTML | Vista `vf_extractor/v_extractor` | Contenedor no visible configurado para el envío seguro a `/excelCio`. |
| `btnGenerarCSVCIO` | Enlace / Botón con Icono | Grilla de reportes de la consola | Disparador visual con etiqueta **CIO** que ejecuta el método de envío. |
| `nombreArchivo` | Metadato de Cabecera | Cabecera HTTP de descarga | Define el nombre predeterminado de descarga: `Extrator_CIO.csv`. |

### 5.2 Estructura y Significado de las 27 Columnas del Archivo de Salida

El archivo generado contiene exactamente las 27 columnas verificadas físicamente en el motor de extracción, descritas bajo riguroso significado de negocio:

| N° | Encabezado Oficial | Nombre Descriptivo de Negocio | Tipo de Dato | Significado y Utilidad Operativa en Auditoría CIO |
|:---:|:---|:---|:---:|:---|
| 01 | `ITEMPLAN` | Código del Itemplan | Alfanumérico (13) | Identificador unívoco del plan de obra en la red fija. |
| 02 | `PTR` | Código de la Orden de Trabajo (PO / PTR) | Texto | Código de asignación técnica para trabajos de campo o diseño. |
| 03 | `AREA` | Descripción del Área Operativa | Texto | Especialidad de la intervención técnica (ej. Planta Externa, Diseño). |
| 04 | `PROYECTO` | Nombre del Proyecto | Texto | Clasificación macro de inversión y tipología de infraestructura. |
| 05 | `SUBPROYECTO` | Nombre del Subproyecto | Texto | Subcategoría específica del proyecto de telecomunicaciones. |
| 06 | `SISEGO TROBA` | Indicador Comercial / Código Sisego | Texto | Código de solicitud de cliente corporativo o troba asignada. |
| 07 | `FASE` | Fase Anual de Inversión | Texto | Ejercicio fiscal o fase de planificación presupuestal de la obra. |
| 08 | `FECHA CREACION IP` | Fecha de Registro del Itemplan | Fecha (`AAAA-MM-DD`) | Fecha en que el plan de obra fue formalmente dado de alta en el sistema. |
| 09 | `FECHA INICIO` | Fecha de Inicio Programada | Fecha (`AAAA-MM-DD`) | Fecha estipulada para el comienzo de las actividades en campo. |
| 10 | `FECHA PREVISTA` | Fecha Prevista de Ejecución | Fecha (`AAAA-MM-DD`) | Plazo contractual comprometido para la culminación física. |
| 11 | `FECHA TERMINO` | Fecha Real de Ejecución | Fecha (`AAAA-MM-DD`) | Fecha efectiva en la que la contrata reportó la terminación de obra. |
| 12 | `FECHA CANCELACION` | Fecha de Cancelación de Obra | Fecha (`AAAA-MM-DD`) | Fecha de anulación en caso de haberse descartado la obra. |
| 13 | `FECHA PRE LIQUIDACION` | Fecha de Preliquidación Formal | Fecha (`AAAA-MM-DD`) | Hito inicial de cierre físico donde se inicia la revisión de liquidación. |
| 14 | `ESTADO` | Estado Operativo en Red Externa | Texto | Situación de la orden en los repositorios de información técnica. |
| 15 | `TITULO` | Título Descriptivo de la Obra | Texto | Resumen técnico o alcance geográfico descriptivo del trabajo. |
| 16 | `JEFATURA` | Jefatura Departamental Responsable | Texto | Jurisdicción técnica y administrativa encargada de la supervisión. |
| 17 | `ZONAL` | Zonal Geográfica Telefónica | Texto | Región operativa territorial donde se ubica físicamente la obra. |
| 18 | `MDF` | Código de Central Telefónica / MDF | Texto | Código de central principal o cabecera que atiende la infraestructura. |
| 19 | `GRAFO` | Grafo / PEP de Imputación de Costos | Texto | Estructura analítica de costos y cuenta presupuestal asignada. |
| 20 | `EMP. COLABORADORA` | Empresa Colaboradora (EECC) | Texto | Razón social de la contratista ejecutora responsable de la obra. |
| 21 | `VALORIZ MANO DE OBRA` | Importe Valorizado de Mano de Obra | Decimal Moneda (S/) | Monto económico reconocido por concepto de servicios y actividades. |
| 22 | `VALORIZ MATERIAL` | Importe Valorizado de Materiales | Decimal Moneda (S/) | Monto económico computado por materiales técnicos utilizados. |
| 23 | `VR` | Código del Vale de Reserva Asignado | Texto | Identificador del vale de reserva presupuestal para imputación financiera. |
| 24 | `FECHA ULT. ESTADO` | Fecha del Último Cambio de Estado | Fecha (`AAAA-MM-DD`) | Marca de tiempo correspondiente a la última transición operativa. |
| 25 | `FECHA CREACION` | Fecha de Registro de la Propuesta | Fecha (`AAAA-MM-DD`) | Registro temporal en el que la contrata propuso la orden de trabajo. |
| 26 | `USUARIO` | Usuario Responsable del Registro | Texto | Nombre de cuenta del operador que registró la orden en plataforma. |
| 27 | `ESTADO PLAN` | Estado Maestro del Plan de Obra | Texto | Denominación del estado global del Itemplan en el catálogo maestro. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva o caducada al momento de invocar el extractor | `MSG-FIJ-001` | `AUTH_REQUIRED` | Seguridad, Usuarios y Auditoría | Interrupción inmediata del flujo y redirección forzosa al formulario de autenticación | "Su sesión de trabajo ha vencido. Por favor, ingrese sus credenciales nuevamente para acceder a los extractores." |
| Usuario sin perfil asignado o sin autorización sobre el permiso de extracción | `MSG-FIJ-002` | `FORBIDDEN_MODULE` | Seguridad, Usuarios y Auditoría | Bloqueo preventivo de la descarga y notificación de privilegios insuficientes | "Acceso denegado: Su perfil de usuario no cuenta con autorizaciones habilitadas para generar el Extractor CIO." |
| Indisponibilidad o tiempo de espera agotado en la base de datos transaccional | `MSG-FIJ-003` | `DB_TIMEOUT` | Despliegue Red Fija y TI | Interrupción controlada de la consulta con registro del incidente técnico | "No fue posible consultar la base de datos de obras. Por favor, reintente en unos minutos o reporte la incidencia al soporte técnico." |
| No se detectaron obras que cumplan simultáneamente los criterios de liquidación CIO | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Gestión de Obras e Itemplan | Generación del archivo CSV únicamente con la fila de 27 encabezados de columnas | "No se encontraron registros de obras preliquidadas con ficha técnica validada para el periodo seleccionado." |
| Pérdida de conectividad de red durante la transmisión de los registros en streaming | `MSG-FIJ-005` | `STREAM_ABORTED` | Soporte Operativo y Redes | Cierre forzoso de la conexión y registro de descarga truncada en la bitácora | "La descarga del archivo CSV ha sido interrumpida por una anomalía de comunicación de red. Por favor, descargue el reporte nuevamente." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC) y Permisos
- **Catálogo de Permisos:** El acceso a la ruta `/excelCio` se encuentra gobernado por el Permiso DB `28` (`extrac`), correspondiente a la categoría *Gestión de Obras e Itemplan*.
- **Perfiles con Autorización Habilitada:** Este extractor está reservado exclusivamente para perfiles de gestión y fiscalización de obra activos en la arquitectura moderna de Red Fija, incluyendo las jefaturas de despliegue (`DESPLIEGUE_APAGADOS_JEFE`, `DESPLIEGUE_ENERGIA_JEFE`, `DESPLIEGUE_MAYORISTA_JEFE`), gestores de territorio (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_VERTICAL_GESTOR`) y analistas centrales de auditoría.
- **Segregación de Funciones (SoD):** El extractor opera en modalidad de solo lectura masiva de datos consolidados, imposibilitando la modificación de estados, anulación de órdenes o alteración de montos valorizados desde esta interfaz.

### 7.2 Auditoría y Trazabilidad Transaccional
- **Bitácora Unificada de Descargas:** Cada ejecución exitosa de la ruta `/excelCio` dispara de forma obligatoria el registro de una entrada en la tabla de trazabilidad (`log_tracking`).
- **Campos Auditados:** El sistema almacena de forma inmutable el identificador del usuario solicitante, la tipología de operación (`DESCARGA`), el módulo funcional involucrado (`FIJA`), la etiqueta identificadora del servicio (`EXTRACTOR/EXTRACTOR CIO`) y la marca de tiempo exacta de ejecución.

### 7.3 Concurrencia y Optimización de Recursos de Infraestructura
- **Técnica de Transmisión Streaming:** Para mitigar desbordamientos de memoria del servidor ante grandes volúmenes de registros históricos, el procesamiento no almacena estructuras intermedias gigantes en memoria RAM, sino que utiliza un cursor directo hacia el canal de salida binario (`php://output`).
- **Encabezados de Control de Caché:** Se configuran cabeceras de transmisión binaria que impiden el almacenamiento de datos sensibles de liquidación en servidores proxy intermedios o cachés no autorizados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga Masiva del Detalle Plan CIO (HU-FIJ-270)
* **Propósito Operativo:** Proveer a los analistas del Centro Integrado de Operaciones y a las jefaturas de supervisión un reporte consolidado y fidedigno con las 27 columnas operativas de cada obra preliquidada y validada en red fija, garantizando agilidad en la conciliación previa al cierre contable.
* **Criterios de Entrada:** Invocación del servicio mediante petición a la ruta `/excelCio`, contando con sesión autenticada y permisos sobre el módulo Extractor.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar que la obra posea fecha formal de preliquidación igual o posterior al 07-07-2018.
  - Verificar que el expediente de obra se encuentre activo y en estado finalizado.
  - Constatar que la ficha técnica cuente con validación aprobada y estado activo.
  - Comprobar que la obra no pertenezca a la Fase de Liquidación Histórica Excluida (Fase ID diferente de 4).
  - Excluir del universo de extracción los planes en estado Cancelado [6] o Trunco [10].
  - Emitir la trama CSV en formato delimitado por tabulación con los 27 títulos descriptivos normalizados.
  - Registrar de forma obligatoria el evento de descarga en la bitácora de auditoría.
* **Resultado y Efecto de Negocio:** Generación y descarga directa en el equipo del cliente del archivo `Extrator_CIO.csv`, dejando constancia trazable del evento en la bitácora institucional.
* 📌 *Traza Legacy de Verificación:* Endpoint `/excelCio` asociado al método `cf_extractor/C_extractor/crearCSVDetallePlanCIO`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los registros consolidados en el archivo del Extractor CIO son consumidos principalmente por:
- **Tableros de Auditoría de Liquidación:** Los archivos extraídos alimentan los análisis de control de calidad del CIO para constatar que todas las órdenes cuenten con ficha técnica conforme antes de liberar pagos a contratistas.
- **Sistemas de Conciliación Contable:** El reporte sirve de insumo base para cotejar los costos imputados a los grafos PEP con las órdenes de compra y los vales de reserva tramitados.
- **Comités de Cierre de Despliegue:** Proporciona visibilidad gerencial de los tiempos transcurridos entre la fecha de preliquidación y el estado final de certificación de las obras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y descarga exitosa del archivo Detalle Plan CIO (Happy Path)
* **Dado que** un Analista de Control de Gestión cuenta con sesión activa en el sistema y tiene asignado el Permiso DB `28`,
* **Y** existen obras en el sistema con fecha de preliquidación igual o posterior al 07-07-2018, expediente finalizado y ficha técnica validada,
* **Cuando** el usuario selecciona la opción de descarga del extractor CIO en la consola web,
* **Entonces** el sistema inicia la transmisión streaming del archivo `Extrator_CIO.csv` hacia el navegador,
* **Y** el archivo descargado incluye la fila de cabecera con exactamente las 27 columnas oficiales de negocio,
* **Y** se inserta un registro de auditoría en la bitácora de trazabilidad con la acción `EXTRACTOR/EXTRACTOR CIO` y el usuario responsable.

#### Escenario 2: Invocación por usuario sin permisos de acceso al módulo (Bloqueo por Seguridad)
* **Dado que** un usuario ha iniciado sesión pero su perfil asignado no cuenta con el Permiso DB `28` de extracción,
* **Cuando** dicho usuario intenta invocar la ruta `/excelCio`,
* **Entonces** el sistema orquestador bloquea de forma preventiva el procesamiento de la consulta,
* **Y** no se inicia ninguna descarga de archivo ni se consumen recursos de extracción en la base de datos,
* **Y** se retorna el mensaje de control formal `MSG-FIJ-002` notificando la falta de privilegios operativos.

#### Escenario 3: Generación del reporte cuando no se registran obras coincidentes (Conjunto Vacío)
* **Dado que** un usuario autorizado ejecuta la solicitud de generación del Extractor CIO,
* **Pero** ninguna obra en el repositorio cumple copulativamente con los criterios de preliquidación y ficha técnica validada,
* **Cuando** el motor de datos completa la consulta con cero coincidencias,
* **Entonces** el sistema entrega un archivo CSV que contiene únicamente la fila de 27 encabezados de columnas sin filas de datos,
* **Y** se completa la operación sin provocar excepciones en el servidor ni bloqueos en el navegador del cliente.
