---
id: HU-MAS-037
title: "Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-010"
  - "HU-MAS-021"
successor_stories:
  - "HU-MAS-038"
  - "HU-MAS-039"
  - "HU-MAS-040"
  - "HU-MAS-041"
  - "HU-MAS-042"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/getBandejaSolPdtPptRobot"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Angular Material Data Tables)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-037 -- Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre CAPEX con Segmentación B2B y Análisis de Déficit SAP

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\rightarrow$ `/getBandejaSolPdtPptRobot`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la consola unificada de monitoreo, consulta y filtrado multicriterio de solicitudes de **Orden de Compra CAPEX** (Creación, Edición y Certificación) que han sido detenidas por insuficiencia de fondos presupuestales en sus estructuras PEP 1 o PEP 2 de SAP (`RN-MAS-022`), por falta de sustentos documentales o por excesos en umbrales de tolerancia de adendas. Provee a los Analistas de GETEC y Supervisores de Finanzas CAPEX una cuadrícula operativa detallada con 25 columnas de auditoría financiera, visualización del saldo temporal disponible en SAP, cálculo en tiempo real del costo requerido frente al déficit presupuestal y segmentación por Gerencia, Promotor y Responsable con soporte para políticas de aislamiento B2B (`RN-MAS-010`). La bandeja actúa como orquestador central para la priorización y despacho de acciones de regularización (`HU-MAS-038` a `HU-MAS-042`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Supervisor de Finanzas CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`).
* **Quiero:** Consultar y filtrar las solicitudes de compra CAPEX en estado de quiebre presupuestal por Gerencia, Promotor y Responsable, analizando en una grilla de auditoría el costo requerido, el saldo SAP disponible y los motivos de excepción.
* **Para:** Diagnosticar oportunamente el déficit presupuestal en las estructuras PEP 1 y PEP 2 de SAP ERP, identificar quiebres documentales o discrepancias porcentuales y priorizar los expedientes para su regularización financiera o retorno operativo con plena trazabilidad institucional (`RN-MAS-010`, `RN-MAS-022`, `RN-MAS-024`, `RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Gestión y dictamen financiero de solicitudes en quiebre.
  * `ROLE_SUPERVISOR_FINANZAS`: Aprobación y autorizaciones de regularización CAPEX.
  * `ROLE_GESTOR_INTEGRATEL`: Consulta y seguimiento operativo (solo lectura).
* **Scope OAuth2:** `mas_despliegue:quiebres_capex:read`
* **Claims Evaluados (ABAC):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`
  * `custom:b2b_access`: Si el usuario posee el perfil `VIEW_ONLY_B2B`, el selector `cboFiltroPromotor` se fija automáticamente en el promotor B2B asignado y se deshabilita. Si posee `VIEW_ALL_DATA_EXCEPT_B2B`, se excluyen del selector todos los promotores B2B.

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Ingreso y Gobernanza de Acceso"]
        start_node(["🟢 Inicio: Acceso a Bandeja de Quiebres CAPEX"]) --> check_auth{"¿Scope quiebres_capex:read?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden: MSG-MAS-QBR-002"]
        check_auth -- "Sí" --> check_b2b{"¿Perfil B2B evaluado?"}
        check_b2b -- "VIEW_ONLY_B2B" --> lock_b2b["🔒 Fijar y bloquear cboFiltroPromotor en B2B"]
        check_b2b -- "EXCEPT_B2B" --> exclude_b2b["🚫 Excluir promotores B2B del catálogo"]
        check_b2b -- "Acceso Global" --> init_filters["📋 Cargar Catálogos de Filtro"]
    end

    subgraph S2 ["2. Filtrado y Consulta Asíncrona"]
        lock_b2b --> apply_filters["📝 Operador parametriza Gerencia / Promotor / Responsable"]
        exclude_b2b --> apply_filters
        init_filters --> apply_filters
        apply_filters --> click_search["👆 Clic en btnMostrarBandeja"]
        click_search --> show_spn["⏳ Activar spnCargandoBandeja"]
        show_spn --> query_backend["⚙️ Consultar Solicitudes con flg_presupuesto_oc IN (1,2)"]
    end

    subgraph S3 ["3. Renderizado y Acciones Contextuales"]
        query_backend --> check_results{"¿Existen registros coincidentes?"}
        check_results -- "No" --> show_empty["ℹ️ MSG-MAS-ERR-001: Sin registros en quiebre"]
        check_results -- "Sí" --> render_grid["📊 Renderizar tblSolicitudesQuiebreCapex (25 columnas)"]
        render_grid --> highlight_sap["💡 Resaltar Saldos SAP en Verde y Costo Requerido"]
        highlight_sap --> enable_actions["⚡ Habilitar Iconos Contextuales: Liberar, Regularizar, Rollback"]
        enable_actions --> end_node(["🔴 Fin: Bandeja de Quiebres CAPEX Activa"])
        show_empty --> end_node
        err_403 --> end_node
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La bandeja gestiona exclusivamente obras bajo fondos de capital (CAPEX) estructuradas en PEP 1 y PEP 2, excluyendo imputaciones CECO.
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1):** El estado de quiebre se sustenta cuando $\text{Costo Requerido} > \text{Saldo Disponible SAP}$, exponiendo la brecha deficitaria.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Ausencia de Quiebres):** Las obras en quiebre mantienen bloqueada su transición a estados posteriores hasta su dictamen en esta bandeja.
* **`RN-MAS-028` (Bifurcación de Solicitudes y Derivación a Quiebres):** Todo expediente en pausa por déficit se concentra en esta consola para resolución de GETEC.
* **`RN-GLO-001` y `RN-GLO-002`:** Integridad en el ciclo de vida del Itemplan y control estricto de autenticación RBAC/JWT.

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Consulta Exitosa de Solicitudes en Quiebre CAPEX (Happy Path)
* **Dado que** el analista de GETEC con scope `mas_despliegue:quiebres_capex:read` accede a la consola de quiebres,
* **Cuando** presiona el botón `btnMostrarBandeja` sin seleccionar filtros restrictivos,
* **Entonces** el sistema consulta las solicitudes de compra asociadas a obras con `flg_presupuesto_oc IN (1,2)` bajo modalidad CAPEX,
* **Y** despliega en `tblSolicitudesQuiebreCapex` las 25 columnas de auditoría financiera,
* **Y** resalta el saldo disponible de SAP en verde, calculando la diferencia contra el costo requerido,
* **Y** emite la notificación `"Bandeja de solicitudes en quiebre CAPEX consultada exitosamente. Se encontraron {total} registros."` (`MSG-MAS-SUC-037`).

### Escenario 2: Restricción Automática para Perfil B2B
* **Dado que** el usuario autenticado posee el atributo ABAC `custom:b2b_access == "VIEW_ONLY_B2B"`,
* **Cuando** se inicializa la interfaz de la bandeja,
* **Entonces** el selector `cboFiltroPromotor` se fija automáticamente en el promotor B2B asignado,
* **Y** queda bloqueado en modo solo lectura, impidiendo la selección de proyectos masivos o residenciales.

### Escenario 3: Consulta sin Registros Coincidentes
* **Dado que** el usuario aplica filtros por una Gerencia y Promotor que no registran obras en quiebre,
* **Cuando** pulsa `btnMostrarBandeja`,
* **Entonces** el sistema retorna una lista vacía,
* **Y** muestra el mensaje `"No se encontraron registros de solicitudes en quiebre para los criterios seleccionados."` (`MSG-MAS-ERR-001`).

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contratos de API REST (OpenAPI 3.0)
* **GET `/api/v1/mas-despliegue/orden-compra/capex/quiebres`:**
  * **Parámetros Query:** `gerencia` (opcional), `idPromotor` (opcional), `idUsuarioResponsable` (opcional), `page`, `size`, `sort`.
  * **Headers:** `Authorization: Bearer <JWT>`
  * **Respuestas:**
    * `200 OK`: `Page<SolicitudQuiebreCapexResponse>` con metadatos de paginación y lista de 25 campos.
    * `403 FORBIDDEN`: Acceso denegado por falta de scope o permisos.
* **GET `/api/v1/mas-despliegue/orden-compra/capex/quiebres/filtros`:**
  * Retorna los catálogos activos para los selectores de Gerencia, Promotor y Responsables.

### 4.2 Query de Conciliación en Amazon Aurora PostgreSQL
```sql
SELECT 
    po.itemplan,
    po.id_proyecto,
    p.nombre_proyecto,
    sp.nombre_subproyecto,
    po.id_estado_obra,
    e.nombre_empresa_colaboradora AS eecc,
    soc.codigo_solicitud,
    soc.tipo_solicitud,
    soc.id_estado AS estado_solicitud,
    po.costo_unitario_mo AS costo_total_mo,
    soc.ultimo_costo_oc,
    (po.costo_unitario_mo - COALESCE(soc.ultimo_costo_oc, 0)) AS costo_requerido,
    sap.monto_temporal AS monto_disponible_sap,
    po.pep1,
    po.pep2,
    po.cesta,
    po.orden_compra,
    po.id_motivo_quiebre,
    mq.descripcion AS motivo_quiebre_desc,
    po.comentario_quiebre,
    po.usuario_rechazo AS usuario_quiebre,
    po.fecha_rechazo AS fecha_quiebre,
    po.id_responsable,
    resp.nombre_completo AS responsable_desc,
    prom.nombre_promotor
FROM planobra po
INNER JOIN itemplan_solicitud_orden_compra soc ON po.itemplan = soc.itemplan
INNER JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
INNER JOIN proyecto p ON sp.id_proyecto = p.id_proyecto
INNER JOIN empresa_colaboradora e ON po.id_empresa_colaboradora = e.id_empresa_colaboradora
LEFT JOIN sap_detalle sap ON po.pep1 = sap.pep1
LEFT JOIN motivo_quiebre_capex mq ON po.id_motivo_quiebre = mq.id_motivo_quiebre
LEFT JOIN usuario resp ON po.id_responsable = resp.id_usuario
LEFT JOIN promotor prom ON po.id_promotor = prom.id_promotor
WHERE po.flg_presupuesto_oc IN (1, 2)
  AND sp.tipo_presupuesto = 'CAPEX'
  AND (:gerencia IS NULL OR po.id_gerencia = :gerencia)
  AND (:idPromotor IS NULL OR po.id_promotor = :idPromotor)
  AND (:idResponsable IS NULL OR po.id_responsable = :idResponsable)
ORDER BY po.fecha_rechazo DESC;
```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-037/HU-MAS-037-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-037/HU-MAS-037-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-037/HU-MAS-037-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-037/HU-MAS-037-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-037/HU-MAS-037-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-037/HU-MAS-037-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)
* **Matriz de Operaciones:** Fila 38 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

