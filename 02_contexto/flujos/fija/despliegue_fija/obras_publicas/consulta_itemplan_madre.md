---
flow_id: "FL-FIJ-RT-CONSULTA_ITEMPLAN_MADRE"
name: "Flujo Oficial de Consulta de Itemplan Madre (Obras Públicas)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/consultaitemplanmadre"
controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
view: "vf_pqt_plan_obra/v_consulta.php"
model: "mf_plan_obra/M_consulta.php"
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
# Flujo Oficial de Consulta de Itemplan Madre (Obras Públicas)

> **Identificador del Flujo:** `FL-FIJ-RT-CONSULTA_ITEMPLAN_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `100` | **Ruta:** `/consultaitemplanmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Consulta de Itemplan Madre (Obras Públicas)** (`/consultaitemplanmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_plan_obra/C_consulta.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/consultaitemplanmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/consultaitemplanmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_plan_obra/C_consulta.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_plan_obra/v_consulta.php) |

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
    subgraph sub_ingreso ["1. Acceso a Consola de Consulta"]
        start_node["🟢 Inicio: Búsqueda o Seguimiento de Obra Pública Madre"]
        nav_bandeja["🖥️ Acceso a Consulta Itemplan Madre (/banimadrecon)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 292 (Consulta Itemplan Madre)?"}
        load_grid["📊 Cargar Grilla de Seguimiento Global de Itemplans Madre"]
    end

    subgraph sub_trazabilidad ["2. Inspección de Trazabilidad e Hijas"]
        dec_accion{"¿Qué información requiere inspeccionar el usuario?"}
        act_hijos["📋 Consultar Relación de Obras Hijas"]
        act_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Expediente Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| load_grid
    chk_rbac -->|No| end_ok

    load_grid --> dec_accion
    dec_accion -->|Ver Hijas| act_hijos
    act_hijos --> end_ok

    dec_accion -->|Ver Detalle Obra| act_detalle
    act_detalle --> subflow_detalle
    subflow_detalle --> end_ok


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

    U->>FE: 1. Navega a /consultaitemplanmadre e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_plan_obra/C_consulta.php` y modelo `mf_plan_obra/M_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/consultaitemplanmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-CON-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `292` (`O. Publicas | Consulta Itemplan Madre`)  
> **Ruta de Acceso Web Principal:** `/banimadrecon`  
> **Controlador de Negocio:** `banimadrecon.php` y `c_consulta_itemplan_madre.php`  
> **Sub-Flujos Reutilizables Vinculados:**  
>   - 🔗 [Consola de Detalle Itemplan PIN](detalle_itemplan_planta_interna.md) (`FLUJO-FIJ-DETALLE-PIN`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico banimadrecon.php y Permiso DB 292)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para el **Módulo de Consulta de Itemplan Madre (Obras Públicas)**.

Este proceso proporciona la consola de **seguimiento 360°, auditoría y trazabilidad histórica** sobre el ciclo de vida completo de un Itemplan Madre y sus obras hijas asociadas, desde la fase inicial de registro hasta la certificación final de la obra.

Permite a los gestores, consultores y auditores:
1. Consultar el expediente unificado de cualquier Itemplan Madre a través de la ruta `/banimadrecon`.
2. Inspeccionar la evolución de estados (Registrado, En Diseño, En Habilitación Presupuestal, En Obra, Certificado).
3. Visualizar el listado de Obras Hijas asociadas y derivar la inspección técnica hacia el sub-flujo reutilizable [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md) (`/detallePI`).

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Consultores Operativos**, **Gerentes de Obra**, **Auditores de Calidad** y **Personal de Contratas** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Consulta IP Madre (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso a Consola de Consulta"]
        start_node["🟢 Inicio: Búsqueda o Seguimiento de Obra Pública Madre"]
        nav_bandeja["🖥️ Acceso a Consulta Itemplan Madre (/banimadrecon)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 292 (Consulta Itemplan Madre)?"}
        load_grid["📊 Cargar Grilla de Seguimiento Global de Itemplans Madre"]
    end

    subgraph sub_trazabilidad ["2. Inspección de Trazabilidad e Hijas"]
        dec_accion{"¿Qué información requiere inspeccionar el usuario?"}
        act_hijos["📋 Consultar Relación de Obras Hijas"]
        act_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Expediente Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| load_grid
    chk_rbac -->|No| end_ok

    load_grid --> dec_accion
    dec_accion -->|Ver Hijas| act_hijos
    act_hijos --> end_ok

    dec_accion -->|Ver Detalle Obra| act_detalle
    act_detalle --> subflow_detalle
    subflow_detalle --> end_ok
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/banimadrecon`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `contTabla` | Panel / Grilla Principal | Grilla Consulta IP Madre | Muestra el histórico unificado de los Itemplans Madre. |
| `btnDetalle` | Icono de Acción | Ver Detalle Expediente | Enlaza a la visualización 360° del expediente de obra. |

### 9.3.2 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 292 accede a la ruta `/banimadrecon`. | El sistema rechaza el acceso a la consola de consulta. | `ERR_ACCESO_DENAGADO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Consulta de Itemplan Madre. |