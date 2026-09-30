---
flow_id: "FL-FIJ-RT-BANDEVCV"
name: "Flujo Oficial de Bandeja Devolución CV - Crecimiento Vertical"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 324
route: "/banDevCv"
controller: "controllers/cf_crecimiento_vertical/C_bandeja_devolucion_cv.php"
view: "vf_crecimiento_vertical/v_bandeja_devolucion_cv.php"
model: "mf_crecimiento_vertical/M_bandeja_devolucion_cv.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-050"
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

# Flujo Oficial de Bandeja Devolución CV - Crecimiento Vertical

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEVCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_bandeja_devolucion_cv.php`  
> **Permiso ID:** `324` | **Ruta:** `/banDevCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja Devolución CV - Crecimiento Vertical** (`/banDevCv`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_bandeja_devolucion_cv.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/banDevCv` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/banDevCv)** | **A / R** | C | I | **C** (Valida Permiso 324) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_bandeja_devolucion_cv.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_bandeja_devolucion_cv.php) |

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
    A["🟢 Inicio: Acceso a Bandeja Devolución CV (/banDevCv - Permiso 324)"] --> B["Cargar Lista de Obras en Devolución"]
    B --> C["Desplegar Menú de Acciones por Obra (zmdi-settings)"]
    
    C --> D{"¿Qué Acción Ejecuta el Gestor?"}
    
    D -- Reagendar Cita --> E["Formulario de Reagendamiento (Fecha, Banda Horaria, Contacto)"]
    E --> F["Guardar Cita e Inactivar Devolución (Acción = 1 - Reagendado)"]
    F --> G["🔴 Obra Re-Agendada Exitosamente"]
    
    D -- Cerrar Obra --> H["Formulario de Cancelación (Motivo y Comentario)"]
    H --> I{"¿Estado de Solicitud OC de Creación?"}
    
    I -- Atendida --> J["Generar Solicitud de Anulación OC (Tipo 4) + Anula POS Pendiente"]
    I -- Pendiente --> K["Cancelar Solicitud OC de Creación (Estado 3 - Cancelado)"]
    
    J --> L["Cambiar Estado Plan a SUSPENDIDO (ID 6) e Inactivar Devolución (Acción = 2)"]
    K --> L
    L --> M["🔴 Obra Cerrada y Suspendida"]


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

    U->>FE: 1. Navega a /banDevCv e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_bandeja_devolucion_cv.php` y modelo `mf_crecimiento_vertical/M_bandeja_devolucion_cv.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/banDevCv)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/banDevCv`  
> **ID Permiso DB:** `324` (`Bandeja Devolucion CV`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_bandeja_devolucion_cv.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_bandeja_devolucion_cv.php` (`application/views/vf_crecimiento_vertical/`)  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista física)

#### 9.9.1 Objetivo y Alcance

Gestionar el tratamiento operativo de las obras de Cableado de Edificios (Crecimiento Vertical) devueltas por las Empresas Colaboradoras (EECC) o los equipos de ingeniería/diseño. Permite la re-agendamiento de citas de campo o el cierre/cancelación definitivo de obras con generación automática de solicitudes de anulación de Órdenes de Compra (OC).

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Devolución CV (/banDevCv - Permiso 324)"] --> B["Cargar Lista de Obras en Devolución"]
    B --> C["Desplegar Menú de Acciones por Obra (zmdi-settings)"]
    
    C --> D{"¿Qué Acción Ejecuta el Gestor?"}
    
    D -- Reagendar Cita --> E["Formulario de Reagendamiento (Fecha, Banda Horaria, Contacto)"]
    E --> F["Guardar Cita e Inactivar Devolución (Acción = 1 - Reagendado)"]
    F --> G["🔴 Obra Re-Agendada Exitosamente"]
    
    D -- Cerrar Obra --> H["Formulario de Cancelación (Motivo y Comentario)"]
    H --> I{"¿Estado de Solicitud OC de Creación?"}
    
    I -- Atendida --> J["Generar Solicitud de Anulación OC (Tipo 4) + Anula POS Pendiente"]
    I -- Pendiente --> K["Cancelar Solicitud OC de Creación (Estado 3 - Cancelado)"]
    
    J --> L["Cambiar Estado Plan a SUSPENDIDO (ID 6) e Inactivar Devolución (Acción = 2)"]
    K --> L
    L --> M["🔴 Obra Cerrada y Suspendida"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `.actions__item` | Menú Desplegable (`zmdi-settings`) | `Acciones` | Despliega las opciones operativas para la obra devuelta seleccionada. |
| `.reage_ci` | Opción del Menú | `Agendar` | Abre el formulario para reagendar una nueva cita técnica de campo. |
| `.can_ci` | Opción del Menú | `Cerrar Obra` | Abre la ventana de cancelación definitiva de la obra y liberación de presupuesto. |
| `#inputFechaInicioRe` | Campo Fecha | `Fecha de Cita` | Define la nueva fecha para la visita de inspección/ejecución. |
| `#selectBandaHorariaRe` | Dropdown | `Banda Horaria` | Selecciona el bloque horario disponible para la cita. |
| `#selectMotivoCancela` | Dropdown | `Motivo de Cancelación` | Selecciona la causa justificada para el cierre de la obra. |
| `#inputDescCancela` | Área de Texto | `Descripción / Comentario` | Sustento detallado del motivo de cancelación de la obra. |

### 9.3.2 Campos y Datos de Negocio (Grilla de Obras en Devolución `#data-table`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| Columna 1 | `Acciones` | Botón / Menú | Menú interactivo de opciones (`Agendar`, `Cerrar Obra`). |
| Columna 2 | `Itemplan` | Texto (Código) | Código único identificador de la obra devuelta. |
| Columna 3 | `Orden Compra` | Texto (Código) | Número de la Orden de Compra (OC) asociada en SAP. |
| Columna 4 | `SubProyecto` | Texto | Descripción del subproyecto de Crecimiento Vertical. |
| Columna 5 | `Nombre Proyecto` | Texto | Nombre descriptivo del edificio o predio. |
| Columna 6 | `EECC` | Texto | Empresa Colaboradora asignada que devolvió la obra. |
| Columna 7 | `Fase` | Texto / Año | Año de fase presupuestal de la obra. |
| Columna 8 | `Estado Plan` | Texto | Estado actual del plan de obra. |
| Columna 9 | `ESTADO` | Texto | Estado operativo del registro de devolución (`Pendiente` / `Atendido`). |
| Columna 10 | `SITUACION` | Texto | Detalle circunstancial de la devolución. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
|---|---|---|---|
| Alert Excepción | Alerta de Sistema | `Su sesion expiro, porfavor vuelva a logearse.` | Notificación por pérdida de token o sesión de usuario activo. |
| SweetAlert Excepción | Alerta de Sistema | `No se pudo obtener información del itemplan` | Error al intentar consultar datos de la obra seleccionada. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-DEV-001` | Intento de reagendamiento sin seleccionar banda horaria o fecha. | Bloqueo de registro y solicitud de selección. | `Seleccione banda horaria y fecha` |
| `EXC-DEV-002` | Cierre de obra sin ingresar motivo o comentario. | Rechazo de la solicitud de cancelación. | `Hubo un error al recibir el motivo / comentario` |
| `EXC-DEV-003` | Cierre de obra con Solicitud OC en estado Atendido. | Creación automática de Solicitud de Anulación de OC (Tipo 4) y cambio de obra a Suspendido. | `SOLICITUD ANULACION OC CREADA` |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Gestión Asíncrona de Anulación de OC (SAP ERP / GETEC):**  
   Al cancelar una obra con OC de creación atendida, el sistema genera automáticamente una **Solicitud de Anulación de OC (Tipo 4)** (`solicitud_oc_anulacion`), registrando PEP1, PEP2, Cesta y Posición para su procesamiento presupuestal.

2. **Suspensión de Obra:**  
   El plan de obra pasa automáticamente a estado **SUSPENDIDO (`ID_ESTADO_SUSPENDIDO = 6`)**, respaldando en auditoría el estado previo (`estado_ant_suspendido`).

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso y Autorización por Perfil RBAC (Permiso DB `324`).
- `RN-FIJ-010`: Suspensión y Cierre de Obras con Anulación de Solicitud OC.
- `RN-FIJ-016`: Re-Agendamiento de Citas Técnicas en Crecimiento Vertical.