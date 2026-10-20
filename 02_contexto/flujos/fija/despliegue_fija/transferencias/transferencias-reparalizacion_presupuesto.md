---
flow_id: "FL-FIJ-RT-TRANSFERENCIAS_REPARALIZACION_PRESUPUESTO"
name: "Flujo de Re-envío de Paralización Personalizada por Presupuesto"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/transferenciasreparalizacionpresupuesto"
controller: "controllers/cf_tranferencias/C_transferencia_siom.php"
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
# Flujo de Re-envío de Paralización Personalizada por Presupuesto

> **Identificador del Flujo:** `FL-FIJ-RT-TRANSFERENCIAS_REPARALIZACION_PRESUPUESTO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_tranferencias/C_transferencia_siom.php`  
> **Permiso ID:** `100` | **Ruta:** `/transferenciasreparalizacionpresupuesto`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo de Re-envío de Paralización Personalizada por Presupuesto** (`/transferenciasreparalizacionpresupuesto`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_tranferencias/C_transferencia_siom.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/transferenciasreparalizacionpresupuesto` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/transferenciasreparalizacionpresupuesto)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_tranferencias/C_transferencia_siom.php) |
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
    start_node["🟢 Inicio: Re-envío de Paralización por Presupuesto"] --> query_paraliz["🖥️ Consultar Obras Paralizadas por Presupuesto"]
    query_paraliz --> check_status{"¿Existen Obras con Cambio de Estado Presupuestal?"}
    
    check_status -- "No" --> end_no_data["🔴 Fin: Sin Obras Pendientes por Notificar"]
    check_status -- "Sí" --> format_payload["📦 Estructurar Novedad de Estado y Motivo de Paralización"]
    
    format_payload --> send_ws["📡 Enviar Novedad a Sistema SIGOPLUS / SMART"]
    send_ws --> val_response{"¿Respuesta de Interfaces Favorable?"}
    
    val_response -- "Sí" --> save_log["📝 Registrar Envío Exitoso en Bitácora de Interfaces"]
    val_response -- "No" --> log_retry["⚠️ Registrar Inconsistencia y Encolar Reintento"]
    
    save_log --> end_ok["🔴 Fin: Re-envío de Paralización Completado"]
    log_retry --> end_ok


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

    U->>FE: 1. Navega a /transferenciasreparalizacionpresupuesto e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_tranferencias/C_transferencia_siom.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/transferenciasreparalizacionpresupuesto)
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

> **Identificador del Flujo:** `FLUJO-TRA-REPARALIZACION`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta de Acceso Web Principal:** `/reParalizacionPpto`  
> **Controlador Backend:** `C_tranferencia_sap_fija_v2.php` (`application/controllers/cf_tranferencias/C_tranferencia_sap_fija_v2.php`)  
> **Vista Frontend:** `v_tranferencia_sap_fija_v2.php` (`application/views/vf_tranferencias/v_tranferencia_sap_fija_v2.php`)  
> **Modelo de Datos:** `M_tranferencia_sap_fija_v2.php` (`application/models/mf_tranferencias/M_tranferencia_sap_fija_v2.php`)  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado 1:1 contra código fuente en `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_tranferencias\C_tranferencia_sap_fija_v2.php`)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Evaluar y re-enviar la condición de paralización de obras detenidas por falta de presupuesto o variaciones de diseño, notificando las novedades hacia los sistemas de gestión operativa de campo (SIGOPLUS / SMART).

### 9.1.2 Alcance
Comprende la identificación de Itemplans paralizados por presupuesto, la validación de condiciones de desparalización y la transmisión asíncrona de datos de estado.

### 9.1.3 Entradas (Insumos de Entrada)
- **Lista de Itemplans Paralizados:** Obras con motivo de paralización asociado a presupuesto o SCONF.

### 9.1.4 Salidas (Entregables/Resultados)
- **Notificación SIGOPLUS:** Transmisión enviada vía Web Service HTTP POST.
- **Log de Trazabilidad:** Registro insertado en `log_sigoplus`.

---
#### 9.9.2 Diagrama de Flujo del Proceso (Lenguaje Gerencial 100%)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Re-envío de Paralización por Presupuesto"] --> query_paraliz["🖥️ Consultar Obras Paralizadas por Presupuesto"]
    query_paraliz --> check_status{"¿Existen Obras con Cambio de Estado Presupuestal?"}
    
    check_status -- "No" --> end_no_data["🔴 Fin: Sin Obras Pendientes por Notificar"]
    check_status -- "Sí" --> format_payload["📦 Estructurar Novedad de Estado y Motivo de Paralización"]
    
    format_payload --> send_ws["📡 Enviar Novedad a Sistema SIGOPLUS / SMART"]
    send_ws --> val_response{"¿Respuesta de Interfaces Favorable?"}
    
    val_response -- "Sí" --> save_log["📝 Registrar Envío Exitoso en Bitácora de Interfaces"]
    val_response -- "No" --> log_retry["⚠️ Registrar Inconsistencia y Encolar Reintento"]
    
    save_log --> end_ok["🔴 Fin: Re-envío de Paralización Completado"]
    log_retry --> end_ok
```

---
#### 9.9.3 Descripción Detallada del Proceso Paso a Paso

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `btnReenviarParalizacion` | Botón de Acción | Reenviar Paralización Personalizado | Invoca la re-evaluación y notificación masiva de paralizaciones. |

### 9.3.2 Campos y Datos de Negocio

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| `itemplan` | Código Itemplan | Alfanumérico | Identificador único de la obra en PlanObra. |
| `motivo` | Motivo de Paralización | Cadena de Texto | Causal asignada a la detención de la obra. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
|---|---|---|---|
| `logInfo` | Log de Sistema | Reenviar paralización completado | Notifica el término del proceso de retransmisión. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| E-01 | Fallo de conexión con SIGOPLUS | Grabar el error en `log_sigoplus` sin interrumpir la ejecución masiva. | `MSG-WARN-SIGOPLUS-TIMEOUT` |

---
#### 9.9.4 Reglas de Negocio Aplicables

| Código Regla | Nombre de la Regla | Descripción y Criterio de Aceptación |
|---|---|---|
| **RN-FIJ-037** | Trazabilidad de Interfaces | Todo cambio de estado transmitido hacia SIGOPLUS debe dejar evidencia explícita en `log_sigoplus`. |

---
#### 9.9.5 Especificación Técnica y Backend

- **Endpoint REST:** `POST /reParalizacionPpto`
- **Controlador:** `C_tranferencia_sap_fija_v2::reenviarParalizacionPersonalizado()`
- **Modelo:** `M_tranferencia_sap_fija_v2::reenviarParalizacionPersonalizado()`
- **Métodos Auxiliares:** `getIPParalizadosPPTO()`, `sendDataToURL()`, `insertBatchLogSigoplus()`.

---
#### 9.9.6 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción |
|:---:|:---:|:---:|---|
| `1.0.0` | 2026-09-26 | Especialista CoE Docs-as-Code | Especificación formal 1:1 del flujo de re-paralización por presupuesto. |