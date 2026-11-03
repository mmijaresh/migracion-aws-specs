---
flow_id: "FL-FIJ-RT-REPMATSAPPO"
name: "Reporte SAP Materiales PO por Proyecto / PEP (TDP)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: null
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-263"
    - "HU-FIJ-264"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/repMatSapPO"
  permission_db_id: 340
  controller: "cf_reportes_v/C_reporte_proy_pep_mat_sap_po.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repMatSapPO.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Reporte SAP Materiales PO por Proyecto / PEP (TDP) (`/repMatSapPO`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPMATSAPPO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_proy_pep_mat_sap_po.php`  
> **Permiso ID:** `340` (Hijo - Reporte MAT - TDP) | **Permiso Padre:** `239` (Reportes) | **Módulo:** `2` (Paquetizado)  
> **Ruta Principal:** `/repMatSapPO` | **Endpoints Hermanos:** `/procesarExcelPEPs`, `/getReporteSapMatPO`, `/getExcelRepSapMatPO`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-263`, `HU-FIJ-264`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Revisión por Analista Funcional)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo Operativo
Proveer a la Gerencia de Control de Gestión y a los Gestores de Red Fija de Telefónica del Perú (TDP) de una consola analítica de control presupuestal para auditar y fiscalizar los materiales de órdenes de compra pendientes de contabilización en SAP, agrupados por Proyecto macro y Elemento PEP SAP, desglosando los importes comprometidos por cada una de las contratas operativas (CAM, Cobra, Comfica, Dominion, Ezentis, Lari, Liteyca) y posibilitando la exportación transaccional a CSV.

### 1.2 Matriz RACI Operacional
| Actividad / Hito Operativo | Gestor de Red Fija | Administrador de Sistema | Analista Financiero TDP | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Ingesta de Listado PEP (`#archivo`, `#btnProcesar`)** | **R / A** | I | C | **S** (`Validar Archivo y Registrar Log`) |
| **2. Carga y Filtro de Matriz Consolidada (`#tableReporte`)** | **A** | I | I | **S** (`Totalizar Saldos Pendientes por Contrata`) |
| **3. Exportación Transaccional a CSV (`#btnExcel`)** | **R / A** | I | I | **S** (`Generar Archivo CSV con 15 Columnas`) |

*Definiciones RACI: **R**esponsable de la ejecución, **A**probador final, **C**onsultado, **I**nformado, **S**oporte del sistema.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. El usuario debe poseer una sesión activa en la plataforma.
2. Contar con el Permiso DB `340` (`Reporte MAT - TDP`) asociado a su perfil operativo.
3. Carga previa o en sesión de un archivo Excel de Elementos PEP (`listado_pep_reporte_1`) para delimitar el alcance del cruce presupuestal.

