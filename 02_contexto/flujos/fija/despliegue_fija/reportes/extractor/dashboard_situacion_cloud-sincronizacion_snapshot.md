---
title: "Flujo de Sub-Proceso - Sincronización y Actualización de Snapshot Cloud"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-275"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso: Sincronización y Actualización de Snapshot Cloud (`/actualizarReporteSituacionFija`)

> **Identificador del Sub-Flujo:** `FL-FIJ-SUB-SINCRONIZACION_SNAPSHOT`  
> **Flujo Padre Orquestador:** `02_contexto/flujos/fija/despliegue_fija/reportes/extractor/dashboard_situacion_cloud.md`  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Subdominio Operativo:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes e Indicadores  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean Cloud  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Vista Asociada:** `vf_extractor/v_extractor.php`  
> **Modelo de Persistencia:** `models/mf_extractor/m_extractor.php`  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control de Obras)  
> **Historia Hija Jira:** `HU-FIJ-275` (Orquestación Transaccional y Sincronización de Snapshot Analítico de Situación Cloud)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado Operacional:** `IN_REVIEW` (En Revisión y Homologación SSOT)

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo y Propósito Operacional
El sub-proceso **Sincronización y Actualización de Snapshot Cloud** gobierna la ejecución atómica y orquestada del pipeline de recálculo masivo de métricas operativas, financieras y de abastecimiento para todo el parque de obras de Red Fija.

A través del motor de consolidación (`actualizarReporteSituacionFija` y su rutina nuclear `generarNewReporteLucho`), el sistema ejecuta una secuencia unificada bajo control transaccional estricto. Este pipeline sincroniza la tabla analítica multidimensional (`tb_reporte_itemplan_capex`), consolidando proyectos unitarios e ítems madre, cruzando saldos Capex/Opex, validando disponibilidades presupuestales proyectadas, auditando la respuesta de robots de órdenes de compra (RPA), normalizando situaciones operativas de liquidación y capturando el historial de firmas digitales. Al finalizar satisfactoriamente, el snapshot analítico queda completamente actualizado, sirviendo como la Fuente Única de Verdad (SSOT) para los tableros gerenciales y la extracción de datos offline de la Dirección de Operaciones.

### 1.2 Alcance del Módulo
Este sub-proceso comprende:
1. La inicialización y gobierno del ciclo transaccional atómico en el repositorio relacional corporativo.
2. El vaciado e inserción masiva de la línea base de obras Capex y su posterior enriquecimiento analítico.
3. El encadenamiento secuencial de actualizaciones de quiebres por robot RPA tanto en Capex como en Opex.
4. La conciliación de órdenes de compra activas, cálculo del costo unitario inicial, disponible proyectado y sincronización de expedientes madre.
5. El cómputo y normalización de situaciones operativas de obra (en diseño, en obra, terminadas, en certificación, truncas y canceladas).
6. El registro de auditoría en la bitácora transaccional y la confirmación definitiva o reversión total ante contingencias operativas.

### 1.3 Matriz RACI de Gobernanza Operacional
La gobernanza del sub-proceso se estructura mediante perfiles y roles de negocio formalmente homologados en el catálogo corporativo de Red Fija (Permiso DB 410: `Dashboard Control de Obras`):

| Actividad Operativa / Fase | Analista de Control y Presupuesto (ADMINISTRADOR) | Gestor de Despliegue (GESTOR VIP) | Especialista de Soporte Operacional (DESPLIEGUE_SOPORTE) | Sistema Orquestador HubLean (Motor Transaccional) |
|---|:---:|:---:|:---:|:---:|
| **1. Invocación y Disparo del Pipeline de Sincronización** | **A** | I | R | **R** |
| **2. Ejecución Atómica del Pipeline de Consolidación Multidimensional** | I | I | I | **A / R** |
| **3. Auditoría de Consistencia Transaccional y Rollback Preventivo** | I | I | I | **A / R** |
| **4. Validación y Disponibilización del Snapshot para Tableros Gerenciales** | **A** | **R** | C | **S** |

