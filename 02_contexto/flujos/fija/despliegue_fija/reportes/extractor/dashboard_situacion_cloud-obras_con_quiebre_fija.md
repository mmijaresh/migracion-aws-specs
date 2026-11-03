---
title: "Flujo de Sub-Proceso - Detección y Monitoreo de Obras con Quiebre Fija"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-273"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso: Detección y Monitoreo de Obras con Quiebre Fija (`/actualizarReporteSituacionFija`)

> **Identificador del Sub-Flujo:** `FL-FIJ-SUB-OBRAS_CON_QUIEBRE`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Indicadores  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean Cloud  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Vista Asociada:** `vf_extractor/v_extractor.php`  
> **Modelo de Persistencia:** `models/mf_extractor/m_extractor.php`  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control de Obras)  
> **Historia Hija Jira:** `HU-FIJ-273` (Detección de Quiebres y Alertas de Abastecimiento Capex en Red Fija)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado Operacional:** `IN_REVIEW` (En Revisión y Homologación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo y Propósito Operacional
El sub-proceso **Detección y Monitoreo de Obras con Quiebre Fija** gobierna la evaluación algorítmica, catalogación e identificación proactiva de proyectos de inversión en infraestructura de Red Fija que presentan anomalías financieras, presupuestales o de abastecimiento logístico. 

A través del motor automatizado de conciliación Capex (`updateQuiebreRobotCapex`), el sistema audita de forma continua el estado de las solicitudes de orden de compra asociadas a cada proyecto (`itemplan`), contrastando la disponibilidad de fondos asignados, la vigencia temporal de las solicitudes y las respuestas emitidas por los robots de gestión RPA. Este mecanismo actualiza la bandera de quiebre operativo (`quiebres = 'SI'`) y vincula de manera atómica el último código de solicitud, fecha de procesamiento y comentario técnico emitido por el servicio automatizado, permitiendo a los gestores de obra y analistas de control de proyectos intervenir oportunamente antes de que se produzca una paralización física en campo.

### 1.2 Alcance del Módulo
Este sub-proceso comprende:
1. La inspección sistemática del repositorio de obras de inversión fija (`planobra`) y solicitudes de orden de compra vinculadas (`solicitud_orden_compra` y correlación `itemplan_x_solicitud_oc`).
2. El análisis de condiciones de quiebre Capex para transacciones de creación, edición y certificación de órdenes de compra.
3. La extracción del historial de respuestas automatizadas desde la vista de auditoría de tramas RPA (`view_ultimo_log_trama_rpa_oc`).
4. La actualización consolidada de la tabla analítica multidimensional (`tb_reporte_itemplan_capex`) dentro del pipeline de actualización de situación cloud de Red Fija.

### 1.3 Matriz RACI de Gobernanza Operacional
La gobernanza del sub-proceso se estructura mediante perfiles y roles de negocio formalmente definidos en el sistema, vinculados al privilegio de consulta y control del tablero de obras (Permiso DB 410: `Dashboard Control de Obras`):

| Actividad Operativa / Fase | Analista de Control y Presupuesto (ADMINISTRADOR) | Gestor de Despliegue (GESTOR VIP) | Especialista de Soporte Operacional (DESPLIEGUE_SOPORTE) | Sistema Orquestador HubLean (Motor Robot Capex) |
|---|:---:|:---:|:---:|:---:|
| **1. Invocación y Sincronización del Pipeline de Situación** | **A** | I | R | **R** |
| **2. Evaluación Algorítmica de Quiebres Capex de Obras** | I | I | I | **A / R** |
| **3. Extracción de Respuestas y Comentarios del Robot RPA** | I | I | I | **A / R** |
| **4. Análisis y Gestión de Obras Marcadas en Quiebre** | **A** | **R** | C | **S** |

*Convenciones RACI:* **R** = Responsable de la Ejecución; **A** = Aprobador / Responsable Final (Accountable); **C** = Consultado; **S** = Soporte Técnico / Sistema; **I** = Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Entorno
1. **Autenticación y Sesión Válida:** El usuario o servicio orquestador debe contar con una sesión activa y token JWT válido en el ecosistema HubLean (`RN-GLO-001`).
2. **Autorización RBAC:** Acceso concedido al módulo de dashboard de control y reportes de obra (Permiso DB `410`: `Dashboard Control de Obras`), asignado a los perfiles `ADMINISTRADOR`, `GESTOR VIP`, `HUBLEAN AMBOS`, `SOPORTE`, `DESPLIEGUE_SOPORTE` y `TI_SOPORTE`.
3. **Consistencia Transaccional Previa:** La tabla de reporte analítico (`tb_reporte_itemplan_capex`) debe haber completado la carga base de costos y proyectos activos mediante la rutina de llenado Capex (`llenarTablaReporteCapex`).
4. **Disponibilidad de Vistas de Auditoría:** La vista relacional de trazabilidad de robots (`view_ultimo_log_trama_rpa_oc`) debe encontrarse operativa y sincronizada con el log de mensajería asíncrona de SAP/RPA.

### 2.2 Catálogo de Tipologías de Quiebre Operativo
Las tipologías de quiebre evaluadas algorítmicamente por el motor de negocio corresponden a impedimentos formales que detienen el flujo financiero u operativo del proyecto:

| N° | Tipología de Quiebre | Origen y Criterio de Activación | Impacto en el Proyecto de Red Fija |
|:---:|:---|:---|:---|
| 01 | **Quiebre Presupuestal Capex** | Insuficiencia de fondos en la bolsa de inversión (`flg_presupuesto_oc IN (1, 2, 3)`), donde la partida presupuestal asignada al subproyecto o zonal no cuenta con saldo disponible para autorizar la orden de compra. | Bloqueo preventivo de la emisión o incremento de orden de compra; la obra no puede iniciar ejecución ni recibir imputación contable. |
| 02 | **Quiebre por Rechazo de Solicitud OC** | Solicitud de orden de compra rechazada o devuelta por la pasarela de integración financiera o comités de control de gasto. | Requiere regularización administrativa inmediata o rediseño de partidas de obra para reactivar la solicitud. |
| 03 | **Quiebre por Obsolescencia Temporal** | Solicitud de orden de compra pendiente sin atención que supera los tiempos máximos de permanencia operativa o expira por cierre de ciclo presupuestal. | La solicitud queda estancada; el robot RPA la marca con observación para descarte o renegociación. |
| 04 | **Quiebre Logístico de Materiales** | Discrepancia entre la reserva de materiales planificada y la disponibilidad en almacén de la empresa colaboradora. | Paralización física de tendido de fibra óptica o montaje de infraestructura en planta externa. |

### 2.3 Catálogo de Estados del Plan de Obra Involucrados
Los proyectos evaluados en el flujo de quiebre pertenecen a fases operativas activas de Red Fija, formalmente tipificados según la norma técnica del sistema:

| ID Estado | Denominación Semántica de Negocio | Condición Operativa en Red Fija | Tratamiento en Detección de Quiebres |
|:---:|:---|:---|:---|
| `1` | **Pre Registro** | Creación inicial del expediente técnico en plataforma. | Excluido de quiebres Capex directos hasta contar con asignación formal. |
| `2` | **Diseño** | Elaboración y validación de ingeniería de detalle. | Evaluación condicional de cupo presupuestal previo a la orden de compra. |
| `3` | **En Obra** | Ejecución física y constructiva en campo por la EECC. | **Foco Crítico:** Monitoreo prioritario de quiebre para evitar paralización de cuadrillas. |
| `4` | **Terminado** | Cierre de trabajos físicos en campo, pendiente de liquidación. | Monitoreo de solicitudes de certificación de orden de compra. |
| `19` | **En Licencia** | Trámite de autorizaciones municipales o permisos ambientales. | Monitoreo de solicitudes complementarias asociadas a permisos. |
| `20` | **En Aprobación** | Validación de expediente previo a liberación de fondos. | Validación estricta de saldo presupuestal disponible. |

### 2.4 Catálogo de Tipos de Transacción de Orden de Compra
El motor clasifica y audita las siguientes operaciones según su identificador formal de transacción:

| Tipo Solicitud ID | Denominación de Negocio | Propósito Operacional |
|:---:|:---|:---|
| `1` | **CREACIÓN OC** | Solicitud original de compromiso presupuestal para el inicio de la obra. |
| `2` | **EDICIÓN OC** | Ajuste o ampliación de valorización económica por variaciones de diseño o partidas adicionales. |
| `3` | **CERTIFICACIÓN OC** | Solicitud de liquidación y acreditación contable de trabajos culminados conforme. |
| `4` | **ANULACIÓN OC** | Cancelación formal del requerimiento por desistimiento o trunco de obra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Fase 1: Identificación y Marcación Algorítmica de Obras en Quiebre
1. **Disparo de la Evaluación Capex:** El motor orquestador ejecuta la rutina de conciliación analítica sobre los registros activos en la tabla de situación de proyectos (`tb_reporte_itemplan_capex`).
2. **Filtrado de Solicitudes Comprometidas:** Se auditan las transacciones enlazadas a través del correlativo de obra (`itemplan_x_solicitud_oc`) y el maestro de solicitudes (`solicitud_orden_compra`), aplicando las siguientes compuertas de negocio:
   - Tipo de solicitud enfocado en transacciones operativas: `tipo_solicitud IN (1, 2, 3)` (Creación, Edición y Certificación de OC).
   - Estado de solicitud activo y no finalizado: `estado NOT IN (2, 3)` (donde estado 2 corresponde a atendida y estado 3 corresponde a cancelada).
   - Bandera de control presupuestal activada: `flg_presupuesto_oc IN (1, 2, 3)` (alertas de déficit o bloqueo presupuestal emitidas por el validador financiero).
3. **Actualización de la Bandera de Quiebre:** Todo proyecto de Red Fija que cumpla con los criterios descritos es marcado de manera unificada con el valor `quiebres = 'SI'` en la entidad de consolidación analítica.

### 3.2 Fase 2: Enlace de Evidencias y Trazabilidad del Robot RPA
1. **Cruce con la Bitácora de Procesamiento:** El motor consulta la vista especializada de auditoría (`view_ultimo_log_trama_rpa_oc`), agrupando por identificador de obra (`itemplan`) el registro de mensajería más reciente.
2. **Extracción de Atributos de Control:** Para cada obra en quiebre, el servicio recupera:
   - El código unívoco de la solicitud procesada por el robot (`solicitudRobot`).
   - La estampa de tiempo formateada de la última interacción (`fechaRobot` con patrón `DD/MM/YYYY HH:MM:SS`).
   - El comentario literal retornado por el servicio de automatización (`comentarioRobot`).
3. **Persistencia Atómica de Atributos:** Se actualizan los campos informativos en el registro del proyecto dentro de `tb_reporte_itemplan_capex`, asegurando que el tablero exponga el detalle exacto de la respuesta sin requerir búsquedas adicionales en el repositorio de logs.

### 3.3 Fase 3: Regularización de Proyectos Libres de Quiebre
1. **Barrido de Registros Nulos:** Tras concluir las marcaciones de quiebre Capex y Opex, el sistema evalúa las obras cuya condición de quiebre permanece sin definir (`quiebres IS NULL`).
2. **Asignación de Estado Conforme:** Se establece por defecto `quiebres = 'NO'`, inicializando en blanco los campos de motivo y comentario (`motivoQuiebre = ''`, `comentarioQuiebre = ''`), garantizando la integridad de datos para filtros y consolidaciones ejecutivas.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Subgraph_Entrada [" Inicio y Extracción de Parámetros "]
        A["🟢 Inicio: Invocación del Proceso de Situación Fija"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C["Cargar Registros Base de Proyectos en Repositorio Analítico"]
    end

    subgraph Subgraph_Evaluacion [" Evaluación Algorítmica de Quiebres "]
        C --> D{"¿Registra Solicitudes OC Pendientes con Alerta Presupuestal?"}
        D -- "Condición Cumplida" --> E["Clasificar Tipo de Transacción (Creación, Edición o Certificación)"]
        D -- "Sin Restricciones" --> F["Marcar Proyecto en Estado Regular (quiebres = NO)"]
        E --> G["Establecer Indicador de Alerta (quiebres = SI)"]
    end

    subgraph Subgraph_Trazabilidad [" Sincronización con Robot RPA "]
        G --> H["Consultar Registro de Auditoría de Mensajería Automatizada"]
        H --> I["Asociar Código de Solicitud, Fecha y Comentario de Respuesta"]
        I --> J["Persistir Indicadores Consolidados en Tabla de Situación"]
    end

    subgraph Subgraph_Cierre [" Disponibilización y Cierre "]
        F --> K["Consolidar Registros Auditados"]
        J --> K
        K --> L["🟢 Fin: Datos Listos para Consola Analítica y Comités de Obra"]
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Analista de Control y Presupuesto
    participant Consola as Consola Web HubLean
    participant Orquestador as Servicio Orquestador de Situación
    participant MotorCapex as Motor de Evaluación de Quiebres
    participant RepositorioLogs as Repositorio de Auditoría RPA
    participant RepositorioAnalitico as Base de Datos de Reportes Capex

    Gestor->>Consola: Solicita actualización de situación operativa de proyectos
    Consola->>Orquestador: Invocar procesamiento de situación consolidada
    Orquestador->>RepositorioAnalitico: Poblar registros base de proyectos de Red Fija
    Orquestador->>MotorCapex: Ejecutar evaluación algorítmica de quiebres Capex
    MotorCapex->>RepositorioAnalitico: Identificar proyectos con solicitud OC y alerta presupuestal activa
    MotorCapex->>RepositorioAnalitico: Actualizar indicador de quiebre (quiebres = 'SI')
    MotorCapex->>RepositorioLogs: Extraer última trama de auditoría del robot por proyecto
    RepositorioLogs-->>MotorCapex: Retorna código de solicitud, fecha y comentario técnico
    MotorCapex->>RepositorioAnalitico: Registrar atributos de auditoría del robot en la obra
    MotorCapex->>RepositorioAnalitico: Normalizar proyectos sin alertas (quiebres = 'NO')
    MotorCapex-->>Orquestador: Notificar finalización conforme de la etapa
    Orquestador-->>Consola: Confirmar actualización exitosa del tablero
    Consola-->>Gestor: Desplegar indicadores y proyectos en quiebre para gestión
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Control y Variables de Negocio
A continuación se especifican las variables procesadas durante la detección y marcación de quiebres en proyectos de Red Fija:

| Variable / Atributo | Denominación en el Negocio | Tipo de Dato | Origen / Dependencia Funcional | Regla de Validación y Restricción |
|---|---|---|---|---|
| `itemplan` | Código Identificador de Obra | Alfanumérico (13) | Maestro de Proyectos (`planobra`) | Estructura canónica obligatoria según `RN-FIJ-001`. |
| `codigo_solicitud` | Código de Solicitud de Orden de Compra | Alfanumérico (15) | Gestión de Solicitudes OC | Identificador único emitido para trámite en sistemas financieros. |
| `tipo_solicitud` | Tipo de Transacción Presupuestal | Numérico (1) | Maestro de Tipos de Solicitud | Valores válidos: 1 (Creación), 2 (Edición), 3 (Certificación). |
| `flg_presupuesto_oc` | Estado de Disponibilidad Presupuestal | Numérico (1) | Módulo Validador de Presupuesto | Indicador de control: 1 (Sin Presupuesto), 2 (Presupuesto Insuficiente), 3 (Bloqueo Temporal). |
| `quiebres` | Indicador de Quiebre Operativo | Texto (2) | Motor de Evaluación Capex | Bivalente: `'SI'` ante condición anómala detectada; `'NO'` en caso regular. |
| `solicitudRobot` | Solicitud Auditada por el Robot | Alfanumérico (15) | Trazabilidad Robot RPA | Código de solicitud correspondiente a la última respuesta procesada. |
| `fechaRobot` | Estampa Temporal del Robot | Fecha / Hora | Bitácora de Procesamiento RPA | Formato de presentación: `DD/MM/YYYY HH:MM:SS`. |
| `comentarioRobot` | Comentario de Respuesta del Robot | Texto Libre | Sistema Automatizado SAP/RPA | Mensaje literal devuelto por el servicio externo (ej. error de bolsa presupuestal). |

### 5.2 Estructura de Campos en la Consola Analítica de Red Fija
Los atributos generados por este sub-proceso quedan expuestos en la vista de monitoreo de proyectos para su explotación operativa:

| N° | Columna en Consola | Significado de Negocio | Formato Visual | Criterio de Uso Operativo |
|:---:|:---|:---|:---:|:---|
| 1 | **Código Itemplan** | Identificador universal del proyecto | Enlace interactivo | Permite abrir la ficha integral del proyecto. |
| 2 | **Condición de Quiebre** | Estado de alerta presupuestal o logística | Etiqueta destacada (`SI` / `NO`) | Filtro rápido para focalizar obras críticas. |
| 3 | **Última Solicitud Robot** | Requerimiento de orden de compra evaluado | Texto monoespaciado | Identifica el expediente financiero observado. |
| 4 | **Fecha de Gestión Robot** | Momento de la última evaluación automatizada | Fecha estándar | Permite auditar la antigüedad del impedimento. |
| 5 | **Observación de Respuesta Robot** | Detalle de la inconsistencia financiera o técnica | Texto descriptivo | Guía la acción correctiva del gestor de presupuesto. |

---

## 6. Matriz de Excepciones y Respuestas de Control

A continuación se detallan las condiciones anómalas que pueden suscitarse durante la ejecución del proceso y el comportamiento de control asociado:

| Condición Anómala / Causa del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento Esperado | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Falla de consistencia al invocar la actualización de quiebres Capex en base de datos. | `MSG-FIJ-050` | `EXCEPTION_DATABASE_UPDATE_FAILED` | CoE Operaciones y TI | Reversión atómica de la transacción y registro de incidente en bitácora. | "No se pudo actualizar el estado de quiebres de obras en el reporte analítico. Verifique la conexión con el repositorio de datos." |
| Proyecto con solicitud activa pero sin registro histórico en la bitácora del robot RPA. | `MSG-FIJ-051` | `WARN_MISSING_RPA_LOG_ENTRY` | Control de Proyectos Fija | Marcación de quiebre en `'SI'` con campos de auditoría del robot inicializados en advertencia. | "La obra presenta quiebre presupuestal pero aún no registra confirmación de auditoría por parte del robot de órdenes de compra." |
| Registro de proyecto con estatus de quiebre indeterminado al finalizar la evaluación. | `MSG-FIJ-052` | `WARN_NULL_QUIEBRE_STATUS_RECOVERED` | Soporte Operacional Fija | Normalización automática forzando el valor `'NO'` para evitar registros huérfanos. | "Se regularizó la condición de quiebre indeterminada asignando el estado normal por defecto a la obra." |
| Intento de procesamiento de situación sin credenciales válidas o perfil con permisos insuficientes. | `MSG-FIJ-001` | `AUTH_UNAUTHORIZED_ACCESS` | Seguridad de la Información | Rechazo inmediato de la invocación antes de iniciar cualquier operación en datos. | "Acceso denegado: El usuario no cuenta con los privilegios requeridos para ejecutar la actualización de indicadores de obra." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso y Autorización RBAC
1. **Permiso DB 410 (`Dashboard Control de Obras`):** Garantiza que únicamente operadores autorizados pertenecientes a las gerencias de control de proyectos, planta externa y soporte técnico puedan consultar o invocar la actualización de información de situación de obras.
2. **Trazabilidad por Usuario:** Toda invocación manual o programada registra el identificador de usuario, dirección de red y estampa temporal en la bitácora transaccional (`log_tracking`).

### 7.2 Integridad Transaccional y Atomicidad
1. **Transacciones Encapsuladas:** La actualización del reporte analítico opera bajo un esquema transaccional atómico. Si la evaluación algorítmica de quiebres (`updateQuiebreRobotCapex`) detecta un fallo de integridad, se ejecuta la reversión integral y automática de la operación, garantizando que no persistan estados parciales o inconsistentes en el tablero.
2. **Idempotencia Operativa:** La rutina puede ejecutarse múltiples veces al día sin generar duplicidad de registros, sobreescribiendo limpiamente los indicadores calculados con base en el estado más reciente de la orden de compra.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Detección Automatizada y Marcación de Obras con Quiebre Capex (`HU-FIJ-273`)
* **Propósito Operativo:** Identificar automáticamente y de forma masiva todos los proyectos de Red Fija con contingencias de presupuesto u orden de compra no resueltas, centralizando el diagnóstico para los equipos de gestión de inversiones.
* **Criterios de Entrada:** Existencia de proyectos en la tabla analítica con solicitudes de orden de compra asociadas en modalidades de Creación, Edición o Certificación con banderas de restricción presupuestal activas (`flg_presupuesto_oc IN (1, 2, 3)`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Evaluar la pertenencia a las transacciones autorizadas (creación, edición y certificación de orden de compra).
  - Validar que el estado de la solicitud no sea atendida ni cancelada.
  - Asignar la marca `'SI'` en el atributo de quiebre para las obras afectadas.
  - Extraer de la vista de auditoría RPA la solicitud, fecha y comentario devuelto por el servicio externo.
  - Asignar la marca `'NO'` a las obras que no presentan ninguna de las restricciones evaluadas.
* **Resultado y Efecto de Negocio:** Actualización íntegra de los campos de monitoreo de quiebre en el dataset de situación de Red Fija, permitiendo a los gestores filtrar y priorizar las obras en riesgo en la consola analítica.
* 📌 *Traza Legacy de Verificación:* Invocación al método `updateQuiebreRobotCapex()` dentro de `mf_extractor/m_extractor.php`, orquestado desde la ruta `/actualizarReporteSituacionFija` en `cf_extractor/C_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Comités Semanales de Control de Obra:** Las obras marcadas con quiebre presupuestal alimentan las listas de discusión de comités de gestión de inversión para asignación de partidas adicionales o reasignación de bolsas zonales.
2. **Bandeja de Gestión de Solicitudes OC:** Permite a los especialistas de contratación identificar qué expedientes requieren rectificación de centros de costos o cuentas contables antes de reenviar la solicitud al robot.
3. **Planes de Mitigación de Cuadrillas:** Facilita a las empresas colaboradoras la reprogramación operativa de brigadas de tendido de fibra en proyectos no afectados, mitigando costos por horas improductivas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Detección y marcación exitosa de proyecto con quiebre presupuestal (Happy Path)
* **Dado que** existe un proyecto de Red Fija en estado "En Obra" con código Itemplan válido,
* **Y** registra una solicitud de orden de compra de tipo "CREACIÓN OC" en estado pendiente y con alerta presupuestal activa (`flg_presupuesto_oc = 1`),
* **Cuando** el sistema orquestador ejecuta la rutina de actualización de quiebres Capex,
* **Entonces** el campo de quiebre de la obra en la tabla analítica se actualiza con el valor `'SI'`,
* **Y** se recupera desde la bitácora RPA el código de solicitud, la fecha y el comentario técnico emitido por el servicio automatizado,
* **Y** la obra queda disponible con indicador de alerta en el tablero de situación para la intervención del gestor de presupuesto.

#### Escenario 2: Asignación de condición regular a proyecto sin restricciones de orden de compra
* **Dado que** existe un proyecto de Red Fija con solicitudes de orden de compra debidamente atendidas o sin alertas presupuestales,
* **Cuando** concluye el proceso de evaluación algorítmica de quiebres,
* **Entonces** el sistema establece el indicador de quiebre en `'NO'`,
* **Y** los campos de motivo y comentario de quiebre se limpian de manera atómica, garantizando que el proyecto se reporte como operativo.

#### Escenario 3: Tratamiento de obra en quiebre sin historial previo en la bitácora del robot
* **Dado que** una obra registra bandera de restricción presupuestal pero aún no ha sido procesada por la pasarela asíncrona del robot RPA,
* **Cuando** se ejecuta la marcación algorítmica de quiebre Capex,
* **Entonces** la obra se marca con `quiebres = 'SI'`,
* **Y** los atributos de solicitud, fecha y comentario del robot se mantienen sin información de error o se consignan con valores indicativos de pendiente de procesamiento,
* **Y** se registra la advertencia `MSG-FIJ-051` en los registros de auditoría del sistema.
