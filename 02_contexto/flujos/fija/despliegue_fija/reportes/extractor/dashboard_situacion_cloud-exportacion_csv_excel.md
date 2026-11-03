---
title: "Flujo de Sub-Proceso - Exportación y Descarga Masiva Dashboard Situación Cloud"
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
    - "HU-FIJ-272"
  business_rules:
    - "RN-FIJ-001"
    - "RN-FIJ-004"
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
---

# Flujo de Sub-Proceso - Exportación y Descarga Masiva Dashboard Situación Cloud (`/actualizarReporteSituacionFija`)

> **Identificador del Flujo:** `FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL`  
> **Flujo Padre (Macro):** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Dominio de Negocio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Vista Asociada:** `views/vf_extractor/v_extractor.php`  
> **Modelo Asociado:** `models/mf_extractor/m_extractor.php`  
> **Permiso DB:** `Dashboard Control de Obras` [Permiso DB: 410]  
> **Ruta Principal:** `/actualizarReporteSituacionFija`  
> **Épica Madre:** `HL-133` | **Historia Hija:** `HU-FIJ-272`  
> **Reglas de Negocio Asociadas:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado:** `IN_REVIEW`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El sub-proceso de exportación y descarga masiva del Dashboard de Situación Cloud gestiona la sincronización analítica de los estados de obra y la distribución de volcados masivos (*offline dumps*) para proyectos de infraestructura de telecomunicaciones. Su propósito es consolidar en lotes de alto rendimiento la totalidad de inversiones presupuestarias (inversiones de capital - Capex y gastos operativos - Opex), quiebres de materiales, órdenes de compra y estados de liquidación en las tablas intermedias de reporte, proveyendo enlaces de descarga firmados y protegidos para el análisis de gestión directiva y operativa.

El mecanismo opera bajo dos vertientes coordinadas:
1. **Refresco y Consolidación de Instantánea Analítica:** Ejecución transaccional atómica que actualiza los indicadores de situación de proyectos en las tablas analíticas intermedias (`tb_reporte_itemplan_capex`), sincronizando montos iniciales, solicitudes de compra, quiebres robotizados y estados de avance de obra tanto para proyectos individuales como para proyectos integradores (Itemplan Madre).
2. **Distribución Segura de Volcados Masivos Offline:** Resolución de objetos de volcado masivo en repositorios de almacenamiento distribuido en la nube (Huawei Cloud OBS), generando accesos temporales autenticados (*Signed URLs*) para los consolidados de Situaciones de Red Fija y Despliegue Móvil, auditando la vigencia temporal de los paquetes procesados.

### 1.2 Matriz RACI
La gobernanza del sub-proceso se estructura mediante perfiles formales del catálogo de accesos de Red Fija:

| Actividad Operativa / Fase | Planificación Estratégica Controlador | Despliegue Soporte | TI Soporte Operativo | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Actualización del Reporte de Situación** | **A / R** | R | I | **S** |
| **2. Consolidación Atómica de Instantáneas Capex / Opex** | I | I | I | **A / R** |
| **3. Resolución de Enlaces Firmados de Almacenamiento Nube** | I | I | I | **A / R** |
| **4. Descarga y Auditoría de Volcados Masivos Offline** | **A / R** | **A / R** | R | **S** |

*Convención RACI: **R** = Responsable de ejecución, **A** = Aprobador final (Accountable), **S** = Soporte técnico / ejecutor de sistema, **I** = Informado.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Seguridad
1. **Autenticación Válida:** El usuario debe contar con una sesión activa en la plataforma HubLean con identificador corporativo vigente.
2. **Autorización RBAC Específica:** El usuario debe tener asignado el privilegio funcional `Dashboard Control de Obras` [Permiso DB: 410], verificado por el servicio de control de accesos.
3. **Disponibilidad de Repositorios:** La base de datos transaccional de Plan Obra y las tablas intermedias analíticas deben encontrarse operativas y con espacio suficiente para operaciones en lote.
4. **Conectividad con Almacenamiento en la Nube:** Las credenciales y llaves de acceso para la generación de enlaces firmados en Huawei Cloud OBS deben estar activas y sincronizadas.

