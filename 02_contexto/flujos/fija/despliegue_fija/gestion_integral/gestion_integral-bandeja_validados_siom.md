---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_VALIDADOS_SIOM"
name: "Gestion Integral Bandeja Validados Siom"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralbandejavalidadossiom"
controller: "controllers/cf_siom_obra/C_bandeja_validados_siom.php"
view: "vf_siom_obra/v_bandeja_validados_siom.php"
model: "mf_siom_obra/M_bandeja_validados_siom.php"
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
# Gestion Integral Bandeja Validados Siom

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_VALIDADOS_SIOM`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_siom_obra/C_bandeja_validados_siom.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralbandejavalidadossiom`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestion Integral Bandeja Validados Siom** (`/gestionintegralbandejavalidadossiom`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_siom_obra/C_bandeja_validados_siom.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralbandejavalidadossiom` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralbandejavalidadossiom)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_siom_obra/C_bandeja_validados_siom.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_siom_obra/v_bandeja_validados_siom.php) |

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
    A["🟢 Inicio: Acceso a Bandeja Validados SIOM"] --> B["Cargar Filtros de Busqueda"]
    B --> C["Seleccionar Parametros: Subproyecto, EECC, Jefatura, Validado, SIROPE, Situacion"]
    C --> D["Ejecutar Consulta de Registros SIOM"]
    D --> E["Desplegar Grilla Principal de Validados SIOM"]

    E --> F{"Seleccionar Accion Operativa"}

    F -- "Consultar Historial SIOM" --> G["Abrir Modal Log Historial SIOM"]
    G --> H["Visualizar Traza: Tipo, Fecha, Usuario, Motivo y Comentario"]
    H --> Z["🔴 Fin del Proceso"]

    F -- "Observar Registro SIOM" --> I["Abrir Modal Observar SIOM"]
    I --> J["Ingresar Motivo de Observacion y Comentario"]
    J --> K["Registrar Marca de Observado y Actualizar Estado"]
    K --> E

    F -- "Liberar Observacion" --> L["Abrir Modal Desobservar SIOM"]
    L --> M["Ingresar Comentario de Desobservacion"]
    M --> N["Registrar Liberacion de Observado"]
    N --> E

    F -- "Descargar Expediente" --> O["Descargar Documento Expediente de Diseno"]
    O --> Z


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

    U->>FE: 1. Navega a /gestionintegralbandejavalidadossiom e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_siom_obra/C_bandeja_validados_siom.php` y modelo `mf_siom_obra/M_bandeja_validados_siom.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralbandejavalidadossiom)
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
> **Módulo:** Gestión Integral  
> **Ruta URL:** `http://po.localhost/obra2.0/banValSiom`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_siom_obra/C_bandeja_validados_siom.php`  
> - Vista: `obra2.0/application/views/vf_siom_obra/v_bandeja_validados_siom.php`  
> - Modelo: `obra2.0/application/models/mf_siom_obra/m_bandeja_validados_siom.php`  
> **Permisos DB:** `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL` / `ID_PERMISO_HIJO_BANDEJA_VALIDADOS_SIOM`

---
#### 9.9.1 Descripcion General del Proceso

La **Bandeja de Validados SIOM** es el componente de control y seguimiento operativo para la gestión de solicitudes y códigos SIOM vinculados a las obras de redes fijas. Permite a los gestores de operaciones, auditores y contratas consultar el estado de validación de los registros SIOM, gestionar discrepancias operativas mediante marcas de observación, descargar expedientes de diseño asociados y auditar la trazabilidad histórica de eventos registrados en la plataforma SIOM.

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Validados SIOM"] --> B["Cargar Filtros de Busqueda"]
    B --> C["Seleccionar Parametros: Subproyecto, EECC, Jefatura, Validado, SIROPE, Situacion"]
    C --> D["Ejecutar Consulta de Registros SIOM"]
    D --> E["Desplegar Grilla Principal de Validados SIOM"]

    E --> F{"Seleccionar Accion Operativa"}

    F -- "Consultar Historial SIOM" --> G["Abrir Modal Log Historial SIOM"]
    G --> H["Visualizar Traza: Tipo, Fecha, Usuario, Motivo y Comentario"]
    H --> Z["🔴 Fin del Proceso"]

    F -- "Observar Registro SIOM" --> I["Abrir Modal Observar SIOM"]
    I --> J["Ingresar Motivo de Observacion y Comentario"]
    J --> K["Registrar Marca de Observado y Actualizar Estado"]
    K --> E

    F -- "Liberar Observacion" --> L["Abrir Modal Desobservar SIOM"]
    L --> M["Ingresar Comentario de Desobservacion"]
    M --> N["Registrar Liberacion de Observado"]
    N --> E

    F -- "Descargar Expediente" --> O["Descargar Documento Expediente de Diseno"]
    O --> Z
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Filtros de Busqueda y Control de Registros
- **Subproyecto:** Selección de subproyecto específico.
- **Empresa Colaboradora (EECC):** Filtrado por contrata asignada.
- **Jefatura Zonal:** Filtrado por ámbito geográfico / jefatura regional.
- **Estado Validado:** Filtro por estado de validación operativa SIOM.
- **Estado SIROPE:** Filtro de sincronización con la plataforma SIROPE.
- **Situación Observada:** Filtro para segregar registros normales de registros marcados como observados.

### 3.2. Estructura de la Grilla Principal (11 Columnas)
1. **Acciones:** Iconos operativos para ver historial, gestionar observados y descargar expediente de diseño.
2. **Situación:** Estado de observación operativa del registro SIOM.
3. **Itemplan:** Código único identificador de la obra en PlanObra.
4. **Indicador:** Indicador de seguimiento del proyecto.
5. **SubProyecto:** Nombre descriptivo del subproyecto.
6. **Jefatura:** Jefatura regional de la obra.
7. **EECC:** Empresa colaboradora a cargo del trabajo.
8. **Estación:** Estación o tipo de infraestructura.
9. **Código SIOM:** Identificador único de la solicitud SIOM.
10. **Último Estado:** Último estado reportado por el sistema SIOM.
11. **Fecha Último Estado:** Estampa de tiempo de la última actualización.

### 3.3. Modales Operativos y Log Histórico
- **Modal Observar SIOM:** Permite congelar o advertir incidencias en el código SIOM seleccionando un motivo estandarizado y detallando las observaciones en un campo textual.
- **Modal Liberar Observación (Desobservar):** Permite retirar la marca de observado registrando la sustentación de la subsanación.
- **Modal Historial SIOM:** Presenta la cronología completa de auditoría detallando tipo de evento, fecha, usuario responsable, motivo y comentario.