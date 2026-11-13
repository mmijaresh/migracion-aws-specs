---
id: HU-MAS-038
title: "Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
successor_stories:
  - "HU-MAS-039"
  - "HU-MAS-040"
  - "HU-MAS-041"
  - "HU-MAS-042"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/liberarSolicitudRobotRPA"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialogs)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-038 -- Dictamen de Liberación Presupuestal y Reasignación de PEP 1 en Solicitudes de OC CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\rightarrow$ `/liberarSolicitudRobotRPA`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad transaccional para dictaminar la liberación financiera de solicitudes de **Orden de Compra CAPEX** retenidas en la Bandeja de Quiebres Presupuestales en Más Despliegue. Permite a los Analistas de GETEC y Supervisores Financieros evaluar la inyección de fondos en SAP ERP y ejecutar dos modalidades resolutivas: **(a) Liberación manteniendo la PEP original** tras confirmarse saldo disponible en SAP, o **(b) Reasignación de PEP 1** ingresando una nueva clave presupuestal con saldo suficiente, la cual autoderiva la PEP 2 base correlativa (`{newPep1}-001`) (`RN-MAS-010`). La operación limpia la marca de quiebre en la obra, restablece la tramitación de la orden de compra y, si existen solicitudes de edición vinculadas a una certificación en espera, promueve automáticamente dicha certificación al estado `PENDIENTE` (`RN-MAS-008`, `RN-MAS-024`), evitando demoras en el pago a contratistas.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Abrir el modal de liberación sobre una solicitud en quiebre, elegir entre liberar manteniendo la PEP actual o reasignar una nueva PEP 1 amparada por presupuesto en SAP, y confirmar el dictamen.
