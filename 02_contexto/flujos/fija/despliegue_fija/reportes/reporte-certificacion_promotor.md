---
flow_id: "FL-FIJ-RT-REPCERTPROMOTOR"
name: "Reporte de Certificación por Promotor"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: null
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-265"
    - "HU-FIJ-266"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/repCertPromotor"
  permission_db_id: 386
  controller: "cf_reportes_v/C_reporte_cert_promotor.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repCertPromotor.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Reporte de Certificación por Promotor (`/repCertPromotor`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPCERTPROMOTOR`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_cert_promotor.php`  
> **Permiso ID:** `386` (Hijo) | **Permiso Padre:** `239` (Reportes) | **Módulo:** `2` (Paquetizado)  
> **Ruta Principal:** `/repCertPromotor` | **Endpoints Hermanos:** `/getReporteCertPromotor`, `/getDetalleRepCertPromotor`, `/getExcelCertPromotor`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-265`, `HU-FIJ-266`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Revisión por Analista Funcional)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo Operativo
Proveer a la Gerencia de Operaciones, Gestores de Red Fija y Analistas de Control Presupuestal una consola analítica unificada para consolidar, fiscalizar y auditar el avance del proceso de certificación financiera y liquidación de obras en CAPEX. El tablero organiza y tabula el volumen económico de Mano de Obra (S/.) agrupado multidimensionalmente por la **Situación Operativa** del proyecto, el **Estado del Expediente**, el **Estado GETEC** (evaluación técnica de suficiencia presupuestal frente al elemento PEP) y el canal de **Atención GETEC**, distribuyendo los importes acumulados entre las líneas de negocio y promotores técnicos: **B2B**, **Concesión**, **Mayorista**, **Tecnología** y **Transporte**.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Red Fija (TDP) | Gestor de Soporte Ingeniería | Administrador de Sistema | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Verificación RBAC (Permiso 386)** | **A / R** | C | I | **S** |
| **2. Aplicación de Criterios de Filtro por Contrata (EECC)** | **A / R** | C | I | **S** |
| **3. Agregación Matricial de Costos MO por Promotores** | I | C | **A** | **R** |
| **4. Drill-down Detallado de Expedientes e Itemplans en Modal** | **A / R** | C | I | **S** |
| **5. Extracción y Descarga del Dataset Consolidado en Hoja de Cálculo (31 Columnas)** | **A / R** | C | I | **S** |

*Convenciones RACI:* **R:** Responsable de la Ejecución; **A:** Aprobador / Rendición de Cuentas; **C:** Consultado; **I:** Informado; **S:** Soporte Operativo del Sistema.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Acceso
1. El operador debe mantener una sesión activa y autenticada en la plataforma bajo `RN-GLO-002` (`usernameSession`).
2. El perfil del operador (`descPerfilSession`) debe poseer habilitado el Permiso DB `386` (`Reporte Cert. Promotor`), dependiente del menú superior `239` (Reportes), asociado a los perfiles funcionales autorizados:
   - **Administrador** (Perfil ID: `4`)
   - **Territorio Ingeniería Soporte** (Perfil ID: `126`)
   - **Territorio Ingeniería Gestor** (Perfil ID: `145`)
3. Conexión de lectura operativa con las entidades maestras de Red Fija: `lista_fija`, `planobra_po`, `itemplan_ultima_transaccion_oc` y `sap_detalle`.

### 2.2 Catálogo de Promotores de Red Fija
| Código de Promotor | Nombre Formal de Negocio | Alcance Operativo en Despliegue Fija |
|:---:|:---|:---|
| `B2B` | Promotor B2B / Corporativo | Obras y proyectos de conectividad orientados a clientes empresariales, corporativos y gran empresa. |
| `CONCESION` | Concesión | Proyectos derivados de acuerdos marco y compromisos de concesión con entidades gubernamentales o reguladores. |
| `MAYORISTA` | Mayorista | Infraestructura de transporte y accesos comercializada hacia otros operadores de telecomunicaciones. |
| `TECNOLOGIA` | Tecnología | Despliegue de red de acceso, ampliaciones de centrales, enlaces de conmutación y capas core/agregación. |
| `TRANSPORTE` | Transporte | Enlaces troncales de fibra óptica de larga distancia, anillos interurbanos y enlaces de alta capacidad. |

### 2.3 Reglas de Negocio para Determinación de Estado GETEC y Atención GETEC
El motor analítico calcula dinámicamente las condiciones de viabilidad presupuestal comparando la Orden de Trabajo activa (`costo_po_mo`), la Orden de Compra atendida (`costo_unitario_mo`) y el saldo disponible en la bolsa del elemento PEP (`monto_temporal` en `sap_detalle`):

| Situación Operativa | Condición Económica / Relación de Costos | Estado GETEC Calculado | Atención GETEC | Significado Operativo |
|---|---|:---:|:---:|:---|
| `0. PRE REGISTRO` | Cualquier estado económico | *(Cadena Vacía)* | *(Cadena Vacía)* | La obra se encuentra en etapa preliminar y no computa para validación de saldo presupuestal en SAP. |
| Distinta de `0. PRE REGISTRO` | Saldo temporal no asignado o nulo en bolsa PEP | `PEP INACTIVA` | `NO` | La bolsa PEP asociada en SAP no se encuentra cargada o no registra saldo temporal disponible. |
| Distinta de `0. PRE REGISTRO` | Costo de PO activa igual al costo unitario atendido | *(Cadena Vacía)* | *(Cadena Vacía)* | El costo comprometido en PO coincide con el atendido en la última transacción; no requiere ampliación. |
| Distinta de `0. PRE REGISTRO` | Incremento de costo de PO menor o igual al saldo temporal | *(Cadena Vacía)* | *(Cadena Vacía)* | Existe incremento de costo de MO pero el saldo temporal de la bolsa PEP cubre plenamente la diferencia. |
| Distinta de `0. PRE REGISTRO` | Incremento de costo de PO supera el saldo temporal disponible | `GETEC FALTA PPTO` | `NO` | El incremento de costo supera la disponibilidad financiera de la PEP; se requiere inyección presupuestal previa. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga Inicial y Configuración de Filtros
1. **Acceso a la Consola:** El usuario navega hacia `/repCertPromotor`. El orquestador del sistema verifica la sesión activa y el árbol de privilegios correspondiente al Permiso DB `386`.
2. **Construcción del Filtro de Contratistas:** Se inicializa el control `#selectEECC` listando las Empresas Colaboradoras activas de Red Fija para filtrado opcional.
3. **Inicialización de la Grilla:** La consola renderiza la estructura de la tabla `#tableReporte` en el contenedor `#contTabla`.

