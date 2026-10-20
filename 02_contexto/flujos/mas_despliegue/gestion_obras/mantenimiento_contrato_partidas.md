---
flow_id: "FLUJO-MAS-GES-MANT-CONTRATO"
name: "Flujo de Gestión de Obras: Mantenimiento de Contrato Marco & Partidas SBE"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-014"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-005"
    - "HU-MAS-GES-009"
legacy_trace:
  route: "getMantContrato"
  permission_db_id: 338
  module_parent_id: 54
  controller: "controllers/cf_adm_sbe/C_mant_contrato_partidas.php"
  view: "views/vf_adm_sbe/v_mant_contrato_partidas.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-019"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Mantenimiento de Contrato Marco & Partidas SBE

> **Identificador:** `FLUJO-MAS-GES-MANT-CONTRATO`  
> **Propósito Operativo:** Administrar la consola de consulta, auditoría relacional y desvinculación controlada de partidas asociadas a Contratos Marco Padre en Más Despliegue. Este flujo permite monitorear las partidas activas homologadas por Empresa Colaboradora, Subproyecto, Zona territorial y Contrato Marco Padre, así como ejecutar la eliminación o inactivación atómica de aquellas partidas que ya no forman parte de los acuerdos contractuales vigentes, impidiendo su uso no autorizado en la generación de órdenes de compra.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Mantenimiento Contrato Marco & Partidas* (`/getMantContrato`) | Permiso DB: `338` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Asegurar la vigencia y exactitud del catálogo de partidas contratadas frente a los compromisos legales con las contratas:

1. **CONSULTA FILTRABLE DE PARTIDAS POR CONTRATO MARCO (`/getMantContrato`):**  
   Filtros combinados por: Contrato Marco Padre (`/getComboContratoPadre`), Empresa Colaboradora (Proveedor), Subproyecto y Zona geográfica.
2. **AUDITORÍA DE PARÁMETROS CONTRACTUALES:**  
   Grilla interactiva que expone Número correlativo, Código de Partida, Descripción técnica, Costo unitario, Subproyecto amparado, Proveedor adjudicado, Zona y Contrato Marco rector.
3. **DESVINCULACIÓN / ELIMINACIÓN CONTROLADA DE PARTIDAS (`/deletePartidaSBE`):**  
   Transacción ACID que valida la no existencia de órdenes de compra abiertas consumiendo la partida antes de proceder a su baja en `partida_x_zona_x_empresacolab_x_subproyecto`.
