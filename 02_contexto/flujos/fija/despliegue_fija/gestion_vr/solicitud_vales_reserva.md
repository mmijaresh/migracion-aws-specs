---
flow_id: "FL-FIJ-RT-SOLICITUD_VALES_RESERVA"
name: "Solicitud Vales Reserva"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/solicitudvalesreserva"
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
# Solicitud Vales Reserva

> **Identificador del Flujo:** `FL-FIJ-RT-SOLICITUD_VALES_RESERVA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_liquidacion/C_bandeja_pre_aprob.php`  
> **Permiso ID:** `100` | **Ruta:** `/solicitudvalesreserva`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Solicitud Vales Reserva** (`/solicitudvalesreserva`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_liquidacion/C_bandeja_pre_aprob.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/solicitudvalesreserva` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/solicitudvalesreserva)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_gestor ["Actor: Gestor Integratel / Gestor de Materiales"]
        start_node["🟢 Inicio: Clic en Pestaña 'VALE RESERVA' en Modal PO"]
        act_req_vr["📋 Ingresar Solicitud de VR de Materiales<br>(Selección de Kit y Cantidad Solicitada)"]
    end

    subgraph sub_orquestador ["Sistema Orquestador: HubLean Core"]
        gw_val_cupo{"❓ ¿Presupuesto de Materiales Disponible?<br>(RN-FIJ-005)"}
        err_cupo["🔴 ERROR Bloqueante:<br>'Presupuesto insuficiente para VR de materiales.'"]
        act_gen_vr["⚙️ Generar Código de Vale de Reserva (VR)<br>y Reservar Insumos en Inventario"]
        act_sync_sap["🔄 Emitir Trama de Reserva hacia SAP ERP<br>(Registro SAP / Cantidad Necesaria)"]
    end

    subgraph sub_almacen ["Actor: Almacén / Logística TDP"]
        act_despacho["📦 Confirmar Despacho Físico en Almacén<br>(Contabilizado SAP / Cantidad Reducida)"]
        gw_hay_devolucion{"❓ ¿Existen Insumos Sobrantes al Finalizar Obra?"}
        act_reg_dev["↩️ Registrar Material Devuelto<br>y Revertir Reserva sobrante en SAP (RN-FIJ-057)"]
        end_node["🟢 Fin: Vale de Reserva Contabilizado y Liquidado"]
    end

    start_node --> act_req_vr
    act_req_vr --> gw_val_cupo
    gw_val_cupo -- "NO" --> err_cupo
    gw_val_cupo -- "SÍ" --> act_gen_vr
    act_gen_vr --> act_sync_sap
    act_sync_sap --> act_despacho
    act_despacho --> gw_hay_devolucion
    gw_hay_devolucion -- "SÍ (Sobrante)" --> act_reg_dev
    gw_hay_devolucion -- "NO (Consumo 100%)" --> end_node
    act_reg_dev --> end_node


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

    U->>FE: 1. Navega a /solicitudvalesreserva e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/solicitudvalesreserva)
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

> **Identificador del Flujo:** `FLUJO-FIJ-SOLICITUD-VR`  
> **Dominio de Negocio:** `fija` (Logística y Gestión de Materiales)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-029`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-013`, `RN-FIJ-056`, `RN-FIJ-057`

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operativa y técnica del sub-proceso de **Solicitud, Generación, Despacho y Regularización de Vales de Reserva (VR)** accionante desde el Modal de Inspección de PO de Materiales (`MAT_*`) en la Consola de Detalle de Obra. Gobierna el balance entre la cantidad cotizada en ingeniería, el registro de reserva en SAP ERP, el despacho en almacén y la devolución o regularización de insumos.

### 9.1.2 Alcance
Aplica a todos los **Gestores Integratel**, **Gestores de Materiales** y **Supervisores de Almacén** que administren kits de materiales y despachos de inventario en Planta Externa y Planta Interna.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | Gestor Integratel | Almacén / Logística | EECC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Inspección de Pestaña Vale Reserva (VR)** | **A / R** | C | I | **C** (Abre Pestaña VR en Modal) |
| **2. Solicitud de Generación / Adición de VR** | **A / R** | C | I | **A** (Validación de Kit y Cupo) |
| **3. Despacho y Contabilización en SAP ERP** | I | **A / R** | I | **A** (Sincronización de Tramas SAP) |
| **4. Devolución de Insumos no Utilizados** | I | **A / R** | **R** | **A** (Registro de Material Devuelto) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor Integratel | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:materials:manage` |
| `sub_almacen` | Almacén / Logística | `ID: 95 - GESTOR ALMACEN` | **A / R** | `fija:materials:dispatch` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:materials:execute` |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel / Gestor de Materiales"]
        start_node["🟢 Inicio: Clic en Pestaña 'VALE RESERVA' en Modal PO"]
        act_req_vr["📋 Ingresar Solicitud de VR de Materiales<br>(Selección de Kit y Cantidad Solicitada)"]
    end

    subgraph sub_orquestador ["Sistema Orquestador: HubLean Core"]
        gw_val_cupo{"❓ ¿Presupuesto de Materiales Disponible?<br>(RN-FIJ-005)"}
        err_cupo["🔴 ERROR Bloqueante:<br>'Presupuesto insuficiente para VR de materiales.'"]
        act_gen_vr["⚙️ Generar Código de Vale de Reserva (VR)<br>y Reservar Insumos en Inventario"]
        act_sync_sap["🔄 Emitir Trama de Reserva hacia SAP ERP<br>(Registro SAP / Cantidad Necesaria)"]
    end

    subgraph sub_almacen ["Actor: Almacén / Logística TDP"]
        act_despacho["📦 Confirmar Despacho Físico en Almacén<br>(Contabilizado SAP / Cantidad Reducida)"]
        gw_hay_devolucion{"❓ ¿Existen Insumos Sobrantes al Finalizar Obra?"}
        act_reg_dev["↩️ Registrar Material Devuelto<br>y Revertir Reserva sobrante en SAP (RN-FIJ-057)"]
        end_node["🟢 Fin: Vale de Reserva Contabilizado y Liquidado"]
    end

    start_node --> act_req_vr
    act_req_vr --> gw_val_cupo
    gw_val_cupo -- "NO" --> err_cupo
    gw_val_cupo -- "SÍ" --> act_gen_vr
    act_gen_vr --> act_sync_sap
    act_sync_sap --> act_despacho
    act_despacho --> gw_hay_devolucion
    gw_hay_devolucion -- "SÍ (Sobrante)" --> act_reg_dev
    gw_hay_devolucion -- "NO (Consumo 100%)" --> end_node
    act_reg_dev --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Gestor de Materiales
    participant UI as Consola Detalle Obra (UI)
    participant CORE as HubLean Core Service
    participant BD as PostgreSQL Aurora Serverless v2
    participant SAP as GETEC / SAP ERP Logística

    U->>UI: 1. Selecciona Pestaña "VALE RESERVA" en Modal Información de PO
    UI->>CORE: 2. Solicita lista de materiales y vales asociados (Endpoint getValeReserva)
    CORE->>BD: 3. Consulta tabla vale_reserva y detalle_material_po
    BD-->>CORE: 4. Retorna lista de insumos (Cantidad Solicitada, SAP Nec., SAP Red., Devuelto)
    CORE-->>UI: 5. Renderiza Pestaña VALE RESERVA
    
    opt Generación / Solicitud de Nuevo Vale de Reserva (VR)
        U->>UI: 6. Ingresa cantidades de materiales y confirma solicitud
        UI->>CORE: 7. Solicita generación de VR (Endpoint registrarSolicitudVR)
        CORE->>CORE: 8. Valida kit de materiales y disponibilidad de presupuesto
        CORE->>BD: 9. Inserta registro en vale_reserva con estado PENDIENTE_DESPACHO
        CORE->>SAP: 10. Emite solicitud de reserva hacia SAP ERP
        SAP-->>CORE: 11. Confirma número de reserva SAP y cantidad necesaria
        CORE-->>UI: 12. Muestra notificación "Vale de Reserva generado con éxito en SAP"
    end
```

---
#### 9.9.3 Matriz de Estados y Transiciones Operativas

### 9.3.1 Matriz de Transiciones del Vale de Reserva (VR)

| Estado Origen VR | Evento / Acción | Estado Destino VR | Condición / Regla de Negocio |
| :--- | :--- | :--- | :--- |
| *No Creado* | Registro de Solicitud de VR | `RESERVADO_PENDIENTE` | Requiere presupuesto disponible (`RN-FIJ-005`). |
| `RESERVADO_PENDIENTE` | Confirmación de Despacho en Almacén | `CONTABILIZADO_SAP` | Confirmación física de entrega de materiales. |
| `CONTABILIZADO_SAP` | Devolución de Insumos Sobrantes | `LIQUIDADO_CON_DEVOLUCION` | Registro de material devuelto en almacén (`RN-FIJ-057`). |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP ERP Logística:** Sincronización bidireccional de reservas de insumos y contabilización de despachos.
- **AWS MSK (Eventos Kafka):** Publicación del evento `fija.materiales.vr_generado.v1`.

---
#### 9.9.5 Reglas de Negocio Vinculadas

* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-GLO-001`, `RN-FIJ-001`, `RN-FIJ-005`, `RN-FIJ-013`).