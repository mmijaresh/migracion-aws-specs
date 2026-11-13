---
id: HU-MAS-023
title: "Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories:
  - HU-MAS-024
applicable_business_rules:
  - RN-MAS-006
  - RN-MAS-008
  - RN-GLO-001
  - RN-GLO-002
status: Generated
priority: High
technical_stack:
  frontend: Angular 18+ (LTS)
  backend: Spring Boot 3.3 (Java 21)
  database: PostgreSQL 15+ (Amazon Aurora)
  messaging: Apache Kafka (Amazon MSK)
  observability: OpenTelemetry + Prometheus
---

# HU-MAS-023 -- Conciliación y Validación Transaccional de Solicitudes de Edición de OC CAPEX con Costo SAP

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica y Finanzas (`ROLE_GETEC`)
* **Quiero:** Seleccionar la acción de validación (icono check verde) sobre una solicitud de Edición de OC (`tipo_solicitud = 2`) en estado `PENDIENTE` dentro de la bandeja de OC CAPEX, ingresar el monto de Costo SAP conciliado en el modal interactivo, verificar reactivamente que la diferencia frente al costo liquidado en Web PO no sobrepase la tolerancia comercial de S/ 1.00 ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$), y ejecutar la persistencia transaccional atómica
* **Para:** Conciliar fielmente los montos ejecutados en campo con los compromisos financieros registrados en SAP ERP MM/FI (`RN-MAS-006`), actualizar el maestro de obras al estado atendido y liberar automáticamente las solicitudes de certificación contable retenidas en espera de edición (`RN-MAS-008`), garantizando la continuidad operativa sin desfases presupuestales.