4. **TRAZABILIDAD DE AUDITORÍA CONTRACTUAL:**  
   Registro inmutable del usuario responsable, motivo de desvinculación y timestamp exacto de la operación.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Administrador de Contratos SBE | Gestor de Despliegue (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Monitoreo de Partidas** | **A / R** | C | I | **S** (Grilla Relacional) |
| **2. Evaluación de Vigencia Contractual** | **A / R** | C | I | - |
| **3. Desvinculación de Partidas** | **A / R** | C | I | **R** (Transacción ACID) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtrado de Partidas por Contrato (DB 338)"]
        start_node(["🟢 Inicio: Acceso a Mantenimiento Contrato & Partidas"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 338?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_console["📋 Cargar Consola de Mantenimiento de Contratos"]
        load_console --> apply_filters["🔍 Filtrar por Contrato Marco, Proveedor, Subproyecto, Zona"]
        apply_filters --> render_grid["📊 Desplegar Grilla de Partidas Contractuales"]
    end

    subgraph S2 ["2. Operación de Desvinculación de Partida"]
        render_grid --> select_del["👆 Clic en Icono Eliminar Partida sobre una Fila"]
        select_del --> confirm_del_modal["📋 Modal Confirmación: ¿Desea eliminar la partida del contrato?"]
        confirm_del_modal --> submit_del["👆 Confirmar Eliminación (deletePartidaSBE)"]
        
        submit_del --> check_open_pos{"❓ ¿Partida en Uso por POs Activas Pendientes?"}
        check_open_pos -- "Sí: En Uso" --> alert_in_use["⚠️ Bloqueo: La partida está siendo consumida por obras en proceso"]
        alert_in_use --> render_grid

        check_open_pos -- "No: Libre" --> begin_tx["⚙️ Iniciar Transacción ACID"]
    end

    subgraph S3 ["3. Persistencia y Actualización"]
        begin_tx --> delete_assoc["📝 DELETE/UPDATE partida_x_zona_x_empresacolab_x_subproyecto"]
        delete_assoc --> log_del["📝 INSERT en log de auditoría contractual"]
        log_del --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Partida desvinculada exitosamente'"]
        notify_ok --> reload_table["🔄 Refrescar Grilla"]
        reload_table --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Administrador de Contratos SBE
    participant UI as Consola Web (/getMantContrato)
    participant Core as Backend HubLean (C_mant_contrato_partidas)
    participant ModelSBE as m_adm_sbe
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getMantContrato
    UI->>Core: 2. GET /getMantContrato
    Core->>Core: 3. Validar sesión y permiso DB 338
    Core-->>UI: 4. Carga vista con grilla data-table de partidas

    Operador->>UI: 5. Clic en "Eliminar" sobre una partida
    UI->>Core: 6. POST /deletePartidaSBE (codigo, costo, idContrato, idEECC, idSubProyecto, idZona)
    Core->>ModelSBE: 7. getCountPartidaSBE(params)
    ModelSBE->>DB: 8. SELECT COUNT(1) FROM partida_x_zona_x_empresacolab_x_subproyecto WHERE ...
    DB-->>ModelSBE: 9. Conteo de existencia
    Core->>DB: 10. BEGIN TRANSACTION
    Core->>ModelSBE: 11. deletePartidaSBE(params)
    ModelSBE->>DB: 12. DELETE FROM partida_x_zona_x_empresacolab_x_subproyecto WHERE ...
    Core->>DB: 13. COMMIT
    Core-->>UI: 14. JSON { error: 0, msj: "Partida eliminada con éxito" }
    UI->>UI: 15. Refresca la tabla dinámicamente
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getMantContrato`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Contrato Marco Padre** | `#selectContratoMarco` | Select Dropdown | Catálogo `contrato_padre` | Opcional. Filtro por marco legal. |
| **Proveedor / EECC** | `#selectProveedor` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contrata asignada. |
| **Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de obra. |
| **Zona** | `#selectZona` | Select Dropdown | Catálogo `zona` | Opcional. Demarcación territorial. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Recarga la grilla según criterios. |
| **Grilla de Partidas** | `#data-table` | Grilla Tabular | Registros activos | Columnas: `NRO`, `CODIGO`, `PARTIDA`, `COSTO`, `SUBPROYECTO`, `PROVEEDOR`, `ZONA`, `CONTRATO MARCO`, `ACCIÓN`. |
| **Botón Eliminar Fila** | `.btnDeletePartida` | Botón Peligro en Fila | Atributos `data-*` | Invoca `/deletePartidaSBE`. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-MNTCT-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Código de partida no recibido | `MSG-MAS-MNTCT-002` | `empty($codigo)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Hubo un error al recibir el codigo de partida!!" |
| Contrato marco no recibido | `MSG-MAS-MNTCT-003` | `empty($idContrato)` | CONTRATOS | Bloqueo preventivo | "Hubo un error al recibir el contrato marco!!" |
| Proveedor no recibido | `MSG-MAS-MNTCT-004` | `empty($idEmpresaColab)`| CONTRATOS | Bloqueo preventivo | "Hubo un error al recibir el proveedor!!" |
| Error en transacción de eliminación| `MSG-MAS-MNTCT-005` | Error en DELETE SQL | ARQUITECTURA / DB | Rollback | "Hubo un error al desvincular la partida del contrato." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda partida eliminada deja de estar disponible para futuras órdenes de compra.
* **`RN-MAS-019` (Validación de Baremo y Tarifas):** La relación partida-contrato gobierna los precios unitarios válidos.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La administración de partidas debe reflejar exactamente los anexos contractuales vigentes.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en bitácora de desvinculación.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `338`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Monitoreo Granular de Partidas por Contrato:** Exploración de combinatorias autorizadas.
* **Capacidad 2: Desvinculación Segura sin Corrupción:** Supresión atómica con control de integridad referencial.
* **Capacidad 3: Trazabilidad y Seguridad Contractual:** Blindaje ante emisiones indebidas de órdenes de compra.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Desvinculación Exitosa de Partida:**
  * **Dado que** un administrador ubica una partida obsoleta en `/getMantContrato`,
  * **Cuando** pulsa "Eliminar" y confirma la operación,
  * **Entonces** el sistema elimina el registro de `partida_x_zona_x_empresacolab_x_subproyecto` y remueve la fila de la vista.

* **Escenario 2: Bloqueo por Parámetros Incompletos:**
  * **Dado que** la petición de baja no incluye el identificador de contrato o de proveedor,
  * **Cuando** se envía la solicitud,
  * **Entonces** el sistema rechaza la operación con el mensaje correspondiente (`MSG-MAS-MNTCT-003`).
