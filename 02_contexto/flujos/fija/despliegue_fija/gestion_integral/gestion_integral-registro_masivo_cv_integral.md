---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REGISTRO_MASIVO_CV_INTEGRAL"
name: "Gestion Integral Registro Masivo Cv Integral"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralregistromasivocvintegral"
controller: "controllers/cf_itemfault/C_registro.php"
view: "vf_itemfault/v_registro.php"
model: "mf_itemfault/M_registro.php"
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
# Gestion Integral Registro Masivo Cv Integral

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REGISTRO_MASIVO_CV_INTEGRAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralregistromasivocvintegral`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestion Integral Registro Masivo Cv Integral** (`/gestionintegralregistromasivocvintegral`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralregistromasivocvintegral` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralregistromasivocvintegral)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemfault/C_registro.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemfault/v_registro.php) |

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
    A["🟢 Inicio: Acceso a Registro Masivo Itemplan CV Integral"] --> B["Descargar Plantilla Excel Modelo de Carga"]
    B --> C["Cargar Archivo Excel (.xls / .xlsx) en el Componente Dropzone"]
    C --> D["Hacer Clic en Procesar / Cargar Archivo"]
    D --> E["Lectura de Filas del Archivo mediante PHPExcel"]

    E --> F{"Validacion de Campos de Fila"}
    
    F -- "Errores: Proyecto/Subproyecto invalido, Coordenadas Nulas o Formulas" --> G["Registrar Detalle de Error en Matriz Log Operativo"]
    
    F -- "Datos Conformes" --> H["Calcular Central Mas Cercana segun Coordenadas (Latitud/Longitud)"]
    H --> I["Determinar Zonal, CentralPqt y Empresa Colaboradora (EECC)"]
    I --> J["Generar Codigo de Itemplan Unico"]
    
    J --> K{"Evaluar Tipo de Subproyecto"}
    K -- "Tipo Subproyecto 2 (Edificaciones/CV)" --> L["Asignar Estado Plan Pre-Diseño"]
    K -- "Otros Tipos" --> M["Asignar Estado Plan Pre-Registro"]
    
    L --> N["Registrar Itemplan en Base de Datos y Trazabilidad"]
    M --> N
    
    N --> G
    
    G --> O{"¿Finalizo Lectura de Filas?"}
    O -- "No" --> E
    O -- "Si" --> P["Desplegar Resumen de Avances y Tabla de Consolidado / Errores"]
    P --> Q["🔴 Fin del Proceso: Carga Masiva Completada"]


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

    U->>FE: 1. Navega a /gestionintegralregistromasivocvintegral e interactúa con UI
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

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_itemfault/C_registro.php` y modelo `mf_itemfault/M_registro.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralregistromasivocvintegral)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Dominio:** Fija  
> **Módulo:** Gestión Integral / Crecimiento Vertical  
> **Ruta URL:** `http://po.localhost/obra2.0/getRegCvIntegralMasivo`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_crecimiento_vertical/C_reg_itemplan_cv_integral_masivo.php`  
> - Vista: `obra2.0/application/views/vf_crecimiento_vertical/v_registro_itemplan_cv_integral_masivo.php`  
> - Modelos: `obra2.0/application/models/mf_crecimiento_vertical/m_crecimiento_vertical.php`, `m_bandeja_reg_cv_negocio.php`  
> **Permisos DB:** Permiso Padre `233` / Permiso Hijo `320` / Módulo `2`

---
#### 9.9.1 Descripcion General del Proceso

El **Registro Masivo de Itemplan para Crecimiento Vertical (CV Integral)** es el componente para la carga e ingesta masiva de obras de infraestructura de red fija y edificaciones. Permite a los gestores operativos importar archivos Excel conteniendo múltiples solicitudes de creación de Itemplan, validando de forma automatizada las coordenadas geográficas (latitud/longitud), determinando la central más cercana, asignando la Zonal, Empresa Colaboradora y Fase del proyecto, e introduciendo las obras en estado Pre-Diseño o Pre-Registro según el tipo de subproyecto.

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Registro Masivo Itemplan CV Integral"] --> B["Descargar Plantilla Excel Modelo de Carga"]
    B --> C["Cargar Archivo Excel (.xls / .xlsx) en el Componente Dropzone"]
    C --> D["Hacer Clic en Procesar / Cargar Archivo"]
    D --> E["Lectura de Filas del Archivo mediante PHPExcel"]

    E --> F{"Validacion de Campos de Fila"}
    
    F -- "Errores: Proyecto/Subproyecto invalido, Coordenadas Nulas o Formulas" --> G["Registrar Detalle de Error en Matriz Log Operativo"]
    
    F -- "Datos Conformes" --> H["Calcular Central Mas Cercana segun Coordenadas (Latitud/Longitud)"]
    H --> I["Determinar Zonal, CentralPqt y Empresa Colaboradora (EECC)"]
    I --> J["Generar Codigo de Itemplan Unico"]
    
    J --> K{"Evaluar Tipo de Subproyecto"}
    K -- "Tipo Subproyecto 2 (Edificaciones/CV)" --> L["Asignar Estado Plan Pre-Diseño"]
    K -- "Otros Tipos" --> M["Asignar Estado Plan Pre-Registro"]
    
    L --> N["Registrar Itemplan en Base de Datos y Trazabilidad"]
    M --> N
    
    N --> G
    
    G --> O{"¿Finalizo Lectura de Filas?"}
    O -- "No" --> E
    O -- "Si" --> P["Desplegar Resumen de Avances y Tabla de Consolidado / Errores"]
    P --> Q["🔴 Fin del Proceso: Carga Masiva Completada"]
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Estructura de la Plantilla de Carga Masiva Excel (8 Columnas Obligatorias)
1. **Proyecto:** Nombre o código descriptivo del proyecto macro.
2. **Subproyecto:** Nombre exacto del subproyecto (utilizado para resolver el `idSubProyecto`).
3. **Longitud:** Coordenada X decimal (se prohíbe el uso de fórmulas Excel).
4. **Latitud:** Coordenada Y decimal (se prohíbe el uso de fórmulas Excel).
5. **Indicador:** Código de indicador operativo del plan.
6. **Nombre Proyecto:** Nombre descriptivo de la obra a registrar.
7. **Fecha Inicio:** Fecha estimada de inicio de trabajos (formato fecha Excel).
8. **Req Cotizacion:** Indicador de requerimiento de cotización de red (`SI` o `NO`).

### 3.2. Reglas de Validación Masiva de Datos
- **Resolución Geográfica de Central:** La plataforma ejecuta internamente `_getCentralCercana(longitud, latitud)` para asociar la central telefónica/nodo más cercano y deducir automáticamente `idZonal`, `idCentral` e `idEmpresaColab`.
- **Fase del Proyecto:** Se asigna automáticamente el identificador de la fase del año en curso (`ID_FASE_ANIO_CREATE_ITEMPLAN`).
- **Control de Formato Dropzone:** La carga se gestiona con indicador de progreso circular (`easy-pie-chart`) indicando porcentaje de procesamiento.
- **Resultado Operativo:** Muestra grilla final tabulada con los Itemplans generados exitosamente y el detalle exacto de filas rechazadas por inconsistencia en datos.