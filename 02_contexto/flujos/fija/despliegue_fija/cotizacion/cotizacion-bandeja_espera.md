---
flow_id: "FL-FIJ-RT-GETBANDEJAESPERA"
name: "Flujo Oficial de Bandeja Espera Cotización"
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 295
route: "/getBandejaEspera"
controller: "controllers/cf_cotizacion/C_bandeja_espera.php"
view: "vf_cotizacion/v_bandeja_espera.php"
model: "mf_cotizacion/m_bandeja_espera.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-036"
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

# Flujo Oficial de Bandeja Espera Cotización

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJAESPERA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_espera.php`  
> **Permiso ID:** `295` | **Ruta:** `/getBandejaEspera`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-036`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **Bandeja Espera Cotización** (`/getBandejaEspera`), gobernando el monitoreo, auditoría y control de expedientes de cotización Sisego y Red Fija que permanecen en estado de espera o stand-by (`estado = 0`), garantizando el seguimiento de prioridades de atención (Principal vs Respaldo) y la trazabilidad de tiempos de tramitación.

### 1.2 Alcance
Aplica a los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) con permiso DB `295` activo (`BANDEJA ESPERA COTIZACION`). La consola recupera las solicitudes de cotización retenidas por la contrata TDP / Red Fija, desglosando la clasificación de prioridad y la antigüedad del registro.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/getBandejaEspera)** | **A / R** | C | I | **C** (Valida Permiso 295) |
| **2. Consultar Expedientes en Espera** | **A / R** | C | I | **A** (Ejecuta C_bandeja_espera.php) |
| **3. Evaluar Prioridad (Principal / Respaldo)** | I | C | **A** | **A / R** (Consulta DB) |
| **4. Notificación y Carga Visual de Interfaz UI** | I | I | I | **A / R** (Respuesta Pantalla de Interfaz) |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    start_node["Inicio: Consola de Bandeja Espera Cotización"] --> act_init["Acceder a la Consola de Auditoría de Cotizaciones en Espera"]
    
    act_init --> act_query["Consultar Expedientes Retenidos en Estado Pendiente de Cotización"]
    act_query --> act_eval["Evaluar Prioridad de Servicio (Principal vs Respaldo) y Antigüedad de Registro"]
    act_eval --> act_render["Desplegar Grilla #data-table con 6 Columnas de Auditoría"]
    
    act_render --> end_pdt["Fin: Expedientes de Cotización Retenidos Auditados en Pantalla"]
```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario Autorizado
    participant FE as Consola UI de Espera
    participant BE as Orquestador Backend
    participant DB as Base de Datos Repositorio

    U->>FE: 1. Inicia sesión y navega a /getBandejaEspera
    FE->>BE: 2. Solicita carga de la consola
    BE->>DB: 3. Valida permiso DB 295 y consulta expedientes en espera (pc.estado = 0)
    DB-->>BE: 4. Retorna dataset de cotizaciones en espera
    BE->>BE: 5. Formatea flags de prioridad (Principal/Respaldo) y fechas
    BE-->>FE: 6. Renderiza vista de interfaz con grilla #data-table
    FE-->>U: 7. Despliega consola de auditoría de cotizaciones en espera
```

---

## 3. Matriz Canónica de Componentes UI, Campos y Escenarios

### 3.1 Componentes de Interfaz y Selectores de Pantalla

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#contTabla` | Contenedor HTML | `Contenedor de Grilla` | Envoltorio responsivo para la grilla de auditoría de cotizaciones. |
| `#data-table` | DataTables UI | `Grilla de Cotizaciones en Espera` | Tabla interactiva que presenta las solicitudes en stand-by con ordenación y búsqueda. |

### 3.2 Campos y Datos de Negocio (Grilla `#data-table` de 6 Columnas Reales)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
|:---:|---|---|---|
| 1 | `COD COTIZACION` | Alfanumérico | Código único del cluster de cotización (`codigo_cluster`). |
| 2 | `SISEGO` | Alfanumérico | Número de la solicitud Sisego asociada. |
| 3 | `EECC` | Texto | Nombre de la Empresa Colaboradora / Contratista asignada (`empresaColabDesc`). |
| 4 | `TIPO` | Texto Clasificación | Clasificación del servicio (`PRINCIPAL` cuando `flg_principal = 0` / `RESPALDO` cuando `flg_principal = 1`). |
| 5 | `ESTADO` | Texto Estado | Estado actual del expediente (`PDT COTIZACION`, `PDT APROBACION`, `APROBADO`, `RECHAZADO`). |
| 6 | `FECHA REGISTRO` | Fecha (`DD-MM-YY`) | Fecha y hora en que se registró la solicitud de cotización (`fecha_registro`). |

