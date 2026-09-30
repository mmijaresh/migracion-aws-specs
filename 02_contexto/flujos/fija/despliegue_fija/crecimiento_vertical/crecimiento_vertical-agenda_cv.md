---
flow_id: "FL-FIJ-RT-AGEDAEDI"
name: "Flujo Oficial de Agenda CV (Agenda de Edificios)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 321
route: "/agendaEdi"
controller: "controllers/cf_crecimiento_vertical/C_agenda_edificios.php"
view: "vf_crecimiento_vertical/v_agenda_edificios.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-048"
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
---

# Flujo Oficial de Agenda CV (Agenda de Edificios)

> **Identificador del Flujo:** `FL-FIJ-RT-AGEDAEDI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_agenda_edificios.php`  
> **Permiso ID:** `321` | **Ruta:** `/agendaEdi`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Agenda CV (Agenda de Edificios)** (`/agendaEdi`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_agenda_edificios.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/agendaEdi` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/agendaEdi)** | **A / R** | C | I | **C** (Valida Permiso 321) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_agenda_edificios.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_agenda_edificios.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |


## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Agenda CV (/agendaEdi - Permiso 321)"] --> B["Seleccionar Obra / Itemplan Pendiente de Cita"]
    B --> C["Consultar Historial de Citas Técnicas (geDetalleCitas)"]
    C --> D["Desplegar Detalle de Citas y Estado de Agenda"]
    
    D --> E{"¿Qué Operación Realiza el Usuario?"}
    
    E -- Registrar / Reagendar Cita --> F["Seleccionar Fecha, Banda Horaria y Motivo de Reagendamiento"]
    F --> G["Guardar Cita en Calendario de Trabajo"]
    G --> H["🔴 Cita Registrada / Reagendada Exitosamente"]
    
    E -- Cancelar Cita --> I["Seleccionar Motivo de Cancelación de Visita"]
    I --> J["Registrar Cancelación de Cita"]
    J --> K["🔴 Visita Cancelada"]


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_crecimiento_vertical/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_crecimiento_vertical/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /agendaEdi e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```


## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |


## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.


## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_agenda_edificios.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/agendaEdi)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/agendaEdi`  
> **ID Permiso DB:** `321` (`Agenda CV`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_agenda_edificios.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_agenda_edificios.php` (`application/views/vf_crecimiento_vertical/`)  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista física en PC)

#### 9.9.1 Objetivo y Alcance

Gestión del calendario y agenda de citas de inspección/ejecución para obras de Crecimiento Vertical (Edificios). Permite programar visitas técnicas con la Empresa Colaboradora (EECC), consultar el historial de citas por obra y gestionar reagendamientos o cancelaciones de visitas de campo.

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Agenda CV (/agendaEdi - Permiso 321)"] --> B["Seleccionar Obra / Itemplan Pendiente de Cita"]
    B --> C["Consultar Historial de Citas Técnicas (geDetalleCitas)"]
    C --> D["Desplegar Detalle de Citas y Estado de Agenda"]
    
    D --> E{"¿Qué Operación Realiza el Usuario?"}
    
    E -- Registrar / Reagendar Cita --> F["Seleccionar Fecha, Banda Horaria y Motivo de Reagendamiento"]
    F --> G["Guardar Cita en Calendario de Trabajo"]
    G --> H["🔴 Cita Registrada / Reagendada Exitosamente"]
    
    E -- Cancelar Cita --> I["Seleccionar Motivo de Cancelación de Visita"]
    I --> J["Registrar Cancelación de Cita"]
    J --> K["🔴 Visita Cancelada"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `.view_det` | Elemento Seleccionable | `Lista de Itemplanes` | Carga el historial de citas de la obra seleccionada (`geDetalleCitas`). |
| `#selectBandaHoraria` | Dropdown | `Banda Horaria` | Bloques de horario de atención disponibles en el día. |
| `#selectMotivo` | Dropdown | `Motivo` | Razón de reagendamiento o cancelación de la cita técnica. |
| Botón Agendar | Botón de Acción | `Agendar Cita` | Dispara el guardado de la visita técnica en el sistema. |

### 9.3.2 Campos y Datos de Negocio (Historial de Citas)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| Campo 1 | `Itemplan` | Texto (Código) | Código único de la obra de edificación. |
| Campo 2 | `Fecha Cita` | Fecha / Hora | Fecha y hora programada para la visita técnica. |
| Campo 3 | `Banda Horaria` | Texto | Franja horaria asignada (Mañana / Tarde). |
| Campo 4 | `Estado Cita` | Texto (Estado) | Estado de la cita (`Agendado`, `Reagendado`, `Atendido`, `Cancelado`). |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Gestión de Agenda de Campo en Crecimiento Vertical:**  
   Vincular la disponibilidad horaria de las Empresas Colaboradoras (EECC) con la fecha de inspección pactada con la Junta de Propietarios del edificio.

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `321`).
- `RN-FIJ-016`: Programación y Re-Agendamiento de Citas Técnicas CV.