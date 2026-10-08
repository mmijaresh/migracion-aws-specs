---
title: "Flujo Oficial del Panel Administrativo y Estructura de Menú HubLean Suite"
domain: "fija"
subdomain: "fija/hublean"
route: "getBienvenidoHublean"
controller: "controllers/C_bienvenido_hublean.php"
view: "views/v_bienvenido_hublean.php"
model: "models/mf_utils/m_utils.php"
rbac_permission: "ID_PERMISO_PADRE_MANTENIMIENTO"
parent_flow: "02_contexto/flujos/fija/maestro_planobra_fija_despliegue.md"
child_flows:
  - "02_contexto/flujos/fija/hublean/sp_board.md"
  - "02_contexto/flujos/fija/hublean/porcentaje_oc.md"
  - "02_contexto/flujos/fija/hublean/motivos_quiebre_robot.md"
  - "02_contexto/flujos/fija/hublean/partidas_paquetizadas.md"
child_stories:
  - "04_borradores/HU-USR-008/HU-USR-008-input.md"
updated_at: "2026-10-07"

permission_db_id: 100
fg_modulo: 4
flow_id: "FLUJO-FIJ-PANEL-ADMINISTRATIVO-HUBLEAN"
version: "1.0.0"
status: "IN_REVIEW"
---

# Flujo Oficial del Panel Administrativo y Estructura de Menú HubLean Suite (`/getBienvenidoHublean`)

> **Identificador del Flujo:** `FLUJO-FIJ-PANEL-ADMINISTRATIVO-HUBLEAN`  
> **Dominio de Negocio:** `fija` (Red Fija / HubLean Suite Mantenimiento & Gobernanza)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/C_bienvenido_hublean.php`  
> **Vista PHP Real:** `views/v_bienvenido_hublean.php`  
> **Modelo SQL Real:** `models/mf_utils/m_utils.php`  
> **Ruta HTTP Acceso:** `getBienvenidoHublean`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`

---

## 1. Descripción General del Panel Administrativo

El **Panel Administrativo HubLean** (`/getBienvenidoHublean`) es el centro neurálgico de gobernanza, configuración maestra, firmas digitales y control analítico del sistema.

Permite a los Administradores HFC, Gestores Integratel, Personal de Finanzas/GETEC y Empresas Colaboradoras acceder a 4 macro-categorías desplegables de menú (gobernadas dinámicamente por la librería de utilitarios de permisos `Lib_utils.php`):
1. **Dashboard (Consolas Analíticas):** Control de Tramas, Control de Obras, Firmas Digitales, Gestión OC, Gestión VR, Ejecución Presupuestal e Importación de Templates.
2. **Firma Digital (Gobernanza de Aprobaciones):** Circuito de Firma Digital Capex y Firma Digital Opex.
3. **Mantenimiento (Configuración Maestra Shared):** Administración de Usuarios, Rangos UIP Paquetizado, Rango UIP Partidas, Relación por Partida Pqt, Tipo Preciario, Motivos Quiebre (Robot y No Robot), Porcentaje de OC y Configuración de Subproyecto.
4. **Support (Soporte Operativo & Auditoría):** Monitoreo de salud del sistema e incidentes.

---

## 2. Diagrama del Menú Administrativo y Navegación (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Evaluación de Permisos (/getBienvenidoHublean)"]
        A(["🟢 Inicio: Selección de Panel Administrativo"]) --> B["Cargar Sesión y Token JWT"]
        B --> C["Invocar Validador de Menú (Lib_utils / RBAC Service)"]
        C --> D["Filtrar Opciones de Menú por Rol y Permiso de Usuario"]
    end

    subgraph S2 ["2. Macro-Categorías del Menú Desplegable"]
        D --> E1["📊 1. Dashboard (Analítica)"]
        D --> E2["✍️ 2. Firma Digital"]
        D --> E3["⚙️ 3. Mantenimiento (Maestros)"]
        D --> E4["⏱️ 4. Support"]
    end

    subgraph S3 ["3. Módulos Específicos Accesibles"]
        E1 --> F1["Control de Tramas | Dashboard Control de Obras | Dashboard Firmas | Gestión OC | Gestión VR | Ejecución Presupuestal | Importación Templates"]
        E2 --> F2["Firma Digital Capex | Firma Digital Opex"]
        E3 --> F3["Administración de Usuarios | Rangos UIP Paquetizado | Rango UIP Partidas | Relación Partida Pqt | Tipo Preciario | Motivos Quiebre (Robot/No Robot) | Porcentaje OC | SubProyecto"]
        E4 --> F4["Muestreo de Tickets | Incidentes | Health System"]
    end

    F1 & F2 & F3 & F4 --> G(["🔴 Fin: Redirección al Módulo Seleccionado"])
