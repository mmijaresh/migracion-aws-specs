---
flow_id: "FLUJO-HUB-010"
name: "Flujo Maestro Oficial: Administración de Usuarios y Perfiles"
domain: "fija"
subdomain: "hublean"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
parent_epic: "HL-134"
child_stories:
  - "HU-FIJ-068"
  - "HU-FIJ-069"
  - "HU-FIJ-070"
  - "HU-FIJ-071"
  - "HU-FIJ-072"
  - "HU-FIJ-073"
child_flows:
  - "administracion_usuarios/subflujo_01_gestion_usuarios_fija.md"
  - "administracion_usuarios/subflujo_02_gestion_perfiles.md"
  - "administracion_usuarios/subflujo_03_log_movimientos.md"
  - "administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md"
  - "administracion_usuarios/subflujo_05_reporte_firmas.md"
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Auditor de Seguridad y Cumplimiento"
  - "Empresa Colaboradora (EECC / TDP)"
  - "Sistema PlanObra HubLean (Core & Microservicios)"
legacy_trace:
  route: "getAdmUsuario"
  permission_db_id: 431
  fg_modulo: 3
  controller: "controllers/cf_hublean_mantenimiento/C_adm_usuario.php"
  model: "models/mf_hublean_mantenimiento/m_adm_usuario.php"
  view: "views/vf_hublean_mantenimiento/v_adm_usuario.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-USR-001"
  - "RN-USR-002"
  - "RN-USR-003"
  - "RN-USR-005"
  - "RN-USR-006"
  - "RN-USR-007"
  - "RN-USR-008"
  - "RN-PRF-001"
  - "RN-PRF-002"
  - "RN-LOG-001"
  - "RN-LOG-002"
  - "RN-LOG-003"
  - "RN-REP-001"
  - "RN-REP-002"
  - "RN-SIG-001"
  - "RN-SIG-002"
  - "RN-SIG-003"
---

# Flujo Maestro Oficial: Administración de Usuarios y Perfiles (`getAdmUsuario`)

> **Identificador del Flujo:** `FLUJO-HUB-010`  
> **Propósito:** Actuar como el Orquestador Maestro Nuclear para la administración integral de cuentas de usuario, gobernanza de perfiles RBAC, parametrización de permisos desacoplados para Red Fija y +Despliegue, custodia de firmas digitalizadas, consultas cruzadas y trazabilidad inmutable de auditoría en la consola HubLean.  
> **Ruta Principal (HTTP/REST):** `getAdmUsuario`  
> **Dominio / Subdominio:** Fija / HubLean (Shared Governance transversal con Dominio +Despliegue)  
> **Épica Madre:** `HL-134` (Gestión de Usuarios y Accesos)  
> **Cobertura de Historias:** `HU-FIJ-068` (Consola Maestra), `HU-FIJ-069` (Subflujo 01), `HU-FIJ-070` (Subflujo 02), `HU-FIJ-071` (Subflujo 03), `HU-FIJ-072` (Subflujo 04), `HU-FIJ-073` (Subflujo 05)  
> **Perfil de Negocio Autorizado:** Perfil Administrador de Usuarios y Accesos RBAC / Seguridad (Permiso DB: `431` - Administración de Usuarios, Módulo Padre: Mantenimiento)

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Centralizar la gobernanza, ciclo de vida y auditoría de las identidades de usuario, credenciales, perfiles de acceso RBAC y firmas manuscritas digitalizadas. Permite a los administradores de seguridad y control de acceso gestionar de manera desacoplada los privilegios del personal interno (Telefónica del Perú - TDP, Integratel) y contratas externas (Empresas Colaboradoras - EECC), asegurando la sincronización funcional entre las plataformas de Red Fija (`obra2.0` / `gics_sisego_db`) y +Despliegue (`obra2.1` / `transporte_db`).

### 1.2 Alcance y Desglose por Sub-Flujos Derivados
El módulo orquestador se descompone en 5 Sub-Flujos Operativos nucleares:

1. **[Sub-Flujo 01: Pestaña Adm. Usuario (Gestión Principal de Cuentas)](./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md)** (`SUBFLUJO-HUB-010-01` / `HU-FIJ-069`):  
   Gobierna el catálogo maestro de usuarios (`#v-pills-home` / `#tbUsuario`), controles de exportación (PDF, Excel, CSV, Impresión), alta mediante modal de 3 sub-pestañas (`Usuario`, `Config. Fija`, `Config. Más Despliegue`), subida de trazo de firma manuscrita, edición integral, restablecimiento de contraseña con botón rápido `DNI` (`RN-USR-003`) y conmutación de estado operativo (Activo/Inactivo) mediante diálogo modal confirmatorio SÍ/NO.

2. **[Sub-Flujo 02: Pestaña Adm. Perfil (Gestión de Roles RBAC)](./administracion_usuarios/subflujo_02_gestion_perfiles.md)** (`SUBFLUJO-HUB-010-02` / `HU-FIJ-070`):  
   Gobierna el catálogo de roles (`#v-pills-profile` / `#tbAdmPerfil`), alta y edición mediante modal (`#modalRegistroPerfil`) con denominación textual única (`RN-PRF-001`) y asignación masiva desacoplada de `Permisos Fija` y `Permisos Más Despliegue`, visualización de usuarios asociados por rol (ícono ojo / `#modalProfile`) y conmutación de estado del perfil.

