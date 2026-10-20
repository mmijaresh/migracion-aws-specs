---
flow_id: "FL-FIJ-RT-BANDEJAIPMCV"
name: "Flujo Oficial de Bandeja ItemPlan Madre CV Integral"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 346
route: "/bandejaIPMCV"
controller: "controllers/cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php"
view: "vf_crecimiento_vertical/v_bandeja_ipm_cv_integral.php"
model: "mf_crecimiento_vertical/M_crecimiento_vertical.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-052"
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

# Flujo Oficial de Bandeja ItemPlan Madre CV Integral

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJAIPMCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php`  
> **Permiso ID:** `346` | **Ruta:** `/bandejaIPMCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Bandeja ItemPlan Madre CV Integral** (`/bandejaIPMCV`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/bandejaIPMCV` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/bandejaIPMCV)** | **A / R** | C | I | **C** (Valida Permiso 346) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_bandeja_ipm_cv_integral.php) |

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
    A["🟢 Inicio: Acceso a Bandeja ItemPlan Madre CV Integral (/bandejaIPMCV - Permiso 346)"] --> B["Consulta y Carga de Itemplanes Madre Integrales"]
    B --> C["Desplegar Grilla Dinámica (#data-table)"]
    
    C --> D{"¿Qué Acción Ejecuta el Administrador?"}
    
    D -- Ver Obras Hijas --> E["Modal de Detalle de Itemplanes Hijos (Modal de Confirmación)"]
    E --> F["🔴 Consulta de Hijas Presentada"]
    
    D -- Editar Madre --> G["Modal de Actualización de Itemplan Madre (Modal de Confirmación)"]
    G --> H["Guardar Cambios y Refrescar Grilla"]
    H --> I["🔴 Itemplan Madre Actualizado"]
    
    D -- Descargar Carta PDF --> J["Descargar Archivo PDF de Autorización (carta_pdf)"]
    J --> K["🔴 Documento PDF Descargado"]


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

    U->>FE: 1. Navega a /bandejaIPMCV e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_bandeja_ipm_cv_integral.php` y modelo `mf_crecimiento_vertical/M_crecimiento_vertical.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/bandejaIPMCV)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/bandejaIPMCV`  
> **ID Permiso DB:** `346` (`Bandeja IPM CV Integral`, Padre ID `233`, Módulo Paquetizado)  
> **Controlador Backend:** `C_bandeja_ipm_cv_integral.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_bandeja_ipm_cv_integral.php` (`application/views/vf_crecimiento_vertical/`)  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente línea a línea en controlador y vista física en PC)

#### 9.9.1 Objetivo y Alcance

Permitir la consulta, seguimiento y administración centralizada de los **Itemplanes Madre de Crecimiento Vertical Integral**. Facilita la visualización de la relación Jerárquica Madre/Hija (desglose de obras hijas asociadas), edición de datos de cabecera y descarga de la carta de compromiso/autorización en PDF.

#### 9.9.2 Diagrama de Flujo de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja ItemPlan Madre CV Integral (/bandejaIPMCV - Permiso 346)"] --> B["Consulta y Carga de Itemplanes Madre Integrales"]
    B --> C["Desplegar Grilla Dinámica (#data-table)"]
    
    C --> D{"¿Qué Acción Ejecuta el Administrador?"}
    
    D -- Ver Obras Hijas --> E["Modal de Detalle de Itemplanes Hijos (openModalGetHijos)"]
    E --> F["🔴 Consulta de Hijas Presentada"]
    
    D -- Editar Madre --> G["Modal de Actualización de Itemplan Madre (openModalUpdate)"]
    G --> H["Guardar Cambios y Refrescar Grilla"]
    H --> I["🔴 Itemplan Madre Actualizado"]
    
    D -- Descargar Carta PDF --> J["Descargar Archivo PDF de Autorización (carta_pdf)"]
    J --> K["🔴 Documento PDF Descargado"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
|---|---|---|---|
| `openModalGetHijos(this)` | Enlace Dinámico | `Cantidad de Hijas (cant_hijos)` | Dispara el modal interactivo para listar todos los Itemplanes Hijos vinculados. |
| `openModalUpdate(this)` | Botón de Acción (`zmdi-edit`) | `Editar ItemPlan Madre` | Abre la ventana modal para modificar atributos de la obra madre. |
| `<a download href="...">` | Botón de Acción (`zmdi-collection-pdf`) | `Descargar Carta` | Descarga directa del expediente/carta de autorización en formato PDF. |

### 9.3.2 Campos y Datos de Negocio (Grilla `#data-table`)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|---|---|---|---|
| Columna 1 | `ITEMPLAN MADRE` | Texto (Código) | Identificador único del Itemplan Madre (`itemplan_m_cv`). |
| Columna 2 | `ITEMPLAN HIJOS` | Numérico / Enlace | Contador y acceso directo a las obras hijas derivadas. |
| Columna 3 | `NOMBRE` | Texto | Nombre descriptivo del proyecto de edificación. |
| Columna 4 | `PROYECTO` | Texto | Dominio de proyecto (Crecimiento Vertical / OP). |
| Columna 5 | `SUB PROYECTO` | Texto | Subproyecto específico de fibra vertical. |
| Columna 6 | `PRIORIDAD` | Texto | Nivel de prioridad operativa de la obra. |
| Columna 7 | `EECC` | Texto | Empresa Colaboradora adjudicada. |
| Columna 8 | `ESTADO` | Texto | Estado de la obra madre (`Activo`, `Cerrado`, `En Ejecución`). |

### 9.3.3 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
|---|---|---|---|
| `EXC-IPM-001` | Itemplan Madre sin obras hijas asociadas (`cant_hijos = 0`). | Enlace de consulta inactivo (sin evento click). | *(Enlace no interactivo)* |

#### 9.9.4 Puntos de Integración y Reglas de Negocio Vinculadas

1. **Jerarquía Madre/Hija (DDD - Bounded Context Crecimiento Vertical):**  
   Vincular N obras hijas atómicas al Itemplan Madre (`itemplan_m_cv`), consolidando avances presupuestales y de certificación.

#### 9.9.5 Reglas de Negocio Catalogadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso por Perfil RBAC (Permiso DB `346`).
- `RN-FIJ-010`: Estructura Jerárquica Madre/Hija en Proyectos Integrales.