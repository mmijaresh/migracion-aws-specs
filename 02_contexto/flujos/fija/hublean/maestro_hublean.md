---
flow_id: "FL-FIJ-HUB-001"
name: "Flujo Maestro HubLean (Consolidado de Submódulos Fija)"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.2.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-001"
    - "HU-FIJ-081"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getBienvenidoHublean"
  permission_db_id: 100
  controller: "controllers/cf_hublean/C_hublean_maestro.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
  - "RN-GLO-004"
  - "RN-GLO-006"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
---

# Flujo Maestro HubLean (`FL-FIJ-HUB-001`)

> **Identificador del Flujo:** `FL-FIJ-HUB-001`  
> **Categoría / Sección:** `HubLean Landing & Orquestador Sub-Rutas`  
> **Dominio de Negocio:** `fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Ruta Legacy de Acceso:** `getBienvenidoHublean` (Permiso DB: 100 - Acceso HubLean Suite)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
El Módulo Maestro HubLean actúa como el núcleo centralizador de orquestación, administración y monitoreo de la suite de gestión de Red Fija. Centraliza el acceso dinámico controlado por RBAC a 25 subflujos operativos que abarcan la administración de usuarios, control de tramas, dashboards analíticos de obras y vales de reserva, firmas digitales Capex/Opex, ejecución presupuestal, tableros de incidentes (Incident Board / SP Board) y parametrización de preciarios, rangos UIP y motivos de quiebre.

### 1.2 Matriz RACI Consolidada del Módulo HubLean

| Actividad Operativa / Fase | Gestor de Obra | Validador Pqt | Gestor GETEC | Auditor Finanzas | Administrador Sistema | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **1. Autenticación y Navegación Menú Suite** | **A / R** | **A / R** | **A / R** | **A / R** | **A / R** | **S** |
| **2. Control de Tramas e Incident Board** | **A / R** | I | C | I | C | **R** |
| **3. Firma Digital Capex / Opex y Aprobaciones** | I | **A / R** | **A / R** | C | I | **R** |
| **4. Monitoreo Presupuestal y Vales de Reserva** | C | I | **A / R** | **A / R** | I | **R** |
| **5. Administracion de Usuarios, Perfiles y Permisos** | I | I | I | I | **A / R** | **R** |
| **6. Mantenimiento de Preciarios, Rangos UIP y Quiebres** | C | **A / R** | **A / R** | I | C | **R** |

---

## 2. Diagramas del Proceso (Mermaid)

### 2.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    Start(["Inicio: Usuario accede a HubLean Suite"]) --> AuthCheck{"¿Sesión activa y Permiso DB 100?"}
    AuthCheck -- "NO" --> RedirLogin["Redireccionar a Login<br>(MSG-FIJ-003)"]
    AuthCheck -- "SÍ" --> RenderMenu["Cargar Panel Principal HubLean<br>(C_hublean_maestro / getBienvenidoHublean)"]
    
    RenderMenu --> UserSelect{"Selección de Submódulo por Usuario"}
    
    UserSelect -- "Administración Usuarios" --> AdmUserCheck{"¿Permiso DB 431?"}
    AdmUserCheck -- "NO" --> LockAdm["Bloquear Acceso (MSG-FIJ-001)"]
    AdmUserCheck -- "SÍ" --> SubAdm["Navegar a Administración Usuarios<br>(getAdmUsuario / 5 Subflujos)"]

    UserSelect -- "Control de Tramas" --> TramasCheck{"¿Permiso DB 252?"}
    TramasCheck -- "NO" --> LockTramas["Bloquear Acceso (MSG-FIJ-001)"]
    TramasCheck -- "SÍ" --> SubTramas["Navegar a Control de Tramas<br>(getControlTramas)"]

    UserSelect -- "Dashboards Analíticos" --> DashCheck{"¿Permiso DB 396/397/399/410?"}
    DashCheck -- "NO" --> LockDash["Bloquear Acceso (MSG-FIJ-001)"]
    DashCheck -- "SÍ" --> SubDash["Navegar a Dashboard Situación/VR/OC/Firmas"]

    UserSelect -- "Firma Digital Capex/Opex" --> FirmaCheck{"¿Permiso DB 398/400?"}
    FirmaCheck -- "NO" --> LockFirma["Bloquear Acceso (MSG-FIJ-001)"]
    FirmaCheck -- "SÍ" --> SubFirma["Navegar a Firma Digital Capex / Opex"]

    UserSelect -- "Ejecución Presupuestal / Templates" --> PresupCheck{"¿Permiso DB 393/394?"}
    PresupCheck -- "NO" --> LockPresup["Bloquear Acceso (MSG-FIJ-001)"]
    PresupCheck -- "SÍ" --> SubPresup["Navegar a Ejecución Presupuestal / Templates"]

    UserSelect -- "Mantenimientos & Catalogos" --> MantCheck{"¿Permiso DB 427/436/437/439/441-443?"}
    MantCheck -- "NO" --> LockMant["Bloquear Acceso (MSG-FIJ-001)"]
    MantCheck -- "SÍ" --> SubMant["Navegar a Mantenimiento Subproyectos / UIP / Preciarios / Quiebres"]

    SubAdm --> EndNav(["Navegación Concluida dentro de Subflujo"])
    SubTramas --> EndNav
    SubDash --> EndNav
    SubFirma --> EndNav
    SubPresup --> EndNav
    SubMant --> EndNav
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario de Negocio
    participant UI as Interfaz Web HubLean (Angular 18+)
    participant GW as API Gateway / RBAC Guard
    participant BE as Backend Genesis (Spring Boot 3)
    participant DB as Base de Datos (PostgreSQL / Aurora)

    U->>UI: Accede a ruta /hublean (getBienvenidoHublean)
    UI->>GW: Validar Token JWT + Scope Permiso DB 100
    alt Permiso Denegado / Sesión Inválida
        GW-->>UI: 401 Unauthorized / 403 Forbidden
        UI-->>U: Muestra Alerta de Bloqueo (MSG-FIJ-001 / MSG-FIJ-003)
    else Permiso Válido
        GW->>BE: GET /api/v1/hublean/menu-config
        BE->>DB: Consultar matriz_permisos y módulos habilitados por usuario
        DB-->>BE: Retorna lista de submódulos y badges operativas
        BE-->>UI: 200 OK (JSON con opciones de menú y submódulos)
        UI-->>U: Renderiza Panel Principal HubLean con accesos autorizados
    end
```