*Convenciones RACI:* **R** = Responsable de la Ejecución; **A** = Aprobador / Responsable Final (Accountable); **C** = Consultado; **S** = Soporte Técnico / Sistema; **I** = Informado.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Entorno
1. **Autenticación y Sesión Válida:** El usuario o tarea automatizada debe contar con credenciales corporativas activas y sesión verificada en la plataforma HubLean (`RN-GLO-001`).
2. **Autorización RBAC:** Disponer del privilegio operativo habilitado para el control de obras y sincronización analítica (Permiso DB `410`: `Dashboard Control de Obras`), asignado a los roles `ADMINISTRADOR`, `GESTOR VIP`, `HUBLEAN AMBOS`, `SOPORTE`, `DESPLIEGUE_SOPORTE` y `TI_SOPORTE`.
3. **Disponibilidad de Repositorios Transaccionales:** Conectividad y consistencia operacional garantizada en las tablas maestras de obras (`planobra`), solicitudes de orden de compra (`solicitud_orden_compra`), expedientes madre (`itemplan_madre`) y vistas analíticas de costos y tramas RPA.
4. **Exclusividad Operativa de Snapshot:** La ejecución del proceso requiere aislamiento transaccional para evitar lecturas sucias durante el vaciado y repoblado del dataset analítico.

### 2.2 Catálogo de Fases y Macro-Pasos del Pipeline de Sincronización
La secuencia de consolidación transaccional se compone de 19 pasos deterministas encadenados de forma síncrona:

| Secuencia | Macro-Paso Operacional | Método de Consolidación | Objeto y Efecto de Negocio |
|:---:|:---|:---|:---|
| 01 | **Carga Base Capex** | `llenarTablaReporteCapex()` | Vaciado y repoblado masivo de proyectos de inversión Capex activos. |
| 02 | **Quiebres Robot Capex** | `updateQuiebreRobotCapex()` | Marcación de alertas presupuestales Capex evaluadas por RPA. |
| 03 | **Quiebres Robot Opex** | `updateQuiebreRobotOpex()` | Marcación de restricciones presupuestales Opex evaluadas por RPA. |
| 04 | **Validación OC Capex** | `updateTieneOcCapex()` | Conciliación de solicitudes y órdenes de compra emitidas para Capex. |
| 05 | **Validación OC Opex** | `updateTieneOcOpex()` | Conciliación de solicitudes y órdenes de compra emitidas para Opex. |
| 06 | **Última Solicitud Capex** | `updateUltimaSolOcCapex()` | Enlace del código y estado de la solicitud Capex más reciente. |
| 07 | **Última Solicitud Opex** | `updateUltimaSolOcOpex()` | Enlace del código y estado de la solicitud Opex más reciente. |
| 08 | **Disponible Proyectado** | `updateDisponibleProyectadoCapex()` | Cálculo del diferencial financiero entre bolsa asignada y costo comprometido. |
| 09 | **Situación En Aprobación** | `updateSituacion0()` | Normalización de proyectos en fase de aprobación y control previo. |
| 10 | **Situación En Obra/Diseño** | `updateSituacion1()` | Identificación de obras en ejecución constructiva e ingeniería. |
| 11 | **Situación Terminadas** | `updateSituacionTerminado()` | Homologación de obras con trabajos físicos culminados en campo. |
| 12 | **Situación En Certificación** | `updateSituacionEnCertificacion()` | Detección de proyectos con solicitudes de certificación en trámite. |
| 13 | **Situación Truncas / Canceladas** | `updateSituacion10_11()` | Marcación de obras canceladas o paralizadas definitivamente. |
| 14 | **Costo Inicial Capex** | `updateCostoInicialCapex()` | Determinación de la valorización base Capex al momento del registro. |
| 15 | **Costo Inicial Opex** | `updateCostoInicialOpex()` | Determinación de la valorización base Opex asignada a la partida. |
| 16 | **Normalización Costos Vacíos** | `updateCostoInicialVacio()` | Tratamiento de saldos nulos o inicializaciones pendientes a valor cero. |
| 17 | **Estado de Firma Capex** | `updateEstadoFirmaCapex()` | Captura del avance en el circuito de firmas digitales de actas. |
| 18 | **Consolidación Ítems Madre** | `insertMadreTablaReporteCapex()` | Incorporación agregada de macro-proyectos e ítems madre corporativos. |
| 19 | **Sincronización Atributos Madre** | *Métodos complementarios madre* | Actualización de OCs, disponible proyectado y firmas para ítems madre. |

