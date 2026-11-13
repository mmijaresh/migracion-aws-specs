---
id: "HU-MAS-090"
title: "Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa"
epic: "Gestión de Obras y Procesos +Despliegue"
domain: "mas_despliegue"
bounded_context: "certificacion_compras"
parent_flow: "FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL"
flow_origin_path: "02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-088"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
legacy_reference:
  route: "SolicitudOcBolsa/getBandeja"
  permission_db_id: 452
  endpoint: "ItemplanBolsa/getDetalleLogSolBySolicitud"
target_architecture:
  frontend: "Angular 18+ (Material Dialog / Chronological Audit Table / Situation Badge)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Generated"
priority: "Low"
estimate_story_points: 6.00
estimated_hours:
  analysis: 6.00
  development: 6.00
  architecture: 2.00
  testing: 4.00
  total: 18.00
responsible: "Carlos Alvarado"
---

# Historia de Usuario Unificada: HU-MAS-090

## Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa

---

## 1. Definición y Metadatos de la Historia de Usuario

### 1.1 Ficha de Metadatos
* **Código de Historia:** `HU-MAS-090`
* **Título:** Inspección Histórica y Trazabilidad Cronológica de Movimientos de Solicitud de Bolsa
* **Sistema Origen:** Plan Obra 2.1 / GESOSIS / HubLean (+Despliegue)
* **Módulo:** Administrativo / Certificación y Compras - Orden de Compra IP Grupal
* **Bounded Context:** `certificacion_compras`
* **Dominio:** Más Despliegue (`mas_despliegue`)
* **Épica Madre:** `HL-134` (Mantenimiento de Presupuesto y Finanzas)
* **Flujo Relacionado:** [`FLUJO-MAS-ADM-OC-BANDEJA-GRUPAL`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_grupal.md)
* **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto `8084`)
* **Prerrequisito Obligatorio:** [`HU-MAS-088`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-088/HU-MAS-088.md) (Consola de Consulta y Monitoreo Multicriterio de Solicitudes de Orden de Compra Grupal)
* **Estimación:** **6.00 Story Points** (18.00 horas estimadas totales)

### 1.2 Declaración de Valor (User Story)
* **Como:** Gestor Móvil Telefónica / Gestor Integratel / Analista GETEC (Finanzas).
* **Quiero:** Consultar en una ventana modal interactiva la bitácora inmutable de eventos y transiciones de estado de una solicitud grupal específica, visualizando cronológicamente el estado anterior y nuevo, tipo de movimiento, comentarios, timestamps exactos y usuario ejecutor.
* **Para:** Disponer de una auditoría transparente y completa para esclarecer el ciclo de vida de la solicitud de bolsa, facilitando la rendición de cuentas sobre suspensiones por quiebre o atenciones de compra ante contingencias.

### 1.3 Perfilamiento y Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:** `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Requerido:** `mas_despliegue:solicitud_oc_grupal:log:read` (Permiso DB Legacy 452).
* **Claims Evaluados (ABAC):** `custom:segmento == "MAS_DESPLIEGUE"`.

---

## 2. Alcance y Reglas de Negocio Aplicables

### 2.1 Resumen del Alcance
* **Dentro del Alcance:**
  * Diálogo modal interactivo (`mdlLogMovimientoSolicitud`) invocado desde la acción "Ver Log" (`btnAccionVerLog`) de la bandeja de solicitudes grupales.
  * Recuperación asíncrona no bloqueante de los eventos históricos registrados en `log_solicitud_oc_bolsa`.
  * Grilla cronológica ordenada ascendentemente que expone 7 columnas de auditoría: Nro, Estado Anterior, Estado Nuevo, Tipo de Movimiento, Comentario, Usuario y Fecha.
  * Formateo especial para eventos asociados a contingencias de quiebre presupuestal (`tipo_movimiento IN (4,5)`), destacando la etiqueta `"Situación Quiebres"`.
  * Validación del código correlativo de solicitud ingresado (`MSG-MAS-OCG-005`).
* **Fuera del Alcance:**
  * Edición, alteración o purga de registros de bitácora (los logs son de solo lectura y estrictamente inmutables bajo `RN-GLO-001`).
  * Auditoría de obras unitarias no pertenecientes a la bolsa grupal.

### 2.2 Reglas de Negocio (SSOT)

| Código | Nombre de Regla | Condición Lógica / Validación Algorítmica |
|---|---|---|
| `RN-GLO-001` | Auditoría Inmutable del Sistema | Prohibición absoluta de edición o borrado de eventos en `log_solicitud_oc_bolsa`. Los registros se conservan de forma permanente e inalterable. |
| `RN-GLO-002` | Prerrequisito de Autenticación y Rol Activo | Exige sesión válida y posesión del scope `mas_despliegue:solicitud_oc_grupal:log:read`. |

---

## 3. Criterios de Aceptación (Escenarios BDD en Gherkin)

