---
id: HU-MAS-035
title: "Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/enviarQuiebreSolOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-035 -- Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres OPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación / Desvío a Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 7: Derivación a Bandeja de Quiebres OPEX)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/openModalQuiebreSolOcOpex` y `/enviarQuiebreSolOcOpex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo transaccional de suspensión operativa y desvío de solicitudes de **Orden de Compra OPEX** hacia la **Bandeja de Quiebres OPEX** en Más Despliegue. Permite a los Gestores de Despliegue y Administradores de Órdenes de Compra suspender de manera controlada aquellas solicitudes en estado `PENDIENTE` que presenten insuficiencia presupuestal en su Línea OPEX, inconsistencias en su combinatoria contable (Centro de Costos CECO, Cuenta Contable o Área Funcional) o discrepancias en partidas de transporte (`RN-MAS-024`). El operador selecciona un motivo tipificado del catálogo oficial, redacta una justificación circunstanciada obligatoria y convalida que el subproyecto no posea restricción de no-rechazo (`MSG-MAS-OPE-008`). Al confirmarse, se actualiza el estado de la obra, se remueve la solicitud de la bandeja activa y se registra la traza inmutable en la bitácora transaccional (`RN-GLO-001`, `RN-GLO-002`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Gestor de Proyectos de Despliegue o Administrador de Órdenes de Compra (`ROLE_GESTOR_DESPLIEGUE`, `ROLE_ADMIN_OC`).
* **Quiero:** Hacer clic sobre la acción de suspensión/quiebre (icono cruz roja) en cualquier solicitud OPEX en estado `PENDIENTE` que presente insuficiencia presupuestal o inconsistencias contables, abrir el modal interactivo de quiebre, seleccionar un motivo tipificado, ingresar la justificación obligatoria y confirmar la derivación atómica.
* **Para:** Suspender de forma controlada las órdenes de compra operativas que no pueden liquidarse por agotamiento de saldo corriente o errores de imputación contable (`RN-MAS-024`), canalizándolas a la célula de Finanzas para la ampliación de bolsas o traspaso de líneas OPEX sin generar compromisos contables viciados ni paralizaciones no auditadas (`RN-GLO-001`, `RN-GLO-002`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:divert_quiebre`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Inspección de Catálogo"]
        start_node(["🟢 Inicio: Clic en icnSuspenderQuiebre"]) --> open_modal["🪟 Abrir Componente mdlDesvioQuiebreOpex"]
        open_modal --> show_spn["⏳ Activar spnCargandoMotivos"]
        show_spn --> fetch_motivos["⚙️ Cargar Catálogo Oficial de Motivos de Quiebre OPEX"]
        fetch_motivos --> render_form["📋 Renderizar cboMotivoQuiebre y txtComentarioQuiebre"]
    end

    subgraph S2 ["2. Captura y Validaciones Reactivas"]
        render_form --> select_motivo["📝 Operador selecciona Motivo en cboMotivoQuiebre"]
        select_motivo --> input_comentario["📝 Operador redacta justificación en txtComentarioQuiebre"]
        input_comentario --> click_confirm["👆 Clic en btnConfirmarQuiebre"]
        click_confirm --> check_motivo{"¿Motivo seleccionado?"}
        check_motivo -- "No" --> err_motivo["⚠️ MSG-MAS-OPE-007: Debe seleccionar un motivo"]
        err_motivo --> select_motivo
        check_motivo -- "Sí" --> check_comentario{"¿Comentario válido (>=15 chars)?"}
        check_comentario -- "No" --> err_comentario["⚠️ MSG-MAS-OPE-006: Debe ingresar un comentario"]
        err_comentario --> input_comentario
    end

    subgraph S3 ["3. Validación de Políticas de Proyecto y Persistencia"]
        check_comentario -- "Sí" --> check_policy{"¿Subproyecto admite rechazo / quiebre?"}
        check_policy -- "No" --> err_policy["⚠️ MSG-MAS-OPE-008: HubLean no permite rechazar"]
        check_policy -- "Sí" --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_obra["📝 Actualizar planobra (motivo, comentario, usuario y fecha)"]
        update_obra --> insert_log["📝 Registrar Bitácora en log_bandeja_quiebre"]
        insert_log --> commit_tx["✅ Commit Transaccional y Cierre"]
        commit_tx --> show_toast["🔔 Mostrar Notificación: Desvío Exitoso"]
        show_toast --> refresh_grid["🔄 Remover Solicitud de la Bandeja Activa"]
        refresh_grid --> end_node(["🔴 Fin: Solicitud en Bandeja de Quiebres Opex"])
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-024` (Consistencia Contable OPEX y Control de Quiebres):** Si la verificación técnica o financiera evidencia saldo insuficiente en la Línea OPEX o inconsistencias en CECO/Cuenta, la solicitud debe suspenderse derivándola a la Bandeja de Quiebres OPEX para gestión financiera.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda derivación a quiebre almacena el usuario ejecutor (`usuario_rechazo`), la fecha (`fecha_rechazo`), el motivo tipificado (`id_motivo_quiebre`), el comentario circunstanciado y genera un registro inmutable en `log_bandeja_quiebre`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La conmutación atómica suspende el expediente y previene atenciones paralelas en la bandeja regular de órdenes de compra.

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Derivación Exitosa a Bandeja de Quiebres OPEX (Happy Path)
* **Dado que** el Gestor de Despliegue con scope `mas_despliegue:orden_compra_opex:divert_quiebre` detecta saldo insuficiente o inconsistencia contable en una solicitud OPEX en estado `PENDIENTE`,
* **Cuando** hace clic en el icono `icnSuspenderQuiebre`,
* **Y** selecciona el motivo `"SIN SALDO LINEA OPEX"` en `cboMotivoQuiebre`,
* **Y** redacta la justificación `"Se requiere traspaso de línea OPEX en Finanzas para cobertura del servicio"` en `txtComentarioQuiebre`,
* **Y** presiona el botón `btnConfirmarQuiebre`,
* **Entonces** el sistema valida que el subproyecto permite rechazo,
* **Y** actualiza la obra en `planobra` con el motivo, justificación, usuario y fecha de suspensión,
* **Y** registra la bitácora inmutable en `log_bandeja_quiebre`,
* **Y** muestra la notificación `"La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Opex."` (`MSG-MAS-SUC-017`),
* **Y** remueve reactivamente la solicitud de la grilla de la bandeja activa.

### Escenario 2: Bloqueo por Omisión de Comentario Justificativo
* **Dado que** el operador selecciona un motivo en `cboMotivoQuiebre` pero deja el campo `txtComentarioQuiebre` vacío o con menos de 15 caracteres,
* **Cuando** hace clic en `btnConfirmarQuiebre`,
* **Entonces** el sistema bloquea el envío y muestra la advertencia `"Debe ingresar un comentario"` (`MSG-MAS-OPE-006`).

### Escenario 3: Bloqueo por Omisión de Motivo de Catálogo
* **Dado que** el operador redacta un comentario pero no selecciona ninguna opción en `cboMotivoQuiebre`,
* **Cuando** intenta confirmar la operación,
* **Entonces** el sistema bloquea la transacción y despliega el mensaje `"Debe seleccionar un motivo"` (`MSG-MAS-OPE-007`).

### Escenario 4: Bloqueo por Política Institucional de No-Rechazo en el Subproyecto
* **Dado que** la solicitud pertenece a un subproyecto configurado con la política institucional de no-rechazo activa,
* **Cuando** el usuario intenta confirmar el desvío a quiebre,
* **Entonces** el sistema rechaza la operación y muestra el mensaje oficial `"HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA."` (`MSG-MAS-OPE-008`).

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contratos de API REST (OpenAPI 3.0)
* **GET `/api/v1/mas-despliegue/orden-compra/opex/quiebre/motivos`:** Obtiene el catálogo activo de motivos de quiebre para órdenes OPEX.
* **POST `/api/v1/mas-despliegue/orden-compra/opex/quiebre/derivar`:** Ejecuta la suspensión atómica y derivación del expediente hacia la Bandeja de Quiebres OPEX.
  * `200 OK`: Solicitud suspendida y derivada a quiebre exitosamente.
  * `400 BAD_REQUEST`: Falta motivo o comentario justificativo inválido.
  * `403 FORBIDDEN`: Falta de scope o subproyecto con política de no-rechazo activa.
  * `404 NOT_FOUND`: Solicitud u obra no encontrada.
  * `409 CONFLICT`: Conflicto de concurrencia optimista detectado.

### 4.2 Persistencia en Amazon Aurora PostgreSQL
* **Actualización en `planobra`:**
  ```sql
  UPDATE planobra
  SET id_motivo_quiebre = :idMotivoQuiebre,
      comentario_quiebre = :comentarioQuiebre,
      usuario_rechazo = :usuarioRechazo,
      fecha_rechazo = CURRENT_TIMESTAMP,
      estado_quiebre_opex = 'EN_QUIEBRE'
  WHERE itemplan = :itemplan;
  ```
* **Bitácora en `log_bandeja_quiebre`:**
  ```sql
  INSERT INTO log_bandeja_quiebre (
      id_log_quiebre, codigo_solicitud, itemplan, id_motivo_quiebre,
      comentario_quiebre, usuario_registro, fecha_registro, tipo_presupuesto
  ) VALUES (
      gen_random_uuid(), :codigoSolicitud, :itemplan, :idMotivoQuiebre,
      :comentarioQuiebre, :usuarioRechazo, CURRENT_TIMESTAMP, 'OPEX'
  );
  ```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-035/HU-MAS-035-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-035/HU-MAS-035-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-035/HU-MAS-035-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-035/HU-MAS-035-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-035/HU-MAS-035-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-035/HU-MAS-035-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-035/HU-MAS-035-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-035/HU-MAS-035-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-035/HU-MAS-035-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-035/HU-MAS-035-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)
* **Matriz de Operaciones:** Fila 36 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

