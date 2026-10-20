---
flow_id: "FL-FIJ-RT-REGISTRO_INDIVIDUAL_ITEMPLAN"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/registroindividualitemplan"
controller: "controllers/cf_itemfault/C_registro.php"
view: "vf_itemfault/v_registro.php"
model: "mf_itemfault/M_registro.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92"
  - "JEFE DE OBRA EECC (ID: 91"
  - "VALIDADOR PQT (ID: 51"
  - "GESTOR VR (ID: 78"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# 

> **Identificador del Flujo:** `FL-FIJ-RT-REGISTRO_INDIVIDUAL_ITEMPLAN`  
> **Dominio de Negocio:** `fija` (Red Fija  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/registroindividualitemplan`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/registroindividualitemplan`, gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR** autorizados para interactuar con la ruta `/registroindividualitemplan` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md.*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado:

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92 | JEFE DE OBRA EECC (ID: 91 | VALIDADOR PQT (ID: 51 | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/registroindividualitemplan** | **A / R** | C | I | **C** (Valida Permiso 100 |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemfault/C_registro.php |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemfault/v_registro.php |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Ingresa al Formulario de Registro Individual"]
        act_sel_modo{"❓ Determinar Modalidad de Registro"}
        act_modo_zonal["🏢 Acceso Consola Registro Zonal<br/>Modo Restringido por Central MDF"]
        act_modo_nozonal["🔓 Acceso Consola Registro No Zonal<br/>Modo Asignación Libre Contrata"]
        act_form["📋 Carga del Formulario de Registro de Obra"]
        act_sel_fase["📅 Seleccionar Fase Anual"]
        act_sel_proyecto["🔽 Seleccionar Proyecto Elegible<br/>Excluye gerencias no autorizadas RN-FIJ-034"]
        act_sel_subproy["🔽 Seleccionar Subproyecto Paquetizado<br/>Cascada reactiva desde Proyecto"]
        act_coordenadas["📍 Ingresar Coordenadas Geográficas<br/>Entrada directa o Pin en Mapa Interactivo"]
        act_sel_central["🏢 Seleccionar Central MDF<br/>Por nombre, código o cercanía en Mapa"]
        act_eecc_eval{"❓ Evaluación Asignación Contrata"}
        act_eecc_read["🔒 Contrata Bloqueada en Solo Lectura<br/>Fijada inmutablemente por Central MDF"]
        act_eecc_edit["🔓 Selector Contrata Editable<br/>Permite reasignar libremente contrata homologada"]
        act_fecha["📅 Seleccionar Fecha de Inicio Programada<br/>Cálculo automático de Fecha Prevista SLA"]
        act_datos_comp["📝 Completar Indicador, Nombre de Obra y Distribuidora Eléctrica"]
        act_val_form{"❓ Validaciones de Formulario en Pantalla"}
        act_submit["✅ Confirmar y Enviar Registro de Obra"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador"]
        val_rbac{"🔐 Validación de Sesión y Permiso de Registro<br/>RN-GLO-002"}
        val_maint{"❓ Módulo en Modo Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo de Pantalla: Notificación Mantenimiento"]
        proc_catalogos["⚙️ Carga de Catálogos Iniciales:\nProyectos Elegibles, Centrales, Fases, Empresas Eléctricas"]
        proc_cascade_sp["⚙️ Filtrado Reactivo: Obtener Subproyectos Activos"]
        proc_factor["⚙️ Evaluación de Factor de Medición (RN-FIJ-036:\nRutas / Líneas / Cotizaciones / Estándar"]
        proc_cascade_cen["⚙️ Resolución Determinística:\nCentral → Zonal + Contrata Natural + Jefatura Operativa"]
        val_cupo{"❓ Cupo disponible en Fase Anual?<br/>RN-FIJ-023 Preventivo"}
        blk_cupo["🔴 Inhabilitación Preventiva del Botón Guardar<br/>Notificación de Cupo Agotado"]
        val_geo{"❓ Coordenadas dentro del Límite Territorial Perú?<br/>RN-FIJ-035"}
        blk_geo["🔴 Rechazo de Registro:\nCoordenadas Fuera de Límite Nacional"]
        proc_correlativo["⚙️ Generación de Código Único Itemplan<br/>Formato Correlativo por Zonal y Proyecto"]
        proc_trans["🔒 Registro Atómico en Base de Datos:\nCreación Obra + Detalle Extendido"]
        proc_log_zona["📝 Registrar Auditoría de Modalidad:\nIndicador de Zona Activo/Inactivo"]
        proc_po_auto["⚙️ Disparar Automatización Post-Alta:\nGenerar POs y Solicitud de Orden de Compra"]
        proc_ok["✅ Obra Registrada Exitosamente"]
        end_ok["🔴 Fin: Registro de Itemplan Concluido"]
    end

    start_node --> val_rbac
    val_rbac -->|"Sin Permiso"| end_denied["🔴 Acceso Denegado"]
    val_rbac -->|"Autorizado"| val_maint
    val_maint -->|"Activo"| blk_maint
    val_maint -->|"Inactivo"| act_sel_modo
    act_sel_modo -->|"Parámetro Zonal Activo"| act_modo_zonal
    act_sel_modo -->|"Parámetro Zonal Inactivo"| act_modo_nozonal
    act_modo_zonal --> proc_catalogos
    act_modo_nozonal --> proc_catalogos
    proc_catalogos --> act_form
    act_form --> act_sel_fase
    act_sel_fase --> act_sel_proyecto
    act_sel_proyecto --> proc_cascade_sp
    proc_cascade_sp --> act_sel_subproy
    act_sel_subproy --> proc_factor
    proc_factor --> val_cupo
    val_cupo -->|"Cupo Agotado"| blk_cupo
    val_cupo -->|"Cupo Disponible"| act_coordenadas
    act_coordenadas --> act_sel_central
    act_sel_central --> proc_cascade_cen
    proc_cascade_cen --> act_eecc_eval
    act_eecc_eval -->|"Modalidad Zonal"| act_eecc_read
    act_eecc_eval -->|"Modalidad No Zonal"| act_eecc_edit
    act_eecc_read --> act_fecha
    act_eecc_edit --> act_fecha
    act_fecha --> act_datos_comp
    act_datos_comp --> act_val_form
    act_val_form -->|"Campos Incompletos"| act_form
    act_val_form -->|"Formulario Conforme"| act_submit
    act_submit --> val_geo
    val_geo -->|"Fuera del País"| blk_geo
    val_geo -->|"Ubicación Válida"| proc_correlativo
    proc_correlativo --> proc_trans
    proc_trans --> proc_log_zona
    proc_log_zona --> proc_po_auto
    proc_po_auto --> proc_ok
    proc_ok --> end_ok


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92 / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /registroindividualitemplan e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_itemfault/C_registro.php` y modelo `mf_itemfault/M_registro.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis:**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/registroindividualitemplan
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md:** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md:** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT.
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md:** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS, garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija.

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-INDIVIDUAL-ITEMPLAN`  
> **Dominio de Negocio:** `fija` (Red Fija  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Épica Madre:** `HL-133` (Mantenimiento y Control de Proyectos Fija  
> **Historias Antecesoras:** `[HU-USR-001]`  
> **Historias Hijas Entregables:** `[HU-FIJ-011, HU-FIJ-012, HU-FIJ-013, HU-FIJ-014, HU-FIJ-015, HU-FIJ-016, HU-FIJ-018]`  
> **Historias Sucesoras:** `[HU-FIJ-020, HU-FIJ-025]`  
> **Fuente de Verdad:** Módulo de Registro Obra (Plan Obra 2.0 / HubLean  

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Definir el flujo integral del proceso de **Alta Individual de Itemplan para Planta Externa (PEX y Proyectos de Red Fija**, cubriendo el ciclo completo desde la validación de acceso y carga del formulario maestro, hasta la creación transaccional del Itemplan, la generación automática de Posiciones de Orden (POs y Solicitudes de Creación de OC, y el registro de auditoría dual (log de obra principal + log de clasificación de zona. 

El flujo abarca las 8 tipologías de obra del dominio Fija (Planta Externa, Planta Interna, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios y Obra Pública, e integra formalmente la **arquitectura de doble modalidad operativa de asignación de contratista**:

- **Modalidad A (Estándar / Con Restricción Zonal - Permiso 419 / `HU-FIJ-011` / `HU-FIJ-013`:** Invocada mediante la consola de Registro Zonal. El campo Empresa Colaboradora (EECC queda inmutablemente bloqueado en modo solo lectura, determinado automáticamente por la asignación natural de la Central telefónica (MDF seleccionada. Registra la bandera de zona activa en la auditoría del sistema.
- **Modalidad B (Flexibilidad / Sin Restricción Zonal - Permiso 200 / `HU-FIJ-015`:** Invocada mediante la consola de Registro No Zonal. El campo Empresa Colaboradora se habilita como un selector desplegable editable, mostrando por defecto la contrata natural sugerida pero facultando al gestor para reasignar la obra libremente a cualquier contrata homologada activa para balanceo de carga o proyectos especiales. Registra la bandera de zona inactiva en la auditoría.

### 9.1.2 Alcance
Aplica a los equipos de **Gestión de Red de Integratel** (Gestor Integratel que necesiten registrar una nueva obra individual en la plataforma HubLean bajo cualquiera de las dos modalidades oficiales. Involucra las plataformas **HubLean** (orquestador, **Site Inventory** (catálogo de centrales y coordenadas, **SAP ERP / RPA** (generación de POs y OC y la herramienta de **GeoJSON / Google Maps** para selección cartográfica.

### 9.1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md.*

#### 1.3.1 Matriz RACI por Fase Operativa (Gobernanza y Responsabilidad Transversal
Define la distribución de responsabilidades en cada una de las 8 fases del proceso de registro (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado:

| Fase Operativa del Registro | Gestor Integratel | Jefe Obra EECC | Gestor GETEC | Abogado Legal | Gestor Energía | HubLean (Sistema |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Fase 1: Acceso & Validaciones Previas** | **A / R** | - | - | - | - | **C** (Kill-Switch |
| **Fase 2: Carga Catálogos Iniciales** | **R** | - | - | - | - | **A** (Auto-Carga |
| **Fase 3: Interacción Reactiva & Factores** | **A / R** | C | - | - | - | **C** (Cascadas UI |
| **Fase 4: Validación Cupo Pre-Envío** | **R** | I | - | - | - | **A** (Bloqueo UI |
| **Fase 5: Validaciones Servidor & Bounding Box** | **R** | - | - | - | - | **A** (Validación Server |
| **Fase 6: Creación Atómica & Correlativos** | **A / R** | I | - | - | - | **A** (Transacción DB |
| **Fase 7: Automatizaciones Post-Alta (POs/OC**| I | I | **A / R** | - | - | **A** (Kafka / SAP |
| **Fase 8: Auditoría Dual (Log Obra/Zona** | I | I | I | - | - | **A** (Persistencia Log |

#### 1.3.2 Mapeo RBAC por Swimlane (Seguridad e Interfaz Target
Sincroniza los actores de la matriz RACI con los perfiles oficiales de Red Fija:

| Swimlane Mermaid | Actor RACI | Perfil de Dominio | Rol en RACI | Scopes Target | Permiso Menú Sistema |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `sub_gestor` | Gestor Integratel | `GESTOR DE OBRA` | **A / R** | `fija:itemplan:create`, `read` | `ID 200` (No Zonal / `ID 419` (Zonal |
| `sub_eecc` | Jefe de Obra EECC | `JEFE DE OBRA EECC` | **R / I** | `fija:itemplan:execute` | `Sin acceso directo a registro` |
| `sub_getec` | Gestor GETEC | `GESTOR GETEC` | **A** | `fija:oc:manage`, `certify` | `Revisión Solicitud OC` |
| `sub_admin` | Admin Sistema | `ADMINISTRADOR` | **A** | `fija:system:maintenance` | `Control Kill-Switch Mantenimiento` |

---
#### 9.9.2 Diagrama de Proceso Funcional (Mermaid Nativo

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Ingresa al Formulario de Registro Individual"]
        act_sel_modo{"❓ Determinar Modalidad de Registro"}
        act_modo_zonal["🏢 Acceso Consola Registro Zonal<br/>Modo Restringido por Central MDF"]
        act_modo_nozonal["🔓 Acceso Consola Registro No Zonal<br/>Modo Asignación Libre Contrata"]
        act_form["📋 Carga del Formulario de Registro de Obra"]
        act_sel_fase["📅 Seleccionar Fase Anual"]
        act_sel_proyecto["🔽 Seleccionar Proyecto Elegible<br/>Excluye gerencias no autorizadas RN-FIJ-034"]
        act_sel_subproy["🔽 Seleccionar Subproyecto Paquetizado<br/>Cascada reactiva desde Proyecto"]
        act_coordenadas["📍 Ingresar Coordenadas Geográficas<br/>Entrada directa o Pin en Mapa Interactivo"]
        act_sel_central["🏢 Seleccionar Central MDF<br/>Por nombre, código o cercanía en Mapa"]
        act_eecc_eval{"❓ Evaluación Asignación Contrata"}
        act_eecc_read["🔒 Contrata Bloqueada en Solo Lectura<br/>Fijada inmutablemente por Central MDF"]
        act_eecc_edit["🔓 Selector Contrata Editable<br/>Permite reasignar libremente contrata homologada"]
        act_fecha["📅 Seleccionar Fecha de Inicio Programada<br/>Cálculo automático de Fecha Prevista SLA"]
        act_datos_comp["📝 Completar Indicador, Nombre de Obra y Distribuidora Eléctrica"]
        act_val_form{"❓ Validaciones de Formulario en Pantalla"}
        act_submit["✅ Confirmar y Enviar Registro de Obra"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador"]
        val_rbac{"🔐 Validación de Sesión y Permiso de Registro<br/>RN-GLO-002"}
        val_maint{"❓ Módulo en Modo Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo de Pantalla: Notificación Mantenimiento"]
        proc_catalogos["⚙️ Carga de Catálogos Iniciales:\nProyectos Elegibles, Centrales, Fases, Empresas Eléctricas"]
        proc_cascade_sp["⚙️ Filtrado Reactivo: Obtener Subproyectos Activos"]
        proc_factor["⚙️ Evaluación de Factor de Medición (RN-FIJ-036:\nRutas / Líneas / Cotizaciones / Estándar"]
        proc_cascade_cen["⚙️ Resolución Determinística:\nCentral → Zonal + Contrata Natural + Jefatura Operativa"]
        val_cupo{"❓ Cupo disponible en Fase Anual?<br/>RN-FIJ-023 Preventivo"}
        blk_cupo["🔴 Inhabilitación Preventiva del Botón Guardar<br/>Notificación de Cupo Agotado"]
        val_geo{"❓ Coordenadas dentro del Límite Territorial Perú?<br/>RN-FIJ-035"}
        blk_geo["🔴 Rechazo de Registro:\nCoordenadas Fuera de Límite Nacional"]
        proc_correlativo["⚙️ Generación de Código Único Itemplan<br/>Formato Correlativo por Zonal y Proyecto"]
        proc_trans["🔒 Registro Atómico en Base de Datos:\nCreación Obra + Detalle Extendido"]
        proc_log_zona["📝 Registrar Auditoría de Modalidad:\nIndicador de Zona Activo/Inactivo"]
        proc_po_auto["⚙️ Disparar Automatización Post-Alta:\nGenerar POs y Solicitud de Orden de Compra"]
        proc_ok["✅ Obra Registrada Exitosamente"]
        end_ok["🔴 Fin: Registro de Itemplan Concluido"]
    end

    start_node --> val_rbac
    val_rbac -->|"Sin Permiso"| end_denied["🔴 Acceso Denegado"]
    val_rbac -->|"Autorizado"| val_maint
    val_maint -->|"Activo"| blk_maint
    val_maint -->|"Inactivo"| act_sel_modo
    act_sel_modo -->|"Parámetro Zonal Activo"| act_modo_zonal
    act_sel_modo -->|"Parámetro Zonal Inactivo"| act_modo_nozonal
    act_modo_zonal --> proc_catalogos
    act_modo_nozonal --> proc_catalogos
    proc_catalogos --> act_form
    act_form --> act_sel_fase
    act_sel_fase --> act_sel_proyecto
    act_sel_proyecto --> proc_cascade_sp
    proc_cascade_sp --> act_sel_subproy
    act_sel_subproy --> proc_factor
    proc_factor --> val_cupo
    val_cupo -->|"Cupo Agotado"| blk_cupo
    val_cupo -->|"Cupo Disponible"| act_coordenadas
    act_coordenadas --> act_sel_central
    act_sel_central --> proc_cascade_cen
    proc_cascade_cen --> act_eecc_eval
    act_eecc_eval -->|"Modalidad Zonal"| act_eecc_read
    act_eecc_eval -->|"Modalidad No Zonal"| act_eecc_edit
    act_eecc_read --> act_fecha
    act_eecc_edit --> act_fecha
    act_fecha --> act_datos_comp
    act_datos_comp --> act_val_form
    act_val_form -->|"Campos Incompletos"| act_form
    act_val_form -->|"Formulario Conforme"| act_submit
    act_submit --> val_geo
    val_geo -->|"Fuera del País"| blk_geo
    val_geo -->|"Ubicación Válida"| proc_correlativo
    proc_correlativo --> proc_trans
    proc_trans --> proc_log_zona
    proc_log_zona --> proc_po_auto
    proc_po_auto --> proc_ok
    proc_ok --> end_ok
```

### 9.2.2 Diagrama de Secuencia de Interacción Operativa (Sequence Diagram Nativo Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola de Registro de Obra
    participant CORE as HubLean Core (Orquestador de Negocio
    participant DB as Registro de Auditoría y Obras

    U->>UI: 1. Ingresa a la Consola de Registro (Zonal / No Zonal
    UI->>CORE: 2. Consulta Catálogos Iniciales y Estado de Mantenimiento
    CORE-->>UI: 3. Retorna Catálogos de Proyectos, Centrales y Fases
    U->>UI: 4. Selecciona Proyecto y Subproyecto Paquetizado
    UI->>CORE: 5. Consulta Disponibilidad de Cupo y Factor de Medición
    CORE-->>UI: 6. Retorna Confirmación de Cupo y Requisitos de Factor
    U->>UI: 7. Ingrese Coordenadas y Selecciona Central MDF
    UI->>UI: 8. Aplica Regla Zonal (Bloquea o Habilita Selector de Contrata
    U->>UI: 9. Completa Datos Generales y Confirma Envio
    UI->>UI: 10. Ejecuta Validaciones de Formulario en Pantalla
    UI->>CORE: 11. Solcita Creación Atómica de Itemplan con Datos Completos
    CORE->>CORE: 12. Valida Límite Territorial (Bounding Box Perú
    CORE->>DB: 13. Persiste Registro Principal de Obra y Log de Auditoría Zonal
    DB-->>CORE: 14. Confirma Inserción Transaccional Exitosa
    CORE->>CORE: 15. Genera POs y Solicitud Inicial de Orden de Compra
    CORE-->>UI: 16. Retorna Código Itemplan Generado y Confirmación
    UI-->>U: 17. Despliega Mensaje de Éxito con Correlativo Asignado
```

---
#### 9.9.3 Matriz de Estados, Atributos de Negocio y Transiciones

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `selectFase` | Selector Desplegable | **Fase Anual** | Permite elegir el año presupuestal y operativo de ejecución de la obra. |
| `selectProy` | Selector Desplegable | **Proyecto de Red** | Filtra los proyectos de Planta Externa elegibles según las gerencias autorizadas. |
| `selectSubproy` | Selector Desplegable | **Subproyecto Paquetizado** | Muestra los subproyectos activos vinculados al proyecto seleccionado. |
| `selectCentral` | Selector / Buscador | **Central Telefónica (MDF** | Selecciona el nodo central que determina la Zonal, Contrata Natural y Jefatura. |
| `selectEmpresaColab` | Selector / Campo Fijo | **Empresa Colaboradora (EECC** | En modo Zonal queda bloqueado (solo lectura; en No Zonal permite libre reasignación. |
| `selectEmpresaEle` | Selector Desplegable | **Empresa Eléctrica** | Asigna la entidad suministradora de energía eléctrica para los permisos de la zona. |
| `divMapaCoordenadasXY` | Visor Interactivo | **Mapa Cartográfico de Ubicación** | Permite ubicar geográficamente el punto de obra mediante un pin en el mapa. |
| `formAddPlanobra` | Contenedor Formulario | **Formulario Maestro de Registro** | Agrupa todos los datos de entrada y gestiona la validación unificada antes del envío. |

### 9.3.2 Campos y Datos de Negocio

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `inputIndicador` | **Indicador de Obra** | Texto Alfanumérico | Código de requerimiento comercial, cliente o ticket de origen de la obra. |
| `inputNombrePlan` | **Nombre de la Obra** | Texto Descriptivo | Descripción narrativa del proyecto de obra en Planta Externa. |
| `inputCoordX` | **Longitud (Coordenada X** | GeoJSON Decimal | Ubicación geográfica dentro del rango [-81.330000, -68.650000]. |
| `inputCoordY` | **Latitud (Coordenada Y** | GeoJSON Decimal | Ubicación geográfica dentro del rango [-18.350000, -0.038000]. |
| `inputFechaInicio` | **Fecha de Inicio** | Fecha (AAAA-MM-DD | Fecha programada para el arranque de actividades operativas. |
| `inputFechaPrev` | **Fecha Prevista de Término** | Fecha (AAAA-MM-DD | Fecha calculada automáticamente sumando los días de SLA del subproyecto. |
| `inputCantRutas` | **Cantidad de Rutas** | Entero Mayor a 0 | Requerido únicamente para subproyectos con Factor de Medición de Rutas. |
| `inputCantLineas` | **Cantidad de Líneas** | Entero Mayor a 0 | Requerido únicamente para subproyectos con Factor de Medición de Líneas/DSLAM. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `btnGuardar` | Botón de Acción | **Confirmar y Guardar Obra** | Desencadena la validación completa del formulario y solicita la creación del Itemplan. |
| `alertMantenimiento` | Contenedor de Alerta | **Módulo en Mantenimiento Progresivo** | Notifica que el módulo se encuentra bloqueado temporalmente por administración. |
| `alertCupoAgotado` | Contenedor de Alerta | **Sin Cupo Presupuestal Disponible** | Bloquea el botón de envío si se ha alcanzado la cuota máxima de obras para la fase. |
| `modalConfirmacion` | Ventana Dialogante | **Confirmación de Creación Exitosa** | Presenta el código único de Itemplan asignado tras la persistencia atómica. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :---: | :--- | :--- | :--- |
| `EXC-01` | Intentar acceso con módulo en Mantenimiento. | Bloquea la consola de registro e inhabilita el envío de datos. | `MSG-FIJ-034` |
| `EXC-02` | Coordenadas fuera de los límites territoriales de Perú. | Detiene el proceso de guardado y solicita corregir la ubicación. | `MSG-FIJ-035` |
| `EXC-03` | Se ha alcanzado el número máximo de obras para la fase. | Inhabilita el botón de confirmación en el formulario de registro. | `MSG-FIJ-038A` |
| `EXC-04` | Selección de contrata no permitida en zona restringida. | Impide la asignación de contratas excluidas operativamente. | `RN-FIJ-037` |

---

### 9.3.5 Descripción Detallada de las 8 Fases del Proceso

#### Fase 1: Acceso y Validaciones Previas
- **Verificación de Seguridad (`RN-GLO-002`:** El sistema exige una sesión activa con perfil autorizado (`GESTOR DE OBRA`, `ADMINISTRADOR`. La consola No Zonal requiere el permiso de menú `ID 200`, mientras que la consola Zonal valida la asignación del permiso `ID 419`.
- **Modo Mantenimiento (`RN-FIJ-034`:** Antes de presentar la interfaz, el orquestador consulta la bandera global de mantenimiento. Si está encendida, se despliega una notificación informativa y se inhabilitan las interacciones.

#### Fase 2: Carga del Formulario y Catálogos Iniciales
- **Catálogo de Proyectos Elegibles:** Se consultan únicamente los proyectos de Planta Externa activos, excluyendo automáticamente aquellos pertenecientes a gerencias no autorizadas.
- **Catálogo de Centrales MDF:** Se cargan los nodos centrales registrados, con sus respectivas asociaciones de Zonal, Contrata Natural y Jefatura Operativa.
- **Fases Anuales:** Se listan las fases presupuestales vigentes para la asignación del Itemplan.

#### Fase 3: Interacción Reactiva y Factores de Medición
- **Cascada Proyecto → Subproyecto:** Al seleccionar un proyecto, el selector de subproyectos se actualiza de forma inmediata mostrando únicamente los subproyectos pertenecientes a dicho proyecto.
- **Evaluación del Factor de Medición (`RN-FIJ-036`:** Según la configuración del subproyecto seleccionado, el formulario habilita campos condicionales:
  - *Factor Rutas:* Exige ingresar la cantidad de rutas a intervenir.
  - *Factor Líneas:* Exige la cantidad de líneas para proyectos DSLAM.
  - *Factor Cotizaciones:* Habilita el campo de cotización previa.
  - *Estándar:* Mantiene el formulario simplificado sin factores adicionales.
- **Cascada Central → Zonal + Contrata + Jefatura:** Al seleccionar la Central MDF, el sistema determina automáticamente la Zonal geográfica y la Jefatura Operativa (`LIMA` / `PROVINCIA`.

#### Fase 4: Evaluación de Modalidad Zonal vs No Zonal y Manejo de Contrata
- **Modalidad Zonal (`zona=true` / Permiso 419:** El campo de Empresa Colaboradora se fija inmutablemente en modo solo lectura con la contrata natural de la Central MDF. No se permite modificación manual.
- **Modalidad No Zonal (`pqt_regindpo` / Permiso 200:** El selector de Empresa Colaboradora se habilita en modo editable, sugiriendo la contrata natural pero permitiendo al gestor seleccionar cualquier contrata homologada activa para la obra.

#### Fase 5: Validación Preventiva de Cupo Pre-Envío (`RN-FIJ-023`
- Al elegir el subproyecto y la fase, el sistema evalúa la cuota de obras registradas frente al cupo planificado.
- Si el cupo está agotado (`registradas >= planificadas`, el formulario bloquea el botón de envío y alerta al gestor sobre la restricción antes del procesamiento.

#### Fase 6: Validaciones del Servidor y Límite Territorial (`RN-FIJ-035`
- Al recibir los datos del formulario, el servidor verifica que las coordenadas geográficas (Latitud y Longitud se encuentren dentro del límite territorial de Perú.
- Se asegura que los datos obligatorios (Fase, Proyecto, Subproyecto, Central, Contrata y Fechas no presenten valores nulos ni inconsistencias.

#### Fase 7: Creación Transaccional Atómica y Generación de Código
- **Generación de Código Único:** Se construye el correlativo único del Itemplan (ej. `26-3510900001`, concatenando el identificador del año, zonal y secuencia numérica.
- **Persistencia de Obra:** Se registra la obra en el catálogo principal con sus atributos iniciales (`PRE-REGISTRO`, `PRE-DISEÑO` o `EN OBRA` según las reglas del subproyecto.
- **Log de Auditoría Zonal:** Se registra un evento de auditoría que vincula el Itemplan creado con la bandera de zona activa (`1` para Zonal, `0` para No Zonal, el usuario responsable y la fecha exacta.

#### Fase 8: Automatizaciones Post-Alta y Condiciones de Generación de Solicitud de OC

Tras la creación exitosa del Itemplan en la base de datos, el orquestador evalúa la naturaleza del proyecto y subproyecto para determinar la generación automatizada de Posiciones de Orden (POs y Solicitudes de Orden de Compra (OC:

- **Obras CAPEX (Planta Externa, Rutas y Paquetizadas / `$is_opex == 0`:**
  - **Cálculo de POs y Umbral Mínimo:** Genera automáticamente las Posiciones de Orden de Materiales (`PO MAT` y Mano de Obra (`PO MO`. La **Solicitud de OC CAPEX** (`M_solicitud_oc_capex->crearSolicitudOCCapex` se dispara **únicamente si el costo total acumulado supera el umbral mínimo normativo de 30 soles (`costo_total > S/ 30.00`**. Si el costo no supera dicho umbral, no se emite solicitud.
  - **Derivación de Estado:** Si el subproyecto tiene pase automático activo (`adjudicacionAutomatica_fg == 1`, pasa a `EN OBRA`; de lo contrario, pasa a `PDT. OC` (`idEstadoPlan = 3`.
  - **Quiebre Presupuestal Preventivo:** Si la bolsa/fase presupuestal carece de saldo disponible, la Solicitud de OC se marca con quiebre presupuestal (`flg_presupuesto_oc = 1` y asignación de `idMotivoQuiebre`, quedando registrada en cola presupuestal para su liberación posterior sin rebotar la transacción del Itemplan.

- **Obras OPEX y Cotización (`$is_opex == 1` / Servicios, Cotización y Crecimiento Vertical:**
  - **Subproyectos de Cotización OPEX (`in_array($idSubproyecto, ID_SUBPROYECTOS_COTIZACION_OPEX`:** Se valida la existencia de la cotización aprobada y se genera la **Solicitud de OC OPEX** basada en los costos acordados y el Factor de Medición (Rutas, Líneas DSLAM o Cotización.
  - **Subproyectos de Crecimiento Vertical (`$isCotizacionCv == true` / Edificios FTTH / Proyecto 122:** Se dispara la **Solicitud de OC OPEX / CV** mediante la función de base de datos `fn_create_solicitud_opex_ceco_cuenta_area(...`, imputando el Centro de Costos (CECO, Cuenta Contable y Área Funcional asignados al edificio.
  - **Servicios OPEX Estándar:** Calcula el costo de mano de obra según el factor de medición imputado y emite la Solicitud de OC OPEX dejando la obra en estado `PDT. OC`.

- **Obra Pública e Interferencias Municipales (`$idProyecto == ID_PROYECTO_OBRA_PUBLICA`:**
  - **Itemplan Madre (Diseño de Alta Ingeniería / `inputItemMadre` vacío:** Se genera la **Solicitud de OC CAPEX exclusivamente para las partidas de diseño e ingeniería** (`11000-0` Expediente Técnico, `11001-9` Topografía y Suelos, `11002-7` Permisos de Vía, dejando el Itemplan Madre en `PDT. OC`.
  - **Itemplan Hijo (Ejecución Física por Tramo / `inputItemMadre` con código:** **NO se genera Solicitud de OC en el alta inicial.** La creación de las Solicitudes de OC para las partidas físicas de obra (MO/MAT queda diferida hasta que el Ministerio de Transportes (MTC o la entidad pública apruebe formalmente el expediente técnico del Itemplan Madre.

- **Obras de Emergencia (`ID_PROYECTO_EMERGENCIAS`:**
  - Excepción operativa: Inicia de inmediato en estado `EN OBRA` mediante VR Express sin requerir OC previa. La Solicitud de OC se genera **ex-post** para regularización financiera.

- **Planta Interna (`ID_PROYECTO_PLANTA_INTERNA`:**
  - Inicia en estado `PRE-DISEÑO`. La Solicitud de OC de implementación física se difiere hasta concluir la etapa de diseño de la sala de datos.

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP ERP (MM/FI:** Recibe las solicitudes de Creación de Orden de Compra (CAPEX y OPEX emitidas tras el alta exitosa del Itemplan.
- **Site Inventory:** Provee la información geográfica de las centrales MDF y valida la cercanía del punto de obra.
- **Google Maps / GeoJSON:** Proporciona la cartografía digital para la selección interactiva de coordenadas y verificación de límites territoriales.
- **AWS MSK (Tópico de Eventos:** Publica el evento de dominio del nuevo Itemplan registrado para la notificación a servicios secundarios de la arquitectura.

---
#### 9.9.5 Reglas de Negocio Vinculadas

* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md — Reglas `RN-FIJ-001`, `RN-FIJ-010` a `RN-FIJ-018`, `RN-FIJ-023`, `RN-FIJ-025`, `RN-FIJ-034` a `RN-FIJ-038`.
* [`01_glosario/dominios/fija.md`](../../../01_glosario/dominios/fija.md — Mensajes de interfaz `MSG-FIJ-034` a `MSG-FIJ-038B`.
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md — `RN-GLO-002` (Control RBAC y `RN-GLO-006` (Carga de Adjuntos.

---
#### 9.9.6 Apéndice Técnico de Implementación (Segregado para Desarrolladores

> **Nota:** La información contenida en este apéndice está destinada exclusivamente a equipos de desarrollo, arquitectura e integración de sistemas.

### 9.6.1 Rutas de Controlador CodeIgniter y Mapeo REST
* **Consola de Registro No Zonal (GET:**  
  `http://po.localhost/obra2.0/pqt_regindpo`  
  *Controlador:* `cf_pqt_plan_obra/C_planobra` $\rightarrow$ `pqt_regindpo(`  
  *Permiso DB:* `200` (`visible_fg = 1`, Menú: *Gestion Integral | Registro Itemplan*  
  *Parámetro Zonal:* `zona = 0` / `false`

* **Consola de Registro Zonal (GET:**  
  `http://po.localhost/obra2.0/pqt_regindpo?zona=true`  
  *Controlador:* `cf_pqt_plan_obra/C_planobra` $\rightarrow$ `pqt_regindpo(`  
  *Permiso DB:* `419` (`visible_fg = 1`, Menú: *Gestion Integral | Registro Itemplan Zonal*  
  *Parámetro Zonal:* `zona = 1` / `true`

* **Ruta de Guardado POST (Servicio Backend:**  
  `$route['pqt_addPlanobra'] = 'cf_pqt_plan_obra/C_planobra/createPlanobra';`  
  *Endpoint POST:* `/pqt_addPlanobra`  
  *Función Target:* `C_planobra::createPlanobra(`

### 9.6.2 Gestión del Formulario `#formAddPlanobra` en Cliente (JavaScript / BootstrapValidator
En la vista `application/views/vf_pqt_plan_obra/v_registro_individual.php` (aproximadamente en la línea 1491, el envío del formulario se gestiona mediante el plugin `bootstrapValidator` y captura unificada de datos:

```javascript
// Captura y serialización del formulario en v_registro_individual.php
$('#formAddPlanobra'.bootstrapValidator({ ... }.on('success.form.bv', function(e {
    e.preventDefault(;
    var $form = $(e.target,
        formData = new FormData(,
        params = $form.serializeArray(,
        bv = $form.data('bootstrapValidator';

    // Empaquetado de parámetros serializados
    $.each(params, function(i, val {
        formData.append(val.name, val.value;
    };

    // Envío asíncrono al endpoint de creación
    $.ajax({
        url: 'pqt_addPlanobra',
        type: 'POST',
        data: formData,
        cache: false,
        contentType: false,
        processData: false,
        success: function(data {
            // Manejo de respuesta backend (Respuesta Backend
        }
    };
};
```

### 9.6.3 Campos Serializados del Payload (`#formAddPlanobra`
```json
{
  "selectFase": "12",
  "selectProy": "88",
  "selectSubproy": "1112",
  "inputCoordX": "-80.45267858202281",
  "inputCoordY": "-3.561387312171616",
  "selectEmpresaEle": "6",
  "inputIndicador": "OBRA PEX FTTH TUMBES ZARUMILLA",
  "inputNombrePlan": "OBRA PEX FTTH TUMBES ZARUMILLA - TUTU-TUMBES",
  "inputFechaInicio": "2026-07-20",
  "inputFechaPrev": "2026-07-27",
  "selectZonal": "13",
  "selectEmpresaColab": "70",
  "selectCentral": "592",
  "zona": "1",
  "cantRutas": "",
  "cantLineas": "",
  "cantCotizaciones": "",
  "hfIdFactorMedicion": "4"
}
```

### 9.6.4 Tablas y Modelos SQL Involucrados (`gics_sisego_db`
* **Tabla Principal de Obra (`planobra`:**  
  Contiene los atributos centrales de la obra (`itemPlan`, `idSubProyecto`, `idZonal`, `idCentral`, `idEmpresaColab`, `idEstadoPlan`, `coordX`, `coordY`, `fechaInicio`, `fechaPrevEjec`, `usu_reg`, `fecha_reg`.
* **Tabla de Auditoría Zonal (`log_zona_planobra`:**  
  Persiste el registro de clasificación geográfica y modal:
  ```sql
  Inscribir Registro INTO log_zona_planobra (`itemPlan`, `isZona`, `id_usuario`, `created_at` 
  VALUES (?, ?, ?, Fecha y Hora Actual;
  ```
  Donde `isZona = 1` si la transacción proviene de `pqt_regindpo?zona=true`, y `isZona = 0` si proviene de `pqt_regindpo`.
* **Modelos Invocados:**
  - `mf_pqt_plan_obra/m_pqt_planobra`: Control de excepciones de contrato y correlativos.
  - `mf_pqt_mantenimiento/m_subproyecto_fases_cant_itemplan`: Control de cuota de cupo por fase.
  - `mf_log_zona_planobra/M_log_zona_planobra`: Persistencia del log de auditoría de zona.
  - `mf_cotizacion/M_cotizacion_po`: Consulta de atributos extendidos de obra (`planobra`, `costo_unitario_mo_crea_oc`, `costo_unitario_mat_crea_oc`, `solicitud_oc`, `orden_compra`.
  - `mf_certificacion/M_solicitud_oc_capex`: Generación e inserción de Solicitudes de Orden de Compra CAPEX (`crearSolicitudOCCapex`.
  - `mf_certificacion/M_solicitud_oc_edit_certi_opex`: Invocación de funciones de Solicitud de Orden de Compra OPEX (`fn_create_solicitud_opex_ceco_cuenta_area`.