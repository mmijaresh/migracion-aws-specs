---
title: "Flujo Operativo de Mantenimiento de Mantenimiento Almacen"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mantAlmacen"
controller: "controllers/cf_mantenimiento/C_bandeja_almacen.php"
view: "views/vf_mantenimiento/v_bandeja_almacen.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_HIJO_MANTENIMIENTO_ALMACEN"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 170
fg_modulo: 4
flow_id: "FL-FIJ-MANT-MANTENIMIENTO_ALMACEN"
version: "1.0.0"
status: "IN_REVIEW"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
participants:
  - sub_gestor
  - sub_eecc
  - sub_quiebres
  - sub_orquestador
---


# Flujo Oficial de Mantenimiento Almacen (`mantAlmacen`)

> **Identificador del Flujo:** `FL-FIJ-RT-MANTALMACEN`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mantAlmacen` (`cf_mantenimiento/c_bandeja_almacen.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para **Almacenes Logísticos SAP (`mantAlmacen`)** en Red Fija. Esta capacidad gestiona la catalogación y homologación de Centros Logísticos SAP (`codCentro`), Almacenes (`codAlmacen`), Jefaturas Territoriales y la adjudicación de la Empresa Colaboradora (EECC) responsable del inventario de materiales de obra.

### 1.2 Alcance
Gestión de altas, modificaciones de parámetros de almacén, reasignación de EECC titular, vinculación con Jefaturas Sap y bajas lógicas de Almacenes en la base de datos Aurora PostgreSQL. Garantiza que la salida y liquidación de materiales de obra en SAP MM corresponda a un Almacén SAP válido y homologado en Red Fija.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Gestor Logístico / Admin | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Almacén SAP (`mantAlmacen`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Asignación de Almacén SAP a EECC y Jefatura | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Soporte Logístico** | `ADMINISTRADOR` / `DESPLIEGUE_SOPORTE` (Permiso `170`) | `fija:maintenance:manage` | Administrar almacenes SAP, crear registros y asignar EECC/Jefaturas |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar código de almacén SAP adjudicado a su contrata |
| **Gestor Quiebres / Auditor** | `ID: 102 - GESTOR DE QUIEBRES` | `fija:core:audit` | Auditar consistencia de almacenes SAP en liquidaciones de materiales |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de almacenes con SAP MM |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento de Almacén"]
        st_start(["🟢 Inicio: Acceso a Mantenimiento de Almacén"]) --> act_filters["📋 Seleccionar Jefatura Territorial y Empresa Colaboradora"]
        act_filters --> act_action["🖱️ Consultar Almacenes Adjudicados (#getdetalmacen)"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 170"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 170?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Almacenes desde Tabla almacen_sap<br>Obtener Centro SAP, Código Almacén, Jefatura y EECC Adjudicada"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Almacenes Encontrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Almacenes SAP (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Almacenes Registrados para la EECC"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Registrar Almacén o Modificar Parámetros"]
        act_manage --> act_modal["📝 Formular Alta o Edición de Almacén (#modalRegAlmacen)"]
    end

    subgraph sub_output ["3. Persistencia y Cierre Operativo"]
        act_modal --> act_save["💾 Guardar Registro de Almacén SAP en Base de Datos (#regalmacen)"]
        act_save --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Almacén Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte Logístico
    participant UI as Consola Web Mantenimiento Almacén
    participant Backend as Controlador Backend de Almacén
    participant Modelo as Modelo de Almacén SAP
    participant DB as Base de Datos (almacen_sap)

    Admin->>UI: 1. Accede a Consola Mantenimiento Almacén (mantAlmacen)
    UI->>Backend: 2. Petición GET para cargar consola y combos de Jefaturas
    Backend->>Backend: 3. Evalúa Permiso RBAC 170 y token de sesión
    
    Backend-->>UI: 4. Retorna vista cargada con combos de Jefatura y EECC
    Admin->>UI: 5. Selecciona Jefatura/EECC y presiona Buscar
    UI->>Backend: 6. Consulta almacenes (POST /getdetalmacen)
    Backend->>Modelo: 7. Consultar almacenes SAP registrados
    Modelo->>DB: 8. Consultar centros, códigos de almacén, Jefatura y EECC
    DB-->>Modelo: 9. Retorna registros de almacenes vigentes
    Modelo-->>Backend: 10. Retorna lista de almacenes SAP
    Backend-->>UI: 11. Renderiza grilla HTML en tabla (#contTabla)
    
    Admin->>UI: 12. Registra nuevo Almacén SAP (#modalRegAlmacen)
    UI->>Backend: 13. Transmite codCentro, codAlmacen, idJefatura, idEECC (POST /regalmacen)
    Backend->>Modelo: 14. Registrar o actualizar parámetros en catálogo de almacenes
    Modelo->>DB: 15. Persistir datos en tabla almacen_sap
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de registro
    Backend-->>UI: 18. Actualiza grilla y despliega alerta de confirmación
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#contGuardar` | Componente Modal | `VENTANA CONTGUARDAR` | Permite gestionar la operación y captura de datos de CONTGUARDAR. |
| Ventana Modal `#content` | Componente Modal | `VENTANA CONTENT` | Permite gestionar la operación y captura de datos de CONTENT. |
| Ventana Modal `#modalEditAlmacen` | Componente Modal | `VENTANA EDITALMACEN` | Permite gestionar la operación y captura de datos de EDITALMACEN. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Select Jefatura** | `#idJefatura` | Dropdown Select2 | Filtrar el catálogo de almacenes por Jefatura Territorial |
| **Select Empresa Colaboradora** | `#idEECC` | Dropdown Select2 | Filtrar o asignar la EECC titular del almacén logístico |
| **Input Código Centro SAP** | `#codCentro` | Campo Texto | Registrar el código de Centro Logístico SAP (ej. `PR02`, `PR01`) |
| **Input Código Almacén SAP** | `#codAlmacen` | Campo Texto | Registrar el código de Almacén SAP (ej. `BW16`, `BU24`) |
| **Boton Registrar Almacén** | `openModalRegAlmacen()` / `onClick` | Botón Acción Header | Desplegar el modal de alta/edición de Almacén Logístico SAP |

### 3.2 Campos y Columnas de la Grilla de Almacenes (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`almacen_sap a`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **CENTRO SAP** | `a.codCentro` | Varchar(10) | `PR02` |
| 2 | **CÓDIGO ALMACÉN** | `a.codAlmacen` | Varchar(10) | `BW16` |
| 3 | **DESCRIPCIÓN ALMACÉN** | `a.descripcion_almacen` | Varchar(100) | `Almacén Central Materiales Planta Externa Sur` |
| 4 | **JEFATURA** | `jef.jefaturaDesc` | Varchar(50) | `LIMA SUR` |
| 5 | **EMPRESA COLABORADORA** | `ec.empresaColabDesc` | Varchar(100) | `CAM PERU S.A.` |
| 6 | **ESTADO** | `desc_estado` | Varchar(20) | `ACTIVO` (estado = 1) / `INACTIVO` (estado = 0) |
| 7 | **FECHA REGISTRO** | `a.fecha_registro` | Datetime | `2024-02-10 14:20:00` |
| 8 | **ACCIONES** | `btnAcciones` | HTML Buttons | Botones para editar almacén, reasignar EECC o inactivar |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Alta/Edición Almacén** | `#modalRegAlmacen` | Registro / Edición | Formulario para ingresar Centro SAP, Código Almacén, Jefatura y EECC |
| **Alerta Sin Almacenes** | `#alertSinAlmacenes` | Notificación | Informa que no existen almacenes registrados para la EECC o Jefatura |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Bloquea el acceso a usuarios sin Permiso DB `170` (`Mantenimiento Almacen`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la administración | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Almacén Duplicado | El código de almacén SAP y centro ya se encuentran registrados | Modificar el código o editar la asignación de EECC |
| **`MSG-003`** | Sin Permiso DB 170 | Intento de acceso sin Permiso `170` de Mantenimiento Almacén | Solicitar habilitación de permiso al administrador del sistema |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Bus de Eventos (Kafka MSK)** | Publicación de Evento | `fija.almacenSap.updated.v1` | Notificar a SAP MM la homologación de Almacén y EECC titular |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL con JOIN | `SELECT almacen_sap JOIN empresacolab` | Carga de grilla de almacenes logísticos y asignaciones territoriales |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `170` y scopes JWT (`fija:maintenance:manage`) en `mantAlmacen`. |
| **`RN-GLO-002`** | Auditoría e Inmutabilidad de Trazabilidad | Todo cambio en la asignación de Almacén SAP a EECC genera un registro inmutable de auditoría. |
| **`RN-FIJ-001`** | Homologación de Almacén SAP en Obras | Toda reserva o consumo de material de obra en Red Fija DEBE asociarse a un Almacén SAP homologado en estado `ACTIVO`. |

