---
flow_id: "FLUJO-MAS-ADM-PRE-MARGEN-PEP"
name: "Flujo Administrativo: Presupuesto - Margen PEP y Monitoreo de Saldos SAP"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-073"
    - "HU-MAS-074"
    - "HU-MAS-075"
  antecessor_stories:
    - "HU-MAS-ADM-049"
  successor_stories:
    - "HU-MAS-ADM-001"
    - "HU-MAS-ADM-009"
legacy_trace:
  route: "getMargenPep"
  permission_db_id: 323
  controller: "controllers/cf_presupuesto/C_bolsa_margen_pep.php"
  view: "views/vf_presupuesto/v_bolsa_margen_pep.php"
  module_js:
    - "public/js/js_presupuesto/jsBolsaPep.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Margen PEP y Monitoreo de Saldos SAP

> **Identificador:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP`  
> **Propósito Operativo:** Administrar la política de holgura presupuestaria (Margen de Maniobra) y supervisar en tiempo real los saldos financieros sincronizados desde SAP ERP para cada elemento PEP 1 en Más Despliegue. Este flujo permite parametrizar el porcentaje o monto de tolerancia sobre el presupuesto asignado, reclasificar la tipología del PEP y monitorear las métricas financieras (Presupuesto, Gasto Real, Monto Comprometido, Plan Restante, Saldo Disponible y Saldo Proyectado con Margen) para evitar sobregiros y soportar la toma de decisiones al emitir órdenes de compra CAPEX.  
> **Ruta Legacy de Acceso:** `/getMargenPep` (Permiso DB: `323` - *Margen PEP*, Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermana: `/addmargenPep`, `/tipomargenPep`, `/filtroMargen`, `/savePepBolv2`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer y controlar los márgenes de maniobra presupuestaria y contrastar la disponibilidad financiera de los elementos **PEP 1** contra las órdenes de compra proyectadas en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **SUPERVISIÓN MULTIDIMENSIONAL DE SALDOS SAP:**
   * Visualización consolidada de los saldos originados en las transacciones WBS del módulo SAP PS: Presupuesto asignado (`presupuesto`), Gasto real (`real`), Compromisos vigentes (`comprometido`), Plan restante (`planresord`), Saldo disponible en SAP (`disponible`) y Saldo Proyectado (`monto_temporal`).
2. **ASIGNACIÓN DE MARGEN DE MANIOBRA (`/addmargenPep`):**
   * Configuración interactiva del monto o porcentaje de tolerancia financiera (`margen`) sobre la entidad `pep1_margen`, permitiendo que el motor de validación presupuestal admita cotizaciones que superen temporalmente el saldo disponible estricto sin caer de inmediato en quiebre.
3. **CLASIFICACIÓN Y TIPIFICACIÓN DE MARGEN (`/tipomargenPep`):**
   * Asignación del tipo operativo (`tipo`) para aquellos elementos PEP catalogados como `SIN TIPO`, categorizando su ámbito de tolerancia según políticas financieras de Telefónica / Integratel.
4. **FILTRADO Y BÚSQUEDA DINÁMICA (`/filtroMargen`):**
   * Filtro específico por código de PEP 1 o PEP 2 para auditoría focalizada de desviaciones presupuestales.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Móvil Telefónica / Integratel (`idPerfil IN [57, 4, 53]`) | HubLean (Sistema Orquestador) | SAP ERP (Módulo PS / WBS) |
|---|:---:|:---:|:---:|:---:|
| **1. Monitoreo de Saldos WBS SAP** | **A / R** | C | **S** (Valida Permiso DB 323) | **R** (SSOT Saldos PS) |
| **2. Asignación de Margen de Maniobra** | **A / R** | I | **R** (Persiste en pep1_margen) | I |
| **3. Tipificación de Margen PEP** | **A / R** | I | **R** (Actualiza tipo) | I |
| **4. Control Preventivo en OC CAPEX** | I | C | **R** (Aplica Margen en Validación) | I |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Privilegios RBAC"]
        start_node(["🟢 Inicio: Acceso a Consola Margen PEP"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 323?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola: Grilla de Saldos SAP y Margen de Maniobra"]
    end

    subgraph S2 ["2. Operaciones sobre Margen de Maniobra PEP"]
        load_console --> user_action{"❓ ¿Acción Solicitada?"}
        
        user_action -- "Filtrar por PEP" --> apply_filter["🔍 Ingresar PEP1 o PEP2 y Disparar filtroMargen"]
        apply_filter --> reload_grid["🔄 Actualizar Grilla data-table con Coincidencias"]

        user_action -- "Asignar Margen de Maniobra" --> click_add_margen["👆 Clic en Icono Margen (#modalAddMargen / addMargenPep)"]
        click_add_margen --> input_margen["📝 Ingresar Monto de Margen de Maniobra"]
        input_margen --> submit_margen["👆 Confirmar Guardado: Invocar addmargenPep"]
        submit_margen --> persist_margen["⚙️ Actualizar pep1_margen y Recalcular Saldo Proyectado"]

        user_action -- "Tipificar Margen PEP" --> click_tipo_margen["👆 Clic en Icono Tipo Margen (tipoMargenPep)"]
        click_tipo_margen --> select_tipo["📝 Seleccionar Categoría de Margen"]
        select_tipo --> submit_tipo["👆 Confirmar: Invocar tipomargenPep"]
        submit_tipo --> persist_tipo["⚙️ Actualizar Clasificación Operativa de Margen"]
    end

    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
    persist_margen --> reload_grid
    persist_tipo --> reload_grid
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getMargenPep)
    participant Core as Backend HubLean (C_bolsa_margen_pep)
    participant ModelMargen as m_bolsa_margen_pep
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Fase 1: Carga y Consulta de Métricas de Saldos
    Operador->>UI: 1. Accede a /getMargenPep
    UI->>Core: 2. GET /getMargenPep
    Core->>Core: 3. Validar sesión activa (usernameSession)
    Core->>ModelMargen: 4. getPepBolsaList(proyecto, subproyecto, pep1, pep2)
    ModelMargen->>DB: 5. SELECT sobre pep1_margen LEFT JOIN sap_fija, sap_detalle
    DB-->>ModelMargen: 6. Dataset con métricas (presupuesto, real, comprometido, margen)
    ModelMargen-->>Core: 7. Array de objetos estructurados
    Core-->>UI: 8. Renderiza vista v_bolsa_margen_pep con grilla data-table

    Note over Operador,UI: Fase 2: Configuración de Margen de Maniobra (addmargenPep)
    Operador->>UI: 9. Clic en icono "Asignar Margen" (addMargenPep)
    UI->>Operador: 10. Despliega cuadro de diálogo modal para ingreso de monto
    Operador->>UI: 11. Ingresa valor de margen y confirma
    UI->>Core: 12. POST /addmargenPep (idPepBolsa, margen)
    Core->>ModelMargen: 13. addMargen(idPepBolsa, arrayData)
    ModelMargen->>DB: 14. UPDATE pep1_margen SET margen = ? WHERE id = ?
    DB-->>ModelMargen: 15. Confirmación de actualización
    Core-->>UI: 16. JSON { error: 0, msj: "Operación exitosa" }
    UI->>UI: 17. Refresca grilla reflejando el nuevo margen y saldo proyectado
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getMargenPep`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro PEP 1** | `#inputP1` | Input Texto | Formato oficial WBS SAP | Filtra la grilla de márgenes. |
| **Filtro PEP 2** | `#inputP2` | Input Texto | Formato WBS secundario | Filtra posiciones secundarias. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Dispara `filtrarTabla()` invocando `/filtroMargen`. |

