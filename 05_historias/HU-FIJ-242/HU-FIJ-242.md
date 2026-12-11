---
id: HU-FIJ-242
title: "Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-240
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
status: Validado_Funcional
priority: Medium
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
last_updated: 2026-11-11
---

# HU-FIJ-242 — Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Seleccionar una cotización con inconsistencias en la grilla de la bandeja de aprobación de Planta Interna (`/aprobInterna`) mediante el botón "Validación" (ícono check), presionar el botón "Rechazar" en el modal "SELECCIONAR UNA OPCIÓN", el cual abre directamente un modal de confirmación emergente ("¿Desea rechazar la cotizacion?") con botones [SI] y [NO] sin requerir motivos ni comentarios, y confirmar el rechazo pulsando "SI".
* **Para:** Desestimar de forma ágil y oportuna propuestas económicas con observaciones técnicas o sobrecostos, devolviendo el expediente de manera automática e inmediata a la Bandeja de Cotización de la empresa colaboradora (EECC) para su reformulación, salvaguardando la disciplina presupuestal y previniendo cobros indebidos en el Hito 9.3 de Planta Interna.

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-APROBINTERNA` ([bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md)), Hito 9.3: Validación de Cotización.
* **Flujo Destino de Devolución:** [bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md), Hito 9.2: Cotización de Obra por la EECC.
* **Dentro del Alcance:**
  * Despliegue del diálogo modal `mdlSeleccionarOpcion` al pulsar el botón "Validación" (`btnValidacion`) en la columna Acción de la grilla.
  * Activación de la opción resolutiva mediante el botón `btnRechazar`, abriendo directamente el diálogo de confirmación `mdlConfirmacionRechazo`.
  * Diálogo de confirmación `mdlConfirmacionRechazo` centrado con ícono circular `?`, título *"¿Desea rechazar la cotizacion?"*, advertencia *"Asegurese de validar la informacion!"* y botones de decisión `[SI]` (`btnConfirmarRechazoSi`) y `[NO]` (`btnConfirmarRechazoNo`). Sin campos de selección de motivos ni áreas de texto de observaciones.
  * Ejecución transaccional atómica del rechazo en backend al pulsar "SI": conservación del Itemplan en estado canónico `DISEÑO` (`ID 2`), habilitación de la cotización/PTR como rechazada editable y registro inmutable de auditoría.
  * Retorno automático e inmediato de la obra a la Bandeja de Cotización Planta Interna de la contrata colaboradora asignada, habilitando permisos de edición para su reajuste.
  * Presentación en pantalla al gestor en sesión del toast `tstNotificacionRechazo` con el mensaje canónico `MSG-FIJ-717` y remoción reactiva de la fila en la grilla del gestor (sin emitir notificaciones automáticas a la EECC; la contrata consulta el estado en su bandeja).
  * Descarte de la acción mediante botón `btnConfirmarRechazoNo` o `btnCancelarModal` cerrando los diálogos sin alterar el expediente.
* **Fuera del Alcance:**
  * Dictamen aprobatorio de cotización y despacho de Solicitud de Creación OC (atendido en `HU-FIJ-241`).
  * Consulta, filtrado y auditoría analítica de partidas en modal "$" (atendida en `HU-FIJ-240`).
  * Re-cotización, ajuste de metrados y adición de partidas por la contratista en su bandeja (atendida en `HU-FIJ-245`).
  * Tramitaciones de compras o pedidos en SAP ERP.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Dictamen de rechazo reservado a los 14 perfiles técnicos TDP con Permiso DB ID 59 y scope `fija:aprobacion_pin:write`. Prohibición absoluta a perfiles de contratas colaboradoras EECC (`127` y `107`). | Seguridad / Bloqueante | `MSG-FIJ-711` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Todo rechazo asienta de forma inmutable en la bitácora transaccional el usuario gestor, timestamp UTC y la reversión de estado. | Auditoría Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe existir en el sistema y encontrarse estrictamente en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen. | Validación de Entidad | `MSG-GLO-004` |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | El rechazo devuelve el expediente directamente al hito de formulación técnica de la EECC sin requerir reaprobación de diseño previo. | Regla de Proceso | `MSG-FIJ-717` |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:aprobacion_pin:write` homologado con Permiso DB ID `59`. Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen`: Ejecución transaccional del dictamen resolutivo (rechazo o aprobación).
    * *Path Param:* `itemplan` (alfanumérico de 10 dígitos, ej. `26-6993469121`).
    * *Request Payload:*
      ```json
      {
        "accion": "RECHAZAR"
      }
      ```
    * *Respuestas:*
      * `200 OK`: Dictamen de rechazo procesado exitosamente. Retorna `{ "itemplan": "26-6993469121", "estadoPlan": "DISEÑO", "mensaje": "MSG-FIJ-717: La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC.", "fechaDictamen": "2026-11-09T14:30:00Z" }`.
      * `400 Bad Request`: Formato de Itemplan inválido o acción no reconocida.
      * `401 Unauthorized`: Token JWT expirado o inválido (`MSG-FIJ-691`).
      * `403 Forbidden`: Acceso no autorizado o usuario de contrata SoD (`MSG-FIJ-711` o `MSG-FIJ-692`).
      * `404 Not Found`: Itemplan no encontrado.
      * `409 Conflict`: El Itemplan no se encuentra en estado `DISEÑO` (`ID 2`) o su cotización ya fue dictaminada previamente.
* **Modelo Relacional (Tablas SQL PostgreSQL):**
  * `fija.log_planobra`: Bitácora inmutable de eventos de obra (`id_log`, `itemplan`, `actividad = 'RECHAZAR_COTIZACION'`, `id_estado_origen = 2`, `id_estado_destino = 2`, `observaciones = 'Cotización rechazada por Gestor TDP'`, `usuario`, `fecha_registro`).
  * `fija.ptr_planta_interna`: Actualización del estado operativo de la PTR (`estado_ptr = 1` - editable por EECC).
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.fija.planta_interna.dictamen.v1`
  * Evento: `com.telecom.fija.planta_interna.CotizacionRechazadaEvent` (evento interno para sincronización de read-models de bandejas y auditoría; no emite notificaciones ni alertas a usuarios de la EECC, quienes consultan el retorno directamente en su Bandeja de Cotización PIN).

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-242 @smoke @happy_path
Escenario: Rechazo conforme de cotización mediante diálogo de confirmación y devolución a la EECC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" detecta sobrecostos en el Itemplan "26-6993469121"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" presiona el botón "Rechazar"
  Y en el diálogo de confirmación presiona el botón "SI" sin ingresar motivos ni comentarios
  Entonces el sistema procesa el rechazo atómico de la cotización
  Y devuelve el Itemplan de forma inmediata a la "Bandeja de Cotización Planta Interna" de la contrata
  Y no emite notificaciones automáticas a la EECC (la contrata consulta la obra devuelta ingresando a su bandeja en la plataforma)
  Y habilita los permisos de edición a la EECC para su reajuste técnico
  Y registra la estampa de tiempo, usuario y acción de rechazo en la bitácora "log_planobra"
  Y cierra el diálogo modal mostrando al gestor en sesión el toast "MSG-FIJ-717"
  Y retira la obra de la bandeja de pendientes del gestor.

