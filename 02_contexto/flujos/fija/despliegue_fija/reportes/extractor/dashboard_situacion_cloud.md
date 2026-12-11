---
title: "Flujo Maestro - Panel de Situación y Monitoreo Cloud de Obras"
domain: fija
subdomain: despliegue_fija
category: reportes
version: "1.0.0"
status: "IN_REVIEW"
author: "CoE Arquitectura & Desarrollo"
date: "2026-10-29"
jira_metadata:
  parent_epic: "HL-133"
  child_stories: ["HU-FIJ-278"]
  business_rules: ["RN-FIJ-001", "RN-FIJ-004"]
legacy_trace:
  route: "/actualizarReporteSituacionFija"
  controller: "controllers/cf_extractor/C_extractor.php"
  view: "vf_extractor/v_extractor.php"
  model: "models/mf_extractor/m_extractor.php"
child_flows:
  - "dashboard_situacion_cloud-situacion_obras_fija.md"
  - "dashboard_situacion_cloud-situacion_obras_movil.md"
  - "dashboard_situacion_cloud-obras_con_quiebre_fija.md"
  - "dashboard_situacion_cloud-obras_con_quiebre_movil.md"
  - "dashboard_situacion_cloud-exportacion_csv_excel.md"
  - "dashboard_situacion_cloud-sincronizacion_snapshot.md"
---

# Flujo Maestro - Panel de Situación y Monitoreo Cloud de Obras (`/actualizarReporteSituacionFija`)

> **Ficha Técnica de Control:**  
> **Identificador del Flujo Maestro:** `FL-FIJ-RT-OFFLINE_DUMP_DASHBOARD_SITUACION_CLOUD`  
> **Macro-Proceso:** Extractor y Consolidación de Reportes Analíticos de Obras (`FL-FIJ-RT-EXTRACTOR_REPORTES`)  
> **Dominio de Negocio:** Red Fija (`fija`) | **Subdominio:** Despliegue Fija (`despliegue_fija`)  
> **Categoría:** Reportes e Indicadores Estratégicos  
> **Ruta Canónica:** `/actualizarReporteSituacionFija`  
> **Permiso RBAC Oficial:** Permiso 410 (`Dashboard Control de Obras`)  
> **Controlador Backend:** `controllers/cf_extractor/C_extractor.php`  
> **Vista Asociada:** `views/vf_extractor/v_extractor.php`  
> **Modelo de Persistencia:** `models/mf_extractor/m_extractor.php`  
> **Épica Madre Jira:** `HL-133` (Mantenimiento y Control de Obras)  
> **Historia Hija Jira:** `HU-FIJ-278` (Orquestación del Panel de Situación y Monitoreo Cloud de Obras)  
> **Reglas de Negocio:** `RN-FIJ-001`, `RN-FIJ-004`  
> **Estado Operacional:** `IN_REVIEW` (En Revisión y Homologación SSOT)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Negocio
Gobernar, orquestar y consolidar de forma integral el ecosistema analítico del **Panel de Situación y Monitoreo Cloud de Obras** para los dominios de Red Fija y Despliegue Móvil Co-Ubicado. Este flujo orquestador centraliza el ciclo de vida de los snapshots analíticos ejecutivos, sincroniza la detección de quiebres de materiales Capex y Opex, articula la clasificación del estado de obras paquetizadas en campo, y disponibiliza la información unificada para la toma de decisiones gerenciales y la extracción de datos offline.

