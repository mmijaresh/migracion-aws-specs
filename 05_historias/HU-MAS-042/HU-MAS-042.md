---
id: HU-MAS-042
title: "Liberación Administrativa Directa de Contingencia Presupuestal CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
successor_stories:
  - "HU-MAS-043"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-024"
  - "RN-MAS-028"
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/liberarQuiebreAdm"
target_architecture:
  frontend: "Angular 18+ (Direct Action / Confirmation Modal)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / Aurora PostgreSQL Transaccional"
status: Generated
priority: Low
estimate_story_points: 6.00
last_updated: "2026-11-11"
---

# HU-MAS-042 -- Liberación Administrativa Directa de Contingencia Presupuestal CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\longrightarrow$ `/liberarQuiebreAdm`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa el mecanismo de excepción ejecutiva y liberación administrativa acelerada ("fast-track") para solicitudes de **Orden de Compra CAPEX** retenidas en la **Bandeja de Quiebres** (`flg_presupuesto_oc IN (1, 2)`). Diseñado para escenarios de contingencia operativa urgente, autorizaciones verbales o acuerdos de comités ejecutivos donde la inversión cuenta con respaldo presupuestal gerencial, este procedimiento permite a las Jefaturas de GETEC y Supervisores Financieros autorizados:
1. Destrabar de forma directa y unitaria la solicitud de compra sin exigir formularios complejos de reasignación de partidas ni sustitución de PEP (`HU-MAS-038`).
2. Limpiar atómicamente la bandera de contingencia presupuestal (`flg_presupuesto_oc = NULL`) en la obra (`planobra`), registrando el usuario supervisor y la marca temporal de atención conforme a `RN-MAS-024`.
3. Registrar la traza inmutable en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'` conforme a `RN-MAS-028` y `RN-GLO-001`.
4. Derivar la solicitud de forma inmediata a la bandeja de atención masiva de compras (`/upMasiOcMen`), garantizando la continuidad operativa sin demoras burocráticas.
5. Erradicar la vulnerabilidad de seguridad legacy donde la autorización dependía de listas de identificadores de usuario hardcodeados (`Cobra::usuariosLiberarQuiebreAdm`), sustituyéndola por gobernanza moderna basada en claims y scopes OAuth2/ABAC (`RN-GLO-002`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Jefatura GETEC o Supervisor Financiero autorizado (`ROLE_ADMIN_FINANCIERO_QUIEBRES`, `ROLE_JEFATURA_GETEC`).
* **Quiero:** Seleccionar una solicitud de Orden de Compra CAPEX en quiebre que posea visto bueno gerencial y confirmar su liberación administrativa directa en un diálogo de confirmación.
* **Para:** Levantar la contingencia presupuestal de inmediato, limpiar la bandera de quiebre y transferir la solicitud al circuito de atención de compras con trazabilidad de auditoría, destrabando obras críticas con agilidad y control.

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Supervisores financieros con atribuciones de gestión de excepciones.
  * `ROLE_JEFATURA_GETEC`: Jefaturas operativas facultadas para autorizar trámites expeditos.
* **Scope OAuth2 Requerido:**
  * `mas_despliegue:quiebres_capex:liberar_admin`
* **Claims ABAC Evaluados:**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:nivel_atribucion == "SUPERVISOR"`
* **Directiva de Mitigación de Antipatrón Legacy:** En el sistema legacy, el backend utilizaba una lista rígida hardcodeada de IDs (`Cobra::usuariosLiberarQuiebreAdm`). En la arquitectura To-Be, se valida dinámicamente el scope OAuth2 firmado en el token JWT, retornando `HTTP 403 Forbidden` (`MSG-MAS-QBR-009`) ante cualquier intento no autorizado.

### 2.2 Reglas de Negocio Vinculadas
* `RN-MAS-010`: Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX (aplica a solicitudes CAPEX en quiebre).
* `RN-MAS-024`: Unicidad de Orden de Compra y Ausencia de Quiebres (limpieza atómica `flg_presupuesto_oc = NULL`, registro de usuario y timestamp de atención).
* `RN-MAS-028`: Bifurcación de Solicitudes y Derivación a Quiebres (auditoría en `log_bandeja_quiebre` con tipo `'LIBERADO'`, módulo `'MAS DESPLIEGUE'` y comentario `'ADMINISTRATIVO'`).
* `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan (preserva la coherencia de estados de la obra sin regresiones arbitrarias).
* `RN-GLO-002`: Prerrequisito de autenticación, rol activo RBAC y scope JWT supervisor.

### 2.3 Matriz de Mensajería Oficial (SSOT)
| Código Mensaje | Tipo | Texto Oficial | Disparador / Contexto |
|---|---|---|---|
| `MSG-MAS-SUC-042` | Éxito | `"La solicitud {codigoSolicitud} de la obra {itemplan} fue liberada administrativamente con éxito."` | Liberación administrativa directa confirmada en base de datos. |
| `MSG-MAS-QBR-008` | Error | `"No se encontró el código de solicitud o Itemplan."` | Identificador de solicitud inexistente o desincronizado. |
| `MSG-MAS-QBR-009` | Error / Bloqueo | `"Acción no autorizada: requiere privilegios de supervisión financiera."` | Usuario sin scope supervisor intenta invocar el endpoint. |
| `MSG-MAS-CNF-042` | Confirmación | `"¿Está seguro de que desea ejecutar la liberación administrativa directa para la solicitud {codigoSolicitud}? Esta acción quedará registrada bajo su responsabilidad en la bitácora financiera."` | Diálogo modal previo a la confirmación de la atribución especial. |

---

## 3. Comportamiento de Interfaz y Criterios de Aceptación (BDD)

### 3.1 Componentes de Interfaz To-Be
* **`icnAccionLiberarAdm` (Icono Interactivo):** Icono con diseño de escudo/autorización en la grilla, visible únicamente si el usuario posee el scope `mas_despliegue:quiebres_capex:liberar_admin`.
* **`mdlConfirmarLiberacionAdmin` (Modal Dialog):** Diálogo modal sobrio (450px de ancho) con advertencia de responsabilidad ejecutiva.
* **`lblTituloModalLiberarAdmin` (Etiqueta):** Muestra el encabezado: *"Liberación Administrativa Directa"*.
* **`lblMensajeConfirmacionAdmin` (Etiqueta Informativa):** Muestra el texto de confirmación `MSG-MAS-CNF-042` detallando el Itemplan y el código de solicitud.
* **`btnEjecutarLiberacionAdmin` (Botón Principal):** Confirma la liberación directa. Muestra `spnLiberandoAdmin` y bloquea el botón para evitar doble submit.
* **`btnCancelarLiberarAdmin` (Botón Secundario):** Cierra el modal sin realizar modificaciones.

### 3.2 Escenarios BDD Gherkin

```gherkin
@HU-MAS-042 @smoke @happy_path
Escenario: Liberación administrativa directa exitosa por supervisor autorizado
  Dado que una solicitud de creación de OC "2026-06-00431" de la obra "26-0009988771" está en quiebre presupuestal
  Y el usuario autenticado posee el rol "ROLE_ADMIN_FINANCIERO_QUIEBRES" y el scope "mas_despliegue:quiebres_capex:liberar_admin"
  Cuando pulsa sobre el icono de liberación administrativa directa y confirma la operación en el diálogo
  Entonces el sistema ejecuta la liberación sin exigir formulario de cambio de PEP
  Y actualiza la obra limpiando la bandera "flg_presupuesto_oc = NULL"
  Y asienta la traza de auditoría en "log_bandeja_quiebre" con tipo "LIBERADO" y comentario "ADMINISTRATIVO"
  Y cierra el diálogo desplegando la notificación "MSG-MAS-SUC-042"
  Y remueve el registro de la bandeja de quiebres

@HU-MAS-042 @security @unauthorized
Escenario: Bloqueo de liberación administrativa para usuario sin scope autorizado
  Dado que un usuario sin el scope "mas_despliegue:quiebres_capex:liberar_admin" intenta invocar el endpoint de liberación directa
  Cuando el backend procesa la petición
  Entonces responde con estado HTTP 403 Forbidden
  Y emite el mensaje de rechazo oficial "MSG-MAS-QBR-009"
  Y no aplica ninguna modificación en base de datos

@HU-MAS-042 @alternative @cancel
Escenario: Cancelación de la confirmación de liberación administrativa
  Dado que el supervisor abrió el diálogo de confirmación de liberación directa
  Cuando hace clic en el botón "Cancelar"
  Entonces el diálogo se cierra inmediatamente
  Y la solicitud permanece intacta en estado de quiebre dentro de la bandeja
```

---

## 4. Arquitectura y Especificación Técnica Target

### 4.1 Contrato de API REST (OpenAPI 3.0)
* **Método y Ruta:** `POST /api/v1/mas-despliegue/capex/quiebres/liberar-administrativo`
* **Request DTO (`LiberarQuiebreAdminRequest`):**
  ```json
  {
    "codigoSolicitud": "2026-06-00431",
    "itemplan": "26-0009988771"
  }
  ```
* **Response DTO (`LiberarQuiebreAdminResponse`):**
  ```json
  {
    "codigoSolicitud": "2026-06-00431",
    "itemplan": "26-0009988771",
    "estadoLiberacion": "LIBERADO",
    "tipoLiberacion": "ADMINISTRATIVO",
    "flgPresupuestoOcLimpio": true,
    "timestamp": "2026-11-11T15:10:00Z",
    "mensaje": "La solicitud 2026-06-00431 de la obra 26-0009988771 fue liberada administrativamente con éxito."
  }
  ```

### 4.2 Modelo de Datos y Transaccionalidad ACID
La operación se ejecuta de forma atómica en **Amazon Aurora PostgreSQL**:
```sql
BEGIN;
-- 1. Bloqueo pesimista del registro del Itemplan
SELECT * FROM planobra WHERE itemplan = :itemplan FOR UPDATE;

-- 2. Limpiar la bandera de quiebre en planobra (RN-MAS-024)
UPDATE planobra
   SET flg_presupuesto_oc = NULL,
       usuario_atencion_quiebre = :usuarioAuditoria,
       fecha_atencion_quiebre = CURRENT_TIMESTAMP,
       fecha_modificacion = CURRENT_TIMESTAMP,
       usuario_modificacion = :usuarioAuditoria
 WHERE itemplan = :itemplan;

-- 3. Registrar auditoría transaccional inmutable (RN-MAS-028, RN-GLO-001)
INSERT INTO log_bandeja_quiebre (
    itemplan, codigo_solicitud, tipo_liberacion, modulo,
    comentario, usuario_registro, fecha_registro
) VALUES (
    :itemplan, :codigoSolicitud, 'LIBERADO', 'MAS DESPLIEGUE',
    'ADMINISTRATIVO', :usuarioAuditoria, CURRENT_TIMESTAMP
);
COMMIT;
```

---

## 5. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as "Jefatura / Supervisor Finanzas"
    participant UI as "Portal Obras (Angular 18+)"
    participant Gateway as "AWS API Gateway / Cognito"
    participant MS as "ms-obras-mas-despliegue"
    participant DB as "Amazon Aurora PostgreSQL"

    Supervisor->>UI: "1. Clic en 'Liberación Administrativa' (icnAccionLiberarAdm)"
    UI-->>Supervisor: "2. Despliega confirmación (mdlConfirmarLiberacionAdmin)"
    Supervisor->>UI: "3. Confirma operación (btnEjecutarLiberacionAdmin)"
    UI->>Gateway: "4. POST /api/v1/mas-despliegue/capex/quiebres/liberar-administrativo (Bearer JWT)"
    Gateway->>Gateway: "5. Valida token y scope 'mas_despliegue:quiebres_capex:liberar_admin'"
    Gateway->>MS: "6. Reenvía petición con claims de supervisor"
    
    activate MS
    Note over MS: Inicia Transacción @Transactional ACID
    MS->>DB: "7. SELECT * FROM planobra WHERE itemplan = ? FOR UPDATE"
    MS->>DB: "8. UPDATE planobra SET flg_presupuesto_oc = NULL, usuario/fecha_atencion"
    MS->>DB: "9. INSERT INTO log_bandeja_quiebre (LIBERADO / ADMINISTRATIVO)"
    DB-->>MS: "10. Confirmación de transacción (COMMIT)"
    deactivate MS

    MS-->>Gateway: "11. HTTP 200 OK (LiberarQuiebreAdminResponse)"
    Gateway-->>UI: "12. HTTP 200 OK"
    UI-->>Supervisor: "13. Cierra modal, remueve fila y muestra MSG-MAS-SUC-042"
```

---

## 6. Trazabilidad y Dependencias
* **Historias Precedentes:** [`HU-MAS-037`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-037/HU-MAS-037.md) (Consulta y filtrado en bandeja de quiebres).
* **Historias Sucesoras:** [`HU-MAS-043`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-043/HU-MAS-043.md) (Bandeja de Consulta y Filtrado Multicriterio de Solicitudes en Quiebre OPEX).
* **Matriz de Operaciones:** Consolidado en fila 43 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv).

