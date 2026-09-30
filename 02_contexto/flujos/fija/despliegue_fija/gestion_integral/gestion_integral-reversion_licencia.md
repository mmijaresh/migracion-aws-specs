---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_LICENCIA"
name: "Gestion Integral Reversion Licencia"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralreversionlicencia"
controller: "controllers/cf_pqt_plan_obra/C_reversion_licencia.php"
view: "vf_pqt_plan_obra/v_reversion_licencia.php"
model: "mf_pqt_plan_obra/M_reversion_licencia.php"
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
# Gestion Integral Reversion Licencia

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REVERSION_LICENCIA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_plan_obra/C_reversion_licencia.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralreversionlicencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestion Integral Reversion Licencia** (`/gestionintegralreversionlicencia`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_plan_obra/C_reversion_licencia.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralreversionlicencia` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralreversionlicencia)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_plan_obra/C_reversion_licencia.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_plan_obra/v_reversion_licencia.php) |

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
    A["🟢 Inicio: Acceso a Reversion de Licencia"] --> B["Ingresar Codigo de Itemplan y Filtro Opcional de Estado"]
    B --> C["Ejecutar Consulta de Itemplan"]
    C --> D["Desplegar Grilla de Resultados de Reversion"]

    D --> E{"Evaluar Permiso / Indicador de Reversion (flg_revertir)"}

    E -- "Estado Aprobado (Apto para Revertir)" --> F["Hacer Clic en Boton Revertir Licencia"]
    F --> G["Abrir Modal Seleccionar Estacion a Revertir"]
    G --> H["Cargar Combo de Estaciones Aprobadas por Revertir"]
    H --> I["Seleccionar Estacion y Confirmar Reversion"]
    
    I --> J["Iniciar Transaccion SQL (DB Transaction)"]
    J --> K{"¿Estacion en Estado 2 (Aprobado)?"}
    
    K -- "Si" --> L["Actualizar Estacion a Estado 6 y resetear requiere_licencia = NULL"]
    K -- "No" --> M["Actualizar Parametros de Estacion"]
    
    L --> N["Insertar Log de Reversion (id_usuario, fecha_registro, itemplan, idEstacion)"]
    M --> N
    
    N --> O["Insertar Log Control Itemplan con Descripcion REVERSION DE LICENCIA"]
    O --> P["Ejecutar Commit de Transaccion SQL"]
    P --> Q["Refrescar Grilla de Resultados y Desplegar Mensaje Exitoso"]
    Q --> Z["🔴 Fin del Proceso"]

    E -- "flg_revertir = 0 (Ya Revertido o Auditado)" --> R["Hacer Clic en Boton Ver Log Auditoria"]
    R --> S["Abrir Modal Tabla Log Reversion"]
    S --> T["Visualizar Historial: Estacion, Usuario Registro y Fecha Registro"]
    T --> Z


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

    U->>FE: 1. Navega a /gestionintegralreversionlicencia e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_plan_obra/C_reversion_licencia.php` y modelo `mf_pqt_plan_obra/M_reversion_licencia.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralreversionlicencia)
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
> **Módulo:** Gestión Integral  
> **Ruta URL:** `http://po.localhost/obra2.0/pqt_reversionLic`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_pqt_plan_obra/C_reversion_licencia.php`  
> - Vista: `obra2.0/application/views/vf_pqt_plan_obra/v_reversion_licencia.php`  
> - Modelo: `obra2.0/application/models/mf_pqt_plan_obra/m_reversion_licencia.php`  
> **Permisos DB:** Permiso Padre `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL` / Permiso Hijo `ID_REVERSION_LICENCIA` / Módulo Paquetizado

---
#### 9.9.1 Descripcion General del Proceso

La **Reversión de Licencia de Itemplan** es el subproceso de gestión integral encargado de anular o revertir los permisos de licencia previamente aprobados o asignados a estaciones específicas dentro de una obra. Permite a los analistas de licencias buscar un Itemplan por su código y estado actual, inspeccionar las estaciones de trabajo vinculadas, ejecutar la reversión (cambiando la estación de estado 2 a estado 6 y desmarcando la obligatoriedad de la licencia) y auditar la trazabilidad histórica de reversiones registradas por usuario y estampa de tiempo.

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Reversion de Licencia"] --> B["Ingresar Codigo de Itemplan y Filtro Opcional de Estado"]
    B --> C["Ejecutar Consulta de Itemplan"]
    C --> D["Desplegar Grilla de Resultados de Reversion"]

    D --> E{"Evaluar Permiso / Indicador de Reversion (flg_revertir)"}

    E -- "flg_revertir = 1 (Apto para Revertir)" --> F["Hacer Clic en Boton Revertir Licencia"]
    F --> G["Abrir Modal Seleccionar Estacion a Revertir"]
    G --> H["Cargar Combo de Estaciones Aprobadas por Revertir"]
    H --> I["Seleccionar Estacion y Confirmar Reversion"]
    
    I --> J["Iniciar Transaccion SQL (DB Transaction)"]
    J --> K{"¿Estacion en Estado 2 (Aprobado)?"}
    
    K -- "Si" --> L["Actualizar Estacion a Estado 6 y resetear requiere_licencia = NULL"]
    K -- "No" --> M["Actualizar Parametros de Estacion"]
    
    L --> N["Insertar Log de Reversion (id_usuario, fecha_registro, itemplan, idEstacion)"]
    M --> N
    
    N --> O["Insertar Log Control Itemplan con Descripcion REVERSION DE LICENCIA"]
    O --> P["Ejecutar Commit de Transaccion SQL"]
    P --> Q["Refrescar Grilla de Resultados y Desplegar Mensaje Exitoso"]
    Q --> Z["🔴 Fin del Proceso"]

    E -- "flg_revertir = 0 (Ya Revertido o Auditado)" --> R["Hacer Clic en Boton Ver Log Auditoria"]
    R --> S["Abrir Modal Tabla Log Reversion"]
    S --> T["Visualizar Historial: Estacion, Usuario Registro y Fecha Registro"]
    T --> Z
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Filtros de Búsqueda y Grilla Principal (7 Columnas)
- **Búsqueda por Itemplan:** Campo de texto de ingreso obligatorio del código de obra.
- **Filtro Estado Itemplan:** Combo desplegable con la lista general de estados de obra (`selectEstadoIP`).
- **Grilla Principal:**
  1. **Acción:** Botón de icono Revertir (`zmdi-replay`) si `flg_revertir = 1`, o Ver Log (`zmdi-eye`) si `flg_revertir = 0`.
  2. **Itemplan:** Código identificador de la obra.
  3. **Estado IP:** Descripción del estado actual del Itemplan.
  4. **Nombre:** Nombre del proyecto u obra.
  5. **Proyecto:** Proyecto macro asignado.
  6. **Subproyecto:** Nombre del subproyecto.
  7. **EECC:** Empresa Colaboradora a cargo.

### 3.2. Modal Revertir Licencia
- **Selección de Estación:** Combo desplegable dinámico (`__buildComboEstaByRevert`) que expone las estaciones con licencia registrada.
- **Lógica Backend de Transacción:**
  1. Cambia el estado de la estación de `2` a `6` en la tabla de pre-diseño/estación.
  2. Limpia el flag `requiere_licencia` dejándolo en `NULL`.
  3. Registra el evento en `tbl_log_revert_licencia` vinculando el código de usuario y la estampa de tiempo exacta.
  4. Registra el evento en `tbl_log_control_itemplan` con la descripción fija `"REVERSION DE LICENCIA"`.

### 3.3. Modal Log de Auditoría
- Muestra el historial en la tabla `#table_log` estructurado en 3 columnas:
  1. **Estación:** Nombre de la estación objeto de la reversión.
  2. **Usuario Registro:** Nombre completo del operador que ejecutó la reversión.
  3. **Fecha Registro:** Estampa de tiempo exacta del registro.