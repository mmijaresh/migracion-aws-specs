---
title: "Flujo de Sub-Proceso - Detección y Monitoreo de Obras con Quiebre Móvil"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-274"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso: Detección y Monitoreo de Obras con Quiebre Móvil (`/actualizarReporteSituacionFija`)

> **Identificador del Sub-Flujo:** `FL-FIJ-SUB-OBRAS_CON_QUIEBRE_MOVIL`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Indicadores  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean Cloud  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Vista Asociada:** `vf_extractor/v_extractor.php`  
> **Modelo de Persistencia:** `models/mf_extractor/m_extractor.php`  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control de Obras)  
> **Historia Hija Jira:** `HU-FIJ-274` (Detección de Quiebres y Sincronización Robot Opex en Obras de Red Móvil)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado Operacional:** `IN_REVIEW` (En Revisión y Homologación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo y Propósito Operacional
El sub-proceso **Detección y Monitoreo de Obras con Quiebre Móvil** gobierna la evaluación algorítmica, sincronización y marcación analítica de obras asociadas a proyectos de infraestructura móvil y partidas de gasto operativo (Opex / +Despliegue) que presentan contingencias financieras, bloqueos de presupuesto o rechazos técnicos en la tramitación de sus órdenes de compra.

Mediante la ejecución de la rutina de conciliación operativa de gasto corriente (`updateQuiebreRobotOpex`), el motor analítico inspecciona las solicitudes de orden de compra registradas en el maestro especializado (`itemplan_solicitud_orden_compra`) para cada proyecto (`itemplan`), contrastando las restricciones presupuestales activas (`flg_presupuesto_oc IN (1, 2, 3)`) frente a las transacciones de Creación, Edición y Certificación. Ante la detección de una inconsistencia presupuestal o rechazo en la pasarela de tramitación automatizada con SAP/RPA, el sistema marca el proyecto con bandera de quiebre operativo (`quiebres = 'SI'`), inicializa en estado regular (`quiebres = 'NO'`) los proyectos sin incidencias y consolida de forma atómica la trazabilidad de la última respuesta del robot (código de solicitud, fecha de respuesta y comentario de error), permitiendo a la Jefatura de Despliegue y a los Gestores de Red Móvil tomar acciones de mitigación inmediatas antes de generar paradas de servicio o afectaciones en las cuadrillas de campo.

### 1.2 Alcance del Módulo
Este sub-proceso comprende:
1. La auditoría y filtrado exhaustivo del repositorio de obras (`planobra`) vinculado con la tabla de solicitudes de orden de compra de naturaleza operativa y móvil (`itemplan_solicitud_orden_compra` a través del vínculo `itemplan_x_solicitud_oc`).
2. La evaluación de quiebres sobre las tres transacciones troncales del ciclo de vida de la orden de compra: Creación (1), Edición (2) y Certificación (3), descartando solicitudes ya liquidadas o anuladas formalmente.
3. La sincronización de estados frente a la vista consolidada de mensajería del robot de automatización de órdenes de compra (`view_ultimo_log_trama_rpa_oc`).
4. La actualización y normalización de indicadores dentro de la tabla analítica centralizada de situación cloud (`tb_reporte_itemplan_capex`), asegurando coherencia global para la toma de decisiones gerenciales.

### 1.3 Matriz RACI de Gobernanza Operacional
La gobernanza del sub-proceso se estructura mediante los roles formales de negocio homologados en el catálogo SSOT de permisos y perfiles del sistema, asociados al privilegio del tablero de obras (Permiso DB 410: `Dashboard Control de Obras`):

| Actividad Operativa / Fase | Analista de Planificación Estratégica (PLANESTRATEGICA_CONTROLADOR) | Gestor de Acceso Móvil (PLANACCESOS_MOVIL_GESTOR) | Especialista de Soporte Operacional (DESPLIEGUE_SOPORTE) | Sistema Orquestador HubLean (Motor Robot Opex) |
|---|:---:|:---:|:---:|:---:|
| **1. Disparo de Sincronización del Reporte de Situación** | **A** | I | R | **R** |
| **2. Evaluación Algorítmica de Quiebres en Obras Móviles y Opex** | I | I | I | **A / R** |
| **3. Sincronización de Tramas y Respuestas del Robot RPA** | I | I | I | **A / R** |
| **4. Mitigación y Regularización de Obras Marcadas en Quiebre** | **A** | **R** | C | **S** |

*Convenciones RACI:* **R** = Responsable de la Ejecución; **A** = Aprobador / Responsable Final (Accountable); **C** = Consultado; **S** = Soporte Técnico / Sistema; **I** = Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Entorno
1. **Autenticación y Sesión de Usuario:** El operador o proceso batch invocador debe contar con una sesión activa autenticada mediante token JWT vigente en la plataforma HubLean (`RN-GLO-001`).
2. **Autorización RBAC Obligatoria:** Contar con el perfil de acceso autorizado con el Permiso DB `410` (`Dashboard Control de Obras`), correspondiente a roles de gestión como `PLANESTRATEGICA_CONTROLADOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE` y `CALIDAD_GERENTE`.
3. **Poblado Previo de la Tabla Analítica:** La rutina base de carga analítica (`llenarTablaReporteCapex`) debe haberse ejecutado previamente de forma satisfactoria dentro del mismo pipeline transaccional.
4. **Disponibilidad de la Bitácora RPA:** La vista analítica de tramas asíncronas de integración (`view_ultimo_log_trama_rpa_oc`) debe encontrarse operativa y reflejando las respuestas emitidas por los robots de gestión presupuestal de SAP.

### 2.2 Catálogo de Tipologías de Quiebre en Red Móvil y Proyectos Opex
El motor de evaluación de negocio categoriza los incidentes operativos en cuatro tipologías bien delimitadas:

| N° | Tipología de Quiebre | Origen y Criterio de Activación Operativo | Impacto en el Proyecto de Red Móvil / Opex |
|:---:|:---|:---|:---|
| 01 | **Quiebre Presupuestal Opex** | Insuficiencia de fondos en las cuentas operativas asignadas al subproyecto (`flg_presupuesto_oc IN (1, 2, 3)`), impidiendo la reserva contable para la orden de compra requerida. | Bloqueo preventivo de la orden de compra; no se pueden emitir vales ni autorizar cuadrillas de mantenimiento correctivo/preventivo. |
| 02 | **Quiebre por Falta de Validación Técnica** | Inconsistencia en la configuración del subproyecto móvil, discrepancia de precios unitarios o falta de asociación de la línea Opex en el catálogo maestro. | La solicitud queda retenida en validación administrativa previa al envío de la trama a sistemas de contratación. |
| 03 | **Quiebre Logístico de Suministro** | Imposibilidad de abastecimiento de componentes de radioenlace, antenas o ferretería especializada por parte de la empresa colaboradora en el plazo comprometido. | Demora en el encendido de la estación base celular o afectación en la ventana de mantenimiento nocturno. |
| 04 | **Rechazo de Solicitud OC por Robot RPA** | Notificación formal de error devuelta por el robot de compras (ej. Centro de Costos bloqueado, error en cuenta contable o PEP inactivo). | Rechazo de la solicitud; requiere remediación en la configuración de la orden de compra y reenvío manual o asistido. |

### 2.3 Catálogo de Estados de Obra Evaluados
Las obras de Red Móvil y despliegue analizadas transitan por estados formalmente traducidos según el estándar SSOT del sistema:

| ID Estado | Denominación Semántica de Negocio | Condición Operativa en Red Móvil | Tratamiento en la Evaluación de Quiebres |
|:---:|:---|:---|:---|
| `1` | **Pre Registro** | Registro inicial de la estación base o nodo móvil en la plataforma. | Fase preliminar; no sujeta a evaluación de orden de compra definitiva. |
| `2` | **Diseño** | Elaboración del plan de radiofrecuencia e ingeniería de detalle. | Evaluación de pre-factibilidad presupuestal y cupo Opex asignado. |
| `3` | **En Obra** | Trabajos de instalación física, adecuación de torre o cableado de energía. | **Foco Crítico:** Detección prioritaria de quiebres para evitar penalidades y retrasos en hitos de cobertura. |
| `4` | **Terminado** | Montaje concluido, en fase de pruebas de integración y transmisión. | Monitoreo de solicitudes de certificación de mano de obra y cierre contable. |
| `19` | **En Licencia** | Tramitación de permisos ante entidades edilicias o de servidumbre. | Verificación de órdenes de compra vinculadas al pago de tasas y licencias. |
| `20` | **En Aprobación** | Expediente técnico en revisión por la supervisión de despliegue móvil. | Control preventivo de disponibilidad presupuestal antes de remitir a compras. |

### 2.4 Catálogo de Transacciones de Solicitud de Orden de Compra
El motor procesa y categoriza las solicitudes registradas de acuerdo a su naturaleza operativa:

| Tipo Solicitud ID | Denominación de Negocio | Propósito Operacional en Proyectos Móviles |
|:---:|:---|:---|
| `1` | **CREACIÓN OC** | Compromiso inicial de fondos para la contratación de servicios de instalación o adecuación técnica. |
| `2` | **EDICIÓN OC** | Incremento o ajuste de valorización por partidas imprevistas o trabajos extraordinarios en estación celular. |
| `3` | **CERTIFICACIÓN OC** | Liquidación y reconocimiento del servicio ejecutado para pago a la empresa colaboradora. |
| `4` | **ANULACIÓN OC** | Cancelación administrativa de la orden de compra por descarte de obra o replanteo de red. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Fase 1: Identificación y Marcación Algorítmica de Obras Móviles en Quiebre
1. **Invocación de la Evaluación Opex:** El servicio orquestador de situación ejecuta el módulo de análisis de proyectos de gasto corriente sobre la tabla de trabajo analítica (`tb_reporte_itemplan_capex`).
2. **Evaluación de Solicitudes Comprometidas:** Se auditan las obras que registran requerimientos en el maestro de órdenes de compra de gasto operativo (`itemplan_solicitud_orden_compra`) cruzadas por el identificador único (`itemplan_x_solicitud_oc`), aplicando los siguientes filtros de control:
   - Transacciones operativas analizadas: `tipo_solicitud IN (1, 2, 3)` (Creación, Edición y Certificación).
   - Solicitudes pendientes de resolución: `estado NOT IN (2, 3)` (excluyendo estados cerrados: atendida y cancelada).
   - Alerta presupuestal declarada: `flg_presupuesto_oc IN (1, 2, 3)` (marcación de insuficiencia presupuestal o retención por control de gestión).
3. **Marcación Operativa Unificada:** Todas las obras que cumplen con las condiciones de riesgo presupuestal se actualizan de manera atómica con el valor `quiebres = 'SI'` en la tabla analítica.

### 3.2 Fase 2: Normalización de Proyectos sin Restricciones
1. **Barrido de Registros No Afectados:** Tras aplicar las marcaciones de quiebre Capex y Opex, el motor identifica aquellas obras cuya bandera de alerta se encuentre en estado nulo (`quiebres IS NULL`).
2. **Asignación de Estado Conforme:** Se establece de forma masiva `quiebres = 'NO'`, limpiando simultáneamente los campos descriptivos (`motivoQuiebre = ''`, `comentarioQuiebre = ''`), lo cual asegura que los filtros analíticos de la consola distingan con precisión las obras regulares de aquellas con contingencias.

### 3.3 Fase 3: Sincronización de Diagnóstico y Comentarios del Robot RPA
1. **Recuperación de la Trama de Control:** Para las obras que registran solicitudes enviadas a la pasarela automatizada, el sistema extrae de la vista de auditoría (`view_ultimo_log_trama_rpa_oc`) el último registro transaccional procesado.
2. **Asociación de Atributos de Trazabilidad:** Se vincula a la obra el código de solicitud gestionado (`solicitudRobot`), la fecha y hora exacta formateada (`fechaRobot`) y el mensaje descriptivo devuelto por SAP (`comentarioRobot`).
3. **Consolidación en la Consola:** Los datos quedan almacenados directamente en el registro analítico de la obra, permitiendo que la consola de control visualice el motivo del rechazo o retraso sin necesidad de realizar consultas en tiempo real a las bitácoras del robot.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgraph_Entrada [" Inicio y Validación de Privilegios "]
        A["🟢 Inicio: Invocación del Pipeline de Situación de Obras"] --> B["Verificar Credenciales y Permiso de Dashboard de Control"]
        B --> C["Cargar Matriz Base de Obras en Repositorio Analítico"]
    end

    subgraph Subgraph_Evaluacion [" Evaluación Algorítmica de Quiebres Móviles "]
        C --> D{"¿Registra Solicitudes de Orden de Compra Opex con Alerta Presupuestal?"}
        D -- "Condición Detectada" --> E["Clasificar Modalidad (Creación, Edición o Certificación)"]
        D -- "Sin Restricciones" --> F["Marcar Proyecto en Estado Regular (quiebres = NO)"]
        E --> G["Establecer Alerta Operativa en Obra (quiebres = SI)"]
    end

    subgraph Subgraph_Sincronizacion [" Sincronización con Robot de Automatización "]
        G --> H["Consultar Registro de Mensajería del Robot de Compras"]
        H --> I["Asociar Código de Solicitud, Fecha y Comentario de Diagnóstico"]
        I --> J["Persistir Indicadores Consolidados en Registro Analítico"]
    end

    subgraph Subgraph_Cierre [" Consolidación y Disponibilización "]
        F --> K["Consolidar Indicadores Globales de Red Móvil"]
        J --> K
        K --> L["🟢 Fin: Tablero de Situación Actualizado para Gestores de Red Móvil"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Red Móvil / Analista
    participant Consola as Consola Web HubLean
    participant Orquestador as Servicio Orquestador de Situación
    participant MotorOpex as Motor de Evaluación de Quiebres Opex
    participant RepositorioLogs as Repositorio de Auditoría RPA
    participant RepositorioAnalitico as Base de Datos de Reportes Analíticos

    Gestor->>Consola: Solicita actualización de situación operativa de proyectos móviles
    Consola->>Orquestador: Invocar procesamiento de situación consolidada
    Orquestador->>RepositorioAnalitico: Poblar registros base de proyectos móviles y Opex
    Orquestador->>MotorOpex: Ejecutar evaluación algorítmica de quiebres Opex
    MotorOpex->>RepositorioAnalitico: Identificar proyectos con solicitud OC y alerta presupuestal activa
    MotorOpex->>RepositorioAnalitico: Actualizar indicador de quiebre (quiebres = 'SI')
    MotorOpex->>RepositorioAnalitico: Normalizar proyectos sin contingencias (quiebres = 'NO')
    MotorOpex->>RepositorioLogs: Extraer última trama de auditoría del robot por obra móvil
    RepositorioLogs-->>MotorOpex: Retorna código de solicitud, fecha y comentario técnico
    MotorOpex->>RepositorioAnalitico: Actualizar atributos informativos de la respuesta del robot
    MotorOpex-->>Orquestador: Notificar finalización conforme de la etapa
    Orquestador-->>Consola: Confirmar actualización exitosa del tablero
    Consola-->>Gestor: Desplegar indicadores y obras en quiebre para mitigación
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Control y Variables de Negocio
A continuación se especifican las variables evaluadas y procesadas durante la detección de quiebres en proyectos de Red Móvil y gasto operativo:

| Variable / Atributo | Denominación en el Negocio | Tipo de Dato | Origen / Dependencia Funcional | Regla de Validación y Restricción |
|---|---|---|---|---|
| `itemplan` | Código Identificador de Obra | Alfanumérico (13) | Maestro de Proyectos (`planobra`) | Estructura canónica obligatoria según `RN-FIJ-001`. |
| `codigo_solicitud` | Código de Solicitud de Orden de Compra | Alfanumérico (15) | Maestro de Solicitudes Opex | Código unívoco emitido para trámite ante el robot de compras. |
| `tipo_solicitud` | Tipo de Transacción Operativa | Numérico (1) | Maestro de Tipos de Solicitud | Valores procesados: 1 (Creación), 2 (Edición), 3 (Certificación). |
| `flg_presupuesto_oc` | Estado de Disponibilidad Presupuestal | Numérico (1) | Módulo Validador de Presupuesto | Indicador de control: 1 (Sin Presupuesto), 2 (Presupuesto Insuficiente), 3 (Bloqueo Temporal). |
| `quiebres` | Indicador de Quiebre Operativo | Texto (2) | Motor de Conciliación Opex | Bivalente: `'SI'` ante condición de quiebre detectada; `'NO'` en caso regular. |
| `solicitudRobot` | Solicitud Auditada por el Robot | Alfanumérico (15) | Trazabilidad Robot RPA | Identificador de la última transacción sincronizada con el servicio automatizado. |
| `fechaRobot` | Estampa Temporal del Robot | Fecha / Hora | Bitácora de Procesamiento RPA | Formato estándar de presentación: `DD/MM/YYYY HH:MM:SS`. |
| `comentarioRobot` | Comentario de Respuesta del Robot | Texto Libre | Sistema Automatizado SAP/RPA | Mensaje literal devuelto por la pasarela externa (ej. error en cuenta Opex). |

### 5.2 Estructura de Campos en la Consola Analítica de Red Móvil
Los atributos resultantes del sub-proceso quedan disponibles en la consola analítica para el control operativo de la red móvil:

| N° | Columna en Consola | Significado de Negocio | Formato Visual | Criterio de Uso Operativo |
|:---:|:---|:---|:---:|:---|
| 1 | **Código Itemplan** | Identificador universal del proyecto móvil | Enlace interactivo | Permite acceder a la ficha técnica integral del nodo o estación. |
| 2 | **Condición de Quiebre** | Estado de alerta presupuestal u operativa | Etiqueta destacada (`SI` / `NO`) | Filtro inmediato para focalizar expedientes con parada potencial. |
| 3 | **Última Solicitud Robot** | Requerimiento de orden de compra auditado | Texto monoespaciado | Identifica el expediente tramitado ante el sistema financiero. |
| 4 | **Fecha de Gestión Robot** | Momento de la última evaluación automatizada | Fecha estándar | Permite auditar el tiempo transcurrido sin resolución técnica. |
| 5 | **Observación de Respuesta Robot** | Detalle de la inconsistencia financiera o técnica | Texto descriptivo | Guía la acción de ajuste del gestor de presupuesto móvil. |

---

## 6. Matriz de Excepciones y Respuestas de Control

A continuación se detallan las condiciones anómalas que pueden suscitarse durante la ejecución del proceso y el comportamiento de control asociado:

| Condición Anómala / Causa del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento Esperado | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Falla de consistencia al invocar la actualización de quiebres Opex en base de datos. | `MSG-FIJ-053` | `EXCEPTION_DATABASE_UPDATE_FAILED` | CoE Operaciones y TI | Reversión atómica de la transacción y registro de incidente en bitácora. | "No se pudo actualizar el estado de quiebres de obras móviles en el reporte analítico. Verifique la conexión con el repositorio de datos." |
| Obra móvil con solicitud activa pero sin registro histórico en la bitácora del robot RPA. | `MSG-FIJ-054` | `WARN_MISSING_RPA_LOG_ENTRY` | Control de Proyectos Móvil | Marcación de quiebre en `'SI'` con campos de auditoría del robot en estado pendiente. | "La obra móvil presenta quiebre presupuestal pero aún no registra confirmación de auditoría por parte del robot de órdenes de compra." |
| Registro de obra con estatus de quiebre indeterminado tras la evaluación de reglas. | `MSG-FIJ-055` | `WARN_NULL_QUIEBRE_STATUS_RECOVERED` | Soporte Operacional Fija | Normalización automática forzando el valor `'NO'` para evitar registros huérfanos. | "Se regularizó la condición de quiebre indeterminada asignando el estado normal por defecto a la obra móvil." |
| Intento de procesamiento de situación sin credenciales válidas o perfil con permisos insuficientes. | `MSG-FIJ-001` | `AUTH_UNAUTHORIZED_ACCESS` | Seguridad de la Información | Rechazo inmediato de la invocación antes de iniciar cualquier operación en datos. | "Acceso denegado: El usuario no cuenta con los privilegios requeridos para ejecutar la actualización de indicadores de obra." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso y Autorización RBAC
1. **Permiso DB 410 (`Dashboard Control de Obras`):** Garantiza que únicamente operadores autorizados pertenecientes a las áreas de planificación estratégica, gestión de accesos móviles y soporte técnico puedan consultar o invocar la actualización de información de situación de obras.
2. **Trazabilidad por Usuario:** Toda invocación manual o programada registra el identificador de usuario, dirección de red y estampa temporal en la bitácora transaccional (`log_tracking`).

### 7.2 Integridad Transaccional y Atomicidad
1. **Transacciones Encapsuladas:** La actualización del reporte analítico opera bajo un esquema transaccional atómico. Si la evaluación algorítmica de quiebres (`updateQuiebreRobotOpex`) detecta un fallo de integridad, se ejecuta la reversión integral y automática de la operación, garantizando que no persistan estados parciales o inconsistentes en el tablero.
2. **Idempotencia Operativa:** La rutina puede ejecutarse múltiples veces al día sin generar duplicidad de registros, sobreescribiendo limpiamente los indicadores calculados con base en el estado más reciente de la orden de compra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Detección Automatizada y Marcación de Obras Móviles con Quiebre Opex (`HU-FIJ-274`)
* **Propósito Operativo:** Identificar automáticamente y de forma masiva todos los proyectos de Red Móvil y gasto corriente (Opex) con contingencias presupuestales u órdenes de compra bloqueadas, centralizando el diagnóstico para las jefaturas de despliegue móvil y operaciones.
* **Criterios de Entrada:** Existencia de proyectos en la tabla analítica con solicitudes de orden de compra en el maestro Opex (`itemplan_solicitud_orden_compra`) en modalidades de Creación, Edición o Certificación con banderas de restricción presupuestal activas (`flg_presupuesto_oc IN (1, 2, 3)`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Evaluar la pertenencia a las transacciones autorizadas (creación, edición y certificación de orden de compra).
  - Validar que el estado de la solicitud no sea atendida ni cancelada (`estado NOT IN (2, 3)`).
  - Asignar la marca `'SI'` en el atributo de quiebre para las obras afectadas.
  - Normalizar con la marca `'NO'` las obras que no presentan contingencias activas (`quiebres IS NULL`).
  - Extraer de la vista de auditoría RPA la solicitud, fecha y comentario devuelto por el servicio automatizado para consolidar el diagnóstico de la obra.
* **Resultado y Efecto de Negocio:** Actualización íntegra de los campos de monitoreo de quiebre en el dataset de situación de Red Móvil, permitiendo a los gestores filtrar y priorizar las estaciones base o nodos móviles en riesgo en la consola analítica.
* 📌 *Traza Legacy de Verificación:* Invocación al método `updateQuiebreRobotOpex()` dentro de `mf_extractor/m_extractor.php`, orquestado desde la ruta `/actualizarReporteSituacionFija` en `cf_extractor/C_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités de Despliegue y Cobertura Móvil:** Las obras con quiebre Opex alimentan las reuniones periódicas de seguimiento para reasignar fondos o agilizar aprobaciones financieras en nodos estratégicos.
2. **Bandeja de Regularización de Órdenes de Compra:** Permite a los gestores de compras corregir de forma expedita las líneas Opex o centros de costo rechazados por el robot.
3. **Planificación de Cuadrillas de Mantenimiento:** Facilita a las empresas colaboradoras reprogramar intervenciones en nodos operativos, reduciendo tiempos muertos por falta de materiales o autorizaciones.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Detección y marcación exitosa de obra móvil con quiebre presupuestal Opex (Happy Path)
* **Dado que** existe una obra de Red Móvil en estado "En Obra" con código Itemplan válido,
* **Y** registra una solicitud de orden de compra Opex de tipo "CREACIÓN OC" en estado pendiente y con restricción presupuestal activa (`flg_presupuesto_oc = 1`),
* **Cuando** el sistema orquestador ejecuta la rutina de actualización de quiebres Opex,
* **Entonces** el campo de quiebre de la obra en la tabla analítica se actualiza con el valor `'SI'`,
* **Y** se asocia desde la bitácora RPA el código de solicitud, la fecha y el comentario técnico emitido por el servicio automatizado,
* **Y** la obra queda disponible con indicador de alerta en el tablero de situación para la intervención del gestor de acceso móvil.

#### Escenario 2: Asignación de condición regular a obra móvil sin restricciones de orden de compra
* **Dado que** existe una obra de Red Móvil con solicitudes de orden de compra debidamente atendidas o sin alertas presupuestales,
* **Cuando** concluye el proceso de evaluación algorítmica de quiebres,
* **Entonces** el sistema establece el indicador de quiebre en `'NO'`,
* **Y** los campos de motivo y comentario de quiebre se limpian de manera atómica, garantizando que el proyecto se reporte como operativo.

#### Escenario 3: Tratamiento de obra móvil en quiebre sin historial previo en la bitácora del robot
* **Dado que** una obra móvil registra restricción presupuestal pero aún no ha sido procesada por la pasarela asíncrona del robot RPA,
* **Cuando** se ejecuta la marcación algorítmica de quiebre Opex,
* **Entonces** la obra se marca con `quiebres = 'SI'`,
* **Y** los atributos de solicitud, fecha y comentario del robot se mantienen sin información de error o con valores indicativos de pendiente de procesamiento,
* **Y** se registra la advertencia `MSG-FIJ-054` en los registros de auditoría del sistema.
