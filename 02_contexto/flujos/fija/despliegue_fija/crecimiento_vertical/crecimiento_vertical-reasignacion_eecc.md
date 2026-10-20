---
flow_id: "FL-FIJ-RT-EDITSUBPROCV"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 134
route: "/editSubproCV"
controller: "controllers/cf_crecimiento_vertical/C_crecimiento_vertical.php"
view: "vf_crecimiento_vertical/v_crecimiento_vertical.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-060"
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
# 

> **Identificador del Flujo:** `FL-FIJ-RT-EDITSUBPROCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_crecimiento_vertical.php`  
> **Permiso ID:** `134` | **Ruta:** `/editSubproCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/editSubproCV`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_crecimiento_vertical.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/editSubproCV` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/editSubproCV)** | **A / R** | C | I | **C** (Valida Permiso 134) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_crecimiento_vertical.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_crecimiento_vertical.php) |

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
    subgraph sub_gestor ["1. Gestor Integratel"]
        node_inicio["🟢 Inicio: Re-asignación de EECC CV"] --> node_search["Buscar y Seleccionar Código de Obra Crecimiento Vertical"]
        node_search --> node_select_eecc["Seleccionar Nueva EECC / Conmutar Modalidad (Bucle / Integral)"]
        node_select_eecc --> node_confirm["Confirmar Cambio y Presionar Guardar Cambios"]
    end

    subgraph sub_orquestador ["2. Orquestador HubLean"]
        node_confirm --> node_val{"❓ ¿EECC Apta y Sin Restricción Operativa Zonal? (RN-FIJ-037)"}
        node_val -- "Con Restricción" --> node_err["Notificar Restricción Operativa de la Contrata"]
        node_val -- "Conforme" --> node_update["Actualizar EECC Asignada, Subproyecto y Estado de la Obra"]
        node_update --> node_log["Registrar Traza Inmutable en Log de Auditoría Delta"]
    end

    subgraph sub_eecc ["3. Notificación a Nueva Contrata"]
        node_log --> node_notify["Transmitir Obra Re-asignada a la Nueva EECC"]
        node_notify --> node_fin["🔴 Fin: Re-asignación Completada"]
        node_err --> node_fin
    end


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

    U->>FE: 1. Navega a /editSubproCV e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_fija/C_editSubproCV.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/editSubproCV)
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

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/editSubproCV`  
> **ID Permiso DB:** `134` (`Re-asignacion EE.CC. CV`, Padre ID `233`, Módulo 2)  
> **Controlador Físico PHP:** `cf_fija/C_editSubproCV.php`  
> **Script JS Principal:** `public/js/editSubproCV.js`  
> **Fidelidad Físico-Lógica:** `100%` (Verificado empíricamente contra Permiso DB 134 e inventario `docs/gics_sisego_db_permisos.csv` L108)  
> **Mapeado por Segregación:** Sí  
> **Descripción de Segregación:** Permite modificar y re-asignar la Empresa Colaboradora (EECC) y conmutar la modalidad de subproyecto en obras de Crecimiento Vertical  
> **Asociado a Perfiles:** Sí  
> **Nombre de Segregación:** Re-asignación EECC y Subproyecto CV

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Permitir la conmutación flexible de la modalidad de subproyecto (Bucle vs Integral) y la re-adjudicación de Empresa Colaboradora (EECC) para obras de Crecimiento Vertical (CV) conforme a la norma `RN-FIJ-037`. Garantiza la transferencia limpia de responsabilidad operacional de campo, ajusta el estado operativo de la obra entre Diseño (`EN DISENO`) y Obra (`EN OBRA`) y mantiene una traza inmutable de auditoría delta de la reasignación.

### 9.1.2 Alcance
Aplica a los **Gestores de Obra Integratel**, **Supervisores de Red Fija** y **Analistas de Territorio**. Comprende la selección de códigos de obra activos de Crecimiento Vertical, la re-adjudicación de la contrata de ejecución, la re-parametrización de partidas paquetizadas de diseño pendientes y la notificación automática a la nueva contrata asignada.

