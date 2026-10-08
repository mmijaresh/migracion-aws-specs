---
title: "Flujo Operativo de Mantenimiento de Usuarios"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "mUsuario"
controller: "controllers/cf_mantenimiento/C_usuario.php"
view: "views/vf_mantenimiento/v_usuario.php"
model: "models/mf_mantenimiento/m_usuario.php"
rbac_permission: "ID_PERMISO_HIJO_USUARIOS"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 34
fg_modulo: 4
flow_id: "FL-FIJ-MANT-USUARIOS"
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


# Flujo Oficial de Mantenimiento Legacy de Usuarios (`mUsuario`)

> **Identificador del Flujo:** `FL-FIJ-RT-MUSUARIO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** HubLean (Módulo Red Fija)  
> **Cobertura de Rutas:** `mUsuario` (`cf_mantenimiento/c_usuario.php`)  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Proporcionar la consola de administración y mantenimiento de datos maestros para la **Nómina de Usuarios (`mUsuario`)** en Red Fija. Esta consola gestiona las cuentas de usuario de personal interno y Empresas Colaboradoras (EECC), sus datos personales (nombres, DNI, correo corporativo, credenciales), perfiles asignados, asignación de contratas y zonales operativas.

> ℹ️ **Nota de Coexistencia y Migración (Legacy vs. Target HubLean):**  
> El módulo `mUsuario` (Permiso DB `34`) opera como la consola legacy de administración de usuarios en PlanObra 2.0. En la evolución del sistema, coexiste con `getAdmUsuario` (Permiso DB `431`), mientras que en la arquitectura target HubLean (AWS Spring Boot 3) la gestión de identidades migra centralizadamente hacia **Keycloak IAM / OAuth2 OIDC** mediante Scopes JWT (`fija:admin:users`, `fija:core:view`).

### 1.2 Alcance
Registro de nuevos usuarios, edición de datos personales y credenciales, asignación de perfil operativo y empresa colaboradora (EECC), configuración de permisos de certificación y bajas lógicas (inactivación) en la base de datos Aurora PostgreSQL.

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI

| Actividad | EECC (ID 91) | Gestor Obra (ID 92) | Administrador / Soporte TI | Orquestador Target |
| :--- | :---: | :---: | :---: | :---: |
| Mantenimiento Legacy de Usuarios (`mUsuario`) | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **C** (Consulted) |
| Asignación de Perfil y Empresa Colaboradora | **I** (Informed) | **C** (Consulted) | **A / R** (Accountable & Responsible) | **I** (Informed) |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Administrador / Soporte TI** | `ADMINISTRADOR` / `TI_SOPORTE` (Permiso `34`) | `fija:admin:users` | Gestionar la nómina de usuarios, crear cuentas, asignar perfiles y restablecer contraseñas |
| **Gestor de Obra / Supervisor** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Consultar la nómina de usuarios y verificar asignaciones de EECC |
| **Jefe de Obra EECC** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Consultar el estado operativo de los usuarios pertenecientes a su contrata |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Sincronización asíncrona de identidades con el directorio activo |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Mantenimiento Legacy de Usuarios"]
        st_start(["🟢 Inicio: Acceso a Consola Mantenimiento de Usuarios"]) --> act_filters["📋 Cargar Nómina General de Usuarios Registrados"]
        act_filters --> act_action["🖱️ Consultar Lista de Usuarios y Perfiles Asignados"]
    end

    subgraph sub_engine ["2. Procesamiento de Negocio y Permiso RBAC 34"]
        act_action --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 34?"}
        gw_rbac -->|Sí| act_eval["⚡ Recuperar Cuentas desde Tabla usuario<br>Obtener Nombres, Apellidos, DNI, Email, Usuario, Perfil, EECC y Estado"]
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-GLO-003)"]
        
        act_eval --> gw_result{"❓ ¿Existen Usuarios Registrados?"}
        gw_result -->|Sí| act_render["📊 Desplegar Grilla con Nómina de Usuarios (#contTabla)"]
        gw_result -->|No| act_empty["🔔 Notificar Sin Registros Encontrados"]
        
        act_render --> act_manage["⚙️ Seleccionar Acción: Crear Nuevo Usuario o Editar Cuenta"]
        act_manage --> act_modal_edit["✏️ Abrir Modal de Edición con Sub-pestañas (#modalEditarUsuario)"]
        
        act_modal_edit --> act_tab1["📝 Pestaña 1: Datos Personales (Nombres, DNI, Email, Usuario, Clave)"]
        act_modal_edit --> act_tab2["🔑 Pestaña 2: Perfil y Accesos (Perfil BD, EECC, Zonales)"]
        act_modal_edit --> act_tab3["🛡️ Pestaña 3: Datos de Validación y Certificación"]
    end

    subgraph sub_output ["3. Persistencia y Actualización de Identidad"]
        act_tab1 --> act_save["💾 Guardar Modificaciones de Usuario en Base de Datos (actualizarusuario)"]
        act_tab2 --> act_save
        act_tab3 --> act_save
        act_save --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_refresh --> st_end(["🔴 Fin: Mantenimiento de Usuarios Finalizado"])
        act_empty --> st_end
    end
```

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte TI
    participant UI as Consola Web Mantenimiento Usuarios
    participant Backend as Controlador Backend de Usuarios
    participant Modelo as Modelo de Usuarios
    participant DB as Base de Datos (usuario)

    Admin->>UI: 1. Accede a Consola Mantenimiento de Usuarios (mUsuario)
    UI->>Backend: 2. Petición GET para cargar consola e interfaz principal
    Backend->>Backend: 3. Evalúa Permiso RBAC 34 y token de sesión
    
    Backend-->>UI: 4. Retorna consola cargada con grilla de usuarios
    Admin->>UI: 5. Hace clic en Editar sobre un registro de usuario
    UI->>Backend: 6. Obtener información detallada del usuario (getinfousua)
    Backend->>Modelo: 7. Consultar datos de usuario por identificador
    Modelo->>DB: 8. Obtener registro de nombres, perfiles, EECC y zonales
    DB-->>Modelo: 9. Retorna entidad de usuario
    Modelo-->>Backend: 10. Retorna conjunto de datos
    Backend-->>UI: 11. Despliega modal de edición con sub-pestañas (#modalEditarUsuario)
    
    Admin->>UI: 12. Modifica Datos Personales, Perfil o Contrata EECC y hace clic en Guardar Datos
    UI->>Backend: 13. Transmite actualización de usuario (actualizarusuario)
    Backend->>Modelo: 14. Validar formato de correo, DNI no duplicado y actualizar cuenta
    Modelo->>DB: 15. Persistir transacción en base de datos
    DB-->>Modelo: 16. Confirmación de almacenamiento exitosa
    Modelo-->>Backend: 17. Retorna confirmación de guardado
    Backend-->>UI: 18. Actualiza grilla y despliega notificación de confirmación
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.3 Contenedores y Ventanas Modales Operativas

| Elemento / Alerta | Tipo de Componente | Mensaje / Notificación | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| Ventana Modal `#modal-large` | Componente Modal | `VENTANA -LARGE` | Permite gestionar la operación y captura de datos de -LARGE. |

### 3.1 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Selector HTML / Evento JS | Tipo de Control | Función de Negocio |
| :--- | :--- | :--- | :--- |
| **Input Buscar Registros** | `.inputSearchGlobal` | Campo Búsqueda | Filtrar usuarios en tiempo real por nombres, DNI, correo o usuario |
| **Pestañas Modal Editar** | `.nav-tabs` (`#tabDatosPersonales`, `#tabPerfilAccesos`, `#tabDatosCertificacion`) | Sub-Tab Navigation | Alternar entre Datos Personales, Perfiles/Accesos y Certificación |
| **Input Nombres y Apellidos** | `#nombres, #paterno, #materno` | Campos Texto | Registrar la identidad del usuario en la plataforma |
| **Input Email y DNI** | `#email, #dni` | Campos Texto | Registrar el correo corporativo y documento de identidad |
| **Select Perfil y EECC** | `#selectPerfil, #selectEECC` | Dropdown Select | Asignar el perfil operativo y la Empresa Colaboradora |
| **Botón Guardar Datos** | `#btnGuardarUsuario` / `actualizarusuario` | Botón Acción Modal | Confirmar y guardar los cambios realizados en la cuenta del usuario |

### 3.2 Campos y Columnas de la Grilla de Usuarios (`#contTabla`)

| Nº | Columna en Vista HTML | Campo DB Orig. (`usuario u`) | Tipo de Dato | Ejemplo de Valor de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| 1 | **NOMBRES** | `u.nombres` | Varchar(100) | `SOPORTE` / `WILLIAMS` |
| 2 | **APELLIDOS** | `u.ape_paterno` / `u.ape_materno` | Varchar(100) | `SOPORTE SOPORTE` / `MORENO ANGULO` |
| 3 | **EMAIL** | `u.email` | Varchar(150) | `CMRONDON@STEFANINI.COM` |
| 4 | **DNI** | `u.dni` | Varchar(15) | `02454735` / `25839108` |
| 5 | **USUARIO** | `u.usuario` | Varchar(50) (PK) | `soporte1` / `wmoreno` |
| 6 | **PERFIL** | `prf.desc_perfil` | Varchar(100) | `ADMINISTRADOR` / `TI_SOPORTE` |
| 7 | **ESTADO** | `desc_estado` | Varchar(20) | `Activo` (1) / `Inactivo` (0) |
| 8 | **ACCION** | `id_usuario` | HTML Buttons | Botones **Editar** (abrir modal) e **Inactivar** (`updatedesac`) |

### 3.3 Modales y Alertas Operativas

| Identificador Modal / Alerta | Componente UI | Acción Operativa | Contenido Desplegado |
| :--- | :--- | :--- | :--- |
| **Modal Editar Usuario** | `#modalEditarUsuario` | Edición de Usuario | Formulario multinivel con sub-pestañas de Datos Personales, Perfil y Certificación |
| **Alerta Permiso Denegado** | `#alertPermisoDenegado` | Restricción RBAC | Notifica que el usuario no cuenta con el Permiso DB `34` (`Usuarios`) |

### 3.4 Matriz de Excepciones

| Código Mensaje | Condición de Excepción | Causa de Negocio | Acción de Remedición |
| :--- | :--- | :--- | :--- |
| **`MSG-001`** | Token JWT Expirado | Sesión de usuario caducada durante la edición de cuenta | Redirigir al inicio de sesión seguro |
| **`MSG-002`** | DNI o Usuario Duplicado | El documento de identidad o nombre de usuario ya existe en el sistema | Corregir los datos ingresados o modificar el usuario registrado |
| **`MSG-003`** | Sin Permiso DB 34 | Intento de acceso sin Permiso `34` de Usuarios | Solicitar perfil de Administrador o Soporte TI |

---

## 4. Puntos de Integración Asíncrona y Sistemas Externos

| Sistema / Componente | Mecanismo de Integración | Evento / Protocolo | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **Proveedor de Identidades Keycloak / IAM** | Sincronización API REST / JWT | `fija.usuario.updated.v1` | Sincronizar credenciales y perfiles con el servidor de identidades target |
| **Directorio Activo LDAP / Corporativo** | Autenticación Centralizada | Protocolo LDAP / Active Directory | Validar credenciales de acceso para personal interno |
| **Base de Datos Aurora PostgreSQL** | Consulta SQL directa | `SELECT * FROM usuario` | Persistencia del catálogo maestro de usuarios |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de Permiso DB `34` y scopes JWT (`fija:admin:users`) en `mUsuario`. |
| **`RN-GLO-002`** | Auditoría y Log Delta de Usuarios | Toda modificación de datos personales, estado o perfil DEBE registrar trazabilidad inmutable de auditoría. |
| **`RN-FIJ-001`** | Unicidad de Documento de Identidad | El DNI y nombre de usuario DEBEN ser únicos e irrepetibles en toda la plataforma. |