### 1.2 Alcance Operativo
Aplica a la totalidad de las obras de despliegue, ampliación de cobertura, mantenimiento de planta externa y planta interna, y compartición de infraestructura gestionadas en PlanObra y HubLean. El flujo orquestador coordina la sincronización atómica entre el modelo transaccional y el repositorio consolidado analítico (`tb_reporte_itemplan_capex`), sirviendo como columna vertebral para los 6 subflujos nucleares especializados:
1. `dashboard_situacion_cloud-situacion_obras_fija.md`: Clasificación analítica de expedientes fijos en 12 situaciones operativas.
2. `dashboard_situacion_cloud-situacion_obras_movil.md`: Monitoreo y control de expedientes de red móvil y obras co-ubicadas.
3. `dashboard_situacion_cloud-obras_con_quiebre_fija.md`: Identificación preventiva y alertas de desabastecimiento de materiales Capex en red fija.
4. `dashboard_situacion_cloud-obras_con_quiebre_movil.md`: Monitoreo de quiebres de suministro Opex en obras móviles.
5. `dashboard_situacion_cloud-exportacion_csv_excel.md`: Generación de matrices tabulares consolidadas y descarga de datos.
6. `dashboard_situacion_cloud-sincronizacion_snapshot.md`: Ejecución transaccional del cálculo y refresco global del snapshot analítico.

### 1.3 Matriz de Gobernanza RACI Operacional
La asignación de responsabilidades se establece estrictamente mediante roles organizacionales y perfiles funcionales estandarizados en el catálogo de seguridad:

| Actividad Operativa / Fase de Gestión | Gestor de Control y Presupuesto Fija | Administrador del Sistema | Gestor de Despliegue Soporte | Empresa Colaboradora (EECC) | Sistema Orquestador HubLean |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Disparo y Monitoreo de Sincronización Global de Snapshot** | **Accountable (A)** | **Responsible (R)** | **Consulted (C)** | **Informed (I)** | **Responsible (R)** |
| **2. Evaluación de Quiebres de Suministro y Gestión de Alertas** | **Accountable (A)** | **Consulted (C)** | **Responsible (R)** | **Responsible (R)** | **Informed (I)** |
| **3. Conciliación y Validación de Situación Operativa por Zonal** | **Accountable (A)** | **Informed (I)** | **Responsible (R)** | **Informed (I)** | **Informed (I)** |
| **4. Extracción de Métricas Consolidadas y Auditoría de Cierre** | **Accountable (A)** | **Responsible (R)** | **Responsible (R)** | **Informed (I)** | **Responsible (R)** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y del Sistema
1. **Autenticación y Permiso RBAC Activo:** El usuario operador debe contar con una sesión activa en la plataforma y poseer asignado el Permiso 410 (`Dashboard Control de Obras`). Los perfiles organizacionales autorizados corresponden a: `ADMINISTRADOR`, `GESTOR VIP`, `SOPORTE`, `HUBLEAN AMBOS`, `TI_SOPORTE` y `DESPLIEGUE_SOPORTE`.
2. **Consistencia en Repositorios Operativos:** Deben existir expedientes de obra registrados en el maestro de obras (`planobra`), con códigos de obra formalmente validados conforme a la regla `RN-FIJ-001` (formato canónico de 13 caracteres alfanuméricos).
3. **Disponibilidad de Solicitudes de Orden de Compra:** Los módulos transaccionales de órdenes de compra (creación, edición y certificación) deben haber procesado sus registros pendientes para asegurar cifras financieras reconciliadas.
4. **Catálogo Maestro de Estaciones Técnicas:** La plataforma debe verificar que las obras paquetizadas pertenezcan al perímetro formal de estaciones técnicas operativas de Planta Externa e Interna.

### 2.2 Catálogo Maestro de Estaciones Técnicas Homologadas
El ecosistema analítico de control de obras clasifica las partidas y avances conforme a las 28 estaciones técnicas homologadas del dominio Red Fija:

| Código de Estación | Nombre Oficial de Estación Técnica | Tipo de Planta | Alcance Operativo en Despliegue |
|:---:|---|---|---|
| `EST-01` | DISEÑO | Planta Externa / Interna | Elaboración de planos técnicos, ingeniería de detalle y presupuesto base. |
| `EST-02` | TENDIDO | Planta Externa | Despliegue físico de cable de fibra óptica aérea, subterránea o canalizada. |
| `EST-03` | EMPALME | Planta Externa | Fusión de fibras ópticas, conectorización y sangrado en cajas de distribución. |
| `EST-04` | FERRETERIA | Planta Externa | Instalación de herrajes, brazos de soporte, postes y elementos de sujeción. |
| `EST-05` | POSTES | Planta Externa | Plantado, aplomado y cimentación de postes de concreto o madera. |
| `EST-06` | CANALIZACION | Planta Externa | Obra civil para apertura de zanjas, colocación de ductos y cámaras de paso. |
| `EST-07` | CAMARAS | Planta Externa | Construcción, adecuación y mantenimiento de cámaras subterráneas de empalme. |
| `EST-08` | NODO | Planta Interna | Instalación de equipos activos de transmisión en cabecera o central técnica. |
| `EST-09` | CENTRAL | Planta Interna | Trabajos de conmutación, bastidores y repartidores dentro de centrales fijas. |
| `EST-10` | ENERGIA | Planta Interna / Externa | Conexión a red eléctrica comercial, grupos electrógenos, bancos de baterías y rectificadores. |
| `EST-11` | TORRE | Infraestructura / Móvil | Montaje, nivelación y pintado de estructuras autosoportadas o ventadas. |
| `EST-12` | MANTENIMIENTO | Operaciones y Planta | Trabajos preventivos y correctivos sobre la infraestructura física de red. |
| `EST-13` | TERMINALES | Planta Externa | Instalación de cajas terminales ópticas (CTO) y cajas de dispersión. |
| `EST-14` | DISTRIBUCION | Planta Externa | Despliegue de red secundaria hacia puntos finales de distribución masiva. |
| `EST-15` | ALIMENTACION | Planta Externa | Tendido y empalme de cables troncales primarios desde la central al nodo óptico. |
| `EST-16` | TROBA | Planta Externa | Adecuación e interconexión de trobas de distribución en proyectos coaxiales o híbridos. |
| `EST-17` | FO EMERGENCIAS | Planta Externa | Cuadrillas de atención prioritaria para cortes de fibra y eventos de fuerza mayor. |
| `EST-18` | FO CLIENTES | Planta Externa | Conexión de última milla para clientes corporativos de alta demanda. |
| `EST-19` | LICENCIAS | Gestión Municipal | Tramitación y seguimiento de permisos ante municipalidades y entidades ambientales. |
| `EST-20` | CERTIFICACION | Calidad y Liquidación | Validación técnica en campo, reflectometría (OTDR) y aprobación de as-built. |
| `EST-21` | LIQUIDACION | Finanzas y Control | Conciliación económica de partidas de mano de obra y consumo de materiales. |
| `EST-22` | SUPERVISION | Control de Calidad | Auditoría de campo sobre buenas prácticas constructivas de contratistas. |
| `EST-23` | DESMONTAJE | Infraestructura | Retiro ordenado de infraestructura obsoleta, cableado en desuso o equipos dados de baja. |
| `EST-24` | ADECUACION | Obras Civiles | Reforzamiento estructural de infraestructuras existentes para nueva compartición. |
| `EST-25` | SEGURIDAD | Gestión Operativa | Implementación de medidas de señalización, protección civil y control perimétrico. |
| `EST-26` | GESTION AMBIENTAL | Sostenibilidad | Levantamiento de instrumentos ambientales y manejo seguro de residuos de obra. |
| `EST-27` | PRUEBAS DE ENLACE | Aseguramiento de Red | Ensayos de potencia óptica, pérdidas por inserción y continuidad de extremo a extremo. |
| `EST-28` | RECEPCION FINAL | Entrega Operativa | Suscripción de actas de aceptación definitiva y pase a producción comercial. |

### 2.3 Catálogo Macro de Situaciones de Obra y Estados de Expediente
El motor orquestador agrupa la situación operativa de las obras en las siguientes etapas clave del ciclo de vida:

