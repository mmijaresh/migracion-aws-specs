---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_REGISTRO_MASIVO_INTEGRAL"
name: "Flujo Oficial de Registro Masivo Integral"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralregistromasivointegral"
controller: "controllers/cf_itemfault/C_registro.php"
view: "vf_itemfault/v_registro.php"
model: "mf_itemfault/M_registro.php"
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
# Flujo Oficial de Registro Masivo Integral

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_REGISTRO_MASIVO_INTEGRAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_itemfault/C_registro.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralregistromasivointegral`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Registro Masivo Integral** (`/gestionintegralregistromasivointegral`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_itemfault/C_registro.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralregistromasivointegral` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralregistromasivointegral)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_itemfault/C_registro.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_itemfault/v_registro.php) |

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
    start_node["🟢 Inicio: Registro Masivo Integral"] --> nav_reg["🖥️ Acceso a /getRegCvIntegralMasivo"]
    nav_reg --> upload_file["📁 Cargar Plantilla Masiva de Obras e Itemplans"]
    upload_file --> val_batch["⚙️ Validar Formato, Zonas y Duplicidad de Archivo"]
    val_batch --> dec_val{"¿Registros Validados 100%?"}
    dec_val -->|Sí| exec_batch["✅ Procesar Ingesta y Crear Obras Masivas"]
    dec_val -->|No| err_batch["⚠️ Descargar Resumen de Quiebres y Errores"]
    exec_batch --> end_ok["🔴 Fin: Carga Masiva Completada"]
    err_batch --> end_ok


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

    U->>FE: 1. Navega a /gestionintegralregistromasivointegral e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `itemplan` | Código único de la obra en Red Fija | Identificador unívoco del proyecto. |
| 2 | `subproyecto` | Subproyecto asignado | Clasificación comercial y operacional. |
| 3 | `eecc` | Empresa Colaboradora | Contratista a cargo de la ejecución. |
| 4 | `jefatura` | Jefatura Zonal | Ubicación territorial de la obra. |
| 5 | `estado` | Estado actual de avance | Avance en la máquina de estados. |
| 6 | `fecha_registro` | Fecha de creación del expediente | Control de tiempos de atención (SLA). |
 de Transiciones de Estado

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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralregistromasivointegral)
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

> **Identificador del Flujo:** `FLUJO-GI-REG-MASIVO-INTEGRAL`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta de Acceso Web Principal:** `/getRegCvIntegralMasivo`  
> **Controlador de Negocio:** `C_reg_itemplan_cv_masivo_integral.php`  
> **Nivel de Certeza Empírica Físico-Lógica:** `100%` ✅ *(Verificado contra controlador C_reg_itemplan_cv_masivo_integral.php)*

---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Permitir la ingesta y alta masiva mediante archivo de datos de múltiples Itemplans, Edificios y Proyectos Integrales en un único proceso automatizado con validación síncrona de reglas de negocio.

---
#### 9.9.2 Diagrama de Flujo (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Registro Masivo Integral"] --> nav_reg["🖥️ Acceso a /getRegCvIntegralMasivo"]
    nav_reg --> upload_file["📁 Cargar Plantilla Masiva de Obras e Itemplans"]
    upload_file --> val_batch["⚙️ Validar Formato, Zonas y Duplicidad de Archivo"]
    val_batch --> dec_val{"¿Registros Validados 100%?"}
    dec_val -->|Sí| exec_batch["✅ Procesar Ingesta y Crear Obras Masivas"]
    dec_val -->|No| err_batch["⚠️ Descargar Resumen de Quiebres y Errores"]
    exec_batch --> end_ok["🔴 Fin: Carga Masiva Completada"]
    err_batch --> end_ok
```

---
#### 9.9.3 Control de Cambios

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación e integración del flujo oficial de Registro Masivo Integral. |