### 2.2 Catálogo de Perfiles Autorizados
Conforme al Catálogo Maestro de Perfiles de Red Fija, los roles habilitados para este proceso son:

| Perfil de Negocio | Tipo | Estado | Alcance Operativo |
|---|:---:|:---:|---|
| **Planificación Estratégica Controlador** | Nuevo | Activo | Supervisión integral de indicadores presupuestarios, seguimiento de desviaciones y descarga de matrices analíticas. |
| **Despliegue Soporte** | Nuevo | Activo | Verificación de estados de obra, auditoría de expedientes y conciliación operativa de proyectos en ejecución. |
| **TI Soporte Operativo** | Nuevo | Activo | Monitoreo de procesos en lote, auditoría técnica de sincronizaciones y soporte de contingencias de carga. |

### 2.3 Catálogo Maestro de Situaciones de Obra y Estados de Expediente
La categorización de los expedientes dentro de la matriz consolidada de situación se clasifica en las siguientes etapas operativas:

| Orden | Situación Operativa | Estado del Expediente | Descripción de Negocio |
|:---:|:---|:---|:---|
| 01 | **1. En Cotización** | En Cotización | Obras en levantamiento de facilidades técnicas y valorización económica preliminar. |
| 02 | **2. Cotizado** | Cotizado | Presupuesto técnico definido y formalizado a la espera de confirmación y asignación de fondos. |
| 03 | **3. Pre Registro** | Pre Registro | Obra registrada en plataforma pendiente de emisión de orden de compra inicial. |
| 04 | **4. EECC: Ejecución de Obra** | En Ejecución | Obras con asignación formal y replanteo de campo ejecutándose por la empresa colaboradora. |
| 05 | **5. EECC: Pendiente Entrega Expediente** | Sin Expediente | Obra física culminada pendiente de recopilación y entrega de la documentación de liquidación. |
| 06 | **6. Despliegue: Validación de Obra** | Con Expediente Nivel 1 / Nivel 2 | Expediente digital en revisión y control de calidad por los validadores de infraestructura. |
| 07 | **7. Despliegue: Gestión de Acta** | Expediente Validado | Conformidad técnica otorgada en espera de firma digital del acta de recepción de obra. |
| 08 | **8. GETEC En Edición** | Expediente Validado | Solicitud de certificación en trámite de validación y edición por la Gerencia Técnica. |
| 09 | **9. GETEC En Proceso de Pago** | Expediente Validado | Certificación formalmente emitida y remitida a la pasarela financiera para programación de pago. |
| 10 | **10. Certificado** | Certificado | Obra cerrada contable y administrativamente con liquidación económica concluida. |

### 2.4 Catálogo de Segmentación Presupuestal
Las inversiones consolidadas se dividen según su naturaleza contable:
- **Capex (Inversión de Capital):** Proyectos de despliegue de nueva infraestructura de red fija (Planta Externa, Planta Interna y Obras de Ampliación) amortizables como activos fijos.
- **Opex (Gasto Operativo):** Actividades de mantenimiento preventivo, correctivo y adecuaciones de red financiadas con cargo al gasto corriente.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Refresco Transaccional de la Instantánea Analítica
Esta operativa se ejecuta cuando el operador solicita la actualización general de los saldos e indicadores de situación de las obras en la base de datos de control.

1. **Paso 1: Solicitud de Sincronización:**  
   El usuario con privilegios autorizados presiona la opción de actualización del reporte de situación desde la consola de extracción y reportes.

2. **Paso 2: Inicio de Transacción Atómica:**  
   El sistema orquestador apertura una transacción de base de datos para garantizar la integridad referencial y atomicidad de la operación en lote.