### 2.3 Catálogo de Estados Operativos del Plan de Obra Sincronizados
Los proyectos procesados en la actualización abarcan la totalidad del ciclo de vida de Red Fija:

| ID Estado | Denominación Semántica de Negocio | Condición Operativa en Red Fija | Tratamiento en el Snapshot |
|:---:|:---|:---|:---|
| `1` | **Pre Registro** | Ingreso inicial del expediente en la plataforma. | Poblado base con costos iniciales estimados. |
| `2` | **Diseño** | Estudio de factibilidad e ingeniería de detalle. | Evaluación de asignación presupuestal y quiebres. |
| `3` | **En Obra** | Despliegue constructivo y tendido de infraestructura. | Monitoreo crítico de órdenes de compra y quiebres. |
| `4` | **Terminado** | Obras terminadas físicamente por la contrata. | Verificación de actas y preparación para certificación. |
| `10` | **Cancelado** | Proyecto descartado por inviabilidad técnica o comercial. | Clasificación en situación de cierre definitivo. |
| `11` | **Trunco** | Paralización irreversible previa a liquidación. | Registro de motivo de truncado y balance contable. |
| `19` | **En Licencia** | Tramitación de autorizaciones municipales o ambientales. | Auditoría de licencias asociadas a estaciones fijas. |
| `20` | **En Aprobación** | Validación de expediente previo a emisión de OC. | Verificación de cupo presupuestal disponible. |
| `22` | **Pre Liquidado** | Revisión de valorizaciones de obra ejecutada. | Consolidación de costos de mano de obra y materiales. |
| `23` | **En Certificación** | Trámite de acta de certificación y pago a contrata. | Enlace con orden de compra de certificación atendida. |

### 2.4 Segmentación Presupuestal de Dominio
El sub-proceso concilia dos bolsas de inversión diferenciadas según la naturaleza del gasto:
- **CAPEX (Inversiones de Capital):** Obras de ampliación, tendido de nueva fibra óptica, infraestructura vertical y modernización de redes de distribución exterior.
- **OPEX (Gastos Operativos):** Actividades de mantenimiento preventivo y correctivo, adecuaciones de red y servicios operativos de soporte continuo.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La operativa de sincronización de snapshot se ejecuta de manera determinista y lineal en el servidor de aplicaciones, estructurada en cinco etapas de consolidación:

```mermaid
flowchart TD
    subgraph ETAPA_1 [" Etapa 1: Gobernanza e Inicio Transaccional "]
        E1_1["Recepción de Solicitud de Sincronización"] --> E1_2["Verificación de Autenticación y Privilegio de Control (Permiso DB 410)"]
        E1_2 --> E1_3["Apertura de Transacción Atómica en Repositorio de Datos"]
    end

    subgraph ETAPA_2 [" Etapa 2: Inserción y Quiebres Automatizados "]
        E1_3 --> E2_1["Carga Base y Repoblado Masivo Capex (llenarTablaReporteCapex)"]
        E2_1 --> E2_2["Evaluación de Quiebres Robot RPA Capex (updateQuiebreRobotCapex)"]
        E2_2 --> E2_3["Evaluación de Quiebres Robot RPA Opex (updateQuiebreRobotOpex)"]
    end

    subgraph ETAPA_3 [" Etapa 3: Conciliación Financiera y OCs "]
        E2_3 --> E3_1["Conciliación de Órdenes de Compra Capex y Opex"]
        E3_1 --> E3_2["Vinculación de Última Solicitud de OC Emitida"]
        E3_2 --> E3_3["Cálculo de Saldo Presupuestal y Disponible Proyectado"]
    end

    subgraph ETAPA_4 [" Etapa 4: Clasificación Operativa y Costos Base "]
        E3_3 --> E4_1["Clasificación Multidimensional de Situaciones Operativas (0, 1, Terminado, En Certificación, Trunco)"]
        E4_1 --> E4_2["Asignación y Normalización de Costos Unitarios Iniciales"]
        E4_2 --> E4_3["Sincronización de Circuitos de Firma Digital y Macro-Proyectos Madre"]
    end

    subgraph ETAPA_5 [" Etapa 5: Cierre Transaccional y Disponibilización "]
        E4_3 --> E5_1{"¿Se completaron los 19 pasos sin error?"}
        E5_1 -- "SÍ: Operación Exitosa" --> E5_2["Confirmación Definitiva de Transacción"]
        E5_2 --> E5_3["Notificación Conforme a Consola Gerencial"]
        E5_1 -- "NO: Excepción Detectada" --> E5_4["Reversión Integral de Cambios"]
        E5_4 --> E5_5["Notificación de Error Controlado a la Consola"]
    end
```

