---
id: HU-MAS-032
title: "Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-OC-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-029"
successor_stories:
  - "HU-MAS-033"
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "mCreacionOCItemplan"
  permission_db_id: 283
  endpoint: "/valSolEdiOCopex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-032 -- Validación Transaccional de Solicitudes de Edición de OC OPEX y Conciliación Financiera

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Certificación  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 4: Validación de Edición de OC OPEX)  
> **Ruta Legacy:** `/mCreacionOCItemplan` (Permiso DB: `283`) $\rightarrow$ `/valSolEdiOCopex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad transaccional para la validación y resolución de solicitudes de **Edición de Orden de Compra OPEX** (`tipo_solicitud = 2`) en Más Despliegue. Permite a los Administradores de OC y analistas de finanzas (GETEC) conciliar la adenda económica resultante de variaciones entre el costo cotizado original y el monto liquidado devuelto en campo (`RN-MAS-006`). Al confirmarse la operación, el microservicio ejecuta una mutación atómica en la base de datos de Amazon Aurora PostgreSQL actualizando la solicitud al estado **`ATENDIDO`** (`id_estado = 2`), registrando el nuevo monto en el maestro de la obra (`planobra`), y promoviendo en cascada cualquier solicitud de certificación retenida en espera de edición (`id_estado = 4` a `id_estado = 1`), desbloqueando el circuito hacia la certificación contable definitiva (`RN-MAS-008`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador de Órdenes de Compra o Analista de Gestión Económica (`ROLE_ADMIN_OC`, `ROLE_GETEC`).
* **Quiero:** Seleccionar la acción de validación (icono check verde) sobre una solicitud de Edición de OC OPEX en estado `PENDIENTE`, revisar en una ventana modal el resumen de conciliación con el monto devuelto y confirmar la transacción.
* **Para:** Actualizar formalmente el costo de mano de obra de la obra en el sistema, conciliar el balance contable de gasto operativo y liberar automáticamente la solicitud de certificación en espera para su tramitación sin retrasos administrativos (`RN-MAS-006`, `RN-MAS-008`, `RN-GLO-001`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_OC`: Aprobación y resolución de adendas de edición de órdenes de compra.
  * `ROLE_GETEC`: Conciliación económica y validación de partidas presupuestarias OPEX.
* **Scope OAuth2:** `mas_despliegue:orden_compra_opex:validate_edition`
* **Claims Evaluados (ABAC):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`
  * `custom:approval_level >= 2`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo e Intención"]
        start_node(["🟢 Inicio: Clic en icnValidarEdicion"]) --> check_status{"¿Solicitud tipo EDICIÓN y estado PENDIENTE?"}
        check_status -- "No" --> err_status["⚠️ Acción no permitida para esta solicitud"]
        check_status -- "Sí" --> open_dialog["🪟 Desplegar Diálogo mdlValidarEdicionOpex"]
    end

    subgraph S2 ["2. Confirmación de Validación de Edición"]
        open_dialog --> show_summary["📋 Mostrar Resumen: Solicitud, Itemplan, Monto Original vs Monto Devuelto"]
        show_summary --> user_decision{"¿Decisión del Operador?"}
        user_decision -- "Cancelar" --> close_dialog["Cerrar Diálogo sin Cambios"]
        user_decision -- "Confirmar" --> click_confirm["👆 Clic en btnConfirmarEdicion"]
    end

    subgraph S3 ["3. Persistencia Atómica y Cascada"]
        click_confirm --> start_tx["💾 Iniciar Transacción Atómica"]
        start_tx --> update_sol["📝 Actualizar Solicitud a ATENDIDO con usuario y marca temporal"]
        update_sol --> update_obra["📝 Actualizar costo en planobra con el monto devuelto"]
        update_obra --> check_pending_cert{"¿Existe Solicitud de Certificación en Espera de Edición?"}
        check_pending_cert -- "Sí" --> release_cert["🚀 Actualizar Solicitud de Certificación a PENDIENTE"]
        check_pending_cert -- "No" --> commit_tx["✅ Commit Transaccional"]
        release_cert --> commit_tx
        commit_tx --> show_toast["🔔 Notificar: 'Se validó la solicitud de edición exitosamente'"]
        show_toast --> refresh_grid["🔄 Actualizar Fila a ATENDIDO"]
        refresh_grid --> end_node(["🔴 Fin: Edición OPEX Conciliada"])
        close_dialog --> end_node
    end
```