| Situación Operativa Formal | Código Formal | Estado del Expediente en Gestión | Significado Operacional en el Panel Cloud |
|---|---|---|---|
| **En Cotización Preliminar** | `SIT-001` | `EN COTIZACION` | Expedientes en fase preliminar de dimensionamiento presupuestal y costeo base. |
| **Cotizado Aprobado** | `SIT-002` | `COTIZADO` | Presupuesto aprobado a la espera de emisión de orden de compra inicial. |
| **Pre Registro de Obra** | `SIT-003` | `PRE REGISTRO` | Obra ingresada al sistema en espera de liberación de ingeniería de diseño. |
| **En Ejecución de Obra** | `SIT-004` | `EN EJECUCION` | Contrata ejecutando trabajos físicos en campo bajo contrato marco vigente. |
| **Terminado Pendiente Expediente** | `SIT-005` | `SIN EXPEDIENTE` | Trabajos civiles culminados; la contrata debe compilar planos as-built y memorias. |
| **Validación Técnica N1 / N2** | `SIT-006` | `CON EXPEDIENTE N1 / N2` | Supervisión técnica revisando y auditando la documentación técnica entregada. |
| **Gestión de Acta de Aceptación** | `SIT-007` | `EXPEDIENTE VALIDADO` | Expediente con aprobación técnica tramitando firmas de recepción oficial. |
| **Edición Presupuestal GETEC** | `SIT-008` | `EXPEDIENTE VALIDADO` | Ajuste final de metrados y partidas en Gestión Técnica de Red antes del pago. |
| **En Proceso de Pago GETEC** | `SIT-009` | `EXPEDIENTE VALIDADO` | Certificación financiera aprobada para desembolso a la empresa colaboradora. |
| **Cotización Reasignada Especial** | `SIT-010` | `EN COTIZACION` | Expedientes de subproyectos especiales con dimensionamiento presupuestal reasignado. |
| **Cotización Conciliada Convenio** | `SIT-011` | `COTIZADO` | Obras bajo acuerdos marco especiales con tarifas y baremos pre-conciliados. |
| **Fuera de Perímetro Analítico** | `SIT-000` | `SIN SITUACION` | Obras paralizadas definitivamente, canceladas o no paquetizadas. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad de Orquestación Automática y Ejecución de Snapshot
La operativa de actualización y consolidación del panel de situación cloud se ejecuta mediante un ciclo orquestado de sincronización de cuatro fases:

1. **Fase 1 (Disparo del Ciclo y Verificación de Privilegios):**
   - El operador con Permiso 410 accede a la consola de control y ejecuta la acción de sincronización de métricas.
   - El sistema valida la integridad de la sesión del usuario y los privilegios RBAC antes de iniciar cualquier transacción analítica.
2. **Fase 2 (Poblado Transaccional y Sincronización de Costos):**
   - El orquestador inicia la transacción atómica de base de datos.
   - Se puebla el repositorio analítico centralizado (`tb_reporte_itemplan_capex`) con los expedientes de obra paquetizados activos.
   - Se actualizan los costos iniciales de mano de obra y materiales clasificados por fuente presupuestal (Capex y Opex).
3. **Fase 3 (Sincronización de Quiebres y Órdenes de Compra):**
   - Se identifican y marcan las obras con quiebre de stock de materiales, actualizando las marcas de quiebre Capex y Opex.
   - Se consultan y sincronizan las órdenes de compra emitidas, vinculando el estado de la última solicitud formal y los saldos disponibles proyectados.
4. **Fase 4 (Clasificación de Situaciones y Consolidación de Obra Madre):**
   - Se ejecuta el barrido de reglas de prelación para catalogar cada obra en su respectiva situación operativa (Situación 0, Situación 1, Terminado, En Certificación y situaciones especiales).
   - Se incorporan y relacionan los registros de expedientes de Obra Madre, actualizando sus saldos consolidados y estados de firma digital.
   - Al concluir sin incidencias, el sistema confirma la transacción de forma definitiva, emite la confirmación de éxito y refresca las métricas operativas.

