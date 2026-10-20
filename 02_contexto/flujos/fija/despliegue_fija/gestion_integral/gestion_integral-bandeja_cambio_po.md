---
flow_id: "FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_CAMBIO_PO"
name: "Gestion Integral Bandeja Cambio Po"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralbandejacambiopo"
controller: "controllers/cf_plan_obra/C_bandeja_cambio_po.php"
view: "vf_plan_obra/v_bandeja_cambio_po.php"
model: "mf_plan_obra/M_bandeja_cambio_po.php"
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
# Gestion Integral Bandeja Cambio Po

> **Identificador del Flujo:** `FL-FIJ-RT-GESTION_INTEGRAL_BANDEJA_CAMBIO_PO`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_plan_obra/C_bandeja_cambio_po.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralbandejacambiopo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Gestion Integral Bandeja Cambio Po** (`/gestionintegralbandejacambiopo`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_plan_obra/C_bandeja_cambio_po.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralbandejacambiopo` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralbandejacambiopo)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_plan_obra/C_bandeja_cambio_po.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_bandeja_cambio_po.php) |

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
    A["🟢 Inicio: Acceso a Bandeja Cambio PO / Complejidad"] --> B["Ingresar Itemplan en Formulario"]
    B --> C["Cargar Estaciones Disponibles para el Itemplan"]
    C --> D["Seleccionar Estacion de Diseno"]
    D --> E["Cargar Codigos de PO Asociados a la Estacion"]
    E --> F["Seleccionar Codigo PO o Dejar Vacio para Nueva PO"]
    F --> G["Hacer Clic en Registrar Solicitud"]
    G --> H["Actualizar Grilla Principal de Registros"]

    H --> I{"Seleccionar Registro en Grilla"}
    I -- "Abrir Modal Generar PO Complejidad" --> J["Abrir Modal Cambio Complejidad PO"]
    J --> K["Validar Complejidad de Diseno del Itemplan"]
    
    K --> L{"¿Requiere Parametros Adicionales (Amplificador/Troba)?"}
    L -- "Si (Estacion Coaxial/HFC)" --> M["Ingresar Cantidad de Amplificadores o Trobas"]
    L -- "No (Diseno Estandar)" --> N["Seleccionar Tipo de Complejidad de Diseno"]
    
    M --> N
    N --> O["Hacer Clic en Generar PO"]
    O --> P{"Validar Reglas de Emision PO"}
    
    P -- "Obra No Liquidada / Error Partida" --> Q["Desplegar Mensaje de Error Operativo"]
    Q --> J
    
    P -- "Validacion Conforme" --> R["Generar Nueva PO con Partidas de Complejidad"]
    R --> S["🔴 Fin del Proceso: PO Registrada Exitosamente"]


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

    U->>FE: 1. Navega a /gestionintegralbandejacambiopo e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_plan_obra/C_bandeja_cambio_po.php` y modelo `mf_plan_obra/M_bandeja_cambio_po.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralbandejacambiopo)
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
> **Ruta URL:** `http://po.localhost/obra2.0/getBandejaCambioPo`  
> **Componentes Físicos Audita 1:1:**  
> - Controlador: `obra2.0/application/controllers/cf_plan_obra/C_bandeja_cambio_po.php`  
> - Vista: `obra2.0/application/views/vf_plan_obra/v_bandeja_cambio_po.php`  
> - Modelo: `obra2.0/application/models/mf_plan_obra/m_bandeja_cambio_po.php`  
> **Permisos DB:** Permiso Padre `237` / Permiso Hijo `186` / Módulo Paquetizado

---
#### 9.9.1 Descripcion General del Proceso

La **Bandeja de Cambio de PO y Generación de PO por Complejidad de Diseño** es la interfaz especializada para gestionar la recategorización de complejidad en el diseño de obras y autorizar la emisión de nuevas Órdenes de Pedido (PO) asociadas. Permite a los diseñadores y supervisores de proyectos ingresar el Itemplan, seleccionar la estación de diseño aplicable y vincular o actualizar el código de PO para generar las partidas tarifarias según el nivel de complejidad del proyecto (incluyendo parámetros específicos como cantidad de amplificadores o trobas cuando aplique).

---
#### 9.9.2 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    A["🟢 Inicio: Acceso a Bandeja Cambio PO / Complejidad"] --> B["Ingresar Itemplan en Formulario"]
    B --> C["Cargar Estaciones Disponibles para el Itemplan"]
    C --> D["Seleccionar Estacion de Diseno"]
    D --> E["Cargar Codigos de PO Asociados a la Estacion"]
    E --> F["Seleccionar Codigo PO o Dejar Vacio para Nueva PO"]
    F --> G["Hacer Clic en Registrar Solicitud"]
    G --> H["Actualizar Grilla Principal de Registros"]

    H --> I{"Seleccionar Registro en Grilla"}
    I -- "Abrir Modal Generar PO Complejidad" --> J["Abrir Modal Cambio Complejidad PO"]
    J --> K["Validar Complejidad de Diseno del Itemplan"]
    
    K --> L{"¿Requiere Parametros Adicionales (Amplificador/Troba)?"}
    L -- "Si (Estacion Coaxial/HFC)" --> M["Ingresar Cantidad de Amplificadores o Trobas"]
    L -- "No (Diseno Estandar)" --> N["Seleccionar Tipo de Complejidad de Diseno"]
    
    M --> N
    N --> O["Hacer Clic en Generar PO"]
    O --> P{"Validar Reglas de Emision PO"}
    
    P -- "Obra No Liquidada / Error Partida" --> Q["Desplegar Mensaje de Error Operativo"]
    Q --> J
    
    P -- "Validacion Conforme" --> R["Generar Nueva PO con Partidas de Complejidad"]
    R --> S["🔴 Fin del Proceso: PO Registrada Exitosamente"]
```

---
#### 9.9.3 Subprocesos y Acciones de Interfaz

### 3.1. Formulario de Registro de Cambio PO
- **Itemplan:** Campo de texto (máximo 13 caracteres) con autocompletado de estaciones asociadas al proyecto al digitar.
- **Estación:** Selector desplegable filtrado únicamente con estaciones de diseño aplicables al Itemplan.
- **PO (Código PO):** Selector dinámico que lista los códigos de PO de diseño registrados para la combinación de Itemplan y estación.
- **Botón Registrar:** Persiste la asociación de Itemplan, estación y código PO en la bandeja operativa.

### 3.2. Grilla Principal (5 Columnas)
1. **Acción:** Botón de icono para abrir la ventana modal de generación de PO por complejidad de diseño.
2. **Itemplan:** Código único del proyecto.
3. **Subproyecto:** Descripción del subproyecto en ejecución.
4. **Estación:** Nombre de la estación de diseño.
5. **PO:** Código de la Orden de Pedido registrada.

### 3.3. Modal Generar PO Complejidad de Diseño
- **Selección de Complejidad:** Desplegable de niveles de complejidad técnica para la estación seleccionada.
- **Campos Condicionales de Coaxial / HFC:**
  - **Cantidad Amplificador:** Campo numérico disponible para estaciones coaxiales específicas.
  - **Cantidad Troba:** Campo numérico disponible para proyectos de red HFC.
- **Validaciones de Negocio para Emisión PO:**
  1. La obra debe encontrarse en estado liquidado o apto para diseño.
  2. No debe existir una PO de diseño previamente emitida duplicada.
  3. La obra debe contar con PO de material si la regla de subproyecto lo exige.
  4. El catálogo tarifario debe contar con las partidas configuradas para el nivel de complejidad seleccionado.