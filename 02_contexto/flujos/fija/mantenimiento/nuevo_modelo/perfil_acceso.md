---
title: "Flujo Operativo de Mantenimiento de Perfil Acceso"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mpermiperfil"
controller: "controllers/cf_mantenimiento/C_permisos_perfil.php"
view: "views/vf_mantenimiento/v_permisos_perfil.php"
model: "models/mf_mantenimiento/m_permisos_perfil.php"
rbac_permission: "ID_PERMISO_HIJO_PERFIL_ACCESO"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 62
fg_modulo: 4
flow_id: "FL-FIJ-MANT-PERFIL_ACCESO"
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


# Flujo Oficial de Mantenimiento de Permisos por Perfil (`mpermiperfil`)

> **Identificador del Flujo:** `FL-FIJ-RT-MPERMIPERFIL`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mpermiperfil` (`cf_mantenimiento/c_permisos_perfil.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Administrar y auditar la **Matriz de Permisos por Perfil (`mpermiperfil`)** en Red Fija. Este módulo gestiona las autorizaciones asignadas a cada perfil operativo (ej. *ACCESO MOVIL*, *ACELERA*, *ADM CAP*, *ADMINISTRADOR*, *JEFE DE OBRA EECC*), controlando el acceso granular a las opciones del menú, funcionalidades de la consola y capacidades de ejecución de operaciones de obra.

> ℹ️ **Nota de Coexistencia y Migración (Legacy vs. Target HubLean):**  
> El módulo `mpermiperfil` opera como la consola legacy de asignación de tabla `permisos_x_perfil` en la base de datos `gics_sisego_db`. En la arquitectura target HubLean (AWS Spring Boot 3), esta matriz de permisos evoluciona hacia el control RBAC centralizado con **Scopes JWT / OAuth2 Keycloak**, garantizando la inmutabilidad de perfiles y la auditoría delta.