---

## 3. Catálogo de Submódulos HubLean y Componentes UI

### 3.1 Catálogo Maestro de Submódulos HubLean

Esta tabla consolida los 26 flujos y subflujos que componen el HubLean, detallando su identificador oficial, documento de flujo, ruta legacy de acceso y Permiso DB ID asignado para el control RBAC.

| Categoría | ID de Flujo | Nombre del Flujo | Documento de Flujo | Ruta de Acceso Legacy | Permiso DB ID |
|:---|:---|:---|:---|:---|:---:|
| **Administración Usuarios** | `FLUJO-HUB-010` | Flujo Maestro: Administración de Usuarios | [`administracion_usuarios.md`](administracion_usuarios.md) | `getAdmUsuario` | 431 |
| **Administración Usuarios** | `SUBFLUJO-HUB-010-01` | Sub-Flujo 01: Gestión de Usuarios Fija | [`subflujo_01_gestion_usuarios_fija.md`](administracion_usuarios/subflujo_01_gestion_usuarios_fija.md) | `getAdmUsuario#v-pills-home` | 431 |
| **Administración Usuarios** | `SUBFLUJO-HUB-010-02` | Sub-Flujo 02: Parametrización de Perfiles | [`subflujo_02_gestion_perfiles.md`](administracion_usuarios/subflujo_02_gestion_perfiles.md) | `getAdmUsuario#v-pills-profile` | 431 |
| **Administración Usuarios** | `SUBFLUJO-HUB-010-03` | Sub-Flujo 03: Historial y Audit LOG | [`subflujo_03_log_movimientos.md`](administracion_usuarios/subflujo_03_log_movimientos.md) | `getAdmUsuario#tabLog` | 431 |
| **Administración Usuarios** | `SUBFLUJO-HUB-010-04` | Sub-Flujo 04: Consulta Dinámica Perfiles | [`subflujo_04_consulta_perfiles_permisos.md`](administracion_usuarios/subflujo_04_consulta_perfiles_permisos.md) | `getAdmUsuario#tabPerfiles` | 431 |
| **Administración Usuarios** | `SUBFLUJO-HUB-010-05` | Sub-Flujo 05: Auditoría y Reporte Firmas | [`subflujo_05_reporte_firmas.md`](administracion_usuarios/subflujo_05_reporte_firmas.md) | `getAdmUsuario#tabReporteFirma` | 431 |
| **Control de Tramas** | `FLUJO-HUB-001` | Control De Tramas | [`control_tramas.md`](control_tramas.md) | `getControlTramas` | 252 |
| **Dashboards** | `FLUJO-HUB-002` | Dashboard Control de Obras (Situación) | [`dashboard_situacion.md`](dashboard_situacion.md) | `getDashBoardSituacion` | 410 |
| **Dashboards** | `FLUJO-HUB-003` | Dashboard Firmas Digitales | [`dashboard_firmas_digitales.md`](dashboard_firmas_digitales.md) | `getDashFirmasDigitales` | 399 |
| **Dashboards** | `FLUJO-HUB-004` | Dashboard Gestión OC | [`dashboard_gestion_oc.md`](dashboard_gestion_oc.md) | `getDashboardVarios` | 396 |
| **Dashboards** | `FLUJO-HUB-005` | Dashboard Gestión VR (Vale Reserva) | [`dashboard_gestion_vr.md`](dashboard_gestion_vr.md) | `getDashboardValeReserva` | 397 |
| **Ejecución Presupuestal** | `FLUJO-HUB-006` | Ejecución Presupuestal | [`ejecucion_presupuestal.md`](ejecucion_presupuestal.md) | `dashboard_presupuestal` | 393 |
| **Firma Digital** | `FLUJO-HUB-007` | Firma Digital Capex | [`firma_digital_capex.md`](firma_digital_capex.md) | `getBandejaPdtActa` | 414 |
| **Firma Digital** | `FLUJO-HUB-008` | Firma Digital Opex | [`firma_digital_opex.md`](firma_digital_opex.md) | `getBandejaPdtActaOpex` | 415 |
| **Importación** | `FLUJO-HUB-009` | Importación De Templates | [`importacion_templates.md`](importacion_templates.md) | `registrar_presupuestal` | 394 |
| **Incidentes** | `FL-FIJ-RT-SUPPORT` | Incident Board (Mesa de Ayuda) | [`incident_board.md`](incident_board.md) | `support_channel` | 220 |
| **Mantenimiento** | `FLUJO-HUB-011` | Mantenimiento Rangos UIP Paquetizado | [`mantenimiento_rangos_uip.md`](mantenimiento_rangos_uip.md) | `RangoUip/main` | 443 |
| **Mantenimiento** | `FLUJO-HUB-012` | Mantenimiento Rango UIP Partidas | [`mantenimiento_rango_uip_partidas.md`](mantenimiento_rango_uip_partidas.md) | `PartidaXRangoUip/main` | 442 |
| **Mantenimiento** | `FLUJO-HUB-013` | Mantenimiento Relación Partida Pqt | [`mantenimiento_relacion_partida_pqt.md`](mantenimiento_relacion_partida_pqt.md) | `RelacionXPartidaPqt/main` | 441 |
| **Mantenimiento** | `FLUJO-HUB-014` | Mantenimiento Tipo Preciario | [`mantenimiento_tipo_preciario.md`](mantenimiento_tipo_preciario.md) | `PqtPartidasPaquetizadasXEstacion/main` | 439 |
| **Mantenimiento** | `FLUJO-HUB-015` | Motivos Quiebre - No Robot | [`motivos_quiebre_no_robot.md`](motivos_quiebre_no_robot.md) | `Quiebres/CatalogNoBot` | 437 |
| **Mantenimiento** | `FLUJO-HUB-016` | Motivos Quiebre - Robot | [`motivos_quiebre_robot.md`](motivos_quiebre_robot.md) | `Quiebres/Catalog` | 436 |
| **Mantenimiento** | `FLUJO-HUB-017` | Mantenimiento Subproyectos | [`mantenimiento_subproyecto.md`](mantenimiento_subproyecto.md) | `getMantSubProyecto` | 427 |
| **Mantenimiento** | `FLUJO-HUB-018` | Mantenimiento Porcentaje OC | [`porcentaje_oc.md`](porcentaje_oc.md) | `Porcentaje/main` | 438 |
| **Navegación / Menú** | `FLUJO-FIJ-PANEL` | Panel Administrativo HubLean Suite | [`panel_administrativo_hublean.md`](panel_administrativo_hublean.md) | `getBienvenidoHublean` | 100 |
| **Support** | `FL-FIJ-RT-SPBOARD` | SP Board (Mesa de Control SP) | [`sp_board.md`](sp_board.md) | `getTeamBoard` | 392 |