3. **Paso 3: Vaciado y Poblado Base de Capex:**  
   Se ejecuta la inserción masiva en la tabla intermedia de reporte analítico recopilando las obras activas, excluyendo proyectos no paquetizados o cancelados, determinando tipo de presupuesto, contrato marco y datos del sitio técnico.

4. **Paso 4: Actualización de Quiebres Robotizados:**  
   Se cruzan las transacciones de validación de materiales para identificar incidencias y bloqueos en solicitudes de compra Capex y Opex atendidas por interfaces automáticas.

5. **Paso 5: Conciliación de Órdenes de Compra y Saldos Iniciales:**  
   El motor identifica si la obra cuenta con orden de compra activa, evalúa el costo unitario de mano de obra inicial y actualiza el disponible presupuestario proyectado.

6. **Paso 6: Clasificación Multinivel de Situaciones:**  
   Se aplican las reglas secuenciales de negocio para clasificar cada expediente en su situación correspondiente: cotización, ejecución de empresa colaboradora, entrega de expediente, validaciones de despliegue o gestión de actas en Gerencia Técnica.

7. **Paso 7: Integración de Proyectos Concentradores (Itemplan Madre):**  
   Se insertan y sincronizan los proyectos matrices correspondientes a obras de gran envergadura y convenios institucionales, mapeando su situación técnica y financiera en la misma estructura analítica.

8. **Paso 8: Confirmación y Cierre Transaccional:**  
   Habiendo concluido todas las rutinas sin errores, el sistema confirma la transacción en base de datos y emite notificación de éxito al usuario (`MSG-FIJ-001`). Si ocurre alguna interrupción o error de datos, revierte todos los cambios de forma automática (`MSG-FIJ-002`).

### 3.2 Modalidad de Resolución y Descarga de Volcados Masivos Offline
Esta operativa permite la obtención de los archivos consolidados generados previamente por tareas programadas en la nube.

1. **Paso 1: Consulta de Registro de Carga:**  
   Al cargar la consola de extracción, el sistema consulta el último registro de carga masiva en el historial de operaciones offline para identificar la versión más reciente del consolidado de Red Fija y Despliegue Móvil.

2. **Paso 2: Validación de Privilegios de Descarga:**  
   El sistema verifica que el usuario cuente con el privilegio `Dashboard Control de Obras` [Permiso DB: 410]. Si carece de dicho privilegio, los enlaces de descarga permanecen ocultos.

3. **Paso 3: Extracción de Metadatos y Ubicación en la Nube:**  
   El orquestador extrae el descriptor de archivo registrado en formato estructurado, obteniendo la ruta relativa de almacenamiento en el repositorio distribuido.

4. **Paso 4: Generación de Enlace Seguro Firmado:**  
   El servicio de integración con la nube genera un enlace autenticado temporal (*Signed URL*) con vigencia acotada, protegiendo el acceso a los datos corporativos.

