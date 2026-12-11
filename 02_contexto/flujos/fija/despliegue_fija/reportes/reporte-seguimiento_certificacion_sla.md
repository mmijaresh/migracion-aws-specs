---
flow_id: "FL-FIJ-RT-REPCERTSLA"
name: "Reporte Seguimiento de Certificación SLA"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Reportes de Certificación"
  priority: "Major"
  labels: ["fija", "reportes", "certificacion", "sla"]
  child_stories:
    - "HU-FIJ-REP-SLA-01"
    - "HU-FIJ-REP-SLA-02"
legacy_trace:
  route: "/repCertSla"
  permission_db_id: 328
  controller: "cf_reportes_v/C_reporte_certificacion_sla.php"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_repCertSla.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-REP-001"
  - "RN-FIJ-REP-002"
  - "RN-FIJ-REP-003"
---

# Reporte Seguimiento de Certificación SLA (`/repCertSla`)

> **Identificador del Flujo:** `FL-FIJ-RT-REPCERTSLA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_reportes_v/C_reporte_certificacion_sla.php`  
> **Permiso ID:** `328` (`Seguimiento De Certificacion`, Permiso Padre: `239` - `Reportes`, Módulo: Paquetizado) | **Ruta:** `/repCertSla`  
> **Endpoints Hermanos:** `/filtrarRepCertSla` (filtrado analítico), `/makeExcelPdtDetCert` (exportación tabular de detalle)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-REP-SLA-01`, `HU-FIJ-REP-SLA-02`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-REP-001`, `RN-FIJ-REP-002`, `RN-FIJ-REP-003`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer a la Gerencia de Operaciones de Red Fija, Gestores de Certificación y Empresas Colaboradoras una consola analítica de control temporal y cumplimiento de Acuerdos de Nivel de Servicio (SLA) para el ciclo de certificación presupuestal y liquidación de obras. El tablero evalúa los tiempos de permanencia y envejecimiento de las obras en dos etapas críticas de la certificación:

1. **Sin Expediente (`2. EECC: PENDIENTE ENTREGA EXPEDIENTE`):** Obras culminadas o truncas pendientes de remisión del expediente técnico y documental por parte de la contratista (EECC).
2. **Sin Validación (`3. DESPLIEGUE: VALIDACION DE OBRA`):** Expedientes entregados que se encuentran en proceso de revisión técnica por la supervisión interna (Nivel 1 o Nivel 2).

El motor analítico clasifica el volumen volumétrico de obras (cantidad de Itemplans) y el importe económico de Mano de Obra (Soles) en 5 rangos de antigüedad operativa (`0 - 3 días`, `4 - 7 días`, `8 - 15 días`, `16 - 30 días` y `> 30 días`), consolidando subtotales por macroproyecto y facilitando la descarga detallada en hoja de cálculo para auditoría y conciliación contable.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Certificación (TDP) | Empresa Colaboradora (EECC) | Supervisor de Ingeniería | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola y Verificación RBAC (Permiso 328)** | **A / R** | R | C | **S** |
| **2. Configuración de Parámetros de Análisis (Estado, Situación, Fase, Indicador)** | **A / R** | R | C | **S** |
| **3. Generación y Despliegue de Matriz de Antigüedad SLA por Proyecto** | I | I | C | **R** |
| **4. Extracción de Detalle Operativo en Hoja de Cálculo con Métricas de Tiempo Efectivo** | **A / R** | R | C | **S** |

*Convenciones RACI:* **R:** Responsable de la Ejecución; **A:** Aprobador / Rendición de Cuentas; **C:** Consultado; **I:** Informado; **S:** Soporte Operativo del Sistema.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Acceso
1. El usuario debe poseer una sesión válida y autenticada en la plataforma bajo `RN-GLO-002` (`usernameSession`).
2. El perfil de usuario (`idPerfilSession`) debe contar con el Permiso DB `328` (`Seguimiento De Certificacion`), dependiente del agrupador funcional de menús `239` (Reportes), habilitado para los perfiles autorizados:
   - **Territorio Ingeniería Contratas** (Perfil ID: `127`)
   - **TI Soporte** (Perfil ID: `149`)
3. Conexión de lectura operativa con las entidades maestras de Red Fija: `planobra`, `lista_fija`, `pqt_solicitud_aprob_partidas_adicionales`, `subproyecto`, `proyecto`, `estadoplan`, `empresacolab` y `fase`.
4. El operador debe seleccionar obligatoriamente al menos una Fase presupuestal en el selector múltiple `#selectFase` para habilitar el procesamiento.