3. **[Sub-Flujo 03: Pestaña Log Movimientos (Auditoría Técnica)](./administracion_usuarios/subflujo_03_log_movimientos.md)** (`SUBFLUJO-HUB-010-03` / `HU-FIJ-071`):  
   Consola centralizada de auditoría forense de solo lectura (`#tabLog` / `#tbAdmLog`) con persistencia inmutable append-only (`RN-LOG-001`), capturando timestamp estricto `YYYY-MM-DD HH:MM:SS`, usuario operador, descripción y snapshot JSON de valores anteriores y nuevos ante cualquier mutación administrativa.

4. **[Sub-Flujo 04: Consultas Cruzadas de Perfiles y Permisos (Fija y Despliegue)](./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md)** (`SUBFLUJO-HUB-010-04` / `HU-FIJ-072`):  
   Herramientas analíticas y reportes de auditoría estructurados en dos sub-pestañas: *"Perfiles Por Usuario"* (conteo exacto de cuentas y modal nominal `#modalProfile`) y *"Permisos Por Perfil"* (matriz de URLs autorizadas, buscador en tiempo real y exportación consolidada en PDF, Excel y CSV).

5. **[Sub-Flujo 05: Reporte de Firmas Digitalizadas (Fija / Despliegue)](./administracion_usuarios/subflujo_05_reporte_firmas.md)** (`SUBFLUJO-HUB-010-05` / `HU-FIJ-073`):  
   Directorio visual oficial de firmas manuscritas digitalizadas para Red Fija (`#tabReporteFirma`) y +Despliegue (`#tabReporteFirmaDespliegue`), con renderizado visual del trazo gráfico (`RN-SIG-001`), ampliación/descarga e icono interactivo de edición directa para sustitución de imagen y sincronización cloud bidireccional.

### 1.3 Matriz RACI Integral

| Actividad Operativa / Fase | Administrador de Sistema / RBAC | Auditor de Seguridad | Empresa Colaboradora (EECC / TDP) | Sistema PlanObra HubLean (Core) |
|---|:---:|:---:|:---:|:---:|
| **1. Carga Inicial y Validación de Seguridad (Permiso 431 / JWT)** | **A / R** | I | I | **S** |
| **2. Mantenimiento y Alta de Cuentas de Usuario (Sub-Flujo 01)** | **A / R** | I | C | **S** |
| **3. Restablecimiento de Credenciales y Cambio de Estado (Sub-Flujo 01)** | **A / R** | I | I | **S** |
| **4. Definición y Parametrización de Perfiles RBAC (Sub-Flujo 02)** | **A / R** | C | I | **S** |
| **5. Ingesta y Consulta de Bitácora de Auditoría (Sub-Flujo 03)** | I | **A / R** | I | **S** |
| **6. Consultas Cruzadas y Exportación de Matrices (Sub-Flujo 04)** | **A / R** | **A / R** | I | **S** |
| **7. Fiscalización y Actualización de Firmas Digitales (Sub-Flujo 05)** | **A / R** | **A / R** | C | **S** |

> **Leyenda RACI:** **A** = Accountable (Responsable final); **R** = Responsible (Ejecutor); **C** = Consulted (Consultado); **I** = Informed (Informado); **S** = Support (Sistema de soporte/orquestador).

---

## 2. Diagramas del Proceso (Mermaid Nativo Poka-Yoke)

