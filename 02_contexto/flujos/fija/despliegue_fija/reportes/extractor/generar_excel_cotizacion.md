---
title: "Flujo de Proceso - Extractor Reporte Integral de Cotizaciones"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-285"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/makeCSVReporteCoti"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Proceso - Extractor Reporte Integral de Cotizaciones (`/makeCSVReporteCoti`)

> **Identificador de Flujo:** `FL-FIJ-EXT-REPORTE-COTIZACIONES`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Inteligencia Operacional  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Módulo Físico:** Extractor Centralizado de Datos (`vf_extractor/v_extractor.php`)  
> **Controlador de Negocio:** `controllers/cf_extractor/C_extractor.php` (`generarExcelCotizacion`)  
> **Modelo de Datos:** `models/mf_extractor/m_extractor.php` (`getReporteCotizacion`)  
> **Permisos de Seguridad Asociados:** Permiso de Seguridad `28` (Extractor General) / Permiso de Seguridad `182` (Bandeja Cotización Sisegos)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Oficial:** `HU-FIJ-285`  
> **Reglas de Negocio Vinculadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado de Madurez:** `IN_REVIEW` (En Auditoría y Homologación Integral)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente flujo establece las directrices funcionales, de gobernanza y de trazabilidad operacional para la extracción y descarga del **Reporte Integral de Cotizaciones de Red Fija** a través del endpoint `/makeCSVReporteCoti`. 

Este proceso proporciona a la Gerencia de Operaciones, Jefaturas Zonales y Empresas Colaboradoras (EE.CC.) una visión unificada y desglosada del ciclo de vida integral de las cotizaciones de obra. Dicho ciclo abarca desde el requerimiento inicial del expediente técnico, la adjudicación formal, la formulación de cotización técnica y económica, hasta su validación o aprobación definitiva por parte de Integratel, incorporando de manera transparente la valorización presupuestal de Mano de Obra (MO), Materiales (MAT) y el Monto Total consolidado.

### 1.2 Alcance del Proceso
El alcance comprende:
1. La consulta consolidada de todas las obras registradas en el sistema que cuenten con expediente de cotización asociado en la entidad de cotizaciones y registro en la bitácora transaccional de obra.
2. La homologación y traducción semántica de los estados del ciclo de vida de cotización.
3. El cálculo y formateo de los montos económicos desagregados por concepto de Mano de Obra, Materiales y Total valorizado.
4. La generación dinámica y transmisión de un archivo estructurado delimitado por tabulaciones (`\t`) con codificación de texto limpia para su consumo analítico en herramientas de procesamiento de hojas de cálculo o ingesta en repositorios corporativos.

### 1.3 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra Integratel | Jefe de Obra EECC | Validador de Cotizaciones | Gestor de Control Presupuestal | Orquestador de Extracción HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Solicitud de Extracción y Auditoría de Parámetros** | **A / R** | C | C | I | **S** |
| **2. Verificación de Privilegios de Seguridad y Sesión Activa** | I | I | I | I | **A / R** |
| **3. Extracción de Registros del Ciclo de Vida de Cotización** | I | I | I | I | **A / R** |
| **4. Formateo y Ensamblado de Columnas Financieras y Operativas** | I | I | I | I | **A / R** |
| **5. Descarga de Archivo Estructurado y Registro de Trazabilidad** | **A** | I | I | I | **R / S** |

*Definición de roles en Matriz RACI:*
- **A (Accountable):** Responsable final de la exactitud del proceso y de la toma de decisiones.
- **R (Responsible):** Encargado de ejecutar la operación funcional o el servicio técnico.
- **C (Consulted):** Rol consultado para clarificaciones de diseño o requerimientos.
- **I (Informed):** Rol que recibe notificación o información del resultado.
- **S (Support):** Servicio de apoyo automatizado que orquesta la infraestructura.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Privilegios de Sesión
Para ejecutar la extracción del reporte de cotizaciones, deben cumplirse las siguientes condiciones:
1. **Autenticación Válida:** El operador debe contar con una sesión activa en la plataforma Plan Obra 2.0 / HubLean, validada mediante token institucional.
2. **Asignación de Privilegios:** El usuario debe poseer asignado en su perfil de seguridad el acceso al Módulo Extractor General (Permiso de Seguridad `28`) o a la Gestión de Cotizaciones Sisego (Permiso de Seguridad `182`).
3. **Existencia de Expedientes de Obra:** Deben existir registros válidos en la tabla de cotizaciones que cuenten con su correspondiente trazabilidad en la bitácora de obra con actividad de registro confirmada.

