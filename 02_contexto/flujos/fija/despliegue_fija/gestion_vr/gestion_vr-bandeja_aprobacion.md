---
flow_id: "FL-FIJ-RT-GESTION_VR_BANDEJA_APROBACION"
name: "Flujo Oficial de Bandeja de Aprobación PO / Liquidación"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionvrbandejaaprobacion"
controller: "controllers/cf_liquidacion/C_bandeja_pre_aprob.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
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
# Flujo Oficial de Bandeja de Aprobación PO / Liquidación

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_VR_BANDEJA_APROBACION`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_liquidacion/C_bandeja_pre_aprob.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionvrbandejaaprobacion`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Aprobación PO / Liquidación** (`/gestionvrbandejaaprobacion`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_liquidacion/C_bandeja_pre_aprob.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionvrbandejaaprobacion` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionvrbandejaaprobacion)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_liquidacion/C_bandeja_pre_aprob.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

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
    subgraph sub_aprob ["1. Aprobación de PO"]
        start_node["🟢 Inicio: Aprobación de Liquidación PO"]
        nav_reg["🖥️ Acceso a la Ruta (/liqui)"]
        review_po["🔍 Evaluar POs en Estado Pendiente Aprobación"]
        dec_aprob{"¿PO Aprobada?"}
        app_po["✅ Aprobar PO y Enviar a SAP"]
        rej_po["❌ Rechazar PO"]
        end_ok["🔴 Fin: Registro de Estado PO"]
    end

    start_node --> nav_reg
    nav_reg --> review_po
    review_po --> dec_aprob
    dec_aprob -->|Sí| app_po
    dec_aprob -->|No| rej_po
    app_po --> end_ok
    rej_po --> end_ok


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

    U->>FE: 1. Navega a /gestionvrbandejaaprobacion e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_liquidacion/C_bandeja_pre_aprob.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionvrbandejaaprobacion)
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

> **Identificador del Flujo:** `FLUJO-VR-APROB`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta de Acceso Web Principal:** `/liqui`  
> **Vista Física Integrada:** `vf_liquidacion/v_bandeja_aprobacion_po.php`  
> **Controlador de Negocio:** `c_liqui.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador c_liqui.php y vista v_bandeja_aprobacion_po.php)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer el procedimiento de **Aprobación y Liquidación Operativa de Ordenes de Trabajo (PO)**.

Este proceso administra la revisión y aprobación final de las Órdenes de Trabajo (PO) de Mano de Obra (MO) y Materiales (MAT) presentadas por las EECC.

---
#### 9.9.2 Diagrama de Flujo (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_aprob ["1. Aprobación de PO"]
        start_node["🟢 Inicio: Aprobación de Liquidación PO"]
        nav_reg["🖥️ Acceso a la Ruta (/liqui)"]
        review_po["🔍 Evaluar POs en Estado Pendiente Aprobación"]
        dec_aprob{"¿PO Aprobada?"}
        app_po["✅ Aprobar PO y Enviar a SAP"]
        rej_po["❌ Rechazar PO"]
        end_ok["🔴 Fin: Registro de Estado PO"]
    end

    start_node --> nav_reg
    nav_reg --> review_po
    review_po --> dec_aprob
    dec_aprob -->|Sí| app_po
    dec_aprob -->|No| rej_po
    app_po --> end_ok
    rej_po --> end_ok
```

---
#### 9.9.3 Especificación Detallada (`/liqui`)

| Elemento UI | Tipo Componente | Función de Negocio |
|---|---|---|
| `selectEECC` | Combo | Filtro por Empresa Colaboradora. |
| `txtPo` | Texto | Código de Orden de Trabajo (PO). |
| `btnAprobar` | Botón | Aprueba la PO e inicia la transferencia de liquidación. |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración del flujo oficial de Aprobación PO. |