### 3.2 Componentes de Interfaz y Selectores HTML/JS

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#navHublean` | Navbar / Menú Dinámico | Matriz RBAC de Permisos DB | Renderiza únicamente los submódulos autorizados para el usuario |
| `.card-hublean` | Dashboard Card | Endpoints de Métricas en Tiempo Real | Muestra contadores de obras, expedientes pendientes y alertas de quiebre |
| `#mdlSelectProyecto` | Modal Select2 | Catálogo `mantenimientoSubproyecto` | Permite filtrar consolas por Proyecto y Subproyecto activo |
| `#cmbPerfilUsuario` | Dropdown Filtro | Tabla `perfil` / RBAC | Filtra la matriz de permisos y usuarios asignados |
| `#txtRangoFecha` | Datepicker Range | Rango de Fechas Operativo | Restringe búsquedas históricas y exportación de reportes |

---

## 4. Matriz de Excepciones y Respuestas de Control

Esta matriz consolida las respuestas de control y códigos unívocos catalogados en la suite HubLean.

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado o sin Permiso DB asignado | `MSG-FIJ-001` | `hasPermiso == 0 / 403 Forbidden` | Control de Accesos / Seguridad | Redirección forzada a pantalla de autenticación o bloqueo de menú | "No cuenta con los permisos necesarios para acceder a este submódulo." |
| Parámetros o filtros de formulario requeridos ausentes | `MSG-FIJ-002` | `Validation JS / 400 Bad Request` | Operaciones / Certificación | Bloqueo preventivo en interfaz y resaltado de campos obligatorios | "Debe seleccionar los criterios de búsqueda requeridos." |
| Expiración o invalidez de la sesión activa del usuario | `MSG-FIJ-003` | `Session Expired / 401 Unauthorized` | Autenticación / Seguridad | Interrupción transaccional y redirección al portal de Login | "Se cerró la sesión, vuelva a cargar la página." |
| Inconsistencia en rangos UIP, preciarios o tramas de carga | `MSG-FIJ-004` | `Validation Logic Error` | Operaciones Fija | Rechazo de importación y reporte de líneas con error | "Se detectaron inconsistencias en la estructura del archivo importado." |
| Fallo de integración con servicios externos (SAP / SISEGO) | `MSG-GLO-003` | `Integration Gateway Timeout` | Integración SAP / BSS | Reintento programado y registro en Log de Auditoría | "No se pudo establecer comunicación con el sistema externo SAP. Reintente en unos minutos." |
| Error de sintaxis o formato en datos recibidos | `MSG-ERR-001` | `Frontend Validation Error` | Validaciones Frontend | Bloqueo del botón de envío y notificación en modal | "Por favor verifique que los campos ingresados tengan el formato correcto." |
| Excepción no controlada en el servidor backend | `MSG-ERR-500` | `500 Internal Server Error` | Equipo DevSecOps / SRE | Registro de traza de error en Log Centralizado y modal preventivo | "Ocurrió un error inesperado al procesar la solicitud. Contacte al administrador del sistema." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001 - Control RBAC y Autenticación Unificada`:** El acceso a la suite HubLean y a cada uno de sus 25 subflujos está estrictamente restringido por perfiles y permisos individuales (`permission_db_id`) evaluados en tiempo de ejecución.
* **`RN-GLO-002 - Auditoría Trazable y Log de Transacciones`:** Toda acción de inserción, actualización, eliminación o firma digital ejecutada en HubLean registra obligatoriamente usuario, fecha, hora, IP y valor anterior/nuevo en el Log de Movimientos (`subflujo_03_log_movimientos.md`).
* **`RN-GLO-003 - Trazabilidad e Integración Downstream con SAP`:** Las aprobaciones presupuestales y firmas digitales Capex/Opex deben transmitir tramas estandarizadas hacia SAP para la reserva y liberación de Fondos y Órdenes de Compra.
* **`RN-GLO-004 - Inmutabilidad de Expedientes Certificados`:** Ningún expediente, acta o vale de reserva que haya alcanzado el estado de Firma Aprobada puede ser editado o anulado sin un flujo formal de contrasigno o quiebre.
* **`RN-GLO-006 - Validación Estricta de Formatos de Importación`:** Los archivos de importación de templates (`importacion_templates.md`) deben cumplir rigurosamente la estructura de columnas y rangos vigentes; cualquier desviación provoca el rechazo atómico de la carga.
* **`RN-FIJ-001 - Control de Tolerancia de Porcentaje OC`:** La variación de montos en partidas de Mano de Obra no puede exceder el porcentaje de tolerancia registrado en `porcentaje_oc.md`.
* **`RN-FIJ-002 - Firma Digital Doble para Expedientes Capex/Opex`:** Las actas Capex y Opex requieren firma digital secuencial obligatoria de los aprobadores designados antes de habilitar la emisión de PO.
* **`RN-FIJ-003 - Asignación de Motivos de Quiebre Robot vs No-Robot`:** La detención o quiebre de una obra debe ser categorizada explícitamente según los catálogos vigentes (`motivos_quiebre_robot.md` o `motivos_quiebre_no_robot.md`) para determinar el ruteo automático de atención.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Orquestación Centralizada y Enrutamiento Dinámico RBAC
* **Propósito Operativo:** Permitir la navegación fluida y segura entre los 25 subflujos de HubLean según el perfil del usuario.
* **Criterios de Entrada (Filtros / Datos):** Token de sesión del usuario, `permission_db_id` activo e identificadores de módulo.
* **Lógica de Decisión y Reglas de Negocio:** Validación de coincidencia entre los permisos DB asignados en `perfil_permiso` y la ruta invocada (`RN-GLO-001`).
* **Resultado y Efecto de Negocio:** Habilitación visual de opciones en menú `#navHublean` y despliegue del submódulo seleccionado.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getBienvenidoHublean` en `controllers/cf_hublean/C_hublean_maestro.php`.