### 2.3 Componentes de Interfaz de Usuario
* **Disparador:** `icnValidarEdicion` (botón con icono check verde visible en filas de edición en estado `PENDIENTE`).
* **Modal de Confirmación (`mdlValidarEdicionOpex`):** Diálogo emergente con encabezado *"Validación de Solicitud de Edición de OC OPEX"*.
* **Campos Comparativos:**
  * `lblMontoOriginal`: Monto cotizado inicial de la OC en formato moneda (`S/`).
  * `lblMontoDevuelto`: Monto conciliado liquidado en campo destacado en verde (`S/`).
  * `txtComentarioValidacion`: Campo opcional para observaciones del analista.
* **Botones:**
  * `btnConfirmarEdicion`: Ejecuta el envío de la mutación transaccional.
  * `btnCancelarEdicion`: Cierra la ventana modal sin aplicar cambios.
* **Indicadores:** `spnValidandoEdicion` (spinner de progreso durante el commit).

### 2.4 Reglas de Negocio y Mensajería (SSOT)
* **`RN-MAS-006` (Disparo y Conciliación de Solicitud de Edición de OC):** Cuando el monto liquidado difiere del monto inicial de la OC, se valida la adenda y se actualiza el saldo de gasto operativo de la obra.
* **`RN-MAS-008` (Sincronización en Cascada de Certificación):** Al validar satisfactoriamente la solicitud de edición, el sistema identifica si existe una solicitud de certificación vinculada retenida en estado `4: EN ESPERA DE EDICION` y la actualiza automáticamente a estado `1: PENDIENTE`, habilitándola para el circuito de firmas y certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría):** Registra el usuario resolutor (`usuario_valida`), la fecha de resolución (`fecha_valida`) y conmuta el estado a `2: ATENDIDO`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción atómica impide colisiones operativas concurrentes entre analistas.
* **Mensajes Oficiales:**
  * `MSG-MAS-OPE-001`: *"Su sesión ha terminado. Refresque la pantalla y vuelva a iniciar sesión."*
  * `MSG-MAS-SUC-014`: *"Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra."*

---

## 3. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
Característica: Validación Transaccional de Solicitudes de Edición de OC OPEX

  Escenario: Validación Exitosa de Edición de OC OPEX (Happy Path)
    Dado que el Administrador de OC con scope "mas_despliegue:orden_compra_opex:validate_edition" visualiza una solicitud de edición en estado "PENDIENTE"
    Cuando hace clic en "icnValidarEdicion" y confirma en "mdlValidarEdicionOpex" pulsando "btnConfirmarEdicion"
    Entonces el sistema actualiza la solicitud al estado "ATENDIDO" (estado = 2)
    Y persiste el nuevo importe devuelto en la obra (planobra)
    Y emite la notificación "Se validó la solicitud de edición OPEX exitosamente y se actualizó el maestro de obra." segun "MSG-MAS-SUC-014"
    Y actualiza la fila en la grilla reflejando el estado atendido

  Escenario: Liberación en Cascada de Solicitud de Certificación en Espera
    Dado que la obra vinculada registra una solicitud de certificación en estado "EN ESPERA DE EDICION" (estado = 4)
    Cuando el usuario confirma satisfactoriamente la validación de la edición
    Entonces el sistema actualiza automáticamente dicha solicitud de certificación al estado "PENDIENTE" (estado = 1) segun "RN-MAS-008"
    Y dicha solicitud de certificación queda habilitada de inmediato para su posterior procesamiento

  Escenario: Intento de Validación sin Permisos Requeridos
    Dado que un usuario sin el scope "mas_despliegue:orden_compra_opex:validate_edition" intenta invocar la validación
    Cuando el cliente envía la petición hacia el backend
    Entonces el sistema rechaza la operación con código HTTP 403 Forbidden y no efectúa cambios en la base de datos