### 2.2 Roles y Perfiles de Usuario Autorizados
Los perfiles de usuario autorizados formalmente para acceder a la generación de este reporte analítico corresponden a:
- **Gestor de Obra Integratel:** Responsable del seguimiento macro de proyectos de planta externa e interna.
- **Jefe de Obra Empresa Colaboradora:** Representante técnico de la contrata encargado de supervisar las cotizaciones enviadas.
- **Validador de Cotizaciones:** Ingeniero evaluador asignado para el control de partidas y precios unitarios.
- **Gestor de Control Presupuestal y Finanzas:** Analista responsable de la imputación y control de costos de inversión.
- **Administrador de Sistema HubLean:** Soporte de plataforma y auditoría técnica de procesos.

### 2.3 Catálogo Homologado de Estados del Ciclo de Vida de Cotización
El motor de extracción traduce los estados numéricos almacenados en la base de datos a estados funcionales legibles:

| Código Estado BD | Denominación Homologada de Negocio | Significado Operativo en el Ciclo de Vida |
|:---:|:---|:---|
| `1` | **COTIZACION SOLICITADA** | El expediente de obra requiere cotización técnica y se encuentra a la espera de elaboración por la EE.CC. |
| `2` | **COTIZACION RECEPCIONADA** | La empresa colaboradora ha confirmado la recepción formal del requerimiento para su evaluación. |
| `3` | **COTIZACION ENVIADA PARA REVISION** | La propuesta técnica y económica ha sido cargada y remitida formalmente para validación del equipo técnico. |
| `4` | **COTIZACION APROBADA** | La cotización ha recibido el visto bueno técnico y económico, habilitando las fases de obra y contratación. |
| `5` | **COTIZACION DEVUELTA** | El expediente presenta observaciones en el metrado o costos y ha sido devuelto a la contrata para ajuste. |
| `6` | **COTIZACION RECHAZADA** | La propuesta técnica ha sido desestimada de forma concluyente por inviabilidad técnica o presupuestal. |
| `OTRO` | **NO REGISTRADO (-)** | Registro sin estado definido en el ciclo de evaluación o en proceso de migración histórica. |

### 2.4 Matriz de Usuarios y Fechas Críticas del Ciclo de Vida
El reporte captura cuatro hitos temporales e individuales indispensables para la auditoría de control:

| Hito Operacional | Atributo de Usuario Responsable | Atributo de Marca Temporal | Descripción de Control Funcional |
|---|---|---|---|
| **Registro Inicial de Obra** | Usuario que Registra el Expediente | Fecha de Creación del Expediente | Registra al operador que dio de alta la necesidad de obra en el sistema. |
| **Adjudicación de Contrata** | Usuario de Adjudicación Técnica | Fecha de Adjudicación en Plataforma | Documenta al evaluador que asignó la obra a la Empresa Colaboradora. |
| **Envío de Cotización Económica** | Usuario Responsable de Cotización | Fecha de Envío de la Cotización | Identifica al técnico de la EE.CC. que fijó los costos de Mano de Obra y Materiales. |
| **Aprobación / Validación Final** | Usuario Aprobador de Cotización | Fecha de Aprobación de Cotización | Garantiza la trazabilidad del gestor de Integratel que validó los precios ofertados. |