### 2.2 Catálogos de Dominio Aplicables

#### Catálogo de Situación de Certificación
| Código Valor | Denominación de Negocio | Condición Operativa en Lista Fija |
|:---:|:---|:---|
| `1` | `SIN EXPEDIENTE` | La obra se encuentra en situación `2. EECC: PENDIENTE ENTREGA EXPEDIENTE`, a cargo de la contratista. |
| `2` | `SIN VALIDACION` | La obra se encuentra en situación `3. DESPLIEGUE: VALIDACION DE OBRA`, a cargo de supervisión interna. |

#### Catálogo de Estados de Obra Evaluados
| Código Valor | Denominación de Negocio | Filtro de Estados de Plan (`idEstadoPlan`) |
|:---:|:---|:---|
| `1` | `TODOS` | Incluye obras en estado Pre Liquidado [9], Terminado [4], En Verificación [21] y Trunco [10]. |
| `2` | `EJECUTADOS` | Incluye obras ejecutadas en estado Pre Liquidado [9], Terminado [4] y En Verificación [21]. |
| `3` | `TRUNCOS` | Incluye exclusivamente obras en estado Trunco [10]. |

#### Catálogo de Pendiente de Gestión
| Código Valor | Denominación de Negocio | Alcance de Filtrado Operativo |
|:---:|:---|:---|
| `1` | `TODOS` | Todas las obras en la situación seleccionada sin discriminación de gestiones pendientes. |
| `2` | `PDT BANDEJA EXCESO` | Obras que registran solicitudes pendientes en bandeja de exceso de obra. |
| `3` | `PDT GESTION VR` | Obras con solicitudes pendientes en la bandeja de gestión de Vale de Reserva (VR). |
| `4` | `PDT BANDEJA EXCESO + GESTION VR` | Obras que combinan solicitudes pendientes de exceso de obra y Vale de Reserva simultáneamente. |

#### Catálogo de Indicadores de Medición
| Código Valor | Denominación de Negocio | Dimensión Evaluada en la Grilla |
|:---:|:---|:---|
| `1` | `ITEMPLAN` | Despliega el conteo volumétrico de obras (cantidad de Itemplans) por celda temporal. |
| `2` | `SOLES` | Despliega el importe acumulado valorizado de Mano de Obra en Moneda Nacional (S/.) por celda temporal. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Carga Inicial y Configuración de Parámetros de Filtro
1. **Acceso a la Consola:** El usuario navega hacia `/repCertSla`. El orquestador valida la sesión activa y verifica que el usuario posea el Permiso DB `328`.
2. **Evaluación de Segregación por Tipo de Usuario (EECC):**
   - Si el usuario pertenece a una contrata (verificación de perfiles EECC o asignación de contrata específica distinta de central), el selector `#selectEECC` se bloquea mostrando exclusivamente su empresa asignada.
   - Si el usuario es de planta interna o soporte general, `#selectEECC` se inicializa con la opción `"TODOS"` y la lista completa de Empresas Colaboradoras activas.
3. **Carga de Catálogo de Fases:** El selector múltiple `#selectFase` carga las fases anuales activas de planificación (fases con identificador mayor o igual a 5).
4. **Renderizado de Estructura Base:** Se inicializa la tabla analítica `#data-table2` dentro del contenedor dinámico `#contTabla` con las 7 columnas canónicas vacías a la espera de consulta.

### 3.2 Consulta Analítica y Despliegue de Matriz de Rangos SLA
1. **Selección de Parámetros:** El usuario especifica el Estado de Obra (`#selectEstado`), la Situación (`#selectSituacion`), una o varias Fases (`#selectFase`), la Contrata (`#selectEECC`), el Indicador (`#selectIndicador`) y el Pendiente de Gestión (`#selectGestion`).
2. **Disparo de Consulta:** El usuario pulsa el botón *"Filtrar"*. El sistema valida que `#selectFase` contenga al menos un año seleccionado. Si no hay fase seleccionada, emite alerta de advertencia y cancela el requerimiento.
3. **Cálculo de Días Transcurridos y Clasificación de Rangos:**
   - Para la situación **Sin Expediente**, la antigüedad se computa desde la fecha de término o trunca:
     - Si la obra es Trunca [10], días transcurridos = días desde `fechaTrunca` a la fecha actual.
     - Si la obra es Pre Liquidada [9] o En Verificación [21], días = días desde `fechaPreliquidacion`.
     - Si la obra es Terminada [4], días = días desde `fechaPreliquidacion` o `fechaEjecucion`.
   - Para la situación **Sin Validación**, la antigüedad se computa desde la fecha de recepción del expediente (`fecha_expediente`).
