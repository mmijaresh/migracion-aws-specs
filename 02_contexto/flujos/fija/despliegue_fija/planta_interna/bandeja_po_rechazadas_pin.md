---
flow_id: "FL-FIJ-RT-BANDEJA_PO_RECHAZADAS_PIN"
name: "Flujo Oficial de Bandeja de PO Rechazadas PIN (Planta Interna)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejaporechazadaspin"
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
# Flujo Oficial de Bandeja de PO Rechazadas PIN (Planta Interna)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_PO_RECHAZADAS_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejaporechazadaspin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de PO Rechazadas PIN (Planta Interna)** (`/bandejaporechazadaspin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_validacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaporechazadaspin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaporechazadaspin)** | **A / R** | C | I | **C** (Valida Permiso 100) |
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
    subgraph sub_ingreso ["1. Consulta de Registro Rechazado"]
        start_node["🟢 Inicio: PTR Rechazada en Cotización / Validación"]
        st_ingreso["🏷️ Estado PO: RECHAZADO"]
        nav_bandeja["🖥️ Acceso a Bandeja de PO Rechazadas (/bandejaRechazados)"]
        filtros_bandeja["🔍 Filtrar por Subproyecto, EECC, Zonal, Itemplan o Mes"]
    end

    subgraph sub_evaluacion ["2. Inspección y Selección de Sub-Flujo Operativo"]
        dec_accion{"¿Qué acción realiza el usuario?"}
        btn_cotiz["📄 Consultar Cotización / VR (/getCotizacionPtr)"]
        modal_cotiz["📋 Despliegue de Modal con Sustento de Cotización y VR"]
        
        btn_edit["✏️ Invocar Sub-Flujo de Edición PTR (/editPtrPI)"]
        subflow_edit["🔗 Sub-Flujo: Edición y Recotización de Partidas PTR<br>(edicion_ptr_planta_interna.md)"]
        
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Gestión en Bandeja"]
        end_node["🔴 Fin: Gestión en Bandeja Concluida"]
    end

    start_node --> st_ingreso
    st_ingreso --> nav_bandeja
    nav_bandeja --> filtros_bandeja
    filtros_bandeja --> dec_accion

    dec_accion -->|Consultar Cotización| btn_cotiz
    btn_cotiz --> modal_cotiz
    modal_cotiz --> end_node

    dec_accion -->|Editar PTR| btn_edit
    btn_edit --> subflow_edit
    subflow_edit --> end_node

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_node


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

    U->>FE: 1. Navega a /bandejaporechazadaspin e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaporechazadaspin)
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

