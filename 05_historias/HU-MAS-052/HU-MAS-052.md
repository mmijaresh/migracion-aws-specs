---
id: HU-MAS-052
title: "Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable"
epic: "Más Despliegue / Módulo Administrativo (Presupuesto)"
domain: mas_despliegue
bounded_context: presupuesto
parent_flow: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-049"
successor_stories:
  - "HU-MAS-010"
  - "HU-MAS-021"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBoPep"
  permission_db_id: 320
  endpoint: "/delPepBolsa"
target_architecture:
  frontend: "Angular 18+ (Direct Action / Confirmation Modal / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: Medium
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-052 -- Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Presupuesto y Finanzas CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy:** `/getBoPep` (Permiso DB: `320`) $\longrightarrow$ `/delPepBolsa`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el componente operativo y transaccional para la **baja lógica controlada (*Soft Delete*)** de **Bolsas Presupuestales PEP** de proyectos de inversión de capital (**CAPEX**) en Más Despliegue. Provee un mecanismo seguro e irreversible para que el área de Finanzas y Control Presupuestal inhabilite la imputación de nuevas órdenes de compra sobre bolsas agotadas, vencidas o reasignadas territorialmente, garantizando:
1. **Preservación Estricta de Integridad Referencial:** Queda terminantemente prohibido el borrado físico (`DELETE`) en base de datos. Se actualiza el estado a `INACTIVO / CANCELADO` (`estado = 2`), protegiendo el histórico financiero de obras ya liquidadas o certificadas que consumieron fondos de dicho elemento PEP.
2. **Auditoría Forense e Inmutable (`RN-GLO-001`):** La transacción registra de manera indeleble el usuario cancelador (`usuario_cancela`) y el timestamp exacto del servidor (`fecha_cancela = CURRENT_TIMESTAMP`), insertando adicionalmente un evento en la tabla de auditoría.
3. **Bloqueo Inmediato Downstream (`RN-MAS-013`):** Al transitar a estado inactivo, el motor de cotizaciones y emisión de órdenes de compra CAPEX ([`HU-MAS-010`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-010/HU-MAS-010.md), [`HU-MAS-021`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-021/HU-MAS-021.md)) bloquea cualquier intento de imputación de fondos contra dicha combinatoria.
4. **Control de Acción Contextual en UI:** El icono de inactivación (`icnAccionEliminarBolsa`) solo se renderiza para bolsas con `estado = 1` (ACTIVO) y usuarios con el scope `mas_despliegue:presupuesto:bolsa_pep:delete`, exigiendo confirmación explícita mediante el diálogo `mdlConfirmarInactivacionBolsa` (`MSG-MAS-CNF-052`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista GETEC / Supervisor Financiero CAPEX (`ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`).
* **Quiero:** Inactivar de manera lógica una Bolsa Presupuestal PEP activa directamente desde la grilla de la consola, visualizando un diálogo de confirmación que detalle la bolsa y combinatoria afectada.
* **Para:** Impedir la imputación de nuevas cotizaciones y órdenes de compra sobre bolsas presupuestales agotadas o caducadas, resguardando la trazabilidad histórica de obras previas y cumpliendo con las normas de gobernanza financiera.

### 1.3 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)
* **Roles RBAC Autorizados (SSOT):** `ROLE_ANALISTA_GETEC`, `ROLE_ADMIN_FINANCIERO_QUIEBRES`.
* **Contrato de Seguridad OAuth2 / OIDC:**
  * **Scope Requerido:** `mas_despliegue:presupuesto:bolsa_pep:delete`
  * **Claims Evaluados (ABAC):**
    * `custom:segmento == "MAS_DESPLIEGUE"`
    * `custom:tipo_financiamiento == "CAPEX"`
* **Aislamiento de Bounded Context:** La acción de baja lógica opera estrictamente sobre el Bounded Context de `presupuesto` en Más Despliegue. No afecta bolsas de otros dominios ni líneas OPEX.

---

## 2. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
# language: es
@HU-MAS-052 @presupuesto @soft_delete @smoke @happy_path
Característica: Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable

  Antecedentes:
    Dado que el usuario autenticado posee el rol "ROLE_ANALISTA_GETEC"
    Y cuenta con el scope activo "mas_despliegue:presupuesto:bolsa_pep:delete"
    Y se encuentra en la consola principal de Bolsas PEP ("HU-MAS-049")

  @happy_path
  Escenario: Baja lógica exitosa de una bolsa PEP activa mediante confirmación
    Dado que la bolsa con ID 1045, código PEP 1 "P-2026-02-4433", subproyecto "FTTH_SUR", estación "FO" y fase "2026" se encuentra en estado "ACTIVO" (estado = 1)
    Cuando el usuario pulsa el icono de eliminar "icnAccionEliminarBolsa" en dicha fila
    Entonces el sistema despliega el diálogo modal "mdlConfirmarInactivacionBolsa"
    Y exhibe el mensaje de confirmación "MSG-MAS-CNF-052" con los detalles de la bolsa
    Cuando el usuario hace clic en el botón "btnConfirmarInactivacionBolsa"
    Entonces el backend ejecuta una actualización transaccional estableciendo "estado = 2", fecha de cancelación actual y usuario de sesión
    Y no ejecuta ninguna sentencia física "DELETE"
    Y registra el evento en la tabla de auditoría inmutable
    Y retorna el código HTTP 200 OK con el mensaje de éxito "MSG-MAS-SUC-052": "La bolsa PEP P-2026-02-4433 para el subproyecto FTTH_SUR fue inactivada correctamente."
    Y el modal se cierra automáticamente
    Y la grilla actualiza el badge de la bolsa a "INACTIVO / CANCELADO" ocultando el icono de eliminación

  @business_rule @downstream_block
  Escenario: Bloqueo de imputación presupuestaria downstream sobre bolsa inactivada
    Dado que la bolsa con código PEP 1 "P-2026-02-4433" se encuentra en estado "INACTIVO" (estado = 2)
    Cuando un gestor intenta generar una orden de compra CAPEX imputando a dicha bolsa y subproyecto
    Entonces el motor de validación presupuestal ("RN-MAS-013") rechaza la operación
    Y emite la alerta indicando que la bolsa presupuestal seleccionada no se encuentra activa

  @negative @not_found_or_already_inactive
  Escenario: Intento de inactivación de una bolsa ya inactiva o inexistente
    Dado que una solicitud de inactivación concurrente intenta dar de baja la bolsa con ID 99999 o ya inactiva (estado = 2)
    Cuando se despacha la petición al microservicio
    Entonces el backend responde con código HTTP 404 Not Found o HTTP 409 Conflict
    Y emite el mensaje oficial "MSG-MAS-ERR-003": "No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva."
    Y no se altera el estado de ninguna entidad

  @alternative @cancel
  Escenario: Descarte de la acción de baja lógica en el modal de confirmación
    Dado que el usuario abrió el diálogo modal "mdlConfirmarInactivacionBolsa" para la bolsa con ID 1045
    Cuando hace clic en el botón "btnCancelarInactivacionBolsa" o presiona la tecla Escape
    Entonces el diálogo se cierra de forma inmediata
    Y la bolsa permanece en estado "ACTIVO" (estado = 1) sin sufrir modificaciones en base de datos
```

---

## 3. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La baja lógica de bolsa PEP aplica estrictamente sobre contenedores presupuestales de inversión de capital (CAPEX).
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** Al transitar a `estado = 2` (INACTIVO / CANCELADO), la bolsa queda inmediatamente bloqueada para imputación de nuevas cotizaciones, quiebres de presupuesto y órdenes de compra en todos los módulos de Más Despliegue.
* **`RN-GLO-001` (Auditoría Inmutable y Soft Delete Obligatorio):** Prohibición absoluta de sentencias SQL `DELETE`. Toda eliminación es lógica mediante `UPDATE bolsa_pep SET estado = 2, fecha_cancela = CURRENT_TIMESTAMP, usuario_cancela = :userSession WHERE id = :id AND estado = 1`. Se persiste además el registro histórico en `auditoria_bolsa_pep`.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Requiere sesión activa y posesión del scope `mas_despliegue:presupuesto:bolsa_pep:delete`.

---

## 4. Arquitectura y Especificación Técnica Resumida

### 4.1 Endpoints y Contratos REST

* **`PATCH /api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}/inactivar` (y alias semántico `DELETE /api/v1/mas-despliegue/presupuesto/bolsas-pep/{id}`):**
  * **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:bolsa_pep:delete')")`
  * **Path Variable:** `id` (`Long`, ID de la bolsa en `bolsa_pep`).
  * **Respuesta 200 OK:**
    ```json
    {
      "codigoMensaje": "MSG-MAS-SUC-052",
      "mensaje": "La bolsa PEP P-2026-02-4433 para el subproyecto FTTH_SUR fue inactivada correctamente.",
      "idBolsa": 1045,
      "nuevoEstado": 2,
      "fechaCancelacion": "2026-11-11T16:00:00Z",
      "usuarioCancelador": "calvarado"
    }
    ```
  * **Respuesta 404 / 409 Conflict:**
    ```json
    {
      "codigoMensaje": "MSG-MAS-ERR-003",
      "mensaje": "No se encontró la bolsa presupuestal especificada o ya se encuentra inactiva.",
      "timestamp": "2026-11-11T16:00:00Z"
    }
    ```

