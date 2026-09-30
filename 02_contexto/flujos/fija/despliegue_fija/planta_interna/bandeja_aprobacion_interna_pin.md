---
flow_id: "FL-FIJ-RT-BANDEJA_APROBACION_INTERNA_PIN"
name: "Flujo Oficial de Bandeja de Aprobación Interna (PIN) y Dictamen de Cotización"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejaaprobacioninternapin"
controller: "controllers/cf_plantaInterna/C_aprobacion_interna.php"
view: "vf_plantaInterna/V_aprobacion_interna.php"
model: "mf_plantaInterna/M_aprobacion_interna.php"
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
# Flujo Oficial de Bandeja de Aprobación Interna (PIN) y Dictamen de Cotización

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_APROBACION_INTERNA_PIN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_aprobacion_interna.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejaaprobacioninternapin`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Aprobación Interna (PIN) y Dictamen de Cotización** (`/bandejaaprobacioninternapin`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_aprobacion_interna.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaaprobacioninternapin` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaaprobacioninternapin)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_aprobacion_interna.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plantaInterna/V_aprobacion_interna.php) |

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
    subgraph sub_ingreso ["1. Consulta de Cotización Presentada"]
        start_node["🟢 Inicio: Cotización Registrada por EECC PIN"]
        nav_bandeja["🖥️ Acceso a Bandeja de Aprobación Interna (/aprobinterna)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 59 (Bandeja Aprobación - PIN)?"}
        filtros_bandeja["🔍 Filtrar por Subproyecto, EECC, Zonal, Itemplan o Mes (/getdatatableinterna)"]
    end

    subgraph sub_evaluacion ["2. Inspección del Sustento Económico VR"]
        act_modal_cotiz["📄 Consultar Cotización / VR (/getcotizacionptr)"]
        modal_cotiz["📋 Despliegue de Modal Interactiva con Partidas, Baremos y Costos MO/MAT"]
        dec_dictamen{"¿Qué dictamen emite el gestor?"}
    end

    subgraph sub_dictamen ["3. Procesamiento de Dictamen y Disparo OC"]
        dec_tipo_obra{"¿Tipo de Obra?"}
        
        act_aprob_std["✅ Aprobación Obra Estándar (/asiggrafointerna - estado 1)"]
        act_aprob_may["✅ Aprobación Obra Mayorista / OPEX (/aprobarinternomayorista)"]
        act_rechazo["❌ Rechazo de Cotización (/asiggrafointerna - estado 2)"]
        
        disparo_oc["⚙️ Disparo Automático: Generación de Solicitud de Orden de Compra (OC SAP)"]
        st_rechazado["🏷️ Estado PO: RECHAZADO (Deriva a Bandeja de PO Rechazadas)"]
    end

    subgraph sub_fin ["4. Finalización de Gestión"]
        end_ok["🔴 Fin: Dictamen Procesado Exitosamente"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_modal_cotiz
    act_modal_cotiz --> modal_cotiz
    modal_cotiz --> dec_dictamen

    dec_dictamen -->|Aprobar Cotización| dec_tipo_obra
    dec_dictamen -->|Rechazar Cotización| act_rechazo

    dec_tipo_obra -->|Estándar| act_aprob_std
    dec_tipo_obra -->|Mayorista / OPEX| act_aprob_may

    act_aprob_std --> disparo_oc
    act_aprob_may --> disparo_oc
    disparo_oc --> end_ok

    act_rechazo --> st_rechazado
    st_rechazado --> end_ok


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

    U->>FE: 1. Navega a /bandejaaprobacioninternapin e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_aprobacion_interna.php` y modelo `mf_plantaInterna/M_aprobacion_interna.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaaprobacioninternapin)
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

> **Identificador del Flujo:** `FLUJO-FIJ-APROB-PIN`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `59` (`Planta Interna | Bandeja Aprobación - PIN`)  
> **Ruta de Acceso Web Principal:** `/aprobinterna`  
> **Transacción de Filtros:** `/getdatatableinterna`  
> **Consulta Modal de Cotización VR:** `/getcotizacionptr`  
> **Transacción de Aprobación / Rechazo Standard:** `/asiggrafointerna`  
> **Transacción de Aprobación Mayorista / OPEX:** `/aprobarinternomayorista`  
> **Vista Física Integrada:** `vf_plantaInterna/V_aprobacion_interna.php`  
> **Controlador de Negocio:** `c_aprobacion_interna.php` y `M_aprobacion_interna.php`  
> **Sub-Flujos Reutilizables Vinculados:**  
>   - 🔗 [Edición y Recotización de Partidas PTR PIN](edicion_ptr_planta_interna.md) (`FLUJO-FIJ-EDIT-PTR-PIN`)  
>   - 🔗 [Consola de Detalle Itemplan PIN](detalle_itemplan_planta_interna.md) (`FLUJO-FIJ-DETALLE-PIN`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_aprobacion_interna.php, vista V_aprobacion_interna.php y Permiso DB 59)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Aprobación Interna de Cotizaciones de Planta Interna (PIN)**.