> **Identificador del Flujo:** `FLUJO-FIJ-RECH-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema Bandeja:** Permiso DB `103` (`Planta Interna | Bandeja PO Rechazadas`)  
> **Ruta de Acceso Web Principal:** `/bandejaRechazados`  
> **Consulta de Cotización / VR Modal:** `/getCotizacionPtr`  
> **Vista Física Integrada:** `vf_plantaInterna/V_bandeja_rechazadas.php`  
> **Controlador de Negocio:** `c_bandeja_rechazadas.php`  
> **Sub-Flujos Reutilizables Vinculados:**  
>   - 🔗 [Edición y Recotización de Partidas PTR PIN](edicion_ptr_planta_interna.md) (`FLUJO-FIJ-EDIT-PTR-PIN`)  
>   - 🔗 [Consola de Detalle Itemplan PIN](detalle_itemplan_planta_interna.md) (`FLUJO-FIJ-DETALLE-PIN`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador c_bandeja_rechazadas.php, vista V_bandeja_rechazadas.php y Permiso DB 103)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de PO (PTR) Rechazadas de Planta Interna (PIN)**.

Este proceso administra la atención, inspección de motivos de rechazo y derivación de las Posiciones de Trabajo / Orden (PTR) de Planta Interna devueltas durante la etapa de cotización o validación de liquidación. Permite a los gestores de Integratel y contratas:
1. Filtrar y consultar los registros de PTR rechazadas en la bandeja `/bandejaRechazados`.
2. Inspeccionar la modal de sustento de cotización `/getCotizacionPtr` para evaluar las causales de la devolución.
3. Derivar la acción operativa hacia los sub-flujos reutilizables especializados del sistema:
   - **Edición y Recotización de Partidas PTR:** Invoca la ruta `/editPtrPI` documentada en el flujo independiente [`edicion_ptr_planta_interna.md`](edicion_ptr_planta_interna.md).
   - **Consulta de Detalle de Obra PIN:** Invoca la consola `/detallePI` documentada en el flujo independiente [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md).

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Jefes de Empresa Colaboradora (EECC PIN)**, **Validadores PQT** y **Gestores GETEC** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Bandeja de PO Rechazadas (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Consulta de Registro Rechazado"]
        start_node["🟢 Inicio: PTR Rechazada en Cotización / Validación"]
        st_ingreso["🏷️ Estado PO: RECHAZADO"]
        nav_bandeja["🖥️ Acceso a Bandeja de PO Rechazadas (/bandejaRechazados)"]
        filtros_bandeja["🔍 Filtrar por Subproyecto, EECC, Zonal, Itemplan o Mes"]
    end

    subgraph sub_evaluacion ["2. Inspección y Selección de Sub-Flujo Operativo"]
        dec_accion{"¿Qué acción realiza el usuario?"}
        btn_cotiz["📄 Consultar Cotización / VR (/getCotizacionPtr)"]
        modal_cotiz["📋 Despliegue de Modal con Sustento de Cotización y VR"]
        
        btn_edit["✏️ Invocar Sub-Flujo de Edición PTR (/editPtrPI)"]
        subflow_edit["🔗 Sub-Flujo: Edición y Recotización de Partidas PTR<br>(edicion_ptr_planta_interna.md)"]
        
        btn_detalle["👁️ Invocar Sub-Flujo Detalle Obra (/detallePI)"]
        subflow_detalle["🔗 Sub-Flujo: Consola de Detalle Itemplan PIN<br>(detalle_itemplan_planta_interna.md)"]
    end

    subgraph sub_fin ["3. Conclusión de Gestión en Bandeja"]
        end_node["🔴 Fin: Gestión en Bandeja Concluida"]
    end

    start_node --> st_ingreso
    st_ingreso --> nav_bandeja
    nav_bandeja --> filtros_bandeja
    filtros_bandeja --> dec_accion

    dec_accion -->|Consultar Cotización| btn_cotiz
    btn_cotiz --> modal_cotiz
    modal_cotiz --> end_node

    dec_accion -->|Editar PTR| btn_edit
    btn_edit --> subflow_edit
    subflow_edit --> end_node

    dec_accion -->|Ver Detalle Obra| btn_detalle
    btn_detalle --> subflow_detalle
    subflow_detalle --> end_node
```