#### Capacidad 2: Consolidación de Dashboards Analíticos y Firmas Digitales
* **Propósito Operativo:** Proporcionar tableros de control en tiempo real para el seguimiento de obras, vales de reserva y firma de actas Capex/Opex.
* **Criterios de Entrada (Filtros / Datos):** Selección de Proyecto, Subproyecto, Zonal, Rango de Fechas y Estado de Firma.
* **Lógica de Decisión y Reglas de Negocio:** Aplicación de reglas de firma secuencial (`RN-FIJ-002`) y cálculo dinámico de avance de expedientes.
* **Resultado y Efecto de Negocio:** Visualización de tarjetas de estado, exportación de reportes y ejecución atómica de firmas digitales.
* 📌 *Traza Legacy de Verificación:* Endpoints `/getDashBoardSituacion`, `/getDashFirmasDigitales`, `/getBandejaPdtActa`.

#### Capacidad 3: Administración y Parametrización de Preciarios y Tolerancias
* **Propósito Operativo:** Administrar los catálogos base de partidas, precios por estación, rangos UIP y porcentajes de tolerancia para la certificación de obras.
* **Criterios de Entrada (Filtros / Datos):** Código de Partida, Estación, Subproyecto, Rango UIP e Intervalo de Tolerancia.
* **Lógica de Decisión y Reglas de Negocio:** Validar la consistencia de rangos y no solapamiento de tarifas (`RN-FIJ-001`).
* **Resultado y Efecto de Negocio:** Actualización atómica de preciarios y refresco de reglas de cálculo para downstream.
* 📌 *Traza Legacy de Verificación:* Endpoints `/RangoUip/main`, `/PartidaXRangoUip/main`, `/PqtPartidasPaquetizadasXEstacion/main`.

