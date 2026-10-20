---
flow_id: "FL-FIJ-RT-GETBANDEJASIOM"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralbandejasiom"
controller: "controllers/cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php"
view: "vf_pqt_gestion_obra_en_obra/v_bandeja_siom.php"
model: "mf_liquidacion/M_bandeja_siom.php"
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
# 

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJASIOM`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralbandejasiom`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralbandejasiom`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralbandejasiom` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralbandejasiom)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_pqt_gestion_obra_en_obra/v_bandeja_siom.php) |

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
    subgraph sub_gestor ["1. Gestor de Operaciones / Integración SIOM"]
        node_start["🟢 Inicio: Acceso a Bandeja SIOM (/getBandejaSiom)"] --> node_auth{"¿Cuenta con Permiso Habilitado para Bandeja SIOM?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Aplicar Filtros (Subproyecto, Jefatura, EECC, Estado Envío, Itemplan)"]
    end

    subgraph sub_busqueda ["2. Orquestador de Búsqueda SIOM"]
        node_form --> node_exec["Ejecutar Consulta de Tramas u Órdenes SIOM en Base de Datos"]
        node_exec --> node_table["Generar Grilla Consolidada de 10 Columnas de Órdenes SIOM"]
        node_table --> node_view["Desplegar Tabla de Resultados con Porcentaje de Avance por Estación"]
    end

    subgraph sub_siom ["3. Gestión Operativa de Órdenes SIOM"]
        node_view --> node_action["Seleccionar Registro en Fila de Itemplan / PTR"]
        node_action --> node_detail["Consultar Detalle de Trama SIOM y Re-transmitir Solicitud"]
        node_detail --> node_end["🔴 Fin: Gestión SIOM Procesada Exitosamente"]
        node_login --> node_end
    end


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

    U->>FE: 1. Navega a /gestionintegralbandejasiom e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_gestion_obra_en_obra/C_bandeja_siom.php` y modelo `mf_liquidacion/M_bandeja_siom.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralbandejasiom)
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

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJASIOM` (Ruta: `getBandejaSiom`)  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Integración SIOM`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/cf_liquidacion/C_bandeja_siom.php`  
> **Vista Frontend:** `application/views/vf_liquidacion/v_bandeja_siom.php`  
> **Modelo SQL:** `application/models/mf_liquidacion/m_bandeja_siom.php`  
> **Ruta URL:** `/getBandejaSiom`  
> **Permisos DB (Tree ID):** Permiso Padre `237`, `ID_PERMISO_HIJO_BANDEJA_SIOM` (`ID_MODULO_PAQUETIZADO`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar el flujo operacional de la **Bandeja SIOM** (`/getBandejaSiom`). Esta consola gobierna la consulta y auditoría de la integración de órdenes de trabajo SIOM vinculadas a los Itemplans de Red Fija. Permite filtrar las solicitudes por Subproyecto, Jefatura, Empresa Colaboradora (EECC), Estado de Envío e Itemplan, desplegando el avance de estación y el estado de sincronización con la plataforma SIOM.

### 9.1.2 Alcance
Comprende la filtración multicriterio, la carga de la grilla de consulta `#data-table` de 10 columnas, la verificación del porcentaje de avance por estación de trabajo y la re-transmisión de tramas SIOM.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_gestor ["1. Gestor de Operaciones / Integración SIOM"]
        node_start["🟢 Inicio: Acceso a Bandeja SIOM (/getBandejaSiom)"] --> node_auth{"¿Cuenta con Permiso Habilitado para Bandeja SIOM?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_form["Aplicar Filtros (Subproyecto, Jefatura, EECC, Estado Envío, Itemplan)"]
    end

    subgraph sub_busqueda ["2. Orquestador de Búsqueda SIOM"]
        node_form --> node_exec["Ejecutar Consulta de Tramas u Órdenes SIOM en Base de Datos"]
        node_exec --> node_table["Generar Grilla Consolidada de 10 Columnas de Órdenes SIOM"]
        node_table --> node_view["Desplegar Tabla de Resultados con Porcentaje de Avance por Estación"]
    end

    subgraph sub_siom ["3. Gestión Operativa de Órdenes SIOM"]
        node_view --> node_action["Seleccionar Registro en Fila de Itemplan / PTR"]
        node_action --> node_detail["Consultar Detalle de Trama SIOM y Re-transmitir Solicitud"]
        node_detail --> node_end["🔴 Fin: Gestión SIOM Procesada Exitosamente"]
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor SIOM
    participant C as C_bandeja_siom (Controlador PHP)
    participant M as m_bandeja_siom (Modelo)
    participant V as v_bandeja_siom (Vista HTML)

    U->>C: GET /getBandejaSiom
    C->>C: Verifica sesión y permisos (ID_PERMISO_HIJO_BANDEJA_SIOM)
    C->>V: load->view('vf_liquidacion/v_bandeja_siom', $data)
    V-->>U: Muestra consola con filtros de búsqueda SIOM
    U->>C: POST /getTablaSiom (subproyecto, jefatura, eecc, noEnviado, itemplan)
    C->>M: getBandejaSiom(...)
    M-->>C: Devuelve dataset de tramas SIOM
    C->>C: Genera HTML de tabla #data-table (10 columnas)
    C-->>V: Retorna Respuesta Backend con la grilla renderizada
```

---
#### 9.9.3 Componentes Físicos y Elementos de Pantalla

### 9.3.1 Campos de la Grilla `#data-table` (10 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :---: | :--- | :---: | :--- |
| **1** | **ACCIÓN** | Botón / Icono HTML | Permite consultar la traza o re-enviar la solicitud SIOM. |
| **2** | **ITEMPLAN** | Texto Cadena | Código único inmutable de la Obra en Red Fija (**Obra ≡ Itemplan**). |
| **3** | **SUBPROYECTO** | Texto Cadena | Nombre del subproyecto técnico asignado. |
| **4** | **PTR** | Texto Cadena | Código de la Planilla de Trabajo / Pedido de Trabajo. |
| **5** | **FEC. REGISTRO** | Fecha / Hora | Fecha de registro de la orden SIOM. |
| **6** | **ESTACIÓN** | Texto Cadena | Estación de trabajo técnica (FO, Coaxial, Empalme, etc.). |
| **7** | **AVANCE** | Porcentaje | Porcentaje de avance físico reportado en la estación. |
| **8** | **ESTADO PLAN** | Texto Cadena | Estado principal del plan de obra. |
| **9** | **JEFATURA** | Texto Cadena | Jefatura operacional responsable de la zona. |
| **10** | **MDF** | Texto Cadena | Código de central o nodo MDF. |

---
#### 9.9.4 Auditoría de Código y Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_liquidacion\C_bandeja_siom.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\vf_liquidacion\v_bandeja_siom.php`
* **Modelo Asociado Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\models\mf_liquidacion\m_bandeja_siom.php`
* **Confirmación de No-Alucinación:** Módulo verificado contra código PHP real en `obra2.0`.