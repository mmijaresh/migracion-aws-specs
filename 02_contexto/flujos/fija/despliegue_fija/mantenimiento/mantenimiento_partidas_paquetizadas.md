---
flow_id: "FL-FIJ-RT-MANTENIMIENTO_PARTIDAS_PAQUETIZADAS"
name: "Mantenimiento Partidas Paquetizadas"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/mantenimientopartidaspaquetizadas"
controller: "controllers/cf_pqt_mantenimiento/C_proyecto.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-027"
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
# Mantenimiento Partidas Paquetizadas

> **Identificador del Flujo:** `FL-FIJ-RT-MANTENIMIENTO_PARTIDAS_PAQUETIZADAS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_mantenimiento/C_proyecto.php`  
> **Permiso ID:** `100` | **Ruta:** `/mantenimientopartidaspaquetizadas`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Mantenimiento Partidas Paquetizadas** (`/mantenimientopartidaspaquetizadas`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_mantenimiento/C_proyecto.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/mantenimientopartidaspaquetizadas` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/mantenimientopartidaspaquetizadas)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_mantenimiento/C_proyecto.php) |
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
    subgraph sub_gestor ["Actor: Gestor de Ingeniería / Administrador"]
        start_node["🟢 Inicio: Acceso a Mantenimiento Partidas PQT"]
        btn_consultar["🔍 Clic 'CONSULTAR' / Filtrado Reactivo"]
        btn_nuevo["➕ Clic 'NUEVO' (Apertura Modal)"]
        form_modal["📝 Seleccionar Partida PQT, Tipo Preciario, Estación y Módulo"]
        btn_guardar["💾 Clic 'Aceptar' (Guardar Asignación)"]
        btn_eliminar["🗑️ Clic 'Eliminar' (Modal Confirmación)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_rbac{"🔐 ¿Sesión y Permiso RBAC Válidos?<br>(RN-GLO-001)"}
        proc_grilla["📊 Desplegar Grilla con 7 Columnas y Acciones"]
        val_duplicado{"❓ ¿Combinación PQT+Estación+Preciario Duplicada?<br>(RN-FIJ-051)"}
        err_duplicado["⚠️ Error: Combinación Duplicada (MSG-ERR-051)"]
        proc_save["⚙️ Guardar Relación en Catálogo Maestro"]
        
        val_uso{"❓ ¿Partida en Uso por Obras Activas?<br>(RN-FIJ-052)"}
        err_uso["⚠️ Error: Eliminación Bloqueada por Uso (MSG-ERR-052)"]
        proc_delete["⚙️ Dar de Baja Partida Paquetizada x Estación"]
        
        end_node["🔴 Fin Operación Mantenimiento"]
    end

    start_node --> val_rbac
    val_rbac -- "No Autorizado" --> err_auth["🔴 Acceso Denegado (MSG-ERR-001)"]
    val_rbac -- "Autorizado" --> btn_consultar
    btn_consultar --> proc_grilla
    
    proc_grilla --> btn_nuevo
    btn_nuevo --> form_modal
    form_modal --> btn_guardar
    btn_guardar --> val_duplicado
    
    val_duplicado -- "Duplicado" --> err_duplicado
    err_duplicado --> form_modal
    
    val_duplicado -- "Válido" --> proc_save
    proc_save --> proc_grilla
    
    proc_grilla --> btn_eliminar
    btn_eliminar --> val_uso
    
    val_uso -- "En Uso" --> err_uso
    err_uso --> proc_grilla
    
    val_uso -- "Sin Uso" --> proc_delete
    proc_delete --> proc_grilla
    proc_grilla --> end_node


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

    U->>FE: 1. Navega a /mantenimientopartidaspaquetizadas e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_mantenimiento/C_proyecto.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/mantenimientopartidaspaquetizadas)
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

> **Identificador del Flujo:** `FLUJO-FIJ-MANT-PARTIDAS-PQT`  
> **Dominio de Negocio:** `fija` (Mantenimiento de Preciarios)  
> **Sistema Orquestador:** `HubLean`  
> **Épica Madre:** `HL-133`  
> **Cobertura de Historias:** `HU-FIJ-027`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-051`, `RN-FIJ-052`

---
#### 9.9.1 Objetivo y Alcance del Proceso

### 9.1.1 Objetivo
Establecer la especificación funcional y operativa oficial para el **Mantenimiento del Catálogo Maestro de Partidas Paquetizadas x Estación y Tipo Preciario**, que gobierna la matriz de equivalencias entre las partidas de baremo PQT, las estaciones técnicas (`FO`, `COAXIAL`, `DC`, `UM`), los tipos de preciario (`CELADOR`, `EMPALMADOR FO`, `EMPALMADOR COAXIAL`, `CANALIZADOR OC`, `PLANTA EXTERNA`, `PLANTA INTERNA`, `INTEGRAL`, etc.) y los módulos de aplicación operativa (`DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`).

### 9.1.2 Alcance
Aplica transversalmente a los **Gestores de Ingeniería**, **Administradores de Preciarios** y **Gestores GETEC** para la creación, actualización, consulta y baja de partidas paquetizadas que alimentan los motores de cotización y valorización de obras en Red Fija.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Fase Operativa
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Gestor de Ingeniería | Administrador Preciarios | Gestor GETEC | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Catálogo** | **A / R** | **R** | C | **C** (DataTable) |
| **2. Apertura de Modal de Asignación** | **A / R** | **R** | I | **A** (Carga Combos) |
| **3. Selección de Partida PQT, Preciario y Estación** | **A / R** | **R** | C | **C** (Validación Duplicados) |
| **4. Guardado y Persistencia Transaccional** | I | I | **A / R** | **A** (Validación RN-FIJ-051) |
| **5. Eliminación de Partida Paquetizada** | I | I | **A / R** | **A** (Control RN-FIJ-052) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales del dominio Red Fija:

| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Ingeniería | `ID: 92 - GESTOR DE OBRA` / `ID: 41 - GESTOR` | **A / R** | `fija:preciario:read`, `fija:preciario:write` |
| `sub_admin` | Administrador Preciarios | `ID: 1 - ADMINISTRADOR DE SISTEMA` | **R / A** | `fija:preciario:manage` |
| `sub_hublean` | HubLean (Sistema Core) | `Sistema Core` | **A (C.U.)** | `fija:preciario:validate` |

---
#### 9.9.2 Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor de Ingeniería / Administrador"]
        start_node["🟢 Inicio: Acceso a Mantenimiento Partidas PQT"]
        btn_consultar["🔍 Clic 'CONSULTAR' / Filtrado Reactivo"]
        btn_nuevo["➕ Clic 'NUEVO' (Apertura Modal)"]
        form_modal["📝 Seleccionar Partida PQT, Tipo Preciario, Estación y Módulo"]
        btn_guardar["💾 Clic 'Aceptar' (Guardar Asignación)"]
        btn_eliminar["🗑️ Clic 'Eliminar' (Modal Confirmación)"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_rbac{"🔐 ¿Sesión y Permiso RBAC Válidos?<br>(RN-GLO-001)"}
        proc_grilla["📊 Desplegar Grilla con 7 Columnas y Acciones"]
        val_duplicado{"❓ ¿Combinación PQT+Estación+Preciario Duplicada?<br>(RN-FIJ-051)"}
        err_duplicado["⚠️ Error: Combinación Duplicada (MSG-ERR-051)"]
        proc_save["⚙️ Guardar Relación en Catálogo Maestro"]
        
        val_uso{"❓ ¿Partida en Uso por Obras Activas?<br>(RN-FIJ-052)"}
        err_uso["⚠️ Error: Eliminación Bloqueada por Uso (MSG-ERR-052)"]
        proc_delete["⚙️ Dar de Baja Partida Paquetizada x Estación"]
        
        end_node["🔴 Fin Operación Mantenimiento"]
    end

    start_node --> val_rbac
    val_rbac -- "No Autorizado" --> err_auth["🔴 Acceso Denegado (MSG-ERR-001)"]
    val_rbac -- "Autorizado" --> btn_consultar
    btn_consultar --> proc_grilla
    
    proc_grilla --> btn_nuevo
    btn_nuevo --> form_modal
    form_modal --> btn_guardar
    btn_guardar --> val_duplicado
    
    val_duplicado -- "Duplicado" --> err_duplicado
    err_duplicado --> form_modal
    
    val_duplicado -- "Válido" --> proc_save
    proc_save --> proc_grilla
    
    proc_grilla --> btn_eliminar
    btn_eliminar --> val_uso
    
    val_uso -- "En Uso" --> err_uso
    err_uso --> proc_grilla
    
    val_uso -- "Sin Uso" --> proc_delete
    proc_delete --> proc_grilla
    proc_grilla --> end_node
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Ingeniería / Administrador
    participant UI as Consola Partidas Paquetizadas (UI)
    participant CORE as HubLean Core Service (Spring Boot 3)
    participant BD as PostgreSQL Aurora Serverless v2

    U->>UI: 1. Accede al módulo y solicita registrar nueva partida PQT x Estación
    UI->>CORE: 2. Carga combos relacionales (Partidas PQT, Preciarios, Estaciones)
    CORE->>BD: 3. Consulta catálogos maestros en PostgreSQL
    BD-->>CORE: 4. Retorna listas de opciones activas
    CORE-->>UI: 5. Despliega modal "Partidas Paquetizadas x Estación"
    
    U->>UI: 6. Selecciona opciones y hace clic en [Aceptar]
    UI->>CORE: 7. Transmite DTO con Bearer JWT
    CORE->>CORE: 8. Valida univalencia de asignación (RN-FIJ-051)
    CORE->>BD: 9. Persiste la tupla relacional en catálogo maestro
    BD-->>CORE: 10. Confirma transacción exitosa
    CORE-->>UI: 11. Retorna HTTP 200 OK y notificación MSG-SUC-051
    UI-->>U: 12. Refresca la grilla de resultados con la nueva asignación
```

---
#### 9.9.3 Matriz de Estados, Atributos de Negocio y Transiciones

### 9.3.1 Desglose Operativo de Módulo y Modales

1. **Filtros de Cabecera:** Búsqueda en vivo (`Buscar registros...`), selector de filas por página (`10`, `25`, `50`, `100`), botón `[CONSULTAR]` y botón `[NUEVO]`.
2. **Grilla Principal:** Muestra 7 columnas de datos (`NRO`, `CÓDIGO`, `PARTIDA`, `DESCRIPCIÓN`, `TIPO PRECIARIO`, `ESTACIÓN`, `ACCIONES`).
3. **Modal "Partidas Paquetizadas x Estación":** Formulario de captura con selectores relacionales de Partida PQT, Tipo Preciario, Estación y Radio Group de Módulos (`DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL`).
4. **Modal de Confirmación de Borrado:** Diálogo de alerta para confirmación de baja lógica de la partida.

### 9.3.2 Matriz de Atributos Funcionales de Interfaz por Estado
| Atributo / Campo de Negocio | Tipo de Dato Funcional | Requerido | Visible en Estado | Editable por Actor | Regla / Validación Vinculada |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Código Partida PQT** | Alfanumérico (15) | **Sí** | Grilla / Modal | Administrador | `RN-FIJ-001` (Formato `PQT-XXXX`) |
| **Descripción Partida** | Texto Libre (150) | **Sí** | Grilla / Modal | Administrador | Nombre descriptivo de la partida |
| **Tipo Preciario** | Dropdown Selector | **Sí** | Grilla / Modal | Administrador | Catálogo oficial de preciarios (`CELADOR`, `EMPALMADOR FO`, etc.) |
| **Estación Técnica** | Dropdown Selector | **Sí** | Grilla / Modal | Administrador | Estaciones activas del dominio Red Fija (`FO`, `COAXIAL`, `DC`, etc.) |
| **Módulo de Aplicación** | Radio Group | **Sí** | Modal | Administrador | Módulos: `DISEÑO`, `LICENCIA`, `TENDIDO/EMPALMADOR`, `FUENTE/ENERGÍA`, `INTEGRAL` |

### 9.3.3 Acciones UI y Eventos Disparadores por Estado
| Estado Actual | Acción / Botón Disparador UI | Actor Autorizado | Estado Destino | Evento de Dominio Publicado |
| :--- | :--- | :--- | :--- | :--- |
| `NUEVA_ASIGNACION` | Botón `[NUEVO]` | Gestor Ingeniería | `MODAL_ABIERTO` | `fija.preciario.modal_abierto` |
| `MODAL_ABIERTO` | Botón `[Aceptar]` | Gestor Ingeniería | `CATALOGO_ACTUALIZADO` | `fija.preciario.relacion_guardada` |
| `GRILLA_CARGADA` | Botón `[Eliminar]` | Gestor GETEC | `CONFIRMACION_BORRADO` | `fija.preciario.borrado_solicitado` |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos
| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar registrar combinación PQT+Estación+Preciario existente. | Bloquea guardado y emite alerta de duplicidad. | `MSG-ERR-051` |
| `EXC-02` | Intentar eliminar una partida en uso por obras en ejecución. | Deniega el borrado preservando la integridad histórica. | `MSG-ERR-052` |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **Motor de Cotización y POs (HubLean Core):** Lectura síncrona del catálogo de partidas paquetizadas para calcular montos de mano de obra y materiales.
- **GETEC / SAP ERP:** Sincronización de partidas de preciario homologadas para generación de Solicitudes de OC.
- **AWS MSK (Kafka):** Publicación de eventos de dominio (`fija.preciario.relacion_guardada.v1`).

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y restricciones operativas se rigen por:
* Glosario de Reglas SSOT: [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md) (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-051`, `RN-FIJ-052`).
* Glosario de Permisos Fija: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).