### 2.1 Diagrama de Navegación y Orquestación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph sub_inicio ["1. Entrada y Validación de Seguridad"]
        start_node(["🟢 Inicio: Acceso a /getAdmUsuario"])
        val_jwt{"🔐 ¿Token JWT Válido y Permiso 431 Activo?"}
        err_403["🚫 Error 403 / Redirección forzada a Login"]
        load_master["📊 Inicializar Consola Maestra: Cargar Catálogos y Pestañas"]
        nav_tabs{"❓ ¿Pestaña Operativa Seleccionada?"}
    end

    subgraph sub_tab1 ["2. Pestaña Adm. Usuario (Sub-Flujo 01)"]
        tab1_grid["📋 Renderizar tbUsuario (Columnas, Exportar y + Add)"]
        tab1_actions{"❓ Acción en Adm. Usuario"}
        tab1_modal["📝 Modal #modalRegistroUsuario (3 Sub-Pestañas):<br>• Usuario (Datos Personales y Firma)<br>• Config. Fija (Perfiles, Validación, Firma)<br>• Config. +Despliegue (Perfiles, Roles, EECC)"]
        tab1_pwd["🔑 Modal #modalChangePassword:<br>Nueva clave y Botón rápido DNI"]
        tab1_toggle["🔄 Modal Confirmación SÍ/NO:<br>Conmutar Estado Activo / Inactivo"]
    end

    subgraph sub_tab2 ["3. Pestaña Adm. Perfil (Sub-Flujo 02)"]
        tab2_grid["📋 Renderizar tbAdmPerfil (Perfiles, Cant. Usuarios, Estado)"]
        tab2_actions{"❓ Acción en Adm. Perfil"}
        tab2_modal["📝 Modal #modalRegistroPerfil:<br>• Nombre único de Perfil<br>• Selección múltiple Permisos Fija<br>• Selección múltiple Permisos +Despliegue"]
        tab2_detail["👥 Modal #modalProfile: Detalle nominal de usuarios del rol"]
    end

    subgraph sub_tab3 ["4. Pestaña Log Movimientos (Sub-Flujo 03)"]
        tab3_grid["📋 Renderizar tbAdmLog (Read-Only):<br>Timestamp, Operador, Descripción, Payload JSON"]
        tab3_expand["🔍 Inspección de Snapshot JSON con 'Ver más'"]
    end

    subgraph sub_tab4 ["5. Consultas Cruzadas (Sub-Flujo 04)"]
        tab4_choice{"❓ Sub-Pestaña de Consulta"}
        tab4_pu["📊 Perfiles Por Usuario: Conteo y modal de operadores"]
        tab4_pp["📊 Permisos Por Perfil: Matriz de URLs y búsqueda reactiva"]
        tab4_exp["📥 Exportación General: PDF, Excel (.xlsx) y CSV"]
    end

    subgraph sub_tab5 ["6. Reporte de Firmas (Sub-Flujo 05)"]
        tab5_choice{"❓ Dominio de Firmas"}
        tab5_fija["🏢 Tab Firmas Fija: Grilla con miniatura de trazo manuscrito"]
        tab5_desp["🚀 Tab Firmas Despliegue: Grilla con miniatura de trazo"]
        tab5_actions{"❓ Acción sobre Firma"}
        tab5_view["🔍 Clic miniatura: Previsualizar / Descargar imagen"]
        tab5_edit["✏️ Clic lápiz: Edición directa y sustitución de firma"]
    end

    subgraph sub_cierre ["7. Cierre Transaccional y Persistencia"]
        act_audit["💾 Ingesta Asíncrona en log_adm_configuracion (Append-Only)"]
        act_refresh["🔄 Actualización Reactiva de Grillas en Pantalla"]
        end_node(["🔴 Fin: Operación Consolidada"])
    end

    start_node --> val_jwt
    val_jwt -->|"No"| err_403
    val_jwt -->|"Sí"| load_master
    load_master --> nav_tabs

    nav_tabs -->|"Adm. Usuario (#v-pills-home)"| tab1_grid
    tab1_grid --> tab1_actions
    tab1_actions -->|"+ Add / Editar"| tab1_modal
    tab1_actions -->|"Restablecer Clave"| tab1_pwd
    tab1_actions -->|"Cambiar Estado"| tab1_toggle

    tab1_modal & tab1_pwd & tab1_toggle --> act_audit

    nav_tabs -->|"Adm. Perfil (#v-pills-profile)"| tab2_grid
    tab2_grid --> tab2_actions
    tab2_actions -->|"+ Add / Editar"| tab2_modal
    tab2_actions -->|"Ver Detalle (Ojo)"| tab2_detail
    tab2_actions -->|"Conmutar Estado"| act_audit
    tab2_modal --> act_audit

    nav_tabs -->|"Log Movimientos (#tabLog)"| tab3_grid
    tab3_grid --> tab3_expand

    nav_tabs -->|"Consultas Cruzadas (#tabPerfiles)"| tab4_choice
    tab4_choice -->|"Perfiles Por Usuario"| tab4_pu
    tab4_choice -->|"Permisos Por Perfil"| tab4_pp
    tab4_pp --> tab4_exp

    nav_tabs -->|"Reporte de Firmas (#tabReporteFirma)"| tab5_choice
    tab5_choice -->|"Red Fija"| tab5_fija
    tab5_choice -->|"+Despliegue"| tab5_desp
    tab5_fija & tab5_desp --> tab5_actions
    tab5_actions -->|"Ver / Descargar"| tab5_view
    tab5_actions -->|"Editar Firma"| tab5_edit
    tab5_edit --> tab1_modal

    act_audit --> act_refresh
    tab3_expand & tab4_exp & tab5_view & act_refresh --> end_node
