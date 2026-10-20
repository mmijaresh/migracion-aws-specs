---
flow_id: "FL-FIJ-RT-TRANSFERENCIA_CARGAR_ARCHIVO_CMS"
name: "Transferencia Cargar Archivo Cms"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/transferenciacargararchivocms"
controller: "controllers/cf_tranferencias/C_cargar_archivo_cms.php"
view: "vf_tranferencias/v_cargar_archivo_cms.php"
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
# Transferencia Cargar Archivo Cms

> **Identificador del Flujo:** `FL-FIJ-RT-TRANSFERENCIA_CARGAR_ARCHIVO_CMS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_tranferencias/C_cargar_archivo_cms.php`  
> **Permiso ID:** `100` | **Ruta:** `/transferenciacargararchivocms`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Transferencia Cargar Archivo Cms** (`/transferenciacargararchivocms`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_tranferencias/C_cargar_archivo_cms.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/transferenciacargararchivocms` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/transferenciacargararchivocms)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_tranferencias/C_cargar_archivo_cms.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_tranferencias/v_cargar_archivo_cms.php) |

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
    A["🟢 Inicio: Acceso a Cargar Archivo CMS"] --> B["Seleccionar Archivo de Listado de Edificios CMS"]
    B --> C["Hacer Clic en Procesar Archivo CMS"]
    C --> D["Cargar Fichero en Servidor (uploads/file_listado_edificios_cms/)"]

    D --> E["Ejecutar Ingesta SQL Masiva mediante uploadDataCMS"]
    E --> F{"¿Procesamiento SQL Exitoso?"}
    F -- "Si" --> G["Desplegar Confirmación Exitosa de Actualización CMS"]
    F -- "No" --> H["Desplegar Mensaje con Inconsistencias de Carga"]
    
    G --> Z["🔴 Fin del Proceso"]
    H --> Z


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

    U->>FE: 1. Navega a /transferenciacargararchivocms e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_tranferencias/C_cargar_archivo_cms.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/transferenciacargararchivocms)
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

> **Dominio:** Fija  
> **Módulo:** Transferencias / Carga Masiva  
> **Ruta URL:** `http://po.localhost/obra2.0/cargarCMS`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_tranferencias/C_cargar_archivo_cms.php`  
> - Vista: `obra2.0/application/views/vf_tranferencias/v_cargar_archivo_cms.php`  
> - Modelo: `obra2.0/application/models/mf_tranferencias/m_tranferencia_cms.php`  
> **Permisos DB:** Permiso Padre `ID_PERMISO_PADRE_NUEVO_MODELO_TRANSFERENCIAS` / Permiso Hijo `350` / Módulo Paquetizado

---
#### 9.9.1 Descripcion General del Proceso

El subproceso **Cargar Archivo CMS** gestiona la importación de datos de proyectos de edificación y Crecimiento Vertical derivados de la plataforma CMS. Permite a los analistas subir el archivo de listado de edificios para sincronizar las oportunidades comerciales y factibilidad técnica de redes fijas en inmuebles multifamiliares y corporativos.

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Cargar Archivo CMS"] --> B["Seleccionar Archivo de Listado de Edificios CMS"]
    B --> C["Hacer Clic en Procesar Archivo CMS"]
    C --> D["Cargar Fichero en Servidor (uploads/file_listado_edificios_cms/)"]

    D --> E["Ejecutar Ingesta SQL Masiva mediante uploadDataCMS"]
    E --> F{"¿Procesamiento SQL Exitoso?"}
    F -- "Si" --> G["Desplegar Confirmación Exitosa de Actualización CMS"]
    F -- "No" --> H["Desplegar Mensaje con Inconsistencias de Carga"]
    
    G --> Z["🔴 Fin del Proceso"]
    H --> Z
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Validaciones y Procesamiento Backend
- **Directorio Destino:** `./uploads/file_listado_edificios_cms/`.
- **Sobreescritura Limpia:** Remueve archivos previos homónimos antes de la carga de datos.
- **Procesamiento de Base de Datos:** `uploadDataCMS` procesa los registros de edificaciones actualizando el estado de factibilidad de Crecimiento Vertical en PlanObra.