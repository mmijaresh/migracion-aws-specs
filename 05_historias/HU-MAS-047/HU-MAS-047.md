---
id: HU-MAS-047
title: "Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
successor_stories:
  - "HU-MAS-044"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/cancelarSolicitudQuiebreDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Dialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: Low
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-047 -- Cancelación Atómica y Desvinculación de Solicitud de OC en Quiebre OPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/cancelarSolicitudQuiebreDespliegue`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de anulación unitaria y desvinculación administrativa para desestimar de forma definitiva aquellas solicitudes de **Orden de Compra OPEX** (gasto corriente) retenidas en la **Bandeja de Quiebres** que hayan quedado obsoletas, duplicadas o improcedentes por cancelaciones comerciales o replanteamientos técnicos. A diferencia del proceso de devolución de obra (`HU-MAS-046`), esta acción:
1. Cancela unitariamente la solicitud en quiebre transicionándola a estado `CANCELADO` (`estado = 3`), registrando la traza de auditoría con tipo `'LIBERADO POR CANCELAR SOLICITUD'` conforme a `RN-MAS-028`.
2. Libera la marca de contingencia presupuestal (`flg_presupuesto_oc = NULL`) en el registro de la obra (`planobra`), retirándola de la bandeja de quiebres conforme a `RN-MAS-024`.
3. Preserva íntegro el estado macro del ciclo de vida del Itemplan sin forzar un retorno a pre-liquidación (`RN-GLO-001`), evitando distorsiones operativas cuando la obra continúa su curso regular o cuando se emitirá un nuevo trámite complementario.
4. Mitiga la vulnerabilidad legacy remediando el antipatrón de acceso no gobernado: en el sistema legacy el botón de acción en la grilla fue suprimido mediante ticket `#20240424-000003` para evitar cancelaciones descontroladas; en la arquitectura To-Be se expone de forma gobernada bajo scope RBAC restrictivo (`mas_despliegue:quiebres_opex:cancelar_solicitud`) y confirmación en dos pasos.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Supervisor de Finanzas / Administrador de Quiebres OPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra OPEX en quiebre presupuestal que resulte improcedente o duplicada y confirmar su anulación definitiva en un diálogo de confirmación.
* **Para:** Desestimar la solicitud cancelándola atómicamente, limpiar la bandera de quiebre de la obra y asegurar la auditoría de baja sin alterar el estado macro del Itemplan, depurando la bandeja de quiebres de forma controlada y segura.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-047 @smoke @happy_path
Escenario: Cancelación unitaria exitosa de solicitud en quiebre OPEX por supervisor financiero
  Dado que una solicitud de creación de OC OPEX "2026-09-00213" está en quiebre y resulta improcedente
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_opex:cancelar_solicitud"
  Cuando abre el diálogo de confirmación y confirma la cancelación
  Entonces el sistema actualiza la solicitud al estado CANCELADO (estado = 3)
  Y limpia la bandera de quiebre "flg_presupuesto_oc = NULL" del Itemplan
  Y registra la traza de auditoría con tipo "LIBERADO POR CANCELAR SOLICITUD"
  Y remueve el registro de la bandeja de quiebres mostrando el mensaje "MSG-MAS-SUC-047"

@HU-MAS-047 @security @unauthorized
Escenario: Intento de cancelación por usuario sin privilegios de supervisión financiera
  Dado que un analista sin el scope "mas_despliegue:quiebres_opex:cancelar_solicitud" intenta disparar la cancelación
  Cuando el endpoint procesa la llamada
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y despliega la alerta "MSG-MAS-QBR-009" impidiendo la modificación de la solicitud

@HU-MAS-047 @alternative @cancel
Escenario: Descarte del diálogo de cancelación OPEX
  Dado que el supervisor abrió el modal de confirmación de cancelación
  Cuando pulsa el botón "Cancelar"
  Entonces el modal se cierra sin aplicar ningún cambio sobre la solicitud ni sobre la obra