### 3.2 Grilla de Saldos y Margen PEP (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ACCIÓN** | `null` | Iconos Acción (`zmdi-bookmark`, `zmdi-assignment`) | Invoca `tipoMargenPep(this)` o `addMargenPep(this)`. |
| **PEP** | `pep1` | Código WBS | Elemento PEP principal registrado en SAP. |
| **PRESUPUESTO** | `presupuesto` | Moneda (2 dec) | Monto asignado en SAP. Si nulo: `"SIN PRESUPUESTO"`. |
| **REAL** | `real` | Moneda (2 dec) | Gasto real devengado en SAP. |
| **COMPROMETIDO** | `comprometido` | Moneda (2 dec) | Compromisos presupuestales vigentes (OCs emitidas). |
| **PLANRES** | `planresord` | Moneda (2 dec) | Plan de orden restante en SAP. |
| **DISPONIBLE** | `disponible` | Moneda (2 dec) | Saldo neto disponible en SAP WBS. |
| **DISPONIBLE PROYECTADO**| `monto_temporal` | Moneda (2 dec) | Saldo proyectado. Si nulo: `"SIN SAP"`. |
| **MARGEN DE MANIOBRA**| `margen` | Moneda (2 dec) | Holgura autorizada. Si nulo: `"SIN MARGEN ASIGNADO"`. |
| **TIPO** | `tipo` | Texto | Categoría de margen (`tipo`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al actualizar margen | `MSG-MAS-MAR-001` | `$idUsuario == null` / Exception | SEGURIDAD / RBAC | Bloqueo AJAX y alerta | "Su sesión ha caducado, actualizar la página." |
| Usuario sin permiso DB 323 | `MSG-MAS-MAR-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para configurar Margen PEP." |
| Falla al actualizar monto de margen | `MSG-MAS-MAR-003` | Error en `m_bolsa_margen_pep` | SISTEMA / HUBLEAN | Notificación de error | "Error al registrar el margen de maniobra." |
| Falla al actualizar tipo de margen | `MSG-MAS-MAR-004` | Error en `tipoMargen` | SISTEMA / HUBLEAN | Notificación de error | "Error al actualizar la categoría del margen PEP." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** El Margen PEP rige exclusivamente para estructuras CAPEX (elementos WBS PEP 1).
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** El saldo disponible proyectado incorpora el margen de maniobra autorizado (`Saldo Proyectado = Saldo Disponible SAP + Margen de Maniobra`). Si una solicitud de OC supera este techo resultante, la transacción es bloqueada y desviada a la Bandeja de Quiebres CAPEX.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal):** El sistema audita la disponibilidad en tiempo real antes de confirmar cualquier emisión o atención de OC.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda asignación o ajuste de margen registra timestamp y usuario ejecutor.
* **`RN-GLO-002` (RBAC):** Requiere sesión activa y permiso DB `323`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Supervisión de Métricas Financieras SAP:** Consulta de estados presupuestales de SAP PS en tiempo real.
* **Capacidad 2: Asignación Interactiva de Margen de Maniobra:** Parametrización del valor de tolerancia para ampliar el cupo de emisión de OCs.
* **Capacidad 3: Clasificación y Tipificación de Margen:** Asignación de tipologías para PEPs sin categoría asignada.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Asignación Exitosa de Margen de Maniobra:**
  * **Dado que** el analista de GETEC tiene permiso `323` y selecciona un PEP 1 en `/getMargenPep`,
  * **Cuando** pulsa el icono de margen, ingresa un monto de tolerancia y confirma,
  * **Entonces** el sistema actualiza el registro en `pep1_margen`, recalcula el saldo proyectado y actualiza la fila en la grilla.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Supervisión de Métricas Financieras SAP** | `HU-MAS-073` | Consola de Consulta y Supervisión de Métricas Financieras y Saldos SAP por PEP | `presupuesto` | Consulta y Visualización / Monitoreo | `04_borradores/HU-MAS-073/` (`Draft`) |
| **Capacidad 2: Asignación Interactiva de Margen de Maniobra** | `HU-MAS-074` | Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-074/` (`Draft`) |
| **Capacidad 3: Clasificación y Tipificación de Margen** | `HU-MAS-075` | Clasificación y Tipificación Operativa de Margen de Maniobra en Elementos PEP | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-075/` (`Draft`) |

