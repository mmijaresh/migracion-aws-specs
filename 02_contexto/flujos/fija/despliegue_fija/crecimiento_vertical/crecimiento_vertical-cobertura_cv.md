---
flow_id: "FL-FIJ-RT-GETROBOTPANWEBPO"
name: "Flujo Oficial de Cobertura CV (Robot Pangeo Web PO)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 377
route: "/getRobotPanWebPo"
controller: "controllers/cf_robot/C_robot_pangeo_web_po.php"
view: "vf_robot/v_robot_pangeo_web_po.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-055"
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
---

# Flujo Oficial de Cobertura CV (Robot Pangeo Web PO)

> **Identificador del Flujo:** `FL-FIJ-RT-GETROBOTPANWEBPO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_robot/C_robot_pangeo_web_po.php`  
> **Permiso ID:** `377` | **Ruta:** `/getRobotPanWebPo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Cobertura CV (Robot Pangeo Web PO)** (`/getRobotPanWebPo`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_robot/C_robot_pangeo_web_po.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/getRobotPanWebPo` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getRobotPanWebPo)** | **A / R** | C | I | **C** (Valida Permiso 377) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_robot/C_robot_pangeo_web_po.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_robot/v_robot_pangeo_web_po.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Cobertura CV (/getRobotPanWebPo - Permiso 377)"] --> B["Seleccionar Capas GIS de Cobertura (Filtro de Área)"]
    B --> C["Cargar Polígonos y Geometrías KMZ (getFiltroArea)"]
    C --> D["Desplegar Capas en Mapa de Cobertura"]
    
    D --> E{"¿Modalidad de Consulta de Cobertura?"}
    
    E -- Carga Masiva Excel --> F["Subir Archivo Excel con Coordenadas (cargarExcelRobotPanWebPo)"]
    F --> G["Validar Huella de Cobertura por Bounding Box / Polígono"]
    G --> H["🔴 Diagnóstico Masivo de Cobertura Generado"]
    
    E -- Consulta Interactiva Mapa --> I["Hacer Clic sobre el Mapa en la Ubicación del Predio"]
    I --> J["Verificar Disponibilidad de Fibra Vertical u Horizontal"]
    J --> K["🔴 Cobertura de Predio Verificada"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_robot/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_robot/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /getRobotPanWebPo e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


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


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_robot/C_robot_pangeo_web_po.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/getRobotPanWebPo)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/getRobotPanWebPo`  
> **ID Permiso DB:** `377` (`Cobertura CV / Extractor Pangeo`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_robot_pangeo_web_po.php` (`application/controllers/cf_robot/`)  
> **Vista Física UI:** `v_robot_pangeo_web_po.php` (`application/views/vf_robot/`)  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista física en PC)

#### 9.9.1 Objetivo y Alcance

Visor y extractor interactivo de cobertura de red de fibra óptica para la factibilidad de Crecimiento Vertical y PangeaCo. Permite consultar capas GIS (Límites distritales, Nodos, OLTs, Divicau, TAP, Trobas y Cajas CTO) e ingresar coordenadas para la verificación automática de huella de fibra vertical.

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Cobertura CV (/getRobotPanWebPo - Permiso 377)"] --> B["Seleccionar Capas GIS de Cobertura (Filtro de Área)"]
    B --> C["Cargar Polígonos y Geometrías KMZ (getFiltroArea)"]
    C --> D["Desplegar Capas en Mapa de Cobertura"]
    
    D --> E{"¿Modalidad de Consulta de Cobertura?"}
    
    E -- Carga Masiva Excel --> F["Subir Archivo Excel con Coordenadas (cargarExcelRobotPanWebPo)"]
    F --> G["Validar Huella de Cobertura por Bounding Box / Polígono"]
    G --> H["🔴 Diagnóstico Masivo de Cobertura Generado"]
    
    E -- Consulta Interactiva Mapa --> I["Hacer Clic sobre el Mapa en la Ubicación del Predio"]
    I --> J["Verificar Disponibilidad de Fibra Vertical u Horizontal"]
    J --> K["🔴 Cobertura de Predio Verificada"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#flgTipo` | Dropdown | `Capas GIS / Cobertura` | Permite alternar polígonos: Distrital, PangeaCo, CTO, Divicau, OLT, Horizontal, Vertical, Nodos, TAPs, Trobas. |
| Botón Cargar Excel | Botón de Acción | `Procesar Cobertura Excel` | Dispara el análisis masivo de coordenadas contra las capas GIS (`cargarExcelRobotPanWebPo`). |

### 9.3.2 Campos y Capas de Negocio (GIS / KMZ)

| Capa / Tipo | Nombre de Capa en Pantalla | Tipo de Geometría | Significado y Regla de Negocio |
|---|---|---|---|
| Capa 1 | `Límite Distrital` | Polígono KMZ | Delimitación política distrital. |
| Capa 2 | `Cobertura PangeaCo` | Polígono KMZ | Huella de cobertura mayorista PangeaCo. |
| Capa 3 | `Área CTO` | Polígono KMZ | Zona de servicio asignada a cada Caja Terminal Óptica. |
| Capa 4 | `Cobertura Vertical` | Polígono KMZ | Edificios y predios con infraestructura de fibra vertical habilitada. |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Consulta Geográfica Asíncrona (GIS / Map Utils):**  
   Integración con la librería `coordenadas_utils` para resolver intersecciones espaciales entre coordenadas $(X, Y)$ y polígonos de cobertura.

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `377`).
- `RN-FIJ-035`: Validación Espacial de Huella de Cobertura de Fibra Óptica.