```

---

## 3. Reglas de Negocio y Validaciones (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente a solicitudes bajo modalidad presupuestaria de gasto operativo (OPEX), sin captura de elementos PEP. | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La cancelación unitaria de la solicitud limpia la bandera `flg_presupuesto_oc = NULL` de la obra, permitiendo que el plan de obra no quede bloqueado indefinidamente. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | La solicitud desestimada transiciona atómicamente al estado `CANCELADO` (`estado = 3`), registrando la traza con tipo `'LIBERADO POR CANCELAR SOLICITUD'`. | Transición Atómica |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | La cancelación no retrotrae el estado macro del Itemplan (preserva su estado operativo previo). | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Requiere scope supervisor `mas_despliegue:quiebres_opex:cancelar_solicitud` y rol `ROLE_ADMIN_FINANCIERO_QUIEBRES`. | Seguridad / Autorización |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-047`: `"La solicitud {codigoSolicitud} ha sido cancelada exitosamente y la obra {itemplan} fue liberada de la contingencia OPEX."`
* `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
* `MSG-MAS-QBR-009`: `"Acción no autorizada: requiere privilegios de supervisión financiera."`
* `MSG-MAS-CNF-047`: `"¿Está seguro de que desea cancelar definitivamente la solicitud OPEX {codigoSolicitud}? Esta acción dará de baja la solicitud de compra sin opción a reversión."`

---

## 4. Especificación Técnica de Arquitectura Target

### 4.1 Contrato REST Target
* **Método y Ruta:** `POST /api/v1/mas-despliegue/opex/quiebres/cancelar-solicitud`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:cancelar_solicitud')")`
* **Request Payload (`CancelarSolicitudQuiebreOpexRequestDto`):**
  ```json
  {
    "itemplan": "26-0004455667",
    "codigoSolicitud": "2026-09-00213",
    "justificacion": "Solicitud duplicada por error en cotización original"
  }
  ```
* **Response Payload (`CancelarSolicitudQuiebreOpexResponseDto` - HTTP 200 OK):**
  ```json
  {
    "success": true,
    "codigoMensaje": "MSG-MAS-SUC-047",
    "mensaje": "La solicitud 2026-09-00213 ha sido cancelada exitosamente y la obra 26-0004455667 fue liberada de la contingencia OPEX.",
    "itemplan": "26-0004455667",
    "codigoSolicitud": "2026-09-00213",
    "estadoSolicitud": 3,
    "estadoSolicitudDesc": "CANCELADO",
    "timestamp": "2026-11-11T15:35:00Z"
  }
  ```

### 4.2 Lógica Transaccional ACID en Aurora PostgreSQL
```sql
BEGIN;

-- 1. Bloqueo pesimista del Itemplan
SELECT id_estado_plan, flg_presupuesto_oc 
FROM planobra 
WHERE itemplan = '26-0004455667' 
FOR UPDATE;

-- 2. Transicionar solicitud a estado CANCELADO (3)
UPDATE orden_compra_solicitud
SET estado = 3,
    usuario_cancela = :idUsuario,
    fecha_cancela = CURRENT_TIMESTAMP,
    motivo_cancela = COALESCE(:justificacion, 'LIBERADO POR CANCELAR SOLICITUD')
WHERE codigo_solicitud = '2026-09-00213'
  AND itemplan = '26-0004455667'
  AND estado = 1;

-- 3. Registrar trazabilidad inmutable en bitácora de auditoría de quiebres
INSERT INTO tb_log_quiebres_oc (
    itemplan, id_solicitud, id_usuario, fecha_registro, tipo_accion, observacion
) VALUES (
    '26-0004455667', '2026-09-00213', :idUsuario, CURRENT_TIMESTAMP, 
    'LIBERADO POR CANCELAR SOLICITUD', :justificacion
);

-- 4. Limpiar bandera de quiebre en planobra preservando el estado del Itemplan
UPDATE planobra
SET flg_presupuesto_oc = NULL,
    fecha_modificacion = CURRENT_TIMESTAMP,
    usuario_modificacion = :idUsuario
WHERE itemplan = '26-0004455667';

COMMIT;
```

---

## 5. Matriz de Trazabilidad y Dependencias

| Código | Tipo | Relación | Descripción del Impacto |
|---|---|---|---|
| [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) | Historia Prerrequisito | Insumo Directo | Provee la bandeja de quiebres OPEX y el listado de solicitudes retenidas. |
| [`HU-MAS-044`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-044/HU-MAS-044.md) | Historia Sucesora | Complemento Operativo | Dictamen de liberación presupuestal para solicitudes que sí son viables comercialmente. |
| [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md) | Proceso de Negocio | Origen Arquitectónico | Define la Capacidad 5 del flujo administrativo de regularización de órdenes OPEX. |

