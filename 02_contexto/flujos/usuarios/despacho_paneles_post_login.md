---
flow_id: "FLUJO-USR-HUUSR007"
title: "Selección de División e Interfaz Intermedia Post-Login"
domain: "usuarios"
bounded_context: "iam_security"
status: "APROBADO"
child_stories:
  - "HU-USR-007"
---

# Flujo Oficial de Autenticación, Selección de División y Despacho de Paneles

> **Identificador del Flujo:** `FLUJO-USR-PANEL-INTERMEDIO`  
> **Dominio de Negocio:** `usuarios` / `fija` (Shared Kernel Transversal)  
> **Arquitectura Target:** Angular 18+ (Router Guard & Componentes Standalone), Spring Boot 3 Security / IAM Service  
> **Rutas Legacy Mapeadas:**  
> - `/login` $\rightarrow$ `http://po.localhost/obra2.0/login` (`C_login.php` / `v_login.php`)  
> - `/division` $\rightarrow$ `https://development.plandeobras.com/obra2.0/division` (`C_panelIntermedio.php` / `v_panelIntermedio.php`)  
> - `/welcome_hublean` $\rightarrow$ `https://development.plandeobras.com/obra2.0/welcome_hublean` (`C_panelHublean.php` / `v_welcome_hublean.php`)  
> - `/getPanel` $\rightarrow$ `https://development.plandeobras.com/obra2.0/getPanel` (`C_panel.php` / `v_panel.php`)  
> **Estado:** APROBADO  

---

## 1. Descripción General del Flujo de Autenticación y Navegación Inicial

El proceso de acceso y selección de entorno operativo consta de tres etapas secuenciales de navegación y autorización de seguridad:

1. **Punto de Entrada / Login (`http://po.localhost/obra2.0/login`):**
   - El usuario ingresa sus credenciales (`usernameSession`, `passw`).
   - Al ser validado exitosamente por el controlador `C_login.php`, la sesión inicializa los identificadores `idPersonaSession`, `idPerfilSession`, `flg_flujo` y redirige a la consola de selección de división.

2. **Selector Intermedio de División (`https://development.plandeobras.com/obra2.0/division`):**
   - El controlador `C_panelIntermedio.php` y su vista `v_panelIntermedio.php` presentan al usuario dos opciones de acceso principal:
     - **Opción A (HubLean Presupuestal / Control):** Enlace hacia `welcome_hublean`.
     - **Opción B (PlanObra 2.0 / Panel de Módulos Operativos):** Enlace hacia `getPanel`.

3. **Consolas de Destino (Post-Selección de División):**
   - **Consola HubLean Presupuestal (`welcome_hublean`):** Expone 5 secciones clave de control financiero y operativo:
     1. *Ejecución Presupuestal* (`dashboard_presupuestal` / `C_dashboard_presupuestal.php`)
     2. *Gestión de OC (Orden de Compra)* (`dashboard_gestion_oc` / `C_hublean_dashboardPresupuestal.php`)
     3. *Vale de Reserva (VR)* (`dashboard_gestion_vr` / `C_getDashboardValeReserva.php`)
     4. *Dashboard Situación / Control de Obras* (`dashboard_situacion` / `C_getDashBoardSituacion.php`)
     5. *Firmas Digitales / PDT* (`dashboard_firmas_digitales` / `C_getDashFirmasDigitales.php`)
   - **Grid de Módulos Operativos y Pestañas del Panel (`getPanel`):** Expone 8 tarjetas de acceso (Tiles) y pestañas superiores de la barra principal:
     - **Módulos Grid (Tiles):** *Despliegue Fija*, *CAP*, *Administrativo*, *Mantenimiento*, *O&M*, *Atención al Cliente*, *Pangeaco*, *+ Despliegues*.
     - **Pestaña Superior Sisegos (`#tab-5`):** Ejecuta la función `cargarReporteSisego()` para cargar la Consola de Reportes Estadísticos Sisego (`repSisegosV?from=1` / `C_reporte_sisego_ejecutados.php`).

---