#### Capacidad 4: Auditoría, Trazabilidad e Historial de Movimientos
* **Propósito Operativo:** Registrar y consultar de forma inalterable el historial de cambios, accesos y asignación de permisos dentro del ecosistema HubLean.
* **Criterios de Entrada (Filtros / Datos):** ID de Usuario, Módulo afectado, Rango de Fechas y Tipo de Acción (Creación / Modificación / Borrado).
* **Lógica de Decisión y Reglas de Negocio:** Registro obligatorio del log de auditoría (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Grilla de consulta de auditoría con trazabilidad completa para entidades fiscalizadoras.
* 📌 *Traza Legacy de Verificación:* Endpoint `/getAdmUsuario#tabLog` en `C_adm_usuario.php`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Las transacciones, firmas digitales y parametrizaciones procesadas en el ecosistema HubLean alimentan directamente la emisión de Órdenes de Compra en SAP, la generación de Vales de Reserva en almacenamiento y el cálculo automatizado de certificaciones financieras para el dominio de Red Fija.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el usuario cuenta con la sesión activa y los permisos RBAC correspondientes, *cuando* selecciona una opción del menú HubLean o ejecuta una acción de firma/parametrización, *entonces* el sistema procesa la transacción correctamente, registra el evento en el log de auditoría y actualiza el estado funcional en pantalla.
* **Escenario de Excepción / Bloqueo:** *Dado que* la sesión ha expirado o el usuario carece del permiso DB requerido para el submódulo, *cuando* intenta ingresar a la ruta o ejecutar la transacción, *entonces* el sistema aplica la regla de bloqueo, detiene la operación y presenta el mensaje descriptivo catalogado (`MSG-FIJ-001` / `MSG-FIJ-003`).
