---
id: HU-MAS-041
title: "Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
successor_stories:
  - "HU-MAS-042"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/cancelarSolicitudQuiebre"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Dialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: Low
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-041 -- Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\longrightarrow$ `/cancelarSolicitudQuiebre`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de anulación unitaria y desvinculación administrativa para desestimar de forma definitiva aquellas solicitudes de **Orden de Compra CAPEX** retenidas en la **Bandeja de Quiebres** que hayan quedado obsoletas, duplicadas o improcedentes por cancelaciones comerciales o replanteamientos técnicos. A diferencia del proceso de devolución de obra (`HU-MAS-040`), esta acción:
1. Cancela unitariamente la solicitud en quiebre transicionándola a estado `CANCELADO` (`estado = 3`), registrando la traza de auditoría con tipo `'LIBERADO POR CANCELAR SOLICITUD'` conforme a `RN-MAS-028`.
2. Libera la marca de contingencia presupuestal (`flg_presupuesto_oc = NULL`) en el registro de la obra (`planobra`), retirándola de la bandeja de quiebres conforme a `RN-MAS-024`.
3. Preserva íntegro el estado macro del ciclo de vida del Itemplan sin forzar un retorno a pre-liquidación (`RN-GLO-001`), evitando distorsiones operativas cuando la obra continúa su curso o cuando se emitirá un nuevo trámite complementario.
4. Mitiga la vulnerabilidad legacy remediando el antipatrón de acceso no gobernado (restringido en To-Be mediante scope RBAC/ABAC exclusivo de supervisión financiera).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Supervisor de Finanzas / Administrador de Quiebres CAPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra en quiebre presupuestal que resulte improcedente o duplicada y confirmar su anulación definitiva en un diálogo de confirmación.
* **Para:** Desestimar la solicitud cancelándola atómicamente, limpiar la bandera de quiebre de la obra y asegurar la auditoría de baja sin alterar el estado macro del Itemplan, depurando la bandeja de quiebres de forma controlada y segura.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil con privilegios de supervisión financiera facultado para anular solicitudes de compra en quiebre.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_capex:cancelar_solicitud`
* **Condiciones ABAC Evaluadas en Token:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:nivel_atribucion == "SUPERVISOR"`
* **Directiva de Mitigación de Antipatrón Legacy:** En el sistema legacy, la acción fue temporalmente suprimida en la interfaz gráfica (ticket `#20240424-000003`) por cancelaciones indiscriminadas. En la arquitectura To-Be, la funcionalidad se restablece gobernada bajo el scope estricto de supervisión, bloqueando el acceso a analistas generales u operadores de campo con respuesta `HTTP 403 Forbidden` (`MSG-MAS-QBR-009`).

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX (aplica a solicitudes CAPEX en quiebre).
* `RN-MAS-024`: Unicidad de Orden de Compra y Ausencia de Quiebres (limpieza de `flg_presupuesto_oc = NULL` tras la desvinculación).
* `RN-MAS-028`: Bifurcación de Solicitudes y Derivación a Quiebres (transición a `estado = 3` con motivo `"LIBERADO POR CANCELAR SOLICITUD"`).
* `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan (preserva el estado del Itemplan sin forzar rollback).
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT supervisor.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-041` | Éxito | `"La solicitud {codigoSolicitud} ha sido cancelada exitosamente y la obra {itemplan} fue liberada de la contingencia."` | Cancelación unitaria confirmada en base de datos. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Identificador de solicitud inexistente o desincronizado. |
| `MSG-MAS-QBR-009` | Error / Bloqueo | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Usuario sin scope supervisor intenta invocar el endpoint. |
| `MSG-MAS-CNF-041` | Confirmación | `"¿Está seguro de que desea cancelar definitivamente la solicitud {codigoSolicitud}? Esta acción dará de baja la solicitud de compra sin opción a reversión."` | Diálogo modal previo a la confirmación de baja destructiva. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`mdlConfirmarCancelacionSolicitud` (Modal Dialog):** Diálogo modal sobrio y focalizado (480px de ancho) con advertencia visual de acción definitiva.
* **`lblTituloModalCancelacion` (Etiqueta):** Muestra el encabezado: *"Cancelar Solicitud en Quiebre"*.
* **`lblDetalleSolicitudCancelar` (Etiqueta):** Presenta de solo lectura el código de solicitud, Itemplan, tipo de transacción y saldo en quiebre.
* **`txtJustificacionCancelacion` (Textarea Opcional):** Campo de texto para ingresar una referencia o motivo administrativo de la anulación (hasta 250 caracteres).
* **`btnConfirmarCancelacion` (Botón Destructivo):** Confirma la baja transaccional. Dispara el spinner `spnCancelandoSolicitud` y deshabilita la pantalla.
* **`btnCancelarModalCancelacion` (Botón Secundario):** Cierra el modal sin alterar datos.

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-041 @smoke @happy_path
Escenario: Cancelación unitaria exitosa de solicitud en quiebre por supervisor financiero
  Dado que una solicitud de creación de OC "2026-05-00112" está en quiebre y resulta improcedente
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_capex:cancelar_solicitud"
  Cuando abre el diálogo de confirmación y confirma la cancelación
  Entonces el sistema actualiza la solicitud al estado CANCELADO (estado = 3)
  Y limpia la bandera de quiebre "flg_presupuesto_oc = NULL" del Itemplan
  Y registra la traza de auditoría con tipo "LIBERADO POR CANCELAR SOLICITUD"
  Y remueve el registro de la bandeja de quiebres mostrando el mensaje "MSG-MAS-SUC-041"

