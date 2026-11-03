---
title: "Flujo de Sub-Proceso - Clasificación y Monitoreo de Situación Obras Fija"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-276"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso: Clasificación y Monitoreo de Situación Obras Fija

> **Ficha Técnica de Control:**  
> **Identificador del Sub-Flujo:** `FL-FIJ-RT-ACTUALIZAR_REPORTE_SITUACION_FIJA`  
> **Macro-Proceso:** Extractor y Consolidación de Reportes de Obras Fija (`FL-FIJ-RT-EXTRACTOR_REPORTES`)  
> **Dominio de Negocio:** Fija (`fija`)  
> **Subdominio:** Despliegue Fija (`despliegue_fija`) | **Categoría:** Reportes Analíticos  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Permiso RBAC Oficial:** Permiso ID 410 (`Dashboard_Control_de_Obras`)  
> **Línea Base Legacy:** `controllers/cf_extractor/C_extractor.php` $\rightarrow$ `actualizarReporteSituacionFija()`  
> **Repositorio de Consolidación:** `tb_reporte_itemplan_capex`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Negocio
Estandarizar y automatizar el motor analítico de clasificación y monitoreo de la situación operativa de obras de Red Fija (Planta Externa e Interna) y proyectos paquetizados. El sub-proceso evalúa el ciclo de vida de cada expediente de obra (`Itemplan`), determinando con precisión milimétrica su etapa en el embudo de despliegue (desde la cotización y pre-registro, pasando por la ejecución en campo por las Empresas Colaboradoras [EECC], la gestión y validación de expedientes de obra, hasta la tramitación de actas de aceptación y liquidación financiera en Gestión Técnica de Red [GETEC]).

### 1.2 Alcance Operativo
Aplica a todos los proyectos de despliegue y mantenimiento de Red Fija registrados en la plataforma PlanObra / HubLean, procesando las obras paquetizadas e integrando los registros de orden de compra (Capex y Opex) hacia el repositorio analítico centralizado (`tb_reporte_itemplan_capex`).

### 1.3 Matriz de Gobernanza RACI Operacional
La asignación de responsabilidades se establece estrictamente a través de perfiles organizacionales y roles del sistema traducidos formalmente, eliminando identificadores numéricos crudos:

| Actividad Operativa | Gestor de Control y Presupuesto Fija | Administrador del Sistema | Gestor de Despliegue Soporte | Empresa Colaboradora (EECC) | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| Disparo y Ejecución de Clasificación de Situación Obras | **Accountable (A)** | **Responsible (R)** | **Consulted (C)** | **Informed (I)** | **Responsible (R)** |
| Inspección de Expedientes en Ejecución y Validación N1/N2 | **Accountable (A)** | **Consulted (C)** | **Responsible (R)** | **Responsible (R)** | **Informed (I)** |
| Aprobación de Actas de Entrega y Envío a Certificación GETEC | **Accountable (A)** | **Informed (I)** | **Responsible (R)** | **Informed (I)** | **Informed (I)** |
| Auditoría de Integridad y Trazabilidad Transaccional | **Consulted (C)** | **Accountable (A)** | **Responsible (R)** | **Informed (I)** | **Responsible (R)** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y del Sistema
1. **Autenticación y Permiso RBAC Activo:** El usuario ejecutor debe poseer una sesión válida en la plataforma con el permiso formal `Dashboard Control de Obras` asignado (Permiso ID 410), correspondiente a los perfiles organizacionales autorizados: `ADMINISTRADOR`, `GESTOR VIP`, `SOPORTE`, `HUBLEAN AMBOS`, `TI_SOPORTE` y `DESPLIEGUE_SOPORTE`.
2. **Existencia de Expedientes de Obra:** Deben existir registros de expedientes de obra (`planobra`) debidamente tipificados bajo modalidad paquetizada (`paquetizado_fg` con valor 1 o 2) y asociados a subproyectos de Planta Externa o Planta Interna.
3. **Sincronización Previa de Órdenes de Compra:** Las solicitudes de orden de compra asociadas (creación, edición, anulación o certificación) deben haber completado su sincronización en el repositorio operativo.

