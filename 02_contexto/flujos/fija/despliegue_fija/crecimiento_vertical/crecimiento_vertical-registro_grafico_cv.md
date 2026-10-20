---
flow_id: "FL-FIJ-RT-REGGRAFCV"
name: "Flujo Oficial de Registro Gráfico CV"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 344
route: "/regGrafCV"
controller: "controllers/cf_crecimiento_vertical/C_registro_grafico_cv.php"
view: "vf_crecimiento_vertical/v_registro_grafico_cv.php"
model: "mf_crecimiento_vertical/m_registro_grafico_cv.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-063"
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

# Flujo Oficial de Registro Gráfico CV

> **Identificador del Flujo:** `FL-FIJ-RT-REGGRAFCV`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_crecimiento_vertical/C_registro_grafico_cv.php`  
> **Permiso ID:** `344` | **Ruta:** `/regGrafCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`


## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Flujo Oficial de Registro Gráfico CV** (`/regGrafCV`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_crecimiento_vertical/C_registro_grafico_cv.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/regGrafCV` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/regGrafCV)** | **A / R** | C | I | **C** (Valida Permiso 344) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_crecimiento_vertical/C_registro_grafico_cv.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_crecimiento_vertical/v_registro_grafico_cv.php) |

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
    start_node["🟢 Inicio: Acceso a Registro Gráfico CV (/regGrafCV - Permiso 344)"] --> act_load["Cargar Grilla de Obras (makeHTMLTablaConsulta)"]
    
    act_load --> gw_sirope{"❓ ¿Obra posee integración SIROPE?<br>(has_sirope == 1 o has_sirope_coax == 1)"}
    
    gw_sirope -- "Con SIROPE" --> act_button["Habilitar Botón Subir Archivo (Modal de Confirmación)"]
    gw_sirope -- "Sin SIROPE" --> act_warn["Mostrar Alerta Roja 'Sin Sirope'"]
    
    act_button --> act_upload["Cargar Archivo de Registro Gráfico (.dwg / .pdf)"]
    act_upload --> end_ok["🔴 Registro Gráfico Actualizado"]
    act_warn --> end_err["🔴 Carga Bloqueada por Falta de SIROPE"]

```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_crecimiento_vertical/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_crecimiento_vertical/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_crecimiento_vertical/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /regGrafCV e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_crecimiento_vertical/C_registro_grafico_cv.php` y modelo `mf_crecimiento_vertical/m_registro_grafico_cv.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.


## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |


## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/regGrafCV)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```


## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.


## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/regGrafCV`  
> **ID Permiso DB:** `344` (`REGISTRO GRAFICO CV`, Padre ID `233`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_registro_grafico_cv.php` (`application/controllers/cf_crecimiento_vertical/`)  
> **Vista Física UI:** `v_registro_grafico_cv.php` (`application/views/vf_crecimiento_vertical/`)  
> **Modelo SQL Backend:** `m_registro_grafico_cv.php` (`application/models/mf_crecimiento_vertical/`)  
> **Tablas DB Involucradas:** `planobra`, `subproyecto`, `estadoplan`, `empresacolab`, `estacion`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 pasos: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Consola operativa para la carga y actualización de archivos de Registro Gráfico (planos As-Built, diagramas de empalmes y rutas verticales) en obras de Crecimiento Vertical (CV). Evalúa previamente la disponibilidad de integración con SIROPE (Fibra Óptica `idEstacion = 5` o Coaxial `idEstacion = 2`).

### 9.1.2 Alcance y Componentes de Interfaz UI
Aplica a **Jefes de Obra EECC** y **Supervisores de Diseño TDP**. La pantalla integra:
- **Grilla DataTables (`#data-table`):** Despliega el listado de obras con las columnas `ACCIÓN`, `ITEMPLAN`, `ESTADO IP`, `PROYECTO`, `SUBPROYECTO`, `EMPRESA COLAB` y `ESTACIÓN`.
- **Controles de Validación:** Botón `Subir Archivo` (`openModalUpdate(this)`) disponible únicamente cuando `has_sirope == 1` o `has_sirope_coax == 1`. Si la obra no registra SIROPE, muestra la alerta roja `"Sin Sirope"`.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Acceso a Registro Gráfico CV (/regGrafCV - Permiso 344)"] --> act_load["Cargar Grilla de Obras (makeHTMLTablaConsulta)"]
    
    act_load --> gw_sirope{"❓ ¿Obra posee integración SIROPE?<br>(has_sirope == 1 o has_sirope_coax == 1)"}
    
    gw_sirope -- "Con SIROPE" --> act_button["Habilitar Botón Subir Archivo (openModalUpdate)"]
    gw_sirope -- "Sin SIROPE" --> act_warn["Mostrar Alerta Roja 'Sin Sirope'"]
    
    act_button --> act_upload["Cargar Archivo de Registro Gráfico (.dwg / .pdf)"]
    act_upload --> end_ok["🔴 Registro Gráfico Actualizado"]
    act_warn --> end_err["🔴 Carga Bloqueada por Falta de SIROPE"]
```

#### 9.9.3 Matriz Canónica de Componentes y Datos de Interfaz

### 9.3.1 Grilla de Resultados (`#data-table` / `$tbItemplans`)

| Columna | Encabezado en Pantalla | Campo BD / Array PHP | Lógica y Significado de Negocio |
|:---:|---|---|---|
| 1 | `ACCIÓN` | `$btnSubirArchivo` + `$btnEdit` | Muestra icono de carga (`openModalUpdate`) si cuenta con SIROPE o etiqueta "Sin Sirope" en rojo. |
| 2 | `ITEMPLAN` | `itemplan` | Código único de la obra CV. |
| 3 | `ESTADO IP` | `estadoPlanDesc` | Estado del Itemplan. |
| 4 | `PROYECTO` | `proyectoDesc` | Proyecto asignado (ej. Crecimiento Vertical). |
| 5 | `SUBPROYECTO` | `subProyectoDesc` | Subproyecto técnico. |
| 6 | `EMPRESA COLAB` | `empresaColabDesc` | Empresa Colaboradora / Contratista. |
| 7 | `ESTACIÓN` | `estacionDesc` | Estación operativa (ej. FO / COAXIAL). |

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Permisos DB
- **ID Permiso Hijo:** `344` (`REGISTRO GRAFICO CV`).
- **ID Permiso Padre:** `233` (`ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 233, 344, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `344`, Padre `233`).
- `RN-FIJ-010`: Obligatoriedad de As-Built y Registro Gráfico antes de liquidación.