### 3.1 Etapa 1: Validación de Acceso e Inicio de Transacción
1. El analista de control o el servicio programado invoca la sincronización del snapshot de Red Fija.
2. El sistema valida las credenciales y el Permiso DB `410` (`Dashboard Control de Obras`).
3. Se inicia formalmente una transacción atómica en el repositorio relacional corporativo, asegurando el aislamiento completo de las operaciones de escritura.

### 3.2 Etapa 2: Inserción de Línea Base y Detección de Quiebres RPA
1. Se invoca la rutina de llenado de la tabla analítica (`llenarTablaReporteCapex`), que extrae los proyectos vigentes desde la tabla maestra de obras, calculando sus importes contractuales y centros de costo.
2. Se ejecuta la auditoría algorítmica de quiebres Capex (`updateQuiebreRobotCapex`), contrastando el parque de obras contra las respuestas emitidas por los robots de gestión de órdenes de compra (RPA).
3. Se replica la evaluación para proyectos bajo régimen presupuestal Opex (`updateQuiebreRobotOpex`).

### 3.3 Etapa 3: Validación de Órdenes de Compra y Disponible Proyectado
1. Se audita la existencia y vigencia de solicitudes de órdenes de compra para cada proyecto (`updateTieneOcCapex`, `updateTieneOcOpex`).
2. Se enlazan de forma biunívoca los datos de la última solicitud atendida o pendiente (`updateUltimaSolOcCapex`, `updateUltimaSolOcOpex`).
3. Se computa el disponible proyectado (`updateDisponibleProyectadoCapex`), determinando la brecha entre el presupuesto autorizado y los compromisos adquiridos.

### 3.4 Etapa 4: Homologación de Situaciones, Costos Iniciales y Firmas
1. Se procesan secuencialmente las situaciones operativas:
   - Situación 0: Proyectos en tramitación y validación previa (`updateSituacion0`).
   - Situación 1: Proyectos en diseño constructivo y despliegue en campo (`updateSituacion1`).
   - Situación Terminado: Obras con ejecución física reportada por la contrata (`updateSituacionTerminado`).
   - Situación En Certificación: Expedientes en fase de aprobación financiera final (`updateSituacionEnCertificacion`).
   - Situación 10 y 11: Obras canceladas o truncas (`updateSituacion10_11`).
2. Se actualizan los costos unitarios iniciales para Capex y Opex, normalizando valores vacíos o no tipificados (`updateCostoInicialCapex`, `updateCostoInicialOpex`, `updateCostoInicialVacio`).
3. Se capturan los estados de firma digital en actas de certificación (`updateEstadoFirmaCapex`).
4. Se agregan los macro-proyectos e ítems madre corporativos (`insertMadreTablaReporteCapex`) y se sincronizan sus atributos homólogos.

### 3.5 Etapa 5: Cierre Transaccional y Notificación
1. Si todas las operaciones se ejecutaron de manera íntegra, el sistema efectúa la confirmación definitiva de la transacción, consolidando los datos en la tabla analítica.
2. Ante cualquier fallo de consistencia o interrupción en cualquiera de los pasos, se ejecuta la reversión total e inmediata de la transacción, devolviendo el mensaje de contingencia a la interfaz.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo Operativo y de Decisión (Mermaid Nativo)