4. **Agregación por Macroproyecto:** El motor consolida los conteos o sumatorias de costo de Mano de Obra en los 5 rangos temporales (`0 - 3`, `4 - 7`, `8 - 15`, `16 - 30`, `> 30`) y la columna de sumatoria horizontal `TOTAL`, inyectando al final de la grilla la fila consolidada `TOTAL` con el acumulado general.

### 3.3 Extracción de Detalle de Obras en Hoja de Cálculo
1. **Acción de Descarga:** El usuario acciona el botón *"Descargar Detalle"*.
2. **Validación de Criterios:** El sistema verifica que se haya seleccionado al menos una Fase presupuestal.
3. **Cálculo de Descuentos Temporales y Días Efectivos de SLA:**
   - El motor recupera cada obra individual y evalúa los días de suspensión imputables a factores no atribuibles a la contrata:
     - Días en Paralización (`diasPZ`).
     - Días en Exceso de Obra (`diasSO`).
     - Días en Gestión de Vale de Reserva (`diasVR`).
   - Si los días de interrupción igualan o superan los días brutos transcurridos, se asignan cero días efectivos o el límite correspondiente; de lo contrario, se deduce la suma de interrupciones para determinar los días netos de SLA (`diasEfect`).
4. **Generación del Archivo de Cálculo:** Se estructura el archivo en memoria bajo formato de hoja de cálculo con exactamente 20 columnas oficiales de trazabilidad contable y operativa, retornando la URL de descarga para guardado automático en el equipo cliente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SubFiltros["Fase 1: Configuración de Filtros de Análisis"]
        A["🟢 Inicio: Ingreso a Seguimiento de Certificación SLA"] --> B["Cargar Selectores de Estado, Situación, Fase y EECC"]
        B --> C["¿Usuario pertenece a Empresa Colaboradora?"]
        C -- "SÍ" --> D["Bloquear Selector EECC a Contrata Asignada"]
        C -- "NO" --> E["Habilitar Selección Abierta de Contratas"]
        D --> F["Capturar Criterios: Fase, Indicador y Pendiente de Gestión"]
        E --> F
    end

    subgraph SubConsulta["Fase 2: Ejecución Analítica y Clasificación SLA"]
        F --> G{"¿Usuario acciona Filtrar o Descargar Detalle?"}
        G -- "Filtrar Matriz" --> H{"¿Seleccionó al menos una Fase?"}
        H -- "NO" --> I["Mostrar Notificación: Debe seleccionar una o más Fases"]
        H -- "SÍ" --> J["Procesar Consulta Analítica por Situación y Estado"]
        J --> K["Calcular Días de Demora y Asignar Rangos de Antigüedad"]
        K --> L["Desplegar Grilla Analítica con 7 Columnas y Fila Total General"]
    end

    subgraph SubDescarga["Fase 3: Exportación y Auditoría de Días Efectivos"]
        G -- "Descargar Detalle" --> M{"¿Seleccionó al menos una Fase?"}
        M -- "NO" --> I
        M -- "SÍ" --> N["Recuperar Universo de Obras Individuales"]
        N --> O["Calcular Días Brutos y Deducir Tiempos de Paralización, Exceso y VR"]
        O --> P["Estructurar Archivo de Hoja de Cálculo con 20 Columnas Oficiales"]
        P --> Q["Entregar Enlace y Descargar Archivo en Navegador"]
        Q --> Z["🔴 Fin del Proceso"]
        L --> Z
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Certificación / Contrata
    participant UI as Consola Web (v_reporte_certificacion_sla)
    participant Ctrl as Controlador (C_reporte_certificacion_sla)
    participant Model as Modelo (m_reporte_certificacion_sla)
    participant DB as Base de Datos (Red Fija)
    participant XL as Generador de Hoja de Cálculo

    Operador->>UI: Acceder a ruta /repCertSla
    UI->>Ctrl: Iniciar vista y validar permisos RBAC
    Ctrl->>Model: Consultar catálogo de Fases y Contratas
    Model->>DB: Extraer fases activas y lista de EECC
    DB-->>Model: Fases y contratistas disponibles
    Model-->>Ctrl: Datos de inicialización
    Ctrl-->>UI: Renderizar consola con selectores y grilla base

    alt Consulta de Matriz Analítica por Pantalla
        Operador->>UI: Seleccionar Fase, Estado, Situación e Indicador y accionar "Filtrar"
        UI->>Ctrl: Enviar criterios de búsqueda (filtrarRepCertSla)
        Ctrl->>Model: Consultar métricas agrupadas por proyecto y rangos
        Model->>DB: Ejecutar agregación según Situación (Sin Expediente / Sin Validación)
        DB-->>Model: Matriz de proyectos y cómputo de 5 rangos
        Model-->>Ctrl: Registros consolidados
        Ctrl->>Ctrl: Generar HTML de tabla con 7 columnas y totales
        Ctrl-->>UI: Respuesta JSON con tablaReporte1
        UI-->>Operador: Visualizar tablero de antigüedad por proyectos
    else Descarga de Detalle Granular en Hoja de Cálculo
        Operador->>UI: Accionar botón "Descargar Detalle"
        UI->>Ctrl: Solicitar exportación (makeExcelPdtDetCert)
        Ctrl->>Model: Consultar detalle individual de obras
        Model->>DB: Extraer obras con fechas, montos y tiempos de parada
        DB-->>Model: Dataset completo de obras
        Model-->>Ctrl: Registros detallados
        Ctrl->>Ctrl: Calcular días efectivos deduciendo paralizaciones y VR
        Ctrl->>XL: Construir hoja con 20 columnas oficiales
        XL-->>Ctrl: Archivo de hoja de cálculo generado
        Ctrl-->>UI: Retornar ruta de descarga de archivo generado
        UI-->>Operador: Descarga automática del archivo en el navegador
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Controles de Formulario y Acciones
| Componente UI | Identificador DOM | Tipo de Control | Catálogo / Datos | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Estado** | `#selectEstado` | Select2 Dropdown | Estados de Obra | Obligatorio; opciones: `TODOS` (1), `EJECUTADOS` (2), `TRUNCOS` (3). |
| **Selector de Situación** | `#selectSituacion` | Select2 Dropdown | Situación Certificación | Obligatorio; opciones: `SIN EXPEDIENTE` (1), `SIN VALIDACION` (2). |
| **Selector de Fase** | `#selectFase` | Select2 Dropdown Múltiple | Fases Presupuestales | Obligatorio; requiere seleccionar al menos una fase anual activa (fases $\ge$ 5). |
| **Selector de EECC** | `#selectEECC` | Select2 Dropdown | Catálogo Contratas | Permite seleccionar `TODOS` (0) o una contrata; restringido automáticamente si el usuario es de contrata. |
| **Selector de Indicador** | `#selectIndicador` | Select2 Dropdown | Dimensión de Medición | Opciones: `ITEMPLAN` (1 - conteo de obras) o `SOLES` (2 - importe de Mano de Obra). |
| **Selector de Pendiente** | `#selectGestion` | Select2 Dropdown | Gestión Pendiente | Opciones: `TODOS` (1), `PDT BANDEJA EXCESO` (2), `PDT GESTION VR` (3), `PDT BANDEJA EXCESO + GESTION VR` (4). |
| **Botón Filtrar** | Botón Éxito (`btn-success`) | Disparador de Búsqueda | Ejecución JS `filtrarTabla()` | Valida la fase y solicita la actualización de la grilla en `#contTabla`. |
| **Botón Descargar Detalle** | Botón Éxito (`btn-success`) | Disparador de Exportación | Ejecución JS `exportDetalleReportePdtCert()` | Valida la fase y genera el archivo consolidado de detalle de obras. |
| **Contenedor de Tabla** | `#contTabla` | Contenedor Responsivo | Renderizado Dinámico | Aloja el bloque HTML de la tabla `#data-table2` entregado por el backend. |