```

### 2.2 Diagrama de Secuencia E2E Multi-Subflujo (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Auditor
    participant UI as Consola Web HubLean (Angular 18+)
    participant GATEWAY as API Gateway / Seguridad (OAuth2 JWT)
    participant CORE as HubLean Core (Spring Boot 3)
    participant S3 as Storage Cloud (Bucket S3 Firmas)
    participant DB as Base de Datos Aurora (usuario, perfil, log)

    %% 1. Autenticación y Carga
    Admin->>UI: 1. Ingresa a /getAdmUsuario
    UI->>GATEWAY: 2. GET /api/v1/hublean/mantenimiento/usuarios (Bearer JWT)
    GATEWAY->>GATEWAY: 3. Valida Token, Claims y Permiso DB 431 (fija:usuarios:read)
    alt Token Inválido o Sin Permiso
        GATEWAY-->>UI: 4. Retorna 401 Unauthorized / 403 Forbidden
        UI-->>Admin: Redirección forzada a Login
    else Autorizado
        GATEWAY->>CORE: 5. Reenvía petición con contexto de seguridad
        CORE->>DB: 6. SELECT catálogos maestros (usuarios, perfiles, EECC, jefaturas)
        DB-->>CORE: 7. Retorna datasets de configuración
        CORE-->>UI: 8. DTO consolidado con datos de las 5 pestañas
        UI-->>Admin: 9. Renderiza Consola Maestra con pestañas habilitadas
    end

    %% 2. Caso Alta de Usuario con Firma (Sub-Flujo 01)
    opt Transacción: Registro / Edición de Usuario (Sub-Flujo 01)
        Admin->>UI: 10. Completa modal #modalRegistroUsuario y adjunta trazo (.png)
        UI->>GATEWAY: 11. POST /api/v1/usuarios (Multipart: JSON + Imagen Firma)
        GATEWAY->>CORE: 12. Valida Scopes (fija:usuarios:write) y reglas RN-USR-001/002/005
        CORE->>S3: 13. PUT archivo firma cifrado (SSE-KMS)
        S3-->>CORE: 14. Retorna URI/Key de almacenamiento de firma
        CORE->>DB: 15. INSERT transaccional en usuario, usuario_fija y perfil_usuario
        CORE->>DB: 16. INSERT asíncrono en log_adm_configuracion (RN-LOG-001)
        CORE-->>UI: 17. 201 Created (MSG-FIJ-SUC-069)
        UI-->>Admin: 18. Notificación toast de éxito y actualización de tbUsuario
    end

    %% 3. Caso Creación de Perfil RBAC (Sub-Flujo 02)
    opt Transacción: Parametrización de Perfil RBAC (Sub-Flujo 02)
        Admin->>UI: 19. Ingresa denominación y selecciona permisos Fija y +Despliegue
        UI->>GATEWAY: 20. POST /api/v1/perfiles (desc_perfil, permisosFija[], permisosMasDesp[])
        GATEWAY->>CORE: 21. Valida unicidad (RN-PRF-001) y permisos RBAC
        CORE->>DB: 22. INSERT en perfil y relaciones en perfil_permiso / perfil_permiso_mas_desp
        CORE->>DB: 23. INSERT en log_adm_configuracion
        CORE-->>UI: 24. 200 OK (MSG-FIJ-SUC-070)
        UI-->>Admin: 25. Alerta de confirmación y refresco de tbAdmPerfil
    end

    %% 4. Caso Consulta de Auditoría (Sub-Flujo 03)
    opt Consulta: Bitácora de Log de Movimientos (Sub-Flujo 03)
        Admin->>UI: 26. Clic en pestaña Log Movimientos (#tabLog)
        UI->>CORE: 27. GET /api/v1/usuarios/logs (Paginado, orden descendente)
        CORE->>DB: 28. SELECT * FROM log_adm_configuracion ORDER BY fecha_registro DESC
        DB-->>CORE: 29. Dataset inmutable con payloads JSON
        CORE-->>UI: 30. Renderiza tabla tbAdmLog con bloques JSON colapsables
        UI-->>Admin: 31. Visualización de trazabilidad forense
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz por Pestaña

| Pestaña / Vista | Sub-Flujo Vinculado | Elemento / Modal UI | Tipo Funcional | Datos y Dependencias | Comportamiento y Validación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Adm. Usuario** (`#v-pills-home`) | Sub-Flujo 01 | `#tbUsuario` | Grilla DataTable Paginada | Catálogo de usuarios activos e inactivos de Red Fija y dominios integrados. | Ordenamiento por columnas, badges de estado, exportación a PDF, Excel, CSV e Impresión. |
| **Adm. Usuario** | Sub-Flujo 01 | `#modalRegistroUsuario` | Modal Dialog (3 Sub-pestañas) | Datos personales, catálogos EECC, perfiles Fija/+Despliegue, proyectos y firmas. | Valida formato DNI (8 dígitos), unicidad en BD (`RN-GLO-001`), formato de firma PNG/JPG máx 2 MB (`RN-USR-005`). |
| **Adm. Usuario** | Sub-Flujo 01 | `#modalChangePassword` | Modal Dialog | Campos Contraseña, Repita Contraseña y botón rápido `DNI`. | Botón `DNI` autocompleta con número de documento y activa `mustChangePassword = true` (`RN-USR-003`). |
| **Adm. Usuario** | Sub-Flujo 01 | `#dlgConfirmarCambioEstado` | Modal Pop-up Confirmación | Diálogo interactivo binario SÍ / NO. | Solicita confirmación obligatoria: *"¿Está seguro de desactivar/activar este usuario?"*. |
| **Adm. Perfil** (`#v-pills-profile`) | Sub-Flujo 02 | `#tbAdmPerfil` | Grilla DataTable | Lista consolidada de roles, perfiles y cantidad de operadores asociados. | Despliega columnas `NRO`, `PERFIL`, `CANT. USUARIOS ASIGNADOS`, `ESTADO`, `ACCIÓN`. |
| **Adm. Perfil** | Sub-Flujo 02 | `#modalRegistroPerfil` | Modal Dialog | Campo nombre de perfil (`#perfil`) y selectores múltiples de permisos. | Desacopla permisos en dos selectores masivos: `Permisos Fija` y `Permisos Más Despliegue`. Valida unicidad (`RN-PRF-001`). |
| **Adm. Perfil** | Sub-Flujo 02 / 04 | `#modalProfile` | Modal Dialog | Detalle nominal de operadores asignados a un rol específico. | Despliega columnas: `Nombre Completo`, `Usuario (Login)`, `DNI` y `Cargo`. |
| **Log Movimientos** (`#tabLog`) | Sub-Flujo 03 | `#tbAdmLog` | Grilla DataGrid (Read-Only) | Tabla `log_adm_configuracion` con orden descendente por fecha. | Componentes de solo lectura. Presenta `NRO`, `USUARIO`, `FECHA`, `DESCRIPCIÓN` y bloque de código `JSON`. |
| **Consultas Cruzadas** (`#tabPerfiles`) | Sub-Flujo 04 | `#tbPerfilesPorUsuario` | Grilla DataGrid | Conteo agregado de usuarios asignados por perfil. | Permite auditoría de concentración de privilegios; botón de ojo abre `#modalProfile`. |
| **Consultas Cruzadas** (`#tabPermisoPorPerfiles`) | Sub-Flujo 04 | `#tbPermisosPorPerfil` | Grilla DataGrid + Búsqueda | Matriz completa de roles y rutas URL autorizadas. | Buscador reactivo en tiempo real por perfil o palabra clave de ruta; botones de exportación PDF, Excel y CSV. |
| **Reporte Firmas** (`#tabReporteFirma`) | Sub-Flujo 05 | Grilla Firmas Red Fija | Directorio Visual | Endpoint `/getDigitalSingFija` y repositorio de imágenes S3. | Renderizado visual del trazo en miniatura (`#imgFirmaPreview`), visualización/descarga y edición directa vía ícono de lápiz. |
| **Reporte Firmas** (`#tabReporteFirmaDespliegue`) | Sub-Flujo 05 | Grilla Firmas +Despliegue | Directorio Visual | Endpoint `/getDigitalSingDespliegue` y repositorio S3. | Renderizado visual del trazo para operaciones de despliegue móvil, con edición directa y sincronización cruzada. |