### 4.2 Modelo de Datos y Persistencia
* **Tabla Afectada:** `bolsa_pep` (PostgreSQL Aurora nodo Writer).
* **Campos Actualizados:** `estado = 2`, `fecha_cancela = CURRENT_TIMESTAMP`, `usuario_cancela = :principalName`.
* **Tabla de Auditoría:** `auditoria_bolsa_pep` (`accion = 'INACTIVAR_BOLSA_PEP'`).

### 4.3 Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant UI as Angular 18 (mdlConfirmarInactivacionBolsa)
    participant Gateway as AWS API Gateway (OAuth2/Cognito)
    participant Controller as BolsaPepController
    participant Service as BolsaPepService
    participant DB as Aurora PostgreSQL (Writer)

    Operador->>UI: 1. Clic en icono eliminar (icnAccionEliminarBolsa) en fila ID 1045
    UI->>UI: 2. Renderiza modal de confirmación con datos de bolsa (PEP1, Subproyecto, Estación)
    Operador->>UI: 3. Clic en "Confirmar Inactivación" (btnConfirmarInactivacionBolsa)
    UI->>UI: 4. Muestra spinner de espera spnInactivandoBolsa
    UI->>Gateway: 5. PATCH /api/v1/mas-despliegue/presupuesto/bolsas-pep/1045/inactivar
    Gateway->>Gateway: 6. Valida Bearer JWT y Scope mas_despliegue:presupuesto:bolsa_pep:delete
    Gateway->>Controller: 7. Despacha solicitud con claims de usuario
    Controller->>Service: 8. inactivarBolsaPep(1045, username)
    activate Service
    Service->>DB: 9. BEGIN TRANSACTION (READ_COMMITTED)
    Service->>DB: 10. UPDATE bolsa_pep SET estado = 2, fecha_cancela = NOW(), usuario_cancela = ? WHERE id = 1045 AND estado = 1
    DB-->>Service: 11. Rows affected = 1
    alt Rows affected == 0 (Inexistente o ya inactiva)
        Service->>DB: 12. ROLLBACK TRANSACTION
        Service-->>Controller: 13. Throw EntityNotFoundException(MSG-MAS-ERR-003)
        Controller-->>UI: 14. HTTP 404 / 409 (MSG-MAS-ERR-003)
        UI->>Operador: 15. Notificación Toast de error
    else Rows affected == 1 (Éxito)
        Service->>DB: 16. INSERT INTO auditoria_bolsa_pep (accion, id_bolsa, usuario, fecha)
        Service->>DB: 17. COMMIT TRANSACTION
        deactivate Service
        Service-->>Controller: 18. BolsaPepInactivadaDto (MSG-MAS-SUC-052)
        Controller-->>UI: 19. HTTP 200 OK con payload de confirmación
        UI->>UI: 20. Cierra modal y actualiza badge de fila a INACTIVO
        UI->>Operador: 21. Notificación Toast verde de éxito
    end