### 2.2 Contratas Operativas Evaluadas en Matriz
| Contrata | Código en Columna | Tipo de Monto Acumulado |
|---|:---:|---|
| **CAM Perú** | `CAM` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Cobra Perú** | `COBRA` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Comfica** | `COMFICA` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Dominion** | `DOMINION` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Ezentis** | `EZENTIS` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Lari** | `LARI` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |
| **Liteyca** | `LITEYCA` | Suma de Materiales pendiente de contabilizar en SAP (S/.) |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Ingesta de PEPs, Visualización y Exportación
1. **Fase de Ingesta:** El operador puede subir un nuevo archivo Excel con códigos PEP mediante el control `#archivo` y accionar `#btnProcesar`. El backend procesa las filas, registra el log en `log_carga_listado_pep` y actualiza la etiqueta `#tituLogReporte`.
2. **Fase de Consulta:** El usuario pulsa `#btnBuscar` para disparar `filtrarTabla()`. El sistema ejecuta la agregación en base de datos cruzando `planobra`, `planobra_po` y `materiales_fija_sap`, renderizando la matriz `#tableReporte` con totales por contrata y total general.
3. **Fase de Descarga:** Al accionar `#btnExcel`, el sistema ejecuta `getExcelReporte()` generando un stream directo hacia el navegador en formato CSV con el detalle de los materiales.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)
```mermaid
flowchart TD
    subgraph INICIO["Autenticación y Carga"]
        A["🟢 Operador solicita acceso al módulo"] --> B{"¿Sesión iniciada y Permiso DB 340?"}
        B -- NO --> C["Redirigir a Pantalla de Autenticación"]
        B -- SÍ --> D["Cargar Consola de Reporte SAP Materiales PO"]
        D --> E["Recuperar Último Log de Carga de Listado PEP"]
    end

    subgraph INGESTA["Carga de Archivo PEP"]
        E --> F{"¿Desea cargar nuevo listado PEP?"}
        F -- SÍ --> G["Seleccionar Archivo Excel (#archivo)"]
        G --> H["Pulsar Cargar (#btnProcesar)"]
        H --> I["Validar e Insertar PEPs en Tabla Temporal"]
        I --> J["Actualizar Etiqueta de Fecha de Registro"]
        J --> K["Habilitar Consulta Consolidada"]
        F -- NO --> K
    end

    subgraph CONSULTA["Visualización y Exportación"]
        K --> L["Accionar Botón de Búsqueda (#btnBuscar)"]
        L --> M["Ejecutar Agregación por Proyecto, PEP y Contratas"]
        M --> N["Renderizar Grilla de 13 Columnas con Totales"]
        N --> O{"¿Exportar Data Detallada?"}
        O -- SÍ --> P["Pulsar Botón Exportar (#btnExcel)"]
        P --> Q["Generar Archivo CSV con 15 Columnas Transaccionales"]
        Q --> R["Descarga Automática de reporte.csv"]
        R --> Z["🔴 Fin del Proceso"]
        O -- NO --> Z
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Red Fija
    participant UI as Consola Web (v_reporte_proy_pep_mat_sap_po)
    participant Ctrl as Controlador (C_reporte_proy_pep_mat_sap_po)
    participant Model as Modelo de Datos (M_consulta)
    participant DB as Base de Datos Transaccional

    Operador->>UI: Accede a /repMatSapPO
    UI->>Ctrl: Solicitar Carga de Pantalla Principal
    Ctrl->>Ctrl: Validar Permiso DB 340
    Ctrl->>Model: getUltimoLogCargaListadoPEP('1')
    Model->>DB: Consultar Último Log Registrado
    DB-->>Model: Retornar Registro de Log
    Model-->>Ctrl: Fecha y Estado de Carga
    Ctrl-->>UI: Cargar Vista con Título de Log y Grilla Inicial

    opt Carga de Nuevo Listado PEP
        Operador->>UI: Selecciona Archivo Excel y pulsa "Cargar"
        UI->>Ctrl: Enviar Archivo Multipart (procesarExcelPEPs)
        Ctrl->>Ctrl: Procesar Hoja de Cálculo (leerExcelPEP)
        Ctrl->>Model: Insertar PEPs en listado_pep_reporte_1 y Registrar Log
        Model->>DB: Persistir Transacción
        DB-->>Model: Éxito
        Model-->>Ctrl: Array de PEPs Procesados
        Ctrl-->>UI: Retornar Éxito y Nuevo Título de Log
        UI-->>Operador: Notificación "Se cargó correctamente el archivo y la tabla"
    end

    Operador->>UI: Pulsa "Buscar"
    UI->>Ctrl: Solicitar Filtrado (getReporteSapMatPO)
    Ctrl->>Model: getReporteProyPepMatSapPO(arrayPEP)
    Model->>DB: Ejecutar Agrupación de Saldos por Proyecto, PEP y Contrata
    DB-->>Model: Retornar Filas Agrupadas
    Model-->>Ctrl: Data Procesada
    Ctrl->>Ctrl: Construir Tabla HTML tableReporte con 13 Columnas
    Ctrl-->>UI: Retornar HTML de la Grilla
    UI-->>Operador: Visualizar Saldos Pendientes de Contabilizar por Contrata

    opt Exportación a CSV
        Operador->>UI: Pulsa "Exportar"
        UI->>Ctrl: Solicitar Descarga (getExcelRepSapMatPO)
        Ctrl->>Model: generarExcelRepSapMatPO2(arrayPEP)
        Model->>DB: Consultar 15 Columnas Transaccionales de Detalle
        DB-->>Model: Retornar Registros de Detalle
        Model-->>Ctrl: Array de Materiales
        Ctrl->>Ctrl: Construir Stream CSV con Tabuladores
        Ctrl-->>UI: Enlace de Descarga de reporte.csv
        UI-->>Operador: Descarga de Archivo CSV
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario y Filtro
| Elemento UI | Identificador DOM | Tipo de Control | Descripción Operativa |
|---|---|---|---|
| **Selector de Archivo** | `#archivo` | Input File | Permite seleccionar el archivo Excel con el listado de Elementos PEP. |
| **Botón de Carga** | `#btnProcesar` | Botón Primario | Procesa el archivo Excel e inserta los PEPs en la tabla temporal. |
| **Botón de Búsqueda** | `#btnBuscar` | Botón Primario | Dispara la consulta consolidada y renderiza la grilla `#tableReporte`. |
| **Botón Exportar CSV** | `#btnExcel` | Botón Éxito | Dispara la generación y descarga directa del archivo CSV transaccional. |
| **Etiqueta de Log** | `#tituLogReporte` | Label Dinámico | Muestra la fecha y hora del último listado de PEPs cargado. |
| **Contenedor de Tabla** | `#contTabla` | Contenedor Dinámico | Aloja la matriz principal `#tableReporte`. |