### 5.2 Estructura de la Grilla Analítica Principal (`#data-table2` - 7 Columnas)
| Nº | Columna de la Grilla | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---:|:---|
| 1 | `PROYECTO` | Texto | Denominación del macroproyecto de infraestructura en Red Fija. |
| 2 | `0 - 3` | Numérico / Decimal | Obras o costo de Mano de Obra con antigüedad entre 0 y 3 días de permanencia. |
| 3 | `4 - 7` | Numérico / Decimal | Obras o costo de Mano de Obra con antigüedad entre 4 y 7 días de permanencia. |
| 4 | `8 - 15` | Numérico / Decimal | Obras o costo de Mano de Obra con antigüedad entre 8 y 15 días de permanencia. |
| 5 | `16 - 30` | Numérico / Decimal | Obras o costo de Mano de Obra con antigüedad entre 16 y 30 días de permanencia. |
| 6 | `> 30` | Numérico / Decimal | Obras o costo de Mano de Obra críticas con más de 30 días de permanencia (SLA vencido). |
| 7 | `TOTAL` | Numérico / Decimal | Sumatoria horizontal acumulada por macroproyecto. |

*Fila de Cierre:* El pie de la tabla incorpora una fila destacada en azul corporativo con la sumatoria vertical de cada rango temporal y el gran total general.