### 9.1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI
| Actividad | Jefe Obra EECC | Gestor Obra Integratel | Gestor de Quiebres | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Operación de Re-asignación EECC y Subproyecto CV | **I** (Informed) | **A / R** (Responsible) | **C** (Consulted) | **A** (Orquestador) |
| Auditar Historial de Re-asignaciones | **I** (Informed) | **A** (Accountable) | **R** (Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target
| Rol / Actor | Perfil de Negocio | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor Proyectos / Operaciones** | `GESTOR DE OBRA` | `fija:cv:reasign_eecc` | Re-asignar EECC y conmutar modalidad de subproyecto CV |
| **Empresa Colaboradora (EECC)** | `JEFE DE OBRA EECC` | `fija:core:view` | Recibir notificación de nueva obra re-asignada |
| **Gestor Quiebres** | `GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar historial de cambios de contratistas en obras CV |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:itemplan:execute` | Actualización transaccional de la obra y notificación asíncrona |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Gestor Integratel"]
        node_inicio["🟢 Inicio: Re-asignación de EECC CV"] --> node_search["Buscar y Seleccionar Código de Obra Crecimiento Vertical"]
        node_search --> node_select_eecc["Seleccionar Nueva EECC / Conmutar Modalidad (Bucle / Integral)"]
        node_select_eecc --> node_confirm["Confirmar Cambio y Presionar Guardar Cambios"]
    end

    subgraph sub_orquestador ["2. Orquestador HubLean"]
        node_confirm --> node_val{"❓ ¿EECC Apta y Sin Restricción Operativa Zonal? (RN-FIJ-037)"}
        node_val -- "Con Restricción" --> node_err["Notificar Restricción Operativa de la Contrata"]
        node_val -- "Conforme" --> node_update["Actualizar EECC Asignada, Subproyecto y Estado de la Obra"]
        node_update --> node_log["Registrar Traza Inmutable en Log de Auditoría Delta"]
    end

    subgraph sub_eecc ["3. Notificación a Nueva Contrata"]
        node_log --> node_notify["Transmitir Obra Re-asignada a la Nueva EECC"]
        node_notify --> node_fin["🔴 Fin: Re-asignación Completada"]
        node_err --> node_fin
    end
```

### 9.2.2 Diagrama de Secuencia de Negocio End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI (Re-asignación EECC CV)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant DB as Base de Datos de Red Fija

    U->>UI: 1. Selecciona código de obra y nueva EECC / modalidad
    U->>UI: 2. Presiona botón Guardar Cambios
    UI->>CORE: 3. Envía petición de re-asignación con código de obra, subproyecto y contrata
    CORE->>CORE: 4. Valida ausencia de restricción zonal para la EECC (RN-FIJ-037)
    CORE->>DB: 5. Actualiza registro de la obra y conmuta estado (EN DISENO / EN OBRA)
    CORE->>DB: 6. Inyecta log de auditoría delta del cambio de contrata
    CORE-->>UI: 7. Retorna confirmación de actualización exitosa
    UI-->>U: 8. Muestra mensaje de éxito y actualiza la tabla operativa
```

---
#### 9.9.3 Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla
| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `Campo Código de Obra` | Campo de Búsqueda | Itemplan | Selecciona el código único de obra sobre el cual se aplicará la re-asignación. |
| `Desplegable Subproyecto` | Desplegable Seleccionable | Subproyecto Modalidad | Permite conmutar la modalidad de subproyecto (ej. Bucle vs Integral). |
| `Desplegable EECC` | Desplegable Seleccionable | Empresa Colaboradora (EECC) | Selecciona la nueva Empresa Colaboradora asignada para la ejecución. |
| `Botón Guardar Cambios` | Botón de Acción | Guardar Cambios | Inicia el procesamiento y actualización transaccional de la re-asignación. |
| `Grilla Obras Activas` | Grilla de Gestión | Tabla Obras Re-asignables | Muestra las obras activas de Crecimiento Vertical con su contrata y modalidad actual. |

### 9.3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales)
| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `Código de Obra` | ITEMPLAN | Alfanumérico (13) | Código único inmutable de la edificación (`RN-FIJ-001`). |
| `Modalidad Subproyecto` | SUBPROYECTO | Texto | Nombre de la modalidad de subproyecto actual (Bucle / Integral). |
| `Contrata Actual` | EECC ACTUAL | Texto | Razón social de la Empresa Colaboradora actualmente asignada. |
| `Contrata Vertical` | EECC CV | Texto | Contrata especializada de verticalización configurada en la edificación. |
| `Estado del Plan` | ESTADO PLAN | Texto | Estado del ciclo de vida de la obra (`EN DISENO`, `EN OBRA`). |
| `Motivo Reasignación` | MOTIVO | Texto | Justificación operacional ingresada por el gestor para el cambio de contrata. |

### 9.3.3 Contenedores y Alertas Operativas
| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `Alerta Confirma Cambio` | Alerta Notificación | **[MSG-FIJ-037A]** *"Re-asignación de EECC guardada exitosamente para el Itemplan"* | Confirma el cambio exitoso de contrata y subproyecto en la base de datos de Red Fija. |
| `Alerta Restricción Zonal` | Alerta de Restricción | **[MSG-FIJ-037B]** *"La EECC seleccionada tiene restricción operativa en la central"* | Bloquea la asignación de la contrata por inhabilitación zonal (`RN-FIJ-037`). |
| `Alerta Código Inválido` | Alerta de Error | **[MSG-FIJ-ERR-001]** *"Hubo un error al seleccionar el Itemplan para re-asignación"* | Notifica fallo al intentar procesar un código de obra no válido o vacante. |
| `Alerta Expiración Sesión` | Alerta de Error | **[MSG-GLO-001]** *"La sesión ha expirado, recargue la página"* | Interrumpe la operación ante la pérdida de sesión activa. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar asignar una EECC con restricción zonal configurada. | Bloquea la transacción y notifica la inhabilitación de la contrata. | `MSG-FIJ-037B` |
| `EXC-02` | Intentar re-asignar una obra que ya cuenta con Orden Compra liquidadas. | Bloquea el cambio para proteger el presupuesto ejecutado. | `MSG-FIJ-037C` |
| `EXC-03` | Pérdida de conexión o expiración de sesión durante el guardado. | Cancela el cambio y redirige a la pantalla de inicio de sesión. | `MSG-GLO-001` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Bus de Eventos (AWS MSK):** Emisión del evento de dominio `fija.cv.eecc_reasignada.v1` tras la actualización.
- **Base de Datos de Red Fija:** Actualización transaccional y registro inmutable en la bitácora de auditoría delta.

---
#### 9.9.5 Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de scopes JWT (`fija:cv:reasign_eecc`) en la re-asignación. |
| **`RN-GLO-002`** | Auditoría y Log Delta | Registro inmutable de traza de auditoría para cada re-asignación de contrata ejecutada. |
| **`RN-FIJ-010`** | Hitos Secuenciales | Garantiza que el cambio de modalidad respete las fases permitidas de la obra. |
| **`RN-FIJ-037`** | Re-asignación Flexible EECC | Regla de asignación, conmutación y validación zonal de Empresa Colaboradora. |