## 2. Reglas de Negocio (RN)
* `RN-MAS-006` [Disparo Condicional de Solicitud de Edición y Conciliación de Costo SAP]: Toda validación de edición de OC exige que el Costo SAP conciliado no difiera en más de S/ 1.00 respecto del costo liquidado en Web PO ($|\text{Costo SAP} - \text{Costo Web PO}| \le 1.00$). Si la diferencia excede el margen, la operación se bloquea preventivamente con el mensaje `MSG-MAS-ADM-002`.
* `RN-MAS-008` [Sincronización de Edición y Firmas para Habilitar Certificación]: Al confirmarse la atención de la edición (`estado = 2`), el sistema evalúa si la obra posee una solicitud de certificación contable retenida en estado `EN ESPERA DE EDICION` (`estado = 4`). De existir, la transiciona automáticamente a estado `PENDIENTE` (`estado = 1`), habilitando su procesamiento en [HU-MAS-024](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-024/HU-MAS-024-input.md).
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Se almacena traza inmutable del usuario validador (`usuario_valida`), marca de tiempo (`fecha_valida`), costo previo y nuevo costo conciliado en la bitácora transaccional.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La transacción atómica impide que dos operadores atiendan o muten concurrentemente la misma solicitud de edición de orden de compra.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:validate_edition`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/mas-despliegue/orden-compra/capex/edicion/validar` → Valida y persiste la atención individual de edición de OC CAPEX, actualizando el maestro de obra y sincronizando certificaciones dependientes (200 OK / 400 Bad Request / 404 Not Found / 409 Conflict).
* **Modelo Relacional (DDL SQL):**
  * Transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` sobre Amazon Aurora PostgreSQL.
  * Mutación de `solicitud_orden_compra` (`estado = 2`, `costo_sap = :costoSap`, `usuario_valida`, `fecha_valida`).
  * Actualización de `planobra` (`costo_sap = :costoSap`, `estado_oc_dev = 'ATENDIDO'`).
  * Promoción condicional en cascada de `solicitud_orden_compra` de certificación vinculada (`estado = 4` a `1`).
* **Mensajería Asíncrona (Apache Kafka):**
  * Publicación de evento CloudEvents 1.0 en el topic `telecom.mas-despliegue.orden-compra.edicion-validada-capex.v1` particionado por `itemplan`.
* **Frontend Angular 18+:**
  * Componente modal reactivo `ValidarEdicionModalComponent` (`MatDialog`) con cálculo en tiempo real de diferencia contra `lblCostoWebPo`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-023 @smoke @happy_path
Scenario: Validación y conciliación exitosa de solicitud de edición de OC CAPEX dentro de tolerancia
  Given el usuario con rol "ROLE_ADMIN_OC" y scope "mas_despliegue:orden_compra_capex:validate_edition" visualiza la bandeja de OC CAPEX
  And la solicitud "2026-03-00045" de tipo Edición (tipo 2) se encuentra en estado "PENDIENTE" con costo Web PO de "S/ 14,250.00"
  When el usuario hace clic en el icono "icnValidarEdicion"
  And en el modal "mdlValidarEdicion" ingresa "S/ 14,250.80" en "txtCostoSap"
  And la diferencia calculada es de "S/ 0.80", encontrándose dentro de la tolerancia de S/ 1.00
  And pulsa el botón "btnConfirmarEdicion"
  Then el backend procesa la transacción atómicamente
  And actualiza la solicitud a estado "ATENDIDO" (estado = 2)
  And actualiza "planobra.costo_sap" con el monto conciliado de "S/ 14,250.80"
  And emite la notificación flotante "tstNotificacionEdicion" con el mensaje "Se validó la solicitud de edición exitosamente y se actualizó el costo SAP de la obra."
  And publica el evento Kafka "telecom.mas-despliegue.orden-compra.edicion-validada-capex.v1"

@HU-MAS-023 @cascade @RN-MAS-008
Scenario: Desbloqueo y sincronización automática de solicitud de certificación retenida por adenda
  Given que la obra vinculada a la solicitud de edición registra una solicitud de certificación contable en estado "EN ESPERA DE EDICION" (estado = 4)
  When el analista confirma satisfactoriamente la validación de edición dentro del rango de tolerancia
  Then el sistema promueve automáticamente la solicitud de certificación al estado "PENDIENTE" (estado = 1)
  And dicha solicitud de certificación queda habilitada de inmediato para ser atendida en la bandeja de certificación (HU-MAS-024)

@HU-MAS-023 @negative @validation_tolerance
Scenario: Bloqueo preventivo por discrepancia económica superior a la tolerancia de S/ 1.00
  Given una solicitud de edición con costo liquidado en Web PO de "S/ 14,250.00"
  When el analista digita en "txtCostoSap" el monto "S/ 14,255.00" (diferencia de S/ 5.00 > S/ 1.00)
  Then la etiqueta "lblDiferenciaCalculada" resalta en rojo advirtiendo la discrepancia
  And el botón "btnConfirmarEdicion" se bloquea reactivamente
  And si se envía la petición al backend, responde con código HTTP 400 Bad Request y mensaje "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO." (MSG-MAS-ADM-002)
  And la solicitud de edición permanece inalterada en estado "PENDIENTE"

@HU-MAS-023 @negative @validation_input
Scenario: Rechazo por formato numérico inválido o valor vacío en Costo SAP
  Given el modal "mdlValidarEdicion" desplegado
  When el operador ingresa un valor no numérico, negativo o deja el campo vacío y presiona confirmar
  Then el sistema bloquea el envío y despliega el mensaje "Debe ingresar el costo correctamente." (MSG-MAS-ADM-001)

@HU-MAS-023 @negative @concurrency
Scenario: Conflicto de concurrencia al intentar validar una solicitud previamente atendida o modificada
  Given que otro operador atendió previamente la solicitud de edición en paralelo
  When el analista intenta confirmar la validación
  Then el sistema detecta el cambio de estado y rechaza la operación con código HTTP 409 Conflict
  And despliega la alerta "SOLICITUD ATENDIDA / CANCELADA"
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta transaccional backend $< 250\text{ ms}$ en $p95$ incluyendo actualización atómica de base de datos y despacho de evento Kafka.
* **Manejo de Transacciones:** Aislamiento `READ_COMMITTED` con rollback preventivo total ante cualquier fallo de integridad relacional.
* **Seguridad y Auditoría:** Scope OAuth2 `mas_despliegue:orden_compra_capex:validate_edition` y logging estructurado de auditoría conforme a directiva DevSecOps.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-006`, `RN-MAS-008`), contratos de mensajería y excepciones definidos, y precondición `HU-MAS-021` satisfecha.
* **DoD Checklist:** Pruebas unitarias e integrales con cobertura $\ge 85\%$, escenarios BDD en verde, escaneo estático SonarQube sin observaciones y visores interactivos HTML validados.