```

---

## 3. Matriz Estructurada de Menú, Submódulos y Permisos

| Categoría Menú | Submódulo / Opción | Propósito y Ámbito de Negocio | Rol / Permiso Requerido | Dominio Impactado |
| :--- | :--- | :--- | :--- | :--- |
| **Dashboard** | **Control De Tramas** | Monitoreo de tramas SIROPE (AC, COAX, FO). | `ROLE_GESTOR_FIJA` | Fija |
| **Dashboard** | **Dashboard Control de Obras**| Tablero gerencial de avance físico/financiero de obras. | `ROLE_ADMIN` / `ROLE_TDP` | Shared / Fija / Móvil |
| **Dashboard** | **Dashboard Firmas Digitales**| Traza y estado de pendientes de firma de actas. | `ROLE_FIRMANTE` | Fija / Móvil |
| **Dashboard** | **Dashboard Gestion OC** | Consola de seguimiento de solicitudes y cestas OC. | `ROLE_FINANZAS` | Shared |
| **Dashboard** | **Dashboard Gestion VR** | Control de Valorizaciones de Red y Variaciones. | `ROLE_FINANZAS` | Shared |
| **Dashboard** | **Ejecucion Presupuestal** | Monitoreo de consumo de cupos por fase anual. | `ROLE_ADMIN` | Shared |
| **Dashboard** | **Importacion De Templates** | Carga masiva de planillas Excel de configuración. | `ROLE_ADMIN` | Shared |
| **Firma Digital** | **Firma Digital Capex** | Circuito de firma de actas e Itemplans Capex. | `ROLE_FIRMANTE_CAPEX` | Fija / Móvil |
| **Firma Digital** | **Firma Digital Opex** | Circuito de firma de actas de mantenimiento Opex. | `ROLE_FIRMANTE_OPEX` | Fija |
| **Mantenimiento** | **Administración de usuarios** | Alta, baja, edición de roles RBAC y EECC. | `ROLE_ADMIN_SEGURIDAD` | Usuarios |
| **Mantenimiento** | **Mantenimiento Rangos UIP Pqt**| Parametrización de Unidades de Inversión Pqt. | `ROLE_ADMIN_FIJA` | Fija |
| **Mantenimiento** | **Mantenimiento Rango UIP partidas**| Rango de partidas asignadas por UIP. | `ROLE_ADMIN_FIJA` | Fija |
| **Mantenimiento** | **Mantenimiento Relación Partida Pqt**| Vinculación de Baremos a contratos Paquetizados. | `ROLE_ADMIN_FIJA` | Fija |
| **Mantenimiento** | **Mantenimiento Tipo Preciario**| Definición de tipos de precios y contratos EECC. | `ROLE_FINANZAS` | Shared |
| **Mantenimiento** | **Motivos Quiebre - No Robot**| Catálogo de causales de quiebre manuales. | `ROLE_GESTOR_QUIEBRES` | Fija |
| **Mantenimiento** | **Motivos Quiebre - Robot** | Catálogo de causales de quiebre para RPA. | `ROLE_GESTOR_QUIEBRES` | Fija |
| **Mantenimiento** | **Porcentaje de OC** | Umbrales de tolerancia de variación de OC. | `ROLE_FINANZAS` | Shared |
| **Mantenimiento** | **SubProyecto** | Configuración maestra de subproyectos (Fija/Móvil). | `ROLE_ADMIN` | Fija / Móvil |

---

## 4. Diagrama de Secuencia E2E (Permisos via `Lib_utils` / Security Service)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Usuario Administrador / Gestor
    participant Router as Angular Router (Guard)
    participant MenuSvc as Servicio de Menú RBAC (Lib_utils Equivalent)
    participant IAM as Microservicio IAM
    participant View as Layout Administrativo (<app-hublean-admin-layout>)

    Admin->>Router: Accede a /getBienvenidoHublean
    Router->>IAM: Validar Token JWT y Claims
    IAM-->>Router: Retorna Scopes y Roles de Usuario
    Router->>MenuSvc: Filtrar Árbol de Menú por Permisos
    MenuSvc->>MenuSvc: Filtra Categorías (Dashboard, Firma Digital, Mantenimiento, Support)
    MenuSvc-->>View: Inyectar Estructura de Menú Filtrada
    View-->>Admin: Renderizar Panel Administrativo con Opciones Habilitadas
```

---

## 5. Vinculación con Historias de Usuario

* 📄 **`HU-USR-002`**: Administración de Usuarios, Perfiles RBAC, Jefaturas y Asignación de Roles.
* 📄 **`HU-FIJ-001`**: Mantenimiento de Subproyectos Fija (Fila `SubProyecto` del Menú de Mantenimiento).
* 📄 **`HU-FIJ-006`**: Gobernanza de Firmas Digitales y Parametrización EECC.