---

## 4. Matriz Consolidada de Excepciones y Respuestas de Control

| Disparador de Excepción | Código SSOT | Código Interno | Módulo / Subflujo | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Acceso sin token JWT válido o sin Permiso DB 431 | `MSG-GLO-002` | `AUTH-403` | Seguridad Core | Deniega el ingreso y redirige a la pantalla de login. | Redirección forzada a Login (`redirect('login')`) |
| Intento de registrar usuario con DNI o Login preexistente | `MSG-FIJ-ERR-002` | `EX-USR-001` | Sub-Flujo 01 | Bloquea la inserción y mantiene abierto el modal con los datos cargados. | `"El DNI o usuario ya se encuentra registrado en el sistema."` |
| Discrepancia entre "Contraseña" y "Repita Contraseña" | `MSG-FIJ-ERR-004` | `EX-USR-002` | Sub-Flujo 01 | Impide el guardado y resalta los campos de clave en rojo. | `"Las contraseñas ingresadas no coinciden. Verifique e intente nuevamente."` |
| Omisión de campos obligatorios en pestaña "Usuario" | `MSG-FIJ-ERR-003` | `EX-USR-003` | Sub-Flujo 01 | Bloquea el envío y enfoca reactivamente los campos no conformes. | `"Debe completar todos los campos obligatorios del usuario antes de guardar."` |
| Cancelación de cambio de estado (clic en botón "NO") | N/A | `EX-USR-004` | Sub-Flujo 01 | Cierra silenciosamente el pop-up modal sin alterar la base de datos. | *(Cierre silencioso de modal; grilla inalterada)* |
| Intento de guardar un perfil con nombre ya existente | `MSG-FIJ-ERR-070A`| `EX-PRF-001` | Sub-Flujo 02 | Interrumpe la transacción y mantiene el formulario de perfil activo. | `"Ya existe un perfil registrado con el mismo nombre."` |
| Envío de formulario de perfil con el nombre vacío | `MSG-FIJ-ERR-070B`| `EX-PRF-002` | Sub-Flujo 02 | Marca el campo en estado inválido y detiene el submit. | `"Debe ingresar un nombre para el perfil."` |
| Inactivación de un perfil que mantiene usuarios asignados | `MSG-FIJ-WRN-070` | `EX-PRF-003` | Sub-Flujo 02 | Emite alerta preventiva solicitando confirmación expresa de revocación. | `"El perfil tiene usuarios asociados. ¿Está seguro de inactivarlo?"` |
| Intento de edición directa de registros en log de auditoría | `MSG-GLO-001` | `EX-LOG-001` | Sub-Flujo 03 | Los controles se configuran como solo lectura; la interfaz bloquea eventos. | *(Componente inmutable de solo lectura)* |
| Consulta de usuarios de un perfil sin asignaciones | `MSG-FIJ-INF-072` | `EX-REP-001` | Sub-Flujo 04 | Abre modal `#modalProfile` informando ausencia de personas vinculadas. | `"El perfil seleccionado no cuenta con usuarios asignados actualmente."` |
| Búsqueda de permisos o rutas sin coincidencias | `MSG-FIJ-INF-072B`| `EX-REP-002` | Sub-Flujo 04 | Despliega la grilla vacía con aviso contextual de filtro. | `"No se encontraron permisos o perfiles que coincidan con la búsqueda."` |
| Archivo de firma no localizado en el repositorio cloud | `MSG-FIJ-ERR-073` | `EX-SIG-001` | Sub-Flujo 05 | Muestra ícono de trazo pendiente y notifica al auditor. | `"No se encontró el archivo de firma en el servidor. Actualice la firma del usuario."` |
| Archivo de firma con formato inválido o peso mayor a 2 MB | `MSG-FIJ-ERR-005` | `EX-SIG-002` | Sub-Flujo 01 / 05 | Rechaza el archivo en el file uploader exigiendo PNG/JPG $\le 2\text{ MB}$. | `"El archivo de firma seleccionado debe ser una imagen válida (PNG o JPG) y no exceder los 2 MB."` |

