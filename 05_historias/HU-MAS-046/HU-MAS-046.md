---
id: HU-MAS-046
title: "Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
successor_stories:
  - "HU-MAS-013"
applicable_business_rules:
  - "RN-MAS-005"
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/devolverObraQuiebreOpex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-046 -- Devolución y Rollback Transaccional de Obra OPEX a Estado Pre-Liquidado

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/devolverObraQuiebreOpex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de excepción y rollback transaccional para dictaminar la devolución formal de una obra de gasto corriente **OPEX** retenida en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2, 3)`). Cuando un quiebre presupuestal resulta insubsanable debido al agotamiento del saldo proyectado en la Línea OPEX de la fase activa o a incompatibilidades contables en la liquidación de partidas, el Administrador Financiero de Quiebres debe ingresar una justificación técnica obligatoria (10 a 512 caracteres) para ejecutar una transacción atómica ACID que:
1. Retrotrae el ciclo de vida del Itemplan desde `EN CERTIFICACIÓN` (`id_estado_plan = 22`) hacia `PRE-LIQUIDADO` (`id_estado_plan = 9`), conforme a `RN-MAS-005` y `RN-GLO-001`.
2. Cancela atómicamente la solicitud activa de quiebre (`estado = 3`, `"CANCELADO DESDE QUIEBRE"`).
3. Cancela sincronizadamente cualquier solicitud hermana vinculada (ej. si se devuelve una solicitud de certificación tipo 3, cancela la solicitud de edición tipo 2; y viceversa si se devuelve una edición tipo 2), erradicando condiciones de carrera y orfandad conforme a `RN-MAS-028`.
4. Restablece la bandera de quiebre presupuestal (`flg_presupuesto_oc = NULL`), retirando la obra de la bandeja de excepciones financieras (`RN-MAS-024`).
5. Registra la traza inmutable en la bitácora histórica de auditoría y devoluciones de obra (`tb_log_devoluciones_obra`) con identificador de origen `5` (`RN-GLO-001`).

*Nota de Modernización y Arquitectura:* En el sistema legacy, si bien el icono de devolución se renderizaba en la grilla, el equipo general de GETEC no podía operarlo al estar restringido en el código PHP a 2 identificadores hardcoded (`Cobra::usuariosPuedeHacerRollback`). En la arquitectura Target (Genesis / Spring Boot 3), esta restricción se subsana mediante perfilamiento RBAC formal basado en el rol `ROLE_ADMIN_FINANCIERO_QUIEBRES` y el scope OAuth2 `mas_despliegue:quiebres_opex:rollback`.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Administrador Financiero / Supervisor Autorizado de Quiebres OPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una obra en quiebre presupuestal OPEX insubsanable e ingresar una justificación técnica obligatoria para dictaminar la devolución del Itemplan al estado `PRE-LIQUIDADO`.
* **Para:** Reabrir la instancia técnica de validación de obra para que la contrata ajuste partidas de mano de obra excedentes y concilie los montos con la Línea OPEX disponible sin generar desfases contables.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-046 @smoke @happy_path
Escenario: Devolución exitosa de obra OPEX a pre-liquidado con cancelación concurrente
  Dado que la solicitud de certificación OPEX "2026-08-00543" de la obra "26-0004455667" está en quiebre no subsanable
  Y la obra registra una solicitud de edición vinculada "2026-08-00542"
  Y el analista autenticado con scope "mas_despliegue:quiebres_opex:rollback" abre el modal "mdlDevolucionObraOpex"
  Cuando ingresa la justificación "Falta de saldo proyectado en Línea OPEX de la fase. Se devuelve para re-liquidación"
  Y pulsa el botón "Confirmar Devolución"
  Entonces el sistema ejecuta la transacción atómica
  Y actualiza la solicitud activa a estado CANCELADO (estado = 3) con motivo "CANCELADO DESDE QUIEBRE"
  Y cancela concurrentemente la solicitud hermana de edición a estado CANCELADO (estado = 3)
  Y registra el log de devolución con origen 5 en "tb_log_devoluciones_obra"
  Y actualiza el Itemplan al estado PRE-LIQUIDADO (idEstadoPlan = 9) limpiando "flg_presupuesto_oc"
  Y cierra el modal emitiendo el mensaje de éxito "MSG-MAS-SUC-046"

@HU-MAS-046 @negative @validation
Escenario: Bloqueo de confirmación por omisión de justificación
  Dado que el analista abre el diálogo de devolución de obra OPEX
  Cuando intenta confirmar la acción dejando el campo "txtComentarioDevolucionOpex" vacío
  Entonces el sistema bloquea el envío transaccional
  Y muestra la alerta obligatoria "MSG-MAS-QBO-008"
  Y no aplica ningún cambio sobre el Itemplan ni sobre las solicitudes

@HU-MAS-046 @alternative @cancel
Escenario: Descarte del diálogo de devolución de obra OPEX
  Dado que el analista abrió el modal de devolución
  Cuando hace clic en el botón "Cancelar"
  Entonces el modal se cierra inmediatamente
  Y la obra permanece en su estado actual dentro de la bandeja de quiebres OPEX
```

