---
flow_id: "FLUJO-MAS-GES-REEMBOLSO-LICENCIA"
name: "Flujo de Gestión de Obras: Validación de Reembolsos de Licencias Municipales"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-001"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-010"
legacy_trace:
  route: "getBandejaReembolsoLicenciaMovil"
  permission_db_id: 331
  module_parent_id: 54
  controller: "controllers/cf_certificacion/C_reembolso_licencia.php"
  view: "views/vf_certificacion/v_reembolso_licencia.php"
  module_js:
    - "public/js/js_certificacion/jsReembolsoLicencia.js"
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

# Flujo de Gestión de Obras: Validación de Reembolsos de Licencias Municipales

> **Identificador:** `FLUJO-MAS-GES-REEMBOLSO-LICENCIA`  
> **Propósito Operativo:** Administrar la bandeja de control, auditoría documental y aprobación de reembolsos financieros solicitados por las Empresas Colaboradoras (EECC) por concepto de pagos de licencias municipales y permisos ante entidades públicas en proyectos de Más Despliegue. Este flujo gobierna la validación técnica de comprobantes de pago, la actualización de la entidad de licencia de la obra y la habilitación de la emisión de la Orden de Compra (OC) OPEX de reembolso correspondiente.  
> **Ruta Legacy de Acceso:** Menú Principal -> Gestión Integral -> *Validación Reembolsos* (`/getBandejaReembolsoLicenciaMovil`) | Permiso DB: `331` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar la transparencia y control financiero sobre los pagos efectuados por contratas para tramitaciones de obras ante municipios y entidades públicas:

1. **CONSULTA DE EXPEDIENTES CON REEMBOLSO (`/getBandejaReembolsoLicenciaMovil`, `/filtrarBandejaReembolsoLicencia`):**  
   Grilla interactiva filtrable por Itemplan, Subproyecto, EECC, Estado de Reembolso (`PENDIENTE`, `VALIDADO`, `RECHAZADO`) y fechas.
2. **AUDITORÍA DE ENTIDADES Y COMPROBANTES (`/openModalEntidadesReembolso`):**  
   Despliegue del modal de detalle de entidades municipales asociadas al Itemplan (`itemplan_estacion_licencia_det`), visualizando número de comprobante, fecha de emisión, entidad emisora y monto abonado por la contrata.
3. **VALIDACIÓN Y APROBACIÓN DE REEMBOLSO (`/validarEntidadReembolso`):**  
   Aprobación atómica de las entidades seleccionadas mediante transacción ACID, actualizando el flag de reembolso (`flg_valida_reembolso = 1`), actualizando la situación en `planobra` y generando la trazabilidad inmutable en bitácora.