### 5.3 Estructura de Campos Exportados (20 Columnas Oficiales en Hoja de Cálculo)
El método exportador estructura la hoja de cálculo con las siguientes 20 columnas oficiales:

| Nº | Encabezado de Columna | Campo de Origen | Tipo de Dato | Descripción Operativa de Negocio |
|:---:|:---|:---|:---:|:---|
| 1 | `ITEMPLAN` | Código Itemplan | Alfanumérico (13) | Identificador unívoco de la obra en Red Fija. |
| 2 | `PROYECTO` | Proyecto | Texto | Nombre descriptivo del macroproyecto asignado. |
| 3 | `SUBPROYECTO` | Subproyecto | Texto | Subproyecto específico técnico de la obra. |
| 4 | `ESTADOPLAN` | Estado del Plan | Texto | Estado operativo del Itemplan en el ciclo de vida. |
| 5 | `EECC` | Empresa Colaboradora | Texto | Razón social de la contratista asignada. |
| 6 | `FASE` | Fase Presupuestal | Texto / Año | Año o fase de planificación financiera de la obra. |
| 7 | `FECHA PRELIQUIDACION` | Preliquidación | Timestamp | Fecha formal de preliquidación técnica de obra. |
| 8 | `FECHA EJECUCION` | Ejecución | Timestamp | Fecha de culminación de los trabajos en campo. |
| 9 | `FECHA TRUNCO` | Fecha Trunca | Timestamp | Fecha en que la obra fue cancelada o truncada (si aplica). |
| 10 | `FECHA REGISTRO EXPEDIENTE` | Registro Expediente | Timestamp | Fecha de recepción o ingreso del expediente técnico. |
| 11 | `DIAS TRANSCURRIDOS` | Días Brutos | Numérico | Días naturales transcurridos desde el hito temporal base. |
| 12 | `TMP PARALIZADOS` | Días Paralización | Numérico | Días acumulados en estado de suspensión o paralización de obra. |
| 13 | `TMP EXCESO OBRA` | Días Exceso Obra | Numérico | Días transcurridos en gestión de solicitud de exceso de obra. |
| 14 | `TMP GESTION VR` | Días Gestión VR | Numérico | Días transcurridos en gestión de Vale de Reserva de materiales. |
| 15 | `DIAS EFECTIVOS` | Días Netos SLA | Numérico | Días netos de cómputo SLA deduciendo los tiempos de parada e interrupción. |
| 16 | `RANGO` | Rango Temporal | Texto | Segmento temporal asignado (`0 - 3`, `4 - 7`, `8 - 15`, `16 - 30`, `31 A +`). |
| 17 | `COSTO MO` | Costo Mano de Obra | Decimal (S/.) | Costo transaccional de Mano de Obra valorizado en la Orden de Compra. |
| 18 | `ESTADO VALIDACION` | Estado Validación | Texto | Diagnóstico de revisión técnica (`PDT VAL NIVEL 1`, `PDT VAL NIVEL 2`, `VALIDADO NIVEL 2`). |
| 19 | `FECHA VAL NIVEL 1` | Validación Nivel 1 | Timestamp | Fecha en que se aprobó la primera instancia de validación técnica. |
| 20 | `JEFATURA` | Jefatura Zonal | Texto | Jefatura zonal responsable de la supervisión territorial. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Omisión de selección de Fase presupuestal en filtrado | `MSG-FIJ-001` | `WARNING_NO_FASE` | Gestión de Certificación | Bloqueo en cliente mediante notificación visual | "Debe seleccionar una o mas Fases!!" |
| Excepción general o fallo de comunicación en filtrado analítico | `MSG-FIJ-002` | `EXIT_ERROR` | Soporte Técnico / TI | Captura de error y emisión de alerta en pantalla | "Hubo problemas al filtrar los datos!!" |
| Fallo interno en la compilación del archivo de hoja de cálculo | `MSG-FIJ-003` | `EXIT_ERROR` | Gestión de Certificación / TI | Captura de excepción interna en backend | "Error interno, al crear archivo detalle reporte sisegos!" |
| Sesión inactiva o credenciales de usuario caducadas | `MSG-FIJ-004` | `REDIRECT_LOGIN` | Seguridad / Control de Acceso | Redirección forzosa al formulario de autenticación | "Sesión caducada. Por favor inicie sesión nuevamente." |
| Usuario sin Permiso DB 328 asignado en su perfil | `MSG-FIJ-005` | `UNAUTHORIZED_ACCESS` | Seguridad / Gobernanza RBAC | Denegación de acceso y redirección a login | "Acceso denegado: No cuenta con permisos para acceder a esta opción." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Secuencia Obligatoria de Estados del Itemplan):** Las obras evaluadas en el reporte corresponden a estados de madurez técnica avanzada en el ciclo de vida: `PRE-LIQUIDADO` [9], `TERMINADO` [4], `EN VERIFICACIÓN` [21] o `TRUNCO` [10], garantizando que solo se audite la permanencia de proyectos que efectivamente culminaron su etapa constructiva.
* **RN-GLO-002 (Prerrequisito de Autenticación y Rol Activo):** Todo acceso a la consola y consumo de sus servicios analíticos exige validación activa de sesión (`usernameSession`) y autorización por árbol de permisos (Permiso DB `328`).
* **RN-FIJ-REP-001 (Segmentación Temporal de Envejecimiento SLA):** La agrupación de obras y costos en la matriz analítica debe distribuirse de forma mutuamente excluyente en los 5 rangos operativos:
  $$\text{Rango 1: } [0, 3] \text{ días} \quad|\quad \text{Rango 2: } [4, 7] \text{ días} \quad|\quad \text{Rango 3: } [8, 15] \text{ días} \quad|\quad \text{Rango 4: } [16, 30] \text{ días} \quad|\quad \text{Rango 5: } > 30 \text{ días}$$