### 3.2 Consulta y Agregación Matricial de Certificación
1. **Ejecución de Búsqueda:** El operador selecciona una contrata específica en `#selectEECC` (o mantiene la opción por defecto *"Seleccionar EECC"* para consolidar todas las contratas) y acciona el botón `#btnBuscar` (*"Mostrar Reporte"*).
2. **Disparo de Consulta:** La interfaz deshabilita temporalmente los botones de acción, activa el indicador visual `#loadGif1` y solicita el procesamiento del reporte enviando el criterio de contrata seleccionado.
3. **Procesamiento Analítico de Indicadores:** El servicio analítico consolida los registros de inversión de capital (`CAPEX`), excluyendo obras de tipología HFC y estados finales cerrados o cancelados. Adicionalmente, suma los costos de PO de Mano de Obra en estados aprobados o liquidados, descartando la estación de diseño en Obras Públicas.
4. **Construcción de la Matriz:** El sistema procesa el conjunto de datos agrupándolos por Situación Operativa, Estado de Expediente, Estado GETEC y Atención GETEC, totalizando horizontalmente la suma de los 5 promotores por fila (`TOTAL GENERAL`) y generando filas intermedias de subtotal destacado en gris para cada bloque de Situación (`TOTAL [SITUACIÓN]`), concluyendo con el pie general `TOTAL GENERAL`.

### 3.3 Inspección Drill-down de Expedientes por Modal
1. **Selección de Celda:** Cada celda numérica correspondiente a un promotor (`B2B`, `CONCESION`, `MAYORISTA`, `TECNOLOGIA`, `TRANSPORTE`) en `#tableReporte` opera como un enlace interactivo portando los metadatos contextuales en atributos HTML5: `data-promotor`, `data-situacion`, `data-esta_exp`, `data-esta_getec` y `data-aten_getec`.
2. **Solicitud de Detalle:** La interfaz bloquea la pantalla con el indicador de espera global y solicita los registros detallados correspondientes a la combinación de dimensiones seleccionada.
3. **Extracción y Despliegue:** El sistema recupera la nómina de obras individuales que componen el monto de la celda, estructura la grilla `#tableDetalle` con 14 columnas de fiscalización y abre la ventana modal `#modalDetCertPromotor` permitiendo ordenamiento y búsqueda interactiva.