### 2.2 Catálogo Formal de Situaciones Operativas de Obras Fijas
El motor de clasificación categoriza cada expediente de obra dentro de una escala estandarizada de 12 situaciones operativas con sus respectivos estados de expediente y prelación analítica:

| Situación Operativa Formal | Código / Etiqueta Formal | Estado del Expediente | Orden de Prelación | Descripción y Condición Operativa de Negocio |
|---|---|---|:---:|---|
| **Situación 0A** | `1. EN COTIZACION` | `EN COTIZACION` | 1 | Obras en fase preliminar de costeo y presupuesto (Subproyectos de Obra Pública con estado Pre Registro [8] o Diseño [2]). |
| **Situación 0B** | `2. COTIZADO` | `COTIZADO` | 2 | Expedientes con presupuesto cotizado formalmente aprobado pendiente de asignación de orden de compra. |
| **Situación 0C** | `3. PRE REGISTRO` | `PRE REGISTRO` | 3 | Obras de Planta Externa registradas inicialmente en bandeja de diseño o pre-diseño pendientes de emisión de solicitud OC. |
| **Situación 1** | `4. EECC: EJECUCION DE OBRA` | `EN EJECUCION` | 4 | Obras asignadas a la contrata con trabajos físicos de tendido y empalme en curso en campo (Estados En Obra [3], En Licencia [19], En Aprobación [20] o Pre Liquidado [9]). |
| **Situación 2** | `5. EECC: PENDIENTE ENTREGA EXPEDIENTE` | `SIN EXPEDIENTE` | 5 | Obras culminadas físicamente en campo (Estado Terminado [4]) donde la EECC aún no entrega la carpeta técnica y planos as-built. |
| **Situación 3** | `6. DESPLIEGUE: VALIDACION DE OBRA` | `CON EXPEDIENTE N1 / N2` | 6 | Expediente técnico presentado por la contrata en revisión y subsanación por supervisores de calidad técnica de despliegue. |
| **Situación 4** | `7. DESPLIEGUE: GESTION DE ACTA` | `EXPEDIENTE VALIDADO` | 7 | Expediente técnico aprobado con validación N2 conforme; tramitando firma de Acta de Aceptación Técnica de Obra. |
| **Situación 5** | `8. GETEC EN EDICION` | `EXPEDIENTE VALIDADO` | 8 | Expediente técnico remitido a Gestión Técnica de Red para adecuación de partidas, ajuste presupuestal o corrección de metrados. |
| **Situación 6** | `9. GETEC EN PROCESO DE PAGO` | `EXPEDIENTE VALIDADO` | 9 | Expediente con certificación económica aprobada, derivado a finanzas para emisión de compensación y liquidación a la contrata. |
| **Situación 10** | `1. EN COTIZACION (REASIGNADO)` | `EN COTIZACION` | 1 | Ajuste operativo para subproyectos de Planta Interna y proyectos especiales (PIN Diseño [Proyecto ID: 53], Obra Pública [Proyecto ID: 4]). |
| **Situación 11** | `2. COTIZADO (CONCILIADO)` | `COTIZADO` | 2 | Expedientes especiales con presupuesto conciliado bajo acuerdos marco plurianuales o convenios de compartición de infraestructura. |
| **Situación N/A** | `SIN SITUACION` | `SIN SITUACION` | 0 | Obras suspendidas, canceladas o fuera del perímetro de evaluación paquetizada. |

### 2.3 Reglas de Transición y Estados de Plan Traducidos Semánticamente
El clasificador evalúa los estados del expediente de obra utilizando la taxonomía oficial de Red Fija, descartando referencias numéricas crudas:

* **Pre Diseño [Estado ID: 1]:** Planificación inicial de ingeniería y recorrido de postes/cámaras.
* **Diseño [Estado ID: 2]:** Elaboración de planos ejecutivos, esquemas unifilares y planillas de metrados.
* **En Obra [Estado ID: 3]:** Despliegue físico en terreno a cargo de la contrata colaboradora.
* **Terminado [Estado ID: 4]:** Obra física instalada al 100% en espera de aprobación de expediente técnico.
* **Diseño Ejecutado [Estado ID: 7]:** Planos y memorias descriptivas aprobadas técnicamente.
* **Pre Registro [Estado ID: 8]:** Registro temprano del expediente previo a dimensionamiento presupuestal.
* **Pre Liquidado [Estado ID: 9]:** Conciliación física preliminar de ferretería y cable óptico.
* **Registrado [Estado ID: 12]:** Ingreso formal en el libro de proyectos de inversión Capex.
* **En Licencia [Estado ID: 19]:** Trámite de autorizaciones y permisos de vía pública ante municipios.
* **En Aprobación [Estado ID: 20]:** Aprobación técnica y ambiental de la ingeniería de detalle.
* **En Certificación [Estado ID: 22]:** Cierre técnico-administrativo y verificación contable de partidas ejecutadas.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Orquestación y Preparación de la Matriz Analítica
1. **Recepción del Evento Disparador:** El orquestador recibe la solicitud de actualización de situación de obras fijas a través del punto de acceso canónico del extractor analítico.
2. **Apertura de Transacción Central:** Se inicia el bloque transaccional asegurando aislamiento ACID sobre la tabla analítica consolidada (`tb_reporte_itemplan_capex`).
3. **Alimentación Base de Obras Capex:** Se ejecuta el volcado y sincronización masiva de costos, estados maestros y banderas de automatización para todas las obras del ejercicio operativo mediante la rutina `llenarTablaReporteCapex()`.
4. **Evaluación de Quiebres y Automatizaciones Robot:** Se auditan y refrescan los indicadores de quiebre robot para componentes Capex y Opex (`updateQuiebreRobotCapex()`, `updateQuiebreRobotOpex()`), garantizando que la trazabilidad de interfaces automatizadas con sistemas de soporte a operaciones se mantenga al día.
5. **Actualización de Indicadores de Orden de Compra:** Se determinan las banderas de tenencia de solicitud de OC activa (`tiene_oc`) tanto para Capex como para Opex, identificando el tipo de solicitud (Creación, Edición, Certificación o Anulación) y el código de la última orden de compra tramitada (`updateTieneOcCapex()`, `updateTieneOcOpex()`, `updateUltimaSolOcCapex()`, `updateUltimaSolOcOpex()`).
6. **Cálculo de Disponible y Proyectado Capex:** Se computan los saldos presupuestales disponibles y proyectados (`updateDisponibleProyectadoCapex()`) previo al ingreso al motor de clasificación de situaciones.

### 3.2 Clasificación de Situación 0: Obras en Etapa Preliminar
El subsistema ejecuta la clasificación de obras tempranas mediante las siguientes directivas de negocio:
* Para subproyectos del Proyecto Obra Pública [Proyecto ID: 4]:
  * Si el expediente se encuentra en Pre Registro [Estado ID: 8], se asigna la situación `1. EN COTIZACION`, estado `EN COTIZACION` y orden de prelación 1.
  * Si el expediente se encuentra en Diseño [Estado ID: 2], se asigna la situación `2. COTIZADO`, estado `2. COTIZADO` y orden de prelación 2.
* Para los demás proyectos de Planta Externa con modalidad paquetizada (incluyendo Fusión HL34 [Proyecto ID: 54], Categoría HL12 [Proyecto ID: 55] y Caches y Peerings [Proyecto ID: 56]):
  * Si el expediente se ubica en Pre Registro [Estado ID: 8], Pre Diseño [Estado ID: 1] o Diseño [Estado ID: 2], se asigna la situación `3. PRE REGISTRO`, estado de expediente `PRE REGISTRO` y orden de prelación 3.

### 3.3 Clasificación de Situación 1: Obras en Ejecución Física de Campo
El subsistema identifica y cataloga los expedientes en despliegue físico por parte de la contrata colaboradora:
* Aplica a obras paquetizadas con estados de plan En Obra [Estado ID: 3], En Licencia [Estado ID: 19], En Aprobación [Estado ID: 20] o Pre Liquidado [Estado ID: 9].
* Incluye obras en Diseño [Estado ID: 2] que pertenezcan a proyectos estándar de despliegue (excluyendo Obra Pública [Proyecto ID: 4], proyectos especiales [Proyectos ID: 54, 55, 56] y proyectos de infraestructura de Planta Interna).
* Se establece formalmente la situación operativa `4. EECC: EJECUCION DE OBRA`, estado del expediente `EN EJECUCION` y orden de prelación 4.