4. **INTEGRACIÓN CON SOLICITUD DE OC OPEX:**  
   Una vez validado el reembolso, el sistema vincula el monto aprobado para que pueda ser absorbido por la bolsa de presupuesto OPEX asignada a la obra.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista de Certificación / Reembolsos | Supervisor Técnico (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core | SAP ERP (OPEX) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Filtrado de Solicitudes** | **A / R** | C | I | **S** (Filtro Grilla) | - |
| **2. Revisión de Entidades y Comprobantes** | **A / R** | C | **R** (Acredita Pago) | **S** (Modal Entidades) | - |
| **3. Validación / Rechazo de Reembolso** | **A / R** | C | I | **R** (Transacción ACID) | I |
| **4. Habilitación de Solicitud de OC OPEX** | **A / R** | C | I | **R** (Actualiza Flg) | **R** (Crea Solped/OC) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación de Permisos (DB 331)"]
        start_node(["🟢 Inicio: Acceso a Validación Reembolsos"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 331?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_bandeja["📋 Cargar Bandeja de Reembolsos de Licencias"]
    end

    subgraph S2 ["2. Auditoría y Validación de Comprobantes"]
        load_bandeja --> apply_filters["🔍 Aplicar Filtros: Itemplan, EECC, Subproyecto, Estado"]
        apply_filters --> view_grid["📊 Desplegar Grilla de Solicitudes de Reembolso"]
        view_grid --> select_item["👆 Clic en 'Auditar Entidades': Invocar openModalEntidadesReembolso"]
        select_item --> render_modal["📋 Modal: Mostrar Lista de Entidades, Nro Comprobante y Montos"]
        
        render_modal --> eval_reembolso{"❓ ¿Comprobante Válido y Sustentado?"}
        eval_reembolso -- "No" --> reject_action["⚠️ Rechazar Entidad: Ingresar Observación y Guardar"]
        eval_reembolso -- "Sí" --> check_selection{"❓ ¿Al menos una entidad marcada?"}
        
        check_selection -- "No" --> alert_selection["⚠️ Alerta: Debe seleccionar por lo menos una entidad"]
        alert_selection --> render_modal
        
        check_selection -- "Sí" --> confirm_validation["👆 Confirmar Validación: Invocar validarEntidadReembolso"]
    end

    subgraph S3 ["3. Persistencia Transaccional y Habilitación"]
        confirm_validation --> begin_tx["⚙️ Iniciar Transacción ACID"]
        begin_tx --> upd_licencia["📝 Actualizar itemplan_estacion_licencia_det: flg_valida = 1"]
        upd_licencia --> upd_planobra["📝 Actualizar planobra: Estado Reembolso Validado"]
        upd_planobra --> insert_log["📝 Registrar Log de Trazabilidad"]
        insert_log --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Se validó el reembolso exitosamente'"]
        notify_ok --> reload_grid["🔄 Refrescar Grilla"]
        reload_grid --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista de Reembolsos
    participant UI as Consola Web (/getBandejaReembolsoLicenciaMovil)
    participant Core as Backend HubLean (C_reembolso_licencia)
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /getBandejaReembolsoLicenciaMovil
    UI->>Core: 2. GET /getBandejaReembolsoLicenciaMovil
    Core->>Core: 3. Validar sesión y permiso DB 331
    Core->>ModelUtils: 4. getEstadoReembolsoAll()
    ModelUtils->>DB: 5. SELECT * FROM estado_reembolso
    DB-->>ModelUtils: 6. Catálogo de estados
    Core-->>UI: 7. Renderiza v_reembolso_licencia con filtros y tabla vacía/inicial

    Operador->>UI: 8. Clic en "Ver Entidades" sobre un Itemplan
    UI->>Core: 9. POST /openModalEntidadesReembolso (itemplan)
    Core->>ModelUtils: 10. getDetalleReembolso(itemplan)
    ModelUtils->>DB: 11. SELECT * FROM itemplan_estacion_licencia_det WHERE itemplan = ?
    DB-->>ModelUtils: 12. Registros de licencias y comprobantes
    Core-->>UI: 13. Retorna modal con grilla de entidades y checkboxes

    Operador->>UI: 14. Marca entidades aprobadas y hace clic en "Validar Reembolso"
    UI->>Core: 15. POST /validarEntidadReembolso (itemplan, arrayDataJson)
    Core->>Core: 16. Validar arrayDataJson no vacío
    Core->>DB: 17. BEGIN TRANSACTION
    Core->>ModelUtils: 18. updateFlgValidaReembolsoLicencia(dataUpdate)
    ModelUtils->>DB: 19. UPDATE itemplan_estacion_licencia_det SET flg_valida_reembolso = 1 WHERE ...
    Core->>ModelUtils: 20. simpleUpdatePlanObra(itemplan, dataPlanobra)
    ModelUtils->>DB: 21. UPDATE planobra SET idEstadoReembolso = 2 WHERE itemplan = ?
    Core->>DB: 22. COMMIT
    Core-->>UI: 23. JSON { error: 0, msj: "Se validó correctamente." }
    UI->>UI: 24. Cierra modal y refresca grilla principal
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getBandejaReembolsoLicenciaMovil`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda exacta de obra. |
| **Filtro Subproyecto** | `#selectSubProy` | Select Dropdown | Catálogo `subproyecto` | Opcional. Filtra por tipología de proyecto. |
| **Filtro EECC** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contrata responsable. |
| **Filtro Estado Reembolso** | `#selectEstadoReembolso` | Select Dropdown | Catálogo `estado_reembolso` | `PENDIENTE`, `VALIDADO`, `RECHAZADO`. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Invoca `/filtrarBandejaReembolsoLicencia`. |
| **Grilla de Solicitudes** | `#data-table` | Grilla Tabular | Dataset de obras con reembolso | Columnas: `ITEMPLAN`, `SUBPROYECTO`, `EECC`, `ZONA`, `MONTO REEMBOLSO`, `ESTADO`, `ACCIÓN`. |

### 3.2 Modal de Entidades y Comprobantes de Reembolso
| Control UI | Selector DOM / ID | Tipo Funcional | Regla / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Checkbox Entidad** | `.chkEntidad` | Checkbox | Entidad de Licencia | Selección múltiple de comprobantes aprobados. |
| **Nro Comprobante** | `.txtNroComprobante` | Texto | Alfanumérico | Lectura/auditoría del documento tributario presentado. |
| **Monto Reembolso** | `.txtMonto` | Numérico Decimal | Moneda Nacional (S/.) | Importe a reembolsar a la contrata. |
| **Botón Validar** | `#btnValidarReembolso` | Botón Primario | Acción: Validar | Valida que al menos un checkbox esté seleccionado. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-REEM-001` | `$idPersonaSession == null` | SEGURIDAD / RBAC | Redirección inmediata a login | "Su sesión ha expirado, ingrese nuevamente." |
| No seleccionó ninguna entidad para validar | `MSG-MAS-REEM-002` | `count($arrayDataJson) == 0` | CERTIFICACIÓN / REEMBOLSOS | Bloqueo preventivo de guardado | "Debe seleccionar por lo menos una entidad, verificar." |
| Itemplan no encontrado o inválido | `MSG-MAS-REEM-003` | `empty($itemplan)` | CERTIFICACIÓN / REEMBOLSOS | Notificación de error | "No se encuentra el itemplan, verificar." |
| Error en actualización de base de datos | `MSG-MAS-REEM-004` | Error en transacción SQL | ARQUITECTURA / DB | Rollback transaccional | "Hubo un error al validar el reembolso, inténtelo de nuevo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda solicitud de reembolso debe estar asociada a un Itemplan existente y activo.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX):** Los reembolsos de licencias se computan como gasto operativo (OPEX) y requieren disponibilidad en la bolsa correspondiente.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La contrata solicitante debe tener contrato marco vigente para la liquidación de conceptos reembolsables.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda aprobación de reembolso registra la persona y timestamp exacto.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `331`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Consulta y Filtro de Expedientes Reembolsables:** Visibilidad ejecutiva de solicitudes por estado.
* **Capacidad 2: Auditoría Documental de Comprobantes:** Inspección de entidades y montos presentados por la contrata.
* **Capacidad 3: Aprobación Transaccional y Enrutamiento OPEX:** Validación atómica que habilita la gestión de la orden de compra.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Validación Exitosa de Reembolso:**
  * **Dado que** un analista de reembolsos ingresa a `/getBandejaReembolsoLicenciaMovil` y abre el modal de un Itemplan con entidades pendientes,
  * **Cuando** selecciona una o más entidades con comprobante conforme y pulsa "Validar Reembolso",
  * **Entonces** el sistema actualiza `itemplan_estacion_licencia_det` con `flg_valida_reembolso = 1`, actualiza el estado en `planobra` a `VALIDADO`, registra la auditoría y refresca la grilla con éxito.

* **Escenario 2: Intento de Validación sin Entidades Marcadas:**
  * **Dado que** el operador visualiza el modal de entidades de un Itemplan,
  * **Cuando** hace clic en "Validar Reembolso" sin haber seleccionado ningún checkbox,
  * **Entonces** el sistema bloquea el envío y emite el mensaje literal: `"Debe seleccionar por lo menos una entidad, verificar."` (`MSG-MAS-REEM-002`).
