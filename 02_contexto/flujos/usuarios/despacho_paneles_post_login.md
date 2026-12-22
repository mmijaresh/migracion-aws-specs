# Flujo Oficial de Despacho de Paneles Post-Login y Selección de Entorno Operativo

> **Identificador del Flujo:** `FLUJO-USR-PANEL-INTERMEDIO`  
> **Dominio de Negocio:** `usuarios` / `fija` (Shared Kernel Transversal)  
> **Arquitectura Target:** Angular 18+ (Router Guard & Componentes Standalone), Spring Boot 3 Security / IAM Service  
> **Rutas Mapeadas (Legacy $\rightarrow$ Target):**  
> - `/division` (`C_panelIntermedio.php`) $\rightarrow$ **`/welcome`** (`WelcomeComponent` en `ng-gesosis-shell`)  
> - `/getPanel` / `/welcome_hublean` $\rightarrow$ Rutas federadas de MFEs (`/sites-inventory`, `/pangea`, `/ticketera`, `/fija`, `/despliegue`, `/security`) bajo `WorkspaceLayoutComponent`  
> **Estado:** APROBADO  

---

## 1. Descripción General del Flujo

Tras completar la autenticación primaria en Amazon Cognito (`HU-USR-006`), `ng-gesosis-shell` invoca `GET /security/v1/me/session` y canaliza al usuario hacia el **Selector de Entornos y Divisiones Operativas (`/welcome`)**, que reemplaza al `/division` legacy.

Este componente evalúa `authorizedModules[]`, `tenant` (EECC), `operationalAttributes` y `roles`/`scopes` del usuario para habilitar las tarjetas de acceso hacia los 6 microfrontends federados (`/sites-inventory`, `/fija`, `/despliegue`, `/pangea`, `/ticketera`, `/security`). Si el usuario recién ingresó por Alta JIT y tiene `roles.length === 0`, se redirige a `/sin-permisos`.

---

## 2. Diagrama del Flujo de Navegación y Despacho (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Post-Autenticación y Carga Intermedia (/division)"]
        A(["🟢 Inicio: Autenticación Exitosa"]) --> B["Redirigir a Selector Intermedio (/division)"]
        B --> C["Cargar Datos de Sesión: idUsuario, eeccSession, perfilSession, jefaturaSession"]
        C --> D["Evaluar Scopes y Permisos RBAC por Módulo"]
    end

    subgraph S2 ["2. Evaluación de Permisos y Bifurcación de Paneles"]
        D --> E{"¿Evaluar Opciones de Panel Habilitadas?"}
        E -- "Permiso HubLean Suite" --> F1["Habilitar Opción: HubLean Suite (/welcome_hublean)"]
        E -- "Permiso Gestión Obras Legacy" --> F2["Habilitar Opción: Gestión de Obras (/getPanel)"]
    end

    subgraph S3 ["3. Selección de Usuario y Despacho a Módulos Target"]
        F1 & F2 --> G["Presentar Pantalla Intermedia con Tarjetas de Entorno"]
        G --> H{"¿Qué Entorno Selecciona el Usuario?"}
        
        H -- "Selecciona HubLean Suite" --> I1["Navegar a /welcome_hublean"]
        I1 --> J1["Cargar Módulos: Mantenimiento Subproyectos, Móvil, PangeaCo, Parametrización"]
        
        H -- "Selecciona Gestión de Obras" --> I2["Navegar a /getPanel"]
        I2 --> J2["Cargar Módulos: Consulta Itemplan, Registro OIM, Sisego, Emergencias, OO.PP"]

        J1 & J2 --> K(["🔴 Fin: Navegación al Módulo Seleccionado"])
    end
