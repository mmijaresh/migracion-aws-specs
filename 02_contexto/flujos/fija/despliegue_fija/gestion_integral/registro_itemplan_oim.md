---
flow_id: "FL-FIJ-RT-REGISTRO_ITEMPLAN_OIM"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/registroitemplanoim"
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

> **Identificador del Flujo:** `FL-FIJ-RT-REGISTRO_ITEMPLAN_OIM`  
> **Dominio de Negocio:** `fija` (Red Fija  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/registroitemplanoim`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/registroitemplanoim`, gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR** autorizados para interactuar con la ruta `/registroitemplanoim` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md.*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado:

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92 | JEFE DE OBRA EECC (ID: 91 | VALIDADOR PQT (ID: 51 | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/registroitemplanoim** | **A / R** | C | I | **C** (Valida Permiso 100 |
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
    subgraph sub_gestor ["Actor: Gestor O&M / Registrador Averías"]
        start_node["🟢 Inicio: Accede a Registro Itemplan O&M"]
        act_sel_gerencia["🔽 Selección de Gerencia O&M<br/>Restringido a PEX STC Lima Planta Externa RN-FIJ-039"]
        act_sel_territorio["🗺️ Selección de Territorio Macro<br/>Resuelve EECC Mantenedora RN-FIJ-040"]
        act_tipif["📋 Selección de Proyecto y Subproyecto<br/>Determina Tipología O&M RN-FIJ-041"]
        act_adjunto_pdf["📎 Carga de Cotización PDF<br/>Obligatorio para Proyectos Especiales"]
        act_rutas["🛣️ Ingreso Cantidad de Rutas<br/>Obligatorio para Rutas Ordinarias"]
        act_submit["✅ Confirmar y Guardar Itemplan O&M"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador"]
        val_permiso{"🔐 Permiso 405 activo?<br/>RN-FIJ-039"}
        blk_permiso["🔴 Acceso denegado: MSG-FIJ-039"]
        val_maint{"❓ Módulo en Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo Módulo: MSG-FIJ-034"]
        val_modo_no_zona{"❓ Modalidad No Zonal O&M?<br/>RN-FIJ-045 / HU-FIJ-021"}
        proc_eecc_noz_full["🔓 Carga Catálogo Nacional Completo EECC<br/>Asignación Libre Territorial"]
        proc_eecc_terr["⚙️ Consulta EECC por Territorio<br/>Asignación Territorial Estricta"]
        val_tech{"❓ Validación Tecnológica Coax/FO<br/>RN-FIJ-040"}
        val_tipif_type{"❓ Evalúa Tipología de Proyecto<br/>RN-FIJ-041"}
        val_pdf_check{"❓ Cotización PDF adjunta\ny costo MO > 0?"}
        blk_pdf["🔴 Bloqueo: MSG-FIJ-041<br/>Exige PDF y Tarifa MO"]
        val_rutas_check{"❓ Cantidad Rutas > 0?"}
        blk_rutas["🔴 Bloqueo: Requiere Cantidad Rutas"]
        proc_estado_init["⚙️ Evalúa Estado Inicial (RN-FIJ-042:\nPRE-REGISTRO o PRE-DISEÑO"]
        val_pase_auto{"❓ Subproyecto con Pase Automático?"}
        proc_salto_obra["⚡ Transición Inmediata a EN OBRA<br/>Registro Log de Auditoría"]
        proc_autoadj["⚙️ Auto-adjudicación por SLA"]
        proc_commit_db["🔒 Commit Inserción BD:\nCorrelativo YY-XXXXXXXXXX"]
        val_umbral{"❓ Costo MO > S/ 30.00?<br/>RN-FIJ-043"}
        proc_skip_oc["ℹ️ Omite Emisión OC en SAP<br/>MSG-FIJ-043: Importe <= S/ 30"]
        val_saldo_sap{"❓ Disponibilidad Presupuestal SAP"}
        proc_oc_ok["✅ Solicitud OC emitida en SAP"]
        proc_quiebre_sap["⚠️ Marca Quiebre Presupuestal SAP<br/>Motivo Falta Saldo / RN-FIJ-044"]
        proc_audit_zona["📝 Registra Log de Zona<br/>Auditoría de Asignación Territorial"]
        proc_ok["✅ Itemplan O&M Creado Exitosamente"]
    end

    start_node --> val_permiso
    val_permiso -->|"No"| blk_permiso
    val_permiso -->|"Sí"| val_maint
    val_maint -->|"Sí"| blk_maint
    val_maint -->|"No"| act_sel_gerencia
    act_sel_gerencia --> act_sel_territorio
    act_sel_territorio --> val_modo_no_zona
    val_modo_no_zona -->|"SÍ (No Zonal"| proc_eecc_noz_full
    val_modo_no_zona -->|"NO (Territorial"| proc_eecc_terr
    proc_eecc_noz_full --> act_tipif
    proc_eecc_terr --> act_tipif
    act_tipif --> val_tech
    val_tech --> val_tipif_type
    val_tipif_type -->|"Especiales (Daños/Robos"| act_adjunto_pdf
    val_tipif_type -->|"Rutas (Capex/Opex"| act_rutas
    val_tipif_type -->|"Ordinarios OPEX"| act_submit
    act_adjunto_pdf --> val_pdf_check
    val_pdf_check -->|"No"| blk_pdf
    val_pdf_check -->|"Sí"| act_submit
    act_rutas --> val_rutas_check
    val_rutas_check -->|"No"| blk_rutas
    val_rutas_check -->|"Sí"| act_submit
    act_submit --> proc_estado_init
    proc_estado_init --> val_pase_auto
    val_pase_auto -->|"Sí (Pase Auto"| proc_salto_obra
    val_pase_auto -->|"No (Ordinario"| proc_autoadj
    proc_salto_obra --> proc_commit_db
    proc_autoadj --> proc_commit_db
    proc_commit_db --> val_umbral
    val_umbral -->|"No (<= S/ 30"| proc_skip_oc
    val_umbral -->|"Sí (> S/ 30"| val_saldo_sap
    val_saldo_sap -->|"Saldo OK"| proc_oc_ok
    val_saldo_sap -->|"Sin Saldo SAP"| proc_quiebre_sap
    proc_skip_oc --> proc_audit_zona
    proc_oc_ok --> proc_audit_zona
    proc_quiebre_sap --> proc_audit_zona
    proc_audit_zona --> proc_ok
    proc_ok --> end_ok["🔴 Fin: Alta O&M Concluida"]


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

    U->>FE: 1. Navega a /registroitemplanoim e interactúa con UI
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/registroitemplanoim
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

> **Identificador del Flujo:** `FLUJO-FIJ-REGISTRO-ITEMPLAN-OIM`  
> **Dominio de Negocio:** `fija` (Red Fija - Operaciones y Mantenimiento  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Historias de Usuario Asociadas:** `HU-FIJ-016` a `HU-FIJ-021`  
> **Fuente de Verdad:** Módulo de Registro Obra O&M (Plan Obra 2.0 / HubLean  

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Establecer la secuencia operativa y lógica de negocio desatendida para el **Alta de Itemplans de Operaciones y Mantenimiento (O&M**, gobernando el control de accesos RBAC (Permiso 405, la selección restringida de Gerencias de mantenimiento, el motor de tipificación (Especiales por Siniestro, Rutas y Ordinarios OPEX, la máquina de estados con salto inmediato a `EN OBRA` ante restitución urgente de servicio, la validación del umbral mínimo financiero (> S/ 30.00, la gestión de quiebres presupuestales en SAP y la auditoría de trazabilidad territorial, contemplando la **arquitectura de doble modalidad de asignación de contratistas**:

- **Modalidad A (Estándar O&M - Asignación Territorial / `HU-FIJ-017`:** La selección del Territorio macro restringe el selector desplegable de EECCs a aquellas contratistas que poseen contrato marco de mantenimiento vigente en dicha jurisdicción.
- **Modalidad B (Flexibilidad O&M - Sin Restricción de Zona / No Zonal / `HU-FIJ-021`:** Se desbloquea el catálogo nacional completo de EECCs homologadas activas, permitiendo adjudicar la reparación a cualquier empresa colaboradora del país independientemente del Territorio.

### 9.1.2 Alcance
Aplica a los equipos de **Operaciones, Averías y Mantenimiento Planta Externa (PEX** de Integratel bajo cualquiera de las dos modalidades autorizadas. Involucra los módulos de **HubLean O&M**, **SAP ERP / RPA**, **Site Inventory** y la bitácora de trazabilidad geográfica.

---
#### 9.9.2 Diagrama de Proceso Funcional (Mermaid Nativo

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor O&M / Registrador Averías"]
        start_node["🟢 Inicio: Accede a Registro Itemplan O&M"]
        act_sel_gerencia["🔽 Selección de Gerencia O&M<br/>Restringido a PEX STC Lima Planta Externa RN-FIJ-039"]
        act_sel_territorio["🗺️ Selección de Territorio Macro<br/>Resuelve EECC Mantenedora RN-FIJ-040"]
        act_tipif["📋 Selección de Proyecto y Subproyecto<br/>Determina Tipología O&M RN-FIJ-041"]
        act_adjunto_pdf["📎 Carga de Cotización PDF<br/>Obligatorio para Proyectos Especiales"]
        act_rutas["🛣️ Ingreso Cantidad de Rutas<br/>Obligatorio para Rutas Ordinarias"]
        act_submit["✅ Confirmar y Guardar Itemplan O&M"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador"]
        val_permiso{"🔐 Permiso 405 activo?<br/>RN-FIJ-039"}
        blk_permiso["🔴 Acceso denegado: MSG-FIJ-039"]
        val_maint{"❓ Módulo en Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo Módulo: MSG-FIJ-034"]
        val_modo_no_zona{"❓ Modalidad No Zonal O&M?<br/>RN-FIJ-045 / HU-FIJ-021"}
        proc_eecc_noz_full["🔓 Carga Catálogo Nacional Completo EECC<br/>Asignación Libre Territorial"]
        proc_eecc_terr["⚙️ Consulta EECC por Territorio<br/>Asignación Territorial Estricta"]
        val_tech{"❓ Validación Tecnológica Coax/FO<br/>RN-FIJ-040"}
        val_tipif_type{"❓ Evalúa Tipología de Proyecto<br/>RN-FIJ-041"}
        val_pdf_check{"❓ Cotización PDF adjunta\ny costo MO > 0?"}
        blk_pdf["🔴 Bloqueo: MSG-FIJ-041<br/>Exige PDF y Tarifa MO"]
        val_rutas_check{"❓ Cantidad Rutas > 0?"}
        blk_rutas["🔴 Bloqueo: Requiere Cantidad Rutas"]
        proc_estado_init["⚙️ Evalúa Estado Inicial (RN-FIJ-042:\nPRE-REGISTRO o PRE-DISEÑO"]
        val_pase_auto{"❓ Subproyecto con Pase Automático?"}
        proc_salto_obra["⚡ Transición Inmediata a EN OBRA<br/>Registro Log de Auditoría"]
        proc_autoadj["⚙️ Auto-adjudicación por SLA"]
        proc_commit_db["🔒 Commit Inserción BD:\nCorrelativo YY-XXXXXXXXXX"]
        val_umbral{"❓ Costo MO > S/ 30.00?<br/>RN-FIJ-043"}
        proc_skip_oc["ℹ️ Omite Emisión OC en SAP<br/>MSG-FIJ-043: Importe <= S/ 30"]
        val_saldo_sap{"❓ Disponibilidad Presupuestal SAP"}
        proc_oc_ok["✅ Solicitud OC emitida en SAP"]
        proc_quiebre_sap["⚠️ Marca Quiebre Presupuestal SAP<br/>Motivo Falta Saldo / RN-FIJ-044"]
        proc_audit_zona["📝 Registra Log de Zona<br/>Auditoría de Asignación Territorial"]
        proc_ok["✅ Itemplan O&M Creado Exitosamente"]
    end

    start_node --> val_permiso
    val_permiso -->|"No"| blk_permiso
    val_permiso -->|"Sí"| val_maint
    val_maint -->|"Sí"| blk_maint
    val_maint -->|"No"| act_sel_gerencia
    act_sel_gerencia --> act_sel_territorio
    act_sel_territorio --> val_modo_no_zona
    val_modo_no_zona -->|"SÍ (No Zonal"| proc_eecc_noz_full
    val_modo_no_zona -->|"NO (Territorial"| proc_eecc_terr
    proc_eecc_noz_full --> act_tipif
    proc_eecc_terr --> act_tipif
    act_tipif --> val_tech
    val_tech --> val_tipif_type
    val_tipif_type -->|"Especiales (Daños/Robos"| act_adjunto_pdf
    val_tipif_type -->|"Rutas (Capex/Opex"| act_rutas
    val_tipif_type -->|"Ordinarios OPEX"| act_submit
    act_adjunto_pdf --> val_pdf_check
    val_pdf_check -->|"No"| blk_pdf
    val_pdf_check -->|"Sí"| act_submit
    act_rutas --> val_rutas_check
    val_rutas_check -->|"No"| blk_rutas
    val_rutas_check -->|"Sí"| act_submit
    act_submit --> proc_estado_init
    proc_estado_init --> val_pase_auto
    val_pase_auto -->|"Sí (Pase Auto"| proc_salto_obra
    val_pase_auto -->|"No (Ordinario"| proc_autoadj
    proc_salto_obra --> proc_commit_db
    proc_autoadj --> proc_commit_db
    proc_commit_db --> val_umbral
    val_umbral -->|"No (<= S/ 30"| proc_skip_oc
    val_umbral -->|"Sí (> S/ 30"| val_saldo_sap
    val_saldo_sap -->|"Saldo OK"| proc_oc_ok
    val_saldo_sap -->|"Sin Saldo SAP"| proc_quiebre_sap
    proc_skip_oc --> proc_audit_zona
    proc_oc_ok --> proc_audit_zona
    proc_quiebre_sap --> proc_audit_zona
    proc_audit_zona --> proc_ok
    proc_ok --> end_ok["🔴 Fin: Alta O&M Concluida"]
```

### 9.2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Registrador Averías
    participant UI as Consola UI / Frontend (Angular
    participant CORE as HubLean Core Service (Spring Boot 3
    participant EXT as Sistemas Externos (GETEC / SAP ERP / FastData MSK

    U->>UI: 1. Solicita transacción u operación de Registro Individual de Itemplan O&M (OIM y No Zonal
    UI->>CORE: 2. Transmite petición HTTP DTO con Bearer JWT
    CORE->>CORE: 3. Valida sesión, permisos RBAC y reglas de negocio del dominio
    CORE->>EXT: 4. Emite evento de dominio o sincronización asíncrona
    EXT-->>CORE: 5. Retorna conformidad de la integración
    CORE-->>UI: 6. Responde DTO con estado actualizado y confirmación
    UI-->>U: 7. Muestra notificación de éxito y actualiza vista operacional
```

---
#### 9.9.3 Matriz de Comportamiento por Tipología O&M

| Tipología O&M | Clasificación de Negocio | Cotización Previa | Carga PDF | Pase Automático EN OBRA | Umbral OC > S/ 30 | Quiebre Saldo SAP |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Proyectos Especiales** (Cortes/Robos/Siniestros | Obras de contingencia por daño o sinistro | **Requerida** | **Obligatorio** | Según subproyecto | Aplica | Aplica |
| **Rutas Ordinarias** (Capex / Opex | Mantenimiento preventivo/correctivo por trazado | **Exenta** | Opcional | Según subproyecto | Aplica | Aplica |
| **Ordinarios OPEX** | Mantenimientos menores y gastos operativos | **Exenta** | Opcional | Según subproyecto | Aplica | Aplica |

---
#### 9.9.4 Puntos de Integración Asíncrona y Sistemas Externos

- **GETEC / SAP ERP:** Generación de solicitudes de Orden de Compra (OC y control de saldo presupuestal O&M.
- **RPA Materiales:** Procesamiento automatizado de kits de materiales y vales de reserva para mantenimiento.
- **Site Inventory:** Verificación de metadatos de sitio y trazabilidad territorial de la avería.
- **AWS MSK (Eventos Kafka:** Publicación de eventos de dominio (`fija.oim.itemplan_registrado`.

---
#### 9.9.5 Reglas de Negocio Vinculadas

Las validaciones y restricciones de este flujo están regidas por:
* [`01_glosario/reglas_negocio/fija.md`](../../../01_glosario/reglas_negocio/fija.md — Reglas `RN-FIJ-034`, `RN-FIJ-039` a `RN-FIJ-044`.
* [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md — Permiso `405` (Alta O&M.
* [`01_glosario/reglas_negocio/globales.md`](../../../01_glosario/reglas_negocio/globales.md — `RN-GLO-002` (RBAC, `RN-GLO-006` (Adjuntos.