### 3.4 Extracción y Exportación a Hoja de Cálculo
1. **Solicitud de Exportación:** El operador acciona el botón `#btnExcel` (*"Descargar Detalle"*).
2. **Disparo del Servicio:** La interfaz solicita la generación del archivo consolidado enviando el filtro de contrata seleccionado.
3. **Generación de Hoja de Cálculo:** El sistema recupera el conjunto global de obras en proceso de certificación, estructura las 31 columnas oficiales de trazabilidad contable, aplica zoom al 85%, cabeceras en negrita centrada y bordes finos completos sobre el rango tabular.
4. **Entrega de Archivo:** El servicio retorna el archivo compilado forzando la descarga local en el navegador del operador con el nombre `reporte_certificacion.xls`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph Fase_Inicio["1. Acceso y Verificación de Privilegios"]
        A["🟢 Operador solicita acceso al módulo de certificación"] --> B{"¿Sesión activa y Permiso DB 386 asignado?"}
        B -- "No" --> C["Redirigir a pantalla de autenticación"]
        B -- "Sí" --> D["Cargar consola con selector de contratistas EECC"]
    end

    subgraph Fase_Consulta["2. Filtrado y Construcción de Matriz"]
        D --> E["Operador selecciona EECC o mantiene consolidado total"]
        E --> F["Accionar botón de búsqueda de reporte (#btnBuscar)"]
        F --> G["Consultar agregación de obras y montos de certificación"]
        G --> H["Procesar subtotales por situación y columnas de promotores"]
        H --> I["Renderizar matriz consolidada de certificación (#tableReporte)"]
    end

    subgraph Fase_Acciones["3. Acciones de Análisis y Fiscalización"]
        I --> J{"¿Qué análisis operativo desea ejecutar el usuario?"}
        J -- "Inspeccionar obras de una celda" --> K["Hacer clic en importe numérico de celda (#tableReporte)"]
        J -- "Exportar dataset detallado" --> L["Accionar botón de descarga en hoja de cálculo (#btnExcel)"]
        J -- "Finalizar gestión" --> Z["🔴 Fin del Proceso"]
    end

    subgraph Fase_Modal["4. Drill-down Detallado"]
        K --> M["Recuperar atributos contextuales de promotor y situación"]
        M --> N["Consultar lista individual de expedientes e Itemplans"]
        N --> O["Construir grilla de auditoría con 14 columnas (#tableDetalle)"]
        O --> P["Desplegar ventana modal de inspección (#modalDetCertPromotor)"]
        P --> I
    end

    subgraph Fase_Excel["5. Descarga en Hoja de Cálculo"]
        L --> Q["Solicitar dataset global de obras en certificación"]
        Q --> R["Recuperar registros consolidados de auditoría"]
        R --> S["Construir libro de cálculo estructurado con 31 columnas"]
        S --> T["Descarga automática de archivo en navegador"]
        T --> I
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Operaciones / Auditor
    participant UI as Consola Web (v_reporte_cert_promotor)
    participant Ctrl as Controlador (C_reporte_cert_promotor)
    participant Model as Modelo de Datos (M_consulta)
    participant DB as Repositorio PlanObra (MariaDB)
    participant XL as Generador de Hoja de Cálculo

    Operador->>UI: Accede a la consola de certificación
    UI->>Ctrl: Solicitar inicialización de pantalla
    Ctrl->>Ctrl: Comprobar sesión de usuario y Permiso DB 386
    Ctrl-->>UI: Cargar interfaz con selector de EECC y matriz lista
    
    Operador->>UI: Selecciona EECC y acciona "Mostrar Reporte"
    UI->>Ctrl: Solicitar agregación de obras por promotor
    Ctrl->>Model: Consultar totales de certificación por EECC
    Model->>DB: Ejecutar agregación de montos MO por promotores y estados
    DB-->>Model: Retornar matriz de resultados tabulados
    Model-->>Ctrl: Conjunto de registros consolidados
    Ctrl->>Ctrl: Formatear tabla HTML con subtotales y sumatorias
    Ctrl-->>UI: Retornar estructura de matriz construida
    UI-->>Operador: Visualizar importes de Mano de Obra por promotor

    opt Inspección Drill-down en Modal
        Operador->>UI: Hace clic en celda de promotor y situación
        UI->>Ctrl: Solicitar detalle granular de obras
        Ctrl->>Model: Consultar Itemplans y diferencias presupuestales
        Model->>DB: Extraer registros individuales de obras coincidentes
        DB-->>Model: Retornar lista de expedientes e importes
        Model-->>Ctrl: Registros de detalle
        Ctrl->>Ctrl: Maquetar grilla de 14 columnas de auditoría
        Ctrl-->>UI: Entregar grilla y activar visualización modal
        UI-->>Operador: Auditar Itemplans, saldos PEP y faltantes en pantalla
    end

    opt Descarga de Dataset en Hoja de Cálculo
        Operador->>UI: Acciona botón "Descargar Detalle"
        UI->>Ctrl: Solicitar exportación consolidada
        Ctrl->>Model: Consultar nómina completa de obras en certificación
        Model->>DB: Extraer universo de proyectos con atributos contables
        DB-->>Model: Retornar dataset extendido
        Model-->>Ctrl: Datos completos de obras
        Ctrl->>XL: Mapear 31 columnas oficiales y formatear estilos
        XL-->>Ctrl: Archivo de hoja de cálculo generado
        Ctrl-->>UI: Flujo de archivo para guardado local
        UI-->>Operador: Descarga automática de reporte_certificacion.xls
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario, Grillas y Modales
| Componente UI | Identificador DOM | Tipo de Control | Dependencia / Catálogo | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Contrata** | `#selectEECC` | Select2 Dropdown | Catálogo EECC | Opcional; permite filtrar por una Empresa Colaboradora o consolidar el total de obras activas. |
| **Botón Mostrar Reporte** | `#btnBuscar` | Botón Éxito (`btn-success`) | Disparador de Búsqueda | Envía el filtro seleccionado al servicio de consulta y refresca `#contTabla`. |
| **Botón Descargar Detalle** | `#btnExcel` | Botón Éxito (`btn-success`) | Disparador de Exportación | Despacha la solicitud para compilar y descargar el archivo de cálculo. |
| **Indicador de Carga** | `#loadGif1` | Imagen GIF Animada | Estado Transaccional | Se muestra de forma síncrona durante consultas desactivando temporalmente los botones. |
| **Contenedor Principal** | `#contTabla` | Contenedor Responsivo | Renderizado Dinámico | Aloja el bloque HTML de la tabla principal `#tableReporte`. |
| **Matriz de Certificación** | `#tableReporte` | Tabla HTML (`table-bordered`) | Generada por Backend | Presenta las dimensiones analíticas, los 5 promotores, totales y enlaces de drill-down. |
| **Modal de Inspección** | `#modalDetCertPromotor` | Modal Bootstrap (`modal-xl`) | Ventana Emergente | Contenedor modal para visualizar el desglose específico de Itemplans al accionar una celda. |
| **Contenedor Modal** | `#contRepCertPromo` | Contenedor Responsivo | Renderizado Dinámico | Aloja la tabla detallada `#tableDetalle` generada por el orquestador. |
| **Grilla de Detalle Modal** | `#tableDetalle` | DataTable JQuery | Plugin DataTables | Grilla con 14 columnas, ordenamiento y buscador interactivo para las obras del expediente. |