```

---

## 3. Matriz de Mapeo de Rutas, Controladores y Componentes Target

| Ruta Legacy PHP | Ruta Angular Target (`ng-gesosis-shell`) | Componente Angular Target | Propósito Operativo |
| :--- | :--- | :--- | :--- |
| **`/division`** (`C_panelIntermedio.php`) | **`/welcome`** | `WelcomeComponent` (`pages/welcome/`) | Pantalla principal post-login de selección de división/módulo (`authorizedModules[]`) y contadores resumen. |
| **`/welcome_hublean`** / **`/getPanel`** | **`/fija`**, **`/despliegue`**, **`/pangea`**, **`/sites-inventory`**, **`/ticketera`**, **`/security`** | `WorkspaceLayoutComponent` + `loadFederatedRoutes(...)` | Carga federada de los 6 microfrontends autorizados protegida por `authGuard` y `moduleScopeGuard`. |
| N/A *(Nuevo Alta JIT)* | **`/sin-permisos`** / **`/forbidden`** | Pantalla controlada sin roles / `ForbiddenComponent` | Vista informativa para usuarios auto-aprovisionados sin roles (`roles.length === 0`) o sin permiso sobre un módulo. |

---

## 4. Matriz de Evaluación de Permisos y Sesión

| Parámetro de Sesión | Tipo / Fuente | Regla de Negocio | Comportamiento en Pantalla Intermedia |
| :--- | :--- | :--- | :--- |
| **`idUsuario`** | Identificador Único | `RN-GLO-001` | Obligatorio. Si es nulo, expulsa al usuario retornando al Login. |
| **`eeccSession`** | ID Empresa Colaboradora | `RN-GLO-005` | Si el usuario pertenece a una EECC, restringe la visualización solo a sus obras. |
| **`perfilSession`** | Rol RBAC | `RN-GLO-001` | Determina qué tarjetas de entorno se muestran habilitadas en la vista intermedia. |
| **`jefaturaSession`** | Jefatura Territorial | `RN-FIJ-033` | Filtra el catálogo de centrales y proyectos según la jurisdicción asignada. |
| **`permisoHublean`** | Bandera Permiso | `RN-FIJ-021` | Si `val = 1`, permite ingresar al panel HubLean (`welcome_hublean`). |
| **`permisoObras`** | Bandera Permiso | `RN-FIJ-001` | Si `val = 1`, permite ingresar al panel de obras (`getPanel`). |

---

## 5. Diagrama de Secuencia E2E de Despacho (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario Autenticado
    participant Router as Angular Router (Guard)
    participant IAM as Servicio IAM (Security)
    participant PanelInt as Componente Selector Panel
    participant TargetPanel as Dashboard Seleccionado

    U->>Router: Navega post-login (/welcome)
    Router->>IAM: GET /security/v1/me/session (Bearer JWT + UNICA-*)
    IAM-->>Router: Retorna GesosisUserSession (roles, tenant, authorizedModules)
    Router->>PanelInt: Cargar WelcomeComponent (/welcome)
    PanelInt-->>U: Presentar Tarjetas de Módulos Autorizados
    U->>PanelInt: Selecciona Tarjeta de Módulo (ej. /fija)
    PanelInt->>Router: Redirigir a /fija (moduleScopeGuard)
    Router->>TargetPanel: loadFederatedRoutes('fija') en WorkspaceLayoutComponent
    TargetPanel-->>U: Renderizar Microfrontend Autorizado
```

---

## 6. Vinculación con Historias de Usuario

Este flujo de despacho de paneles gobierna la experiencia post-login del sistema (`ng-gesosis-shell` + `ms-genesis-security`):
* 📄 **`HU-USR-007`**: Perfil de Sesión Post-Login (`GET /security/v1/me/session`) y Despacho de División Operativa (`/welcome`).
* 📄 **`HU-USR-008`**: Menú Dinámico por Rol, Carga de Microfrontends (`loadRemoteModule`) y Pantalla Controlada `/sin-permisos`.
* 📄 **`HU-FIJ-001`**: Mantenimiento de Subproyectos y Configuración de Acceso HubLean Suite.
