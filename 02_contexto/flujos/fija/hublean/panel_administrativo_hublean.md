---

flow_id: "FLUJO-FIJ-PANEL-ADMINISTRATIVO-HUBLEAN"

name: "Flujo Oficial del Panel Administrativo y Estructura de Menú HubLean Suite"

domain: "fija"

application: "Plan Obra 2.0 / HubLean"

version: "1.2.0"

status: "IN_REVIEW"

jira_metadata:

  parent_epic: "HL-133"

  child_stories:

    - "HU-USR-002"

    - "HU-FIJ-001"

    - "HU-FIJ-006"

  antecessor_stories: []

  successor_stories: []

legacy_trace:

  route: "getBienvenidoHublean"

  permission_db_id: 100

  controller: "controllers/C_bienvenido_hublean.php"

target_architecture:

  frontend: "Angular 18+ (LTS)"

  backend: "Genesis / Spring Boot 3 (Java 21+)"

applicable_business_rules:

  - "RN-GLO-001"

  - "RN-GLO-002"

  - "RN-FIJ-001"

---



# Flujo Oficial del Panel Administrativo y Estructura de Menú HubLean Suite (`getBienvenidoHublean`)



> **Identificador del Flujo:** `FLUJO-FIJ-PANEL-ADMINISTRATIVO-HUBLEAN`  

> **Propósito:** Gobernar la navegación centralizada, evaluación de la matriz RBAC de accesos y la carga dinámica del menú administrativo de HubLean Suite para Red Fija, Despliegue y Firma Digital.  

> **Ruta Legacy de Acceso:** `getBienvenidoHublean` (Permiso DB: 100 - Panel Administrativo HubLean, Módulo Padre 4: Navegación & Gobernanza)  

> **Dominio:** Red Fija / Shared Governance (`fija`)  



---



## 1. Objetivo y Alcance Funcional



### 1.1 Propósito Operativo

El Panel Administrativo HubLean (`getBienvenidoHublean`) constituye el centro neurálgico de gobernanza, configuración maestra, firmas digitales y control analítico del sistema. Garantiza que cada perfil operativo o gerencial (Analistas, Gestores Integratel, Finanzas/GETEC, Empresas Colaboradoras y Administradores HFC) acceda exclusivamente a las opciones del menú y herramientas autorizadas según sus roles asignados en el modelo de control de acceso (RBAC).



El panel organiza las herramientas del sistema en 4 macro-categorías desplegables:

1. **Dashboard (Consolas Analíticas):** Control de Tramas, Control de Obras, Firmas Digitales, Gestión OC, Gestión VR, Ejecución Presupuestal e Importación de Templates.

2. **Firma Digital (Gobernanza de Aprobaciones):** Circuito de Firma Digital Capex y Firma Digital Opex.

3. **Mantenimiento (Configuración Maestra Shared):** Administración de Usuarios, Rangos UIP Paquetizado, Rango UIP Partidas, Relación por Partida Pqt, Tipo Preciario, Motivos Quiebre (Robot y No Robot), Porcentaje de OC y Configuración de Subproyecto.

4. **Support (Soporte Operativo & Auditoría):** Monitoreo de salud del sistema, tickets e incidentes.



### 1.2 Matriz RACI

| Actividad Operativa / Fase | Administrador HFC / Seguridad | Analista Finanzas / GETEC | Gestor de Obra / EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Autenticación y Verificación de Sesión** | **A / R** | **A / R** | **A / R** | **S** |
| **2. Evaluación de Árbol de Permisos RBAC** | I | I | I | **A / R** |
| **3. Renderizado de Menú Dinámico** | I | I | I | **A / R** |
| **4. Selección de Módulo y Navegación** | **A / R** | **A / R** | **A / R** | **S** |



---



## 2. Diagramas del Proceso (Mermaid)



### 2.1 Diagrama de Navegación Operativa (Flowchart)



```mermaid

flowchart TD

    subgraph sub_usuario ["Actor: Usuario Autorizado (Administrador / Gestor / Finanzas)"]

        A(["🟢 Inicio: Acceso a Consola HubLean"]) --> act_solicitar["📋 Petición de Carga del Panel Central (/getBienvenidoHublean)"]

        act_ingresar["🖥️ Visualización del Layout y Menú Desplegable"] --> act_seleccionar["🖱️ Selección de Macro-Categoría y Submódulo"]

    end



    subgraph sub_hublean ["Actor: HubLean Core (Backend & Orquestación RBAC)"]

        act_solicitar --> val_sesion{"🔐 ¿Sesión de Usuario Activa?<br>(usernameSession != null)"}

        val_sesion -- "No" --> err_auth["🚫 Redirección Inmediata a Login"]

        val_sesion -- "Sí" --> proc_permisos["🔍 Evaluación de Árbol de Permisos (permisosArbolHublean)"]

        proc_permisos --> proc_menu["🏗️ Generación de Menú HTML (getHTMLMenuHublean)"]

        proc_menu --> act_ingresar

        act_seleccionar --> proc_redirect["🔀 Redirección a la Ruta del Módulo Seleccionado"]

    end



    subgraph sub_modulos ["Macro-Categorías Habilitadas en Menú"]

        proc_redirect --> m_dash["📊 1. Dashboard<br>(Tramas, Obras, Firmas, OC, VR, Presupuesto)"]

        proc_redirect --> m_firma["✍️ 2. Firma Digital<br>(Actas Capex & Opex)"]

        proc_redirect --> m_mant["⚙️ 3. Mantenimiento<br>(Usuarios, Rangos UIP, Partidas, Preciario, Quiebres, Porcentaje OC)"]

        proc_redirect --> m_supp["⏱️ 4. Support<br>(Incidentes & Health)"]

        

        m_dash & m_firma & m_mant & m_supp --> F(["🔴 Fin: Carga del Módulo Específico"])

    end

```



### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)



```mermaid

sequenceDiagram

    autonumber

    actor U as Usuario Autenticado

    participant UI as Layout Web (v_bienvenido_hublean)

    participant CTRL as Controlador C_bienvenido_hublean

    participant LIB as Librería Lib_utils

    participant INC as Modelo M_gestion_incidencias

    participant DB as Base de Datos / Sesión RBAC



    U->>UI: 1. Navega a la ruta /getBienvenidoHublean

    UI->>CTRL: 2. Petición HTTP GET index()

    CTRL->>DB: 3. Consulta variables de sesión (usernameSession, idPersonaSession)

    

    alt Sesión Inválida o Expirada

        CTRL-->>UI: Redirección automática a /login

        UI-->>U: Muestra pantalla de Autenticación

    else Sesión Válida

        CTRL->>INC: 4. Consulta módulos por responsable (getModulosOfUsuarioResponsable)

        INC-->>CTRL: 5. Retorna módulos asociados al usuario

        CTRL->>LIB: 6. Invoca getHTMLMenuHublean(permisosArbolHublean, ID_MODULO_CAP)

        LIB->>LIB: 7. Filtra nodos de árbol según matriz de permisos activa

        LIB-->>CTRL: 8. Devuelve HTML formateado del menú de navegación

        CTRL-->>UI: 9. Renderiza vista v_bienvenido_hublean con menú inyectado ($opciones)

        UI-->>U: 10. Muestra Panel Central con opciones de menú disponibles

    end

```



---



## 3. Catálogo de Insumos y Componentes de Interfaz



| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `template/aside` | Menú Lateral Desplegable | Insumo `$opciones` (`getHTMLMenuHublean`) | Muestra dinámicamente las opciones autorizadas organizadas por categorías |
| `template/header` | Barra Superior de Navegación | Sesión `usernameSession` y `descPerfilSession` | Visualización del nombre de usuario, perfil activo y acceso a perfil/logout |
| `panel-home` | Contenedor Principal | Vistas de resumen / tarjetas de módulo | Muestra accesos directos e información del canal de soporte SP Board |
| `js-page-content` | Área Contenedora de Contenido | Plantillas parciales SmartAdmin / Bootstrap 4 | Ajusta dinámicamente el diseño responsivo en navegadores escritorio y móviles |



---



## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| --- | `MSG-FIJ-001` | --- | --- | --- | --- |
|---|---|---|
| Usuario intenta acceder sin sesión activa | `usernameSession == null` | Redirección forzada al controlador de login | Redirección automática a Login (`redirect('login')`) |
| Usuario carece de permisos para un submódulo | Permisos de árbol vacíos (`$opciones == ''`) | El menú omite el nodo restringido sin romper la UI | Ocultamiento preventivo de las opciones de menú no autorizadas |
| Error en consulta de módulos responsables | Excepción SQL / Model | Asignación por defecto de indicador no responsable | Despliegue del menú base sin opciones extendidas de responsable |


## 5. Reglas de Negocio Vinculadas (SSOT)



* **RN-GLO-001 - Autorización por Rol y Permiso RBAC:** Regula que la visibilidad de cada submódulo esté determinada por los permisos asignados en la matriz `permisos_x_perfil`.

* **RN-GLO-002 - Auditoría de Navegación y Sesión:** Exige la presencia de una sesión JWT/PHP activa para permitir el acceso a los controladores centrales de HubLean.

* **RN-FIJ-001 - Segmentación de Módulos de Red Fija:** Garantiza que los accesos a mantenimientos y herramientas de Fija respeten la jerarquía del módulo principal.



---



## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Autenticación de Sesión y Construcción del Menú Administrativo
* **Propósito Operativo:** Permitir la ejecución de la capacidad de autenticación de sesión y construcción del menú administrativo dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Variables de sesión HTTP (`usernameSession`, `idPerfilSession`, `permisosArbolHublean`, `idPersonaSession`).
* **Lógica de Decisión y Reglas de Negocio:** Verificación de no-nulidad de la sesión de usuario y filtrado jerárquico del árbol de menú mediante `Lib_utils::getHTMLMenuHublean`.
* **Resultado y Efecto de Negocio:** Inyección del HTML del menú en la plantilla `$opciones` y renderizado de `v_bienvenido_hublean`.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.

#### Capacidad 2: Verificación de Roles Responsables para Soporte e Incidentes
* **Propósito Operativo:** Permitir la ejecución de la capacidad de verificación de roles responsables para soporte e incidentes dentro del módulo.
* **Criterios de Entrada (Filtros / Datos):** Identificador único de persona (`idPersonaSession`).
* **Lógica de Decisión y Reglas de Negocio:** Consulta en modelo `m_gestion_incidencias->getModulosOfUsuarioResponsable` para determinar si el usuario posee facultades de gestión de tickets.
* **Resultado y Efecto de Negocio:** Activación de indicadores de responsable e inicialización de combos de filtrado de soporte.
* 📌 *Traza Legacy de Verificación:* Endpoint principal del módulo.


### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones y configuraciones procesadas en este módulo alimentan los flujos downstream de certificación, emisión de Órdenes de Compra (SAP) y auditoría gerencial en el ecosistema PlanObra / HubLean.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con los permisos correspondientes, *cuando* ejecuta la capacidad operativa, *entonces* el sistema procesa la transacción correctamente y actualiza la pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión o los datos son inválidos, *cuando* el usuario intenta operar, *entonces* el sistema aplica la regla de bloqueo y presenta el mensaje descriptivo catalogado.