### 5.2 Estructura de la Matriz Principal (`#tableReporte` - 10 Columnas)
| Nº | Columna de la Matriz | Tipo de Agrupación | Descripción Operativa de Negocio |
|:---:|:---|:---:|:---|
| 1 | `SITUACIÓN` | Dimensión Fila (Nivel 1) | Clasificación operativa y financiera de la certificación del proyecto en Red Fija. |
| 2 | `ESTADO EXPEDIENTE` | Dimensión Fila (Nivel 2) | Condición del expediente técnico y administrativo de obra remitido por la contrata. |
| 3 | `ESTADO GETEC` | Dimensión Fila (Nivel 3) | Evaluación de suficiencia de saldo presupuestal en bolsa PEP (`PEP INACTIVA`, `GETEC FALTA PPTO` o conforme). |
| 4 | `ATENCIÓN GETEC` | Dimensión Fila (Nivel 4) | Indicador de viabilidad de atención técnica (`NO` cuando no cuenta con cobertura presupuestal). |
| 5 | `PROMOTOR B2B` | Métrica de Promotor (Columna) | Monto valorizado acumulado de Mano de Obra (S/.) en obras del segmento B2B / Corporativo. |
| 6 | `CONCECION` | Métrica de Promotor (Columna) | Monto valorizado acumulado de Mano de Obra (S/.) en obras del segmento de Concesión. |
| 7 | `MAYORISTA` | Métrica de Promotor (Columna) | Monto valorizado acumulado de Mano de Obra (S/.) en proyectos de operadores Mayoristas. |
| 8 | `TECNOLOGÍA` | Métrica de Promotor (Columna) | Monto valorizado acumulado de Mano de Obra (S/.) en obras técnicas de infraestructura y red. |
| 9 | `TRANSPORTE` | Métrica de Promotor (Columna) | Monto valorizado acumulado de Mano de Obra (S/.) en enlaces y redes de Transporte de fibra óptica. |
| 10 | `TOTAL GENERAL` | Sumatoria Horizontal | Total consolidado de Mano de Obra (S/.) por cada fila de la combinación de dimensiones. |

