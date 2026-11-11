---
id: HU-FIJ-254
title: "Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-252
  - HU-FIJ-253
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-003
  - RN-FIJ-011
  - RN-FIJ-015
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
  object_storage: "Amazon S3"
last_updated: 2026-11-11
---

# HU-FIJ-254 — Dictamen Resolutivo de Validación de Obra PIN y Disparo de Solicitudes OC

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) con atribución técnica resolutiva de validación (perfiles autorizados con Permiso DB ID 99: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_GESTOR` [ID 145], `CALIDAD_BUCLE_GESTOR` [ID 154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [ID 156], `CALIDAD_SBEFLM_GESTOR` [ID 155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [ID 157], `CALIDAD_JEFE` [ID 158], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149]).
* **Quiero:** Accionar desde la celda de la columna ACCIÓN de la grilla de validación uno de los dos botones de dictamen resolutivo:
  1. **Botón de Ícono de Check (`btnAprobarObra`):** Para abrir el modal de confirmación de aprobación en fondo rojo (`mdlConfirmacionAprobacion`), validar la conformidad técnica y física de los trabajos, transicionar la obra al estado "Terminado" y disparar de forma automática las Solicitudes de Edición y/o Certificación de OC según exista variación económica frente a la cotización inicial (`RN-FIJ-003`).
  2. **Botón de Ícono de Tacho de Basura (`btnRechazarObra`):** Para abrir el modal emergente de advertencia de rechazo en tono naranja con signo de exclamación (`mdlConfirmacionRechazo`), desestimar la preliquidación técnica y revertir de inmediato la obra al estado "En Obra" para que la empresa colaboradora (EECC) subsane las labores en campo.
* **Para:** Concluir formalmente el ciclo operativo de ejecución de la obra de Planta Interna, activar el circuito financiero de órdenes de compra ante SAP ERP o exigir la subsanación física oportuna en campo ante inconformidades técnicas o documentales.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-BANDEJAVALIDACION` ([bandeja_validacion_pin.md](file:///c:/GESOSIS\migracion-aws-specs\02_contexto\flujos\fija\despliegue_fija\planta_interna\bandeja_validacion_pin.md)), Hito 9.7 de Planta Interna (`/bandejaValidacion`).
* **Dentro del Alcance:**
  * Componente UI del botón de Check (`btnAprobarObra`) y diálogo modal de aprobación (`mdlConfirmacionAprobacion`) con cabecera en rojo, texto explicativo, botón de cancelación (`btnCancelarAprobacion` "Cerrar") y botón de confirmación (`btnConfirmarAprobacion` "Aceptar").
  * Componente UI del botón de Tacho de Basura (`btnRechazarObra`) y diálogo modal de advertencia (`mdlConfirmacionRechazo`) con ícono naranja de advertencia (`!`), títulos, botón de cancelación (`btnCancelarRechazo` "NO") y botón de confirmación (`btnConfirmarRechazo` "SI").
  * Transición de estado de la obra: de `Pre Liquidado` a `Terminado` (en aprobación) o retorno a `En Obra` (en rechazo).
  * Disparo inteligente de Solicitudes de Orden de Compra (`RN-FIJ-003`):
    * Con Variación ($\text{Monto Liquidado Final} \neq \text{Monto Cotizado Inicial}$): Genera simultáneamente la Solicitud de EDICIÓN OC (estado `PENDIENTE`) y la Solicitud de CERTIFICACIÓN OC (estado `EN ESPERA ACTA`).
    * Sin Variación ($\text{Monto Liquidado Final} = \text{Monto Cotizado Inicial}$): Genera directamente la Solicitud de CERTIFICACIÓN OC (estado `EN ESPERA ACTA`).
  * Asentamiento inmutable en la bitácora transaccional `log_planobra` con timestamp, usuario y motivo.
  * Confirmación visual en sesión para el gestor mediante toasts de interfaz y remoción del registro procesado de la grilla de trabajo pendiente (sin emitir notificaciones externas ni alertas a la EECC ni a otros usuarios).
* **Fuera del Alcance:**
  * Consulta, filtrado superior y grilla de 13 columnas (abarcados en `HU-FIJ-252`).
  * Modales de auditoría visual de partidas y descarga de evidencias (abarcados en `HU-FIJ-253`).
  * Procesamiento, atención o liberación de órdenes de compra en SAP ERP por ROBOTOC/GETEC (Hito 9.8 / 9.9).
  * Suscripción del circuito de firmas digitales y actas de entrega (Hito 9.10).

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Dictamen reservado exclusivamente a personal TDP autorizado con Permiso DB ID 99. Bloqueo total a contratistas EECC (perfiles 127 y 107) por Segregación de Funciones. | Seguridad / Bloqueante | `MSG-FIJ-754` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Todo dictamen de aprobación o rechazo debe registrar obligatoriamente la bitácora inmutable en `log_planobra` con timestamp, usuario, estado previo, estado nuevo e importes. | Auditoría / Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan objeto de dictamen debe encontrarse estrictamente en estado `Pre Liquidado` (ID numérico interno 9). | Validación de Entidad | — |
| `RN-FIJ-002` | Aprobación Obligatoria de Validación | La transición canónica al estado `Terminado` exige la confirmación expresa del Gestor TDP a través de `btnConfirmarAprobacion`. | Transición de Estado | — |
| `RN-FIJ-003` | Disparo Inteligente de Solicitudes OC | Caso Con Variación ($\text{Monto Liquidado} \neq \text{Monto Cotizado}$): genera simultáneamente Solicitud de EDICIÓN OC (`PENDIENTE`) y Solicitud de CERTIFICACIÓN OC (`EN ESPERA ACTA`). Caso Sin Variación ($\text{Monto Liquidado} = \text{Monto Cotizado}$): genera directamente Solicitud de CERTIFICACIÓN OC (`EN ESPERA ACTA`). | Control Financiero / Asíncrono | `MSG-FIJ-752` |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Obra ejecutada en salas técnicas cerradas; al terminarse avanza de inmediato al circuito de compras y actas sin requerir licencias municipales ni trámites en vía pública. | Dominio Operativo | — |
| `RN-FIJ-015` | Segmentación Estricta de Planta Interna | Las obras procesadas corresponden exclusivamente al segmento de Planta Interna (`idTipoPlanta = 2`). | Integridad de Segmento | — |

### Mensajería Oficial del Sistema
* `MSG-FIJ-752`: *"La obra ha sido validada y dada por terminada con éxito. Solicitudes de OC generadas."* (Confirmación formal de finalización y creación de solicitudes de compra).
* `MSG-FIJ-753`: *"La preliquidación ha sido rechazada y la obra ha retornado al estado En Obra."* (Confirmación de devolución a campo para subsanación).
* `MSG-FIJ-754`: *"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."* (Acceso no autorizado por falta de Permiso DB ID 99 o perfil de contratista EECC).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Caducidad de token JWT).

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere Permiso DB ID 99 (`Bandeja Validación PIN`). Scope OAuth2/JWT: `fija:validacion_pin:write`. Restringido a 10 perfiles autorizados de TDP. Denegación absoluta a perfiles de contratas EECC (`127`, `107`).
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/aprobar` (Respuestas: 200 OK / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 404 Not Found / 409 Conflict / 500 Internal Server Error).
  * `POST /api/v1/fija/planta-interna/validaciones/{itemplan}/rechazar` (Respuestas: 200 OK / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 404 Not Found / 409 Conflict / 500 Internal Server Error).
* **Modelo Relacional (DDL SQL):** Tablas impactadas:
  * `fija.planobra`: Actualización de columna `idEstadoPlan` (4 para `Terminado`, 3 para `En Obra`).
  * `fija.solicitud_orden_compra`: Inserción de solicitudes de tipo `EDICIÓN OC` (tipo 2) y/o `CERTIFICACIÓN OC` (tipo 3).
  * `fija.itemplan_solicitud_orden_compra`: Asociación relacional entre Itemplan y solicitudes generadas.
  * `fija.log_planobra`: Inserción inmutable de registro de auditoría con fecha, usuario, acción y estado.
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.fija.planta_interna.validaciones.v1`
  * Eventos publicados:
    * `com.telecom.fija.obra_aprobada`: Disparado tras la confirmación de aprobación.
    * `com.telecom.fija.solicitud_oc_generada`: Disparado para notificar a ROBOTOC/GETEC de las nuevas solicitudes de OC.
    * `com.telecom.fija.obra_rechazada`: Disparado tras el rechazo únicamente para auditoría interna y actualización de read-models de bandejas (sin emitir notificaciones a la EECC; la contrata consulta el estado en su respectiva bandeja de la plataforma).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-254 @smoke @happy_path @con_variacion
Scenario: Aprobación de obra con variación de costos y disparo dual de solicitudes OC
  Given el Gestor TDP con scope "fija:validacion_pin:write" visualiza una obra en estado "Pre Liquidado"
  And constata que existio variacion economica entre el monto cotizado inicial y el monto liquidado final
  When pulsa el boton con icono de Check ("btnAprobarObra") en la fila del Itemplan
  And presiona el boton "Aceptar" ("btnConfirmarAprobacion") en el modal "mdlConfirmacionAprobacion"
  Then el sistema procesa la transaccion atómica transicionando el Itemplan al estado "Terminado"
  And genera automaticamente la Solicitud de EDICION OC en estado PENDIENTE
  And genera automaticamente la Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA
  And registra la bitacora inmutable en "log_planobra" con usuario y fecha
  And retorna el codigo de respuesta HTTP 200 OK
  And muestra el mensaje oficial "MSG-FIJ-752"
  And remueve el registro de la bandeja de validacion.

@HU-FIJ-254 @happy_path @sin_variacion
Scenario: Aprobación de obra sin variación de costos y disparo directo de certificación OC
  Given el Gestor TDP valida una obra preliquidada donde el monto liquidado es identico al monto cotizado original
  When confirma la aprobacion en el modal "mdlConfirmacionAprobacion"
  Then el sistema transiciona la obra al estado "Terminado"
  And genera directamente y de forma unica la Solicitud de CERTIFICACION OC por el monto liquidado
  And asienta la bitacora de auditoria en "log_planobra"
  And retorna el codigo de respuesta HTTP 200 OK
  And despliega la notificacion oficial "MSG-FIJ-752".

@HU-FIJ-254 @alternative @rechazo
Scenario: Rechazo de preliquidación técnica y reversión automática a estado En Obra
  Given el Gestor TDP detecta discrepancias de metrado o falta de evidencias en una obra preliquidada
  When pulsa el icono de Tacho de Basura ("btnRechazarObra") en la fila del Itemplan
  And confirma la operacion presionando el boton "SI" ("btnConfirmarRechazo") en el modal de advertencia "mdlConfirmacionRechazo"
  Then el sistema revierte de inmediato el estado del Itemplan a "En Obra"
  And registra el motivo y la reversion en "log_planobra"
  And no emite notificaciones automaticas a la Empresa Colaboradora (la EECC consulta el estado "En Obra" ingresando a su bandeja en la plataforma para subsanar en campo)
  And retorna el codigo de respuesta HTTP 200 OK
  And retira la obra de la bandeja de validacion mostrando al gestor en sesion la alerta "MSG-FIJ-753".

@HU-FIJ-254 @negative @seguridad_sod
Scenario: Bloqueo de acceso y denegación de dictamen a operadores de contratistas EECC
  Given un usuario autenticado con perfil de Empresa Colaboradora (perfiles 127 o 107)
  When intenta invocar los endpoints de aprobacion o rechazo de validacion PIN
  Then el sistema bloquea inmediatamente la peticion
  And retorna el codigo de error HTTP 403 Forbidden
  And despliega el mensaje de seguridad "MSG-FIJ-754".

@HU-FIJ-254 @alternative @cancel
Scenario: Cancelación de operación en modales de dictamen
  Given el gestor abrio el dialogo de aprobacion ("mdlConfirmacionAprobacion") o el dialogo de rechazo ("mdlConfirmacionRechazo")
  When presiona el boton "Cerrar" ("btnCancelarAprobacion") o el boton "NO" ("btnCancelarRechazo")
  Then el modal se cierra inmediatamente sin ejecutar mutaciones en base de datos
  And el Itemplan permanece inalterado en estado "Pre Liquidado" en la grilla principal.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **NFR SLA:** Tiempo de respuesta transaccional para aprobación y rechazo $< 500\text{ ms}$ en $p95$. Persistencia transaccional ACID estricta en Amazon Aurora.
* **Concurrencia y Control Optimista:** Manejo de bloqueo optimista (`@Version`) sobre la entidad `planobra` para impedir condiciones de carrera o dictámenes concurrentes duplicados.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración backend y frontend $\ge 85\%$.
* **DoR Checklist (Definition of Ready):**
  * Reglas de negocio catalogadas (`RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-003`, `RN-FIJ-011`, `RN-FIJ-015`) validadas en SSOT.
  * Capturas y evidencias reales verificadas (`assets/iconos.png`, `assets/Aprobar.png`, `assets/Rechazar.png`).
  * Contratos OpenAPI 3.0 y DDL relacional alineados al arquetipo Spring Boot 3 y Aurora PostgreSQL.
* **DoD Checklist (Definition of Done):**
  * Suites de pruebas automatizadas BDD/Gherkin ejecutadas y en verde.
  * Análisis estático SonarQube sin vulnerabilidades críticas ni bugs (Quality Gate Passed).
  * Validado funcionalmente por el analista responsable y revisado por el equipo de Integratel.
  * Entregables y visores interactivos HTML generados y verificados.