5. **Paso 5: Entrega del Enlace y Descarga:**  
   La interfaz despliega el control de descarga mostrando la fecha exacta de corte del volcado masivo. Al hacer clic sobre el enlace, el navegador descarga el archivo empaquetado de forma directa y sin sobrecargar los servidores web transaccionales.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph Sub_Autenticacion [" Autenticación y Control de Acceso "]
        A(["Inicio: Solicitud de Gestión del Dashboard"]) --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Cuenta con Privilegio Dashboard Control de Obras?"}
        C -- "No" --> D["Restringir Acceso a Módulo y Descargas"]
        D --> E(["Fin: Operación Denegada"])
    end

    subgraph Sub_Modalidad [" Selección de Modalidad de Operación "]
        C -- "Sí" --> F["Presentar Consola de Extracción y Monitoreo"]
        F --> G{"¿Tipo de Operación Requerida?"}
    end

    subgraph Sub_Sincronizacion [" Modalidad 1: Sincronización Analítica de Situaciones "]
        G -- "Refrescar Instantánea Analítica" --> H["Aperturar Transacción Atómica en Base de Datos"]
        H --> I["Poblar Registros Base de Inversiones Capex y Opex"]
        I --> J["Actualizar Estados de Quiebre de Materiales y OC"]
        J --> K["Determinar Situación de Obras por Hitos de Avance"]
        K --> L["Consolidar Registros de Proyectos Concentradores Madre"]
        L --> M{"¿Operaciones Ejecutadas con Éxito?"}
        M -- "Sí" --> N["Confirmar Transacción Definitiva en Repositorio"]
        N --> O["Notificar Actualización Exitosa al Operador"]
        M -- "No" --> P["Revertir Cambios y Registrar Excepción Operativa"]
        P --> Q["Notificar Error de Sincronización al Operador"]
    end

    subgraph Sub_Descarga [" Modalidad 2: Descarga de Volcados Masivos Offline "]
        G -- "Descargar Consolidado Offline" --> R["Consultar Último Registro de Generación en Repositorio"]
        R --> S{"¿Existe Archivo Consolidado Válido?"}
        S -- "Sí" --> T["Resolver Ruta de Almacenamiento en Nube Distribuida"]
        T --> U["Generar Enlace Seguro Autenticado con Vigencia Acotada"]
        U --> V["Presentar Enlace de Descarga con Fecha de Corte"]
        V --> W["Iniciar Transferencia Directa del Paquete de Datos"]
        S -- "No" --> X["Notificar Indisponibilidad Temporal de Archivo"]
    end

    O --> Y(["Fin: Proceso Concluido"])
    Q --> Y
    W --> Y
    X --> Y
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Operador de Planificación Estratégica
    participant Consola as Consola Web HubLean
    participant Orquestador as Servicio Orquestador Extractor
    participant Repositorio as Base de Datos Transaccional
    participant NubeStorage as Repositorio de Almacenamiento en Nube

    Gestor->>Consola: Solicita Actualización de Reporte de Situación
    Consola->>Orquestador: Transmite Petición de Sincronización
    Orquestador->>Orquestador: Valida Permiso Dashboard Control de Obras

    critical Transacción Atómica de Consolidación
        Orquestador->>Repositorio: Inicia Transacción Atómica de Datos
        Orquestador->>Repositorio: Pobla Tabla Analítica con Obras Capex / Opex
        Orquestador->>Repositorio: Actualiza Quiebres Robotizados y Órdenes de Compra
        Orquestador->>Repositorio: Ejecuta Clasificación Secuencial de Situaciones
        Orquestador->>Repositorio: Inserta y Sincroniza Proyectos Madre
        Repositorio-->>Orquestador: Confirma Consolidación sin Incidencias
        Orquestador->>Repositorio: Confirma Transacción en Repositorio
    option Falla en Transacción
        Repositorio-->>Orquestador: Retorna Falla o Inconsistencia
        Orquestador->>Repositorio: Ejecuta Reversión Total de Transacción
    end

    alt Sincronización Conforme
        Orquestador-->>Consola: Retorna Resultado Exitoso (MSG-FIJ-001)
        Consola-->>Gestor: Despliega Mensaje de Actualización Exitosa
    else Error Operativo
        Orquestador-->>Consola: Retorna Notificación de Falla (MSG-FIJ-002)
        Consola-->>Gestor: Despliega Mensaje de Error en Sincronización
    end

    opt Descarga de Volcado Offline
        Gestor->>Consola: Solicita Enlace de Descarga Masiva Offline
        Consola->>Orquestador: Solicita Enlace para Situaciones Fija / Despliegue
        Orquestador->>Repositorio: Consulta Último Registro de Carga Offline
        Repositorio-->>Orquestador: Retorna Descriptor y Ruta en Repositorio Nube
        Orquestador->>NubeStorage: Solicita Generación de Enlace Seguro Temporal
        NubeStorage-->>Orquestador: Retorna URL Firmada con Vigencia Acotada
        Orquestador-->>Consola: Entrega Enlace Seguro con Fecha de Corte
        Consola-->>Gestor: Habilita Botón de Descarga Directa
        Gestor->>NubeStorage: Descarga Directa de Archivo Comprimido
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Consulta y Controles de Interfaz
La consola de extracción y reportes dispone de los siguientes controles interactivos:

| Control de Interfaz | Tipo de Componente | Origen de Datos | Regla de Validación y Comportamiento |
|---|---|---|---|
| **Botón Actualizar Reporte de Situación** | Botón de Acción | Disparador de servicio interno | Requiere confirmación previa del operador. Bloquea la pantalla durante la sincronización y muestra indicador visual de avance. |
| **Enlace Descarga Situaciones Fija** | Enlace / Botón de Descarga | Registro de carga offline tipo Red Fija | Visible únicamente si el operador cuenta con `Dashboard Control de Obras` [Permiso DB: 410]. Muestra la fecha y hora de corte del volcado masivo. |
| **Enlace Descarga Situaciones Móvil** | Enlace / Botón de Descarga | Registro de carga offline tipo Despliegue Móvil | Visible únicamente con privilegios autorizados. Resuelve dinámicamente el enlace firmado para proyectos móviles. |
| **Indicador de Fecha de Corte** | Etiqueta Informativa | Registro de fecha de última ejecución offline | Formato de presentación `DD/MM/YYYY HH:mm:ss`. Alerta al usuario si la información tiene más de 24 horas sin refrescar. |

### 5.2 Estructura del Conjunto de Datos Consolidado
El conjunto de datos generado y persistido en la tabla intermedia de consolidación analítica (`tb_reporte_itemplan_capex`) y distribuido en los volcados masivos contiene los siguientes campos clave:

| Nombre del Campo de Negocio | Tipo de Dato | Clasificación Funcional | Descripción y Regla de Negocio |
|---|---|---|---|
| **Código de Obra (Itemplan)** | Alfanumérico (13) | Identificador Principal | Código único identificador del plan de obra en la red. |
| **Fase Operativa** | Texto | Segmentación | Año o ciclo de inversión presupuestal del proyecto. |
| **Tipo de Presupuesto** | Texto | Financiero | Clasificación presupuestal: `CAPEX` o `OPEX`. |
| **Estado del Plan** | Texto | Gestión de Obra | Estado oficial de la obra en el ciclo de vida de despliegue. |
| **Proyecto / Subproyecto** | Texto | Catálogo | Nombre del programa de inversión y subproyecto de red asignado. |
| **Contrato Marco** | Texto | Legal / Contratación | Identificador del convenio marco vigente con la contratista. |
| **Empresa Colaboradora** | Texto | Operativo | Razón social de la contratista responsable de los trabajos de campo. |
| **Sitio Técnico (MDF / Nodo)** | Texto | Infraestructura | Identificador y tipo de la central o estación de telecomunicaciones asociada. |
| **Indicador de Obra** | Texto | Trazabilidad | Descripción corta o identificador de meta asignado al proyecto. |
| **Condición de Paquetizado** | Texto | Modalidad | Indicador si la obra se gestiona bajo el modelo paquetizado (`SI` / `NO`). |
| **Orden de Compra Activa** | Alfanumérico | Financiero | Número formal de la orden de compra emitida en el sistema corporativo. |
| **Moneda** | Texto | Financiero | Moneda de contratación y pago asignada (`PEN` / `USD`). |
| **Importe Inicial Mano de Obra** | Decimal | Financiero | Monto presupuestado al momento del registro formal de la obra. |
| **Importe Certificado / SAP** | Decimal | Financiero | Monto oficial liquidado y reconocido contablemente en el sistema financiero. |
| **Número de Certificación** | Alfanumérico | Liquidación | Código formal de certificación de servicios emitido. |
| **Fecha de Certificación** | Fecha / Hora | Liquidación | Fecha y hora en la que se otorgó la conformidad financiera final. |
| **Situación de la Obra** | Texto | Control de Avance | Etapa operativa actual conforme al catálogo de situaciones (1 a 10). |
| **Estado del Expediente** | Texto | Control Documentario | Estado documental del expediente técnico de liquidación. |
| **Motivo y Detalle de Quiebre** | Texto | Gestión de Incidencias | Causa y observación registrada ante bloqueos de materiales o validación técnica. |
| **Gerencia Responsable** | Texto | Gobernanza | Unidad organizativa responsable de la asignación de fondos. |
| **Territorio Geográfico** | Texto | Geográfico | Región operativa donde se ejecuta la infraestructura. |
| **Gestor Asignado** | Texto | Auditoría | Nombre del analista de obra responsable del seguimiento. |
| **Fecha de Pre-Liquidación** | Fecha / Hora | Control de Avance | Fecha en que la empresa colaboradora declaró la culminación física. |
| **Fecha de Validación** | Fecha / Hora | Calidad | Fecha de aprobación técnica por los validadores de infraestructura. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Culminación Exitosa de la Sincronización** | `MSG-FIJ-001` | Todas las etapas de consolidación atómica concluyeron sin incidencias | Planificación Estratégica | Confirma transacción, actualiza fecha de corte y refresca la consola | *"Se actualizó el reporte correctamente."* |
| **Falla en Ejecución de Transacción en Base de Datos** | `MSG-FIJ-002` | Interrupción de conectividad, bloqueo de tablas o error de integridad relacional | TI Soporte Operativo | Ejecuta reversión automática, registra bitácora técnica y notifica falla | *"Error al procesar la actualización del reporte de situación. Operación revertida."* |
| **Falta de Privilegios de Acceso al Módulo** | `MSG-FIJ-003` | Usuario sin privilegio Dashboard Control de Obras | Seguridad y Accesos | Deniega la ejecución del servicio y no despliega controles analíticos | *"Acceso denegado: El usuario no cuenta con privilegios para gestionar el reporte de situación."* |
| **Indisponibilidad de Repositorio de Nube** | `MSG-FIJ-004` | Error de autenticación o tiempo de espera agotado al invocar servicio de firmas en nube | TI Soporte Operativo | Oculta temporalmente enlace de descarga y genera alerta técnica | *"El servicio de almacenamiento distribuido no se encuentra disponible temporalmente. Intente más tarde."* |
| **Registro de Volcado Masivo Inexistente** | `MSG-FIJ-005` | No existen registros de carga offline generados en el historial | Despliegue Fija | Muestra indicador visual de descarga no disponible | *"No se encontraron archivos de volcado masivo disponibles para la fecha seleccionada."* |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Control de Segregación de Funciones y Perfiles Autorizados):**  
  Toda operación de refresco masivo de saldos e indicadores analíticos, así como el acceso a los enlaces de descarga de matrices de situación, está restringida a perfiles autorizados que posean el privilegio formal `Dashboard Control de Obras` [Permiso DB: 410], garantizando la confidencialidad y consistencia de los datos directivos.

* **RN-FIJ-004 (Transaccionalidad Atómica y Consistencia de Instantáneas):**  
  El proceso de actualización de la instantánea analítica de obras debe ejecutarse bajo una transacción atómica completa. En caso de suscitarse cualquier interrupción o error de cálculo en cualquiera de sus sub-etapas (poblado Capex/Opex, quiebres robotizados, determinación de situación o consolidación de Itemplan Madre), se debe ejecutar de forma obligatoria e inmediata la reversión total de la transacción, impidiendo la visualización de datos fragmentados o desincronizados.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Actualización Transaccional y Descarga de Situación Cloud (`HU-FIJ-272`)