```mermaid
flowchart TD
    Inicio["🟢 Inicio: Solicitud de Sincronización de Snapshot Analítico"] --> ValidarAcceso{"Verificar Autenticación y Privilegios del Operador (Permiso 410)"}
    
    ValidarAcceso -- "Denegado / Sesión Expirada" --> Bloqueo["🔴 Rechazo de Solicitud: Sesión No Válida o Permisos Insuficientes (MSG-FIJ-001)"]
    
    ValidarAcceso -- "Autorizado Conforme" --> AbrirTx["Apertura de Transacción Atómica en Base de Datos"]
    
    AbrirTx --> Paso1["Carga Base de Obras Capex en Tabla de Snapshot"]
    Paso1 --> Paso2["Evaluación de Alertas Presupuestales y Quiebres Robot RPA Capex"]
    Paso2 --> Paso3["Evaluación de Alertas Presupuestales y Quiebres Robot RPA Opex"]
    Paso3 --> Paso4["Conciliación y Auditoría de Órdenes de Compra Vigentes"]
    Paso4 --> Paso5["Vinculación de Última Solicitud de Orden de Compra Registrada"]
    Paso5 --> Paso6["Cálculo Financiero de Disponible Presupuestal Proyectado"]
    Paso6 --> Paso7["Normalización de Situaciones Operativas (Aprobación, Obra, Terminadas, Certificación, Truncas)"]
    Paso7 --> Paso8["Asignación y Normalización de Costos Unitarios Iniciales"]
    Paso8 --> Paso9["Sincronización de Estados de Firmas Digitales y Macro-Proyectos Madre"]
    
    Paso9 --> ValidarTx{"¿Procesamiento de los 19 Pasos Completado Sin Falla?"}
    
    ValidarTx -- "SÍ: Consistencia Absoluta" --> ConfirmarTx["Confirmación Definitiva de Transacción en Base de Datos"]
    ConfirmarTx --> Exito["🟢 Snapshot Actualizado Exitosamente: Mensaje de Conformidad (MSG-FIJ-060)"]
    
    ValidarTx -- "NO: Error de Consistencia o Conexión" --> RevertirTx["Reversión Total de Transacción (Rollback Integral)"]
    RevertirTx --> Falla["🔴 Interrupción Controlada: Alerta Técnica al Operador (MSG-FIJ-050)"]
```

### 4.2 Diagrama de Secuencia de la Orquestación Transaccional

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Control y Presupuesto
    participant Consola as Consola Web HubLean
    participant Orquestador as Servicio Orquestador de Extractor
    participant Repositorio as Repositorio Relacional Corporativo

    Operador->>Consola: Solicita Sincronización del Snapshot de Situación
    Consola->>Orquestador: Envía requerimiento de actualización analítica
    Note over Orquestador: Valida sesión activa y Permiso DB 410
    
    Orquestador->>Repositorio: Solicita apertura de transacción atómica
    Repositorio-->>Orquestador: Confirma inicio de contexto transaccional
    
    Note over Orquestador,Repositorio: Fase 1: Pobaldo base y auditoría algorítmica de quiebres RPA
    Orquestador->>Repositorio: Ejecuta repoblado masivo de proyectos Capex
    Repositorio-->>Orquestador: Confirma inserción de línea base
    Orquestador->>Repositorio: Actualiza banderas de quiebre robot Capex y Opex
    Repositorio-->>Orquestador: Confirma marcación de alertas presupuestales
    
    Note over Orquestador,Repositorio: Fase 2: Conciliación de órdenes de compra y disponible proyectado
    Orquestador->>Repositorio: Concilia órdenes de compra y última solicitud activa
    Repositorio-->>Orquestador: Confirma enlace de solicitudes de compra
    Orquestador->>Repositorio: Calcula saldo disponible proyectado por proyecto
    Repositorio-->>Orquestador: Confirma cómputo financiero
    
    Note over Orquestador,Repositorio: Fase 3: Homologación de situaciones operativas y firmas
    Orquestador->>Repositorio: Normaliza situaciones de obra y costos unitarios
    Repositorio-->>Orquestador: Confirma clasificación de expedientes
    Orquestador->>Repositorio: Consolida ítems madre y flujo de firmas digitales
    Repositorio-->>Orquestador: Confirma enriquecimiento analítico integral
    
    alt Todos los pasos ejecutados con éxito
        Orquestador->>Repositorio: Solicita confirmación definitiva de transacción
        Repositorio-->>Orquestador: Confirma persistencia consolidada de datos
        Orquestador-->>Consola: Retorna confirmación de actualización exitosa
        Consola-->>Operador: Notifica actualización de snapshot conforme
    else Se produce un fallo de integridad o excepción técnica
        Orquestador->>Repositorio: Solicita reversión integral de transacción
        Repositorio-->>Orquestador: Confirma reversión de operaciones
        Orquestador-->>Consola: Retorna detalle de error controlado
        Consola-->>Operador: Alerta al usuario sobre la contingencia detectada
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Entrada de la Invocación
La invocación al servicio de sincronización de snapshot se ejecuta a nivel de backend y no requiere parámetros manuales de filtrado, operando sobre la totalidad del parque de obras activas:

| Identificador | Nombre Funcional | Tipo de Dato | Obligatorio | Propósito Operacional |
|---|---|:---:|:---:|---|
| `token_sesion` | Credencial de Sesión Activa | Token Seguro | SÍ | Autenticación del operador y validación de Permiso DB 410. |
| `id_usuario` | Identificador del Usuario Solicitante | Alfanumérico (20) | SÍ | Registro de auditoría y trazabilidad en la bitácora transaccional. |

### 5.2 Estructura de Respuesta del Servicio de Sincronización
El servicio devuelve un objeto estructurado de control operacional que certifica el resultado de la transacción:

| Campo de Respuesta | Tipo de Dato | Valores Válidos | Significado y Efecto de Negocio |
|---|:---:|:---:|---|
| `error` | Numérico (1) | `0` (Éxito), `1` (Error) | Indicador formal de culminación transaccional satisfactoria o fallida. |
| `msj` | Texto | Cadena descriptiva | Mensaje de confirmación o descripción del motivo de reversión atómica. |

*Ejemplo de Respuesta Exitosa:*
- `error`: 0
- `msj`: "Se actualizó el reporte correctamente."

### 5.3 Tabla de Pasos del Pipeline de Consolidación Analítica
La siguiente matriz detalla el conjunto de rutinas que componen el snapshot analítico dentro de la tabla de reporte:

| Paso N° | Mnemónico de Función | Descripción Funcional de Negocio | Entidades Impactadas |
|:---:|:---|:---|:---|
| 1 | `llenarTablaReporteCapex` | Repoblado de proyectos base Capex con costos e importes contractuales. | `tb_reporte_itemplan_capex`, `planobra` |
| 2 | `updateQuiebreRobotCapex` | Detección de quiebres y alertas presupuestales Capex evaluadas por RPA. | `tb_reporte_itemplan_capex`, `solicitud_orden_compra` |
| 3 | `updateQuiebreRobotOpex` | Identificación de restricciones operativas en solicitudes de gasto Opex. | `tb_reporte_itemplan_capex`, `solicitud_orden_compra` |
| 4 | `updateTieneOcCapex` | Auditoría de emisión de órdenes de compra vigentes para Capex. | `tb_reporte_itemplan_capex`, `itemplan_x_solicitud_oc` |
| 5 | `updateTieneOcOpex` | Auditoría de emisión de órdenes de compra vigentes para Opex. | `tb_reporte_itemplan_capex`, `itemplan_x_solicitud_oc` |
| 6 | `updateUltimaSolOcCapex` | Enlace de la última solicitud de orden de compra Capex procesada. | `tb_reporte_itemplan_capex`, `solicitud_orden_compra` |
| 7 | `updateUltimaSolOcOpex` | Enlace de la última solicitud de orden de compra Opex procesada. | `tb_reporte_itemplan_capex`, `solicitud_orden_compra` |
| 8 | `updateDisponibleProyectadoCapex` | Cálculo analítico de fondos disponibles proyectados en bolsa de inversión. | `tb_reporte_itemplan_capex` |
| 9 | `updateSituacion0` | Clasificación de proyectos en fase de aprobación preliminar. | `tb_reporte_itemplan_capex` |
| 10 | `updateSituacion1` | Clasificación de proyectos en estado de diseño y obra en ejecución. | `tb_reporte_itemplan_capex` |
| 11 | `updateSituacionTerminado` | Clasificación de obras con término físico reportado por la contrata. | `tb_reporte_itemplan_capex` |
| 12 | `updateSituacionEnCertificacion` | Clasificación de obras con solicitudes de certificación en curso. | `tb_reporte_itemplan_capex` |
| 13 | `updateSituacion10_11` | Clasificación de obras canceladas o en situación de truncado definitivo. | `tb_reporte_itemplan_capex` |
| 14 | `updateCostoInicialCapex` | Fijación del costo unitario registrado al momento del inicio del proyecto. | `tb_reporte_itemplan_capex` |
| 15 | `updateCostoInicialOpex` | Fijación del costo base registrado para actividades de gasto operativo. | `tb_reporte_itemplan_capex` |
| 16 | `updateCostoInicialVacio` | Inicialización en cero de registros con costo base no consignado. | `tb_reporte_itemplan_capex` |
| 17 | `updateEstadoFirmaCapex` | Registro de trazabilidad del avance de firmas en actas de certificación. | `tb_reporte_itemplan_capex`, `solicitud_orden_compra` |
| 18 | `insertMadreTablaReporteCapex` | Consolidación de macro-proyectos e ítems madre corporativos. | `tb_reporte_itemplan_capex`, `itemplan_madre` |
| 19 | *Rutinas de Madre Complementarias* | Homologación de quiebres, OCs y disponible para ítems madre agregados. | `tb_reporte_itemplan_capex`, `itemplan_madre` |