### 3.2 Modalidad de Navegación Analítica y Filtrado Multidimensional
Una vez actualizado el snapshot o consumiendo la última fotografía vigente, los analistas exploran la información a través de los subflujos especializados:
1. **Navegación en Situación de Obras Fija:** Exploración de la cartera fija agrupada por zonales geográficas, empresas colaboradoras, gerencias de línea y situaciones operativas.
2. **Navegación en Situación de Obras Móvil:** Monitoreo de despliegues celulares y ampliaciones co-ubicadas con control de fechas de corte y compromisos contractuales.
3. **Monitoreo de Quiebres Operativos:** Identificación inmediata de obras en riesgo de paralización por indisponibilidad de materiales críticos en los almacenes centrales.
4. **Extracción Consolidada:** Generación de archivos tabulares con la totalidad de métricas para análisis estadístico y auditorías de finanzas.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Gerencial)

```mermaid
flowchart TD
    subgraph Fase_Inicio [" Autenticación y Verificación de Privilegios "]
        A["Acceso al Panel de Situación y Monitoreo Cloud"] --> B["Verificar Autenticación y Privilegios del Operador"]
        B --> C{"¿Privilegios Conformes?"}
        C -- "No" --> D["Bloquear Acceso y Notificar Privilegio Insuficiente"]
        C -- "Sí" --> E["Cargar Consola Operativa del Panel Maestro"]
    end

    subgraph Fase_Orquestacion [" Ciclo Orquestador de Sincronización de Snapshot "]
        E --> F["Solicitar Actualización Global de Snapshot Analítico"]
        F --> G["Iniciar Transacción Atómica de Consolidación"]
        G --> H["Poblar Expedientes Paquetizados en Repositorio Analítico"]
        H --> I["Actualizar Detección de Quiebres Capex y Opex"]
        I --> J["Sincronizar Solicitudes de Orden de Compra y Saldos"]
        J --> K["Clasificar Situaciones Operativas de Obras Fijas y Móviles"]
        K --> L["Consolidar Registros y Estados de Obra Madre"]
        L --> M{"¿Consolidación Sin Incidentes?"}
        M -- "Fallo Detectado" --> N["Revertir Transacción y Registrar Registro de Auditoría de Error"]
        M -- "Éxito" --> O["Confirmar Transacción Definitiva en Repositorio"]
    end

    subgraph Fase_Consumo [" Distribución Hacia Subflujos Especializados "]
        O --> P["Disponibilizar Snapshot Analítico a Subflujos Nucleares"]
        P --> Q1["Subflujo Situación Obras Fija"]
        P --> Q2["Subflujo Situación Obras Móvil"]
        P --> Q3["Subflujo Monitoreo Quiebres Fija"]
        P --> Q4["Subflujo Monitoreo Quiebres Móvil"]
        P --> Q5["Subflujo Exportación Tabular y Descarga"]
    end

    subgraph Fase_Cierre [" Cierre Operativo de Gestión "]
        Q1 --> R["Consola Actualizada y Conforme para Toma de Decisiones"]
        Q2 --> R
        Q3 --> R
        Q4 --> R
        Q5 --> R
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Control y Presupuesto
    participant Consola as Consola Web del Panel Cloud
    participant Orquestador as Servicio Orquestador de Extracción
    participant Modelo as Motor Analítico de Consolidación
    participant Repositorio as Repositorio Central de Datos

    Operador->>Consola: Solicita sincronización y consolidación de métricas de situación cloud
    Consola->>Orquestador: Transmite petición de actualización de reporte de situación
    Orquestador->>Orquestador: Valida sesión activa y asignación de Permiso 410

    alt Permisos No Válidos
        Orquestador-->>Consola: Notifica denegación de privilegios para operación analítica
        Consola-->>Operador: Despliega mensaje de advertencia y bloquea acción
    else Permisos Conformes
        Orquestador->>Modelo: Ejecuta ciclo maestro de actualización de reporte analítico
        Modelo->>Repositorio: Inicia transacción atómica de base de datos
        Modelo->>Repositorio: Puebla expedientes de obras paquetizadas en repositorio analítico
        Modelo->>Repositorio: Actualiza marcas de quiebre robot para componentes Capex y Opex
        Modelo->>Repositorio: Sincroniza vínculos de órdenes de compra y saldos proyectados
        Modelo->>Repositorio: Ejecuta categorización de situaciones operativas de obras
        Modelo->>Repositorio: Consolida relaciones de obras madre y estados de firma
        
        alt Incidencia en Proceso de Datos
            Modelo->>Repositorio: Revierte transacción atómica de forma completa
            Modelo-->>Orquestador: Retorna excepción con detalle técnico
            Orquestador-->>Consola: Notifica contingencia en compilación de reporte
            Consola-->>Operador: Informa mensaje de error para reintento
        else Consolidación Exitosa
            Modelo->>Repositorio: Confirma transacción atómica de forma definitiva
            Modelo-->>Orquestador: Retorna confirmación de actualización conforme
            Orquestador-->>Consola: Transmite confirmación de reporte actualizado correctamente
            Consola-->>Operador: Despliega panel actualizado con indicadores consolidados
        end
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Parámetros de Invocación y Variables de Control del Orquestador
| Insumo / Parámetro de Entrada | Tipo de Dato | Origen / Ámbito | Regla de Validación y Comportamiento |
|---|---|---|---|
| Identificador de Sesión de Usuario | Alfanumérico | Contexto de Seguridad | Validación obligatoria de sesión activa con Permiso 410 asignado. |
| Perfil Organizacional del Operador | Texto Formal | Catálogo RBAC | Debe corresponder a los perfiles de gestión autorizados en el sistema. |
| Identificador de Permiso RBAC | Numérico | Matriz de Privilegios | Permiso formal 410 (`Dashboard Control de Obras`). |
| Bandera de Tipo de Presupuesto | Texto | Filtro de Selección | Determina el alcance analítico entre partidas Capex, Opex o ambos. |
| Selección de Gerencia Operativa | Lista Alfanumérica | Filtro de Búsqueda | Permite acotar el procesamiento analítico por gerencias responsables. |
| Selección de Empresa Colaboradora | Lista Alfanumérica | Filtro de Búsqueda | Filtro selectivo para auditoría de contratistas específicas. |
| Rango de Fechas de Registro | Fecha (YYYY-MM-DD) | Filtro Temporal | Ventana cronológica de corte para el cómputo de métricas históricas. |

### 5.2 Catálogo de Componentes de Interfaz del Panel Maestro
| Componente de Interfaz | Tipo de Control UI | Etiqueta en Pantalla | Uso y Función Operativa |
|---|---|---|---|
| Botón de Actualización de Reporte | Botón de Acción Principal | `btnActualizarReporte` | Dispara el proceso de actualización del snapshot en base de datos. |
| Selector de Tipo de Presupuesto | Desplegable de Selección | `cmbTipoPresupuesto` | Selecciona la segmentación presupuestal a monitorear en la consola. |
| Selector de Gerencia Responsable | Desplegable Múltiple | `cmbGerencia` | Filtra el panel por gerencias operativas de despliegue. |
| Selector de Contratista EECC | Desplegable Múltiple | `cmbEECC` | Restringe el análisis a las empresas colaboradoras seleccionadas. |
| Contenedor de Métricas Ejecutivas | Grilla Resumen Dinámica | `contMetricasResumen` | Despliega los totales de expedientes por situación y estado financiero. |
| Botón de Exportación Tabular | Botón de Descarga | `btnExportarConsolidado` | Invoca el generador de reportes consolidados para análisis local. |
| Indicador de Progreso de Sincronización | Modal de Carga | `modalProgresoSnapshot` | Muestra estado visual mientras se ejecuta la transacción atómica de actualización. |

### 5.3 Mapeo de Subflujos Nucleares Orquestados
| Identificador de Subflujo | Documento de Especificación | Alcance Operativo Específico | Historia Hija |
|---|---|---|:---:|
| `FL-FIJ-RT-ACTUALIZAR_REPORTE_SITUACION_FIJA` | `dashboard_situacion_cloud-situacion_obras_fija.md` | Clasificación y monitoreo de expedientes de Planta Externa e Interna en 12 situaciones. | `HU-FIJ-276` |
| `FL-FIJ-RT-DASHBOARD_SITUACION_OBRAS_MOVIL` | `dashboard_situacion_cloud-situacion_obras_movil.md` | Control de expedientes y fechas contractuales de red móvil y obras co-ubicadas. | `HU-FIJ-277` |
| `FL-FIJ-SUB-OBRAS_CON_QUIEBRE` | `dashboard_situacion_cloud-obras_con_quiebre_fija.md` | Detección preventiva de quiebres de material Capex en red fija. | `HU-FIJ-273` |
| `FL-FIJ-SUB-OBRAS_CON_QUIEBRE_MOVIL` | `dashboard_situacion_cloud-obras_con_quiebre_movil.md` | Detección de quiebres de suministro Opex en proyectos móviles. | `HU-FIJ-274` |
| `FL-FIJ-RT-DASHBOARD_EXPORTACION_CSV_EXCEL` | `dashboard_situacion_cloud-exportacion_csv_excel.md` | Extracción de datos masivos y generación de archivos tabulares. | `HU-FIJ-272` |
| `FL-FIJ-SUB-SINCRONIZACION_SNAPSHOT` | `dashboard_situacion_cloud-sincronizacion_snapshot.md` | Lógica transaccional de refresco del repositorio `tb_reporte_itemplan_capex`. | `HU-FIJ-275` |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sesión caducada del operador | `MSG-FIJ-001` | `AUTH_SESSION_EXPIRED` | Seguridad y Accesos | Redirecciona a la consola de inicio de sesión y bloquea la operación. | "Su sesión de trabajo ha culminado o no dispone de autorización. Ingrese nuevamente al portal institucional." |
| Privilegio RBAC insuficiente para actualización de métricas | `MSG-FIJ-002` | `RBAC_PERMISSION_DENIED` | Seguridad y Accesos | Bloquea la invocación y registra evento en la bitácora de seguridad. | "Su perfil organizativo no posee autorización para sincronizar el panel de control de obras." |
| Falla o inconsistencia en la transacción atómica de consolidación | `MSG-FIJ-003` | `SNAPSHOT_TRANSACTION_FAILED` | Control y Presupuesto Fija | Ejecuta reversión completa de la transacción y conserva el snapshot previo. | "No se pudo actualizar el reporte de situación de obras. Intente nuevamente en unos instantes." |
| Ausencia de registros de expedientes para los criterios seleccionados | `MSG-FIJ-004` | `NO_RECORDS_FOUND` | Control y Presupuesto Fija | Mantiene la consola activa y muestra advertencia informativa sin error. | "No se encontraron obras registradas que coincidan con los filtros seleccionados." |
| Tiempo de respuesta excedido por alta concurrencia | `MSG-FIJ-005` | `DATABASE_TIMEOUT_EXCEPTION` | Soporte y Operaciones TI | Notifica estado transitorio de saturación y previene bloqueos en cascada. | "El servicio de consolidación analítica se encuentra ocupado. Por favor, reintente en unos minutos." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-FIJ-001 (Estructura Canónica de Identificadores de Obra):** Todo expediente de obra evaluado por el panel analítico debe presentar un código alfanumérico uniforme de 13 caracteres que identifique de forma unívoca el año de registro, código de zonal y correlativo del proyecto.
* **RN-FIJ-004 (Control de Acceso Basado en Roles y Permiso 410):** El acceso a la consola analítica, la visualización de métricas de avance de obras y la ejecución de la sincronización de snapshots exige la asignación explícita del Permiso 410 (`Dashboard Control de Obras`).
* **RN-GLO-001 (Autenticación Obligatoria y Trazabilidad de Sesión):** Ninguna interacción con el servicio analítico puede ejecutarse de forma anónima; cada acción debe registrarse con la marca de tiempo y el usuario operador responsable.
* **RN-GLO-002 (Integridad Transaccional Atómica):** Todo proceso de actualización de snapshot debe regirse bajo atomicidad estricta: si alguna de las rutinas de sincronización de quiebres, costos o situaciones detecta una anomalía, la totalidad de los cambios sobre el repositorio analítico debe revertirse para evitar estados intermedios inconsistentes.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación del Panel de Situación y Monitoreo Cloud de Obras (`HU-FIJ-278`)
* **Propósito Operativo:** Proporcionar al área de Control y Presupuesto de Red Fija y a las gerencias de despliegue una consola unificada y un motor centralizado que orqueste la sincronización de snapshots, coordine los 6 subflujos analíticos de situación de obras y garantice la disponibilidad de información ejecutiva consolidada para el seguimiento del despliegue de infraestructura.
* **Criterios de Entrada:** Invocación por usuario autenticado con Permiso 410, selección de parámetros de filtro presupuestal y solicitud formal de consulta o refresco de datos.
* **Lógica de Decisión y Reglas de Negocio:**
  - Validar credenciales de sesión activa y perfiles RBAC autorizados (`RN-GLO-001`, `RN-FIJ-004`).
  - Coordinar la ejecución secuencial de rutinas de llenado de costos iniciales, quiebres robot Capex/Opex, solicitudes de órdenes de compra, y categorización de situaciones bajo atomicidad estricta (`RN-GLO-002`).
  - Distribuir las métricas procesadas hacia los subflujos correspondientes de red fija, red móvil, quiebres y exportación masiva.
* **Resultado y Efecto de Negocio:** Repositorio analítico centralizado (`tb_reporte_itemplan_capex`) debidamente actualizado y disponible en consola con confirmación de éxito y cifras reconciliadas para la toma de decisiones.
* 📌 *Traza Legacy de Verificación:* Invocación orquestadora a la rutina central de actualización en `C_extractor.php` asociada a la ruta `/actualizarReporteSituacionFija`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los datos orquestados y consolidados por este flujo maestro alimentan directamente los siguientes procesos posteriores:
- **Gestión Financiera y Cierre Contable:** Reportes de órdenes de compra y partidas de mano de obra utilizados para la conciliación de cierres mensuales y pagos a empresas colaboradoras.
- **Logística y Abastecimiento de Materiales:** La detección consolidada de obras con quiebre activa las alertas de reabastecimiento en la cadena de suministros y almacenes zonales.
- **Auditoría y Fiscalización de Proyectos:** Proporciona trazabilidad completa del ciclo de vida del expediente para auditorías técnicas y cumplimiento contractual ante entidades reguladoras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Sincronización Exitosa del Panel Analítico Cloud (Happy Path)
- **Dado que** un Gestor de Control y Presupuesto cuenta con una sesión válida y el Permiso 410 asignado en la plataforma,
- **Cuando** solicita la actualización del reporte de situación desde la consola de control,
- **Entonces** el sistema inicia una transacción atómica, sincroniza los expedientes paquetizados, actualiza los costos y marcas de quiebre Capex y Opex, cataloga las situaciones operativas, confirma la transacción de forma definitiva y despliega el mensaje de confirmación "Se actualizó el reporte correctamente." refrescando los indicadores en pantalla.

#### Escenario 2: Bloqueo de Operación por Privilegio RBAC Insuficiente
- **Dado que** un usuario ingresa a la plataforma con un perfil organizativo que carece de la asignación del Permiso 410,
- **Cuando** intenta acceder a la consola o disparar la sincronización del panel de situación de obras,
- **Entonces** el sistema intercepta la petición, bloquea la ejecución de las rutinas de análisis, registra el evento en la bitácora de auditoría y presenta el mensaje formal `MSG-FIJ-002`: "Su perfil organizativo no posee autorización para sincronizar el panel de control de obras."

#### Escenario 3: Reversión Automática ante Contingencia en Base de Datos
- **Dado que** el operador autorizado inicia el proceso de actualización del snapshot en un momento de interrupción de conectividad con el repositorio de datos,
- **Cuando** alguna de las rutinas intermedias de consolidación de costos o clasificación de situaciones genera una excepción,
- **Entonces** el sistema detecta la contingencia, ejecuta la reversión completa de la transacción atómica preservando el snapshot previo intacto, y notifica al usuario mediante el mensaje formal `MSG-FIJ-003`: "No se pudo actualizar el reporte de situación de obras. Intente nuevamente en unos instantes."
