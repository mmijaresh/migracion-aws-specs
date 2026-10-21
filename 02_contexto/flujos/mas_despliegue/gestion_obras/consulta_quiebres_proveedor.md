---
flow_id: "FLUJO-MAS-GES-QUIEBRES-PROVEEDOR"
name: "Flujo de Gestión de Obras: Consulta de Quiebres Presupuestales Proveedor"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-012"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getQuiebresProveedor"
  permission_db_id: 336
  module_parent_id: 54
  controller: "controllers/cf_certificacion/C_bandeja_presupuesto_oc_capex_eecc.php"
  view: "views/vf_certificacion/v_bandeja_presupuesto_oc_capex_eecc.php"
  module_js:
    - "public/jquery.numeric/jquery.numeric-min.js"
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

# Flujo de Gestión de Obras: Consulta de Quiebres Presupuestales Proveedor

> **Identificador:** `FLUJO-MAS-GES-QUIEBRES-PROVEEDOR`  
> **Propósito Operativo:** Administrar la consola de consulta y auditoría de solicitudes de órdenes de compra (OC) retenidas en estado de *Quiebre Presupuestal* por insuficiencia de fondos, rechazo de imputación en SAP o discrepancias en la cesta de compras. Esta bandeja permite a las Empresas Colaboradoras (EECC) y gestores de despliegue identificar con precisión las obras detenidas por falta de saldo en SAP MM/PS, analizando el costo requerido frente al monto disponible y agilizando las coordinaciones de inyección financiera para reanudar el flujo operativo.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Consulta Quiebres Proveedor* (`/getQuiebresProveedor`) | Permiso DB: `336` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Transparentar ante los contratistas las causas por las cuales sus órdenes de compra no han podido ser aprobadas o emitidas por SAP:

1. **MONITOREO DE EXPEDIENTES EN QUIEBRE (`/getQuiebresProveedor`, `/getBandejaQuiebreProveedor`):**  
   Grilla interactiva que consolida: Itemplan, Proyecto, Subproyecto, EECC, Código de Solicitud OC, Tipo de Transacción, Estado de Solicitud, Motivo de Quiebre, Comentarios, Costo Requerido, Monto Disponible en SAP, Elemento PEP1 / PEP2, Cesta y Nro de Orden de Compra.
2. **AUDITORÍA DE BRECHA PRESUPUESTAL:**  
   Comparativa matemática entre el monto presupuestal solicitado por la contrata y el saldo real disponible en la bolsa/PEP de SAP al momento del intento de procesamiento.
3. **REDUCCIÓN DE TIEMPOS DE GESTIÓN Y SEGUIMIENTO:**  
   Canalización directa del código de solicitud hacia el área de finanzas para gestionar la adición de fondos sin intermediaciones manuales ambiguas.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Empresa Colaboradora (EECC) | Gestor de Despliegue (TDP) | Analista GETEC / Finanzas | HubLean / Backend Core | SAP ERP (PS / MM) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Consulta de Solicitudes en Quiebre** | **A / R** | C | I | **S** (Grilla Filtrable) | - |