---

## 6. Matriz de Excepciones y Respuestas de Control

A continuación se detallan las condiciones anómalas que pueden suscitarse durante el ciclo de sincronización y el comportamiento de control asociado:

| Condición Anómala / Causa del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento Esperado | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Falla de consistencia al invocar cualquiera de los pasos de actualización en base de datos. | `MSG-FIJ-050` | `EXCEPTION_DATABASE_UPDATE_FAILED` | CoE Operaciones y TI | Reversión atómica de la transacción y registro de incidente en bitácora transaccional. | "No se pudo actualizar el estado de quiebres de obras en el reporte analítico. Verifique la conexión con el repositorio de datos." |
| Intento de procesamiento de snapshot sin credenciales válidas o con sesión de usuario caducada. | `MSG-FIJ-001` | `AUTH_UNAUTHORIZED_ACCESS` | Seguridad de la Información | Rechazo inmediato de la invocación antes de iniciar cualquier operación en datos. | "Acceso denegado: El usuario no cuenta con los privilegios requeridos para ejecutar la actualización de indicadores de obra." |
| Proyecto con solicitud activa de orden de compra pero sin registro en la bitácora del robot RPA. | `MSG-FIJ-051` | `WARN_MISSING_RPA_LOG_ENTRY` | Control de Proyectos Fija | Marcación de alerta preventiva inicializando campos de auditoría del robot en estado pendiente. | "La obra presenta quiebre presupuestal pero aún no registra confirmación de auditoría por parte del robot de órdenes de compra." |
| Registro de proyecto con estatus de quiebre o situación operativa no tipificada en catálogos. | `MSG-FIJ-052` | `WARN_NULL_QUIEBRE_STATUS_RECOVERED` | Soporte Operacional Fija | Normalización automática asignando el valor regular por defecto para evitar registros inconsistentes. | "Se regularizó la condición de quiebre indeterminada asignando el estado normal por defecto a la obra." |
| Culminación satisfactoria e íntegra de la sincronización de todas las obras de Red Fija. | `MSG-FIJ-060` | `STATUS_SUCCESS_SYNCHRONIZATION` | Control de Proyectos Fija | Confirmación definitiva de la transacción y puesta a disposición del snapshot analítico. | "Se actualizó el reporte correctamente." |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Control de Acceso y Autorización RBAC
1. **Permiso DB 410 (`Dashboard Control de Obras`):** Garantiza que exclusivamente los perfiles acreditados con funciones de control presupuestal, supervisión de contratas y soporte de TI puedan invocar la actualización de información analítica.
2. **Auditoría de Acciones Operativas:** Toda invocación registra el identificador de usuario, marca temporal, módulo de origen y resultado de la operación en la tabla de bitácora transaccional (`log_tracking`).