### 2.5 Catálogo Estructural de Conceptos Financieros Desagregados
El reporte computa y desglosa los montos en tres magnitudes económicas independientes con formato numérico de dos decimales:
- **Monto de Mano de Obra (MO):** Corresponde a la valorización de actividades operativas, cuadrillas y servicios de instalación definidos en el baremo contractual.
- **Monto de Materiales (MAT):** Representa el costo de los insumos y materiales valorizados requeridos para el despliegue físico de la infraestructura.
- **Monto Total Consolidado:** Sumatoria aritmética certificada de la Mano de Obra y los Materiales (`MO + MAT`), constituyendo la base para la posterior emisión de la Orden de Compra (OC).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Invocación desde Consola Extractor
1. **Paso 1 (Acceso a la Consola de Extracción):** El operador autenticado navega a la vista del Módulo Extractor General (`/extrac`), donde se presentan las tarjetas y accesos a los distintos reportes operativos.
2. **Paso 2 (Disparo de Generación del Reporte):** El usuario pulsa sobre la opción o enlace de descarga del **Reporte de Cotización** (`Rep. Coti.`), el cual activa el envío de la solicitud mediante el formulario transaccional oculto configurado hacia el endpoint `/makeCSVReporteCoti`.
3. **Paso 3 (Procesamiento y Extracción Masiva en Backend):** El servicio backend recibe la petición, conecta con el repositorio centralizado de datos y ejecuta la consulta estructurada del ciclo de vida de cotizaciones cruzando las tablas de obras, cotizaciones, log de trazabilidad, usuarios, proyectos, subproyectos, centrales y zonales.
4. **Paso 4 (Generación Temporal y Sanitización de Caracteres):** Los registros obtenidos son procesados secuencialmente en el servidor, convirtiendo los textos a codificación limpia y estructurando las 21 columnas canónicas delimitadas por tabulaciones (`\t`).
5. **Paso 5 (Descarga Directa al Navegador del Usuario):** Se configuran las cabeceras de respuesta de tipo archivo para provocar la descarga desatendida del archivo plano estructurado (`reporte_cotizacion.csv`) y se registra el evento en la bitácora de auditoría.