@HU-FIJ-242 @negative @security
Escenario: Intento no autorizado de rechazo por usuario con perfil de contrata (SoD)
  Dado que un usuario perteneciente a una empresa colaboradora intenta emitir una instrucción de rechazo en "/aprobInterna"
  Cuando la solicitud arriba al microservicio de Planta Interna
  Entonces el backend rechaza la petición retornando HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-711".

@HU-FIJ-242 @alternative @cancel
Escenario: Descarte del rechazo mediante botón NO o Cancelar
  Dado que el gestor abrió el diálogo de confirmación "¿Desea rechazar la cotizacion?"
  Cuando decide no proseguir y pulsa el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran inmediatamente sin realizar llamadas mutacionales al backend
  Y la cotización permanece en su estado original en la grilla sin registrar afectación en base de datos.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y NFR SLA:** Tiempo de respuesta del endpoint de dictamen $< 300\text{ ms}$ en $p95$ en condiciones de concurrencia estándar. Procesamiento asíncrono del evento Kafka $< 50\text{ ms}$.
* **Seguridad y Auditoría:** Autenticación mandatoria mediante token JWT RFC 7519 emitido por AWS Cognito. Cifrado de datos en tránsito con TLS 1.3 y en reposo con AWS KMS (AES-256). Segregación estricta de funciones SoD con bloqueo total a empresas colaboradoras.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en Spring Boot 3 (`@WebMvcTest`, `@DataJpaTest`) y frontend Angular (`Karma`, `Jasmine`).
* **DoR (Definition of Ready):** Especificación funcional aprobada, reglas de negocio catalogadas en `01_glosario/`, wireframes ASCII del diálogo modal de confirmación sin campos de motivos ni comentarios, alineados al estándar Java/.NET.
* **DoD (Definition of Done):** Pruebas BDD automatizadas en verde, análisis SonarQube sin vulnerabilidades ni deuda técnica crítica (Quality Gate Passed), contratos OpenAPI 3.0 validados, suite documental generada y homologada.
