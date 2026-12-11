---
flow_id: "FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB"
name: "Flujo Administrativo: Hub de Orden De Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-095"
    - "HU-MAS-088"
    - "HU-MAS-089"
    - "HU-MAS-090"
    - "HU-MAS-091"
    - "HU-MAS-092"
    - "HU-MAS-093"
    - "HU-MAS-094"
    - "HU-MAS-085"
    - "HU-MAS-086"
    - "HU-MAS-087"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 451
  controller: "controllers/cf_solicitud_oc_bolsa/C_consulta_solicitud_oc_bolsa.php"
  view: "views/vf_solicitud_oc_bolsa/v_consulta_solicitud_oc_bolsa.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-013"
  - "RN-MAS-020"
  - "RN-MAS-021"
  - "RN-MAS-022"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Hub de Orden De Compra IP Grupal (Bolsa de Compras / Itemplan Grupal)

> **Identificador:** `FLUJO-MAS-ADM-OC-IP-GRUPAL-HUB`  
> **Propósito Operativo:** Consola centralizadora y hub de navegación para la gestión integral, supervisión, auditoría jerárquica, atención financiera y resolución de contingencias presupuestales (quiebres) de Órdenes de Compra en modalidad Grupal / Bolsa de Compras para obras de Planta Interna y Despliegue Móvil en Más Despliegue. Centraliza múltiples Itemplans hijos bajo un único contenedor presupuestario (Itemplan Grupal / Bolsa) ante SAP ERP y articula los tres submódulos operativos especializados.  
> **Ruta Legacy de Acceso:** Menú Principal -> Módulo Administrativo -> *Orden De Compra IP Grupal* (Permiso DB Padre: `451`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación y Compras  

---

## 1. Objetivo y Alcance Funcional del Macroflujo

### 1.1 Propósito Operativo y Arquitectura de Módulos
Administrar el ciclo de vida completo de las Órdenes de Compra bajo modalidad de **Bolsa de Compras (Itemplan Grupal)** en Más Despliegue (`Plan Obra 2.1 / HubLean`).

Esta modalidad consolida paquetes de obras que comparten proveedor (Empresa Colaboradora), contrato marco y tipología de financiamiento bajo una única **Solicitud de Orden de Compra Grupal** vinculada a un **Itemplan Grupal Contenedor**, optimizando los tiempos de tramitación contractual y aprobación ante SAP ERP:

Para evitar documentos monolíticos y garantizar un desacoplamiento operacional idóneo para Jira (épica `HL-134`), este flujo macro se desglosa en **tres flujos operacionales dedicados**:

1. **BANDEJA DE CONSULTA Y SEGUIMIENTO GRUPAL (`/SolicitudOcBolsa/getBandeja` - Permiso DB `452`):**  
   Consola interactiva del Gestor de Despliegue para el monitoreo multicriterio de solicitudes regulares (`flg_quiebre = 0`), auditoría de desglose de obras hijas en modal (`#modalDetalleHijos`), revisión del log de transiciones (`#modalLogMovimiento`) y desvío preventivo a quiebres presupuestales (`#modalQuiebre`).  
   👉 **Flujo Específico Detallado:** [`bandeja_orden_compra_grupal.md`](bandeja_orden_compra_grupal.md) (`FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`).

2. **BANDEJA DE QUIEBRES DE OC GRUPAL (`/SolicitudOcBolsa/getBandejaQuiebre` - Permiso DB `453`):**  
   Consola financiera exclusiva para el equipo de GETEC para la evaluación de solicitudes retenidas por insuficiencia de fondos o reparos de gestión (`flg_quiebre = 1`), análisis de causa raíz y ejecución del dictamen de **Liberación de Quiebre** para reincorporar la bolsa a estado `PENDIENTE`.  
   👉 **Flujo Específico Detallado:** [`bandeja_quiebres_oc_grupal.md`](bandeja_quiebres_oc_grupal.md) (`FLUJO-MAS-ADM-QUIEBRE-OC-GRUPAL`).

3. **ATENCIÓN MASIVA DE BOLSA (`/SolicitudOcBolsa/atencionMasiva` - Permisos DB `451/452`):**  
   Mecanismo de carga y procesamiento batch mediante plantillas Excel para la liquidación de solicitudes de bolsa ante SAP en modalidades de **Creación** (`tipoSol = 1`), **Edición** (`tipoSol = 2`) y **Anulación** (`tipoSol = 4`), incorporando la regla de herencia directa **Fast-Track (`RN-MAS-021`)** que transiciona de forma automática las obras hijas en aprobación directamente hacia el estado `EN OBRA`.  
   👉 **Flujo Específico Detallado:** [`atencion_masiva_oc_grupal.md`](atencion_masiva_oc_grupal.md) (`FLUJO-MAS-ADM-OC-ATENCION-MASIVA-GRUPAL`).

### 1.2 Matriz RACI Macro
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Módulo Desglosado | Gestor Móvil Telefónica / Integratel (`idPerfil IN [57, 4, 53]`) | Analista GETEC (Finanzas) | HubLean (Sistema Orquestador) | SAP ERP (Sistema Financiero) |
|---|:---:|:---:|:---:|:---:|
| **1. Bandeja Consulta Grupal (`getBandeja`)** | **A / R** | C | **S** (Valida Permiso DB 452) | I |
| **2. Bandeja Quiebres Grupal (`getBandejaQuiebre`)** | I | **A / R** | **S** (Valida Permiso DB 453) | - |
| **3. Atención Masiva Bolsa (`atencionMasiva`)** | I | **A / R** | **R** (Valida Batch e Imputa) | **R** (Genera OC / Cesta) |
| **4. Fast-Track Obras Hijas (`RN-MAS-021`)** | I | I | **R** (Hereda OC / Promueve a EN OBRA) | I |

---

## 2. Diagrama de Navegación Operativa Macro (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph S1 ["1. Menú Principal y Control de Permisos Padre (451)"]
        start_hub(["🟢 Acceso al Módulo: Orden De Compra IP Grupal"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_parent_perm{"❓ ¿Permiso DB ID 451 Activo?"}
        check_parent_perm -- "No" --> block_access["🔴 Bloquear Acceso al Módulo"]
        check_parent_perm -- "Sí" --> dispatch_submodules{"🧭 Selección de Consola Operativa"}
    end

    subgraph S2 ["2. Módulos Operacionales Desglosados"]
        dispatch_submodules -- "Permiso 452: Consulta Regular" --> nav_bandeja["📋 Ir a Bandeja Consulta Grupal (/getBandeja)<br>Ver: bandeja_orden_compra_grupal.md"]
        dispatch_submodules -- "Permiso 453: Bandeja Quiebres" --> nav_quiebres["📋 Ir a Bandeja Quiebres Grupal (/getBandejaQuiebre)<br>Ver: bandeja_quiebres_oc_grupal.md"]
        dispatch_submodules -- "Acción Fila / URL: Atención Batch" --> nav_atencion["📋 Ir a Atención Masiva Bolsa (/atencionMasiva?tipoSol=X)<br>Ver: atencion_masiva_oc_grupal.md"]
    end

    subgraph S3 ["3. Interacción y Ciclo de Vida Presupuestal"]
        nav_bandeja -- "Envío a Quiebre (enviarQuiebre)" --> nav_quiebres
        nav_quiebres -- "Liberación Quiebre (liberarQuiebre)" --> nav_bandeja
        nav_bandeja -- "Atender Solicitud (btn-atender)" --> nav_atencion
        nav_atencion -- "Liquidación Exitosa (Fast-Track RN-MAS-021)" --> done_hub(["🔴 Obras Hijas en Estado EN OBRA"])
    end
```

---

## 3. Catálogo de Submódulos Desglosados y Enlaces Canónicos

| Submódulo Desglosado | Ruta Legacy | Permiso DB | Documento Específico de Especificación | Responsable |
|---|---|:---:|---|---|
| **Bandeja de Orden de Compra Grupal** | `/SolicitudOcBolsa/getBandeja` | `452` | [`bandeja_orden_compra_grupal.md`](bandeja_orden_compra_grupal.md) | Gestor Móvil Telefónica |
| **Bandeja de Quiebres de OC Grupal** | `/SolicitudOcBolsa/getBandejaQuiebre` | `453` | [`bandeja_quiebres_oc_grupal.md`](bandeja_quiebres_oc_grupal.md) | Analista GETEC (Finanzas) |
| **Atención Masiva de Solicitudes Grupal** | `/SolicitudOcBolsa/atencionMasiva` | `452` | [`atencion_masiva_oc_grupal.md`](atencion_masiva_oc_grupal.md) | Analista GETEC (Finanzas) |

---

## 4. Matriz de Excepciones y Gobernanza Transversal

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema |
|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-OCG-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a login |
| Falta de Permiso DB 452 (Bandeja Grupal) | `MSG-MAS-OCG-002` | `empty($result['hasPermiso'])` en `C_consulta` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login |
| Falta de Permiso DB 453 (Quiebres Grupal) | `MSG-MAS-OCG-003` | `empty($result['hasPermiso'])` en `C_bandeja_quiebre` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a login |
| Parámetro `tipoSol` inválido en Atención Masiva | `MSG-MAS-OCG-004` | `!in_array($tipoSol, [1,2,4])` en `C_atencion` | GESTIÓN GETEC | Bloqueo de acceso y redirección a login |
| Código de Solicitud no proporcionado | `MSG-MAS-OCG-005` | `empty($codigoSolicitud)` | GESTOR MOVIL TELEFONICA | Bloqueo de apertura de modales y notificación de error |
| Itemplan Grupal no proporcionado o inválido | `MSG-MAS-OCG-006` | `empty($itemplanBolsa)` | GESTOR MOVIL TELEFONICA | Bloqueo de consulta de hijos y notificación |
| Omisión de motivo al enviar a quiebre | `MSG-MAS-OCG-007` | `empty($idMotivo)` | GESTOR MOVIL TELEFONICA | Bloqueo de envío y mensaje de validación |
| Omisión de comentario al enviar a quiebre | `MSG-MAS-OCG-008` | `empty($comentario)` | GESTOR MOVIL TELEFONICA | Bloqueo de envío y mensaje de validación |
| Estado de Itemplan no apto para quiebre | `MSG-MAS-OCG-009` | `in_array($estado, [CANCELADO, TERMINADO])` | GESTOR MOVIL TELEFONICA | Rechazo transaccional de la operación |
| Falla al cargar desglose de Itemplans hijos | `MSG-MAS-OCG-010` | `empty($infoIpBolsa)` | GESTOR MOVIL TELEFONICA | Cierre de carga y notificación de fallo |
| Liberación exitosa de solicitud en quiebre | `MSG-MAS-OCG-012` | `data.error == 0` en `liberarQuiebre` | GESTIÓN GETEC | Notificación de éxito y recarga de grilla |
| Duplicidad de Orden de Compra en BD | `MSG-MAS-OCG-024` | `isset($mapOrdenesActivas[$ordenCompra])` | GESTIÓN GETEC | Rechazo de fila en carga masiva (`RN-MAS-024`) |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** Define el marco presupuestario de la bolsa (CAPEX con producto `5000045046` en `config_id_producto_capex`; OPEX con imputación a CECO/Cuenta/Área Funcional derivando producto desde `cuenta_x_producto`).
* **`RN-MAS-011` (Asociación Jerárquica Condicional a Itemplan Grupal / OC Grupal):** Agrupación unívoca de obras hijas compartiendo proveedor, contrato marco y tipología presupuestaria.
* **`RN-MAS-013` (Agrupación y Reglas de Presupuesto en OC Bolsa Móvil):** La OC Bolsa consolida múltiples consumos bajo un techo único ante SAP ERP.
* **`RN-MAS-020` (Transición de Estado Condicional de Itemplan Bolsa al Registrar Cotización de Itemplan Hijo):** Disparo automático del contenedor a `EN APROBACIÓN` con la cotización del primer hijo.
* **`RN-MAS-021` (Fast-Track y Asignación Directa de OC Bolsa / Itemplan Hijo en Aprobación de Cotización):** Al liquidarse la bolsa en SAP, las obras hijas en aprobación heredan de forma directa la OC y Cesta, promoviéndose a **`EN OBRA`** de manera automática.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal, Costo Mínimo y Vigencia de Contrato Marco):** Verificación de contrato activo y suficiencia de techos presupuestales.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera en Atención Masiva de OC):** Tolerancia de 1 PEN / margen 0.05 en moneda nacional; exención en moneda extranjera.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Control de Quiebres Presupuestales en Carga Masiva):** Unicidad estricta de OC y bloqueo para solicitudes en quiebre.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Trazabilidad inmutable en logs transaccionales con timestamp y usuario auditor.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Control de acceso por sesión y roles autorizados de Más Despliegue.

---

## 6. Desglose Operacional y Matriz de Trazabilidad Consolidada (Épica HL-134)

### 6.1 Historia de Usuario Nuclear del Hub de Navegación

| Código HU | Título Oficial de la Historia | Bounded Context | Tipo de Operación | Estado / Entregable |
| :--- | :--- | :--- | :--- | :--- |
| **`HU-MAS-095`** | Consola Hub y Enrutador de Navegación de Orden de Compra IP Grupal (Bolsa de Compras / Itemplan Grupal) | `certificacion_compras` | Frontend / Navegación y Control RBAC Padre (451) | `04_borradores/HU-MAS-095/` (`Draft`) |

### 6.2 Matriz de Subflujos Operacionales y Portafolio de Historias Hijas

| Submódulo Operacional | Ruta Legacy / Permiso | Flujo de Proceso Dedicado | Historias de Usuario Asociadas (INVEST) |
| :--- | :--- | :--- | :--- |
| **1. Bandeja de Orden de Compra Grupal** | `/SolicitudOcBolsa/getBandeja` (452) | [`bandeja_orden_compra_grupal.md`](bandeja_orden_compra_grupal.md) | `HU-MAS-088`, `HU-MAS-089`, `HU-MAS-090`, `HU-MAS-091` |
| **2. Bandeja de Quiebres de OC Grupal** | `/SolicitudOcBolsa/getBandejaQuiebre` (453) | [`bandeja_quiebres_oc_grupal.md`](bandeja_quiebres_oc_grupal.md) | `HU-MAS-092`, `HU-MAS-093`, `HU-MAS-094` |
| **3. Atención Masiva de Solicitudes Grupal** | `/SolicitudOcBolsa/atencionMasiva` (451/452) | [`atencion_masiva_oc_grupal.md`](atencion_masiva_oc_grupal.md) | `HU-MAS-085`, `HU-MAS-086`, `HU-MAS-087` |

