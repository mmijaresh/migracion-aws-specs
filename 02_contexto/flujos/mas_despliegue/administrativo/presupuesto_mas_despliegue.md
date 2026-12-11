---
flow_id: "FLUJO-MAS-ADM-PRE-DESP-HUB"
name: "Flujo Administrativo: Hub de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-084"
    - "HU-MAS-049"
    - "HU-MAS-050"
    - "HU-MAS-051"
    - "HU-MAS-052"
    - "HU-MAS-058"
    - "HU-MAS-059"
    - "HU-MAS-060"
    - "HU-MAS-061"
    - "HU-MAS-062"
    - "HU-MAS-063"
    - "HU-MAS-064"
    - "HU-MAS-065"
    - "HU-MAS-066"
    - "HU-MAS-067"
    - "HU-MAS-068"
    - "HU-MAS-069"
    - "HU-MAS-070"
    - "HU-MAS-071"
    - "HU-MAS-072"
    - "HU-MAS-073"
    - "HU-MAS-074"
    - "HU-MAS-075"
    - "HU-MAS-076"
    - "HU-MAS-077"
    - "HU-MAS-078"
    - "HU-MAS-079"
    - "HU-MAS-080"
    - "HU-MAS-081"
    - "HU-MAS-082"
    - "HU-MAS-083"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-001"
    - "HU-MAS-009"
    - "HU-MAS-021"
legacy_trace:
  menu_name: "Presupuesto + Despliegues"
  permission_db_id: 319
  module_parent_id: 319
  target_submodules:
    - route: "getBoPep"
      permission_db_id: 320
    - route: "getMargenPep"
      permission_db_id: 323
    - route: "mPepOrigen"
      permission_db_id: 319
    - route: "mspg"
      permission_db_id: 319
    - route: "getLineaOpex"
      permission_db_id: 324
    - route: "getLineaOpexCombinatoria"
      permission_db_id: 319
    - route: "getLineaOpexFase"
      permission_db_id: 319
    - route: "getLineaOpexFaseSubproyecto"
      permission_db_id: 319
    - route: "getMantLineaOpexProveedor"
      permission_db_id: 344
    - route: "getMantIdProducto"
      permission_db_id: 343
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-MAS-017"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Hub de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto)