* **Propósito Operativo:** Proporcionar al área de Planificación Estratégica y Control de Gestión una consola centralizada para actualizar transaccionalmente los indicadores consolidados de avance presupuestal y de obra (Capex y Opex), permitiendo descargar volcados masivos mediante enlaces seguros temporales para análisis fuera de línea.
* **Criterios de Entrada:**
  - Identificador de usuario autenticado con privilegio `Dashboard Control de Obras` [Permiso DB: 410].
  - Solicitud de actualización explícita desde la consola o consulta de enlaces de volcado masivo.
  - Disponibilidad de los registros de volcado masivo en el repositorio de cargas offline.
* **Lógica de Decisión:**
  - Si el usuario solicita el refresco de datos, se ejecuta la secuencia atómica en base de datos; si todas las rutinas completan con éxito, se emite confirmación formal; de lo contrario, se aborta la operación y se restablece el estado previo.
  - Si el usuario solicita la descarga del volcado offline, se verifica la existencia del registro en el historial de cargas; si existe, se genera el enlace seguro autenticado temporal en el repositorio en la nube; si no existe o las credenciales no responden, se notifica la indisponibilidad temporal.
* **Resultado y Efecto:**
  - Tabla analítica de reporte consolidada y actualizada con las últimas transacciones de obra.
  - Enlaces de descarga firmados y vigentes disponibles en la interfaz para Red Fija y Despliegue Móvil.
  - Trazabilidad y auditoría completa de la operación en el registro del sistema.
* 📌 *Traza Legacy de Verificación:* Invocación al método `actualizarReporteSituacionFija` del controlador `C_extractor.php` (que orquesta `generarNewReporteLucho`), y método `makeHTLMTExtractor` para la resolución de enlaces de descarga en `v_extractor.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos consolidados en este sub-proceso son consumidos directamente por:
1. **Comités Directivos de Inversión:** Para la evaluación periódica de la curva de gasto Capex y Opex, detectando desviaciones tempranas en proyectos críticos.
2. **Tableros BI Corporativos (PowerBI / Metabase):** Alimentación de modelos analíticos ejecutivos que extraen la instantánea consolidada de situaciones para tableros de control gerencial.
3. **Control de Gestión de Contratistas:** Monitoreo del volumen de expedientes retenidos en etapas de entrega de documentación o validación técnica para la aplicación de penalidades o reprogramación de recursos.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Actualización Exitosa de la Instantánea de Situación (Happy Path)
* **Dado que** un operador con el perfil `Planificación Estratégica Controlador` ha iniciado sesión en HubLean y cuenta con el privilegio `Dashboard Control de Obras` [Permiso DB: 410],
* **Cuando** presiona la opción de actualizar reporte de situación desde la consola de extracción,
* **Entonces** el sistema orquesta la transacción atómica de consolidación de obras Capex, Opex e Itemplan Madre, confirma las modificaciones en la base de datos analítica y presenta en pantalla el mensaje de confirmación *"Se actualizó el reporte correctamente."* con la nueva fecha y hora de corte registrada.

#### Escenario 2: Reversión Automática ante Falla de Integridad (Excepción Transaccional)
* **Dado que** un operador autorizado inicia el proceso de actualización del reporte de situación,
* **Cuando** ocurre una interrupción de red o fallo de integridad referencial durante la actualización de quiebres robotizados o clasificación de situaciones,
* **Entonces** el sistema aborta de inmediato la secuencia, ejecuta la reversión total de la transacción en la base de datos analítica, no modifica ningún registro existente y notifica al usuario *"Error al procesar la actualización del reporte de situación. Operación revertida."*.

#### Escenario 3: Generación y Descarga Segura de Volcado Offline
* **Dado que** existe un archivo consolidado generado en el historial de cargas offline para Red Fija y el operador cuenta con los privilegios requeridos,
* **Cuando** el usuario visualiza la sección de volcados masivos en la consola de extracción,
* **Entonces** el sistema resuelve la ubicación del objeto en el repositorio de la nube, genera un enlace seguro firmado con vigencia temporal y muestra el control de descarga con la fecha exacta de generación del archivo para su descarga directa.