```gherkin
# language: es
@HU-MAS-090 @smoke @happy_path @modal_log
Escenario: Consulta exitosa del log de movimientos de una solicitud de bolsa
  Dado que el gestor visualiza la solicitud "SOL-BOL-2026-0001" en la grilla principal
  Cuando pulsa el botón "Ver Log" (.btn-search)
  Entonces el sistema abre el diálogo modal "mdlLogMovimientoSolicitud"
  Y recupera cronológicamente la bitácora de eventos desde "log_solicitud_oc_bolsa"
  Y despliega la tabla "tblLogMovimientos" mostrando el estado anterior, nuevo, tipo de movimiento, comentarios, usuario y timestamp exacto

@HU-MAS-090 @happy_path @quiebre_situation
Escenario: Identificación visual destacada de eventos de quiebre presupuestal
  Dado que la solicitud "SOL-BOL-2026-0001" registró un desvío a quiebre (tipo_movimiento = 4)
  Cuando se consulta el modal de bitácora
  Entonces la fila de dicho movimiento se resalta con el badge "lblSituacionQuiebreBadge"
  Y expone el motivo y comentario ingresado por el operador

@HU-MAS-090 @negative @missing_id
Escenario: Error ante código de solicitud no proporcionado
  Dado que se invoca la acción sin especificar el código de solicitud
  Cuando se envía la petición al backend
  Entonces el sistema rechaza la solicitud con el mensaje "MSG-MAS-OCG-005" ("Solicitud Grupal inválido.")
  Y no abre la ventana modal de bitácora
```

---

## 4. Especificación Técnica y Contratos de Integración

### 4.1 Endpoint REST y Contrato OpenAPI 3.0
* **Método y Ruta:** `GET /api/v1/mas-despliegue/solicitudes-oc-grupal/{codigoSolicitud}/logs`
* **Propósito:** Recuperar la secuencia cronológica de transiciones de estado de una solicitud grupal.
* **Parámetros de Ruta:** `codigoSolicitud` (String, formato alfanumérico o 14 dígitos).
* **Payload Response (JSON - 200 OK):**
  ```json
  {
    "codigoSolicitud": "20240010000001",
    "totalMovimientos": 2,
    "movimientos": [
      {
        "id": 8810,
        "numero": 1,
        "estadoAnterior": "INICIO",
        "estadoNuevo": "PENDIENTE",
        "tipoMovimiento": 1,
        "tipoMovimientoDescripcion": "CREACIÓN DE SOLICITUD",
        "comentario": "Emisión automática de solicitud de bolsa grupal",
        "usuario": "Carlos Alvarado",
        "fechaRegistro": "2026-11-10T14:30:00Z",
        "esSituacionQuiebre": false
      },
      {
        "id": 8815,
        "numero": 2,
        "estadoAnterior": "PENDIENTE",
        "estadoNuevo": "ATENDIDO",
        "tipoMovimiento": 2,
        "tipoMovimientoDescripcion": "LIQUIDACIÓN Y ATENCIÓN",
        "comentario": "Liquidación exitosa en SAP con OC-4500987123",
        "usuario": "Ana Lucía Méndez",
        "fechaRegistro": "2026-11-11T19:15:30Z",
        "esSituacionQuiebre": false
      }
    ]
  }
  ```

### 4.2 Query SQL Optimizada (Aurora PostgreSQL)
```sql
SELECT 
    l.id,
    l.tipo_movimiento,
    CASE l.tipo_movimiento
        WHEN 1 THEN 'CREACIÓN DE SOLICITUD'
        WHEN 2 THEN 'LIQUIDACIÓN Y ATENCIÓN'
        WHEN 3 THEN 'CANCELACIÓN'
        WHEN 4 THEN 'ENVÍO A QUIEBRE'
        WHEN 5 THEN 'LIBERACIÓN DE QUIEBRE'
        ELSE 'MOVIMIENTO REGULAR'
    END AS tipo_movimiento_descripcion,
    COALESCE(ep_ant.estado, 'INICIO') AS estado_anterior,
    COALESCE(ep_nue.estado, 'DESCONOCIDO') AS estado_nuevo,
    l.detalle AS comentario,
    COALESCE(u.nombre_completo, 'SISTEMA ORQUESTADOR') AS usuario,
    l.fecha_registro,
    (l.tipo_movimiento IN (4, 5)) AS es_situacion_quiebre
FROM certificacion_compras.log_solicitud_oc_bolsa l
INNER JOIN certificacion_compras.solicitud_oc_bolsa s ON l.solicitud_oc_bolsa_id = s.id
LEFT JOIN catalogos.estado_plan ep_ant ON l.estado_previo = ep_ant.id
LEFT JOIN catalogos.estado_plan ep_nue ON l.estado_nuevo = ep_nue.id
LEFT JOIN seguridad.usuario u ON l.usuario_id = u.id
WHERE s.codigo_solicitud = :codigoSolicitud
ORDER BY l.fecha_registro ASC;
```

---

## 5. Consideraciones Técnicas, Dependencias y Matriz CoE

* **Garantía de Inmutabilidad (`RN-GLO-001`):** La tabla `certificacion_compras.log_solicitud_oc_bolsa` no posee triggers ni endpoints de actualización o borrado (`UPDATE` o `DELETE` prohibidos por directiva de gobernanza).
* **Eficiencia de Consulta:** Endpoint ejecutado bajo `@Transactional(readOnly = true)` consumiendo índices en `solicitud_oc_bolsa_id`.
* **Matriz de Cumplimiento CoE:**
  * **API Government:** Contrato OpenAPI 3.0 con records inmutables Java 21 y DTOs tipados.
  * **Observabilidad:** Métrica Micrometer `mas_despliegue.log_solicitud.consultas` (Counter) y Timer de latencia.
  * **DevSecOps:** Scope granular `mas_despliegue:solicitud_oc_grupal:log:read`.