* **Para:** Restablecer la continuidad operativa de la orden de compra en el ERP SAP, garantizar la correcta imputación financiera del gasto de capital (`RN-MAS-010`, `RN-MAS-022`) y promover automáticamente los expedientes de certificación vinculados para no retrasar la liquidación a contratistas (`RN-MAS-008`, `RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Evaluación y dictamen de liberación de quiebre presupuestal.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Aprobación financiera y reasignación de PEPs.
* **Scope OAuth2:** `mas_despliegue:quiebres_capex:liberar`
* **Claims Evaluados (ABAC):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`
  * `custom:approval_level >= 2`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Solicitud"]
        start_node(["🟢 Inicio: Clic en icnAccionLiberar"]) --> check_auth{"¿Scope quiebres_capex:liberar?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden"]
        check_auth -- "Sí" --> open_modal["🪟 Abrir Diálogo Modal mdlLiberarSolicitud"]
        open_modal --> show_summary["📋 Presentar Resumen: Itemplan, Solicitud y Costo"]
    end

    subgraph S2 ["2. Selección de Modalidad y Captura"]
        show_summary --> user_choice{"Selección en rdoModalidadLiberar"}
        user_choice -- "LIBERAR (Opción P)" --> opt_keep["🔘 Mantener PEP Actual"]
        user_choice -- "CAMBIAR PEP (Opción S)" --> opt_change["🔘 Desplegar pnlNuevaPep1"]
        opt_change --> input_pep["📝 Ingresar nueva PEP 1 en txtNuevaPep1 (Máscara P-0000...)"]
        opt_keep --> click_confirm["👆 Clic en btnAceptarLiberar"]
        input_pep --> click_confirm
    end

    subgraph S3 ["3. Validación y Persistencia Atómica"]
        click_confirm --> validate_form{"¿Formulario Válido?"}
        validate_form -- "No (Sin opción / PEP vacía)" --> show_val_err["⚠️ Alerta MSG-MAS-QBR-003 / MSG-MAS-QBR-004"]
        show_val_err --> user_choice
        validate_form -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica (@Transactional)"]
        start_tx --> update_pep{"¿Cambio de PEP solicitado?"}
        update_pep -- "Sí" --> apply_pep["📝 Actualizar PEP 1 y autoderivar PEP 2 (-001) en planobra"]
        update_pep -- "No" --> clear_flg["📝 Limpiar flg_presupuesto_oc = NULL en planobra"]
        apply_pep --> clear_flg
        clear_flg --> check_sync{"¿Existe Certificación Acoplada (RN-MAS-008)?"}
        check_sync -- "Sí" --> promote_cert["📝 Promover Solicitud de Certificación a PENDIENTE (1)"]
        check_sync -- "No" --> log_audit["🔒 Registrar Auditoría en log_auditoria_transaccional"]
        promote_cert --> log_audit
        log_audit --> commit_tx["✅ Commit Transaccional y Cierre de Modal"]
        commit_tx --> show_toast["🔔 Notificación MSG-MAS-SUC-038: Liberación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Grilla y Remover de Quiebres"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud Liberada en Proceso Regular"])
        err_403 --> end_node
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-008` (Sincronización entre Edición de OC y Certificación):** Si la obra en quiebre registra solicitudes de edición concurrentes acopladas a una certificación en espera, la liberación promueve automáticamente la solicitud de certificación a estado `PENDIENTE` (`id_estado = 1`).
* **`RN-MAS-010` (Imputación Condicional y Excluyente OPEX vs CAPEX):** La reasignación opera exclusivamente sobre estructuras PEP 1 de inversión y deriva automáticamente la PEP 2 base (`{newPep1}-001`).
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal PEP 1):** Toda reasignación de PEP 1 debe amparar el costo requerido de la orden mediante balance en SAP ERP.
* **`RN-MAS-024` (Unicidad de Orden de Compra y Ausencia de Quiebres):** La confirmación exitosa limpia la bandera de quiebre de la obra (`flg_presupuesto_oc = NULL`).
* **`RN-GLO-001` y `RN-GLO-002`:** Registro inmutable en bitácora de auditoría y protección RBAC/JWT.

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Liberación Exitosa con Reasignación de PEP 1 (Happy Path)
* **Dado que** la solicitud `"SOL-2026-00458"` de la obra `"2601004589"` está en quiebre presupuestal,
* **Y** el analista de GETEC con scope `mas_despliegue:quiebres_capex:liberar` abre el modal `mdlLiberarSolicitud`,
* **Cuando** selecciona la opción `"CAMBIAR PEP"`,
* **E** ingresa la nueva PEP 1 `"P-2026-01-1002-00001"` con formato válido en `txtNuevaPep1`,
* **Y** presiona el botón `btnAceptarLiberar`,
* **Entonces** el sistema actualiza la PEP 1 a `"P-2026-01-1002-00001"` y autoderiva la PEP 2 como `"P-2026-01-1002-00001-001"`,
* **Y** limpia la bandera `flg_presupuesto_oc` de la obra,
* **Y** registra la auditoría inmutable de tipo `"LIBERAR Y CAMBIAR PEP"`,
* **Y** muestra la notificación oficial `"La solicitud SOL-2026-00458 de la obra 2601004589 ha sido liberada exitosamente."` (`MSG-MAS-SUC-038`),
* **Y** remueve la fila de la bandeja de quiebres.

### Escenario 2: Liberación de Edición de OC que Promueve Certificación Vinculada
* **Dado que** una obra en quiebre registra una solicitud de edición y cuenta con una solicitud de certificación vinculada en espera,
* **Cuando** el analista dictamina la liberación de la solicitud de quiebre,
* **Entonces** el sistema ejecuta la regla `RN-MAS-008`,
* **Y** actualiza de forma atómica el estado de la solicitud de certificación a `"PENDIENTE"`,
* **Y** registra la promoción en la bitácora histórica.

### Escenario 3: Bloqueo por PEP 1 Incompleta o Vacía
* **Dado que** el analista selecciona la opción `"CAMBIAR PEP"` en el modal de liberación,
* **Cuando** intenta confirmar la operación sin ingresar datos en `txtNuevaPep1`,
* **Entonces** el sistema bloquea el envío y muestra la advertencia `"Debe ingresar una pep1 para guardar."` (`MSG-MAS-QBR-004`).

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **POST `/api/v1/mas-despliegue/orden-compra/capex/quiebre/liberar`:**
  * **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
  * **Payload Request:**
    ```json
    {
      "codigoSolicitud": "SOL-2026-00458",
      "itemplan": "2601004589",
      "accion": "S",
      "newPep1": "P-2026-01-1002-00001"
    }
    ```
  * **Respuestas:**
    * `200 OK`: `LiberarQuiebreCapexResponse` con estado `LIBERADO` y mensaje `MSG-MAS-SUC-038`.
    * `400 BAD_REQUEST`: Error de validación en acción o formato de PEP 1 (`MSG-MAS-QBR-004`).
    * `403 FORBIDDEN`: Falta de scope `mas_despliegue:quiebres_capex:liberar`.
    * `404 NOT_FOUND`: Solicitud u obra no encontrada (`MSG-MAS-QBR-008`).

### 4.2 Persistencia Atómica en Amazon Aurora PostgreSQL
```sql
-- 1. Actualización de Planobra (Limpieza de quiebre y opcional cambio de PEP)
UPDATE planobra
SET pep1 = CASE WHEN :accion = 'S' THEN :newPep1 ELSE pep1 END,
    pep2 = CASE WHEN :accion = 'S' THEN CONCAT(:newPep1, '-001') ELSE pep2 END,
    flg_presupuesto_oc = NULL,
    usuario_libera_quiebre = :usuario,
    fecha_libera_quiebre = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan;

-- 2. Sincronización de Certificación Concurrente (RN-MAS-008)
UPDATE itemplan_solicitud_orden_compra
SET id_estado = 1,
    fecha_modificacion = CURRENT_TIMESTAMP
WHERE itemplan = :itemplan
  AND tipo_solicitud = 3
  AND id_estado = 4; -- Estado detenido esperando edición

-- 3. Registro de Auditoría Inmutable (RN-GLO-001)
INSERT INTO log_auditoria_transaccional (
    id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
) VALUES (
    gen_random_uuid(), 'planobra', :itemplan,
    CASE WHEN :accion = 'S' THEN 'LIBERAR_Y_CAMBIAR_PEP_CAPEX' ELSE 'LIBERAR_PEP_ACTUAL_CAPEX' END,
    jsonb_build_object(
        'codigoSolicitud', :codigoSolicitud,
        'accion', :accion,
        'newPep1', :newPep1,
        'newPep2', CASE WHEN :accion = 'S' THEN CONCAT(:newPep1, '-001') ELSE NULL END
    ),
    :usuario, CURRENT_TIMESTAMP
);
```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-038/HU-MAS-038-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-038/HU-MAS-038-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-038/HU-MAS-038-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-038/HU-MAS-038-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-038/HU-MAS-038-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-038/HU-MAS-038-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-038/HU-MAS-038-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-038/HU-MAS-038-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-038/HU-MAS-038-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-038/HU-MAS-038-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)
* **Matriz de Operaciones:** Fila 39 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

