---
id: HU-MAS-040
title: "Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
successor_stories:
  - "HU-MAS-013"
applicable_business_rules:
  - "RN-MAS-005"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/devolverObraQuiebreCapex"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / Modal Dialog Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: High
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-040 -- Devolución y Rollback Transaccional de Obra CAPEX a Estado Pre-Liquidado

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\longrightarrow$ `/devolverObraQuiebreCapex`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de excepción y rollback transaccional para dictaminar la devolución operativa y financiera de una obra de inversión **CAPEX** retenida en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2)`). Cuando un quiebre presupuestal resulta insubsanable o inviable debido a agotamiento de bolsa financiera PEP, incompatibilidad de partidas o inconsistencias graves en la liquidación técnica, el Analista de Finanzas/Quiebres debe ingresar una justificación técnica obligatoria (10 a 512 caracteres) para ejecutar una transacción atómica ACID que:
1. Retrotrae el ciclo de vida del Itemplan desde `EN CERTIFICACIÓN` (`id_estado_plan = 22`) hacia `PRE-LIQUIDADO` (`id_estado_plan = 9`), conforme a `RN-MAS-005` y `RN-GLO-001`.
2. Cancela atómicamente la solicitud activa de quiebre (`estado = 3`, `"CANCELADO DESDE QUIEBRE"`).
3. Cancela sincronizadamente cualquier solicitud hermana concurrente (ej. cancelación mutua entre solicitudes de certificación y de edición), erradicando condiciones de carrera y orfandad conforme a `RN-MAS-008` y `RN-MAS-028`.
4. Restablece la bandera de quiebre presupuestal (`flg_presupuesto_oc = NULL`), retirando la obra de la bandeja de excepciones financieras (`RN-MAS-024`).
5. Registra la traza inmutable en la bitácora histórica de auditoría y devoluciones de obra (`RN-GLO-001`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista Financiero de Quiebres CAPEX (`ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Seleccionar una obra en quiebre presupuestal insubsanable e ingresar un comentario técnico justificatorio para ordenar la devolución del Itemplan al estado `PRE-LIQUIDADO`.
* **Para:** Reabrir el proceso de revisión y ajuste de partidas por la empresa contratista colaboradora (EECC), cancelar sincronizadamente las solicitudes de compra vinculadas y limpiar la marca de quiebre en una única transacción atómica, garantizando la integridad presupuestal y operativa sin inconsistencias de estado.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Perfil exclusivo para dictaminar la devolución y cancelación de compromisos presupuestales en quiebre.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_capex:rollback`
* **Directiva de Mitigación de Antipatrón Legacy:** En el sistema legacy, el endpoint era invocado sin validación fina de roles en backend (`id_usuario` transmitido desde sesión no reforzada). En To-Be, se exige token JWT firmado con el scope de rollback, rechazando con código HTTP `403 Forbidden` cualquier intento de operador o contrata.

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-005`: Retorno por rechazo de liquidación retrotrae la obra a `PRE-LIQUIDADO` para reabrir la revisión de partidas.
* `RN-MAS-008`: Sincronización transaccional: cancela sincronizadamente cualquier trámite de edición o certificación vinculado.
* `RN-MAS-010`: Clasificación de proyectos de capital CAPEX y bolsas presupuestales.
* `RN-MAS-024`: Limpieza de marca de quiebre (`flg_presupuesto_oc = NULL`) tras resolución o devolución.
* `RN-MAS-028`: Bifurcación y resolución definitiva de solicitudes detenidas en quiebre.
* `RN-GLO-001`: Secuencia obligatoria de estados del Itemplan e inmutabilidad en la bitácora de auditoría.
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-040` | Éxito | `"La obra {itemplan} fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."` | Rollback transaccional concluido y confirmado en base de datos. |
| `MSG-MAS-QBR-007` | Advertencia | `"Debe Ingresar un comentario!"` | El analista intenta confirmar con justificación vacía o menor a 10 caracteres. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Identificador de solicitud inexistente o desincronizado. |
| `MSG-MAS-CNF-040` | Confirmación | `"¿Está seguro de realizar el rollback de la obra {itemplan}? Esta acción cancelará las solicitudes activas de compra y devolverá la obra a pre-liquidación."` | Modal de confirmación previo al envío transaccional. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`mdlDevolucionObra` (Modal Dialog):** Contenedor emergente de alerta preventiva que muestra el código de Itemplan, código de solicitud y saldo en quiebre.
* **`txtComentarioDevolucion` (Textarea):** Campo reactivo con validación `required`, longitud mínima de 10 y máxima de 512 caracteres. Contador dinámico al pie.
* **`btnConfirmarDevolucion` (Botón):** Dispara la mutación atómica contra el microservicio. Se deshabilita mientras el formulario sea inválido o esté en ejecución.
* **`btnCancelarDevolucion` (Botón):** Cierra el modal sin alterar datos.
* **`spnProcesandoDevolucion` (Spinner):** Indicador visual de espera mientras la transacción atómica opera en Aurora PostgreSQL.

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-040 @smoke @happy_path
Escenario: Devolución exitosa de obra a pre-liquidado con cancelación concurrente de solicitudes
  Dado que la solicitud de certificación "2026-04-00998" de la obra "26-0008877665" está en quiebre presupuestal
  Y la obra registra una solicitud de edición vinculada "2026-04-00997"
  Y el analista autenticado con scope "mas_despliegue:quiebres_capex:rollback" abre el modal "mdlDevolucionObra"
  Cuando ingresa la justificación "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC"
  Y pulsa el botón "Confirmar Devolución"
  Entonces el sistema ejecuta la transacción atómica
  Y actualiza la solicitud activa a estado CANCELADO (estado = 3) con motivo "CANCELADO DESDE QUIEBRE"
  Y cancela concurrentemente la solicitud hermana de edición a estado CANCELADO (estado = 3)
  Y registra el log de devolución en "tb_log_devoluciones_obra"
  Y actualiza el Itemplan al estado PRE-LIQUIDADO (idEstadoPlan = 9) limpiando "flg_presupuesto_oc"
  Y cierra el modal emitiendo el mensaje de éxito "MSG-MAS-SUC-040"

@HU-MAS-040 @negative @validation
Escenario: Bloqueo de confirmación por omisión de justificación
  Dado que el analista abre el diálogo de devolución de obra
  Cuando intenta confirmar la acción dejando el campo "txtComentarioDevolucion" vacío
  Entonces el sistema bloquea el envío transaccional
  Y muestra la alerta obligatoria "MSG-MAS-QBR-007"
  Y no aplica ningún cambio sobre el Itemplan ni sobre las solicitudes

@HU-MAS-040 @alternative @cancel
Escenario: Descarte del diálogo de devolución de obra
  Dado que el analista abrió el modal de devolución
  Cuando hace clic en el botón "Cancelar" o en la cruz de cierre
  Entonces el modal se cierra inmediatamente
  Y la obra permanece en su estado actual dentro de la bandeja de quiebres
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `POST /api/v1/mas-despliegue/capex/quiebres/rollback-preliquidado`
* **Request DTO (`RollbackObraRequest`):**
  ```json
  {
    "codigoSolicitud": "2026-04-00998",
    "itemplan": "26-0008877665",
    "comentario": "Falta de saldo en bolsa CAPEX. Se devuelve para ajuste de partidas por la EECC"
  }
  ```
* **Response DTO (`RollbackObraResponse`):**
  ```json
  {
    "codigoSolicitud": "2026-04-00998",
    "itemplan": "26-0008877665",
    "nuevoEstadoPlan": "PRE-LIQUIDADO",
    "idEstadoPlan": 9,
    "solicitudesCanceladas": [
      "2026-04-00998",
      "2026-04-00997"
    ],
    "timestamp": "2026-11-11T15:00:00Z",
    "mensaje": "La obra 26-0008877665 fue devuelta exitosamente al estado PRE-LIQUIDADO y las solicitudes asociadas fueron canceladas."
  }
  ```

### 4.2 Modelo de Datos y Transaccionalidad ACID
La operación se encapsula bajo `@Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)`:
1. Bloqueo pesimista del registro del Itemplan: `SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE`.
2. Actualización de solicitudes de compra asociadas:
   ```sql
   UPDATE orden_compra_solicitud
      SET estado = 3,
          descripcion_cancelacion = 'CANCELADO DESDE QUIEBRE',
          fecha_cancelacion = CURRENT_TIMESTAMP,
          usuario_cancelacion = :usuarioAuditoria
    WHERE itemplan = :itemplan
      AND estado IN (1, 2);
   ```
3. Inserción en bitácora de devoluciones:
   ```sql
   INSERT INTO tb_log_devoluciones_obra (
       itemplan, codigo_solicitud, estado_origen, estado_destino,
       comentario, usuario_registro, fecha_registro
   ) VALUES (
       :itemplan, :codigoSolicitud, 22, 9,
       :comentario, :usuarioAuditoria, CURRENT_TIMESTAMP
   );
   ```
4. Actualización del estado del Itemplan:
   ```sql
   UPDATE planobra
      SET id_estado_plan = 9,
          flg_presupuesto_oc = NULL,
          fecha_modificacion = CURRENT_TIMESTAMP,
          usuario_modificacion = :usuarioAuditoria
    WHERE itemplan = :itemplan;
   ```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Finanzas as "Analista Finanzas Quiebres"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Finanzas->>UI: "1. Clic en 'Devolver Obra' (mdlDevolucionObra)"
    UI-->>Finanzas: "2. Muestra modal solicitando justificación (txtComentarioDevolucion)"
    Finanzas->>UI: "3. Ingresa comentario y pulsa 'Confirmar Devolución'"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/rollback-preliquidado (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:rollback'"
    Gateway->>MS: "6. Reenvía petición con Claims de Usuario"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. SELECT ... FROM planobra WHERE itemplan = ? FOR UPDATE"
    MS->>DB: "8. UPDATE orden_compra_solicitud SET estado = 3 (Activa y Hermana)"
    MS->>DB: "9. INSERT INTO tb_log_devoluciones_obra (auditoría inmutable)"
    MS->>DB: "10. UPDATE planobra SET id_estado_plan = 9, flg_presupuesto_oc = NULL"
    DB-->>MS: "11. Transacción confirmada (COMMIT)"
    deactivate MS

    MS-->>Gateway: "12. HTTP 200 OK (RollbackObraResponse)"
    Gateway-->>UI: "13. HTTP 200 OK"
    UI-->>Finanzas: "14. Cierra modal y emite toast MSG-MAS-SUC-040"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:** [`HU-MAS-037`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) (Consulta y filtrado en bandeja de quiebres).
* **Historias Sucesoras:** [`HU-MAS-013`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-013/HU-MAS-013.md) (Gestión de Obras y Liquidación técnica de partidas reabiertas).
* **Matriz de Operaciones:** Consolidado en fila 41 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

