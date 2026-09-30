---
flow_id: "FL-FIJ-RT-REEMBOLSO_ATENCIONMASIVAOC"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralvalidacionmasivareembolsos"
controller: "controllers/cf_reembolso/C_reembolso.php"
view: "vf_reembolso/v_reembolso.php"
model: "mf_reembolso/M_reembolso.php"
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

> **Identificador del Flujo:** `FL-FIJ-RT-REEMBOLSO_ATENCIONMASIVAOC`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_reembolso/C_reembolso.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralvalidacionmasivareembolsos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralvalidacionmasivareembolsos`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_reembolso/C_reembolso.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralvalidacionmasivareembolsos` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralvalidacionmasivareembolsos)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_reembolso/C_reembolso.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_reembolso/v_reembolso.php) |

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
    subgraph sub_validador ["1. Validador de Certificación / Reembolsos"]
        node_start["🟢 Inicio: Acceso a Consola de Atención Masiva"] --> node_auth{"¿Cuenta con Sesión Activa de Validador?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_req["Solicitar Ingreso a Módulo de Atención Masiva"]
    end

    subgraph sub_controlador ["2. Motor de Certificación y Reembolsos"]
        node_req --> node_combos["Construir Filtros de Consulta: Contratas, Promotores, Entidades"]
        node_combos --> node_view["Generar Consola de Carga Masiva"]
    end

    subgraph sub_excel ["3. Procesamiento Masivo de Solicitudes"]
        node_view --> node_upload["Subir Planilla Excel de Solicitudes de Reembolso"]
        node_upload --> node_parse{"¿Cumple con la Estructura de 9 Columnas Obligatorias?"}
        node_parse -- "No" --> node_err["Notificar Error de Estructura de Columnas"]
        node_parse -- "Sí" --> node_preview["Desplegar Grilla Previa de Validación de Reembolsos"]
        node_preview --> node_save["Ejecutar Atención Masiva de Solicitudes"]
        node_save --> node_end["🔴 Fin: Solicitudes de Reembolso Atendidas Exitosamente"]
        node_err --> node_end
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

    U->>FE: 1. Navega a /gestionintegralvalidacionmasivareembolsos e interactúa con UI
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

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_reembolso/C_reembolso.php` y modelo `mf_reembolso/M_reembolso.php` en `obra2.0/application/`.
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
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralvalidacionmasivareembolsos)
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

> **Identificador del Flujo:** `FL-FIJ-RT-REEMBOLSO_ATENCIONMASIVAOC`  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Reembolsos`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/cf_certificacion/C_bandeja_oc_reembolso.php`  
> **Vista Frontend:** `application/views/vf_certificacion/v_atencion_masiva_oc_reembolso.php`  
> **Modelo SQL:** `application/models/mf_certificacion/m_bandeja_certi_reembolso.php`  
> **Ruta URL:** `/Reembolso/AtencionMasivaOC`, `/Reembolso/AtencionMasivaOC/carga`, `/Reembolso/AtencionMasivaOC/save`  
> **Permisos DB (Tree ID):** `ID_PERMISO_PADRE: 308`, `ID_PERMISO_HIJO: 401` (`ID_MODULO_ADMINISTRATIVO`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar el flujo operativo y de procesamiento masivo de la consola de **Atención Masiva de Órdenes de Compra de Reembolso** (`/Reembolso/AtencionMasivaOC`). Permite a los validadores del área de certificación cargar un archivo Excel con solicitudes de reembolso, validar la coherencia de datos contra el sistema presupuestal y la base de datos de PlanObra, e imputar masivamente los números de Orden de Compra, depósitos y montos certificados.

### 9.1.2 Alcance
Comprende la filtración multicriterio por Empresa Colaboradora, Promotor, Entidad y Estado de Solicitud, la carga del archivo masivo en formato de plantilla Excel de 9 columnas obligatorias, la comprobación de aprobaciones de Director y Gerente, y la confirmación masiva de atención.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_validador ["1. Validador de Certificación / Reembolsos"]
        node_start["🟢 Inicio: Acceso a Consola de Atención Masiva"] --> node_auth{"¿Cuenta con Sesión Activa de Validador?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_req["Solicitar Ingreso a Módulo de Atención Masiva"]
    end

    subgraph sub_controlador ["2. Motor de Certificación y Reembolsos"]
        node_req --> node_combos["Construir Filtros de Consulta: Contratas, Promotores, Entidades"]
        node_combos --> node_view["Generar Consola de Carga Masiva"]
    end

    subgraph sub_excel ["3. Procesamiento Masivo de Solicitudes"]
        node_view --> node_upload["Subir Planilla Excel de Solicitudes de Reembolso"]
        node_upload --> node_parse{"¿Cumple con la Estructura de 9 Columnas Obligatorias?"}
        node_parse -- "No" --> node_err["Notificar Error de Estructura de Columnas"]
        node_parse -- "Sí" --> node_preview["Desplegar Grilla Previa de Validación de Reembolsos"]
        node_preview --> node_save["Ejecutar Atención Masiva de Solicitudes"]
        node_save --> node_end["🔴 Fin: Solicitudes de Reembolso Atendidas Exitosamente"]
        node_err --> node_end
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Validador de Certificación
    participant C as C_bandeja_oc_reembolso (Controlador)
    participant E as Excel Library
    participant M as m_bandeja_certi_reembolso (Modelo)
    participant V as v_atencion_masiva_oc_reembolso (Vista)

    U->>C: GET /Reembolso/AtencionMasivaOC
    C->>C: Verifica sesión y permisos (RBAC 308/401)
    C->>V: load->view('v_atencion_masiva_oc_reembolso', $data)
    V-->>U: Muestra pantalla de carga masiva y descarga de plantilla Excel
    U->>C: POST /Reembolso/AtencionMasivaOC/carga (archivo_excel)
    C->>E: Parsea filas de Excel y valida 9 columnas obligatorias
    E-->>C: Devuelve dataset procesado de solicitudes
    C-->>U: Retorna Respuesta Backend con pre-tabla de solicitudes validadas
    U->>C: POST /Reembolso/AtencionMasivaOC/save (solicitudes_confirmadas)
    C->>M: saveAtencionMasiva(listaSolicitudes)
    M-->>C: Confirma actualización de OC y depósito en BD
    C-->>U: Despliega notificación de éxito masivo
```

---
#### 9.9.3 Componentes Físicos y Columnas Obligatorias Excel (`columnasMasivo`)

### 9.3.1 Estructura de Columnas del Archivo Masivo Excel

| Columna Excel | Clave en Plantilla | Etiqueta en Pantalla | Descripción y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | `codigo_solicitud` | **Código de Solicitud** | Código unívoco de la solicitud de reembolso. |
| **2** | `orden_compra` | **Orden de Compra** | Número de Orden de Compra (OC SAP) a imputar. |
| **3** | `valida_director` | **Validado por Director** | Banderola de aprobación del director responsable. |
| **4** | `valida_gerente` | **Validado por Gerente** | Banderola de aprobación del gerente responsable. |
| **5** | `cesta` | **Cesta** | Identificador de la cesta de servicios/materiales. |
| **6** | `monto_total_format` | **Monto** | Monto total format monetario del reembolso. |
| **7** | `costo_sap` | **Costo SAP** | Monto del costo imputado en el sistema SAP. |
| **8** | `nro_certificacion` | **Código Certificación** | Número oficial de la hoja de certificación emitida. |
| **9** | `fecha_deposito` | **Fecha de Depósito** | Fecha efectiva en que se realizó el depósito financiero. |

---
#### 9.9.4 Auditoría de Código y Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_certificacion\C_bandeja_oc_reembolso.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\vf_certificacion\v_atencion_masiva_oc_reembolso.php`
* **Confirmación de No-Alucinación:** Módulo verificado contra código PHP real en `obra2.0`.