### 5.3 Estructura de la Grilla de Detalle en Modal (`#tableDetalle` - 14 Columnas)
| Nº | Columna de Detalle | Tipo de Dato | Descripción de Negocio |
|:---:|:---|:---:|:---|
| 1 | `#` | Numérico | Correlativo secuencial de la obra en el resultado. |
| 2 | `SITUACIÓN` | Texto | Clasificación de situación de obra evaluada. |
| 3 | `ESTADO EXPEDIENTE` | Texto | Estado documental del expediente técnico. |
| 4 | `ESTADO GETEC` | Texto | Diagnóstico de disponibilidad presupuestal de la bolsa PEP. |
| 5 | `ATENCIÓN GETEC` | Texto | Indicador de viabilidad de gestión en GETEC. |
| 6 | `PROMOTOR` | Texto | Canal o área de negocio responsable asignada. |
| 7 | `ITEMPLAN` | Alfanumérico (13) | Código unívoco del proyecto de obra en Red Fija. |
| 8 | `ESTADO PLAN` | Texto | Estado operativo transaccional vigente del Itemplan. |
| 9 | `COSTO PO ACTIVA` | Decimal (S/.) | Valor total de Mano de Obra en órdenes de trabajo activas (`PO`). |
| 10 | `COSTO ULT. TRANSACCION` | Decimal (S/.) | Costo unitario atendido en la última transacción de Orden de Compra. |
| 11 | `DIFERENCIA` | Decimal (S/.) | Diferencial de costo (`costo_po_mo - costo_unitario_mo`). |
| 12 | `PEP1` | Alfanumérico | Código de imputación presupuestal cabecera en SAP. |
| 13 | `MONTO DISPONIBLE` | Decimal (S/.) | Saldo presupuestal temporal remanente en la bolsa PEP (`sap_detalle`). |
| 14 | `FALTANTE` | Decimal (S/.) | Brecha de presupuesto no cubierta por la bolsa PEP (`diferencia - monto_disponible`). |

### 5.4 Estructura de Campos Exportados (31 Columnas Oficiales en Hoja de Cálculo)
El servicio exportador estructura la hoja de cálculo con las siguientes columnas exactas de negocio:

| Nº | Encabezado de Columna | Campo de Origen | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código Itemplan | Alfanumérico (13) | Identificador unívoco del proyecto de despliegue en Red Fija. |
| 2 | `ESTADO GETEC` | Diagnóstico de Saldo | Texto | Diagnóstico de saldo presupuestal en SAP (`PEP INACTIVA`, `GETEC FALTA PPTO`). |
| 3 | `ATENCION GETEC` | Viabilidad de Atención | Texto | Indicador de aprobación operativa para gestión presupuestal (`NO` o vacío). |
| 4 | `PROYECTO` | Proyecto | Texto | Nombre descriptivo del macroproyecto de infraestructura. |
| 5 | `SUBPROYECTO` | Subproyecto | Texto | Subproyecto específico técnico asignado a la obra. |
| 6 | `EECC` | Contratista | Texto | Razón social de la Empresa Colaboradora contratista responsable. |
| 7 | `ESTADO PLAN` | Estado Operativo | Texto | Estado transaccional operativo del Itemplan en la máquina de estados. |
| 8 | `SOLIC_TRANSACCION_OC` | Solicitud OC | Alfanumérico | Código de solicitud de transacción de Orden de Compra asociada. |
| 9 | `ORDEN DE COMPRA` | Orden de Compra SAP | Alfanumérico | Número de Orden de Compra emitida y registrada en SAP ERP. |
| 10 | `TRANSACCION DE OC` | Transacción de OC | Texto | Tipo de transacción contable ejecutada sobre la Orden de Compra. |
| 11 | `ESTADO DE SOLIC_OC` | Estado de Solicitud | Texto | Estado actual de tramitación de la solicitud de Orden de Compra. |
| 12 | `COSTO PO ACTIVA` | Valor Mano de Obra PO | Decimal (S/.) | Valor total de Mano de Obra en órdenes de trabajo activas. |
| 13 | `COSTO TRANSACCION OC` | Costo Transacción OC | Decimal (S/.) | Importe económico formal registrado en la transacción de OC. |
| 14 | `COSTO ULT TRANSACCION ATENDIDA` | Costo Atendido OC | Decimal (S/.) | Costo unitario de Mano de Obra atendido y validado en la última transacción. |
| 15 | `DIFERENCIA` | Variación Neta | Decimal (S/.) | Variación neta entre la PO activa y la última transacción atendida. |
| 16 | `ESTADO EXPEDIENTE` | Estado Expediente | Texto | Condición técnica y administrativa del expediente de liquidación. |
| 17 | `SITUACION` | Situación de Obra | Texto | Situación presupuestal y de certificación del Itemplan. |
| 18 | `FECHA PRELIQUIDACION` | Preliquidación | Fecha / Timestamp | Fecha formal de preliquidación técnica de la obra. |
| 19 | `FECHA EXPEDIENTE` | Recepción Expediente | Fecha / Timestamp | Fecha de ingreso o registro del expediente de liquidación. |
| 20 | `FECHA EXPEDIENTE VALIDADO` | Expediente Validado | Fecha / Timestamp | Fecha en que el expediente técnico fue aprobado por supervisión. |
| 21 | `FECHA CERTIFICACION` | Certificación Final | Fecha / Timestamp | Fecha de certificación contable y económica definitiva. |
| 22 | `FASE` | Año / Fase | Texto / Año | Año o fase de planificación financiera del despliegue (ej. 2024, 2025). |
| 23 | `PROMOTOR` | Promotor Asignado | Texto | Línea o canal de negocio asignado (`B2B`, `CONCESION`, `MAYORISTA`, etc.). |
| 24 | `JEFATURA` | Jefatura Zonal | Texto | Jefatura zonal responsable de la supervisión técnica del proyecto. |
| 25 | `PARALIZADO` | Estado Paralización | Texto / Flag | Indicador de suspensión temporal o paralización de la obra. |
| 26 | `PEP 1` | Elemento PEP Principal | Alfanumérico | Elemento PEP principal de asignación presupuestal SAP. |
| 27 | `MONTO DISPONIBLE PEP` | Saldo Bolsa PEP | Decimal (S/.) | Saldo presupuestal remanente disponible en la bolsa del elemento PEP en SAP. |
| 28 | `FALTANTE` | Déficit Financiero | Decimal (S/.) | Importe de déficit presupuestal requerido para completar la certificación. |
| 29 | `PEP 2` | Elemento PEP Secundario | Alfanumérico | Elemento PEP secundario o complementario de la obra. |
| 30 | `SOLICITUD EXCESO` | Exceso de Obra | Texto / Flag | Indicador de existencia de trámite formal de exceso de obra. |
| 31 | `SOLICITUD VR` | Vale de Reserva | Texto / Flag | Indicador de existencia de trámite de Vale de Reserva presupuestal. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no detectada o expirada | `MSG-GLO-001` | `ERR_SESSION_TIMEOUT` | Seguridad y Accesos | Redirección inmediata hacia la pantalla de autenticación de usuarios. | *"Su sesión ha expirado o no cuenta con credenciales activas. Por favor inicie sesión nuevamente."* |
| Operador carece del Permiso DB `386` en su perfil | `MSG-GLO-002` | `ERR_UNAUTHORIZED_ACCESS` | Seguridad y Accesos | Bloqueo preventivo de ejecución y redirección al punto de control de acceso. | *"No cuenta con los privilegios requeridos para consultar el Reporte de Certificación por Promotor."* |
| Invocación al servicio de búsqueda genera excepción en consulta analítica | `MSG-FIJ-001` | `EXIT_ERROR_TABLA` | Operaciones Fija / TI | Captura controlada y retorno de estructura con estado de fallo. | *"Aviso: Ocurrió un error al procesar el reporte de certificación por promotor. Intente nuevamente."* |
| Falla al recuperar el desglose detallado de expedientes en modal | `MSG-FIJ-002` | `EXIT_ERROR_DETALLE` | Operaciones Fija / TI | Liberación del indicador de espera y despliegue de alerta flotante de notificación. | *"Aviso: No fue posible cargar el detalle de expedientes para la celda seleccionada."* |
| Error en procesamiento o estructuración de hoja de cálculo en memoria | `MSG-FIJ-003` | `EXIT_ERROR_EXCEL` | Arquitectura / Backend | Detención del flujo de exportación y liberación del indicador de espera en consola. | *"Aviso: Error al generar el archivo de reporte de certificación. Por favor verifique los criterios de búsqueda."* |
| Búsqueda retorna dataset sin registros para la contrata evaluada | `MSG-FIJ-004` | `INFO_EMPTY_DATASET` | Operaciones Fija | Renderizado de cabecera estándar con cuerpo tabular sin filas transaccionales. | *"No se encontraron registros de obras en proceso de certificación para los filtros aplicados."* |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
- **Permiso Requerido:** Identificador de Permiso DB `386`, catalogado bajo el nodo superior `239` (`Reportes`) dentro del módulo paquetizado (`2`).
- **Validación de Identidad:** Comprobación estricta de las credenciales de sesión activa del operador y evaluación contra la jerarquía de opciones autorizadas.
- **Perfiles con Privilegio Habilitado:** Exclusivo para analistas y jefaturas con facultades de auditoría de contratos y control presupuestal de despliegue en Red Fija (Administrador, Territorio Ingeniería Soporte, Territorio Ingeniería Gestor).