```

---

## 5. Matriz de Trazabilidad y Riesgos

### 5.1 Matriz de Trazabilidad
| Requerimiento Funcional | Regla de Negocio | Componente UI / Frontend | Servicio / Backend | Endpoint REST | Criterio de Aceptación |
|---|---|---|---|---|---|
| Despliegue de Confirmación | `RN-GLO-002` | `icnAccionEliminarBolsa`, `mdlConfirmarInactivacionBolsa` | `BolsaPepController` | N/A (Frontend) | Escenario 1 (Apertura modal) |
| Actualización Soft Delete | `RN-GLO-001` | `btnConfirmarInactivacionBolsa` | `BolsaPepService` | `PATCH /bolsas-pep/{id}/inactivar` | Escenario 1 (Baja lógica exitosa) |
| Bloqueo Downstream | `RN-MAS-013` | Grilla Consola Bolsas | Motor de Cotizaciones | Downstream APIs | Escenario 2 (Bloqueo downstream) |
| Auditoría Inmutable | `RN-GLO-001` | N/A (Persistencia) | `BolsaPepService` | `PATCH /bolsas-pep/{id}/inactivar` | Escenario 1 (Log auditoría) |
| Descarte de Acción | N/A | `btnCancelarInactivacionBolsa` | N/A (Frontend) | N/A | Escenario 4 (Cancelación modal) |

### 5.2 Gestión de Riesgos y Mitigación
* **Riesgo 1: Ejecución accidental de borrado físico (`DELETE`) por scripts o refactorizaciones.**  
  *Mitigación:* Se implementa política estricta en base de datos revocando permisos de `DELETE` en la tabla `bolsa_pep` para el usuario de la aplicación en producción; solo se otorgan permisos de `SELECT`, `INSERT` y `UPDATE`.
* **Riesgo 2: Modificación concurrente de la misma bolsa por dos operadores simultáneos.**  
  *Mitigación:* La cláusula `WHERE id = :id AND estado = 1` asegura que solo una transacción efectúe el cambio a `estado = 2`; la segunda transacción obtiene 0 filas afectadas y responde limpiamente con `MSG-MAS-ERR-003` sin corrupción de datos.
* **Riesgo 3: Desalineación con SAP ERP tras la baja lógica de la bolsa.**  
  *Mitigación:* La inactivación en HubLean solo bloquea la apertura de nuevos compromisos presupuestales locales; no altera los saldos contables en SAP PS, manteniendo la coherencia financiera entre ambos sistemas.

