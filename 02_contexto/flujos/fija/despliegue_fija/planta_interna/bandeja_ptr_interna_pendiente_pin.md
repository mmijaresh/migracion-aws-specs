---
flow_id: "FL-FIJ-RT-BANDEJA_PTR_INTERNA_PENDIENTE_PIN"
name: "Flujo Oficial de Bandeja PTR Interna Pendiente PIN (Planta Interna)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejaptrinternapendientepin"
controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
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
# Flujo Oficial de Bandeja PTR Interna Pendiente PIN (Planta Interna)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_PTR_INTERNA_PENDIENTE_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejaptrinternapendientepin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja PTR Interna Pendiente PIN (Planta Interna)** (`/bandejaptrinternapendientepin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_validacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaptrinternapendientepin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaptrinternapendientepin)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_bandeja_validacion.php) |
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
    subgraph sub_ingreso ["1. Acceso y Filtrado de Obras Pendientes"]
        start_node["🟢 Inicio: Obra PIN En Ejecución / Pendiente de Certificación"]
        nav_bandeja["🖥️ Acceso a Bandeja PTR Interna Pendiente (/bandPendientes)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 65 (Bandeja Pendiente PIN)?"}
        filtros_bandeja["🔍 Filtrar por Tipo Planta, Proyecto, Subproyecto o Itemplan"]
    end

    subgraph sub_lectura ["2. Inspección Informativa y Seguimiento"]
        render_grid["📊 Presentar Grilla: PTR, Itemplan, Subproyecto, Zonal, EECC, Costo MO y MAT"]
        dec_accion{"¿Usuario requiere inspeccionar expediente?"}
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Seguimiento Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> render_grid
    render_grid --> dec_accion

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_ok

    dec_accion -->|Finalizar Lectura| end_ok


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

    U->>FE: 1. Navega a /bandejaptrinternapendientepin e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_bandeja_validacion.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaptrinternapendientepin)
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

> **Identificador del Flujo:** `FLUJO-FIJ-PEND-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `65` (`Planta Interna | Bandeja Pendiente PIN`)  
> **Ruta de Acceso Web Principal:** `/bandPendientes`  
> **Vista Física Integrada:** `vf_plantaInterna/V_bandeja_pendientes.php`  
> **Controlador de Negocio:** `c_bandeja_pendientes.php` y `M_bandeja_pendientes.php`  
> **Sub-Flujos Reutilizables Vinculados:**  
>   - 🔗 [Consola de Detalle Itemplan PIN](detalle_itemplan_planta_interna.md) (`FLUJO-FIJ-DETALLE-PIN`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_bandeja_pendientes.php, vista V_bandeja_pendientes.php y Permiso DB 65)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja PTR Interna Pendiente de Planta Interna (PIN)**.

Este módulo actúa como una consola de **seguimiento, monitoreo y consulta de avance** sobre las obras y Posiciones de Trabajo (PTR / PO) de Planta Interna que se encuentran en ejecución pero aún no han sido certificadas ante SAP ERP (`idEstadoPlan = 3` / En Licencia / En Obra).

Permite a los gestores de Integratel, supervisores de despliegue y contratas:
1. Filtrar las obras por tipo de planta, proyecto, subproyecto y código de Itemplan.
2. Visualizar la matriz informativa consolidada con los montos valorizados de Mano de Obra (MO), Materiales y Costo Total acumulado por PTR.
3. Consultar la información de expediente trazable del Itemplan derivando hacia el sub-flujo [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md).

> 📌 **Aclaración de Comportamiento Operativo:** La bandeja `/bandPendientes` es principalmente un **módulo de consulta informativa y auditoría de seguimiento**. Para perfiles estándar no habilita transacciones directas de aprobación, rechazo o recotización (las cuales se gestionan en las bandejas específicas `/bandejavalidacion`, `/bandejaRechazados` y `/getCotizacionPinSisego`).

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Jefes de Despliegue de Redes**, **Gestores EECC PIN** y **Auditores Operativos** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Bandeja Pendiente PIN (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Filtrado de Obras Pendientes"]
        start_node["🟢 Inicio: Obra PIN En Ejecución / Pendiente de Certificación"]
        nav_bandeja["🖥️ Acceso a Bandeja PTR Interna Pendiente (/bandPendientes)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 65 (Bandeja Pendiente PIN)?"}
        filtros_bandeja["🔍 Filtrar por Tipo Planta, Proyecto, Subproyecto o Itemplan"]
    end

    subgraph sub_lectura ["2. Inspección Informativa y Seguimiento"]
        render_grid["📊 Presentar Grilla: PTR, Itemplan, Subproyecto, Zonal, EECC, Costo MO y MAT"]
        dec_accion{"¿Usuario requiere inspeccionar expediente?"}
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Monitoreo"]
        end_ok["🔴 Fin: Consulta de Seguimiento Concluida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> render_grid
    render_grid --> dec_accion

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_ok

    dec_accion -->|Finalizar Lectura| end_ok
```