### 7.2 Integridad Transaccional y Atomicidad ACID
1. **Transacciones Encapsuladas:** La sincronización de snapshot opera bajo el principio de todo o nada (atomicidad). Ante una interrupción técnica o fallo de datos en cualquiera de las 19 rutinas de actualización, se dispara de forma inmediata una reversión total de cambios (rollback transaccional integral), garantizando que la tabla analítica no contenga estados incompletos.
2. **Idempotencia Operacional:** El pipeline puede ejecutarse repetidas veces durante el día laboral sin generar duplicidades ni corrupción de históricos, reemplazando ordenadamente el estado analítico de cada obra.
3. **Consistencia Multidimensional:** Las métricas calculadas aseguran paridad total entre los datos individuales de obras fijas (`itemplan`) y los consolidados corporativos de proyectos macro (`itemplan_madre`).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación Transaccional y Sincronización de Snapshot Analítico de Situación Cloud (`HU-FIJ-275`)
* **Propósito Operativo:** Proveer un mecanismo confiable, centralizado y de alta consistencia para consolidar el estado de las obras de Red Fija, sincronizando importes de proyectos, quiebres presupuestales, órdenes de compra y fases operativas en una estructura analítica única para la toma de decisiones.
* **Criterios de Entrada:** Invocación autenticada por usuario con Permiso DB 410, verificando la operatividad de los repositorios de proyectos, órdenes de compra y bitácoras RPA.
* **Lógica de Decisión y Reglas de Negocio:**
  - Inicializar la transacción atómica en el repositorio relacional.
  - Ejecutar la secuencia íntegra de 19 macro-pasos de consolidación (Capex, Opex, quiebres RPA, disponible proyectado, situaciones de obra y proyectos madre).
  - Verificar que ninguna de las operaciones intermedias arroje condición de fallo.
  - Ejecutar la confirmación definitiva de cambios en caso de éxito global.
  - Ejecutar la reversión total y generar el mensaje de contingencia ante cualquier error detectado.
* **Resultado y Efecto de Negocio:** Snapshot analítico 100% actualizado en la tabla de reporte de Red Fija, disponible para consulta inmediata en el tablero gerencial y reportes directivos.
* 📌 *Traza Legacy de Verificación:* Invocación al método `actualizarReporteSituacionFija()` y su rutina nuclear `generarNewReporteLucho()` dentro del controlador `controllers/cf_extractor/C_extractor.php`, operando sobre el modelo `models/mf_extractor/m_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Tablero de Situación de Obras Cloud:** Alimenta en tiempo real los indicadores de avance físico, estado financiero y alertas presupuestales visualizadas por la Alta Dirección y gerencias zonales.
2. **Módulo Extractor de Información Offline:** Provee el conjunto de datos consolidado para la generación masiva de paquetes comprimidos y volcados de datos analíticos para análisis externo.
3. **Comités de Priorización y Asignación de Presupuesto:** Facilita listas depuradas de proyectos con quiebre o en certificación para acelerar gestiones ante comités financieros.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Sincronización exitosa y completa del snapshot de obras (Happy Path)
* **Dado que** un usuario con perfil de Analista de Control y Presupuesto cuenta con sesión activa y Permiso DB 410,
* **Y** los repositorios maestros de proyectos, solicitudes de compra y auditoría de robots se encuentran accesibles,
* **Cuando** el usuario solicita la actualización del reporte de situación desde la plataforma HubLean,
* **Entonces** el sistema inicia una transacción atómica y ejecuta sucesivamente los 19 pasos del pipeline de consolidación,
* **Y** confirma definitivamente los cambios en el repositorio de datos,
* **Y** retorna la respuesta con estado de éxito (`error: 0`) y el mensaje formal "Se actualizó el reporte correctamente.",
* **Y** los indicadores del tablero de situación reflejan la información consolidada de Red Fija.

#### Escenario 2: Reversión atómica por inconsistencia en la evaluación de quiebres RPA
* **Dado que** se encuentra en ejecución el pipeline de sincronización de snapshot,
* **Cuando** la rutina de evaluación de quiebres Capex detecta un fallo de consistencia o corte de conectividad con la base de datos,
* **Entonces** el sistema aborta de inmediato la secuencia de pasos subsiguientes,
* **Y** ejecuta la reversión integral de todas las operaciones realizadas previamente en la transacción,
* **Y** registra el incidente en la bitácora de auditoría,
* **Y** devuelve una respuesta controlada con código de fallo (`error: 1`) y el mensaje informativo correspondiente a la excepción técnica.

#### Escenario 3: Bloqueo de invocación ante sesión de usuario inválida o privilegios insuficientes
* **Dado que** una petición de actualización arriba al servicio sin una sesión corporativa autenticada o el usuario carece del Permiso DB 410,
* **Cuando** el orquestador backend evalúa las credenciales recibidas,
* **Entonces** rechaza la solicitud de forma inmediata sin iniciar ningún contexto transaccional en la base de datos,
* **Y** retorna el código formal de control `MSG-FIJ-001` notificando la denegación de acceso por permisos insuficientes.