### 3.3 Escenarios de Excepción y Flujos Alternativos

| ID Escenario | Condición de Desencadenamiento | Resultado Esperado de Negocio | Código Mensaje Usuario |
| :--- | :--- | :--- | :--- |
| `EXC-ESP-001` | Sesión de usuario caducada al ingresar a la ruta. | Redirecciona a la pantalla de login del sistema. | `Redirección a login` |
| `EXC-ESP-002` | Sin cotizaciones pendientes en estado de espera (`estado = 0`). | Renderiza la grilla vacía indicando cero registros pendientes. | `0 registros en grilla` |

---

## 9. Desensamblado Empírico Físico-Lógico AS-IS 1:1

> **Ruta Real HTTP:** `http://po.localhost/obra2.0/application//getBandejaEspera`  
> **ID Permiso DB:** `295` (`BANDEJA ESPERA COTIZACION`, Padre ID `224`, Módulo Paquetizado `2`)  
> **Controlador Backend:** `C_bandeja_espera.php` (`application/controllers/cf_cotizacion/`)  
> **Vista Física UI:** `v_bandeja_espera.php` (`application/views/vf_cotizacion/`)  
> **Modelo SQL Backend:** `m_bandeja_espera.php` (`application/models/mf_cotizacion/`)  
> **Tablas DB Involucradas:** `planobra_cluster`, `pqt_central`, `empresacolab`  
> **Fidelidad Físico-Lógica:** `100%` (Desensamblado empíricamente en 4 componentes: Controlador, Vista, Modelo SQL y Permisos DB)

#### 9.9.1 Objetivo y Alcance Técnico

### 9.1.1 Objetivo Técnico
Consola de monitoreo de auditoría para solicitudes en estado de espera (`pc.estado = 0`) asignadas a la contrata TDP (`pc.idEmpresaColab = 12`). Ejecuta la consulta transaccional en `m_bandeja_espera->getTablaAll()` y formatea dinámicamente las banderas de tipo de servicio y descripción de estados.

#### 9.9.2 Diagrama de Flujo de Proceso de Negocio (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["Inicio: Acceso a Consola /getBandejaEspera (Permiso 295)"] --> act_init["Invocación de Orquestador Backend de Espera"]
    
    act_init --> act_sql["Ejecutar Consulta de Registros en Modelo de Datos"]
    act_sql --> act_map["Mapear Clasificación de Servicio (0=PRINCIPAL / 1=RESPALDO) y Descripción de Estado"]
    act_map --> act_render["Cargar Consola de Vista de Interfaz con Grilla Tabulada #data-table"]
    
    act_render --> end_node["Fin: Cotizaciones en Espera Auditadas"]
```

#### 9.9.4 Inspección de Modelos, Consultas SQL y Permisos DB

### 9.4.1 Consulta SQL Maestro (`m_bandeja_espera.php`)
```sql
Consultar Registros codigo_cluster,
       pc.sisego,
       e.empresaColabDesc,
       CASE WHEN flg_principal = 0 THEN 'PRINCIPAL'
            WHEN flg_principal = 1 THEN 'RESPALDO' END flg_principal,
       DATE_FORMAT(fecha_registro, '%d%-%m%-%y') fecha_registro,
       CASE WHEN pc.estado = 0 THEN 'PDT COTIZACION'
            WHEN pc.estado = 1 THEN 'PDT APROBACION'
            WHEN pc.estado = 2 THEN 'APROBADO'
            WHEN pc.estado = 3 THEN 'RECHAZADO'
            WHEN pc.estado = 4 THEN 'PDT CONFIRMACION' END estadoDesc
  FROM planobra_cluster pc,
       pqt_central c,
       empresacolab e
 WHERE pc.idCentral = c.idCentral
   AND pc.estado = 0
   AND e.idEmpresaColab = c.idEmpresaColab
   AND pc.idEmpresaColab = 12;
```

### 9.4.2 Permisos DB y Seguridad RBAC
- **ID Permiso Hijo:** `295` (`BANDEJA ESPERA COTIZACION`).
- **ID Permiso Padre:** `224` (`ID_PERMISO_PADRE_NUEVO_MODELO_COTIZACION`).
- **Módulo Paquetizado:** `ID_MODULO_PAQUETIZADO = 2`.
- **Validación en Controlador:** `$result = $this->lib_utils->getHTMLPermisos($permisos, 224, 295, 2);`

#### 9.9.5 Reglas de Negocio Vinculadas (`01_glosario/reglas_negocio/`)

- `RN-GLO-001`: Control de Acceso RBAC (Permiso DB `295`, Padre `224`).
- `RN-FIJ-001`: Invariante de Estados de Itemplan / Cotizaciones en Espera.