---
id: HU-MAS-024
title: "Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
shared_dependencies:
  - usuarios
prerequisites:
  - HU-MAS-021
successor_stories:
  - HU-MAS-027
applicable_business_rules:
  - RN-MAS-008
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

# HU-MAS-024 -- Certificación Operativa Individual de Solicitudes de OC CAPEX con Asignación de Código Contable

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Órdenes de Compra (`ROLE_ADMIN_OC`) o Analista de Gestión Económica y Finanzas (`ROLE_GETEC`)
* **Quiero:** Seleccionar la acción de certificación (icono billete/moneda) en la bandeja sobre una solicitud de Certificación de OC (`tipo_solicitud = 3`) que se encuentre en estado `PENDIENTE` y cuente con el 100% de firmas digitales suscritas en su Acta (`idEstadoFirma = 5`), abrir el modal interactivo de certificación, registrar el Código Oficial de Certificación contable de SAP, validar la suficiencia presupuestal en la bolsa PEP 2 y confirmar la transacción atómica
* **Para:** Concluir formalmente el ciclo contable y financiero de la orden de compra de capital en Más Despliegue (`RN-MAS-008`, `RN-MAS-023`), transitar la solicitud al estado **`ATENDIDO`** (`estado = 2`) y habilitar a la empresa colaboradora (EECC) para la emisión de la factura comercial y el registro de la Hoja de Entrada de Servicios (HES) en SAP ERP con pleno respaldo contractual y legal.