@HU-MAS-041 @security @unauthorized
Escenario: Intento de cancelación por usuario sin privilegios de supervisión financiera
  Dado que un analista sin el scope "mas_despliegue:quiebres_capex:cancelar_solicitud" intenta disparar la cancelación
  Cuando el endpoint procesa la llamada
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-QBR-009" impidiendo la modificación de la solicitud

@HU-MAS-041 @alternative @cancel
Escenario: Descarte del diálogo de cancelación
  Dado que el supervisor abrió el modal de confirmación de cancelación
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra sin aplicar ningún cambio sobre la solicitud ni sobre la obra
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `POST /api/v1/mas-despliegue/capex/quiebres/cancelar-solicitud`
* **Request DTO (`CancelarSolicitudQuiebreRequest`):**
  ```json
  {
    "codigoSolicitud": "2026-05-00112",
    "itemplan": "26-0008877665",
    "motivoCancelacion": "Duplicidad operativa por sustitución de PEP en adenda comercial"
  }
  ```
* **Response DTO (`CancelarSolicitudQuiebreResponse`):**
  ```json
  {
    "codigoSolicitud": "2026-05-00112",
    "itemplan": "26-0008877665",
    "estadoSolicitud": "CANCELADO",
    "idEstadoSolicitud": 3,
    "flgPresupuestoOcLimpio": true,
    "timestamp": "2026-11-11T15:05:00Z",
    "mensaje": "La solicitud 2026-05-00112 ha sido cancelada exitosamente y la obra 26-0008877665 fue liberada de la contingencia."
  }
  ```

### 4.2 Modelo de Datos y Transaccionalidad ACID
La operación se ejecuta de forma atómica en **Amazon Aurora PostgreSQL**:
```sql
BEGIN;
-- 1. Actualizar la solicitud a estado CANCELADO
UPDATE orden_compra_solicitud
   SET estado = 3,
       descripcion_cancelacion = COALESCE(:motivoCancelacion, 'CANCELADO DESDE BANDEJA DE QUIEBRES'),
       fecha_cancelacion = CURRENT_TIMESTAMP,
       usuario_cancelacion = :usuarioAuditoria
 WHERE codigo_solicitud = :codigoSolicitud
   AND estado IN (1, 2);

-- 2. Limpiar la bandera de quiebre en la obra (RN-MAS-024)
UPDATE planobra
   SET flg_presupuesto_oc = NULL,
       fecha_modificacion = CURRENT_TIMESTAMP,
       usuario_modificacion = :usuarioAuditoria
 WHERE itemplan = :itemplan;

-- 3. Registrar auditoría transaccional inmutable (RN-MAS-028, RN-GLO-001)
INSERT INTO log_tramas_orden_compra (
    itemplan, codigo_solicitud, tipo_trama, resultado,
    usuario_registro, fecha_registro, detalle
) VALUES (
    :itemplan, :codigoSolicitud, 'LIBERADO POR CANCELAR SOLICITUD', 'EXITO',
    :usuarioAuditoria, CURRENT_TIMESTAMP, :motivoCancelacion
);
COMMIT;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as "Supervisor Finanzas Quiebres"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Supervisor->>UI: "1. Clic en 'Cancelar Solicitud' (icnAccionCancelarSol)"
    UI-->>Supervisor: "2. Despliega diálogo de confirmación (mdlConfirmarCancelacionSolicitud)"
    Supervisor->>UI: "3. Confirma baja con justificación opcional"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/cancelar-solicitud (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:cancelar_solicitud'"
    Gateway->>MS: "6. Reenvía petición con claims verificados"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. UPDATE orden_compra_solicitud SET estado = 3 WHERE codigo_solicitud = ?"
    MS->>DB: "8. UPDATE planobra SET flg_presupuesto_oc = NULL WHERE itemplan = ?"
    MS->>DB: "9. INSERT INTO log_tramas_orden_compra (LIBERADO POR CANCELAR SOLICITUD)"
    DB-->>MS: "10. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "11. HTTP 200 OK (CancelarSolicitudQuiebreResponse)"
    Gateway-->>UI: "12. HTTP 200 OK"
    UI-->>Supervisor: "13. Cierra modal, remueve fila y muestra MSG-MAS-SUC-041"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:** [`HU-MAS-037`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) (Consulta y filtrado en bandeja de quiebres).
* **Historias Sucesoras:** [`HU-MAS-042`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-042/HU-MAS-042.md) (Liberación administrativa directa de contingencia presupuestal CAPEX).
* **Matriz de Operaciones:** Consolidado en fila 42 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