### 3.4 Clasificación de Obras Terminadas: Gestión de Expedientes de Obra
Para los expedientes que alcanzaron el estado Terminado [Estado ID: 4], el motor cruza los registros con la bandeja de validación de expedientes de obra paquetizados (validación técnica Nivel 1 y Nivel 2 en la vista operativa):
* **Sin Expediente Técnico:** Si la contrata no ha registrado expediente en el portal o se encuentra en estado nulo, observado o rechazado (estados 3 o 4), se etiqueta como `5. EECC: PENDIENTE ENTREGA EXPEDIENTE`, estado de expediente `SIN EXPEDIENTE` y orden de prelación 5.
* **Con Expediente en Revisión Técnica (N1/N2):** Si el expediente cuenta con registro inicial o aprobación N1 en proceso de verificación por supervisión de calidad (estado 0 o 1), se clasifica como `6. DESPLIEGUE: VALIDACION DE OBRA`, estado `CON EXPEDIENTE N1` o `CON EXPEDIENTE N2` y orden de prelación 6.
* **Expediente Aprobado y Gestión de Acta:** Si la validación N2 fue culminada con éxito (estado 2) o la obra se encuentra formalmente con solicitud de orden de compra en espera de acta de entrega, se asigna `7. DESPLIEGUE: GESTION DE ACTA`, estado `EXPEDIENTE VALIDADO` y orden de prelación 7.
* **Gestión en Edición Técnica:** Si la solicitud de certificación técnica se encuentra en espera de edición o corrección presupuestal en GETEC, se cataloga como `8. GETEC EN EDICION`, estado `EXPEDIENTE VALIDADO` y orden de prelación 8.

### 3.5 Clasificación de Obras en Fase de Certificación y Liquidación
Para expedientes en estado formal En Certificación [Estado ID: 22], el clasificador audita las subcarpetas del expediente en la tabla de expedientes y el estado de la solicitud de liquidación:
* Si la obra cuenta con carpetas de expediente finalizadas y sin carpetas pendientes de validación o mantiene estatus de espera de acta, se consolida como `7. DESPLIEGUE: GESTION DE ACTA` (orden de prelación 7).
* Si el expediente se encuentra en corrección o ajuste por el equipo de ingeniería GETEC, se clasifica como `8. GETEC EN EDICION` (orden de prelación 8).
* Si la solicitud de certificación cuenta con visto bueno operativo y estado de trámite conforme, se actualiza a `9. GETEC EN PROCESO DE PAGO`, estado `EXPEDIENTE VALIDADO` y orden de prelación 9.

### 3.6 Clasificación de Obras Especiales y Macro-Procesos Madre
El orquestador finaliza la cadena analítica ejecutando:
1. **Ajuste de Obras Especiales (Situaciones 10 y 11):** Sincronización de expedientes en subproyectos de Planta Interna y proyectos estratégicos como PIN Diseño [Proyecto ID: 53], garantizando asignación precisa a cotización o cotizado.
2. **Actualización de Costos Iniciales:** Sincronización de costos iniciales Capex y Opex (`updateCostoInicialCapex()`, `updateCostoInicialOpex()`, `updateCostoInicialVacio()`) y estados de firma digital.
3. **Consolidación de Obras Madre:** Inserción y clasificación análoga para macro-proyectos de inversión (`itemplan_madre`), evaluando solicitudes de certificación de orden de compra asociadas (`updateSituacionMadre()`, `updateTieneOcMadreCapex()`, `updateUltimaSolOcCapexMadre()`).
4. **Confirmación Transaccional:** Al culminar todas las fases sin inconsistencias, se consolida la transacción y se emite la confirmación de reporte actualizado.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Disparo de Motor de Clasificación de Situación Obras"] --> B["Apertura de Sesión Transaccional y Bloqueo de Consistencia"]
    B --> C["Sincronizar y Cargar Obras Capex en Repositorio Analítico"]
    
    C --> D["Clasificar Situación 0: Obras en Pre-Registro y Cotización"]
    D --> E["Clasificar Situación 1: Obras en Ejecución por EECC en Campo"]
    E --> F["Clasificar Obras Terminadas: Cruce de Expedientes N1 y N2"]
    F --> G["Clasificar Obras en Certificación: Auditoría y Trámite GETEC"]
    G --> H["Clasificar Situaciones Especiales y Macro-Proyectos Madre"]
    
    H --> I{"¿Todas las Fases Culminaron Conforme?"}
    I -- "Sí" --> J["Confirmar y Guardar Cambios en Repositorio Analítico"]
    I -- "No" --> K["Revertir Cambios Operativos y Registrar Alerta"]
    
    J --> L["Refrescar Tablero de Situación Obras Fija"]
    K --> M["Notificar Falla de Clasificación al Gestor de Control"]
    
    L --> N["🔴 Fin: Tablero de Situación Obras Actualizado Conforme"]
    M --> O["🔴 Fin: Proceso Interrumpido con Alerta"]