Este proceso administra la evaluación, validación económica, dictamen de aprobación o rechazo y **disparo automático de Solicitud de Creación de Orden de Compra (OC CAPEX / OPEX)** sobre las cotizaciones presentadas por las Empresas Colaboradoras para obras de Planta Interna.

Permite a los gestores autorizados:
1. Inspeccionar las cotizaciones de obras registradas mediante la ruta `/aprobinterna` y el filtrado `/getdatatableinterna`.
2. Consultar el sustento económico detallado de la PTR (baremos, costo de mano de obra y materiales) mediante la modal interactiva `/getcotizacionptr`.
3. Ejecutar el dictamen de aprobación o rechazo mediante la transacción `/asiggrafointerna` (para obras estándar) o `/aprobarinternomayorista` (para proyectos de la línea Mayorista / OPEX con imputación de CECO y Cuenta Contable).
4. La aprobación en esta etapa transiciona la cotización al estado `APROBADO` y desencadena la emisión de la Solicitud de Orden de Compra ante SAP ERP.

### 9.1.2 Alcance
Aplica a los **Gestores Integratel**, **Validadores PQT**, **Supervisores de Calidad** y **Gestores GETEC** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Aprobación Interna PIN (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Consulta de Cotización Presentada"]
        start_node["🟢 Inicio: Cotización Registrada por EECC PIN"]
        nav_bandeja["🖥️ Acceso a Bandeja de Aprobación Interna (/aprobinterna)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 59 (Bandeja Aprobación - PIN)?"}
        filtros_bandeja["🔍 Filtrar por Subproyecto, EECC, Zonal, Itemplan o Mes (/getdatatableinterna)"]
    end

    subgraph sub_evaluacion ["2. Inspección del Sustento Económico VR"]
        act_modal_cotiz["📄 Consultar Cotización / VR (/getcotizacionptr)"]
        modal_cotiz["📋 Despliegue de Modal Interactiva con Partidas, Baremos y Costos MO/MAT"]
        dec_dictamen{"¿Qué dictamen emite el gestor?"}
    end

    subgraph sub_dictamen ["3. Procesamiento de Dictamen y Disparo OC"]
        dec_tipo_obra{"¿Tipo de Obra?"}
        
        act_aprob_std["✅ Aprobación Obra Estándar (/asiggrafointerna - estado 1)"]
        act_aprob_may["✅ Aprobación Obra Mayorista / OPEX (/aprobarinternomayorista)"]
        act_rechazo["❌ Rechazo de Cotización (/asiggrafointerna - estado 2)"]
        
        disparo_oc["⚙️ Disparo Automático: Generación de Solicitud de Orden de Compra (OC SAP)"]
        st_rechazado["🏷️ Estado PO: RECHAZADO (Deriva a Bandeja de PO Rechazadas)"]
    end

    subgraph sub_fin ["4. Finalización de Gestión"]
        end_ok["🔴 Fin: Dictamen Procesado Exitosamente"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_modal_cotiz
    act_modal_cotiz --> modal_cotiz
    modal_cotiz --> dec_dictamen

    dec_dictamen -->|Aprobar Cotización| dec_tipo_obra
    dec_dictamen -->|Rechazar Cotización| act_rechazo

    dec_tipo_obra -->|Estándar| act_aprob_std
    dec_tipo_obra -->|Mayorista / OPEX| act_aprob_may

    act_aprob_std --> disparo_oc
    act_aprob_may --> disparo_oc
    disparo_oc --> end_ok

    act_rechazo --> st_rechazado
    st_rechazado --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Evaluación y Aprobación (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel / Validador PQT
    participant UI_Bandeja as Vista Aprobación PIN (/aprobinterna)
    participant Controller as Controlador C_aprobacion_interna
    participant Model as Modelo M_aprobacion_interna
    participant SAP as SAP ERP / Módulo Solicitudes OC

    Gestor->>UI_Bandeja: Filtrar y seleccionar cotización de obra PIN
    UI_Bandeja->>Controller: Solicitar datos de tabla (/getdatatableinterna)
    Controller-->>UI_Bandeja: Devolver registros en cotización
    
    Gestor->>UI_Bandeja: Clic en Consultar Cotización
    UI_Bandeja->>Controller: Invocación POST /getcotizacionptr (ptr, itemplan)
    Controller->>Model: Consultar partidas, baremos y total valorizado
    Model-->>Controller: Devolver estructura de la VR / Cotización
    Controller-->>UI_Bandeja: Desplegar modal interactiva de cotización
    
    alt Dictamen: Aprobar Cotización (Obra Estándar)
        Gestor->>UI_Bandeja: Clic en Aprobar Cotización
        UI_Bandeja->>Controller: Transmitir /asiggrafointerna (estado=1)
        Controller->>Model: Actualizar estado de PO a APROBADO
        Controller->>SAP: Iniciar generación de Solicitud de Orden de Compra (OC)
        SAP-->>Controller: Devolver código de Solicitud OC
        Controller-->>UI_Bandeja: Confirmar aprobación y generación de OC
    else Dictamen: Aprobar Cotización (Obra Mayorista / OPEX)
        Gestor->>UI_Bandeja: Clic en Aprobar Mayorista (Ingresar CECO / Cuenta / PEP)
        UI_Bandeja->>Controller: Transmitir /aprobarinternomayorista
        Controller->>Model: Imputar datos presupuestales OPEX
        Controller->>SAP: Generar Solicitud OC OPEX
        SAP-->>Controller: Confirmar registro de Solicitud OC OPEX
        Controller-->>UI_Bandeja: Confirmar aprobación mayorista
    else Dictamen: Rechazar Cotización
        Gestor->>UI_Bandeja: Clic en Rechazar Cotización
        UI_Bandeja->>Controller: Transmitir /asiggrafointerna (estado=2)
        Controller->>Model: Actualizar estado de PO a RECHAZADO
        Controller-->>UI_Bandeja: Confirmar rechazo y derivar a Bandeja de PO Rechazadas
    end
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/aprobinterna`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `selectSubProy` | Desplegable / Combo | SubProyecto | Filtrar las cotizaciones por línea de subproyecto PIN. |
| `selectEECC` | Desplegable / Combo | Empresa Colaboradora | Filtrar por la contrata responsable de la propuesta económica. |
| `selectZonal` | Desplegable / Combo | Zonal / Región | Filtrar las obras por su demarcación geográfica regional. |
| `selectHasItemPlan` | Campo de Texto | Código Itemplan | Búsqueda directa por el código único de obra de 10 dígitos. |
| `selectEstado` | Desplegable / Combo | Estado PO | Filtrar registros según su condición actual en evaluación. |
| `selectMesEjec` | Desplegable / Combo | Mes de Programación | Filtrar por el mes proyectado de ejecución. |
| `contTabla` | Panel / Grilla Principal | LIBERAR SOLICITUD | Grilla de obras en cotización pendientes de dictamen. |
| `modalVR` | Modal Informativa | Cotización / VR | Despliega los detalles devueltos por `/getcotizacionptr`. |
| `asignarGrafoInterna(1)` | Botón de Acción | Aprobar Cotización | Ejecuta la aprobación estándar `/asiggrafointerna` con `estado=1`. |
| `asignarGrafoInterna(2)` | Botón de Acción | Rechazar Cotización | Ejecuta el rechazo `/asiggrafointerna` con `estado=2`. |
| `aprobarInternoMayorista` | Botón / Formulario | Aprobar Mayorista | Ejecuta `/aprobarinternomayorista` ingresando CECO, Cuenta y PEP. |

### 9.3.2 Campos y Datos de Negocio (Grilla `/aprobinterna`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código PTR / PO | Texto Alfanumérico | Identificador único de la Posición de Trabajo de Mano de Obra. |
| `2` | Código Itemplan | Texto Alfanumérico | Código maestro de la obra registrada en Planta Interna. |
| `3` | Subproyecto | Texto Descriptivo | Denominación del subproyecto técnico asociado. |
| `4` | Zonal | Texto Descriptivo | Demarcación regional u operativa de la obra. |
| `5` | Empresa Colaboradora | Texto Descriptivo | Nombre de la contrata o EECC emisora de la cotización. |
| `6` | Área / Especialidad | Texto Descriptivo | Área técnica involucrada en la cotización. |
| `7` | Valor Mano de Obra (MO) | Moneda Numérico | Monto total cotizado en Soles por concepto de mano de obra. |
| `8` | Valor Materiales | Moneda Numérico | Monto total de kits de materiales asociados. |
| `9` | Costo Total Cotizado | Moneda Numérico | Suma económica total valorizada (Mano de Obra + Materiales). |
| `10` | Disparador Solicitud OC | Acción de Negocio | La aprobación genera automáticamente la Solicitud de Orden de Compra ante SAP ERP. |

### 9.3.3 Escenarios de Excepción y Mensajes de Control

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 59 accede a la ruta `/aprobinterna`. | El sistema deniega el acceso a la bandeja de aprobación. | `ERR_ACCESO_DENAGADO` |
| `EXC-002` | Intento de aprobar cotización sin presupuesto disponible en cuenta OPEX / CECO. | El sistema bloquea el registro de la Solicitud OC y notifica falta de saldo presupuestal. | `ERR_SIN_PRESUPUESTO_OPEX` |

---
#### 9.9.4 Alineación a Lineamientos CoE y Consideraciones Técnicas

1. **Gobernanza y Permisos RBAC:**
   - Acceso a la bandeja `/aprobinterna` bajo el **Permiso DB 59** (`Bandeja Aprobación - PIN`).
   - La derivación a `/detallePI` exige la evaluación independiente del **Permiso DB 56** (`Librería Detalle PIN`).

2. **Disparo de Solicitudes de Orden de Compra (OC):**
   - Este proceso constituye uno de los **disparadores oficiales de Solicitudes de Orden de Compra en Red Fija**, generando el registro formal ante SAP ERP al concretar la aprobación.

---
#### 9.9.5 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Aprobación Interna PIN. |