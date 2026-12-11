---
flow_id: "FL-FIJ-RT-PAQUETIZADO"
name: "Consola de Bienvenida y Navegación de Gestión Integral Paquetizado"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
legacy_trace:
  route: "paquetizado"
  permission_db_id: 197
  controller: "application/controllers/cf_paquetizado/C_paquetizado.php"
participants:
  - "Gestor de Obra [ID: 92]"
  - "Jefe de Obra EECC [ID: 91]"
  - "Validador PQT [ID: 51]"
  - "Administrador [ID: 4]"
  - "HubLean / Plan Obra 2.0 (Sistema Orquestador)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---
# Flujo Oficial de Bienvenido y Navegación Paquetizado (`paquetizado`)

> **Identificador del Flujo:** `FL-FIJ-RT-PAQUETIZADO`  
> **Flujo Orquestador Hermano:** [`consulta_obras_itemplan.md`](./consulta_obras_itemplan.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_paquetizado/C_paquetizado.php` -> `index()`  
> **Permiso DB:** `197` (`Bienvenido`, Menú Padre: `237` - `Gestion Integral`, Módulo: `2` - Red Fija) | **Ruta:** `/paquetizado`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`  
> **Estado:** `IN_REVIEW`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso modela y gobierna la **Consola de Bienvenida y Navegación del Módulo Paquetizado (`paquetizado`)**, correspondiente al subdominio de Gestión Integral de Red Fija. Funciona como la consola de aterrizaje y portal de acceso inicial para los usuarios operativos, validando los permisos RBAC de sesión (`permisosArbol`), construyendo el menú jerárquico de navegación hacia los submódulos de Gestión Integral y evaluando los parámetros de auditoría y depuración operativa (`debug`, `fakeRobot`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra [ID: 92] | Jefe de Obra EECC [ID: 91] | Validador PQT [ID: 51] | HubLean Core (Sistema) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a la Consola de Bienvenida (`/paquetizado`)** | **A / R** | C | I | **S** (Valida Permiso DB 197) |
| **2. Construcción Dinámica del Árbol de Permisos** | I | I | I | **A / R** (Resuelve menú Padre 237) |
| **3. Evaluación de Modo Robot / Depuración (`debug`, `fakeRobot`)** | C | I | I | **S** (Configura parámetros de trazabilidad) |
| **4. Redirección y Navegación a Submódulos Paquetizados** | **A / R** | **A / R** | **A / R** | **S** (Transfiere sesión autenticada) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Entorno y Sesión
1. **Autenticación y Sesión Activa:** El usuario debe poseer una sesión válida en el sistema (`usernameSession`, `idPersonaSession`). En caso de sesión nula o expirada, el sistema redirige inmediatamente a la consola de inicio de sesión (`/login`).
2. **Permiso de Acceso Otorgado:** El perfil del usuario debe contar con el **Permiso DB ID: 197** (`Bienvenido`), asociado al menú Padre `237` (`Gestion Integral`) en el Módulo `2` (Red Fija). Perfiles autorizados: `ADMINISTRADOR` [ID: 4], `EECC` [ID: 5], `GESTOR VIP` [ID: 10], `GESTOR B2B` [ID: 83], `GESTOR EECC PEXT` [ID: 86], `GESTOR EECC PIN` [ID: 88], `JEFE DE OBRA EECC` [ID: 91], `GESTOR DE OBRA` [ID: 92], `JEFE DE OBRA TDP` [ID: 94], `GERENTE DE OBRA` [ID: 95], `GESTOR GETEC` [ID: 97], `GESTOR OO.PP` [ID: 100], `SOPORTE` [ID: 101].
3. **Catálogo de 28 Estaciones Técnicas:** Aunque la consola de bienvenida no manipula directamente partidas de obra, actúa como puerta de enlace a los submódulos de gestión integral que gobiernan el ciclo de vida en el Catálogo Maestro de **28 Estaciones Técnicas** de Red Fija:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido y empalmes) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Carga de Consola de Bienvenida y Despliegue de Menú de Navegación
1. **Paso 1 (Petición de Entrada):** El usuario operativo navega a la URL `/paquetizado` en su navegador web.
2. **Paso 2 (Validación de Sesión):** El orquestador backend verifica la existencia de sesión activa (`usernameSession`). Si no existe, ejecuta redirección a `/login`.
3. **Paso 3 (Extracción de Contexto y Permisos):** Se extraen las variables de sesión del usuario (`idPersonaSession`, `descPerfilSession`, `zonasSession`, `permisosArbol`).
4. **Paso 4 (Generación de Opciones de Menú):** La librería de utilidades construye la estructura de navegación HTML evaluando los permisos del árbol bajo el Padre `237` (`Gestion Integral`).
5. **Paso 5 (Evaluación de Modo Robot y Diagnóstico):** El controlador evalúa los parámetros de entrada `debug` y `fakeRobot`, así como la pertenencia del usuario a la lista de identidades de automatización, determinando las banderas de propagación de prueba.
6. **Paso 6 (Renderizado de Vista):** Se envía el conjunto de datos a la vista frontend `vf_paquetizado/v_paquetizado.php`, presentando la barra institucional, el menú lateral de accesos permitidos y la tarjeta de bienvenida.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)
```mermaid
flowchart TD
    subgraph INICIO["🟢 Acceso a Consola de Bienvenida"]
        node_start["Acceso a la ruta /paquetizado"] --> gw_auth{"¿Sesión Activa y Válida?"}
        gw_auth -- "No" --> act_redir_login["Redireccionar a Pantalla de Autenticación (/login)"]
        gw_auth -- "Sí" --> act_extract_session["Recuperar Contexto de Usuario y Perfil"]
    end

    subgraph PROCESO["⚙️ Evaluación de Permisos y Opciones"]
        act_extract_session --> act_gen_menu["Construir Opciones de Navegación desde Árbol de Permisos"]
        act_gen_menu --> gw_robot{"¿Modo Robot o Diagnóstico Activo?"}
        gw_robot -- "Sí" --> act_set_flags["Configurar Banderas de Diagnóstico y Parámetros URL"]
        gw_robot -- "No" --> act_default_mode["Establecer Modo Operativo Estándar"]
        act_set_flags --> act_render_view["Cargar Consola de Bienvenida Paquetizado (v_paquetizado.php)"]
        act_default_mode --> act_render_view
    end

    subgraph FIN["🔴 Cierre Operativo"]
        act_render_view --> node_end["Consola de Bienvenida y Menú Desplegados"]
    end
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Usuario Operativo [ID: 92 / ID: 91 / ID: 51]
    participant UI as Consola de Navegación (v_paquetizado)
    participant Orquestador as Controlador Backend (C_paquetizado)
    participant Repositorio as Modelo de Auditoría (m_utils)

    Usuario->>UI: Ingresa a la ruta /paquetizado
    UI->>Orquestador: Solicita carga inicial de módulo
    Orquestador->>Orquestador: Valida sesión activa y evalúa permisosArbol
    Orquestador->>Repositorio: Consulta fecha de última actualización (getMaxFechaFileDetallePlan)
    Repositorio-->>Orquestador: Retorna marca de tiempo de auditoría
    Orquestador->>Orquestador: Evalúa parámetros de diagnóstico (debug, fakeRobot)
    Orquestador-->>UI: Renderiza vista de bienvenida con menú de navegación
    UI-->>Usuario: Muestra consola institucional y opciones autorizadas
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#headerMovistar` | Barra Institucional Superior | Identidad corporativa | Despliega logotipo oficial y datos de sesión de usuario |
| `#lblTituloModulo` | Encabezado de Navegación | Título "PAQUETIZADO" | Informa al usuario sobre el módulo funcional activo |
| `#cardBienvenida` | Contenedor de Bienvenida | Texto institucional "Bienvenido" | Área principal de recepción operativa sin captura de datos |
| `#menuOpciones` | Menú Dinámico de Navegación | Árbol de Permisos (Padre 237) | Presenta enlaces a submódulos de Gestión Integral según perfil RBAC |
| `#footerCopyright` | Pie de Página Institucional | Créditos y versión | Despliega información de copyright institucional |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión de usuario no detectada o expirada | `MSG-FIJ-001` | `ERR_SESSION_EXPIRED` | Seguridad y Accesos TI | Redirección obligatoria a login | "Su sesión ha expirado. Inicie sesión nuevamente." |
| Perfil sin permiso asignado para módulo paquetizado | `MSG-FIJ-002` | `ERR_UNAUTHORIZED_MODULE` | Seguridad y Accesos TI | Inhabilitación de opciones en menú lateral | "No cuenta con permisos para acceder al módulo paquetizado." |
| Falla de conectividad con repositorio de auditoría | `MSG-FIJ-003` | `WARN_AUDIT_LOG_UNAVAILABLE` | Soporte Operaciones Red Fija | Registro en log y renderizado en modo contingencia | "No se pudo recuperar la fecha de última sincronización." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 (Auditoría Transaccional Obligatoria):** Todo acceso a la consola operativa y sus parámetros de depuración quedan sujetos a las políticas de trazabilidad del sistema.
* **RN-GLO-002 (Control de Sesión y Autenticación Activa):** El acceso a la consola requiere autenticación válida en sesión con perfil operativo autorizado y Permiso DB `197`.
* **RN-FIJ-001 (Validación de Ítem Plan y Estado Operativo):** Gobierna el marco de navegación hacia los submódulos de Gestión Integral de Red Fija.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo
#### Capacidad 1: Consola de Bienvenida y Portal de Acceso Paquetizado (`HU-FIJ-001`)
* **Propósito Operativo:** Brindar el punto de recepción y enrutamiento inicial para los usuarios autorizados de Gestión Integral de Red Fija, validando permisos y desplegando el menú de navegación correspondiente.
* **Criterios de Entrada:** Credenciales de usuario autenticadas en sesión y perfil con Permiso DB ID `197`.
* **Lógica de Decisión y Reglas de Negocio:** Evalúa `usernameSession` en sesión activa; extrae `permisosArbol` para el Padre `237` (`Gestion Integral`); analiza parámetros GET `debug` y `fakeRobot` para determinar el modo de operación; e inyecta la estructura HTML generada hacia la vista.
* **Resultado y Efecto de Negocio:** Presentación de la pantalla de bienvenida con la cabecera institucional y el árbol de navegación autorizado hacia los submódulos de Gestión Integral.
* 📌 *Traza Legacy de Verificación:* Invocación del controlador `C_paquetizado.php` -> `index()`, modelo `m_utils.php` -> `getMaxFechaFileDetallePlan()`, librería `lib_utils.php` -> `getHTMLPermisos()` y renderizado de la vista `v_paquetizado.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La consola de bienvenida constituye la puerta de entrada a los procesos de Consulta de Obras ([`consulta_obras_itemplan.md`](./consulta_obras_itemplan.md)), Gestión de Obras ([`pqt_gestionar_obra.md`](./pqt_gestionar_obra.md)), Bandeja SIOM ([`gestion_integral-bandeja_siom.md`](./gestion_integral-bandeja_siom.md)), Cambio PO Diseño y Registro de Itemplan de Red Fija.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* un usuario con sesión activa y perfil autorizado (ej. Gestor de Obra [ID: 92]) accede a la ruta `/paquetizado`, *cuando* el sistema procesa la solicitud, *entonces* valida el Permiso DB `197`, renderiza la vista de bienvenida con la cabecera corporativa y despliega las opciones de navegación correspondientes a Gestión Integral.
* **Escenario de Excepción (Sin Sesión):** *Dado que* un usuario no autenticado o con sesión expirada intenta ingresar a `/paquetizado`, *cuando* el sistema evalúa la sesión, *entonces* intercepta la petición y redirige al usuario a la pantalla de inicio de sesión (`/login`).
