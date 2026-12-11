---
title: "Flujo de Sub-Proceso - Clasificación y Monitoreo de Situación Obras Móvil"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-277"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso: Clasificación y Monitoreo de Situación Obras Móvil (`/actualizarReporteSituacionFija`)

> **Identificador del Flujo:** `FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL`  
> **Flujo Padre (Macro):** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Dominio de Negocio:** `fija` (Red Fija y Despliegue Móvil Co-Ubicado)  
> **Subdominio Operativo:** `despliegue_fija` / Reportes y Analítica Offline  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean Core  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Modelo Backend:** `models/mf_extractor/m_extractor.php`  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Permiso DB:** Permiso DB 410 (`Dashboard Control de Obras`)  
> **Épica Madre Jira:** `HL-133` | **Historia Hija Entregable:** `HU-FIJ-277`  
> **Reglas de Negocio Asociadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW` (En Proceso de Homologación y Validación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente sub-proceso automatiza la sincronización analítica, clasificación taxonómica y evaluación de situaciones operativas de obras pertenecientes al portafolio de Proyectos Móviles y presupuestos Opex co-ubicados dentro de la infraestructura de red. Mediante la orquestación centralizada en el motor extractor (`generarNewReporteLucho`), el sistema consolida el estado del expediente técnico, la atención de órdenes de compra (OC) vía robot RPA, la presencia de quiebres presupuestales, el avance físico ponderado de estaciones de Última Milla (UM) y Fibra Óptica (FO), y la reconciliación del costo inicial de mano de obra.

Esta capacidad dota a la Jefatura de Despliegue, a los Gestores de Obra y a los Analistas de Control Presupuestal de un snapshot operacional depurado para monitorear el ciclo de vida de los proyectos móviles, facilitando la toma de decisiones gerenciales y la mitigación de cuellos de botella en la liquidación y certificación de obras.

### 1.2 Matriz RACI Operacional

| Actividad Operativa / Fase de Gestión | Gestor de Obra | Validador PQT | Jefe de Planificación | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Sincronización de Snapshot Analítico** | **A / R** | C | I | **S** |
| **2. Evaluación de Quiebres y Órdenes de Compra Opex** | I | C | **A / R** | **S** |
| **3. Clasificación Taxonómica de Situación Operativa** | **A** | **R** | I | **S** |
| **4. Ponderación de Avance Físico (UM vs. FO) y Cierre** | **A / R** | C | I | **S** |

*Definición de Roles Operativos:*
- **Gestor de Obra (Perfil Organizativo):** Responsable de coordinar la ejecución física y administrativa de la obra móvil y dar seguimiento a las transacciones de despliegue.
- **Validador PQT (Perfil Calidad y Validación):** Encargado de auditar los expedientes técnicos en niveles 1 y 2 para autorizar el paso a certificación de obra terminada.
- **Jefe de Planificación (Perfil Estratégico):** Autoridad encargada de validar la asignación presupuestal Opex/Capex y resolver incidencias de quiebres financieros reportados por el robot RPA.
- **HubLean Core (Sistema Orquestador):** Motor transaccional automatizado que ejecuta las reglas de reconciliación en segundo plano y persiste la matriz consolidada.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Seguridad
1. **Autenticación y Sesión Activa:** El usuario debe contar con un token corporativo de sesión vigente autenticado en la plataforma.
2. **Autorización RBAC Estricta:** El usuario debe pertenecer a uno de los perfiles autorizados (`PLANESTRATEGICA_CONTROLADOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`, `ADMINISTRADOR`) que cuentan con la asignación explícita del **Permiso DB 410** (`Dashboard Control de Obras`).
3. **Existencia del Repositorio Analítico:** La tabla temporal de consolidación analítica (`tb_reporte_itemplan_capex`) debe encontrarse aprovisionada y accesible para la sesión operativa.
4. **Vigencia del Catálogo de Proyectos Móviles:** Las obras evaluadas deben pertenecer a subproyectos homologados de redes móviles o proyectos de infraestructura compartida.

### 2.2 Catálogo Maestro de Proyectos y Subproyectos Móviles Involucrados

| ID Subproyecto | Denominación Oficial de Negocio | ID Proyecto Padre | Proyecto Macro | Plazo Operativo Estándar |
|:---:|:---|:---:|:---|:---:|
| `6` | **EBC SITIOS NUEVOS** | `2` | **MOVILES** | 90 días calendario |
| `79` | **SMALL CELL INDOOR** | `2` | **MOVILES** | 60 días calendario |
| `80` | **SMALL CELL OUTDOOR** | `2` | **MOVILES** | 60 días calendario |
| `101` | **EBC OVERLAY 4G** | `2` | **MOVILES** | 60 días calendario |
| `156` | **EBC TRANSPORTE** | `2` | **MOVILES** | 90 días calendario |
| `171` | **ACELERACION MOVIL** | `2` | **MOVILES** | 60 días calendario |
| `219` | **ACELERACION MOVIL 4Q 2018** | `2` | **MOVILES** | 60 días calendario |
| `220` | **ACELERACION MOVIL 1Q 2019** | `2` | **MOVILES** | 60 días calendario |
| `221` | **ACELERACION MOVIL 2Q 2019** | `2` | **MOVILES** | 60 días calendario |

### 2.3 Catálogo de Estados del Ciclo de Vida del Itemplan (`estadoplan`)

| ID Estado | Nombre Oficial de Negocio | Fase del Ciclo de Vida | Impacto en Clasificación Móvil |
|:---:|:---|:---|:---|
| `1` | **Pre Diseño** | Planificación Inicial | Clasifica como En Cotización en obras de planta específica |
| `2` | **Diseño** | Ingeniería y Presupuesto | Pasa a Cotizado o En Ejecución según tipo de proyecto |
| `3` | **En Obra** | Ejecución en Terreno | Pasa a Ejecución de Obra (EECC) |
| `4` | **Terminado** | Cierre Operativo Físico | Evalúa estado de expediente (Nivel 1, Nivel 2 o Validación) |
| `5` | **Cerrado** | Cierre Financiero Definitivo | Excluido de bandeja activa de seguimiento |
| `6` | **Cancelado** | Anulación de Obra | Excluido permanentemente del balance operativo |
| `7` | **Diseño Ejecutado** | Validación Técnica Diseño | Clasifica como Cotizado en proyectos de obras públicas |
| `8` | **Pre Registro** | Registro Preliminar | Clasifica como En Cotización en proyectos priorizados |
| `9` | **Pre Liquidado** | Cierre Técnico Previo | Clasifica como En Ejecución previo a liquidación definitiva |
| `19` | **En Licencia** | Tramitación de Permisos | Clasifica como En Ejecución de Obra |
| `20` | **En Aprobación** | Aprobación Municipal/Técnica | Clasifica como En Ejecución de Obra |
| `22` | **En Certificación** | Gestión de Pago / Facturación | Clasifica en Gestión de Acta o Proceso de Pago GETEC |

### 2.4 Taxonomía de Situaciones Operativas y Reglas de Transición

| Situación Operativa Estandarizada | Orden de Prelación | Condición de Negocio / Disparador | Estado del Expediente Resultante |
|---|:---:|:---|---|
| **1. EN COTIZACION** | `1` | Obra en Pre Registro, Pre Diseño o Proyecto de Obra Pública en etapa inicial de costeo. | `EN COTIZACION` |
| **2. COTIZADO** | `2` | Obra con presupuesto inicial calculado pendiente de aprobación ejecutiva. | `COTIZADO` |
| **3. PRE REGISTRO** | `3` | Obra en etapa preliminar de definición en planta interna/externa. | `PRE REGISTRO` |
| **4. EECC: EJECUCION DE OBRA** | `4` | Obra en ejecución física activa por contratista (En Obra, En Licencia o En Aprobación). | `EN EJECUCION` |
| **5. EECC: PENDIENTE ENTREGA EXPEDIENTE** | `5` | Obra física concluida (Terminado) sin expediente registrado o rechazado en validación. | `SIN EXPEDIENTE` |
| **6. DESPLIEGUE: VALIDACION DE OBRA** | `6` | Obra con expediente en revisión de calidad (Pendiente Validación Nivel 1 o Nivel 2). | `CON EXPEDIENTE N1 / N2` |
| **6.5 PENDIENTE DE FIRMA** | `6.5` | Solicitud de orden de compra pendiente de suscripción digital mancomunada. | `PENDIENTE DE FIRMA` |
| **7. DESPLIEGUE: GESTION DE ACTA** | `7` | Expediente técnico aprobado a la espera de formalización de acta de entrega. | `EXPEDIENTE VALIDADO` |
| **8. GETEC EN EDICION** | `8` | Orden de compra en proceso de ajuste o adenda técnica por parte de la Gerencia Técnica. | `EXPEDIENTE VALIDADO` |
| **9. GETEC EN PROCESO DE PAGO** | `9` | Obra en fase final de certificación presupuestal y trámite contable de facturación. | `EXPEDIENTE VALIDADO` |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Operativa de Clasificación y Reconciliación Transaccional (Motor de Sincronización)
1. **Paso 1: Inicialización de la Tabla de Consolidación:**
   El motor analítico asegura la consistencia de los registros poblando la tabla analítica con los proyectos Capex y Opex activos, asegurando el balance inicial de costos y cantidades.
2. **Paso 2: Detección y Marcado de Quiebres Presupuestales:**
   El orquestador analiza las solicitudes de orden de compra procesadas por los robots RPA de creación, edición y certificación. Si una solicitud presenta inconsistencia de fondos (`flg_presupuesto_oc` en estados de excepción) o rechazo de balance presupuestal, se marca el registro con indicador de quiebre activo (`quiebres = 'SI'`), asociando el código de solicitud y la fecha de notificación.
3. **Paso 3: Evaluación de Cobertura de Órdenes de Compra (Capex y Opex):**
   Se inspecciona la última solicitud transaccional generada para cada obra. Si la solicitud fue atendida conforme o se encuentra en estado regular de tramitación, se certifica la tenencia de orden de compra (`tiene_oc = 'SI'`). Si se encuentra rechazada o anulada, se estipula `tiene_oc = 'NO'`.
4. **Paso 4: Clasificación Taxonómica de Situación Operativa:**
   - **Obras en Etapa Temprana (Situación 0 y Situación 10_11):** Se evalúan los estados de Pre Registro, Pre Diseño y Diseño para asignar las categorías `1. EN COTIZACION`, `2. COTIZADO` o `3. PRE REGISTRO`.
   - **Obras en Ejecución (Situación 1):** Obras en estados de despliegue activo en terreno se agrupan bajo `4. EECC: EJECUCION DE OBRA`.
   - **Obras Físicamente Concluidas (Situación Terminado):** Se evalúa la existencia de aprobaciones en la bandeja de validación paquetizada (`view_pqt_sol_aprob_n1_n2`). Se asigna `5. EECC: PENDIENTE ENTREGA EXPEDIENTE`, `6. DESPLIEGUE: VALIDACION DE OBRA`, `7. DESPLIEGUE: GESTION DE ACTA` o `8. GETEC EN EDICION`.
   - **Obras en Certificación Administrativa (Situación En Certificación):** Se valida el cierre de expedientes para asignar `7. DESPLIEGUE: GESTION DE ACTA`, `8. GETEC EN EDICION` o `9. GETEC EN PROCESO DE PAGO`.
5. **Paso 5: Conciliación de Costos Iniciales Opex y Capex:**
   El motor actualiza el valor del costo inicial vinculando la vista de la última solicitud de creación Opex atendida (`view_ultima_sol_creacion_opex_atendida`). Si la obra no registra solicitudes previas, se asigna costo inicial neutro.
6. **Paso 6: Sincronización de Firmas Digitales Mancomunadas:**
   Se valida si la obra posee órdenes de compra en trámite de suscripción mancomunada. De encontrarse en firmas pendientes (estados 1 a 4), se reclasifica temporalmente como `6.5 PENDIENTE DE FIRMA`.

### 3.2 Operativa de Seguimiento de Avance Operativo en Despliegue Móvil
1. **Paso 1: Identificación de Obras Móviles Elegibles:**
   Se filtran las obras no canceladas pertenecientes a los subproyectos móviles homologados (`171`, `220`, `221`, `219`, `101`, `6`, `156`, `79`, `80`).
2. **Paso 2: Evaluación de Estaciones Concurrentes (UM y FO):**
   El sistema verifica la asignación técnica de estaciones:
   - Estación de Última Milla (UM, ID `13`).
   - Estación de Fibra Óptica (FO, ID `5`).
3. **Paso 3: Cálculo del Porcentaje de Avance Físico Ponderado:**
   Se calcula el promedio de avance físico considerando el avance reportado en cada estación activa. Si una obra cuenta únicamente con una de las estaciones, el cálculo se ajusta automáticamente sobre el 100% de la estación presente.
4. **Paso 4: Determinación de la Situación Operativa Específica de Móvil:**
   - Si el porcentaje de FO es 100% y el porcentaje de UM es 100%: se dictamina `Terminado`.
   - Si el porcentaje de FO es 100% pero UM aún no alcanza el 100%: se categoriza operativamente como `Poste Camara Cero`.
   - En cualquier otra combinación de avance, la situación refleja la descripción del estado operativo de la obra (`estadoPlanDesc`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgraf_Entrada [" 1. Solicitud y Validación de Acceso "]
        A["Inicio: Solicitud de Clasificación de Situación Obras Móvil"] --> B["Validar Autenticación y Autorización RBAC Permiso DB 410"]
        B --> C{"¿Usuario Posee Permiso DB 410?"}
        C -- "No Concedido" --> D["Rechazar Acceso y Notificar Excepción"]
        C -- "Concedido" --> E["Inicializar Repositorio Analítico de Obras Móvil y Opex"]
    end

    subgraph Subgraf_Quiebres [" 2. Evaluación de Quiebres y Órdenes de Compra "]
        E --> F["Auditar Respuestas del Robot RPA de Órdenes de Compra"]
        F --> G{"¿Presenta Quiebre de Presupuesto?"}
        G -- "Quiebre Detectado" --> H["Marcar Indicador de Quiebre Presupuestal Activo"]
        G -- "Sin Quiebre" --> I["Validar Tenencia Regular de Orden de Compra"]
        H --> I
    end

    subgraph Subgraf_Taxonomia [" 3. Clasificación Taxonómica de Situación "]
        I --> J["Evaluar Estado Operativo del Itemplan"]
        J --> K{"¿Cuál es el Estado Operativo Principal?"}
        K -- "Pre Registro o En Cotización" --> L1["Asignar Situación: 1. EN COTIZACION / 2. COTIZADO"]
        K -- "En Ejecución de Obra" --> L2["Asignar Situación: 4. EECC: EJECUCION DE OBRA"]
        K -- "Obra Terminada" --> L3["Evaluar Validación de Expedientes en Niveles 1 y 2"]
        K -- "En Certificación" --> L4["Asignar Situación: 7. GESTION DE ACTA / 9. EN PAGO"]
        
        L3 --> M{"¿Resultado de Validación de Expediente?"}
        M -- "Sin Expediente" --> N1["Asignar Situación: 5. EECC: PENDIENTE ENTREGA EXPEDIENTE"]
        M -- "En Validación" --> N2["Asignar Situación: 6. DESPLIEGUE: VALIDACION DE OBRA"]
        M -- "Aprobado / Concluido" --> N3["Asignar Situación: 7. DESPLIEGUE: GESTION DE ACTA"]
    end

    subgraph Subgraf_Avance [" 4. Ponderación de Avance Físico y Cierre "]
        L1 --> P["Calcular Costo Inicial Opex y Firmas Pendientes"]
        L2 --> P
        L4 --> P
        N1 --> P
        N2 --> P
        N3 --> P
        
        P --> Q["Evaluar Avance de Estaciones Última Milla y Fibra Óptica"]
        Q --> R{"¿Condición de Avance Concurrente?"}
        R -- "UM = 100% y FO = 100%" --> S1["Dictaminar Situación: Terminado"]
        R -- "FO = 100% y UM < 100%" --> S2["Dictaminar Situación: Poste Camara Cero"]
        R -- "Otro Avance" --> S3["Heredar Estado Operativo de la Obra"]
        
        S1 --> T["Registrar Auditoría en Bitácora y Consolidar Snapshot"]
        S2 --> T
        S3 --> T
        T --> U["Fin: Snapshot de Situación Obras Móvil Actualizado Conforme"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Gerencial)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra / Analista
    participant Interfaz as Consola Analítica HubLean
    participant Orquestador as Servicio Extractor de Situación
    participant Validador as Módulo de Expedientes y Calidad
    participant Repositorio as Almacén de Datos Operacional

    Gestor->>Interfaz: Solicita actualización analítica de situación de obras móviles
    Interfaz->>Orquestador: Envía solicitud de sincronización y parámetros
    Orquestador->>Orquestador: Valida autorización de sesión y Permiso DB 410
    
    rect rgb(240, 248, 255)
        note over Orquestador, Repositorio: Fase de Detección de Quiebres y Balance de Costos
        Orquestador->>Repositorio: Consulta estado de tramitaciones RPA de órdenes de compra
        Repositorio-->>Orquestador: Retorna estado de órdenes de compra y alertas de quiebre
        Orquestador->>Repositorio: Actualiza banderas de quiebres y costo inicial Opex
    end

    rect rgb(255, 250, 240)
        note over Orquestador, Validador: Fase de Clasificación Taxonómica de Expedientes
        Orquestador->>Validador: Solicita estatus de validaciones técnicas nivel 1 y nivel 2
        Validador-->>Orquestador: Retorna estatus de aprobación de expedientes
        Orquestador->>Repositorio: Clasifica situación operativa (5. Pendiente Expediente, 6. Validación, 7. Acta)
    end

    rect rgb(240, 255, 240)
        note over Orquestador, Repositorio: Fase de Cálculo de Avance Físico Móvil
        Orquestador->>Repositorio: Consulta porcentaje de avance en estaciones UM y FO
        Repositorio-->>Orquestador: Retorna porcentaje de avance y fechas de hitos
        Orquestador->>Orquestador: Calcula promedio de avance ponderado y situación móvil
        Orquestador->>Repositorio: Persiste matriz analítica consolidada y registra evento de auditoría
    end

    Orquestador-->>Interfaz: Confirma actualización exitosa de la matriz de situación
    Interfaz-->>Gestor: Despliega indicadores de situación y reporte consolidado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes de Control y Parámetros Operativos

| Componente de Control | Tipo de Elemento | Catálogo / Origen de Datos | Reglas de Validación y Comportamiento |
|---|---|---|---|
| **Consola Extractor Móvil** | Interfaz Analítica | Módulo Extractor / Situación Cloud | Requiere Permiso DB 410 activo; habilita invocación del proceso. |
| **Identificador de Itemplan** | Parámetro Alfanumérico | Maestro de Obras (`planobra.itemplan`) | Formato estándar de 13 caracteres alfanuméricos (`RN-FIJ-001`). |
| **Subproyecto Móvil** | Filtro de Selección | Catálogo de Subproyectos (`subproyecto`) | Restringido a códigos de subproyectos del dominio móvil y Opex. |
| **Estado del Expediente** | Indicador Informativo | Motor de Validación PQT | Refleja si el expediente está pendiente, en nivel 1, nivel 2 o validado. |
| **Porcentaje de Avance UM** | Métrica de Porcentaje | Avance de Estación (`idEstacion = 13`) | Rango numérico de 0% a 100%; indica conclusión de última milla. |
| **Porcentaje de Avance FO** | Métrica de Porcentaje | Avance de Estación (`idEstacion = 5`) | Rango numérico de 0% a 100%; indica conclusión del tendido óptico. |
| **Situación Operativa Móvil** | Etiqueta de Clasificación | Taxonomía de Negocio | 'Terminado', 'Poste Camara Cero' o descripción de estado plan. |
| **Alerta de Quiebre RPA** | Indicador Booleano | Trazas Robot RPA (`solicitud_orden_compra`) | Valor 'SI' ante inconsistencia presupuestal; 'NO' en caso regular. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión Expirada o Usuario No Autenticado** | `MSG-FIJ-001` | `EXIT_ERROR_SESSION` | Seguridad y Control de Acceso | Redirecciona a la consola de inicio de sesión de forma segura. | "Su sesión ha expirado, ingrese nuevamente al sistema." |
| **Acceso No Autorizado sin Permiso DB 410** | `MSG-FIJ-002` | `EXIT_ERROR_RBAC` | Gestión de Accesos y Seguridad | Bloquea la invocación y registra evento de seguridad en auditoría. | "El usuario no cuenta con privilegios suficientes para ejecutar este proceso." |
| **Falla en Motor de Reconciliación de Obras** | `MSG-FIJ-003` | `EXIT_ERROR_RECON` | Soporte Técnico y Operaciones | Realiza reversión transaccional y notifica causa del error al operador. | "Error interno al procesar el reporte de situación de obras móviles." |
| **Inconsistencia en Datos de Avance Físico** | `MSG-FIJ-004` | `EXIT_ERROR_DATA` | Calidad y Control de Obras | Asigna estado neutro al promedio ponderado y registra inconsistencia. | "No se encontraron registros de avance físico válidos para la obra consultada." |
| **Quiebre Presupuestal Notificado por Robot** | `MSG-FIJ-005` | `EXIT_WARN_QUIEBRE` | Planificación y Finanzas | Marca bandera de alerta presupuestal y permite continuar el balance. | "Se detectaron solicitudes con quiebre de presupuesto pendientes de regularización." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Seguridad y Control de Acceso (RBAC)
- **Validación Estricta de Privilegios:** La ejecución de este sub-proceso exige la validación del perfil del usuario frente al **Permiso DB 410** (`Dashboard Control de Obras`). Los perfiles no habilitados son rechazados de forma inmediata.
- **Aislamiento de Entorno:** Las operaciones de lectura y cálculo analítico se ejecutan en un contexto desacoplado de las tablas maestras transaccionales para evitar contenciones de concurrencia.

### 7.2 Transaccionalidad y Robustez Operacional
- **Gestión de Transacciones Atómicas:** La rutina de sincronización opera bajo un bloque transaccional atómico estricto con confirmación o reversión completa ante fallas. Si cualquiera de las etapas de actualización (quiebres, tenencia de OC, situación 0, 1, 10_11, terminado, certificación o costos) presenta una falla operativa, se revierte la totalidad de la transacción garantizando la consistencia del snapshot.

### 7.3 Trazabilidad y Registro de Auditoría
- **Bitácora de Monitoreo:** Al culminar el procesamiento de avance operativo móvil o reconciliación analítica, el sistema registra una entrada de trazabilidad en la bitácora de auditoría (`log_tracking`), detallando:
  - Módulo operativo: `EXTRACTOR/AVANCE MOVILES`.
  - Identificador del operador responsable.
  - Marca temporal precisa del evento de sincronización.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Clasificación Taxonómica y Monitoreo de Situación en Obras Móviles (`HU-FIJ-277`)
* **Propósito Operativo:** Proveer un mecanismo automatizado y confiable que clasifique exhaustivamente el estado situacional y el avance de despliegue de las obras móviles y proyectos Opex, correlacionando órdenes de compra, expedientes técnicos y avance en terreno.
* **Criterios de Entrada:**
  - Invocación autorizada por un usuario con Permiso DB 410 activo.
  - Selección de portafolio de obras móviles bajo subproyectos de aceleración y despliegue (`171`, `220`, `221`, `219`, `101`, `6`, `156`, `79`, `80`).
  - Disponibilidad de datos transaccionales de solicitudes de orden de compra y aprobaciones de expediente.
* **Lógica de Decisión y Reglas de Negocio:**
  - Evaluar solicitudes Opex en estado atendido para poblar el costo inicial (`updateCostoInicialOpex`).
  - Detectar quiebres del robot RPA y actualizar banderas operativas (`updateQuiebreRobotOpex`).
  - Determinar tenencia de OC activa según estado y tipo de solicitud (`updateTieneOcOpex`).
  - Reconciliar la situación operativa del Itemplan en función de sus estados (`updateSituacion0`, `updateSituacion1`, `updateSituacionTerminado`, `updateSituacion10_11`, `updateSituacionEnCertificacion`).
  - Para avance móvil: si `fo = 100` y `um = 100`, dictaminar `Terminado`; si `fo = 100` y `um != 100`, clasificar como `Poste Camara Cero`; caso contrario heredar descripción de estado.
* **Resultado y Efecto de Negocio:**
  - Matriz de situación analítica actualizada y sincronizada en el repositorio de datos.
  - Disponibilidad de indicadores depurados de situación para monitoreo gerencial.
  - Registro de evento de trazabilidad en la bitácora corporativa.
* 📌 *Traza Legacy de Verificación:* Método `actualizarReporteSituacionFija()` en `controllers/cf_extractor/C_extractor.php` orquestando `generarNewReporteLucho()` y `crearCSVMovilesAvanceOperativa()`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los resultados consolidados por este sub-proceso sirven de insumo directo para:
- **Tablero Ejecutivo de Situación Cloud:** Alimentación de los gráficos gerenciales de distribución de obras por fase y porcentaje de quiebres.
- **Bandeja de Regularización Presupuestal:** Detección oportuna de obras en quiebre para priorizar la asignación de fondos por el equipo de Finanzas.
- **Bandeja de Validación y Liquidación:** Identificación de expedientes en espera de acta o en proceso de facturación para agilizar el pago a contratistas colaboradores (EECC).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Sincronización exitosa y clasificación de obra móvil con avance concurrente total
* **Dado que** un Gestor de Obra autenticado con Permiso DB 410 solicita la actualización de situación,
* **cuando** el sistema procesa una obra móvil perteneciente al subproyecto `ACELERACION MOVIL` (`171`) que presenta 100% de avance físico en la estación de Última Milla (`UM`) y 100% de avance en la estación de Fibra Óptica (`FO`),
* **entonces** el sistema dictamina la situación operativa como `Terminado`, actualiza el promedio ponderado de avance al 100% y persiste el snapshot en la matriz analítica.

#### Escenario 2: Clasificación de obra móvil con tendido de fibra concluido y última milla incompleta
* **Dado que** el motor extractor procesa el avance de las obras de despliegue móvil,
* **cuando** se evalúa un Itemplan que registra 100% de avance en la estación de Fibra Óptica (`FO`) pero un porcentaje menor al 100% en la estación de Última Milla (`UM`),
* **entonces** el sistema clasifica de forma determinista la situación operativa como `Poste Camara Cero` y refleja la fecha del hito alcanzado.

#### Escenario 3: Detección y marcado de quiebre presupuestal notificado por el robot RPA
* **Dado que** se ejecuta la reconciliación analítica de solicitudes de orden de compra Opex,
* **cuando** una obra móvil posee solicitudes de creación o edición de orden de compra no atendidas por insuficiencia presupuestal (`flg_presupuesto_oc` activo),
* **entonces** el sistema asigna el indicador `quiebres = 'SI'`, registra el identificador de la solicitud robot y la fecha de contingencia, y emite la alerta correspondiente sin interrumpir el proceso de consolidación.
