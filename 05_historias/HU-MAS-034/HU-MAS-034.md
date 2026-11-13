---
id: HU-MAS-034
title: "Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories: []
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/validarAnulacionOcOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: Medium
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-034 -- Validación y Confirmación de Anulación de Posición de Orden de Compra OPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación / Anulación de Posición OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 6: Validación de Anulación de Posición OC)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/validarAnulacionOcOpex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad transaccional para la confirmación formal y baja administrativa de solicitudes de **Anulación de Posición de Orden de Compra OPEX** (`tipo_solicitud = 4`) en Más Despliegue. Permite a los Administradores de Órdenes de Compra y Analistas de Gestión Económica (GETEC) revisar las posiciones de gasto corriente solicitadas para desestimación, verificar su pertinencia y confirmar la baja de la posición en el maestro de obra (`planobra`), desafectando los compromisos presupuestales imputados al Centro de Costos (CECO) y Cuenta Contable correspondiente. Al completarse la confirmación, la solicitud pasa de forma irreversible al estado **`ATENDIDO`** (`id_estado = 2`) registrando traza inmutable de auditoría (`RN-GLO-001`) bajo control estricto de concurrencia (`RN-GLO-002`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Hacer clic sobre la acción de anulación (icono de maletín/baja) en una solicitud de anulación de posición OPEX (`tipo_solicitud = 4`) en estado `PENDIENTE`, visualizar el diálogo modal de confirmación con los datos de la obra y posición de gasto a desafectar, y confirmar la baja administrativa.
* **Para:** Procesar formalmente la desvinculación y baja de posiciones de compra operativas, liberando los compromisos financieros de la cuenta corriente y del Centro de Costos de la gerencia (`RN-MAS-003`), y regularizando el expediente para su replanificación o archivo con plena trazabilidad y seguridad transaccional (`RN-GLO-001`, `RN-GLO-002`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:cancel_position`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Verificación e Intención"]
        start_node(["🟢 Inicio: Clic en icnAnularPosicionOc"]) --> check_status{"¿Solicitud tipo 4 y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_modal["🪟 Desplegar Diálogo mdlConfirmarAnulacionOpex"]
    end

    subgraph S2 ["2. Confirmación Explícita"]
        open_modal --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, OC, Posición y CECO"]
        show_summary --> user_choice{"¿Confirmación del Operador?"}
        user_choice -- "Cancelar" --> close_modal["Cerrar Diálogo sin Cambios"]
        user_choice -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarAnulacion"]
    end

    subgraph S3 ["3. Persistencia Atómica"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra: estado = ATENDIDO (2)"]
        update_sol --> cancel_pos["📝 Registrar Baja de Posición en planobra"]
        cancel_pos --> commit_tx["✅ Commit Transaccional y Auditoría"]
        commit_tx --> show_toast["🔔 Mostrar Notificación: Anulación Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Fila en Grilla a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Posición OPEX Anulada"])
        close_modal --> end_node
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-003` (Identificador Único y Trazabilidad de Solicitud de OC):** Toda solicitud de anulación cuenta con código unívoco de solicitud (`codigoSolicitud`) vinculado a una única obra/Itemplan.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda confirmación de anulación almacena el usuario ejecutor (`usuario_valida`), marca temporal exacta de validación (`fecha_valida`) y traza en `log_auditoria_transaccional`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La confirmación atómica previene operaciones simultáneas duplicadas sobre el mismo registro validando el número de versión (`version`).

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Anulación Exitosa de Posición de OC OPEX (Happy Path)
* **Dado que** el usuario con rol `ROLE_ADMIN_OC` o `ROLE_GETEC` y scope `mas_despliegue:orden_compra_opex:cancel_position` visualiza una solicitud de anulación de posición (`tipo_solicitud = 4`) en estado `PENDIENTE` en la bandeja OPEX,
* **Cuando** hace clic en el icono `icnAnularPosicionOc` de la fila,
* **Y** visualiza el diálogo `mdlConfirmarAnulacionOpex` con los datos descriptivos de la solicitud y posición de gasto,
* **Y** presiona el botón `btnConfirmarAnulacion`,
* **Entonces** el sistema conmuta la solicitud al estado `ATENDIDO` (`id_estado = 2`),
* **Y** registra la baja de la posición en el maestro de obra (`planobra`),
* **Y** almacena la auditoría transaccional con el usuario y fecha actual,
* **Y** muestra el mensaje de confirmación `"Se confirmó la anulación de la posición de Orden de Compra OPEX satisfactoriamente."`,
* **Y** actualiza reactivamente el estado de la fila en la grilla sin recargar toda la página.

### Escenario 2: Cancelación del Diálogo sin Persistir Cambios
* **Dado que** el operador tiene abierto el modal interactivo `mdlConfirmarAnulacionOpex`,
* **Cuando** hace clic en `btnCancelarAnulacion` o fuera del marco modal,
* **Entonces** el sistema cierra el diálogo sin enviar ninguna petición al servidor,
* **Y** la solicitud permanece intacta en estado `PENDIENTE`.

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `PUT /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/anular-posicion`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Respuestas:**
  * `200 OK`: Posición de OC OPEX anulada y solicitud atendida exitosamente.
  * `400 BAD_REQUEST`: Solicitud no se encuentra en estado `PENDIENTE` o no es de tipo `4`.
  * `403 FORBIDDEN`: Falta de scope o credenciales insuficientes.
  * `404 NOT_FOUND`: Solicitud no encontrada.
  * `409 CONFLICT`: Conflicto de concurrencia detectado (bloqueo optimista).

### 4.2 Persistencia en Amazon Aurora PostgreSQL
* **Actualización en `itemplan_solicitud_orden_compra`:**
  ```sql
  UPDATE itemplan_solicitud_orden_compra
  SET id_estado = 2,
      usuario_valida = :usuarioValida,
      fecha_valida = CURRENT_TIMESTAMP,
      version = version + 1
  WHERE codigo_solicitud = :codigoSolicitud
    AND tipo_solicitud = 4
    AND id_estado = 1
    AND version = :expectedVersion;
  ```
* **Baja de posición en `planobra`:**
  ```sql
  UPDATE planobra
  SET posicion_oc_opex_estado = 'ANULADA',
      fecha_modificacion = CURRENT_TIMESTAMP,
      usuario_modificacion = :usuarioValida
  WHERE itemplan = :itemplan;
  ```
* **Auditoría inmutable (`log_auditoria_transaccional`):**
  ```sql
  INSERT INTO log_auditoria_transaccional (
      id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
  ) VALUES (
      gen_random_uuid(), 'itemplan_solicitud_orden_compra', :codigoSolicitud,
      'ANULACION_POSICION_OC_OPEX', '{"accion": "BAJA_POSICION", "estadoNuevo": "ATENDIDO"}',
      :usuarioValida, CURRENT_TIMESTAMP
  );
  ```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-034/HU-MAS-034-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-034/HU-MAS-034-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-034/HU-MAS-034-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-034/HU-MAS-034-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-034/HU-MAS-034-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-034/HU-MAS-034-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-034/HU-MAS-034-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-034/HU-MAS-034-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-034/HU-MAS-034-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-034/HU-MAS-034-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)
* **Matriz de Operaciones:** Fila 35 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