> **Identificador:** `FLUJO-MAS-ADM-PRE-DESP-HUB`  
> **Propósito Operativo:** Consola centralizadora y hub de gobierno financiero que articula la parametrización de techos presupuestales, estructuras WBS de inversión (CAPEX), bolsas de gasto operativo (OPEX) y catálogos de ID Producto para los proyectos de Más Despliegue. Este macroflujo agrupa las 10 opciones operacionales del menú *Presupuesto + Despliegues* (Módulo Padre DB: `319`), coordinando el ciclo de vida presupuestario entre SAP ERP, el equipo de finanzas de GETEC y los gestores de despliegue móvil y planta interna.  
> **Ruta Legacy de Acceso:** Menú Principal -> Módulo Administrativo -> *Presupuesto + Despliegues* (Permiso DB Padre: `319`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional del Macroflujo

### 1.1 Propósito Operativo y Arquitectura de Desglose
El correcto aprovisionamiento, cotización y atención de Órdenes de Compra en Más Despliegue (`Plan Obra 2.1 / HubLean`) exige que las estructuras financieras de capital (**CAPEX**) y de gasto corriente (**OPEX**) se encuentren previamente homologadas, parametrizadas y sincronizadas con SAP ERP.

Para evitar documentos monolíticos inmanejables y garantizar un desacoplamiento operacional idóneo para Jira (épica `HL-134`), este módulo macro se organiza en **3 Pilares Financieros** desglosados en **10 flujos operacionales dedicados**:

```
Presupuesto + Despliegues (Menú Padre DB 319)
├── 🏛️ PILAR A: Estructura Financiera CAPEX (Inversión SAP WBS / PS)
│   ├── 1. Bolsa PEP (/getBoPep) [Incluye Agregar y Eliminar Bolsa] ──> bolsa_pep.md
│   ├── 2. Margen PEP (/getMargenPep) ─────────────────────────────────> margen_pep.md
│   ├── 3. PEP Disponibles SAP (/mPepOrigen) ──────────────────────────> pep_disponibles.md
│   └── 4. Matriz Subproyecto, PEP, Grafo (/mspg) ─────────────────────> subproyecto_pep_grafo.md
│
├── 💼 PILAR B: Arquitectura Presupuestal OPEX (Gasto Operativo)
│   ├── 5. Mant. Línea OPEX (/getLineaOpex) ───────────────────────────> linea_opex.md
│   ├── 6. Mant. Combinatoria (/getLineaOpexCombinatoria) ─────────────> linea_opex_combinatoria.md
│   ├── 7. Mant. Línea OPEX X Fase (/getLineaOpexFase) ────────────────> linea_opex_fase.md
│   ├── 8. Conf. Línea OPEX SubProyecto (/getLineaOpexFaseSubproyecto) ─> linea_opex_fase_subproyecto.md
│   └── 9. Mant. Línea OPEX Proveedor (/getMantLineaOpexProveedor) ────> presupuesto.md
│
└── 🏷️ PILAR C: Parametrización de ID Producto y Cuentas
    └── 10. Mant. ID Producto (/getMantIdProducto) ────────────────────> mant_id_producto.md
```

---

### 1.2 Catálogo de Flujos Operacionales Desglosados

#### Pilar A: Estructura Financiera CAPEX (Inversión)
1. **GESTIÓN DE BOLSAS PEP (`/getBoPep` - Permiso DB `320`):**  
   Gobierna la creación, consulta y baja lógica (*Soft Delete*) de bolsas de inversión vinculando PEP 1, subproyectos, estaciones técnicas, fases anuales y tipo de área (`MAT`, `MO`, `MAT Y MO`), con soporte de importación masiva Excel (`/presupuesto/importBolsaPep`).  
   👉 **Flujo Específico Detallado:** [`bolsa_pep.md`](bolsa_pep.md) (`FLUJO-MAS-ADM-PRE-BOLSA-PEP`).

2. **MARGEN PEP Y SALDOS SAP (`/getMargenPep` - Permiso DB `323`):**  
   Parametrización de tolerancias financieras (margen de maniobra sobre saldo disponible) y monitoreo en tiempo real de saldos WBS de SAP: Presupuesto, Real, Comprometido, Plan Restante y Saldo Proyectado.  
   👉 **Flujo Específico Detallado:** [`margen_pep.md`](margen_pep.md) (`FLUJO-MAS-ADM-PRE-MARGEN-PEP`).

3. **PEP DISPONIBLES SAP WBS (`/mPepOrigen`):**  
   Consola de verificación y búsqueda asíncrona (`/ajaxPepOrigenBusqueda`) de los elementos PEP originados en el módulo Project System de SAP para auditoría previa a su asignación a bolsas.  
   👉 **Flujo Específico Detallado:** [`pep_disponibles.md`](pep_disponibles.md) (`FLUJO-MAS-ADM-PRE-PEP-DISPONIBLES`).

4. **MATRIZ SUBPROYECTO, PEP Y GRAFO (`/mspg`):**  
   Mapeo tripartito estructural que asocia el subproyecto técnico al elemento PEP 2 y al número de Grafo de Operación en SAP, garantizando la liquidación automática de órdenes de compra.  
   👉 **Flujo Específico Detallado:** [`subproyecto_pep_grafo.md`](subproyecto_pep_grafo.md) (`FLUJO-MAS-ADM-PRE-SPG`).

#### Pilar B: Arquitectura Presupuestal OPEX (Gasto Corriente)
5. **MANTENIMIENTO DE LÍNEA OPEX BASE (`/getLineaOpex` - Permiso DB `324`):**  
   Definición del catálogo maestro de líneas de costo operativo y descarga de archivos de referencia para empresas colaboradoras.  
   👉 **Flujo Específico Detallado:** [`linea_opex.md`](linea_opex.md) (`FLUJO-MAS-ADM-PRE-LINEA-OPEX`).

6. **MANTENIMIENTO DE COMBINATORIA OPEX (`/getLineaOpexCombinatoria`):**  
   Custodia de ternas contables autorizadas: Centro de Costos (**CECO**) + Cuenta Contable + Área Funcional, con carga masiva Excel.  
   👉 **Flujo Específico Detallado:** [`linea_opex_combinatoria.md`](linea_opex_combinatoria.md) (`FLUJO-MAS-ADM-PRE-COMBINATORIA`).

7. **MANTENIMIENTO LÍNEA OPEX POR FASE Y TRANSFERENCIAS (`/getLineaOpexFase`):**  
   Asignación presupuestal anualizada y ejecución de transferencias presupuestales entre líneas y fases con control bloqueante de saldo disponible (`"No existe el monto suficiente"`).  
   👉 **Flujo Específico Detallado:** [`linea_opex_fase.md`](linea_opex_fase.md) (`FLUJO-MAS-ADM-PRE-LINEA-FASE`).

8. **CONF. LÍNEA OPEX SUBPROYECTO (`/getLineaOpexFaseSubproyecto`):**  
   Asociación normativa de subproyectos de despliegue a líneas OPEX por fase y combinatorias contables, habilitando la imputación de obras.  
   👉 **Flujo Específico Detallado:** [`linea_opex_fase_subproyecto.md`](linea_opex_fase_subproyecto.md) (`FLUJO-MAS-ADM-PRE-CONF-SUBPROY`).

9. **MANTENIMIENTO LÍNEA OPEX PROVEEDOR (`/getMantLineaOpexProveedor` - Permiso DB `344`):**  
   Asignación cuádrupla de cuotas presupuestales operativas por Empresa Colaboradora (Promotor + Línea Origen + Proveedor + Línea Proveedor) con carga masiva (`/getCargaMasivaLineaOpexProveedor`).  
   👉 **Flujo Específico Detallado:** [`presupuesto.md`](presupuesto.md) (`FLUJO-MAS-ADM-PRE-PROV`).

#### Pilar C: Parametrización de ID Producto y Cuentas
10. **MANTENIMIENTO ID PRODUCTO (`/getMantIdProducto` - Permiso DB `343`):**  
    Gestión bimodal de Identificadores de Producto para obras de inversión (`config_id_producto_capex`) y cuentas corrientes operativas (`cuenta_x_producto`).  
    👉 **Flujo Específico Detallado:** [`mant_id_producto.md`](mant_id_producto.md) (`FLUJO-MAS-ADM-PRE-ID-PRODUCTO`).

---

### 1.3 Matriz RACI Consolidada del Macroflujo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Submódulo Operacional Desglosado | Analista GETEC (Finanzas) | Gestor Despliegue / Integratel (`idPerfil IN [57, 4, 53]`) | HubLean (Sistema Orquestador) | SAP ERP (PS / CO / WBS) |
|---|:---:|:---:|:---:|:---:|
| **1. Bolsa PEP (`getBoPep`)** | **A / R** | C | **S** (Valida Permiso DB 320) | I |
| **2. Margen PEP (`getMargenPep`)** | **A / R** | C | **S** (Valida Permiso DB 323) | **R** (Sincroniza Saldos) |
| **3. PEP Disponibles SAP (`mPepOrigen`)** | **A / R** | **A / R** | **S** (Consulta Servicios WBS) | **R** (SSOT WBS) |
| **4. Subproyecto, PEP, Grafo (`mspg`)** | C | **A / R** | **R** (Valida Enlace Grafo) | I |
| **5. Mant. Línea OPEX (`getLineaOpex`)** | **A / R** | C | **S** (Valida Permiso DB 324) | - |
| **6. Mant. Combinatoria (`getLineaOpexCombinatoria`)** | **A / R** | I | **R** (Valida Terna Contable) | I |
| **7. Mant. Línea Fase (`getLineaOpexFase`)** | **A / R** | I | **R** (Ejecuta Transferencias) | - |
| **8. Conf. Subproyecto (`getLineaOpexFaseSubproyecto`)**| **A / R** | C | **R** (Enlaza Subproyecto-Línea)| - |
| **9. Mant. Proveedor (`getMantLineaOpexProveedor`)** | **A / R** | C | **S** (Valida Permiso DB 344) | - |
| **10. Mant. ID Producto (`getMantIdProducto`)** | **A / R** | C | **S** (Valida Permiso DB 343) | - |

---

## 2. Diagrama de Navegación Operativa Macro (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Menú Principal y Control de Permisos Padre (319)"]
        start_hub(["🟢 Acceso al Módulo: Presupuesto + Despliegues"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_parent_perm{"❓ ¿Permiso DB ID 319 Activo?"}
        check_parent_perm -- "No" --> block_access["🔴 Bloquear Acceso al Módulo"]
        check_parent_perm -- "Sí" --> dispatch_pillars{"🧭 Selección de Pilar Presupuestal"}
    end

    subgraph S2 ["2. Pilar A: Estructura Financiera CAPEX"]
        dispatch_pillars -- "Estructura CAPEX" --> select_capex{"❓ ¿Submódulo CAPEX?"}
        select_capex -- "Bolsa PEP (Permiso 320)" --> nav_bo_pep["📋 Ir a Bolsa PEP (/getBoPep)<br>Ver: bolsa_pep.md"]
        select_capex -- "Margen PEP (Permiso 323)" --> nav_margen["📋 Ir a Margen PEP (/getMargenPep)<br>Ver: margen_pep.md"]
        select_capex -- "PEP Disponibles" --> nav_pep_orig["📋 Ir a PEP Disponibles (/mPepOrigen)<br>Ver: pep_disponibles.md"]
        select_capex -- "Subproyecto, PEP, Grafo" --> nav_spg["📋 Ir a Matriz Grafo (/mspg)<br>Ver: subproyecto_pep_grafo.md"]
    end

    subgraph S3 ["3. Pilar B: Arquitectura Presupuestal OPEX"]
        dispatch_pillars -- "Estructura OPEX" --> select_opex{"❓ ¿Submódulo OPEX?"}
        select_opex -- "Línea OPEX Base (Permiso 324)" --> nav_linea["📋 Ir a Línea OPEX (/getLineaOpex)<br>Ver: linea_opex.md"]
        select_opex -- "Combinatoria OPEX" --> nav_comb["📋 Ir a Combinatoria (/getLineaOpexCombinatoria)<br>Ver: linea_opex_combinatoria.md"]
        select_opex -- "Línea OPEX por Fase" --> nav_fase["📋 Ir a Línea Fase (/getLineaOpexFase)<br>Ver: linea_opex_fase.md"]
        select_opex -- "Conf. Subproyecto" --> nav_subproy["📋 Ir a Conf. Subproyecto (/getLineaOpexFaseSubproyecto)<br>Ver: linea_opex_fase_subproyecto.md"]
        select_opex -- "Línea Proveedor (Permiso 344)" --> nav_prov["📋 Ir a Línea Proveedor (/getMantLineaOpexProveedor)<br>Ver: presupuesto.md"]
    end

    subgraph S4 ["4. Pilar C: ID Producto y Cuentas"]
        dispatch_pillars -- "Catálogo Producto" --> nav_prod["📋 Ir a Mant. ID Producto (/getMantIdProducto)<br>Ver: mant_id_producto.md"]
    end

    nav_bo_pep --> end_hub(["🔴 Fin: Redirección al Flujo Detallado"])
    nav_margen --> end_hub
    nav_pep_orig --> end_hub
    nav_spg --> end_hub
    nav_linea --> end_hub
    nav_comb --> end_hub
    nav_fase --> end_hub
    nav_subproy --> end_hub
    nav_prov --> end_hub
    nav_prod --> end_hub
```

---

## 3. Matriz Consolidada de Rutas y Permisos DB Legacy

| Opción de Menú (HTML Oficial) | Ruta HTTP Legacy | Controlador Backend | Permiso DB Hijo | Módulo Padre DB | Flujo Operacional Desglosado |
|---|---|---|:---:|:---:|---|
| **Agregar nueva bolsa PEP** | `/getBoPep` (modal) | `cf_presupuesto/C_bolsa_pep` | `320` | `319` | [`bolsa_pep.md`](bolsa_pep.md) |
| **Bolsa PEP** | `/getBoPep` | `cf_presupuesto/C_bolsa_pep` | `320` | `319` | [`bolsa_pep.md`](bolsa_pep.md) |
| **Conf. Linea Opex SubProyecto** | `/getLineaOpexFaseSubproyecto` | `cf_linea_opex/C_lineaopex_fase_subproyecto` | `319` | `319` | [`linea_opex_fase_subproyecto.md`](linea_opex_fase_subproyecto.md) |
| **Eliminar bolsa PEP** | `/getBoPep` (acción) | `cf_presupuesto/C_bolsa_pep` | `320` | `319` | [`bolsa_pep.md`](bolsa_pep.md) |
| **Mant. Combinatoria** | `/getLineaOpexCombinatoria` | `cf_linea_opex/C_lineaopex_combinatoria` | `319` | `319` | [`linea_opex_combinatoria.md`](linea_opex_combinatoria.md) |
| **Mant. Id Producto** | `/getMantIdProducto` | `cf_adm_sbe/C_mant_id_producto` | `343` | `319` | [`mant_id_producto.md`](mant_id_producto.md) |
| **Mant. Linea OPEX** | `/getLineaOpex` | `cf_linea_opex/C_lineaopex` | `324` | `319` | [`linea_opex.md`](linea_opex.md) |
| **Mant. Linea Opex Proveedor** | `/getMantLineaOpexProveedor` | `cf_certificacion/C_mant_lineaopex_proveedor` | `344` | `319` | [`presupuesto.md`](presupuesto.md) |
| **Mant. Linea Opex X Fase** | `/getLineaOpexFase` | `cf_linea_opex/C_lineaopex_fase` | `319` | `319` | [`linea_opex_fase.md`](linea_opex_fase.md) |
| **Margen PEP** | `/getMargenPep` | `cf_presupuesto/C_bolsa_margen_pep` | `323` | `319` | [`margen_pep.md`](margen_pep.md) |
| **PEP disponibles** | `/mPepOrigen` | `cf_presupuesto/C_pep_sap` | `319` | `319` | [`pep_disponibles.md`](pep_disponibles.md) |
| **Subproyecto, Pep, Grafo** | `/mspg` | `cf_mantenimiento/C_subproy_pep_grafo` | `319` | `319` | [`subproyecto_pep_grafo.md`](subproyecto_pep_grafo.md) |

---

## 4. Matriz de Excepciones y Respuestas de Control Macro

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al navegar | `MSG-MAS-PRE-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Usuario sin permiso padre DB 319 | `MSG-MAS-PRE-002` | `empty($result['hasPermiso'])` | SEGURIDAD / RBAC | Bloqueo total de módulo | "Acceso denegado: no cuenta con privilegios para el módulo Presupuesto + Despliegues." |
| Privilegio denegado en Bolsa PEP | `MSG-MAS-PRE-003` | `!$result['hasPermiso']` (320) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP." |
| Privilegio denegado en Margen PEP | `MSG-MAS-PRE-004` | `!$result['hasPermiso']` (323) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para configurar Margen PEP." |
| Privilegio denegado en Línea OPEX | `MSG-MAS-PRE-005` | `!$result['hasPermiso']` (324) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX." |
| Privilegio denegado en Línea Prov.| `MSG-MAS-PRE-006` | `!$result['hasPermiso']` (344) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Líneas OPEX por Proveedor." |
| Privilegio denegado en ID Producto| `MSG-MAS-PRE-007` | `!$result['hasPermiso']` (343) | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar IDs de Producto." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Establece la bifurcación obligatoria de financiamiento. Obras de inversión se estructuran mediante Bolsas PEP y Grafos SAP; obras operativas se canalizan mediante Líneas OPEX, Combinatorias Contables y cuotas por proveedor.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** Las bolsas CAPEX deben mantener vigencia activa y respetar la tipología (`MAT`, `MO`, `MAT Y MO`) al emitir solicitudes de compra.
* **`RN-MAS-016` (Control de Días Operativos y Vencimiento):** Monitorea la fecha límite proyectada para vigencia de fondos.
* **`RN-MAS-017` (Mapeo Estructural Subproyecto, PEP y Grafo):** Todo subproyecto móvil debe mapearse a una posición PEP 2 y Grafo de Operación en SAP PS.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal OPEX y Contrato Marco):** Verifica en tiempo real la disponibilidad de saldo en la línea del proveedor antes de permitir cotizaciones u órdenes de compra.
* **`RN-GLO-001` y `RN-GLO-002`:** Auditoría inmutable de transacciones y autenticación RBAC/JWT obligatoria.

---

## 6. Desglose Operacional y Matriz de Trazabilidad Consolidada (Épica HL-134)

### 6.1 Historia de Usuario Nuclear del Hub de Navegación

| Código HU | Título Oficial de la Historia | Bounded Context | Tipo de Operación | Estado / Entregable |
| :--- | :--- | :--- | :--- | :--- |
| **`HU-MAS-084`** | Consola Hub y Enrutador de Navegación de Presupuesto + Despliegues (CAPEX, OPEX e ID Producto) | `presupuesto` | Frontend / Navegación y Control RBAC Padre (319) | `04_borradores/HU-MAS-084/` (`Draft`) |

### 6.2 Matriz de Subflujos Operacionales y Portafolio de Historias Hijas

| Pilar Financiero | Submódulo Operacional | Flujo de Proceso Dedicado | Historias de Usuario Asociadas (INVEST) |
| :--- | :--- | :--- | :--- |
| **Pilar A: Estructura Financiera CAPEX** | 1. Gestión de Bolsas PEP (`/getBoPep`) | [`bolsa_pep.md`](bolsa_pep.md) | `HU-MAS-049`, `HU-MAS-050`, `HU-MAS-051`, `HU-MAS-052` |
| **Pilar A: Estructura Financiera CAPEX** | 2. Margen PEP y Monitoreo SAP (`/getMargenPep`) | [`margen_pep.md`](margen_pep.md) | `HU-MAS-073`, `HU-MAS-074`, `HU-MAS-075` |
| **Pilar A: Estructura Financiera CAPEX** | 3. PEP Disponibles SAP WBS (`/mPepOrigen`) | [`pep_disponibles.md`](pep_disponibles.md) | `HU-MAS-076`, `HU-MAS-077` |
| **Pilar A: Estructura Financiera CAPEX** | 4. Matriz Subproyecto, PEP y Grafo (`/mspg`) | [`subproyecto_pep_grafo.md`](subproyecto_pep_grafo.md) | `HU-MAS-078`, `HU-MAS-079` |
| **Pilar B: Arquitectura Presupuestal OPEX** | 5. Mantenimiento de Línea OPEX Base (`/getLineaOpex`) | [`linea_opex.md`](linea_opex.md) | `HU-MAS-069`, `HU-MAS-070` |
| **Pilar B: Arquitectura Presupuestal OPEX** | 6. Mantenimiento de Combinatoria OPEX (`/getLineaOpexCombinatoria`) | [`linea_opex_combinatoria.md`](linea_opex_combinatoria.md) | `HU-MAS-058`, `HU-MAS-059`, `HU-MAS-060` |
| **Pilar B: Arquitectura Presupuestal OPEX** | 7. Línea OPEX por Fase y Transferencias (`/getLineaOpexFase`) | [`linea_opex_fase.md`](linea_opex_fase.md) | `HU-MAS-065`, `HU-MAS-066`, `HU-MAS-067`, `HU-MAS-068` |
| **Pilar B: Arquitectura Presupuestal OPEX** | 8. Conf. Línea OPEX SubProyecto (`/getLineaOpexFaseSubproyecto`) | [`linea_opex_fase_subproyecto.md`](linea_opex_fase_subproyecto.md) | `HU-MAS-061`, `HU-MAS-062`, `HU-MAS-063`, `HU-MAS-064` |
| **Pilar B: Arquitectura Presupuestal OPEX** | 9. Mantenimiento Línea OPEX Proveedor (`/getMantLineaOpexProveedor`) | [`presupuesto.md`](presupuesto.md) | `HU-MAS-080`, `HU-MAS-081`, `HU-MAS-082`, `HU-MAS-083` |
| **Pilar C: ID Producto y Cuentas** | 10. Mantenimiento ID Producto (`/getMantIdProducto`) | [`mant_id_producto.md`](mant_id_producto.md) | `HU-MAS-071`, `HU-MAS-072` |