### 1.2 Alcance
Catalogación de accesos por perfil, alta de nuevas asignaciones perfil-permiso, actualización de privilegios, revocación de accesos (baja lógica) y validación en tiempo real del mapa de navegación. Aplica para todos los módulos de Red Fija y operaciones de despliegue.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Administrador / Soporte TI | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento de Permisos por Perfil (`mpermiperfil`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Evaluación de Accesos Operativos en Navegación | **R** (Responsible) | **A** (Accountable) | **C** (Consulted) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Soporte TI** | `ADMINISTRADOR` / `TI_SOPORTE` (Permiso `62`) | `fija:admin:permissions` | Gestionar la matriz completa de permisos por perfil, agregar accesos y eliminar asignaciones |
| **Gestor de Obra / Supervisor** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Consultar catálogo de accesos habilitados por su rol operativo |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Acceder a los módulos del sistema según los permisos asignados a su perfil |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronizar asignaciones con el proveedor de identidades IAM / OAuth2 |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Permisos por Perfil"]
        st_start(["🟢 Inicio: Acceso a Consola Permisos por Perfil"]) --> act_filters["📋 Cargar Matriz de Asignaciones Perfil-Permiso"]
        act_filters --> act_action["🖱️ Consultar Lista de Permisos Asignados"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 62"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 62?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Relaciones desde Tabla permisos_x_perfil<br>Obtener Nombre Perfil, Descripción Permiso y Acciones"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Asignaciones Registradas?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Permisos por Perfil (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Registros Encontrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Agregar Acceso, Editar o Eliminar Relación"]
        act_manage --> act_modal_reg["📝 Formular Alta de Nuevo Acceso (#modalRegistrarPermisoPerfil)"]
        act_manage --> act_modal_edit["✏️ Modificar Asignación (#modalEditarPermisoPerfil)"]
        act_manage --> act_del["🗑️ Revocar Permiso del Perfil (delpermisoperfil)"]
    end

    subgraph sub_output ["3. Persistencia y Sincronización de Identidades"]
        act_modal_reg --> act_save["💾 Guardar Nueva Asignación Perfil-Permiso en Base de Datos"]
        act_modal_edit --> act_save
        act_del --> act_save
        act_save --> act_sync["🔗 Actualizar Árbol de Menú y Scopes JWT del Perfil"]
        act_sync --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Permisos por Perfil Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte TI
    participant UI as Consola Web Permisos por Perfil
    participant Backend as Controlador Backend de Permisos
    participant Modelo as Modelo de Permisos y Perfiles
    participant DB as Base de Datos (permisos_x_perfil)

    Admin->>UI: 1. Accede a Consola Permisos por Perfil (mpermiperfil)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 62 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de perfiles y permisos
    Admin->>UI: 5. Hace clic en Agregar Acceso
    UI-->>Admin: 6. Despliega modal de asignación (#modalRegistrarPermisoPerfil)
    
    Admin->>UI: 7. Selecciona Perfil (selectPerfil) y Permiso (selectPermiso) y guarda
    UI->>Backend: 8. Transmite petición de vinculación (addpermisoperfil)
    Backend->>Modelo: 9. Validar no duplicidad de permiso en perfil
    Modelo->>DB: 10. Insertar registro en tabla permisos_x_perfil
    DB-->>Modelo: 11. Confirmación de guardado exitosa
    Modelo-->>Backend: 12. Retorna resultado de operación
    Backend-->>UI: 13. Retorna confirmación y actualiza grilla (#contTabla)
    
    Admin->>UI: 14. Hace clic en Eliminar sobre un registro
    UI->>Backend: 15. Transmite orden de revocación de acceso (delpermisoperfil)
    Backend->>Modelo: 16. Eliminar asignación por identificador
    Modelo->>DB: 17. Ejecutar eliminación en base de datos
    DB-->>Modelo: 18. Confirmación de eliminación
    Modelo-->>Backend: 19. Confirmación de revocación
    Backend-->>UI: 20. Remueve fila de la grilla y notifica al usuario
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Buscar Registros** | `.inputSearchGlobal` | Campo Búsqueda | Filtrar en tiempo real las asignaciones por nombre de perfil o permiso |
| **Botón Agregar Acceso** | `#btnAgregarAcceso` / `openModalAdd` | Botón Acción Header | Desplegar el modal para asignar un nuevo permiso a un perfil |
| **Select Perfil** | `#selectPerfil` | Dropdown Select | Seleccionar el perfil destinatario (*ACCESO MOVIL*, *ACELERA*, *ADM CAP*, etc.) |
| **Select Permiso** | `#selectPermiso` | Dropdown Select | Seleccionar el permiso o funcionalidad a conceder al perfil |
| **Botón Editar / Eliminar** | `.btnEditPermiso` / `.btnDelPermiso` | Botones de Fila Grilla | Modificar la asignación o revocar el acceso seleccionado |

### 3.2 Campos y Columnas de la Grilla de Permisos por Perfil (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`permisos_x_perfil perprf`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **PERFIL** | `prf.desc_perfil` | Varchar(100) | `ACELERA` / `ADM CAP` / `ACCESO MOVIL` |
| 2 | **PERMISO** | `per.descripcion` | Varchar(150) | `Importacion De Templates` / `DashBoard Gestion VR` / `Bandeja Quiebres Capex` |
| 3 | **ACCION** | `idpermisos_x_perfil` | HTML Buttons | Botones **Editar** (amarillo) y **Eliminar** (rojo) para gestionar la asignación |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Agregar Acceso** | `#modalRegistrarPermisoPerfil` | Asignación de Permisos | Formulario de selección de Perfil y Permiso con botón de guardado |
| **Modal Editar Acceso** | `#modalEditarPermisoPerfil` | Edición de Asignación | Formulario para cambiar el permiso o perfil asignado |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Notifica que el usuario no cuenta con el Permiso DB `62` (`Perfil - Acceso`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión caducada durante la administración de permisos | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | Asignación Duplicada | El permiso seleccionado ya se encuentra concedido al perfil | Seleccionar un permiso distinto o cancelar la operación |
| **`MSG-003`** | Sin Permiso DB 62 | Intento de acceso sin Permiso `62` de Perfil - Acceso | Solicitar perfil de Administrador o Soporte TI |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Proveedor de Identidades Keycloak / IAM** | Sincronización API REST / JWT | `fija.permisosPerfil.updated.v1` | Reflejar los cambios de permisos en los Scopes JWT y tokens de sesión |
| **Módulo de Navegación (Menú PlanObra)** | Carga Dinámica DB | Query `permisos_x_perfil` | Desplegar las opciones de navegación del menú principal filtradas según los permisos activos |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM permisos_x_perfil` | Persistencia y auditoría de la matriz de accesos |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `62` y scopes JWT (`fija:admin:permissions`) en `mpermiperfil`. |
| **`RN-GLO-002`** | Auditoría y Log Delta de Accesos | Toda adición o revocación de permisos a perfiles DEBE registrar trazabilidad inmutable de auditoría. |
| **`RN-FIJ-001`** | No Duplicidad de Permisos | Un mismo permiso no puede ser asignado más de una vez a un determinado perfil. |