```

### 4.2 Diagrama de Secuencia de Negocio (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Control y Presupuesto
    participant Front as Consola de Operaciones HubLean
    participant Core as Motor de Clasificación y Orquestación
    participant Repo as Repositorio Analítico Centralizado
    participant Bitacora as Módulo de Auditoría y Trazabilidad

    Gestor->>Front: Solicita actualización de situación de obras fijas
    Front->>Core: Envia orden de reclasificación de expedientes de obra
    Core->>Core: Valida autorización operativa del usuario ejecutor
    Core->>Repo: Inicia transacción de procesamiento seguro
    
    Core->>Repo: Sincroniza expedientes activos y solicitudes de orden de compra
    Core->>Repo: Aplica reglas de clasificación para obras en cotización y diseño
    Core->>Repo: Identifica expedientes con trabajos de despliegue en campo
    Core->>Repo: Evalúa estado de entrega de carpetas técnicas por EECC
    Core->>Repo: Audita avance de actas y gestión de certificación GETEC
    Core->>Repo: Procesa macro-proyectos de inversión y proyectos especiales
    
    Core->>Repo: Confirma y sella la actualización analítica en el repositorio
    Core->>Bitacora: Registra evento de auditoría y volumen de expedientes clasificados
    Core-->>Front: Notifica culminación conforme de la reclasificación
    Front-->>Gestor: Despliega tablero gerencial con indicadores actualizados
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Variables de Control y Filtros del Proceso
* **Identificador de Expediente (`itemplan`):** Código alfanumérico unívoco de 13 dígitos del expediente de obra de Red Fija.
* **Subproyecto de Obra (`idSubProyecto`):** Vínculo estructural al catálogo de subproyectos técnicos autorizados.
* **Tipo de Planta (`idTipoPlanta`):** Clasificación de infraestructura (Planta Externa = 1, Planta Interna = 2).
* **Modalidad Paquetizada (`paquetizado_fg`):** Indicador de gestión operativa bajo modelo de paquetes de despliegue (Valores 1 o 2).
* **Estado Operativo del Plan (`idEstadoPlan`):** Estado del ciclo de vida de la obra en el libro de proyectos.
* **Fase Operativa (`idFase`):** Código de la fase o vigencia de inversión asignada a la obra.
* **Empresa Colaboradora (`idEmpresaColab`):** Contrata adjudicada responsable de la ejecución técnica en campo.

### 5.2 Estructura del Repositorio Analítico (`tb_reporte_itemplan_capex`)
Campos analíticos especializados gobernados por el motor de clasificación:

| Campo Analítico | Tipo de Dato | Propósito de Negocio y Regla de Contenido |
|---|---|---|
| `itemplan` | Alfanumérico (13) | Clave única del expediente de obra evaluado. |
| `situacion` | Texto (100) | Etiqueta de situación operativa formal asignada (ej. `4. EECC: EJECUCION DE OBRA`, `7. DESPLIEGUE: GESTION DE ACTA`). |
| `estado_expediente` | Texto (50) | Clasificación resumida del expediente (ej. `PRE REGISTRO`, `EN EJECUCION`, `SIN EXPEDIENTE`, `EXPEDIENTE VALIDADO`). |
| `orden` | Numérico Entero | Número de prelación operativa (0 al 9) para ordenamiento jerárquico en tableros y acordeones de reporte. |
| `tiene_oc` | Texto (2) | Banderín de asignación de orden de compra (`SI` / `NO`). |
| `costo_inicial_capex` | Numérico Decimal | Presupuesto Capex inicial registrado al momento de la viabilidad económica. |
| `costo_inicial_opex` | Numérico Decimal | Presupuesto Opex complementario asignado al expediente. |
| `estado_oc_certi` | Texto (50) | Estado administrativo de la solicitud de liquidación en GETEC. |
| `flg_robot_capex` | Numérico Entero | Bandera de procesamiento e interfaz automática con bots RPA para órdenes Capex. |
| `flg_robot_opex` | Numérico Entero | Bandera de procesamiento e interfaz automática con bots RPA para órdenes Opex. |

---

## 6. Matriz de Excepciones y Respuestas de Control

Las excepciones y condiciones anómalas detectadas durante la ejecución de la clasificación se gestionan mediante códigos formales SSOT del dominio Fija:

| Condición Anómala | Código Formal SSOT | Comportamiento Esperado | Mensaje de Usuario |
|---|---|---|---|
| Usuario sin permisos organizacionales requeridos | `MSG-FIJ-001` | Interrupción inmediata del proceso antes de acceder a datos operativos. | *"Acceso denegado: Su perfil no cuenta con permisos para ejecutar la clasificación de obras fijas."* |
| Inconsistencia en transacción al actualizar situaciones | `MSG-FIJ-004` | Reversión automática de la transacción para salvaguardar la consistencia analítica. | *"Error de actualización: No se pudo completar la clasificación de obras. Transacción cancelada."* |
| Expediente sin estado de plan definido o estado anómalo | `MSG-FIJ-010` | Clasificación residual en categoría no tipificada sin interrumpir los demás registros. | *"Advertencia: Se detectaron expedientes con estado operativo indefinido. Catalogados como Sin Situación."* |
| Discrepancia en cruce de expedientes N1/N2 con contrata | `MSG-FIJ-012` | Mantenimiento de la condición de entrega pendiente hasta su regularización documental. | *"Atención: El expediente técnico no registra validación completa N2. Permanece en revisión de despliegue."* |
| Conflicto de bloqueo por proceso de actualización concurrente | `MSG-FIJ-015` | Espera de liberación de concurrencia y registro de bitácora de control operativo. | *"Operación concurrente: El proceso de consolidación se encuentra en ejecución por otro operador. Intente en unos minutos."* |

---

## 7. Políticas de Seguridad, Auditoría y Transaccionalidad

### 7.1 Seguridad y Control de Acceso RBAC
* **Validación de Credenciales y Perfil:** El acceso a la orquestación está estrictamente protegido por el Permiso ID 410 (`Dashboard Control de Obras`). Solo los roles organizacionales `ADMINISTRADOR`, `GESTOR VIP`, `SOPORTE`, `HUBLEAN AMBOS`, `TI_SOPORTE` y `DESPLIEGUE_SOPORTE` pueden invocar la rutina de clasificación.
* **Segregación de Funciones:** Las empresas colaboradoras (EECC) y auditores externos cuentan únicamente con visibilidad de consulta sobre los resultados consolidados, sin facultades para disparar la rutina de recálculo masivo.

### 7.2 Transaccionalidad y Consistencia de Datos
* **Aislamiento Transaccional Obligatorio:** Toda la secuencia de clasificación (actualización de cotización, ejecución, terminados, certificación y macro-proyectos) opera bajo un único perímetro transaccional. Si cualquiera de las etapas de recálculo emite error, el motor ejecuta una reversión total garantizando que los tableros analíticos nunca presenten datos incongruentes o a medio clasificar.
* **Trazabilidad y Bitácora Operativa:** Cada ciclo de ejecución exitoso o fallido registra en la bitácora de trazabilidad (`log_tracking` / `log_extractor`) la fecha y hora del evento, código de usuario ejecutor, total de registros procesados y tiempo total de procesamiento.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Motor Analítico de Clasificación y Monitoreo de Situación Obras Fija (Historia Jira: `HU-FIJ-276`)

* **Propósito Operativo:** Brindar a los gestores de control de obras, jefes de despliegue y directores de operaciones de Red Fija una herramienta automatizada y confiable que clasifique y jerarquice los expedientes de obra según su avance físico y documental, permitiendo la identificación temprana de cuellos de botella en la entrega de expedientes técnicos por parte de las contratas y acelerando la certificación y pago en GETEC.
* **Criterios de Entrada:**
  * Usuario autenticado con rol organizacional autorizado (Permiso RBAC 410).
  * Repositorio operativo con registros vigentes de obras paquetizadas de Red Fija y macro-proyectos asociados.
* **Lógica de Decisión y Reglas de Negocio:**
  * Aplicación estricta de la regla `RN-FIJ-001` para validación de estado operativo del expediente.
  * Aplicación de la regla `RN-FIJ-004` para trazabilidad de banderas de automatización y solicitudes de orden de compra asociadas.
  * Evaluación en cascada de situaciones operativas: Situación 0 (Cotización/Pre-Registro), Situación 1 (Ejecución EECC), Situación Terminados (Validación Expedientes N1/N2), Situación Certificación (Gestión Acta/GETEC) y Situaciones Especiales (Planta Interna y Obras Madre).
* **Resultado y Efecto de Negocio:**
  * Repositorio consolidado `tb_reporte_itemplan_capex` actualizado con etiquetas estandarizadas de situación, estado de expediente y orden de prelación.
  * Tableros ejecutivos y gerenciales de Red Fija sincronizados en tiempo real para la toma de decisiones estratégicas.
* *Traza Legacy de Verificación:* Invocación formal controlada a `C_extractor.php::actualizarReporteSituacionFija()` y orquestación de modelos en `m_extractor.php` (`updateSituacion0`, `updateSituacion1`, `updateSituacionTerminado`, `updateSituacionEnCertificacion`, `updateSituacion10_11`, `updateSituacionMadre`).

##### Escenarios de Comportamiento BDD / Gherkin

```gherkin
Característica: Clasificación y Monitoreo de Situación Obras Fija
  Como Gestor de Control y Presupuesto de Red Fija
  Quiero ejecutar la clasificación analítica de expedientes de obra
  Para visualizar con precisión el avance físico, validación de expedientes y estado de certificación de la cartera de proyectos

  Escenario: Clasificación exitosa de obras en etapa de ejecución por contrata colaboradora
    Dado que el Gestor de Control cuenta con el permiso RBAC 410 "Dashboard Control de Obras"
    Y existen expedientes de Red Fija paquetizados en estado "En Obra" con orden de compra aprobada
    Cuando el usuario dispara la actualización del reporte de situación de obras fijas
    Entonces el sistema clasifica dichos expedientes bajo la situación operativa "4. EECC: EJECUCION DE OBRA"
    Y asigna el estado de expediente "EN EJECUCION" con orden de prelación 4 en el repositorio analítico
    Y confirma la culminación exitosa del proceso con el mensaje "Se actualizó el reporte correctamente."

  Escenario: Clasificación de obra física terminada pendiente de entrega de expediente técnico por la EECC
    Dado que existe una obra paquetizada en estado "Terminado"
    Y la contrata colaboradora no ha ingresado expediente técnico de validación en la plataforma
    Cuando el motor de clasificación procesa los expedientes concluidos físicamente
    Entonces el sistema categoriza el expediente como "5. EECC: PENDIENTE ENTREGA EXPEDIENTE"
    Y actualiza el estado de expediente a "SIN EXPEDIENTE" con orden de prelación 5
    Y refleja la alerta visual en el tablero de control de despliegue

  Escenario: Bloqueo de ejecución por falta de autorización RBAC
    Dado que un usuario sin el permiso RBAC 410 intenta ejecutar la clasificación de obras fijas
    Cuando el sistema intercepta la petición operativa
    Entonces se bloquea el procesamiento de datos de forma preventiva
    Y se emite la excepción formal "MSG-FIJ-001" denegando el acceso
    Y no se altera ningún registro en el repositorio analítico de obras Capex
```
