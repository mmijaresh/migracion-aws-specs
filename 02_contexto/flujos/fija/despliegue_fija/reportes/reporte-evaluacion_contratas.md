---
flow_id: "FL-FIJ-RT-REPORTE_EVALUACION_CONTRATAS"
name: "Reporte Evaluacion Contratas"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/reporteevaluacioncontratas"
controller: "controllers/cf_reportes_v/C_reporte_cotizaciones.php"
view: "vf_reportes_v/v_reporte_cotizaciones.php"
model: "mf_reportes_v/m_reporte_cotizaciones.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# Reporte Evaluacion Contratas

> **Identificador del Flujo:** `FL-FIJ-RT-REPORTE_EVALUACION_CONTRATAS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reportes_v/C_reporte_cotizaciones.php`  
> **Permiso ID:** `100` | **Ruta:** `/reporteevaluacioncontratas`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Reporte Evaluacion Contratas** (`/reporteevaluacioncontratas`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_reportes_v/C_reporte_cotizaciones.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/reporteevaluacioncontratas` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/reporteevaluacioncontratas)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_reportes_v/C_reporte_cotizaciones.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_reportes_v/v_reporte_cotizaciones.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Evaluacion Contratas (/reporteevaluacioncontratas)"] --> act_init["Configurar Parámetros de Selección (Rango de Fechas, EECC, Zonal)"]
    
    act_init --> act_query["Ejecutar Consulta de Extracción de Datos en Repositorio"]
    act_query --> act_render["Desplegar Vista Previa Tabulada de Resultados"]
    
    act_render --> gw_eval{"❓ ¿Acción Operativa sobre Reporte?"}
    
    gw_eval -- "Exportar Archivo Estructurado" --> act_export["Generar Volcado Consolidado (CSV / Excel)"]
    act_export --> end_export["🔴 Archivo de Reporte Generado y Descargado"]
    
    gw_eval -- "Consultar Detalle en Pantalla" --> act_det["Visualizar Resumen Estadístico y Filas de Detalle"]
    act_det --> end_det["🔴 Consulta de Reporte Finalizada"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /reporteevaluacioncontratas e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---


---

## 3.3 Estructura de Campos y Columnas de Exportación (CSV / Excel)

| N° | Encabezado Reporte | Campo Backend / Clave SQL | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :--- | :---: | :--- |
| 1 | ITEMPLAN | `itemplan` | Texto (13 car.) | Código único identificador de la obra. |
| 2 | PROYECTO | `proyectoDesc` | Texto | Nombre del macro-proyecto asociado. |
| 3 | SUBPROYECTO | `subProyectoDesc` | Texto | Subproyecto específico de despliegue. |
| 4 | EECC | `empresaColabDesc` | Texto | Empresa colaboradora contratista. |
| 5 | ESTADO | `estadoPlanDesc` | Texto | Estado operativo o administrativo actual. |
| 6 | IMPORTE | `costo_total` | Decimal | Valorización total o importe de partida. |
| 7 | FECHA | `fecha_registro` | Fecha | Fecha oficial de registro del movimiento. |


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_reportes_v/C_reporte_cotizaciones.php` y modelo `M_reporte_solicitud.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/reporteevaluacioncontratas)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Evaluacion Contratas (/reporteevaluacioncontratas)"] --> act_init["Invocación C_reporte_cotizaciones.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_reporte_cotizaciones.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Dominio:** Fija  
> **Módulo:** Reportes  
> **Ruta URL:** `http://po.localhost/obra2.0/repoCoti`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_reportes_v/C_reporte_cotizaciones.php`  
> - Vista: `obra2.0/application/views/vf_reportes_v/v_reporte_cotizaciones.php`  
> - Modelo: `obra2.0/application/models/mf_reportes_v/m_reporte_cotizaciones.php`  
> **Permisos DB:** Permiso Padre `239` / Permiso Hijo `325` / Módulo `2`

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Evaluacion Contratas (/reporteevaluacioncontratas)"] --> act_init["Invocación C_reporte_cotizaciones.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_reporte_cotizaciones.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9.9.1 Descripcion General del Proceso

El **Reporte de Evaluación de Contratas** mide la efectividad operativa y el cumplimiento de Niveles de Servicio (SLA) de las Empresas Colaboradoras (EECC). El reporte analiza el desempeño en tres etapas críticas del ciclo de vida del proyecto: Cotización, Diseño y Expediente Técnico, evaluando los volúmenes procesados En Plazo vs. Fuera de Plazo y calculando el porcentaje de efectividad de cada contrata.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Evaluacion Contratas (/reporteevaluacioncontratas)"] --> act_init["Invocación C_reporte_cotizaciones.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_reporte_cotizaciones.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Reporte Evaluacion de Contratas"] --> B["Seleccionar Filtros: EECC, Anio y Mes"]
    B --> C["Ejecutar Consulta de Eficiencia Operativa"]
    C --> D["Desplegar Matriz de Evaluacion por Proyecto y EECC"]

    D --> E["Visualizar Bloque Cotizacion: En Plazo, Fuera Plazo, Total y % Efectividad"]
    E --> F["Visualizar Bloque Diseno: En Plazo, Fuera Plazo, Total y % Efectividad"]
    F --> G["Visualizar Bloque Expediente: En Plazo, Fuera Plazo, Total y % Efectividad"]
    G --> Z["🔴 Fin del Proceso: Evaluacion Consolidada"]
```

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Reporte Evaluacion Contratas (/reporteevaluacioncontratas)"] --> act_init["Invocación C_reporte_cotizaciones.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_reporte_cotizaciones.php"]
    
    act_render --> gw_eval{"❓ ¿Acción de Usuario?"}
    
    gw_eval -- "Exportar a CSV / Excel" --> act_export["Invocación de Método de Descarga de Archivo"]
    act_export --> end_export["🔴 Exportación Finalizada Exitosamente"]
    
    gw_eval -- "Consultar en Pantalla" --> act_det["Desplegar Datos en Grilla"]
    act_det --> end_det["🔴 Visualización Completada"]
```

## 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Filtros de Búsqueda
- **Empresa Colaboradora (EECC):** Selector por contrata o consolidado general.
- **Año:** Año de evaluación.
- **Mes:** Mes calendario de ejecución.

### 3.2. Estructura de la Matriz de Evaluación (13 Columnas en 3 Bloques)
1. **Proyectos:** Tipología de proyecto evaluado (Sisegos, Red, Crecimiento Vertical).
2. **Cotización - En Plazo:** Cantidad de cotizaciones atendidas dentro del SLA.
3. **Cotización - Fuera Plazo:** Cotizaciones atendidas con retraso.
4. **Cotización - Total:** Total de cotizaciones procesadas.
5. **Cotización - % Efectividad:** Porcentaje de cumplimiento de SLA en cotización.
6. **Diseño - En Plazo:** Diseños concluidos dentro del SLA.
7. **Diseño - Fuera Plazo:** Diseños fuera de plazo.
8. **Diseño - Total:** Total de diseños procesados.
9. **Diseño - % Efectividad:** Porcentaje de efectividad en diseño.
10. **Expediente - En Plazo:** Expedientes presentados a tiempo.
11. **Expediente - Fuera Plazo:** Expedientes con demora.
12. **Expediente - Total:** Total de expedientes entregados.
13. **Expediente - % Efectividad:** Porcentaje global de efectividad de expedientes.