### 9.2.2 Diagrama de Secuencia de Consulta de Seguimiento (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / EECC
    participant UI_Bandeja as Vista Bandeja Pendientes (/bandPendientes)
    participant Controller as Controlador C_bandeja_pendientes
    participant Model as Modelo M_bandeja_pendientes
    participant Sub_Detalle as 🔗 Sub-Flujo Detalle PIN (/detallePI)

    Gestor->>UI_Bandeja: Acceder a ruta /bandPendientes
    UI_Bandeja->>Controller: Cargar vista de seguimiento
    Controller->>Controller: Verificar Permiso DB 65 (Bandeja Pendiente PIN)
    Controller->>Model: Consultar PTRs de Planta Interna no certificadas (idEstadoPlan = 3)
    Model-->>Controller: Devolver registros con sumatoria de costos MO y MAT
    Controller-->>UI_Bandeja: Desplegar grilla de seguimiento informativo
    
    opt Inspección de Expediente Técnico
        Gestor->>UI_Bandeja: Clic en código de Itemplan
        UI_Bandeja->>Sub_Detalle: Redireccionar a /detallePI (Ver detalle_itemplan_planta_interna.md)
    end
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/bandPendientes`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `selectTipoPlanta` | Desplegable / Combo | Tipo de Planta | Filtrar por la clasificación o tecnología de planta técnica. |
| `selectProy` | Desplegable / Combo | Proyecto | Filtrar las obras por el proyecto macro asignado. |
| `selectSubProy` | Desplegable / Combo | SubProyecto | Filtrar la bandeja por la línea específica de subproyecto PIN. |
| `itemplan` | Campo de Texto | Código Itemplan | Búsqueda directa por el código único de obra de 10 dígitos. |
| `contTabla` | Panel / Grilla Principal | Grilla de Obras Pendientes | Muestra los registros de PTR y obras en seguimiento. |

### 9.3.2 Campos y Datos de Negocio (Grilla `/bandPendientes`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código PTR | Texto Alfanumérico | Identificador único de la Posición de Trabajo (PO). |
| `2` | Código Itemplan | Texto Alfanumérico | Código maestro de la obra en Planta Interna. |
| `3` | Subproyecto | Texto Descriptivo | Denominación del subproyecto técnico asociado. |
| `4` | Central / Sitio | Texto Descriptivo | Nombre de la central telefónica o recinto técnico. |
| `5` | Zonal | Texto Descriptivo | Demarcación regional u operativa de la obra. |
| `6` | Empresa Colaboradora | Texto Descriptivo | Nombre de la contrata o EECC a cargo. |
| `7` | Valor Mano de Obra (MO) | Moneda Numérico | Monto acumulado valorizado en Soles por mano de obra. |
| `8` | Valor Materiales | Moneda Numérico | Monto acumulado de kits de materiales o componentes. |
| `9` | Costo Total PTR | Moneda Numérico | Suma económica total valorizada de la PTR. |

### 9.3.3 Escenarios de Excepción y Mensajes de Control

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 65 accede a la ruta `/bandPendientes`. | El sistema deniega el acceso a la bandeja de seguimiento. | `ERR_ACCESO_DENAGADO` |

---
#### 9.9.4 Alineación a Lineamientos CoE y Consideraciones Técnicas

1. **Gobernanza y Permisos RBAC:**
   - Acceso a la bandeja `/bandPendientes` bajo el **Permiso DB 65** (`Bandeja Pendiente PIN`).
   - La derivación a la consola de detalle `/detallePI` evalúa de forma independiente el **Permiso DB 56** (`Librería Detalle PIN`).

---
#### 9.9.5 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja PTR Interna Pendiente PIN. |