### 7.2 Transaccionalidad y Gobernanza de Datos
- **Consola de Solo Lectura:** El módulo opera con naturaleza estricta de consulta analítica. No ejecuta mutaciones de estado, creaciones ni depuraciones sobre las tablas de inventario u órdenes de trabajo.
- **Auditoría de Ingesta Previa:** La interfaz cuenta con trazabilidad del último archivo de listado de bolsas PEP cargado en la plataforma mediante el registro histórico de operaciones.
- **Aislamiento Presupuestal:** Exclusión automática de tipologías no pertinentes (como obras de tecnología HFC o expedientes en estados finales cerrados o cancelados), garantizando que los gestores analicen únicamente el portafolio vivo pendiente de liquidación.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola Matricial de Certificación por Promotores [HU-FIJ-265]
* **Propósito Operativo:** Proveer la consola web interactiva para visualizar y filtrar por Empresa Colaboradora la matriz consolidada de certificación en Red Fija, totalizando la inversión en Mano de Obra (S/.) por cada uno de los 5 promotores comerciales y técnicos (`B2B`, `CONCESION`, `MAYORISTA`, `TECNOLOGIA`, `TRANSPORTE`), con subtotales automáticos por Situación Operativa y totales generales.
* **Criterios de Entrada:** Usuario autenticado con sesión válida y Permiso DB `386` asignado en su perfil, accediendo a `/repCertPromotor`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa y árbol de permisos (`RN-GLO-002`).
  - Obtener catálogo de contratas activas para filtrado opcional.
  - Agregar montos de Mano de Obra redondeados en moneda nacional (S/.) desde las entidades maestras de proyectos, órdenes de trabajo y saldos SAP.
  - Agrupar métricas respetando las dimensiones de Situación, Estado de Expediente, Estado GETEC y Atención GETEC.
  - Generar dinámicamente subtotales destacados por cada bloque de Situación y calcular la sumatoria horizontal por fila y vertical general.
* **Resultado y Efecto de Negocio:** Visibilidad en tiempo real del saldo económico de Mano de Obra pendiente de certificar y de la salud presupuestal de los proyectos frente a las bolsas PEP de SAP.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `filtrarTabla()` y `makeHTLMTablaConsulta()` en controlador `C_reporte_cert_promotor.php`.