---

## 5. Catálogo Maestro de Reglas de Negocio Vinculadas (SSOT)

### 5.1 Reglas Globales y de Acceso (RN-GLO)
* **`RN-GLO-001 - Unicidad de Identidades, Credenciales y Perfiles`:**  
  Garantiza la estricta unicidad en el repositorio central de identidades: no pueden coexistir dos usuarios con el mismo DNI/CE ni con el mismo login (`username`), ni dos perfiles RBAC con la misma denominación textual.
* **`RN-GLO-002 - Autenticación Mandatoria (JWT) y Control de Acceso RBAC`:**  
  Toda interacción transaccional o de consulta exige la validación del token de autenticación Bearer JWT y la posesión activa del rol y scope correspondiente (`fija:usuarios:read`, `fija:usuarios:write`, `fija:usuarios:state`, `fija:usuarios:manage`).

### 5.2 Reglas del Dominio de Usuarios e Identidad (RN-USR)
* **`RN-USR-001 - Validación de Documentos de Identidad Nacional (Perú)`:**  
  Para `DNI`: exactamente 8 dígitos numéricos (regex `^[0-9]{8}$`). Para `CARNET DE EXTRANJERÍA`: entre 9 y 12 caracteres alfanuméricos (regex `^[a-zA-Z0-9]{9,12}$`). No se permiten espacios ni caracteres especiales.
* **`RN-USR-002 - Complejidad de Contraseñas y Notificación Asíncrona`:**  
  Contraseñas de longitud $\ge 8$ y $\le 64$ caracteres, conteniendo al menos 1 mayúscula, 1 minúscula, 1 número y 1 carácter especial (`@$!%*?&#._-`). Cifrado obligatorio con BCrypt (factor $\ge 12$). Notificación asíncrona inmediata por correo ante cualquier modificación de credenciales.
* **`RN-USR-003 - Credencial Temporal 'Establecer como DNI' y Forzado de Cambio`:**  
  El botón rápido asigna el documento de identidad como clave temporal y marca la bandera `mustChangePassword = true`, forzando la renovación de contraseña en el siguiente inicio de sesión antes de habilitar los módulos operativos.
* **`RN-USR-005 - Especificaciones y Repositorio de Firma Gráfica Digital`:**  
  Archivos de firma gráfica en formato `.png` (con transparencia) o `.jpg`, con resolución nítida y peso máximo de **2 MB**. Almacenamiento seguro en bucket cloud privado (S3 con SSE-KMS) para su estampado en Actas de Certificación de obra.
* **`RN-USR-006 - Integridad de Pertenencia Única a Empresa Colaboradora (EECC)`:**  
  Todo usuario solo puede estar vinculado a una única Empresa Colaboradora (o TDP interno). Aunque posea múltiples perfiles o subproyectos de Fija y +Despliegue, su adscripción contractual patronal es unitaria e indivisible.
* **`RN-USR-007 - Matriz de Validación Presupuestal Escalonada Fija`:**  
  La autorización de gasto en Red Fija se parametriza mediante la tupla $\langle \text{Proyecto}, \text{Jefatura Territorial (1..17)}, \text{Nivel de Validación} \rangle$, donde el nivel puede ser `Ninguno`, `Nivel 1` (Revisión técnica inicial) o `Nivel 2` (Aprobación financiera vinculante).
* **`RN-USR-008 - Parametrización y Roles de Firma Digital (Fija y +Despliegue)`:**  
  La facultad de suscribir actas queda condicionada a la asignación de uno de los 4 roles institucionales (`Gerente`, `Jefe TDP`, `Empresa Colaboradora`, `Supervisor`) y a la selección de los subproyectos habilitados.

### 5.3 Reglas de Perfiles RBAC (RN-PRF)
* **`RN-PRF-001 - Asignación Múltiple Masiva de Permisos y Desacoplamiento`:**  
  Permite seleccionar simultáneamente múltiples rutas y módulos para un rol, manteniendo la separación física entre permisos de Red Fija (`perfil_permiso`) y +Despliegue (`perfil_permiso_mas_despliegue`).