### 9.2.2 Diagrama de Secuencia de Gestión en Bandeja (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / EECC
    participant UI_Bandeja as Vista Bandeja Rechazadas (/bandejaRechazados)
    participant Controller as Controlador C_bandeja_rechazadas
    participant Model as Modelo M_aprobacion_interna
    participant Sub_Edit as 🔗 Sub-Flujo Edición PTR (/editPtrPI)
    participant Sub_Detalle as 🔗 Sub-Flujo Detalle PIN (/detallePI)

    Gestor->>UI_Bandeja: Filtrar y seleccionar PTR Rechazada
    alt Consulta Cotización VR
        Gestor->>UI_Bandeja: Clic en Consultar Cotización
        UI_Bandeja->>Controller: Transmitir Solicitud a Backend (/getCotizacionPtr)
        Controller->>Model: Consultar sustento de cotización
        Model-->>Controller: Retornar montos y baremos de la VR
        Controller-->>UI_Bandeja: Desplegar modal informativo
    else Derivación a Edición de PTR
        Gestor->>UI_Bandeja: Clic en Editar PTR
        UI_Bandeja->>Sub_Edit: Redireccionar a /editPtrPI (Ver edicion_ptr_planta_interna.md)
    else Derivación a Detalle de Obra
        Gestor->>UI_Bandeja: Clic en Detalle Itemplan
        UI_Bandeja->>Sub_Detalle: Redireccionar a /detallePI (Ver detalle_itemplan_planta_interna.md)
    end
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/bandejaRechazados`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `selectSubProy` | Desplegable / Combo | SubProyecto | Filtrar la bandeja por tipología de subproyecto de Planta Interna. |
| `selectEECC` | Desplegable / Combo | Empresa Colaboradora | Filtrar la grilla por la contrata responsable asignada. |
| `selectZonal` | Desplegable / Combo | Zonal / Región | Filtrar las obras por demarcación geográfica regional. |
| `selectHasItemPlan` | Campo de Texto | Código Itemplan | Búsqueda directa por el código único de obra de 10 dígitos. |
| `selectEstado` | Desplegable / Combo | Estado PO | Filtrar registros por condición de PO (`RECHAZADO`). |
| `selectMesEjec` | Desplegable / Combo | Mes de Programación | Filtrar por el mes proyectado de ejecución. |
| `selectArea` | Desplegable / Combo | Área / Estación | Filtrar por especialidad técnica o área de trabajo. |
| `btnCotizacion` | Botón de Acción | Ver Cotización VR | Abre la modal `/getCotizacionPtr` para revisar el sustento económico. |
| `btnEditPTR` | Botón de Acción | Editar PTR | Enlaza al sub-flujo [`edicion_ptr_planta_interna.md`](edicion_ptr_planta_interna.md). |
| `btnDetallePI` | Botón de Acción | Detalle Itemplan | Enlaza al sub-flujo [`detalle_itemplan_planta_interna.md`](detalle_itemplan_planta_interna.md). |

### 9.3.2 Campos y Datos de Negocio (Grilla de N Columnas Reales `/bandejaRechazados`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código PTR | Texto Alfanumérico | Identificador único de la Posición de Trabajo (PO). |
| `2` | Código Itemplan | Texto Alfanumérico | Código maestro de la obra en Planta Interna. |
| `3` | Subproyecto | Texto Descriptivo | Denominación del subproyecto de infraestructura asociado. |
| `4` | Zonal | Texto Descriptivo | Demarcación regional u operativa donde se ubica el sitio. |
| `5` | Empresa Colaboradora | Texto Descriptivo | Nombre de la contrata o EECC encargada de los trabajos. |
| `6` | Área / Especialidad | Texto Descriptivo | Estación o área técnica involucrada en la partida. |
| `7` | Estado PO | Texto Descriptivo | Condición operativa de la PTR (`RECHAZADO`). |
| `8` | Mes Programado | Texto Descriptivo | Mes estimado para la ejecución física y cierre. |
| `9` | Valor Mano de Obra (MO) | Moneda Numérico | Monto total valorizado en Soles por mano de obra. |
| `10` | Valor Materiales | Moneda Numérico | Monto total de kits de materiales o componentes. |
| `11` | Monto Total PTR | Moneda Numérico | Suma económica total valorizada de MO más Materiales. |
| `12` | Orden de Compra / Solicitud | Texto Alfanumérico | Referencia de la Solicitud y Orden de Compra emitida ante SAP ERP. |

---
#### 9.9.4 Alineación a Lineamientos CoE y Consideraciones Técnicas

1. **Gobernanza y Permisos RBAC:**
   - Acceso a la bandeja `/bandejaRechazados` bajo **Permiso DB 103** (`Bandeja PO Rechazadas`).
   - La navegación hacia la edición `/editPtrPI` evalúa de forma independiente el **Permiso DB 60** (`Librería Editar PIN`).
   - La navegación hacia el detalle `/detallePI` evalúa de forma independiente el **Permiso DB 56** (`Librería Detalle PIN`).

---
#### 9.9.5 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración del flujo oficial modular de Bandeja de PO Rechazadas PIN. |