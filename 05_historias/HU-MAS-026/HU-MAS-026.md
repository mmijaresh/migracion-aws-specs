---
id: HU-MAS-026
title: "Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories: []
applicable_business_rules:
  - RN-MAS-023
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  messaging: Apache Kafka (Amazon MSK)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-026 -- Suspensión Presupuestal y Desvío de Solicitudes de OC a Bandeja de Quiebres CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Proyectos de Despliegue (`ROLE_GESTOR_DESPLIEGUE`) o Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`)
* **Quiero:** Seleccionar la acción de suspensión/quiebre (icono X roja) en cualquier solicitud en estado `PENDIENTE` que presente insuficiencia presupuestal en su bolsa PEP 2 o anomalías técnicas insubsanables en campo, abrir el modal emergente para seleccionar un motivo tipificado del catálogo de quiebres (`cboMotivoQuiebre`), redactar obligatoriamente una justificación circunstanciada (`txtComentarioQuiebre`), validar que el subproyecto no tenga directiva de no-rechazo activa, y confirmar la derivación atómica
* **Para:** Suspender ordenadamente las solicitudes que no pueden cerrarse financieramente por falta de cupo presupuestal o incidencias de ejecución (`RN-MAS-023`), enrutándolas a la célula especializada de Finanzas y Control Presupuestal en la **Bandeja de Quiebres Capex** para la ampliación de bolsas o corrección técnica sin generar pasivos ocultos (`RN-GLO-001`, `RN-GLO-002`).

## 2. Reglas de Negocio (RN)
* `RN-MAS-023` [Control de Techo Presupuestal PEP 2 y Derivación Mandatoria a Quiebres]: Si una solicitud en proceso de atención evidencia saldo insuficiente en la bolsa PEP 2 asignada o incompatibilidad presupuestal insubsanable, debe suspenderse inmediatamente y derivarse a la Bandeja de Quiebres Capex con tipificación obligatoria.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Toda derivación a quiebre persiste de forma atómica el identificador de usuario (`usuario_rechazo`), la marca de tiempo exacta (`fecha_rechazo`), el motivo tipificado (`idMotivoQuiebre`), la justificación técnica y genera un nuevo registro histórico en `log_bandeja_quiebre`.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La suspensión bloquea y remueve la solicitud de la bandeja operativa activa, evitando que otros gestores intenten atender concurrentemente la misma orden de compra.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_GESTOR_DESPLIEGUE` o `ROLE_ADMIN_OC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:divert_quiebre`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas-despliegue/orden-compra/capex/quiebre/motivos` → Retorna la lista tipificada de motivos oficiales de quiebre (200 OK / 403 Forbidden).
  * `POST /api/v1/mas-despliegue/orden-compra/capex/quiebre/derivar` → Procesa la derivación a la bandeja de quiebres, actualizando el maestro de obra y registrando la traza de auditoría (200 OK / 400 Bad Request / 403 Forbidden / 404 Not Found / 409 Conflict / 422 Unprocessable Entity).
* **Modelo Relacional (DDL SQL):**
  * Transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` sobre Amazon Aurora PostgreSQL.
  * Verificación de directiva de subproyecto (`permite_rechazo = true`).
  * Actualización de `planobra` (`id_motivo_quiebre = :idMotivo`, `comentario_quiebre = :comentario`, `usuario_rechazo = :usuario`, `fecha_rechazo = NOW()`).
  * Inserción histórica en `log_bandeja_quiebre` y `log_auditoria_orden_compra`.
* **Mensajería Asíncrona (Apache Kafka):**
  * Publicación de evento CloudEvents 1.0 en el topic `telecom.mas-despliegue.orden-compra.derivada-quiebre-capex.v1` con partition key igual a `itemplan`.
* **Frontend Angular 18+:**
  * Componente modal `DesvioQuiebreModalComponent` (`MatDialog`) con carga asíncrona de catálogo de motivos y validaciones reactivas de texto justificativo.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-026 @smoke @happy_path
Scenario: Derivación exitosa de solicitud de OC a Bandeja de Quiebres Capex
  Given el usuario con rol "ROLE_GESTOR_DESPLIEGUE" y scope "mas_despliegue:orden_compra_capex:divert_quiebre" visualiza la bandeja de OC CAPEX
  And la solicitud "2026-03-00045" en estado "PENDIENTE" presenta insuficiencia de saldo presupuestal en su bolsa PEP 2
  When hace clic en el icono "icnSuspenderQuiebre"
  And en el modal "mdlDesvioQuiebre" selecciona el motivo "SIN SALDO EN BOLSA PEP 2" en "cboMotivoQuiebre"
  And redacta "Se requiere ampliación de presupuesto PEP 2 en Finanzas" en "txtComentarioQuiebre"
  And pulsa el botón "btnConfirmarQuiebre"
  Then el backend procesa la suspensión atómicamente
  And actualiza el motivo y justificación de quiebre en el maestro de obra
  And registra el evento en "log_bandeja_quiebre"
  And emite la notificación flotante "La solicitud se derivó satisfactoriamente a la Bandeja de Quiebres Capex." (MSG-MAS-SUC-011)
  And publica el evento Kafka "telecom.mas-despliegue.orden-compra.derivada-quiebre-capex.v1"
  And remueve o actualiza la solicitud en la bandeja operativa activa

@HU-MAS-026 @negative @missing_comment
Scenario: Bloqueo de confirmación por comentario de justificación vacío
  Given el modal "mdlDesvioQuiebre" abierto con un motivo seleccionado
  When el usuario intenta confirmar dejando el campo "txtComentarioQuiebre" en blanco
  Then el sistema bloquea el avance y despliega la advertencia "Debe ingresar un comentario" (MSG-MAS-ADM-004)

@HU-MAS-026 @negative @missing_reason
Scenario: Bloqueo de confirmación por omisión de selección de motivo de quiebre
  Given el modal "mdlDesvioQuiebre" abierto con comentario redactado
  When el usuario intenta confirmar sin seleccionar ninguna opción en "cboMotivoQuiebre"
  Then el sistema detiene la operación y muestra la alerta "Debe seleccionar un motivo" (MSG-MAS-ADM-005)

@HU-MAS-026 @negative @policy_no_rejection
Scenario: Bloqueo de desvío por política institucional de no-rechazo en el subproyecto
  Given una solicitud perteneciente a un subproyecto configurado con restricción de no-rechazo activa
  When el analista intenta derivar la solicitud a quiebre
  Then el backend deniega la transacción con código HTTP 422 Unprocessable Entity
  And despliega el mensaje "HUBLEAN NO PERMITE RECHAZAR, COORDINAR CON EL ADMINISTRADOR DEL SISTEMA." (MSG-MAS-ADM-006)
  And la solicitud conserva su estado original en la bandeja
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta transaccional backend $< 200\text{ ms}$ en $p95$ garantizando consistencia ACID inmediata.
* **Manejo de Transacciones:** Aislamiento transaccional `READ_COMMITTED` con inserción obligatoria en bitácora histórica y rollback ante fallos.
* **Seguridad y Auditoría:** Scope OAuth2 `mas_despliegue:orden_compra_capex:divert_quiebre` y trazabilidad inmutable conforme a directiva DevSecOps.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-023`, `RN-GLO-001`, `RN-GLO-002`), catálogo de motivos documentado y precondición `HU-MAS-021` satisfecha.
* **DoD Checklist:** Pruebas unitarias con cobertura $\ge 85\%$, pruebas BDD automatizadas en verde, escaneo estático SonarQube sin observaciones y visores HTML interactivos verificados.