## 2. Reglas de Negocio (RN)
* `RN-MAS-008` [Sincronización de Edición y Firmas para Habilitar Certificación]: Toda certificación de orden de compra exige que el Acta de Certificación cuente con el 100% de firmas digitales formalmente suscritas (`idEstadoFirma = 5`). Si el acta presenta firmas incompletas o pendientes, el sistema bloquea preventivamente la acción con el mensaje oficial `MSG-MAS-ADM-012`.
* `RN-MAS-023` [Control de Techo Presupuestal PEP 2]: Antes de liquidar la certificación, el sistema valida que el monto a certificar no sobrepase la disponibilidad neta en la bolsa presupuestal PEP 2 asociada a la obra. Ante saldo insuficiente, se suspende la certificación emitiendo `MSG-MAS-ADM-010` y se orienta a la derivación a bandeja de quiebres.
* `RN-GLO-001` [Registro Inmutable de Auditoría Transaccional]: Se registra de manera inalterable la identidad del analista certificador (`usuario_valida`), la fecha y hora de certificación (`fecha_valida`), el código contable de certificación (`nro_certificacion`) y el monto formalmente liquidado.
* `RN-GLO-002` [Control de Concurrencia y Bloqueo Optimista]: La transacción atómica impide que dos operadores certifiquen concurrentemente la misma solicitud de orden de compra o modifiquen estados ya consumidos.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Roles `ROLE_ADMIN_OC` o `ROLE_GETEC` con Scope OAuth2/JWT `mas_despliegue:orden_compra_capex:certify`. Claims ABAC evaluados: `custom:dominio == "mas_despliegue"`, `custom:tipo_presupuesto == "CAPEX"`, `custom:approval_level >= 2`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/mas-despliegue/orden-compra/capex/certificacion/procesar` → Ejecuta la certificación contable individual, validando firmas digitales del acta, saldo en bolsa PEP 2 y asignando el código contable en base de datos (200 OK / 400 Bad Request / 403 Forbidden / 404 Not Found / 409 Conflict).
* **Modelo Relacional (DDL SQL):**
  * Transacción `@Transactional(isolation = Isolation.READ_COMMITTED)` sobre Amazon Aurora PostgreSQL.
  * Actualización de `solicitud_orden_compra` (`estado = 2`, `nro_certificacion = :codigoCertificacion`, `usuario_valida`, `fecha_valida`).
  * Descuento o conciliación de saldo en `planobra_bolsa` (si aplica bolsa PEP 2).
  * Registro de auditoría transaccional en `log_auditoria_orden_compra`.
* **Mensajería Asíncrona (Apache Kafka):**
  * Publicación de evento CloudEvents 1.0 en el topic `telecom.mas-despliegue.orden-compra.certificada-capex.v1` con partition key igual a `itemplan`.
* **Frontend Angular 18+:**
  * Componente modal interactivo `CertificarSolicitudModalComponent` (`MatDialog`) con validaciones reactivas sobre `txtCodigoCertificacion` y control de estado de firmas del acta.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-024 @smoke @happy_path
Scenario: Certificación conforme de solicitud de OC CAPEX con firmas y presupuesto válidos
  Given el usuario con rol "ROLE_ADMIN_OC" y scope "mas_despliegue:orden_compra_capex:certify" visualiza la bandeja de OC CAPEX
  And la solicitud de certificación "2026-03-00089" (tipo 3) se encuentra en estado "PENDIENTE"
  And el Acta de Certificación cuenta con el 100% de firmas digitales suscritas (idEstadoFirma = 5)
  And la bolsa presupuestal PEP 2 registra saldo disponible suficiente
  When el usuario pulsa el icono "icnCertificarSolicitud"
  And en el modal "mdlCertificarSolicitud" ingresa "CERT-2026-8899" en "txtCodigoCertificacion"
  And hace clic en "btnConfirmarCertificacion"
  Then el backend procesa la transacción atómicamente
  And actualiza la solicitud a estado "ATENDIDO" (estado = 2)
  And asigna el código contable "CERT-2026-8899" en "nro_certificacion"
  And emite la notificación "Se certificó la solicitud de Orden de Compra exitosamente con el código CERT-2026-8899." (MSG-MAS-SUC-009)
  And publica el evento Kafka "telecom.mas-despliegue.orden-compra.certificada-capex.v1"
  And refresca la fila en la bandeja reflejando el estado ATENDIDO

@HU-MAS-024 @negative @missing_signatures
Scenario: Bloqueo de certificación cuando el acta tiene firmas digitales incompletas
  Given una solicitud de certificación en estado "PENDIENTE" cuyo Acta registra firmas pendientes (idEstadoFirma != 5)
  When el analista intenta accionar la certificación
  Then el botón "icnCertificarSolicitud" se encuentra deshabilitado con tooltip explicativo
  And si se despacha la petición al backend, responde con código HTTP 409 Conflict
  And muestra el mensaje bloqueante "No se puede certificar la solicitud: el Acta de Certificación no cuenta con el 100% de firmas digitales suscritas." (MSG-MAS-ADM-012)
  And la solicitud permanece inalterada en estado PENDIENTE

@HU-MAS-024 @negative @insufficient_budget
Scenario: Bloqueo de certificación por saldo presupuestal insuficiente en bolsa PEP 2
  Given una solicitud de certificación con firmas digitales completas
  And la bolsa presupuestal PEP 2 presenta saldo disponible menor al monto a certificar
  When el usuario intenta confirmar la certificación en el modal
  Then el sistema aborta la transacción
  And muestra el mensaje de error "La solicitud no cuenta con saldo presupuestal suficiente para procesar la transacción." (MSG-MAS-ADM-010)
  And orienta al usuario a derivar la solicitud a la Bandeja de Quiebres Capex

@HU-MAS-024 @negative @validation_code
Scenario: Validación de código contable de certificación vacío o con caracteres inválidos
  Given el modal "mdlCertificarSolicitud" abierto
  When el usuario intenta confirmar sin digitar un código o ingresando caracteres no permitidos
  Then el sistema bloquea el avance y exige un código de certificación alfanumérico válido

@HU-MAS-024 @alternative @cancel_modal
Scenario: Cancelación del diálogo modal sin mutación de datos
  Given el modal de certificación abierto con datos ingresados
  When el analista pulsa el botón "btnCancelarCertificacion" o la tecla Escape
  Then el diálogo se cierra inmediatamente sin persistir cambios en base de datos
```

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta transaccional backend $< 250\text{ ms}$ en $p95$ garantizando consistencia ACID y publicación asíncrona a Kafka.
* **Manejo de Transacciones:** Aislamiento transaccional `READ_COMMITTED` con validación de saldo presupuestal y firmas previas al commit.
* **Seguridad y Auditoría:** Scope OAuth2 `mas_despliegue:orden_compra_capex:certify` y logging estructurado de auditoría inmutable conforme a directiva DevSecOps.
* **DoR Checklist:** Reglas de negocio catalogadas (`RN-MAS-008`, `RN-MAS-023`), contrato OpenAPI documentado y precondición `HU-MAS-021` satisfecha.
* **DoD Checklist:** Pruebas unitarias e integrales con cobertura $\ge 85\%$, escenarios BDD en verde, escaneo SonarQube sin vulnerabilidades (Quality Gate Passed) y visores interactivos HTML generados.