### 5.2 Estructura de Campos Exportados (15 Columnas Oficiales en CSV)
| Nº | Columna | Descripción de Negocio | Tipo de Dato |
|:---:|:---|:---|:---:|
| 1 | `ITEMPLAN` | Código identificador único del Itemplan u obra | Alfanumérico |
| 2 | `PROYECTO` | Nombre descriptivo del macroproyecto | Texto |
| 3 | `EMPRESA COLABORADORA` | Nombre de la Empresa Colaboradora (EECC) | Texto |
| 4 | `JEFATURA` | Jefatura zonal responsable de la supervisión | Texto |
| 5 | `PEP` | Código del Elemento PEP SAP | Alfanumérico |
| 6 | `CODIGO PO` | Código de la Orden de Compra / Pedido de Obra | Alfanumérico |
| 7 | `ESTADO PO` | Estado operativo actual del PO | Texto |
| 8 | `VALE DE RESERVA` | Número del Vale de Reserva de Materiales | Alfanumérico |
| 9 | `CODIGO MATERIAL` | Código SAP del material utilizado | Alfanumérico |
| 10 | `DESCRIPCION DE MATERIAL` | Nombre técnico y comercial del material | Texto |
| 11 | `CANTIDAD SOLICITADA` | Cantidad de material solicitada en el vale | Numérico |
| 12 | `CANTIDAD RETIRADA` | Cantidad de material efectivamente retirada de almacén | Numérico |
| 13 | `CANTIDAD PDT A CONTABILIZAR` | Cantidad física pendiente de contabilización en SAP | Numérico |
| 14 | `DEVOLUCION PDT A CONTABILIZAR` | Cantidad devuelta pendiente de regularizar en SAP | Numérico |
| 15 | `PRECIO MATERIAL` | Valor unitario valorizado del material | Decimal |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Escenario de Excepción | Código Formal SSOT | Condición Técnica Evaluada | Tipo de Impacto | Comportamiento del Sistema | Notificación al Usuario |
|---|:---:|---|:---:|---|---|
| **Sesión Expirada** | `MSG-GLO-001` | `usernameSession == null` | Bloqueante | Redirección inmediata a login | Redirección sin mensaje emergente |
| **Acceso Denegado por Permisos** | `MSG-GLO-002` | `hasPermiso == false (Permiso 340)` | Bloqueante | Denegación de acceso | Redirección al inicio de sesión |
| **Archivo no Seleccionado** | `MSG-FIJ-001` | Adjunto no provisto en la petición | Operativo | Bloqueo de procesamiento | "Debe seleccionar un archivo para cargar" |
| **Falla al Procesar Excel PEP** | `MSG-FIJ-002` | Error en librería PhpSpreadSheet al leer archivo | Operativo | Bloqueo de ingesta y rollback de log | Notificación emergente de error |
| **Sin PEPs para Exportación** | `MSG-FIJ-003` | `countListadoPEPReporte1() == 0` | Bloqueante | Bloqueo de generación CSV | "Debe cargar un archivo excel, para generar el reporte!!" |
| **Error en Conexión a Base de Datos** | `MSG-FIJ-004` | `catch(Exception)` en consultas | Crítico | Retorno de bandera de error con mensaje técnico | Notificación emergente de error |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso Basado en Roles (RBAC)
- **Permiso Requerido:** Identificador de Permiso DB `340` (`Reporte MAT - TDP`), configurado bajo el nodo padre `239` (Reportes) dentro del módulo paquetizado (`2`).
- **Verificación de Sesión:** Cada llamada a los endpoints hermanos (`procesarExcelPEPs`, `getReporteSapMatPO`, `getExcelRepSapMatPO`) valida la sesión activa y la correspondencia de permisos del usuario.

