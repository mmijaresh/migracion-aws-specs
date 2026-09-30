---
flow_id: "FL-FIJ-RT-BANDEJA_VALIDACION_ITEMPLAN_MADRE"
name: "Flujo Oficial de Bandeja de Validación de Itemplan Madre (Obras Públicas)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/bandejavalidacionitemplanmadre"
controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
view: "vf_plantaInterna/V_bandeja_validacion.php"
model: "mf_itemplan_madre/M_bandeja_validacion.php"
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
# Flujo Oficial de Bandeja de Validación de Itemplan Madre (Obras Públicas)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJA_VALIDACION_ITEMPLAN_MADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plantaInterna/C_bandeja_validacion.php`  
> **Permiso ID:** `100` | **Ruta:** `/bandejavalidacionitemplanmadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Validación de Itemplan Madre (Obras Públicas)** (`/bandejavalidacionitemplanmadre`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plantaInterna/C_bandeja_validacion.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejavalidacionitemplanmadre` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejavalidacionitemplanmadre)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plantaInterna/C_bandeja_validacion.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plantaInterna/V_bandeja_validacion.php) |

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
    subgraph sub_ingreso ["1. Recepción para Validación Técnica"]
        start_node["🟢 Inicio: Expediente de Diseño IP Madre Presentado"]
        nav_bandeja["🖥️ Acceso a Bandeja de Validación IP Madre (/banimadrevali)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 299 (Bandeja Validación IP Madre)?"}
        load_grid["📊 Cargar Grilla de Obras Pendientes de Dictamen Técnico"]
    end

    subgraph sub_evaluacion ["2. Dictamen de Validación"]
        dec_dictamen{"¿Cuál es el resultado de la evaluación técnica?"}
        act_aprob["✅ Aprobar Expediente de Diseño de IP Madre"]
        act_rechazo["❌ Rechazar / Observar Expediente de Diseño"]
        st_aprobado["🏷️ Estado IP Madre: DISEÑO APROBADO (Habilita Avance)"]
        st_observado["🏷️ Estado IP Madre: OBSERVADO (Deriva a Bandeja /banimadreobs)"]
    end

    subgraph sub_fin ["3. Conclusión de Dictamen"]
        end_ok["🔴 Fin: Dictamen de Validación Registrado"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| load_grid
    chk_rbac -->|No| end_ok

    load_grid --> dec_dictamen
    dec_dictamen -->|Aprobar| act_aprob
    dec_dictamen -->|Rechazar| act_rechazo

    act_aprob --> st_aprobado
    st_aprobado --> end_ok

    act_rechazo --> st_observado
    st_observado --> end_ok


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

    U->>FE: 1. Navega a /bandejavalidacionitemplanmadre e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plantaInterna/C_bandeja_validacion.php` y modelo `mf_itemplan_madre/M_bandeja_validacion.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejavalidacionitemplanmadre)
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

> **Identificador del Flujo:** `FLUJO-FIJ-VAL-MADRE`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Permiso de Sistema:** Permiso DB `299` (`O. Publicas | Bandeja Validacion de IP madre`)  
> **Ruta de Acceso Web Principal:** `/banimadrevali`  
> **Controlador de Negocio:** `banimadrevali.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador físico banimadrevali.php y Permiso DB 299)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la especificación operacional estandarizada para la **Bandeja de Validación de Itemplan Madre (Obras Públicas)**.

Este proceso administra la revisión técnica, evaluación del expediente de diseño y dictamen de aprobación o rechazo sobre las propuestas presentadas para los Itemplans Madre.

Permite a los validadores de Integratel y supervisores de ingeniería:
1. Consultar el listado de Itemplans Madre pendientes de revisión técnica en `/banimadrevali`.
2. Inspeccionar la coherencia de la solución técnica, planos y factibilidad de la obra pública madre.
3. Emitir el dictamen de aprobación (que habilita el avance hacia la pre-liquidación o certificación) o rechazo/observación (que transiciona la obra hacia la Bandeja de Observación `/banimadreobs`).

### 9.1.2 Alcance
Aplica a los **Gestores de Obra**, **Gestores OO.PP.**, **Jefes de Territorio Ingeniería** y **Auditores de Calidad** autorizados en la plataforma HubLean.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Validación IP Madre (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Recepción para Validación Técnica"]
        start_node["🟢 Inicio: Expediente de Diseño IP Madre Presentado"]
        nav_bandeja["🖥️ Acceso a Bandeja de Validación IP Madre (/banimadrevali)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 299 (Bandeja Validación IP Madre)?"}
        load_grid["📊 Cargar Grilla de Obras Pendientes de Dictamen Técnico"]
    end

    subgraph sub_evaluacion ["2. Dictamen de Validación"]
        dec_dictamen{"¿Cuál es el resultado de la evaluación técnica?"}
        act_aprob["✅ Aprobar Expediente de Diseño de IP Madre"]
        act_rechazo["❌ Rechazar / Observar Expediente de Diseño"]
        st_aprobado["🏷️ Estado IP Madre: DISEÑO APROBADO (Habilita Avance)"]
        st_observado["🏷️ Estado IP Madre: OBSERVADO (Deriva a Bandeja /banimadreobs)"]
    end

    subgraph sub_fin ["3. Conclusión de Dictamen"]
        end_ok["🔴 Fin: Dictamen de Validación Registrado"]
    end

    start_node --> nav_bandeja
    nav_bandeja --> chk_rbac
    chk_rbac -->|Sí| load_grid
    chk_rbac -->|No| end_ok

    load_grid --> dec_dictamen
    dec_dictamen -->|Aprobar| act_aprob
    dec_dictamen -->|Rechazar| act_rechazo

    act_aprob --> st_aprobado
    st_aprobado --> end_ok

    act_rechazo --> st_observado
    st_observado --> end_ok
```

---
#### 9.9.3 Especificación Detallada de Componentes e Interfaz de Usuario (`/banimadrevali`)

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `contTabla` | Panel / Grilla | Obras Pendientes de Validación | Presenta el listado de Itemplans Madre a ser evaluados. |
| `btnAprobar` | Botón de Acción | Aprobar Diseño | Confirma la validez técnica del diseño presentado. |
| `btnRechazar` | Botón de Acción | Observar / Devolver | Registra la objeción técnica y deriva la obra a la bandeja de observaciones. |

### 9.3.2 Escenarios de Excepción

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-001` | Usuario sin Permiso DB 299 accede a la ruta `/banimadrevali`. | El sistema rechaza el acceso a la bandeja de validación. | `ERR_ACCESO_DENAGADO` |

---
#### 9.9.4 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración de la especificación oficial del flujo de Bandeja de Validación de Itemplan Madre. |