---

## 3. Reglas de Negocio y Validaciones (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-005` | Retorno por Rechazo de Liquidación a Estado PRE-LIQUIDADO | El rollback en quiebres retrotrae la obra a `PRE-LIQUIDADO` (`idEstadoPlan = 9`) para reabrir el ajuste de partidas con la contrata. | Máquina de Estados |
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente a obras bajo modalidad presupuestaria de gasto corriente (OPEX), sin elementos PEP. | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La ejecución del rollback limpia la marca de quiebre (`flg_presupuesto_oc = NULL`), permitiendo que el Itemplan retome su gestión. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Resuelve la solicitud detenida mediante retorno al punto de liquidación de partidas y cancelación sincronizada. | Resolución de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Transiciona el estado del Itemplan de forma atómica: $\text{idEstadoPlan: } 22 \text{ (EN CERTIFICACIÓN)} \longrightarrow 9 \text{ (PRE-LIQUIDADO)}$, garantizando la coherencia histórica del ciclo de vida y auditoría inmutable. | Ciclo de Vida del Itemplan |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Valida permisos transaccionales mediante scope `mas_despliegue:quiebres_opex:rollback` y rol `ROLE_ADMIN_FINANCIERO_QUIEBRES`. | Seguridad / Autorización |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-046`: `"La obra {itemplan} fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."`
* `MSG-MAS-QBO-008`: `"Debe Ingresar un comentario!"`
* `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
* `MSG-MAS-CNF-046`: `"¿Está seguro de realizar el rollback de la obra OPEX {itemplan}? Esta acción cancelará las solicitudes activas de compra y devolverá la obra a pre-liquidación."`

---

## 4. Especificación Técnica de Arquitectura Target

### 4.1 Contrato REST Target
* **Método y Ruta:** `POST /api/v1/mas-despliegue/opex/quiebres/rollback-preliquidado`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:rollback')")`
* **Request Payload (`RollbackObraOpexRequestDto`):**
  ```json
  {
    "itemplan": "26-0004455667",
    "codigoSolicitud": "2026-08-00543",
    "comentario": "Falta de saldo proyectado en Línea OPEX de la fase. Se devuelve para re-liquidación"
  }
  ```
* **Response Payload (`RollbackObraOpexResponseDto` - HTTP 200 OK):**
  ```json
  {
    "success": true,
    "codigoMensaje": "MSG-MAS-SUC-046",
    "mensaje": "La obra 26-0004455667 fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas.",
    "itemplan": "26-0004455667",
    "idEstadoPlan": 9,
    "estadoPlanDesc": "PRE-LIQUIDADO",
    "solicitudesCanceladas": [
      "2026-08-00543",
      "2026-08-00542"
    ],
    "timestamp": "2026-11-11T15:30:00Z"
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

-- 2. Cancelar solicitud de quiebre activa
UPDATE orden_compra_solicitud
SET estado = 3,
    usuario_cancela = :idUsuario,
    fecha_cancela = CURRENT_TIMESTAMP,
    motivo_cancela = 'CANCELADO DESDE QUIEBRE'
WHERE codigo_solicitud = '2026-08-00543';

-- 3. Cancelar solicitud hermana vinculada (tipo 2 o 3)
UPDATE orden_compra_solicitud
SET estado = 3,
    usuario_cancela = :idUsuario,
    fecha_cancela = CURRENT_TIMESTAMP,
    motivo_cancela = 'CANCELADO DESDE QUIEBRE'
WHERE itemplan = '26-0004455667'
  AND tipo_solicitud IN (2, 3)
  AND estado = 1
  AND codigo_solicitud <> '2026-08-00543';

-- 4. Registrar trazabilidad inmutable en bitácora de devoluciones (origen 5)
INSERT INTO tb_log_devoluciones_obra (
    itemplan, id_solicitud, id_usuario, fecha_registro, id_origen, comentario
) VALUES (
    '26-0004455667', '2026-08-00543', :idUsuario, CURRENT_TIMESTAMP, 5, :comentario
);

-- 5. Retrotraer Itemplan a PRE-LIQUIDADO (idEstadoPlan = 9) y limpiar quiebre
UPDATE planobra
SET id_estado_plan = 9,
    flg_presupuesto_oc = NULL,
    descripcion = 'ROLLBACK DESDE BANDEJA DE QUIEBRES OPEX : ' || :comentario
WHERE itemplan = '26-0004455667';

COMMIT;
```

---

## 5. Matriz de Trazabilidad y Dependencias

| Código | Tipo | Relación | Descripción del Impacto |
|---|---|---|---|
| [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) | Historia Prerrequisito | Insumo Directo | Provee la bandeja de quiebres OPEX y el listado de solicitudes retenidas para dictamen. |
| [`HU-MAS-013`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-013/HU-MAS-013.md) | Historia Sucesora | Consumidor Funcional | Recibe la obra en estado `PRE-LIQUIDADO` en la consola de validación de obra para ajuste de partidas. |
| [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md) | Proceso de Negocio | Origen Arquitectónico | Define la Capacidad 4 del flujo administrativo de regularización de órdenes OPEX. |