### 3.2 Manejo de Respuestas sin Registros
En caso de que la consulta no identifique registros asociados, el sistema interrumpe la generación del archivo y emite una confirmación de ausencia de información para evitar la descarga de archivos vacíos.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Fase 1: Solicitud de Extracción "]
        A["Operador Solicita Descarga de Reporte de Cotizaciones"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Operativos Habilitados?"}
    end

    subgraph Fase_Consulta [" Fase 2: Recuperación de Datos "]
        C -- "Sí: Privilegios Confirmados" --> D["Consultar Historial de Estados y Costos de Cotización"]
        C -- "No: Acceso Denegado" --> Z1["Bloquear Operación y Notificar Restricción"]
        D --> E{"¿Existen Registros de Cotización Disponibles?"}
    end

    subgraph Fase_Procesamiento [" Fase 3: Ensamblado y Transmisión "]
        E -- "Sí: Registros Identificados" --> F["Formatear Matriz de 21 Columnas con Delimitación por Tabulaciones"]
        F --> G["Construir Archivo Temporal Sanitizado"]
        G --> H["Transmitir Archivo Estructurado al Navegador del Operador"]
        H --> I["Registrar Auditoría de Extracción en Bitácora Transaccional"]
        I --> J["Operación de Descarga Completada con Éxito"]
        E -- "No: Sin Información" --> K["Notificar Ausencia de Registros Disponibles"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Analista de Obra
    participant Consola as Consola Web Extractor
    participant Orquestador as Servicio Orquestador Extracción
    participant Repositorio as Repositorio Central de Datos
    participant Almacenamiento as Sistema de Archivos Temporal

    Operador->>Consola: Seleccionar opción Descarga Reporte Cotizaciones
    Consola->>Orquestador: Transmitir solicitud de generación estructurada (/makeCSVReporteCoti)
    Orquestador->>Orquestador: Verificar vigencia de sesión y roles asignados
    Orquestador->>Repositorio: Consultar consolidado de obras con cotización y trazabilidad
    alt Consulta retorna registros conformes
        Repositorio-->>Orquestador: Retornar lista de expedientes con detalle financiero
        Orquestador->>Almacenamiento: Abrir flujo y escribir cabecera de 21 columnas canónicas
        loop Por cada expediente de cotización
            Orquestador->>Almacenamiento: Escribir fila de datos sanitizada con separador tabulación
        end
        Orquestador->>Almacenamiento: Cerrar archivo temporal generado
        Orquestador->>Orquestador: Registrar evento en bitácora de trazabilidad de extracciones
        Orquestador-->>Consola: Transmitir stream de descarga con cabecera de archivo adjunto
        Consola-->>Operador: Proveer descarga de reporte_cotizacion.csv
    else Consulta sin registros identificados
        Repositorio-->>Orquestador: Retornar lista vacía de registros
        Orquestador-->>Consola: Responder notificación de ausencia de registros
        Consola-->>Operador: Mostrar mensaje informativo en pantalla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Invocación y Parámetros
El flujo de extracción se activa mediante los siguientes controles operativos de la interfaz:

| Identificador Componente UI | Tipo de Control Funcional | Ubicación en Pantalla | Comportamiento y Validación |
|---|---|---|---|
| `enlace_descarga_coti` | Enlace / Botón de Acción | Tarjeta Cotizaciones en Módulo Extractor | Ejecuta la rutina de envío del formulario oculto al hacer clic sobre el ícono de descarga. |
| `formGenerarReporteCoti` | Formulario de Envío Transaccional | Contenedor no visual de la consola | Formulario con destino a `/makeCSVReporteCoti` sin requerimiento de parámetros adicionales de entrada. |

### 5.2 Estructura Canónica de las 21 Columnas del Archivo Generado
El archivo generado contiene exactamente las siguientes 21 columnas reales, verificadas rigurosamente en la lógica física del modelo de datos y el controlador:

| N° Columna | Nombre Oficial de Cabecera | Origen de Dato de Negocio | Tipo de Dato | Descripción Funcional y Regla de Presentación |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código único de Itemplan (`itemplan`) | Texto (13 caracteres) | Identificador alfanumérico unívoco de la obra en el ecosistema de Red Fija. |
| 2 | `NOMBRE DEL PROYECTO` | Denominación descriptiva de obra (`nombreProyecto`) | Texto libre | Título oficial del proyecto asignado durante el registro en la plataforma. |
| 3 | `INDICADOR` | Código o indicador corporativo (`indicador`) | Alfanumérico | Indicador de control de gestión asignado a la obra (código Sisego o técnico). |
| 4 | `PROYECTO` | Denominación de macro-proyecto (`proyectoDesc`) | Texto | Clasificación del macro-proyecto de inversión asociado a la obra. |
| 5 | `SUBPROYECTO` | Tipo de subproyecto específico (`subProyectoDesc`) | Texto | Tipología detallada de red y despliegue técnico del requerimiento. |
| 6 | `EE.CC.` | Empresa Colaboradora (`empresaColabDesc`) | Texto | Razón social de la contratista asignada, o la denominación institucional en su defecto. |
| 7 | `USUARIO REGISTRO` | Identificador de usuario inicial (`usuario_registra`) | Texto (Usuario) | Identificador del operador responsable del ingreso y creación del expediente de obra. |
| 8 | `FECHA REGISTRO` | Fecha de creación del registro (`fecha_creacion`) | Fecha (`AAAA-MM-DD`) | Fecha formal en la que se generó el requerimiento inicial en el sistema. |
| 9 | `ESTADO` | Estado traducido de cotización (`estado`) | Texto en mayúsculas | Denominación homologada del estado del ciclo de vida según la tabla de equivalencias. |
| 10 | `MONTO MO` | Costo Mano de Obra cotizado (`costo_cotizacion`) | Decimal (`#,##0.00`) | Monto valorizado por concepto de Mano de Obra, formateado a dos decimales. |
| 11 | `MONTO MAT` | Monto de Materiales (`monto_mat`) | Numérico decimal | Costo valorizado correspondiente a insumos y materiales requeridos para la obra. |
| 12 | `TOTAL` | Valorización total de la cotización (`total`) | Decimal (`#,##0.00`) | Sumatoria consolidada de Mano de Obra más Materiales, con formato de moneda. |
| 13 | `USUARIO ADJUDIC` | Responsable de adjudicación (`usuario_registro_pdf`) | Texto (Usuario) | Operador que cargó o formalizó el documento de adjudicación técnica a la contrata. |
| 14 | `FECHA ADJUDIC.` | Fecha de adjudicación (`fecha_registro_pdf`) | Fecha (`AAAA-MM-DD`) | Fecha en que se registró la adjudicación técnica en la plataforma. |
| 15 | `USUARIO COTIZO` | Usuario que elaboró la cotización (`usuario_envio_cotizacion`) | Texto (Usuario) | Operador técnico que completó y remitió formalmente la cotización económica. |
| 16 | `FECHA COTIZO` | Fecha de remisión de cotización (`fecha_envio_cotizacion`) | Fecha (`AAAA-MM-DD`) | Fecha en que la empresa colaboradora transmitió su propuesta para revisión. |
| 17 | `USUARIO VALIDO` | Evaluador que aprobó la cotización (`usua_aprueba_cotizacion`) | Texto (Usuario) | Gestor de Integratel responsable del visto bueno técnico y aprobación de costos. |
| 18 | `FECHA VALIDO` | Fecha de aprobación formal (`fecha_aprueba_cotizacion`) | Fecha (`AAAA-MM-DD`) | Fecha en que se validó y aprobó formalmente la cotización económica. |
| 19 | `MDF/NODO` | Central y tipo de nodo técnico (`codigo-tipoCentralDesc`) | Alfanumérico compuesto | Combinación de la sigla de la central técnica y la descripción del tipo de infraestructura. |
| 20 | `ZONAL` | Jurisdicción territorial (`zonalDesc`) | Texto | Zonal operativa donde se localiza físicamente la obra o infraestructura intervenida. |
| 21 | `JEFATURA` | Jefatura departamental o zonal (`jefatura`) | Texto | Unidad de supervisión técnica responsable del ámbito geográfico de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Invocación del servicio sin sesión de usuario activa en la plataforma | `MSG-FIJ-001` | `SESSION_EXPIRED` | Seguridad y Accesos | Redirige automáticamente a la pantalla de autenticación del sistema y bloquea la extracción. | "Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente." |
| Operador intenta ejecutar la descarga sin contar con permisos asignados | `MSG-FIJ-002` | `UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Deniega la ejecución del reporte y registra la advertencia de acceso no autorizado. | "Acceso denegado: No dispone de los privilegios requeridos para consultar el módulo extractor." |
| Consulta a base de datos finaliza sin expedientes de cotización encontrados | `MSG-FIJ-003` | `NO_RECORDS_FOUND` | Operaciones y Despliegue Fija | Cancela la creación del archivo plano y emite texto de control indicando ausencia de registros. | "No se han encontrado registros" |
| Falla de escritura o espacio insuficiente en el directorio temporal | `MSG-FIJ-004` | `FILE_CREATION_FAILED` | Arquitectura e Infraestructura | Registra el incidente técnico y notifica la imposibilidad de generar el archivo solicitado. | "Error del sistema al procesar la exportación del archivo. Contacte al equipo de soporte técnico." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Toda obra reportada en el consolidado de cotizaciones debe existir formalmente en la base de datos con un código de Itemplan unívoco y registrarse con coherencia respecto al estado operativo del proyecto.
* **RN-FIJ-004 (Motor de Banderas de Automatización y Trazabilidad de Integración):** La información financiera y de ciclo de vida reflejada en el reporte sirve como insumo de auditoría cruzada frente a los disparos automáticos hacia sistemas de gestión de contratistas, plataformas de automatización y emisión de órdenes de compra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Extracción y Descarga del Reporte Integral de Cotizaciones [HU-FIJ-285]
* **Propósito Operativo:** Brindar a los analistas de gestión, jefaturas de obra y auditores presupuestales un mecanismo eficiente y unificado para extraer la sábana completa de cotizaciones de Red Fija con su desglose económico y marcas de tiempo de cada evaluador interviniente.
* **Criterios de Entrada:** Invocación del endpoint `/makeCSVReporteCoti` desde un perfil debidamente autenticado con privilegios autorizados en el Módulo Extractor.
* **Lógica de Decisión y Reglas de Negocio:**
  1. Validar la vigencia de la sesión y las facultades del operador.
  2. Consultar el repositorio central consolidando la información de las obras con cotización registrada y su trazabilidad histórica de creación.
  3. Evaluar el estado de la cotización y traducir semánticamente el código numérico a su denominación formal de negocio.
  4. Formatear y calcular los campos monetarios de Mano de Obra, Materiales y Total consolidado.
  5. Concatenar la clave técnica de central y tipo de infraestructura (`codigo-tipoCentralDesc`).
  6. Escribir la estructura plana con delimitación por tabulaciones (`\t`) y sanitización de caracteres para garantizar legibilidad en hojas de cálculo.
  7. Registrar la marca de auditoría en la bitácora transaccional y transmitir el archivo para descarga directa.
* **Resultado y Efecto de Negocio:** Generación y descarga transparente del archivo `reporte_cotizacion.csv` en el terminal del usuario, permitiendo auditoría inmediata de costos y tiempos de atención de cotizaciones.
* 📌 *Traza Legacy de Verificación:* Endpoint `/makeCSVReporteCoti` asociado al método `generarExcelCotizacion` en `controllers/cf_extractor/C_extractor.php`, consultando `m_extractor->getReporteCotizacion()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La información consolidada en este reporte alimenta directamente las siguientes cadenas de valor operativas:
- **Planificación y Certificación de Obras:** Monitoreo del volumen de expedientes cotizados pendientes de aprobación versus cotizaciones finalizadas.
- **Auditoría Financiera y Órdenes de Compra:** Cotejo de los montos totales aprobados en cotización respecto a las Solicitudes de Orden de Compra (OC) generadas hacia sistemas ERP de abastecimiento.
- **Control de SLA de Empresas Colaboradoras:** Evaluación de la brecha temporal transcurrida entre la fecha de requerimiento de cotización y la fecha real de remisión por parte de la contrata.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Generación y Descarga Exitosa del Reporte Integral de Cotizaciones (Happy Path)
* **Dado que** un Gestor de Obra o Validador de Cotizaciones cuenta con sesión activa y permisos asignados para el módulo extractor,
* **Y existen** obras registradas con expediente de cotización en el sistema,
* **Cuando** el usuario pulsa sobre la opción de descarga del reporte de cotización correspondiente al endpoint `/makeCSVReporteCoti`,
* **Entonces** el sistema consulta la base de datos y genera el archivo estructurado con exactamente las 21 columnas canónicas de información,
* **Y el archivo** se descarga en el navegador con el nombre `reporte_cotizacion.csv`, conteniendo los valores monetarios formateados a dos decimales y los estados homologados a texto legible,
* **Y se registra** el evento de auditoría en la bitácora transaccional con la categoría de extracción de cotización.

#### Escenario 2: Notificación Operativa ante Inexistencia de Cotizaciones Registradas
* **Dado que** un usuario autorizado ejecuta la petición de descarga del reporte,
* **Cuando** el motor de búsqueda en base de datos determina que no existen registros de cotización que cumplan las condiciones de consulta,
* **Entonces** el sistema detiene el proceso de escritura de archivo en el servidor,
* **Y retorna** un mensaje informativo indicando "No se han encontrado registros",
* **Y no se genera** ningún archivo corrupto o en blanco en el almacenamiento del cliente.

#### Escenario 3: Bloqueo de Acceso por Ausencia de Credenciales o Sesión Caducada
* **Dado que** una petición externa o un operador sin sesión vigente intenta acceder a la ruta de extracción,
* **Cuando** el orquestador backend evalúa la cabecera de autenticación,
* **Entonces** se deniega la ejecución de la consulta a la base de datos,
* **Y se redirige** al usuario hacia la consola de autenticación correspondiente sin exponer información interna del sistema.
