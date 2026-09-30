---
flow_id: "FL-FIJ-RT-BANDEJA_OBSERVACION_ITEMPLAN_MADRE"
name: "Flujo Oficial de Bandeja de Observación de Itemplan Madre (Obras Públicas)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejaobservacionitemplanmadre"
controller: "controllers/cf_itemplan_madre/C_bandeja_observacion.php"
view: "vf_itemaplan_madre/v_bandeja_observacion.php"
model: "mf_itemplan_madre/M_bandeja_observacion.php"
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
# Flujo Oficial de Bandeja de Observación de Itemplan Madre (Obras Públicas)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_OBSERVACION_ITEMPLAN_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemplan_madre/C_bandeja_observacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejaobservacionitemplanmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Observación de Itemplan Madre (Obras Públicas)** (`/bandejaobservacionitemplanmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemplan_madre/C_bandeja_observacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaobservacionitemplanmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaobservacionitemplanmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemplan_madre/C_bandeja_observacion.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemaplan_madre/v_bandeja_observacion.php) |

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
    subgraph sub_ingreso ["1. Recepción de Obra Observada"]
        start_node["🟢 Inicio: Itemplan Madre / Hijo Observado en Validación"]
        nav_bandeja["🖥️ Acceso a Bandeja Observación IP Madre (/banimadreobs)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 300 (Bandeja Observación IP Madre)?"}
        filtros_bandeja["🔍 Filtrar por Itemplan Madre Observado (/busqitemplamadreconobs)"]
    end

    subgraph sub_inspeccion ["2. Inspección de Causa de Rechazo"]
        act_lst_obs["📋 Consultar Lista de Hijos Observados (/lstitemplanhijoobs)"]
        modal_obs["🏢 Despliegue de Modal con Detalle de Motivos de Rechazo"]
    end

    subgraph sub_subsanacion ["3. Registro de Subsanación"]
        act_itobs["📝 Ingresar Comentario de Subsanación Técnica (/itobs)"]
        save_db["⚙️ Actualizar Estado de Observación y Reenviar a Validación"]
        end_ok["🔴 Fin: Subsanación Registrada y Reenviada a Validación"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_lst_obs
    act_lst_obs --> modal_obs
    modal_obs --> act_itobs
    act_itobs --> save_db
    save_db --> end_ok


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

    U->>FE: 1. Navega a /bandejaobservacionitemplanmadre e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_itemplan_madre/C_bandeja_observacion.php` y modelo `mf_itemplan_madre/M_bandeja_observacion.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaobservacionitemplanmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-OBS-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `300` (`O. Publicas | Bandeja Observacion de IP madre`)  
> **Ruta de Acceso Web Principal:** `/banimadreobs`  
> **Transacción de Búsqueda IP Observados:** `/busqitemplamadreconobs`  
> **Transacción de Listado Hijos Observados:** `/lstitemplanhijoobs`  
> **Transacción de Subsanación de Observación:** `/itobs`  
> **Vista Física Integrada:** `vf_itemaplan_madre/v_bandeja_observacion.php`  
> **Controlador de Negocio:** `c_bandeja_observacion.php` y `M_bandeja_observacion.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico c_bandeja_observacion.php, vista v_bandeja_observacion.php y Permiso DB 300)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Observación de Itemplan Madre (Obras Públicas)**.

Este proceso administra el flujo de devolución, subsanación y corrección de motivaciones de rechazo sobre los Itemplans Madre e Itemplans Hijos que fueron observados durante las etapas de ingeniería, diseño o validación técnica.

Permite a los gestores y contratas de diseño:
1. Consultar la bandeja de obras observadas mediante la ruta `/banimadreobs` y el filtrado `/busqitemplamadreconobs`.
2. Inspeccionar el detalle específico de los Itemplans Hijos que presentan observaciones activas ejecutando `/lstitemplanhijoobs`.
3. Registrar los comentarios de subsanación técnica y actualizar el estado mediante la transacción `/itobs`.

### 9.1.2 Alcance
Aplica a los **Gestores de Diseño**, **Empresas Colaboradoras de Diseño (EECC Diseñadoras)**, **Gestores OO.PP.** y **Soporte Técnico de Ingeniería** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Observación IP Madre (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Recepción de Obra Observada"]
        start_node["🟢 Inicio: Itemplan Madre / Hijo Observado en Validación"]
        nav_bandeja["🖥️ Acceso a Bandeja Observación IP Madre (/banimadreobs)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 300 (Bandeja Observación IP Madre)?"}
        filtros_bandeja["🔍 Filtrar por Itemplan Madre Observado (/busqitemplamadreconobs)"]
    end

    subgraph sub_inspeccion ["2. Inspección de Causa de Rechazo"]
        act_lst_obs["📋 Consultar Lista de Hijos Observados (/lstitemplanhijoobs)"]
        modal_obs["🏢 Despliegue de Modal con Detalle de Motivos de Rechazo"]
    end

    subgraph sub_subsanacion ["3. Registro de Subsanación"]
        act_itobs["📝 Ingresar Comentario de Subsanación Técnica (/itobs)"]
        save_db["⚙️ Actualizar Estado de Observación y Reenviar a Validación"]
        end_ok["🔴 Fin: Subsanación Registrada y Reenviada a Validación"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| filtros_bandeja
    chk_rbac -->|No| end_ok

    filtros_bandeja --> act_lst_obs
    act_lst_obs --> modal_obs
    modal_obs --> act_itobs
    act_itobs --> save_db
    save_db --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Subsanación (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as EECC Diseño / Gestor OO.PP.
    participant UI_Bandeja as Vista Observación IP Madre (/banimadreobs)
    participant Controller as Controlador C_bandeja_observacion
    participant Model as Modelo M_bandeja_observacion

    Contrata->>UI_Bandeja: Filtrar por código de Itemplan Madre
    UI_Bandeja->>Controller: Invocación POST /busqitemplamadreconobs
    Controller->>Model: Consultar IP Madre con estado de observación activo
    Model-->>Controller: Devolver expediente observado
    Controller-->>UI_Bandeja: Desplegar grilla de obras observadas
    
    Contrata->>UI_Bandeja: Clic en Ver Hijos Observados
    UI_Bandeja->>Controller: Invocación POST /lstitemplanhijoobs
    Controller->>Model: Consultar motivos de rechazo por cada obra hija
    Model-->>Controller: Devolver lista de observaciones registradas
    Controller-->>UI_Bandeja: Desplegar modal interactiva de observaciones
    
    Contrata->>UI_Bandeja: Ingresar sustento de subsanación
    UI_Bandeja->>Controller: Invocación POST /itobs (itemPlan, textComentario)
    Controller->>Model: Actualizar estado a SUBSANADO
    Model-->>Controller: Confirmar actualización
    Controller-->>UI_Bandeja: Notificar subsanación exitosa
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/banimadreobs`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `inputItemplanMadre` | Campo de Texto | Código Itemplan Madre | Búsqueda directa por el código maestro `M-XX-XX-XXX`. |
| `contTablaItems` | Grilla Principal | BANDEJA DE ITEMPLAN HIJOS OBSERVADOS | Grilla principal de obras con observaciones activas. |
| `modalItemplanHijos` | Modal Informativa | Detalle de Observaciones | Despliega los motivos de rechazo devueltos por `/lstitemplanhijoobs`. |
| `textComentario` | Área de Texto | Sustento de Subsanación | Control para redactar el sustento de corrección para `/itobs`. |

### 9.3.2 Campos y Datos de Negocio (Grilla `/banimadreobs`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `1` | Código Itemplan Madre | Texto Alfanumérico | Identificador maestro de la obra pública madre. |
| `2` | Proyecto / Subproyecto | Texto Descriptivo | Proyecto y subproyecto técnico de OO.PP. |
| `3` | Nombre Obra Madre | Texto Descriptivo | Título o denominación oficial de la obra. |
| `4` | Empresa Colaboradora | Texto Descriptivo | Contrata de diseño responsable de la subsanación. |
| `5` | Motivo de Observación | Texto Descriptivo | Causal o motivo de devolución registrado por validación. |
| `6` | Prioridad | Texto Descriptivo | Clasificación de prioridad operacional. |

### 9.3.3 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 300 accede a la ruta `/banimadreobs`. | El sistema deniega el acceso a la bandeja de observaciones. | `ERR_ACCESO_DENAGADO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Observación de Itemplan Madre. |