### 7.2 Transaccionalidad y Trazabilidad de Auditoría
- **Log de Carga PEP:** Toda ingesta de listado PEP registra fecha, usuario transaccional y cantidad de registros en la tabla de auditoría `log_carga_listado_pep`.
- **Limpieza de Archivos Temporales:** Los archivos temporales generados en el servidor son eliminados tras su lectura o descarga para evitar fuga de memoria o almacenamiento huérfano.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Ingesta de Listado PEP y Tablero de Saldos por Contrata [HU-FIJ-263]
* **Propósito Operativo:** Permitir la carga del archivo Excel con Elementos PEP y calcular la matriz consolidada de importes de materiales pendientes de contabilizar desglosados por contrata y proyecto.
* **Criterios de Entrada:** Usuario con Permiso DB `340` autenticado en `/repMatSapPO`.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar estructura del archivo Excel cargado.
  - Insertar registros en la tabla temporal de PEPs y registrar log de auditoría.
  - Ejecutar agregaciones con redondeo de importes de materiales por cada una de las 7 contratas operativas.
* **Resultado y Efecto de Negocio:** Visibilidad inmediata de los importes de materiales comprometidos y pendientes de imputación presupuestal en SAP.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `procesarExcelPEPs()`, `filtrarTabla()` y `makeHTLMTablaConsulta()` en `C_reporte_proy_pep_mat_sap_po.php`.

#### Capacidad 2: Exportación Detallada de Materiales a CSV [HU-FIJ-264]
* **Propósito Operativo:** Generar y descargar el expediente plano en formato CSV con el detalle de los materiales, órdenes de compra y vales de reserva de los PEPs consultados.
* **Criterios de Entrada:** Pulsar botón `#btnExcel` tras haber cargado un listado PEP válido.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificar que existan registros en `listado_pep_reporte_1`.
  - Extraer las 15 columnas transaccionales requeridas para comités de finanzas y logística.
  - Generar stream de salida con tabuladores en codificación compatible.
* **Resultado y Efecto de Negocio:** Entrega de la base de datos detallada para auditoría contable y conciliación de inventarios con los contratistas.
* 📌 *Traza Legacy de Verificación:* Métodos `getExcelReporte()` y `getExcelRepSapMatPO` en `C_reporte_proy_pep_mat_sap_po.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Contabilidad y Finanzas TDP:** Conciliación mensual de cuentas de materiales en tránsito contra el ERP SAP.
2. **Auditoría de Almacenes y Logística:** Control de materiales entregados en vales de reserva pendientes de cierre operativo por parte de las contratistas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Carga Exitosa de Archivo PEP y Renderizado de Matriz (Happy Path)
* **Dado que** un Gestor de Red Fija con Permiso DB `340` accede a `/repMatSapPO`,
* **Cuando** selecciona un archivo Excel válido con códigos PEP y presiona "Cargar",
* **Entonces** el sistema procesa el archivo, actualiza la etiqueta de log con la fecha actual y permite consultar la matriz con el desglose de importes para CAM, Cobra, Comfica, Dominion, Ezentis, Lari y Liteyca.

#### Escenario 2: Intento de Exportación sin Carga Previa de PEP
* **Dado que** el operador no ha cargado ningún archivo PEP en el sistema,
* **Cuando** pulsa el botón "Exportar",
* **Entonces** el sistema bloquea la descarga y presenta la notificación emergente de aviso `MSG-FIJ-003`: "Debe cargar un archivo excel, para generar el reporte!!".

#### Escenario 3: Generación y Descarga Exitosa de Archivo CSV
* **Dado que** existe un listado PEP activo y la matriz muestra información de saldos,
* **Cuando** el usuario hace clic en el botón "Exportar",
* **Entonces** el sistema genera en tiempo real el archivo `reporte.csv` conteniendo exactamente las 15 columnas transaccionales oficiales.
