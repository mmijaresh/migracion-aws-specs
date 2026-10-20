---
flow_id: "FL-FIJ-RT-BANEDITCV"
name: "Flujo Oficial de Bandeja de Gestión de Edificios (Bandeja Edit CV)"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 233
route: "/banEditCV"
controller: "controllers/cf_crecimiento_vertical/C_bandeja_edit_cv.php"
view: "vf_crecimiento_vertical/v_bandeja_edit_cv.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-051"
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

# Flujo Oficial de Bandeja de Gestión de Edificios (Bandeja Edit CV)

> **Identificador del Flujo:** `FL-FIJ-RT-BANEDITCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_bandeja_edit_cv.php`  
> **Permiso ID:** `233` | **Ruta:** `/banEditCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja de Gestión de Edificios (Bandeja Edit CV)** (`/banEditCV`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_bandeja_edit_cv.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/banEditCV` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/banEditCV)** | **A / R** | C | I | **C** (Valida Permiso 233) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_bandeja_edit_cv.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_bandeja_edit_cv.php) |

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
    A["🟢 Inicio: Acceso a Bandeja Gestión CV (/banEditCV - Permiso 233)"] --> B["Cargar Filtros de Búsqueda (Itemplan, Proyecto, Estado Plan, Operador)"]
    B --> C["Acción: Filtrar Tabla de Predios/Edificios (filtrarTabla)"]
    C --> D["Desplegar Grilla de Obras (#data-table)"]
    
    D --> E{"¿Qué Operación Ejecuta el Usuario?"}
    
    E -- Editar Obra --> F["Redirigir a Consola de Edición Detallada (/editCV2?item=ITEMPLAN)"]
    F --> G["🔴 Edición Gestionada en /editCV2"]
    
    E -- Cancelar Obra --> H["Formulario Modal de Cancelación (Motivo y Comentario)"]
    H --> I["Ejecutar cancelItemplanCV (m_bandeja_edit_cv->cancelItemplanCV)"]
    I --> J["Actualizar Estado Plan a CANCELADO y Recargar Tabla"]
    J --> K["🔴 Obra Cancelada Exitosamente"]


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

    U->>FE: 1. Navega a /banEditCV e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_bandeja_edit_cv.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/banEditCV)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/banEditCV`  
> **ID Permiso DB:** `233` (`Bandeja Gestión CV`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_bandeja_edit_cv.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_bandeja_edit_cv.php` (`application/views/vf_crecimiento_vertical/`)  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista física en PC)

#### 9.9.1 Objetivo y Alcance

Proporcionar la consola principal de búsqueda, filtrado, edición y cancelación de obras de Crecimiento Vertical (Cableado de Edificios Residenciales y Negocios). Permite redirigir a la edición detallada de la obra (`/editCV2`) o ejecutar la cancelación justificada de un Itemplan con la liberación de su estado presupuestal.

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Gestión CV (/banEditCV - Permiso 233)"] --> B["Cargar Filtros de Búsqueda (Itemplan, Proyecto, Estado Plan, Operador)"]
    B --> C["Acción: Filtrar Tabla de Predios/Edificios (filtrarTabla)"]
    C --> D["Desplegar Grilla de Obras (#data-table)"]
    
    D --> E{"¿Qué Operación Ejecuta el Usuario?"}
    
    E -- Editar Obra --> F["Redirigir a Consola de Edición Detallada (/editCV2?item=ITEMPLAN)"]
    F --> G["🔴 Edición Gestionada en /editCV2"]
    
    E -- Cancelar Obra --> H["Formulario Modal de Cancelación (Motivo y Comentario)"]
    H --> I["Ejecutar cancelItemplanCV (m_bandeja_edit_cv->cancelItemplanCV)"]
    I --> J["Actualizar Estado Plan a CANCELADO y Recargar Tabla"]
    J --> K["🔴 Obra Cancelada Exitosamente"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `#itemplanFil` | Campo de Texto | `Itemplan` | Filtra el listado por código específico de obra. |
| `#nomProy` | Campo de Texto | `Nombre Proyecto` | Filtra por nombre o descripción del edificio/predio. |
| `#estadoPlan` | Dropdown | `Estado Plan` | Filtra por estado operativo de la obra (`getEstadosItemplan`). |
| `#operador` | Campo de Texto | `Operador` | Filtra por el operador de telecomunicaciones asignado. |
| Botón Filtrar | Botón de Acción | `Buscar` | Invoca la función Servicio Backend `filtrarTabla()` para refrescar `#data-table`. |
| `<a href="editCV2?item=...">` | Ícono / Enlace (`editar.ico`) | `Editar` | Redirige al formulario de edición completa del predio (`/editCV2`). |
| `cancelItemplanCV(this)` | Ícono / Botón (`cancelar_equis.png`) | `Cancelar` | Dispara el flujo modal de cancelación del Itemplan. |

### 9.3.2 Campos y Datos de Negocio (Grilla de Obras `#data-table`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| Columna 1 | `[Editar]` | Enlace de Acción | Redirección directa al subflujo de edición `/editCV2`. |
| Columna 2 | `Itemplan` | Texto (Código) | Código único de obra de Crecimiento Vertical. |
| Columna 3 | `Fase` | Texto / Año | Año de fase presupuestal. |
| Columna 4 | `Estado` | Texto | Estado plan actual de la obra. |
| Columna 5 | `Nombre Proyecto` | Texto | Nombre del predio o edificio residencial/negocio. |
| Columna 6 | `SubProyecto` | Texto | Tipo de subproyecto de verticalización. |
| Columna 7 | `Operador` | Texto | Operador asignado. |
| Columna 8 | `Constructora` | Texto | Empresa constructora del edificio. |
| Columna 9 | `[Cancelar]` | Botón de Acción | Permite cancelar el Itemplan si no se encuentra en estado `CANCELADO`. |

### 9.3.3 Contenedores y Alertas Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
|---|---|---|---|
| Alert Excepción | Alerta de Sistema | `Su sesion expiro, porfavor vuelva a logearse.` | Notificación si expira el token de sesión. |
| `#data-table` | Tabla Dinámica | `Listado de Obras Pre-Registro` | Visualización en tiempo real de obras filtradas. |

### 9.3.4 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-EDIT-001` | Intento de cancelación sin ingresar motivo o comentario. | Bloqueo del envío Servicio Backend. | `Ingrese motivo y comentario de cancelación` |
| `EXC-EDIT-002` | Obra en estado CANCELADO. | Ocultamiento del botón de acción cancelar (`cancelar_equis.png`). | *(Botón no renderizado)* |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Navegación Hacia Edición Detallada (`/editCV2`):**  
   Al presionar el ícono de edición (`editar.ico`), la aplicación transfiere el parámetro `item` al controlador `C_bandeja_edit_cv_negocio.php` (`/editCV2`), donde se realiza la captura de pisos, departamentos, CTOs y datos técnicos del edificio.

2. **Cancelación Directa de Itemplan:**  
   Al cancelar una obra (`cancelarItemplanCV`), se libera el registro y se actualiza la tabla de auditoría con el motivo (`getMotivoAllByOrigen`) y el usuario en sesión.

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso y Autorización RBAC (Permiso DB `233`).
- `RN-FIJ-010`: Cancelación de Itemplan y Auditoría de Motivos.