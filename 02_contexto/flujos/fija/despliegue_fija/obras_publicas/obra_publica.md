---
flow_id: "FL-FIJ-RT-OBRA_PUBLICA"
name: "Flujo Oficial de Gestión de Obras de Obra Pública"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/obrapublica"
controller: "controllers/cf_plan_obra/C_gestion_obra_publica.php"
view: "vf_plan_obra/v_gestion_obra_publica.php"
model: "mf_plan_obra/M_gestion_obra_publica.php"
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
# Flujo Oficial de Gestión de Obras de Obra Pública

> **Identificador del Flujo:** `FL-FIJ-RT-OBRA_PUBLICA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plan_obra/C_gestion_obra_publica.php`  
> **Permiso ID:** `100` | **Ruta:** `/obrapublica`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Gestión de Obras de Obra Pública** (`/obrapublica`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plan_obra/C_gestion_obra_publica.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/obrapublica` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/obrapublica)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plan_obra/C_gestion_obra_publica.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_gestion_obra_publica.php) |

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
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Acceder a la Consola Principal del Módulo"]
    
    act_init --> act_filter["Ingresar Criterios de Selección y Filtros de Búsqueda"]
    act_filter --> act_query["Consultar Registros en Repositorio de Datos"]
    act_query --> act_render["Desplegar Grilla Tabulada de Expedientes"]
    
    act_render --> gw_eval{"❓ ¿Usuario Selecciona Acción Operativa en Consola?"}
    
    gw_eval -- "Procesar / Confirmar Solicitud" --> act_proc["Ejecutar makeHTLMTablaCotizacion en Pantalla"]
    act_proc --> act_ok["Actualizar Estado de Tramitación y Confirmar Transacción BD"]
    act_ok --> end_ok["🔴 Transacción Completada y Registrada"]
    
    gw_eval -- "Rechazar / Observar Expediente" --> act_rej["Ingresar Motivo de Rechazo en Modal"]
    act_rej --> act_err["Registrar Notificación de Observación"]
    act_err --> end_rej["🔴 Expediente Rechazado o Devuelto"]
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

    U->>FE: 1. Navega a /obrapublica e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plan_obra/C_gestion_obra_publica.php` y modelo `mf_plan_obra/M_gestion_obra_publica.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/obrapublica)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FLUJO-FIJ-OBRA-PUBLICA`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Fuente Oficial:** `MANUAL OPERATIVO DEL PROCESO DE GESTIÓN DE OBRAS DE OBRA PUBLICA (Versión 1.0)`

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.1 Objetivo y Alcance

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.1.1 Objetivo
Flujo de alta complejidad para interferencias y reubicaciones por megaproyectos viales del Estado (Metro, autopistas, puentes). Implementa estructura DESACOPLADA: el Itemplan Madre financia exclusivamente los expedientes de diseño de alta ingeniería (partidas 11000-0, 11001-9, 11002-7), mientras que los Itemplans Hijos ejecutan y liquidan las partidas físicas de obra (MO y MAT) en los tramos afectados.

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.1.2 Alcance
Aplica transversalmente a los equipos de **Gestión de Red de Integratel**, **Empresas Colaboradoras (EECC)**, **Gestión Económica (GETEC)**, **Firmantes Autorizados (TDP y EECC)** y las plataformas tecnológicas **HubLean**, **Site Inventory** y **SAP ERP**.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_madre ["Itemplan Madre: Financiamiento de Diseño de Alta Complejidad"]
        start_op["🟢 Requerimiento Obra Pública / MTC"]
        act_reg_madre["📋 Registro Itemplan Madre (Diseño)"]
        act_cot_diseno["📋 Cotización de Partidas de Diseño:<br>• 11000-0: Elaboración de Expediente Técnico<br>• 11001-9: Estudio de Suelos y Topografía<br>• 11002-7: Permisos Especiales de Vía"]
        st_madre_oc["🏷️ Madre: PDT. OC (OC de Diseño)"]
        act_getec_oc_diseno["📋 GETEC: Creación OC de Diseño"]
        st_madre_obra["🏷️ Madre: EN OBRA (Elaboración de Ingeniería)"]
        act_aprobar_diseno["📋 Aprobación de Expediente por MTC / Entidad Pública"]
        st_madre_cert["🏷️ Madre: CERTIFICADO (Liquidación de Diseño)"]
    end

    subgraph sub_hijos ["Itemplans Hijos: Ejecución Física de Obra (Tramos 1..N)"]
        act_crear_hijos["📋 Generación de Itemplans Hijos por Tramo Físico"]
        act_cot_obra["📋 Cotización de Partidas Físicas (MO y MAT)"]
        st_hijo_oc["🏷️ Hijos: PDT. OC (OCs de Obra Física)"]
        act_getec_oc_obra["📋 GETEC: Creación OCs de Obra"]
        st_hijo_obra["🏷️ Hijos: EN OBRA (Tendido y Reubicación)"]
        act_liquidar_hijo["📋 Liquidación Física por Tramo"]
        st_hijo_terminado["🏷️ Hijos: TERMINADO"]
        act_cert_hijo["📋 Certificación de Obra Física"]
        st_hijo_cert["🏷️ Hijos: CERTIFICADO"]
    end

    %% Secuencia Desacoplada
    start_op --> act_reg_madre
    act_reg_madre --> act_cot_diseno
    act_cot_diseno --> st_madre_oc
    st_madre_oc --> act_getec_oc_diseno
    act_getec_oc_diseno --> st_madre_obra
    st_madre_obra --> act_aprobar_diseno
    act_aprobar_diseno --> st_madre_cert

    %% Disparo de Obras Hijas tras Aprobación del Diseño
    act_aprobar_diseno -.->|Expediente Aprobado habilita Obras Físicas| act_crear_hijos
    act_crear_hijos --> act_cot_obra
    act_cot_obra --> st_hijo_oc
    st_hijo_oc --> act_getec_oc_obra
    act_getec_oc_obra --> st_hijo_obra
    st_hijo_obra --> act_liquidar_hijo
    act_liquidar_hijo --> st_hijo_terminado
    st_hijo_terminado --> act_cert_hijo
    act_cert_hijo --> st_hijo_cert
    st_hijo_cert --> end_node["🔴 Fin Obra Pública"]
```

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola UI / Frontend (Angular)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK)

    U->>UI: 1. Solicita transacción u operación de Gestión de Obras de Obra Pública
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.3 Matriz de Estados y Transiciones Operativas

| # | Estado Origen | Evento Disparador | Estado Destino | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `MADRE: REGISTRADO` | Gestor registra Madre e imputa partidas 11000-0/1/2 | `MADRE: PDT. OC` | Cotización de diseño de ingeniería (`RN-FIJ-018`) |
| 2 | `MADRE: EN OBRA` | Consultora elabora planos y MTC aprueba | `MADRE: CERTIFICADO` | Aprobación formal del expediente de interferencia |
| 3 | `EXPEDIENTE APROBADO` | Disparo de Itemplans Hijos por tramo | `HIJOS: PDT. OC` | Cotización de obras físicas de desvío y tendido |
| 4 | `HIJOS: EN OBRA` | EECC ejecuta reubicación en vía | `HIJOS: PRE-LIQUIDADO` | Liquidación de partidas MO y MAT |
| 5 | `HIJOS: TERMINADO` | Firmas y validación por tramo | `HIJOS: CERTIFICADO` | Certificación independiente de obras físicas |

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Ministerio de Transportes (MTC) / Concesionarios Viales:** Aprobación de expedientes de interferencia.
- **GETEC / SAP ERP:** Imputación presupuestal diferenciada (Madre = Capex Diseño, Hijos = Capex Obra Civil).
- **AWS MSK:** Tópicos `fija.obra_publica.diseno_aprobado`, `fija.obra_publica.hijo_creado`, `fija.obra_publica.certificado`.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.6 Procedimiento de Clonación de IP Hijo (`PDF 21` / `Cartilla OO.PP`)

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.1 Objetivo y Condiciones
Permite a los Gestores TDP de Obras Públicas disgregar un `Itemplan Hijo` en dos cuando se requiere particionar los trabajos en curso en un determinado tramo.
- **Condición de Estado:** La opción **"Clonar IP"** está disponible únicamente mientras el IP Hijo se encuentra entre los estados **`Diseño`** u **`Obras`**.

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.2 Parámetros de la Encuesta de Clonación
1. **`¿REQUIERE DE OT DE SIROPE?`**:
   - **Marcado:** El IP Hijo mantiene la validación de la OT Sirope en Datos Permanentes para continuar su flujo.
   - **Desmarcado:** No requiere dicha validación.
2. **`¿SOLO OBRA CIVIL?`**:
   - **Marcado:** En el IP Hijo se ejecutan únicamente los trabajos de Obra Civil (`PO MO OC`), conservando sus POs. Las demás POs de las estaciones trabajadas que no contengan obra civil migran al **`IP CLON`**.
   - **Selección Manual:** Permite desmarcar POs específicas para derivarlas al `IP CLON` mientras las seleccionadas permanecen en el Hijo.

##### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.6.3 Consulta y Trazabilidad de Clonación
En la grilla de `Gestión Obra`, el sistema identifica la relación mediante:
- Campo **`ITEM CLONADO`**: Permite buscar el IP clon mediante el código del IP Hijo.
- Columna **`CLON`**: Indicador boolean de obra clonada.
- Columna **`IP CLONADO`**: Muestra el código de origen desde el cual se originó la partición.

---
###### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Flujo Oficial de Gestión de Obras de Obra Pública (/obrapublica)"] --> act_init["Invocación C_gestion_obra_publica.php -> index()"]
    
    act_init --> act_query["Consultar Datos e Historial en Modelo Backend"]
    act_query --> act_render["Cargar Consola de Vista v_gestion_obra_publica.php"]
    
    act_render --> gw_eval{"❓ ¿Usuario Aprueba o Solicita Recotización?"}
    
    gw_eval -- "Confirmar / Procesar" --> act_proc["Registrar Transacción de Negocio makeHTLMTablaCotizacion()"]
    act_proc --> act_ok["Ejecutar trans_commit() en BD"]
    act_ok --> end_ok["🔴 Operación Exitosa"]
    
    gw_eval -- "Rechazar / Cancelar" --> act_rej["Registrar Transacción de Negocio Motivo de Rechazo"]
    act_rej --> act_err["Registrar Log de Observación"]
    act_err --> end_rej["🔴 Registro Cancelado"]
```

## 9.9.7 Reglas de Negocio Vinculadas

Las validaciones y transiciones de este flujo están estrictamente gobernadas por las reglas del dominio en:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-FIJ-010` a `RN-FIJ-020`).
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md) (Glosario y Mensajes `MSG-FIJ-XXX`).