#### Capacidad 2: Drill-down de Expedientes y Exportación Detallada (31 Columnas) [HU-FIJ-266]
* **Propósito Operativo:** Permitir la inspección individual de los proyectos de obra (`Itemplans`) que conforman cada importe numérico de la matriz en ventana modal interactiva, y facultar la descarga masiva del dataset completo a hoja de cálculo con los 31 atributos oficiales de fiscalización contable.
* **Criterios de Entrada:** Clic sobre un hipervínculo numérico de promotor en `#tableReporte` o pulsación del botón *"Descargar Detalle"* (`#btnExcel`).
* **Lógica de Decisión y Reglas de Negocio:**
  - En drill-down: recuperar los metadatos contextuales (`promotor`, `situacion`, `estadoExpediente`, `estadoGetec`, `atencionGetec`, `eecc`), invocar la consulta de detalle de obras, construir la tabla `#tableDetalle` con 14 columnas de evaluación e inicializar el modal `#modalDetCertPromotor` con funcionalidades de búsqueda y paginación.
  - En exportación: procesar el filtro de contrata, compilar el dataset global de obras en certificación, maquetar las 31 columnas oficiales aplicando zoom al 85%, bordes delgados completos y cabeceras en negrita, y transmitir el flujo binario para guardado local con el nombre `reporte_certificacion.xls`.
* **Resultado y Efecto de Negocio:** Suministro de evidencia granular para los comités de aprobación financiera de obras y soporte a las áreas contables en la conciliación de órdenes de compra con SAP ERP.
* 📌 *Traza Legacy de Verificación:* Métodos `getDetalleRepCertPromotor()`, `makeHTLMTablaDetalle()` y `getExcelCertiPromotor()` en controlador `C_reporte_cert_promotor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités Semanales de Certificación y Liquidación:** Evaluación de expedientes observados o detenidos por insuficiencia de fondos en elementos PEP para reprogramación financiera.
2. **Conciliación de Cuentas por Pagar y Órdenes de Compra:** Análisis de discrepancias entre órdenes de trabajo activas de contratistas y transacciones atendidas en SAP ERP.
3. **Gestión de Trámites de Ampliación Presupuestal:** Detección oportuna de obras en estado `GETEC FALTA PPTO` para disparo de solicitudes de exceso o vales de reserva.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta y Renderizado de la Matriz Consolidada de Certificación (Happy Path)
* **Dado que** un Gestor de Red Fija con rol autorizado y Permiso DB `386` ingresa a la consola `/repCertPromotor`,
* **Cuando** selecciona una Empresa Colaboradora (o mantiene la opción global) y pulsa el botón *"Mostrar Reporte"* (`#btnBuscar`),
* **Entonces** el sistema procesa la solicitud asíncrona, desactiva temporalmente los controles mostrando el indicador de carga, y renderiza la tabla `#tableReporte` con las dimensiones de Situación, Estado de Expediente, Estado GETEC, Atención GETEC, las columnas numéricas de los 5 promotores (`B2B`, `CONCESION`, `MAYORISTA`, `TECNOLOGIA`, `TRANSPORTE`), subtotales destacados por Situación y el Total General consolidado.

#### Escenario 2: Inspección Granular de Expedientes en Ventana Modal (Drill-down)
* **Dado que** la matriz de certificación despliega registros con importes económicos mayores a cero,
* **Cuando** el usuario hace clic sobre el enlace numérico correspondiente a una celda de promotor,
* **Entonces** el sistema transmite los atributos contextuales de la celda seleccionada, retorna la grilla `#tableDetalle` con 14 columnas de auditoría técnica y presupuestal, y despliega la ventana modal `#modalDetCertPromotor` con funcionalidades de búsqueda y paginación interactivas.

#### Escenario 3: Exportación Completa a Hoja de Cálculo con 31 Columnas Oficiales
* **Dado que** el operador requiere el detalle completo de las obras para conciliación financiera externa,
* **Cuando** acciona el botón *"Descargar Detalle"* (`#btnExcel`),
* **Entonces** el sistema compila el dataset global de auditoría, genera el archivo binario estructurado con exactamente 31 columnas de trazabilidad contable y estilos de borde aplicados, entregando el archivo para descarga automática en el explorador como `reporte_certificacion.xls`.
