---
flow_id: "FL-FIJ-RT-BANDEJA_SOLICITUD_HABILITACION_PRESUPUESTAL_MADRE"
name: "Flujo Oficial de Bandeja de Solicitud de Habilitación Presupuestal (IP Madre)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejasolicitudhabilitacionpresupuestalmadre"
controller: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php"
view: "vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php"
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
# Flujo Oficial de Bandeja de Solicitud de Habilitación Presupuestal (IP Madre)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_SOLICITUD_HABILITACION_PRESUPUESTAL_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejasolicitudhabilitacionpresupuestalmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Solicitud de Habilitación Presupuestal (IP Madre)** (`/bandejasolicitudhabilitacionpresupuestalmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejasolicitudhabilitacionpresupuestalmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejasolicitudhabilitacionpresupuestalmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php) |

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
    subgraph sub_ingreso ["1. Solicitud Presupuestal de IP Madre"]
        start_node["🟢 Inicio: Itemplan Madre Registrado en Fase de Habilitación"]
        nav_bandeja["🖥️ Acceso a Bandeja de Habilitación Presupuestal (/bansolhabpre)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 406 (Bandeja Habilitación Presupuestal)?"}
        filtros_bandeja["🔍 Filtrar por Solicitud, Itemplan Madre o Estado (/filtrartablasolhabpresumadre)"]
    end

    subgraph sub_gestion ["2. Evaluación y Asignación de PEP1"]
        act_modal_g["📝 Clic en Gestionar Solicitud (/gestionarsolhabpresumadre)"]
        input_pep["📥 Ingresar Código de PEP1 y Comentario de Gestión"]
        act_modal_l["💾 Clic en Liquidar Habilitación (/liquisolhabpresumadre)"]
        save_db["⚙️ Asignar PEP1 a solicitud_habilitacion_presupuestal y Actualizar IP Madre"]
    end

    subgraph sub_fin ["3. Integración SAP ERP"]
        disparo_oc["⚙️ Disparo Automático: Solicitud de Creación de Orden de Compra (OC SAP)"]
        end_ok["🔴 Fin: Presupuesto Habilitado y Solicitud OC Emitida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_modal_g
    act_modal_g --> input_pep
    input_pep --> act_modal_l
    act_modal_l --> save_db
    save_db --> disparo_oc
    disparo_oc --> end_ok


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

    U->>FE: 1. Navega a /bandejasolicitudhabilitacionpresupuestalmadre e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejasolicitudhabilitacionpresupuestalmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-HAB-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `406` (`O. Publicas | Bandeja de Habilitacion Presupuestal`)  
> **Ruta de Acceso Web Principal:** `/bansolhabpre`  
> **Transacción de Filtros:** `/filtrartablasolhabpresumadre`  
> **Transacción de Gestión / Asignación PEP1:** `/gestionarsolhabpresumadre`  
> **Transacción de Liquidación de Habilitación:** `/liquisolhabpresumadre`  
> **Vista Física Integrada:** `vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Controlador de Negocio:** `c_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_bandeja_solicitud_habilitacion_presupuestal_madre.php, vista v_bandeja_solicitud_habilitacion_presupuestal_madre.php y Permiso DB 406)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Solicitud de Habilitación Presupuestal de Itemplan Madre (Obras Públicas)**.

Este proceso administra la asignación de la **Elemento PEP (PEP1)** a un Itemplan Madre con la finalidad de habilitar la bolsa presupuestal requerida y desencadenar la generación de la Solicitud de Creación de Orden de Compra (OC) ante SAP ERP.

Permite a los gestores de control estratégico y presupuestal:
1. Inspeccionar la bandeja de solicitudes de habilitación presupuestal enviadas para Itemplans Madre de Obras Públicas mediante la ruta `/bansolhabpre` y la transacción `/filtrartablasolhabpresumadre`.
2. Asignar el código de PEP1 y registrar observaciones de gestión mediante `/gestionarsolhabpresumadre`.
3. Liquidar la solicitud presupuestal mediante `/liquisolhabpresumadre`, vinculando la Solicitud OC a la bolsa presupuestal aprobada.

