---

flow_id: "FLUJO-HUB-010"

name: "Flujo Maestro Oficial: Administración de Usuarios y Perfiles"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1..0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-134"

  child_stories:

    - "HU-USR-001"

    - "HU-USR-002"

    - "HU-USR-003"

    - "HU-USR-004"

    - "HU-USR-005"

    - "HU-FIJ-068"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getAdmUsuario"

  permission_db_id: 431

  controller: "controllers/cf_hublean_mantenimiento/C_adm_usuario.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

---



# Flujo Maestro Oficial: Administración de Usuarios y Perfiles (`getAdmUsuario`)



> **Identificador del Flujo:** `FLUJO-HUB-010`  

> **Propósito:** Actuar como el Orquestador Maestro Nuclear para la administración integral de usuarios, perfiles de acceso RBAC, parametrización de permisos transversales para los dominios Red Fija y +Despliegue, gestión de firmas digitalizadas y trazabilidad de auditoría en la consola HubLean.  

> **Ruta Legacy de Acceso:** `getAdmUsuario` (Permiso DB: 431 - Administración de Usuarios, Módulo Padre 426: Mantenimiento)  

> **Dominio:** Red Fija / Shared Governance (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

Gobernar el ciclo de vida completo de las identidades de usuario, credenciales, perfiles de acceso RBAC y firmas manuscritas digitalizadas. Permite a los administradores de seguridad y control de acceso auditar, crear, actualizar, activar o inhabilitar usuarios y roles de forma centralizada, manteniendo la sincronización entre las plataformas de Red Fija (`obra2.0`) y +Despliegue (`obra2.1` / `transporte_db`).



### 1.2 Alcance y Cobertura Multi-Dominio (Red Fija y +Despliegue)

El módulo se encuentra atomizado en 5 Sub-Flujos Derivados Operativos:

1. **[Sub-Flujo 01: Pestaña Adm. Usuario (Gestión Principal de Cuentas)](./administracion_usuarios/subflujo_01_gestion_usuarios_fija.md)**: Catálogo maestro (`NRO`, `USUARIO`, `NOMBRE`, `APE. PATERNO`, `APE. MATERNO`, `DNI`, `ESTADO`, `EMP. COLAB`, `FIRMA`, `ACCIÓN`), botones globales (PDF, Excel, CSV, Imprimir, `+ Add`), modal de 3 sub-pestañas (`Usuario`, `Config. Fija`, `Config. Más Despliegue`), acciones de fila (Editar con lápiz, restablecer clave con botón rápido `DNI`, conmutar estado con pop-up confirmatorio SÍ/NO).

2. **[Sub-Flujo 02: Pestaña Adm. Perfil (Gestión de Roles RBAC)](./administracion_usuarios/subflujo_02_gestion_perfiles.md)**: Catálogo de perfiles (`NRO`, `PERFIL`, `CANT. USUARIOS ASIGNADOS`, `ESTADO`, `ACCIÓN`), modal de creación/edición con nombre de texto libre y selección múltiple masiva de `Permisos Fija` y `Permisos Mas Despliegue`.

3. **[Sub-Flujo 03: Pestaña Log Movimientos (Auditoría Técnica)](./administracion_usuarios/subflujo_03_log_movimientos.md)**: Tabla inmutable de solo lectura con columnas `NRO`, `USUARIO`, `FECHA` (Timestamp `YYYY-MM-DD HH:MM:SS`), `DESCRIPCIÓN` y bloque `JSON` con el payload de cambios en BD.

4. **[Sub-Flujo 04: Consultas Cruzadas de Perfiles y Permisos (Fija y Despliegue)](./administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md)**: Pestañas "Perfiles Por Usuario" (con modal de usuarios del perfil vía ícono de ojo) y "Permisos Por Perfil" (con buscador interactivo y exportación general en PDF, Excel y CSV).

5. **[Sub-Flujo 05: Reporte de Firmas Digitalizadas (Fija / Despliegue)](./administracion_usuarios/subflujo_05_reporte_firmas.md)**: Directorio visual de firmas (`NRO`, `NOMBRE`, `USUARIO`, `ESTADO`, `DNI`, `FIRMA` con render visual del trazo, `CARGO`, `EMPRESA`, `ACCIÓN`) con edición directa vía ícono de lápiz.



### 1.3 Matriz RACI

| Actividad Operativa / Fase | Administrador de Sistema / RBAC | Auditor de Seguridad | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Carga Inicial y Verificación de Permiso 431** | **A / R** | I | **S** |
| **2. Delegación a Mantenimiento de Cuentas (Sub-Flujo 01)** | **A / R** | I | **R** |
| **3. Delegación a Parametrización de Perfiles (Sub-Flujo 02)** | **A / R** | I | **R** |
| **4. Ingesta y Consulta de Log de Auditoría (Sub-Flujo 03)** | I | **A / R** | **S** |
| **5. Consulta de Matrices y Firmas (Sub-Flujos 04 y 05)** | **A / R** | **A / R** | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_admin ["Actor: Administrador de Sistema / RBAC"]

        A(["🟢 Inicio: Consola de Administración de Usuarios"]) --> act_cargar["📋 Carga de Consola Central (/getAdmUsuario)"]

        act_cargar --> act_opcion{"❓ Selección de Módulo u Operación"}

        

        act_opcion -- "Gestión de Usuarios Fija/Móvil" --> sf1["📁 Sub-Flujo 01: Mantenimiento de Usuarios y Credenciales"]

        act_opcion -- "Administración de Perfiles RBAC" --> sf2["📁 Sub-Flujo 02: Parametrización de Perfiles y Permisos"]

        act_opcion -- "Log de Auditoría Transaccional" --> sf3["📁 Sub-Flujo 03: Historial y Log de Movimientos"]

        act_opcion -- "Consulta de Permisos por Módulo" --> sf4["📁 Sub-Flujo 04: Vistas Comparativas de Perfiles"]

        act_opcion -- "Gestión de Firmas Digitales" --> sf5["📁 Sub-Flujo 05: Reporte de Firmas Digitalizadas"]

    end



    subgraph sub_hublean ["Actor: HubLean (Backend & Core Services)"]

        act_cargar --> val_rbac{"🔐 Validación Permiso RBAC 431"}

        val_rbac -- "Sin Permiso" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_rbac -- "Autorizado" --> proc_load["📊 Carga Inicial de Combos y Grillas Maestras"]

        proc_load --> act_opcion

        

        sf1 --> act_sf1["Enlace: subflujo_01_gestion_usuarios_fija.md"]

        sf2 --> act_sf2["Enlace: subflujo_02_gestion_perfiles.md"]

        sf3 --> act_sf3["Enlace: subflujo_03_log_movimientos.md"]

        sf4 --> act_sf4["Enlace: subflujo_04_consulta_perfiles_permisos.md"]

        sf5 --> act_sf5["Enlace: subflujo_05_reporte_firmas.md"]

        

        act_sf1 & act_sf2 & act_sf3 & act_sf4 & act_sf5 --> F(["🔴 Fin de Orquestación Maestro"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Administrador de Sistema / RBAC

    participant UI as Consola Web (v_adm_usuario)

    participant CTRL as Controlador C_adm_usuario

    participant MDL as Modelos (m_adm_usuario / m_utils)

    participant DB as Base de Datos (usuario, perfil, permisos_x_perfil)



    U->>UI: 1. Ingrese a la ruta /getAdmUsuario

    UI->>CTRL: 2. Petición GET index()

    CTRL->>CTRL: 3. Valida Permiso DB 431 (getCountPermisoByUsuarioPermiso)

    alt Sin Permiso RBAC 431

        CTRL-->>UI: Redirección automática a /login

        UI-->>U: Muestra pantalla de Autenticación

    else Con Permiso RBAC 431

        CTRL->>MDL: 4. Invocación a m_adm_usuario y m_utils para cargar datos iniciales

        MDL->>DB: 5. SELECT en tablas de usuarios, perfiles, roles y empresas colaboradoras

        DB-->>MDL: 6. Retorna datasets maestros

        MDL-->>CTRL: 7. Resumen de configuración empaquetado

        CTRL-->>UI: 8. Renderiza vista v_adm_usuario con pestañas inicializadas

        UI-->>U: 9. Muestra Consola Central de Usuarios con pestañas habilitadas

    end

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#v-pills-home` (`#contTablaUsuario`) | Contenedor / Grilla | Sub-Flujo 01 / Endpoint `/getAdmUsuario` | Grilla principal de usuarios activos e inactivos del dominio Red Fija |
| `#contTablaUsuarioMasDesp` | Contenedor / Grilla | Sub-Flujo 01 / Endpoint `/getAdmUsuario` | Grilla de usuarios asignados al dominio +Despliegue |
| `#v-pills-profile` (`#contTablaPerfilAdm`) | Contenedor / Grilla | Sub-Flujo 02 / Endpoint `/getAdmUsuario` | Mantenimiento de perfiles RBAC y árbol de permisos |
| `#tabLog` (`#contTablaLogAdm`) | Contenedor / Grilla | Sub-Flujo 03 / Tabla `log_adm_configuracion` | Auditoría de movimientos, cambios de estado y modificaciones de clave |
| `#tabPerfiles` / `#tabPermisoPorPerfiles` | Contenedor / Tablas | Sub-Flujo 04 / Endpoint `/openModalEditarPerfil` | Vistas comparativas de permisos por perfil y usuario |
| `#tabReporteFirma` / `#tabReporteFirmaDespliegue` | Contenedor / Galería | Sub-Flujo 05 / Endpoint `/getDigitalSingFija` | Galería visual y descarga de imágenes de firmas digitales manuscritas |



---



## 4. Matriz de Excepciones y Respuestas de Control



| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
|---|---|---|---|
| Intento de acceso sin Permiso DB 431 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a Login | Redirección automática a Login (`redirect('login')`) |
| Intento de registro con DNI o Login duplicado | `MSG-FIJ-002` | Error de Unicidad SQL / `RN-GLO-001` | Administración de Usuarios | Interrupción del guardado y alerta modal | `"El DNI o usuario ingresado ya se encuentra registrado."` |
| Formato o peso de firma digital inválido | `MSG-FIJ-003` | Validación de archivo `fileFirma` | Administración de Usuarios | Alerta de formato no soportado (PNG/JPG esperado) | `"El archivo seleccionado no es un formato de imagen válido."` |


---



## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-GLO-001 - Unicidad de Identidades y Credenciales:** Previene el registro duplicado de usuarios por DNI o login en las tablas `usuario` y `usuario_mas_desp`.

* **RN-GLO-002 - Control de Accesos RBAC y Matriz de Permisos:** Exige que la asignación de permisos de Red Fija y +Despliegue se parametrice separadamente garantizando el principio de menor privilegio.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación de Carga Inicial y Verificación de Permisos RBAC
* **Propósito Operativo:** Permitir la ejecución de la capacidad de orquestación de carga inicial y verificación de permisos rbac dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Sesión del usuario (`usernameSession`, `idPersonaSession`, `idPerfilSession`).
* **Lógica de Decisión y Reglas de Negocio:** Verificación de Permiso DB 431 vía `m_utils->getCountPermisoByUsuarioPermiso` y recuperación de datos maestros para las 5 pestañas principales.
* **Resultado y Efecto de Negocio:** Renderizado de la vista `v_adm_usuario` con las grillas de usuarios Fija, +Despliegue, perfiles y firmas.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Generación y Exportación del Reporte Unificado de Usuarios
* **Propósito Operativo:** Permitir la ejecución de la capacidad de generación y exportación del reporte unificado de usuarios dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Parámetros de filtrado por estado, EECC o perfil.
* **Lógica de Decisión y Reglas de Negocio:** Ejecución de consulta consolidada recuperando login, nombres, DNI, EECC y estado de firma manuscrita.
* **Resultado y Efecto de Negocio:** Descarga de planilla Excel estandarizada con la relación de usuarios.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