* **`RN-PRF-002 - Impacto Inmediato en Sesión / Renovación de Token`:**  
  Cualquier adición o revocación de permisos entra en vigencia en el siguiente inicio de sesión o renovación de token del usuario asignado.

### 5.4 Reglas de Auditoría y Trazabilidad (RN-LOG)
* **`RN-LOG-001 - Inmutabilidad y Persistencia Append-Only de Auditoría`:**  
  Los registros de la tabla `log_adm_configuracion` son inmutables. Queda prohibida cualquier mutación (UPDATE/DELETE) desde la interfaz o por servicios de usuario.
* **`RN-LOG-002 - Estructura Estricta de Campos y Timestamp Forense`:**  
  Todo evento debe registrarse con marca de tiempo precisa `YYYY-MM-DD HH:MM:SS`, operador responsable, descripción legible y bloque serializado JSON con el detalle de campos anteriores y modificados.
* **`RN-LOG-003 - Cobertura Integral de Eventos de Seguridad`:**  
  Ninguna operación administrativa de alta, baja, cambio de contraseña o alteración de perfiles se considera completa sin la confirmación de escritura en la bitácora de auditoría.

### 5.5 Reglas de Reportería y Firmas (RN-REP / RN-SIG)
* **`RN-REP-001 - Consistencia de Conteo de Usuarios por Rol`:**  
  El contador "Total de Usuarios" debe reflejar con exactitud matemática la cantidad de cuentas vinculadas activas e inactivas.
* **`RN-REP-002 - Trazabilidad Exhaustiva de Rutas en Auditoría`:**  
  La columna de permisos debe listar todas las rutas absolutas y relativas asociadas al perfil para fiscalización de seguridad.
* **`RN-SIG-001 - Renderizado Visual Obligatorio del Trazo de Firma`:**  
  La columna `FIRMA` debe renderizar la imagen gráfica del trazo y no una ruta de texto. Si el usuario no cuenta con rúbrica, muestra el badge *"PENDIENTE"*.
* **`RN-SIG-002 - Edición Directa de Credenciales y Firma`:**  
  El ícono de lápiz en el directorio de firmas permite la edición inmediata de la ficha y la sustitución del trazo sin obligar a cambiar manualmente a la pestaña 1.
* **`RN-SIG-003 - Réplica Bidireccional de Imagen de Firma`:**  
  Toda imagen de firma actualizada se sincroniza de forma inmediata tanto en el repositorio de Red Fija (`obra2.0`) como en el de +Despliegue (`obra2.1`).

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas Nucleares

#### Capacidad 1: Gestión de Identidades, Filiación de Usuarios y Asignación Cross-Domain
* **Subflujo de Origen:** [Sub-Flujo 01: Pestaña Adm. Usuario](./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md) (`SUBFLUJO-HUB-010-01`)
* **Historia de Usuario Asociada:** `HU-FIJ-069`
* **Propósito Operativo:** Administrar el ciclo de vida de las cuentas de usuario, validación de filiación (DNI/CE), asignación de contratas, carga de trazo de firma, asignación de proyectos/jefaturas/subproyectos, reseteo de claves y conmutación de estado.
* **Criterios de Entrada:** Token JWT con scope `fija:usuarios:write`, datos filiatorios válidos y archivo de firma PNG/JPG $\le 2\text{ MB}$.
* **Lógica de Decisión:** Verificación de no duplicidad (`RN-GLO-001`, `RN-USR-001`), forzado de cambio de clave con botón DNI (`RN-USR-003`) y confirmación binaria de estado.
* **Efecto de Negocio:** Cuenta de usuario creada/actualizada, firma disponible en S3 y evento auditado en `log_adm_configuracion`.

#### Capacidad 2: Parametrización y Gobernanza de Perfiles RBAC Multi-Dominio
* **Subflujo de Origen:** [Sub-Flujo 02: Pestaña Adm. Perfil](./administracion_usuarios/subflujo_02_gestion_perfiles.md) (`SUBFLUJO-HUB-010-02`)
* **Historia de Usuario Asociada:** `HU-FIJ-070`
* **Propósito Operativo:** Gestionar la creación, edición y activación de roles RBAC, asociando de forma desacoplada conjuntos masivos de rutas URL para Red Fija y +Despliegue.
* **Criterios de Entrada:** Nombre de perfil único en base de datos y selección de al menos un permiso o módulo.
* **Lógica de Decisión:** Validación de unicidad de rol (`RN-PRF-001`) e impacto de vigencia en renovación de token (`RN-PRF-002`).
* **Efecto de Negocio:** Matriz de autorizaciones actualizada y disponible para evaluación en gateways y directivas frontend.