### 9.1.2 Alcance
Aplica a los **Gestores GETEC**, **Controladores de Plan Estratégica**, **Jefes de Territorio Ingeniería de Obras Públicas** y **Gestores de Certificación** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Habilitación Presupuestal IP Madre (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Solicitud Presupuestal de IP Madre"]
        start_node["🟢 Inicio: Itemplan Madre Registrado en Fase de Habilitación"]
        nav_bandeja["🖥️ Acceso a Bandeja de Habilitación Presupuestal (/bansolhabpre)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 406 (Bandeja Habilitación Presupuestal)?"}
        filtros_bandeja["🔍 Filtrar por Solicitud, Itemplan Madre o Estado (/filtrartablasolhabpresumadre)"]
    end

    subgraph sub_gestion ["2. Evaluación y Asignación de PEP1"]
        act_modal_g["📝 Clic en Gestionar Solicitud (/gestionarsolhabpresumadre)"]
        input_pep["📥 Ingresar Código de PEP1 y Comentario de Gestión"]
        act_modal_l["💾 Clic en Liquidar Habilitación (/liquisolhabpresumadre)"]
        save_db["⚙️ Asignar PEP1 a solicitud_habilitacion_presupuestal y Actualizar IP Madre"]
    end

    subgraph sub_fin ["3. Integración SAP ERP"]
        disparo_oc["⚙️ Disparo Automático: Solicitud de Creación de Orden de Compra (OC SAP)"]
        end_ok["🔴 Fin: Presupuesto Habilitado y Solicitud OC Emitida"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_modal_g
    act_modal_g --> input_pep
    input_pep --> act_modal_l
    act_modal_l --> save_db
    save_db --> disparo_oc
    disparo_oc --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Gestión Presupuestal (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Presupuestal / Territorio OO.PP.
    participant UI_Bandeja as Vista Habilitación Presupuestal (/bansolhabpre)
    participant Controller as Controlador C_bandeja_solicitud_habilitacion_presupuestal_madre
    participant Model as Modelo M_bandeja_sol_habilitacion_presupuestal
    participant SAP as SAP ERP / Módulo Solicitudes OC

    Gestor->>UI_Bandeja: Filtrar solicitudes de habilitación
    UI_Bandeja->>Controller: Solicitar grilla de solicitudes (/filtrartablasolhabpresumadre)
    Controller->>Model: Consultar IP Madre, CUI, costo estimado y estado de solicitud
    Model-->>Controller: Devolver registros de habilitación presupuestal
    Controller-->>UI_Bandeja: Desplegar grilla de gestión
    
    Gestor->>UI_Bandeja: Clic en Gestionar Solicitud
    Gestor->>UI_Bandeja: Ingresar PEP1 asignada y comentario
    UI_Bandeja->>Controller: Invocación POST /gestionarsolhabpresumadre
    Controller->>Model: Persistir PEP1 y comentario de gestión
    
    Gestor->>UI_Bandeja: Clic en Liquidar Habilitación
    UI_Bandeja->>Controller: Invocación POST /liquisolhabpresumadre
    Controller->>Model: Actualizar estado de solicitud a ATENDIDO
    Controller->>SAP: Iniciar generación de Solicitud OC para IP Madre
    SAP-->>Controller: Devolver confirmación de Solicitud OC
    Controller-->>UI_Bandeja: Notificar habilitación presupuestal exitosa
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/bansolhabpre`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `txtSolicitud` | Campo de Texto | Código de Solicitud | Filtrado directo por código de solicitud de habilitación (`SHP-XXXX-XX-XXXXX`). |
| `txtItemplan` | Campo de Texto | Código Itemplan Madre | Búsqueda por el código maestro del Itemplan Madre (`M-XX-XX-XXX`). |
| `selectEstado` | Desplegable / Combo | Estado Solicitud | Filtrar por condición de solicitud (Pendiente, Gestionado, Atendido). |
| `contTabla` | Panel / Grilla Principal | Grilla de Solicitudes | Despliega los Itemplans Madre pendientes de habilitación presupuestal. |
| `modalGestion` | Modal Informativa | Gestionar Solicitud | Ventana para registrar comentarios y pre-asignar la Elemento PEP. |
| `pep1` | Campo de Entrada Texto | Código PEP1 | Control para ingresar la Elemento PEP1 oficial asignada por finanzas. |
| `modalLiquidacion` | Modal de Confirmación | Liquidar Habilitación | Confirma la atención final mediante `/liquisolhabpresumadre`. |

### 9.3.2 Campos y Datos de Negocio (Grilla `/bansolhabpre`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código Solicitud | Texto Alfanumérico | Identificador único de la solicitud de habilitación presupuestal. |
| `2` | Itemplan Madre | Texto Alfanumérico | Código maestro de la obra pública madre. |
| `3` | Código CUI | Texto Alfanumérico | Código Único de Inversión del proyecto del Estado (si aplica). |
| `4` | Nombre Obra Madre | Texto Descriptivo | Título oficial de la obra pública o proyecto municipal/estatal. |
| `5` | Subproyecto | Texto Descriptivo | Línea o modalidad de infraestructura de Obras Públicas. |
| `6` | Prioridad | Texto Descriptivo | Indicador de prioridad operacional (SI / NO). |
| `7` | Costo Estimado | Moneda Numérico | Valorización presupuestal estimada para la ejecución del IP Madre. |
| `8` | Carta Pedido | Archivo / Enlace PDF | Documento oficial de la entidad pública solicitante. |
| `9` | Elemento PEP1 | Texto Alfanumérico | Código presupuestal PEP1 asignado para la emisión de la OC. |
| `10` | Estado Solicitud | Texto Descriptivo | Estado actual de la habilitación (Pendiente, Atendido, Rechazado). |

### 9.3.3 Escenarios de Excepción y Mensajes de Control

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 406 accede a la ruta `/bansolhabpre`. | El sistema rechaza el acceso a la bandeja presupuestal. | `ERR_ACCESO_DENAGADO` |
| `EXC-002` | Intento de liquidar habilitación sin ingresar la Elemento PEP1. | El sistema exige la especificación obligatoria de la PEP1 antes de generar la Solicitud OC. | `ERR_PEP1_REQUERIDO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Solicitud de Habilitación Presupuestal IP Madre. |