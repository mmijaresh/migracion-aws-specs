---
id: HU-MAS-025
title: "Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories: []
applicable_business_rules:
  - RN-MAS-003
  - RN-GLO-001
  - RN-GLO-002
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  messaging: Apache Kafka (Amazon MSK)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-025 -- Validación y Confirmación de Anulación de Posición de Orden de Compra CAPEX

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica y Finanzas (`ROLE_GETEC`)
* **Quiero:** Seleccionar la acción de anulación (icono maletín/baja) en la bandeja sobre una solicitud de Anulación de Posición de OC (`tipo_solicitud = 4`) en estado `PENDIENTE`, visualizar el diálogo modal de confirmación con los datos de la obra y posición a desafectar, y confirmar la baja administrativa
* **Para:** Procesar formalmente la desvinculación y baja de posiciones de compra solicitadas para una obra en Más Despliegue, liberando las reservas presupuestarias en el elemento PEP 2 de SAP ERP (`RN-MAS-003`, `RN-GLO-001`), transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`) y regularizar el expediente de compras para su archivo o replanificación contractual.

## 2. Reglas de Negocio (RN)
* `RN-MAS-003` [Identificador Único y Trazabilidad de Solicitud de OC]: Toda solicitud de anulación de posición cuenta con un identificador correlativo unívoco anual y vincula estrictamente una única obra (Itemplan base), garantizando la integridad de la referencia contractual y la trazabilidad financiera.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Se almacena traza inmutable del usuario validador (`usuario_valida`), la fecha de resolución (`fecha_valida`), el motivo descriptivo de anulación y el cambio de estado en la bitácora transaccional.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La confirmación transaccional atómica previene que dos operadores procesen concurrentemente la misma solicitud de anulación de posición de compra o modifiquen solicitudes previamente cerradas.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:cancel_position`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/mas-despliegue/orden-compra/capex/anulacion-posicion/confirmar` → Confirma la anulación transaccional de la posición de compra, actualizando la solicitud al estado `ATENDIDO` y emitiendo el evento Kafka de baja (200 OK / 400 Bad Request / 403 Forbidden / 404 Not Found / 409 Conflict).
* **Modelo Relacional (DDL SQL):**
  * Transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` sobre Amazon Aurora PostgreSQL.
  * Actualización de `solicitud_orden_compra` (`estado = 2`, `usuario_valida = :usuario`, `fecha_valida = NOW()`, `observacion_valida = :motivo`).
  * Registro de auditoría transaccional en `log_auditoria_orden_compra`.
* **Mensajería Asíncrona (Apache Kafka):**
  * Publicación de evento CloudEvents 1.0 en el topic `telecom.mas-despliegue.orden-compra.posicion-anulada-capex.v1` con partition key igual a `itemplan`.
* **Frontend Angular 18+:**
  * Componente modal interactivo `ConfirmarAnulacionModalComponent` (`MatDialog`) con diseño reactivo, protección contra doble clic y retroalimentación mediante `MatSnackBar` / Toast.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-025 @smoke @happy_path
Scenario: Confirmación y anulación exitosa de posición de OC CAPEX
  Given el usuario con rol "ROLE_ADMIN_OC" y scope "mas_despliegue:orden_compra_capex:cancel_position" visualiza la bandeja de OC CAPEX
  And la solicitud de anulación "2026-03-00105" (tipo 4) se encuentra en estado "PENDIENTE"
  When hace clic en el icono "icnAnularPosicionOc"
  And en el modal de confirmación "mdlConfirmarAnulacion" pulsa el botón "btnConfirmarAnulacion"
  Then el sistema procesa la transacción atómicamente
  And actualiza la solicitud al estado "ATENDIDO" (estado = 2)
  And registra el usuario y fecha de validación en la entidad "solicitud_orden_compra"
  And emite la notificación flotante "Se confirmó la anulación de la posición de Orden de Compra satisfactoriamente." (MSG-MAS-SUC-010)
  And publica el evento Kafka "telecom.mas-despliegue.orden-compra.posicion-anulada-capex.v1"
  And actualiza la fila en la grilla reflejando el nuevo estado

@HU-MAS-025 @alternative @cancel_modal
Scenario: Cancelación del diálogo sin persistir cambios en base de datos
  Given el modal "mdlConfirmarAnulacion" desplegado
  When el analista pulsa el botón "btnCancelarAnulacion" o hace clic fuera del modal
  Then el sistema cierra el diálogo sin despachar peticiones al backend
  And la solicitud permanece intacta en estado "PENDIENTE"

@HU-MAS-025 @negative @concurrency
Scenario: Conflicto de concurrencia al intentar anular una solicitud ya procesada
  Given que otro operador atendió o canceló previamente la solicitud "2026-03-00105"
  When el usuario intenta confirmar la anulación
  Then el backend detecta el cambio de estado y retorna código HTTP 409 Conflict
  And el frontend despliega la alerta "SOLICITUD ATENDIDA / CANCELADA"

@HU-MAS-025 @negative @orphan_request
Scenario: Error de integridad por solicitud huérfana sin Itemplan en base de datos
  Given una solicitud corrupta sin relación válida a un Itemplan
  When el sistema intenta procesar la anulación
  Then retorna código HTTP 422 Unprocessable Entity
  And despliega el mensaje de error "Error interno: la solicitud no cuenta con Itemplan asociado." (MSG-MAS-ADM-007)
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta transaccional backend $< 200\text{ ms}$ en $p95$ garantizando consistencia inmediata en la réplica de escritura.
* **Manejo de Transacciones:** Aislamiento transaccional `READ_COMMITTED` con rollback automático ante cualquier fallo de conexión o bloqueo.
* **Seguridad y Auditoría:** Scope OAuth2 `mas_despliegue:orden_compra_capex:cancel_position` y trazabilidad inmutable conforme a directiva DevSecOps.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-003`, `RN-GLO-001`, `RN-GLO-002`), contrato OpenAPI formalizado y precondición `HU-MAS-021` satisfecha.
* **DoD Checklist:** Pruebas unitarias con cobertura $\ge 85\%$, pruebas BDD automatizadas en verde, escaneo estático SonarQube sin observaciones y visores HTML interactivos verificados.