#### Capacidad 3: Consulta y Trazabilidad Forense del Log de Movimientos
* **Subflujo de Origen:** [Sub-Flujo 03: Pestaña Log Movimientos](./administracion_usuarios/subflujo_03_log_movimientos.md) (`SUBFLUJO-HUB-010-03`)
* **Historia de Usuario Asociada:** `HU-FIJ-071`
* **Propósito Operativo:** Brindar a los auditores de seguridad una bitácora inmutable append-only para fiscalizar quién, cuándo y qué mutaciones se realizaron en las cuentas y roles.
* **Criterios de Entrada:** Permiso de lectura de auditoría (`fija:usuarios:read` / `ROLE_AUDITORIA`).
* **Lógica de Decisión:** Consultas indexadas por fecha descendente, renderizado de snapshots JSON legibles y componentes de solo lectura (`RN-LOG-001`, `RN-LOG-002`).
* **Efecto de Negocio:** Transparencia forense y cumplimiento de lineamientos DevSecOps y gobernanza CoE Seguridad.

#### Capacidad 4: Auditoría Analítica y Reportes Cruzados de Perfiles y Permisos
* **Subflujo de Origen:** [Sub-Flujo 04: Consultas Cruzadas](./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md) (`SUBFLUJO-HUB-010-04`)
* **Historia de Usuario Asociada:** `HU-FIJ-072`
* **Propósito Operativo:** Proveer vistas consolidadas de concentración de usuarios por rol y desglose de URLs asignadas por perfil, con exportación en PDF, Excel y CSV.
* **Criterios de Entrada:** Petición de consulta o exportación de reportes generales.
* **Lógica de Decisión:** Conteo matemático íntegro (`RN-REP-001`), listado exhaustivo de permisos (`RN-REP-002`) y filtros de búsqueda reactiva.
* **Efecto de Negocio:** Insumos para auditorías internas de seguridad, certificaciones SOX e integración con plataformas SIEM.

#### Capacidad 5: Fiscalización y Directorio Visual de Firmas Digitalizadas
* **Subflujo de Origen:** [Sub-Flujo 05: Reporte de Firmas](./administracion_usuarios/subflujo_05_reporte_firmas.md) (`SUBFLUJO-HUB-010-05`)
* **Historia de Usuario Asociada:** `HU-FIJ-073`
* **Propósito Operativo:** Fiscalizar la existencia y calidad del trazo de firma digitalizada de los usuarios habilitados para firmar actas de certificación de Red Fija y +Despliegue, facilitando su edición directa.
* **Criterios de Entrada:** Acceso a las pestañas de reporte de firmas de Fija o +Despliegue.
* **Lógica de Decisión:** Renderizado visual de miniatura gráfica (`RN-SIG-001`), edición directa mediante lápiz (`RN-SIG-002`) y réplica automática cross-domain (`RN-SIG-003`).
* **Efecto de Negocio:** Aseguramiento de la validez legal y visual de las firmas que se estamparán en las Actas de Certificación de obra.

### 6.2 Impacto en Procesos Consumidores Downstream
Las parametrizaciones y cuentas administradas en este orquestador alimentan directamente los siguientes flujos de negocio:
1. **Certificación de Obras (Fija y +Despliegue):** Los roles de firma (`RN-USR-008`), subproyectos habilitados y las firmas gráficas custodiadas en S3 (`RN-USR-005`) se consumen en la generación de Actas de Certificación Capex/Opex.
2. **Validación Presupuestal de Cotizaciones:** La matriz de validación por proyecto, jefatura y nivel (`RN-USR-007`) rige la habilitación de bandejas de validación de cotización de obra.
3. **Gestión de Órdenes de Compra (SAP ERP / GETEC):** Los permisos de asignación determinan qué gestores pueden emitir y visar solicitudes de OC.
4. **Control de Acceso Operativo:** Las directivas frontend (`*hasPermission`) y anotaciones backend (`@PreAuthorize`) de todos los microservicios evalúan los perfiles y permisos definidos en este módulo.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Flujo Maestro** | `HU-FIJ-068` | Consola Maestra de Usuarios, Perfiles y Auditoría HubLean | `hublean` | Orquestador / Consola | `04_borradores/HU-FIJ-068/` (`Draft`) |
| **Sub-Flujo 01** | `HU-FIJ-069` | Gestión Integral de Cuentas de Usuario, Asignación Cross-Domain y Credenciales | `hublean` | Funcional / Transaccional | `04_borradores/HU-FIJ-069/` (`Draft`) |
| **Sub-Flujo 02** | `HU-FIJ-070` | Administración de Perfiles y Matriz de Permisos Desacoplados | `hublean` | Funcional / Transaccional | `04_borradores/HU-FIJ-070/` (`Draft`) |
| **Sub-Flujo 03** | `HU-FIJ-071` | Auditoría Forense y Log de Movimientos de Usuarios | `hublean` | Consulta / Auditoría | `04_borradores/HU-FIJ-071/` (`Draft`) |
| **Sub-Flujo 04** | `HU-FIJ-072` | Consultas Cruzadas de Perfiles y Permisos con Exportación Masiva | `hublean` | Consulta / Reportería | `04_borradores/HU-FIJ-072/` (`Draft`) |
| **Sub-Flujo 05** | `HU-FIJ-073` | Directorio y Fiscalización Visual de Firmas Digitales HubLean | `hublean` | Funcional / Galería | `04_borradores/HU-FIJ-073/` (`Draft`) |
