---
flow_id: "FLUJO-MAS-MNT-NUEVO-MODELO-HUB"
name: "Flujo de Mantenimiento: Hub de Nuevo Modelo (Topología, Asignaciones, Almacenes y Materiales)"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-001"
    - "HU-MAS-MNT-002"
    - "HU-MAS-MNT-003"
    - "HU-MAS-MNT-004"
    - "HU-MAS-MNT-005"
    - "HU-MAS-MNT-006"
    - "HU-MAS-MNT-007"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-001"
    - "HU-MAS-ADM-009"
legacy_trace:
  menu_name: "Nuevo Modelo"
  permission_db_id: 241
  module_parent_id: 241
  target_submodules:
    - route: "EstacionArea"
      permission_db_id: 241
    - route: "changeecmas"
      permission_db_id: 318
    - route: "getManteSubProyxEquipo"
      permission_db_id: 340
    - route: "mantAlmacen"
      permission_db_id: 241
    - route: "mantMaterial"
      permission_db_id: 241
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: Hub de Nuevo Modelo (Topología, Asignaciones, Almacenes y Materiales)

> **Identificador:** `FLUJO-MAS-MNT-NUEVO-MODELO-HUB`  
> **Propósito Operativo:** Consola centralizadora y hub de gobierno operacional para la configuración maestro-técnica del proceso *Nuevo Modelo* en Más Despliegue. Este macroflujo articula la administración de la topología técnica de estaciones y áreas de trabajo, la reasignación masiva de contratistas y subproyectos sobre Itemplans, la parametrización de equipamiento por subproyecto, la homologación de centros y almacenes logísticos de SAP y la custodia del catálogo de materiales y precios de referencia.  
> **Ruta Legacy de Acceso:** Menú Principal -> Mantenimiento -> *Nuevo Modelo* (Permiso DB Padre: `241`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional del Macroflujo

### 1.1 Propósito Operativo y Arquitectura de Módulos
El ciclo de vida de las obras en Más Despliegue (`Plan Obra 2.1 / HubLean`) se sustenta en una arquitectura de catálogos y parametrizaciones maestros que deben mantenerse permanentemente alineados con la operación física de telecomunicaciones y las transacciones de SAP ERP.

Para evitar documentos monolíticos inmanejables y garantizar un desacoplamiento operacional idóneo para Jira (Épica de Mantenimiento `HL-133`), la sección *Nuevo Modelo* se desglosa en **5 flujos operacionales dedicados**:

```
Nuevo Modelo (Menú Padre DB 241)
├── 🏢 1. Área & Estación (/EstacionArea) ─────────────────────────────> area_estacion.md
├── 🔄 2. Cambiar EECC & Sub Proyecto (/changeecmas) ──────────────────> cambio_eecc_subproyecto.md
├── ⚙️ 3. Mant. SubProyecto x Equipo (/getManteSubProyxEquipo) ────────> subproyecto_equipo.md
├── 🏬 4. Mantenimiento Almacén (/mantAlmacen) ────────────────────────> almacen.md
└── 📦 5. Materiales (/mantMaterial) ──────────────────────────────────> materiales.md
```

---

### 1.2 Catálogo de Flujos Operacionales Desglosados

1. **ÁREA & ESTACIÓN (`/EstacionArea`):**  
   Administra el catálogo maestro de Estaciones técnicas (`estacion`), Áreas de gestión (`area`) y la matriz relacional Estación-Área (`estacionarea`), asegurando que las obras cuenten con una tipología física homologada.  
   👉 **Flujo Específico Detallado:** [`area_estacion.md`](area_estacion.md) (`FLUJO-MAS-MNT-AREA-ESTACION`).

2. **CAMBIAR EECC & SUB PROYECTO (`/changeecmas` - Permiso DB `318`):**  
   Mecanismo batch para la reasignación masiva mediante plantillas Excel de la Empresa Colaboradora (EECC) y/o el Subproyecto de Itemplans activos, validando condiciones de no-colisión con órdenes de compra y registrando bitácora inmutable en `log_cambio_eecc_sub_pro_masivo`.  
   👉 **Flujo Específico Detallado:** [`cambio_eecc_subproyecto.md`](cambio_eecc_subproyecto.md) (`FLUJO-MAS-MNT-CAMBIO-EECC-SUBPROY`).

3. **MANT. SUBPROYECTO X EQUIPO (`/getManteSubProyxEquipo` - Permiso DB `340`):**  
   Parametrización de los códigos de equipamiento técnico y kits autorizados (`cantidad_kit`) por subproyecto operativo (`subproyecto.flg_opex = 1`), con control de desvinculación atómica y log de auditoría.  
   👉 **Flujo Específico Detallado:** [`subproyecto_equipo.md`](subproyecto_equipo.md) (`FLUJO-MAS-MNT-SUBPROY-EQUIPO`).

4. **MANTENIMIENTO ALMACÉN (`/mantAlmacen`):**  
   Asignación y homologación de Centros y Almacenes logísticos de SAP ERP (`codCentro`, `codAlmacen`) por Jefatura territorial y Empresa Colaboradora (`jefatura_sap_x_empresacolab`), garantizando el despacho correcto de vales de reserva de materiales.  
   👉 **Flujo Específico Detallado:** [`almacen.md`](almacen.md) (`FLUJO-MAS-MNT-ALMACEN`).

5. **MATERIALES (`/mantMaterial`):**  
   Custodia del catálogo maestro de materiales técnicos (`material`), precios de referencia (`costo_material`), unidades de medida y estados de ciclo de vida (`ACTIVO`, `INACTIVO`, `PHASE OUT`).  
   👉 **Flujo Específico Detallado:** [`materiales.md`](materiales.md) (`FLUJO-MAS-MNT-MATERIALES`).

---

### 1.3 Matriz RACI Consolidada del Macroflujo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Submódulo Operacional Desglosado | Administrador Mantenimiento | Gestor Integratel (Despliegue) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) | SAP ERP (MM / PS) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Área & Estación (`EstacionArea`)** | **A / R** | C | I | **S** (Valida Sesión) | - |
| **2. Cambiar EECC & Subproyecto (`changeecmas`)**| **A / R** | **A / R** | C | **R** (Aplica Batch y Log) | I |
| **3. Subproyecto x Equipo (`getManteSubProyxEquipo`)**| **A / R** | C | I | **S** (Valida Permiso DB 340) | - |
| **4. Mantenimiento Almacén (`mantAlmacen`)** | **A / R** | C | I | **R** (Valida Duplicidad) | **R** (Centros SAP) |
| **5. Materiales (`mantMaterial`)** | **A / R** | C | **A / R** | **R** (Custodia Catálogo y Precios)| **R** (Maestro Materiales) |

---

## 2. Diagrama de Navegación Operativa Macro (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Menú Principal y Control de Permisos Padre (241)"]
        start_hub(["🟢 Acceso al Módulo: Nuevo Modelo"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_parent_perm{"❓ ¿Permiso DB ID 241 Activo?"}
        check_parent_perm -- "No" --> block_access["🔴 Bloquear Acceso al Módulo"]
        check_parent_perm -- "Sí" --> dispatch_submodules{"🧭 Selección de Opción Operativa"}
    end

    subgraph S2 ["2. Submódulos Operacionales Desglosados"]
        dispatch_submodules -- "Área & Estación" --> nav_estac_area["📋 Ir a Área & Estación (/EstacionArea)<br>Ver: area_estacion.md"]
        dispatch_submodules -- "Cambiar EECC & Subproyecto (Permiso 318)" --> nav_change_eecc["📋 Ir a Cambiar EECC (/changeecmas)<br>Ver: cambio_eecc_subproyecto.md"]
        dispatch_submodules -- "Subproyecto x Equipo (Permiso 340)" --> nav_subp_eq["📋 Ir a Subproyecto x Equipo (/getManteSubProyxEquipo)<br>Ver: subproyecto_equipo.md"]
        dispatch_submodules -- "Mantenimiento Almacén" --> nav_almacen["📋 Ir a Mantenimiento Almacén (/mantAlmacen)<br>Ver: almacen.md"]
        dispatch_submodules -- "Materiales" --> nav_material["📋 Ir a Materiales (/mantMaterial)<br>Ver: materiales.md"]
    end

    nav_estac_area --> end_hub(["🔴 Fin: Redirección al Flujo Detallado"])
    nav_change_eecc --> end_hub
    nav_subp_eq --> end_hub
    nav_almacen --> end_hub
    nav_material --> end_hub
```

---

## 3. Matriz Consolidada de Rutas y Permisos DB Legacy

| Opción de Menú (HTML Oficial) | Ruta HTTP Legacy | Controlador Backend | Permiso DB Hijo | Módulo Padre DB | Flujo Operacional Desglosado |
|---|---|---|:---:|:---:|---|
| **Area & Estación** | `/EstacionArea` | `cf_areaEstacion/C_areaEstacion` | `241` | `241` | [`area_estacion.md`](area_estacion.md) |
| **Cambiar EECC & Sub Proyecoto** | `/changeecmas` | `cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo` | `318` | `241` | [`cambio_eecc_subproyecto.md`](cambio_eecc_subproyecto.md) |
| **Mant. SubProyecto x Equipo** | `/getManteSubProyxEquipo`| `cf_pqt_mantenimiento/C_mant_subproyecto_x_equipo` | `340` | `241` | [`subproyecto_equipo.md`](subproyecto_equipo.md) |
| **Mantenimiento Almacen** | `/mantAlmacen` | `cf_mantenimiento/C_bandeja_almacen` | `241` | `241` | [`almacen.md`](almacen.md) |
| **Materiales** | `/mantMaterial` | `cf_mantenimiento/C_bandeja_material` | `241` | `241` | [`materiales.md`](materiales.md) |

---

## 4. Matriz de Excepciones y Respuestas de Control Macro

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al navegar | `MSG-MAS-NMD-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso padre DB 241 | `MSG-MAS-NMD-002` | `empty($result['hasPermiso'])` | SEGURIDAD / RBAC | Bloqueo de acceso al módulo | "Acceso denegado: no cuenta con privilegios para el módulo Nuevo Modelo." |
| Privilegio denegado en Cambio EECC | `MSG-MAS-NMD-003` | `!$result['hasPermiso']` (318) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para el cambio masivo de EECC/Subproyecto." |
| Privilegio denegado en Subproy. Equipo| `MSG-MAS-NMD-004` | `!$result['hasPermiso']` (340) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Subproyectos por Equipo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad y Topología de Obra):** Toda obra creada exige la previa existencia y consistencia de estación, área, subproyecto, contrata homologada y almacén de abastecimiento.
* **`RN-MAS-010` (Imputación Excluyente OPEX vs CAPEX):** Rige la delimitación entre materiales y equipos operativos frente a inversiones de capital.
* **`RN-MAS-022` (Vigencia de Contrato Marco):** Los cambios de EECC y configuraciones de almacén exigen contratos marco activos.
* **`RN-GLO-001` (Auditoría Inmutable):** Trazabilidad inmutable mediante bitácoras de logs dedicadas en cada operación (`log_cambio_eecc_sub_pro_masivo`, `log_subproyecto_x_equipo`, `log_jefatura_sap_x_empresacolab`).
* **`RN-GLO-002` (RBAC):** Control de acceso por roles y privilegios DB.

---

## 6. Desglose Operacional y Matriz de Trazabilidad Jira (Épica HL-133)

| Historia de Usuario Jira | Título Funcional | Submódulo Operativo | Flujo de Referencia |
|---|---|---|---|
| **`HU-MAS-MNT-001`** | Mantenimiento de Catálogo de Estaciones Técnicas | Área & Estación | [`area_estacion.md`](area_estacion.md) |
| **`HU-MAS-MNT-002`** | Mantenimiento de Catálogo de Áreas de Gestión | Área & Estación | [`area_estacion.md`](area_estacion.md) |
| **`HU-MAS-MNT-003`** | Configuración de la Matriz Estación - Área | Área & Estación | [`area_estacion.md`](area_estacion.md) |
| **`HU-MAS-MNT-004`** | Reasignación Masiva de EECC y Subproyecto por Itemplan | Cambiar EECC & Subproyecto | [`cambio_eecc_subproyecto.md`](cambio_eecc_subproyecto.md) |
| **`HU-MAS-MNT-005`** | Asignación y Desvinculación de Equipos por Subproyecto | Mant. SubProyecto x Equipo | [`subproyecto_equipo.md`](subproyecto_equipo.md) |
| **`HU-MAS-MNT-006`** | Mantenimiento de Centros y Almacenes Logísticos SAP | Mantenimiento Almacén | [`almacen.md`](almacen.md) |
| **`HU-MAS-MNT-007`** | Catálogo Maestro de Materiales, Costos y Ciclo de Vida | Materiales | [`materiales.md`](materiales.md) |