* **RN-FIJ-REP-002 (Segregación Operativa de Contratistas):** Si el operador en sesión posee perfil de Empresa Colaboradora (`isContrata = true`), el selector `#selectEECC` queda restringido sin excepción a su identificador de contrata asignado, impidiendo la visualización cruzada de indicadores entre diferentes empresas colaboradoras.
* **RN-FIJ-REP-003 (Cálculo de Días Efectivos de Certificación):** Para el cómputo de días efectivos de permanencia en el detalle de auditoría, se deducen del tiempo total transcurrido los períodos en que la obra estuvo suspendida por causas externas imputables a la gestión interna:
  $$\text{Días Efectivos} = \max\Big(0,\; \text{Días Brutos} - (\text{Días Paralizados} + \text{Días Exceso Obra} + \text{Días Gestión VR})\Big)$$

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Analítica y Filtrado de Matriz SLA [HU-FIJ-REP-SLA-01]
* **Propósito Operativo:** Brindar a los gestores de certificación y contratistas una consola interactiva para evaluar el cumplimiento de tiempos de liquidación por macroproyecto en dos dimensiones: volumen de obras e importe económico en Soles.
* **Criterios de Entrada:** Selección obligatoria de al menos una Fase presupuestal (`idFase`), con opciones de filtrado por Estado (`estado`), Situación (`situacion`), Contrata (`eecc`), Indicador (`indicador`) y Pendiente de Gestión (`gestion`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar presencia obligatoria de Fases presupuestales.
  - Según la situación seleccionada, consultar las obras pendientes de expediente técnico (`situacion = 1`) o pendientes de validación técnica de supervisión (`situacion = 2`).
  - Distribuir los resultados entre los 5 rangos de antigüedad temporal (`0 - 3`, `4 - 7`, `8 - 15`, `16 - 30`, `> 30`).
  - Maquetar la tabla dinámica `#data-table2` con sumatoria horizontal por proyecto y fila de cierre de totales generales.
* **Resultado y Efecto de Negocio:** Visualización en pantalla de los cuellos de botella temporales en la certificación presupuestal por macroproyecto.
* 📌 *Traza Legacy de Verificación:* Endpoints `/repCertSla` (método `index()`) y `/filtrarRepCertSla` (método `filtrarTabla()`) en `controllers/cf_reportes_v/C_reporte_certificacion_sla.php`.

#### Capacidad 2: Extracción y Descarga de Detalle de Certificación en Hoja de Cálculo [HU-FIJ-REP-SLA-02]
* **Propósito Operativo:** Generar y descargar el dataset completo de obras individuales involucradas en el análisis SLA, incorporando el desglose de interrupciones temporales y el cómputo de días efectivos de certificación.
* **Criterios de Entrada:** Clic sobre el botón *"Descargar Detalle"* con al menos una Fase presupuestal seleccionada en el formulario.
* **Lógica de Decisión y Reglas de Negocio:**
  - Recuperar el universo de Itemplans que cumplen los criterios de filtrado seleccionados.
  - Computar los días naturales brutos y deducir los tiempos de suspensión (`tot_dias_pz`, `tot_dias_seo`, `tot_dias_svr`) aplicando `RN-FIJ-REP-003` para determinar los días netos de SLA.
  - Mapear exactamente las 20 columnas oficiales de negocio con formatos numéricos y encabezados destacados.
  - Guardar el archivo en la ruta temporal del servidor y retornar la URL para descarga en el navegador cliente.
* **Resultado y Efecto de Negocio:** Disponibilidad de un archivo estructurado de auditoría para comités de certificación, liquidación y conciliación de penalidades por demora.
* 📌 *Traza Legacy de Verificación:* Endpoint `/makeExcelPdtDetCert` (método `generarCsvDetalleCert()`) en `controllers/cf_reportes_v/C_reporte_certificacion_sla.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités de Control Presupuestal y Certificación:** Fiscalización de obras que superan los 30 días de permanencia sin expediente para exigir el ingreso de expedientes por parte de las contratistas.
2. **Evaluación de Cumplimiento de Contratistas (KPI / SLA):** Aplicación de métricas de desempeño sobre las empresas colaboradoras evaluando los días efectivos transcurridos hasta la entrega de expedientes.
3. **Planificación de Cierre Contable Financiero:** Proyección del volumen económico pendiente de valorización y certificación de Mano de Obra para cierre de año o fase financiera.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa de la Matriz Analítica SLA por Itemplan (Happy Path)
* **Dado que** un Gestor de Certificación con Permiso DB `328` accede a la ruta `/repCertSla`,
* **Cuando** selecciona la Fase `2024`, el Estado `TODOS`, la Situación `SIN EXPEDIENTE`, el Indicador `ITEMPLAN` y pulsa *"Filtrar"*,
* **Entonces** el sistema procesa la consulta de obras en lista fija, calcula la antigüedad de cada obra y renderiza la tabla `#data-table2` con las 7 columnas oficiales, mostrando el volumen de obras por proyecto en cada rango de días y la fila final de sumatoria general.

#### Escenario 2: Restricción Automática de Filtro para Usuario Contratista
* **Dado que** un usuario con perfil de Empresa Colaboradora (`isContrata = true`) inicia sesión en el sistema,
* **Cuando** ingresa a la consola de Seguimiento de Certificación SLA,
* **Entonces** el sistema identifica su empresa asignada, restringe el selector `#selectEECC` bloqueándolo a su razón social y previene la visualización de métricas pertenecientes a otras contratas.

#### Escenario 3: Bloqueo por Falta de Selección de Fase Presupuestal
* **Dado que** el operador no ha seleccionado ninguna Fase en el selector `#selectFase`,
* **Cuando** pulsa el botón *"Filtrar"* o *"Descargar Detalle"*,
* **Entonces** la interfaz detiene la ejecución, evita la llamada al servicio backend y despliega una notificación de advertencia con el mensaje `"Debe seleccionar una o mas Fases!!"`.

#### Escenario 4: Descarga Consolidada de Detalle en Hoja de Cálculo con Días Efectivos
* **Dado que** la consulta despliega registros de obras activas,
* **Cuando** el usuario pulsa el botón *"Descargar Detalle"*,
* **Entonces** el sistema compila las obras coincidentes, calcula los días efectivos deduciendo tiempos de paralización, exceso de obra y Vale de Reserva, estructura la hoja con exactamente 20 columnas oficiales y entrega el archivo para descarga directa en el navegador.