```

---

## 4. Especificación Técnica y Arquitectura Cloud

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Endpoint:** `PUT /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/validar-edicion`
* **Seguridad:** Bearer Token JWT con scope `mas_despliegue:orden_compra_opex:validate_edition`
* **Cuerpo de Solicitud (`ValidarEdicionOpexRequestDto`):**
  ```json
  {
    "montoDevuelto": 14500.00,
    "comentario": "Conformidad técnica de variación de partidas de transporte"
  }
  ```
* **Respuesta Exitosa HTTP 200 (`ValidacionEdicionOpexResponseDto`):**
  ```json
  {
    "codigoSolicitud": "2026-03-00045",
    "itemplan": "26-4220000002",
    "nuevoEstadoSolicitud": "ATENDIDO",
    "costoActualizadoObra": 14500.00,
    "solicitudesCertificacionLiberadas": 1,
    "fechaValidacion": "2026-11-11T19:30:00Z",
    "usuarioValidador": "ADMIN_OC_USER"
  }
  ```

### 4.2 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Administrador OC / GETEC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant Auth as Validador OAuth2 / ABAC
    participant DB as Aurora PostgreSQL (Master)

    Note over Usuario,DB: Fase 1: Envío de Validación y Seguridad
    Usuario->>APIGW: PUT /api/v1/.../solicitud/{id}/validar-edicion (JWT + JSON)
    APIGW->>MS: Forward request con claims validados
    MS->>Auth: Validar scope mas_despliegue:orden_compra_opex:validate_edition
    Auth-->>MS: Autorización confirmada

    Note over MS,DB: Fase 2: Transacción Atómica ACID y Liberación en Cascada
    MS->>DB: BEGIN TRANSACTION (Isolation: READ_COMMITTED)
    MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 2, usuario_validador = :user, fecha_validacion = NOW() WHERE codigo_solicitud = :id
    MS->>DB: UPDATE planobra SET costo_sap = :montoDevuelto WHERE itemplan = :itemplan
    MS->>DB: UPDATE itemplan_solicitud_orden_compra SET id_estado = 1 WHERE itemplan = :itemplan AND tipo_solicitud = 3 AND id_estado = 4
    MS->>DB: INSERT INTO log_auditoria_transaccional (tipo: VALIDACION_EDICION_OPEX) (RN-GLO-001)
    MS->>DB: COMMIT TRANSACTION
    MS-->>APIGW: 200 OK ValidacionEdicionOpexResponseDto
    APIGW-->>Usuario: 200 OK Notificación MSG-SUC-014 y actualización de fila en grilla
```

---

## 5. Matriz de Trazabilidad y Calidad Docs-as-Code

| Elemento Funcional / Criterio | Artefacto Técnico / Implementación | Regla Vinculada | Estado |
|---|---|---|:---:|
| **Validación Atómica de Edición** | `@Transactional` sobre `itemplan_solicitud_orden_compra` | `RN-MAS-006` | Conforme |
| **Actualización de Costo en Obra** | `UPDATE planobra SET costo_sap = ...` | `RN-MAS-006` | Conforme |
| **Liberación en Cascada de Certificación** | `UPDATE ... SET id_estado = 1 WHERE id_estado = 4` | `RN-MAS-008` | Conforme |
| **Auditoría Transaccional Inmutable** | Inserción en `log_auditoria_transaccional` | `RN-GLO-001` | Conforme |
| **Control de Concurrencia** | Bloqueo optimista y nivel de aislamiento `READ_COMMITTED` | `RN-GLO-002` | Conforme |

