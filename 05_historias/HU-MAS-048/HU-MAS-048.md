---
id: HU-MAS-048
title: "Liberación Administrativa Directa de Solicitud en Quiebre OPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-OPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-043"
successor_stories:
  - "HU-MAS-016"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaQuiebreOpex"
  permission_db_id: 337
  endpoint: "/liberarQuiebreAdmOpex"
target_architecture:
  frontend: "Angular 18+ (Direct Action / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: Low
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-048 -- Liberación Administrativa Directa de Solicitud en Quiebre OPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres OPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md)  
> **Ruta Legacy:** `/getBandejaQuiebreOpex` (Permiso DB: `337`) $\longrightarrow$ `/liberarQuiebreAdmOpex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de excepción ejecutiva y liberación administrativa acelerada ("fast-track") para solicitudes de **Orden de Compra OPEX** (gasto corriente) retenidas en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2, 3)`). Diseñado para escenarios de contingencia operativa urgente, autorizaciones verbales o acuerdos de comités ejecutivos donde la inversión cuenta con respaldo presupuestal gerencial en la Línea OPEX, este procedimiento permite a las Jefaturas de GETEC y Supervisores Financieros autorizados:
1. Destrabar de forma directa y unitaria la solicitud de compra sin exigir formularios complejos de reasignación manual de combinatorias ni selección en grillas de cuentas (`HU-MAS-044`, `HU-MAS-045`).
2. Limpiar atómicamente la bandera de contingencia presupuestal (`flg_presupuesto_oc = NULL`) en la obra (`planobra`), seteando `flg_liberacion = 1` y registrando al supervisor responsable y la marca temporal de atención conforme a `RN-MAS-024`.
3. Registrar la traza inmutable en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'` conforme a `RN-MAS-028` y `RN-GLO-001`.
4. Derivar la solicitud de forma inmediata a la bandeja de atención masiva de compras OPEX (`/upMasiOcMenOpex`), garantizando la continuidad operativa sin demoras burocráticas.
5. Erradicar la vulnerabilidad de seguridad legacy donde la autorización dependía de listas de identificadores de usuario hardcodeados en código PHP (`Cobra::usuariosLiberarQuiebreAdm`), sustituyéndola por gobernanza moderna basada en claims y scopes OAuth2/ABAC (`mas_despliegue:quiebres_opex:liberar_admin`) conforme a `RN-GLO-002`.

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Jefatura GETEC o Supervisor Financiero autorizado (`ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra OPEX en quiebre que posea visto bueno gerencial y confirmar su liberación administrativa directa en un diálogo de confirmación.
* **Para:** Levantar la contingencia presupuestal de inmediato, limpiar la bandera de quiebre y transferir la solicitud al circuito de atención de compras con trazabilidad de auditoría, destrabando obras críticas con agilidad y control.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-MAS-048 @smoke @happy_path
Escenario: Liberación administrativa directa exitosa por supervisor autorizado en OPEX
  Dado que una solicitud de creación de OC OPEX "2026-10-00199" de la obra "26-0005566778" está en quiebre presupuestal
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_opex:liberar_admin"
  Cuando pulsa sobre el icono de liberación administrativa directa y confirma la operación en el diálogo
  Entonces el sistema ejecuta la liberación sin exigir formulario de cambio de combinatoria
  Y actualiza la obra limpiando la bandera "flg_presupuesto_oc = NULL" y seteando "flg_liberacion = 1"
  Y asienta la traza de auditoría en "log_bandeja_quiebre" con tipo "LIBERADO" y comentario "ADMINISTRATIVO"
  Y cierra el diálogo desplegando la notificación "MSG-MAS-SUC-048"
  Y remueve el registro de la bandeja de quiebres OPEX

@HU-MAS-048 @security @unauthorized
Escenario: Bloqueo de liberación administrativa OPEX para usuario sin scope autorizado
  Dado que un usuario sin el scope "mas_despliegue:quiebres_opex:liberar_admin" intenta invocar el endpoint de liberación directa
  Cuando el backend procesa la petición
  Entonces responde con estado HTTP 403 Forbidden
  Y emite el mensaje de rechazo oficial "MSG-MAS-QBR-009"
  Y no aplica ninguna modificación en base de datos

@HU-MAS-048 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación administrativa OPEX
  Dado que el supervisor abrió el diálogo de confirmación de liberación directa
  Cuando hace clic en el botón "Cancelar"
  Entonces el diálogo se cierra inmediatamente
  Y la solicitud permanece intacta en estado de quiebre dentro de la bandeja OPEX
```

---

## 3. Reglas de Negocio y Validaciones (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-MAS-010` | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | Aplica exclusivamente a solicitudes OPEX, sin involucrar elementos PEP. | Clasificación Presupuestal |
| `RN-MAS-024` | Consistencia Contable OPEX y Unicidad de OC | La liberación administrativa limpia de forma atómica la bandera `flg_presupuesto_oc = NULL`, setea `flg_liberacion = 1` y registra al supervisor responsable y la fecha-hora de atención. | Transición de Estado |
| `RN-MAS-028` | Bifurcación de Solicitudes y Derivación a Quiebres | Registra la auditoría en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'`. | Auditoría de Excepción |
| `RN-GLO-001` | Secuencia Obligatoria de Estados del Itemplan | Mantiene la coherencia de estados de la obra sin regresiones arbitrarias. | Integridad de Ciclo de Vida |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige token válido con scope `mas_despliegue:quiebres_opex:liberar_admin`. Erradica el acoplamiento a IDs de usuario legacy. | Seguridad / Autorización |

### Mensajería Oficial del Sistema
* `MSG-MAS-SUC-048`: `"La solicitud {codigoSolicitud} de la obra {itemplan} fue liberada administrativamente con éxito."`
* `MSG-MAS-QBO-009`: `"No se encontró el código de solicitud o Itemplan."`
* `MSG-MAS-QBR-009`: `"Acción no autorizada: requiere privilegios de supervisión financiera."`
* `MSG-MAS-CNF-048`: `"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud OPEX {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."`

---

## 4. Especificación Técnica de Arquitectura Target

### 4.1 Contrato REST Target
* **Método y Ruta:** `POST /api/v1/mas-despliegue/opex/quiebres/liberar-administrativo`
* **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:quiebres_opex:liberar_admin')")`
* **Request Payload (`LiberarQuiebreAdmOpexRequestDto`):**
  ```json
  {
    "itemplan": "26-0005566778",
    "codigoSolicitud": "2026-10-00199"
  }
  ```
* **Response Payload (`LiberarQuiebreAdmOpexResponseDto` - HTTP 200 OK):**
  ```json
  {
    "success": true,
    "codigoMensaje": "MSG-MAS-SUC-048",
    "mensaje": "La solicitud 2026-10-00199 de la obra 26-0005566778 fue liberada administrativamente con éxito.",
    "itemplan": "26-0005566778",
    "codigoSolicitud": "2026-10-00199",
    "flgLiberacion": 1,
    "flgPresupuestoOc": null,
    "tipoAccion": "ADMINISTRATIVO",
    "timestamp": "2026-11-11T15:40:00Z"
  }
  ```

### 4.2 Lógica Transaccional ACID en Aurora PostgreSQL
```sql
BEGIN;

-- 1. Bloqueo pesimista del Itemplan
SELECT id_estado_plan, flg_presupuesto_oc 
FROM planobra 
WHERE itemplan = '26-0005566778' 
FOR UPDATE;

-- 2. Limpiar quiebre presupuestal y marcar liberación en planobra
UPDATE planobra
SET flg_presupuesto_oc = NULL,
    flg_liberacion = 1,
    usuario_liberacion = :idUsuario,
    fecha_liberacion = CURRENT_TIMESTAMP,
    fecha_modificacion = CURRENT_TIMESTAMP,
    usuario_modificacion = :idUsuario
WHERE itemplan = '26-0005566778';

-- 3. Asentar traza inmutable en log_bandeja_quiebre
INSERT INTO log_bandeja_quiebre (
    itemplan, id_solicitud, id_usuario, fecha_registro, tipo, modulo, comentario
) VALUES (
    '26-0005566778', '2026-10-00199', :idUsuario, CURRENT_TIMESTAMP,
    'LIBERADO', 'MAS DESPLIEGUE', 'ADMINISTRATIVO'
);

COMMIT;
```

---

## 5. Matriz de Trazabilidad y Dependencias

| Código | Tipo | Relación | Descripción del Impacto |
|---|---|---|---|
| [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) | Historia Prerrequisito | Insumo Directo | Provee la bandeja de quiebres OPEX y el listado de solicitudes retenidas. |
| [`HU-MAS-016`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-016/HU-MAS-016.md) | Historia Sucesora | Consumidor Operativo | Procesa la solicitud liberada en la consola de atención masiva de compras. |
| [`FLUJO-MAS-ADM-QUIEBRE-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_opex.md) | Proceso de Negocio | Origen Arquitectónico | Define la Capacidad 6 del flujo administrativo de regularización de órdenes OPEX. |

