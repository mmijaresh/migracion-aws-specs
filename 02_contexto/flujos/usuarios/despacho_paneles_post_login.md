# Flujo Oficial de Despacho de Paneles Post-Login y Selección de Entorno Operativo

> **Identificador del Flujo:** `FLUJO-USR-PANEL-INTERMEDIO`  
> **Dominio de Negocio:** `usuarios` / `fija` (Shared Kernel Transversal)  
> **Arquitectura Target:** Angular 18+ (Router Guard & Componentes Standalone), Spring Boot 3 Security / IAM Service  
> **Rutas Legacy Mapeadas:**  
> - `/division` $\rightarrow$ `C_panelIntermedio.php` / `v_panelIntermedio.php`  
> - `/getPanel` $\rightarrow$ `C_panel.php` / `v_panel.php`  
> - `/welcome_hublean` $\rightarrow$ `C_panelHublean.php` / `v_panelHublean.php`  
> **Estado:** APROBADO  

---

## 1. Descripción General del Flujo

Tras completar la autenticación primaria de credenciales (Username y Password), la solución de gestión de obras canaliza al usuario hacia el **Selector Intermedio de Entornos Operativos** (`/division`). 

Este componente intermedio evalúa el perfil, la Empresa Colaboradora (EECC), las Jefaturas territoriales asignadas y los scopes de permisos JWT del usuario para bifurcar la navegación hacia dos consolas operativas principales:
1. **Entorno HubLean Suite (`welcome_hublean`):** Consola moderna para Mantenimiento de Subproyectos Fija, Campañas Móviles (+Despliegue), PangeaCo y Tableros de Control.
2. **Entorno Gestión de Obras / Proyectos (`getPanel`):** Consola operativa consolidada para el Registro y Consulta de Itemplans, Sisego, OIM, Planta Interna, Planta Externa, Emergencias y Obras Públicas.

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

| Ruta Legacy PHP | Controlador Legacy | Vista Legacy | Componente Angular 18+ Target | Propósito Operativo |
| :--- | :--- | :--- | :--- | :--- |
| **`/division`** | `C_panelIntermedio.php` | `v_panelIntermedio.php` | `<app-panel-selector-page>` | Pantalla intermedia de selección de entorno post-login. |
| **`/welcome_hublean`** | `C_panelHublean.php` | `v_panelHublean.php` | `<app-hublean-suite-dashboard>` | Dashboard moderno para configuración de subproyectos y despliegue. |
| **`/getPanel`** | `C_panel.php` | `v_panel.php` | `<app-obras-legacy-dashboard>` | Dashboard consolidado para gestión operativa de obras e Itemplans. |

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

    U->>Router: Navega post-login (/division)
    Router->>IAM: Validar Token JWT y Scopes de Sesión
    IAM-->>Router: Retorna Scopes (roles, eecc, jefaturas)
    Router->>PanelInt: Cargar Selector Intermedio con Permisos
    PanelInt-->>U: Presentar Tarjetas: HubLean Suite vs. Gestión de Obras
    U->>PanelInt: Selecciona Tarjeta "HubLean Suite" (/welcome_hublean)
    PanelInt->>Router: Redirigir a Route Target (/welcome_hublean)
    Router->>TargetPanel: Cargar Módulos Autorizados de HubLean Suite
    TargetPanel-->>U: Renderizar Dashboard con Módulos Disponibles
```

---

## 6. Vinculación con Historias de Usuario

Este flujo de despacho de paneles gobierna la experiencia post-login del sistema:
* 📄 **`HU-USR-001`**: Autenticación de Usuarios, Emisión de Tokens JWT y Selección de Contexto Operativo.
* 📄 **`HU-FIJ-001`**: Mantenimiento de Subproyectos y Configuración de Acceso HubLean Suite.