## 2. Diagrama de Flujo de Navegación y Bifurcación (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación Inicial (http://po.localhost/obra2.0/login)"]
        A["🟢 Inicio: Acceso de Usuario al Sistema"] --> B["Paso 1: Ingesta de Datos de Usuario en Formulario Principal"]
        B --> C{"¿Datos Válidos y Cuenta Activa?"}
        C -- "NO" --> D["Notificar: Acceso no autorizado o usuario inactivo"]
        D --> END1["🔴 Fin: Registro Invalido"]
        C -- "SÍ" --> E["Paso 2: Inicializar Sesión y Redirigir a Selección de División"]
    end

    subgraph S2 ["2. Selector de División Intermedia (https://development.plandeobras.com/obra2.0/division)"]
        E --> F["Cargar Visualizador de Selección de División"]
        F --> G{"¿Qué Acción / Opción Selecciona el Usuario?"}
        G -- "Acción A: HubLean Presupuestal" --> H1["Navegar a Consola Presupuestal"]
        G -- "Acción B: PlanObra 2.0 Operativo" --> H2["Navegar a Consola Operativa"]
    end

    subgraph S3 ["3. Consolas de Módulos Operativos"]
        H1 --> I1["Cargar Portal HubLean Suite (/welcome_hublean)"]
        I1 --> J1["Presentar 5 Secciones: Ejecución Presupuestal, Gestión OC, Vale Reserva, Dashboard Situación, Firmas Digitales"]
        
        H2 --> I2["Cargar Grid de Módulos PlanObra 2.0 (/getPanel)"]
        I2 --> J2["Presentar 8 Módulos Grid: Despliegue Fija, CAP, Administrativo, Mantenimiento, O&M, Atención al Cliente, Pangeaco, + Despliegues"]
        
        J1 & J2 --> K["🔴 Fin: Selección de Módulo Específico"]
    end
```

---

## 3. Matriz de Mapeo de Rutas, Controladores y Secciones

| Consola / Pantalla | Ruta URL | Controlador CodeIgniter | Vista PHP | Secciones / Módulos Expuestos |
| :--- | :--- | :--- | :--- | :--- |
| **Login Principal** | `http://po.localhost/obra2.0/login` | `C_login.php` | `v_login.php` | Formulario de autenticación de credenciales. |
| **Selector División** | `https://development.plandeobras.com/obra2.0/division` | `C_panelIntermedio.php` | `v_panelIntermedio.php` | 2 Opciones: Logo HubLean (`welcome_hublean`) y Logo PlanObra (`getPanel`). |
| **HubLean Suite** | `https://development.plandeobras.com/obra2.0/welcome_hublean` | `C_panelHublean.php` | `v_welcome_hublean.php` | 5 Secciones: Ejecución Presupuestal, Gestión OC, Vale Reserva, Dashboard Situación, Firmas Digitales. |
| **Panel Operativo** | `https://development.plandeobras.com/obra2.0/getPanel` | `C_panel.php` | `v_panel.php` | 8 Módulos Grid: Despliegue Fija, CAP, Administrativo, Mantenimiento, O&M, Atención al Cliente, Pangeaco, + Despliegues. |

---

## 4. Matriz de Evaluación de Permisos y Sesión

| Parámetro de Sesión | Tipo / Fuente | Regla de Negocio | Comportamiento en Selector de División |
| :--- | :--- | :--- | :--- |
| **`usernameSession`** | Identificador Único | `RN-GLO-001` | Obligatorio. Si es nulo, expulsa al usuario al Login. |
| **`idPerfilSession`** | ID Perfil RBAC | `RN-GLO-001` | Evalúa si el usuario tiene acceso habilitado a la tarjeta HubLean (`in_array(73, $flg_perfil)`). |
| **`flg_flujo`** | Tipo de Flujo | `RN-GLO-005` | Filtra las vistas de panel disponibles según la empresa (EECC / TDP). |
| **`passw`** | Credencial Cifrada | `RN-GLO-006` | Verificación de token y vigencia de clave. |

---

## 5. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant Login as Login (/login)
    participant Div as Selector División (/division)
    participant Hub as HubLean Suite (/welcome_hublean)
    participant Pan as Panel Operativo (/getPanel)

    U->>Login: Ingresa credenciales (usuario, clave)
    Login->>Login: Valida credenciales e inicializa sesión
    Login-->>Div: Redirige a /division
    Div-->>U: Presentar 2 opciones: HubLean vs PlanObra
    alt Selecciona Acción A (HubLean)
        U->>Div: Clic en Logo HubLean
        Div-->>Hub: Redirige a /welcome_hublean
        Hub-->>U: Despliega 5 Secciones Presupuestales y Firmas
    else Selecciona Acción B (PlanObra)
        U->>Div: Clic en Logo PlanObra
        Div-->>Pan: Redirige a /getPanel
        Pan-->>U: Despliega Grid de 8 Módulos (Despliegue Fija, CAP, etc.)
    end
```

---

## 6. Vinculación con Historias de Usuario

* 📄 **`HU-USR-001`**: Autenticación de Usuarios, Emisión de Tokens JWT y Selección de Contexto Operativo.
* 📄 **`HU-USR-002`**: Gestión de Perfiles RBAC y Asignación de Módulos en el Selector de División.
* 📄 **`HU-FIJ-001`**: Mantenimiento de Subproyectos (Ubicado en el Módulo Mantenimiento del Grid de `/getPanel` y en Mantenimiento HubLean).