| **2. Detección de Brecha de Fondos** | **R** (Reporta Brecha) | C | **A** (Evalúa Inyección) | - | **S** (Saldo SAP) |
| **3. Resolución y Reanudación** | I | **A / R** | **R** (Inyecta Saldo) | **R** (Reintenta Solicitud) | **R** (Libera OC SAP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtrado de Quiebres (DB 336)"]
        start_node(["🟢 Inicio: Acceso a Consulta Quiebres Proveedor"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 336?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de Quiebres por Contratista"]
        load_console --> apply_filters["🔍 Filtrar por Itemplan, Subproyecto o Solicitud OC"]
        apply_filters --> submit_query["👆 Invocar getBandejaQuiebreProveedor"]
        submit_query --> render_grid["📊 Desplegar Grilla de Solicitudes en Quiebre"]
    end

    subgraph S2 ["2. Auditoría de Inconsistencia Presupuestal"]
        render_grid --> inspect_row["👆 Inspeccionar Fila de Solicitud Retenida"]
        inspect_row --> compare_funds["💰 Comparar: Costo Requerido vs Monto Disponible SAP"]
        compare_funds --> identify_pep["📌 Identificar Elemento PEP1 / PEP2 y Motivo de Retención"]
        identify_pep --> report_issue["📢 Escalar Solicitud a Gestor TDP / Control Financiero"]
    end

    report_issue --> end_node(["🔴 Fin: Consulta y Notificación Concluida"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Empresa Colaboradora (EECC)
    participant UI as Consola Web (/getQuiebresProveedor)
    participant Core as Backend HubLean (C_bandeja_presupuesto_oc_capex_eecc)
    participant ModelQuiebre as m_bandeja_presupuesto_oc_capex_eecc
    participant DB as Aurora PostgreSQL (DB)

    Contrata->>UI: 1. Accede a /getQuiebresProveedor
    UI->>Core: 2. GET /getQuiebresProveedor
    Core->>Core: 3. Validar sesión y permiso DB 336
    Core-->>UI: 4. Carga vista restringida a la EECC de la sesión

    Contrata->>UI: 5. Aplica filtros y pulsa Filtrar
    UI->>Core: 6. POST /getBandejaQuiebreProveedor (filtros)
    Core->>ModelQuiebre: 7. getBandejaSolPdtPresupuesto(idEmpresaColab, filtros)
    ModelQuiebre->>DB: 8. SELECT s.*, po.itemplan, sp.subProyectoDesc FROM solicitud_orden_compra s ... WHERE s.estado = 'QUIEBRE'
    DB-->>ModelQuiebre: 9. Dataset de solicitudes detenidas
    Core-->>UI: 10. Despliegue de grilla con montos requeridos, disponibles y PEPs
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getQuiebresProveedor`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Filtro Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda exacta de obra. |
| **Filtro Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de proyecto. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Primario | Texto: "Filtrar" | Recarga la grilla según criterios. |
| **Grilla de Quiebres** | `#tblQuiebres` | Grilla Tabular | Solicitudes en Quiebre | Columnas: `ITEMPLAN`, `PROYECTO`, `SUBPROYECTO`, `EE.CC.`, `SOLICITUD`, `TRANSACCIÓN`, `ESTADO`, `MOTIVO`, `COMENTARIO`, `S/. COSTO TOTAL`, `S/. MONTO DISP. SAP`, `PEP 1`, `PEP 2`, `CESTA`, `ORDEN DE COMPRA`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-QUIEB-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Sin solicitudes en quiebre | `MSG-MAS-QUIEB-002` | Dataset vacío | GESTIÓN DE OBRAS | Mensaje informativo | "No se encontraron solicitudes de OC en quiebre presupuestal." |
| Error en consulta de datos | `MSG-MAS-QUIEB-003` | Error en consulta SQL | ARQUITECTURA / DB | Notificación técnica | "Hubo un error al recuperar la información de quiebres." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda solicitud en quiebre mantiene trazabilidad con su Itemplan y cesta.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** El saldo insuficiente en SAP genera automáticamente el estado de quiebre.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La falta de disponibilidad presupuestal bloquea la emisión de la orden de compra.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro de entrada y salida del estado quiebre en bitácora.
* **`RN-GLO-002` (RBAC):** Las contratas solo visualizan los quiebres de sus propios contratos asignados.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta Especializada para Proveedores:** Visibilidad de causales de retención de pagos y órdenes de compra.
* **Capacidad 2: Comparativa de Disponibilidad Presupuestal:** Exposición del costo solicitado frente al saldo en SAP.
* **Capacidad 3: Transparencia Operativa y Agilidad:** Reducción de reclamos y mejora en la coordinación con Finanzas.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Consulta Exitosa de Quiebres por Contratista:**
  * **Dado que** un usuario de una EECC ingresa a `/getQuiebresProveedor`,
  * **Cuando** aplica el filtro para sus obras,
  * **Entonces** el sistema lista únicamente las órdenes de compra retenidas de su empresa, mostrando el monto faltante y la PEP imputada.

* **Escenario 2: Notificación sin Quiebres:**
  * **Dado que** la contrata no tiene solicitudes retenidas,
  * **Cuando** consulta la bandeja,
  * **Entonces** la grilla muestra mensaje de estado al día sin registros pendientes.
