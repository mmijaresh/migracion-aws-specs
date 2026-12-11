---
id: HU-FIJ-241
title: "Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC"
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
  - RN-FIJ-002
  - RN-FIJ-011
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Amazon MSK (Apache Kafka)"
last_updated: 2026-11-11
---

# HU-FIJ-241 — Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC

## 1. Historia de Usuario

### 1.1 Declaración Canónica
* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Seleccionar una cotización auditada en la bandeja de aprobación de Planta Interna (`/aprobInterna`) mediante el botón "Validación" (ícono check), desplegar el diálogo modal "SELECCIONAR UNA OPCIÓN", pulsar el botón "Aprobar" (denominado "validar" en el As-Is legado), y confirmar en el diálogo emergente ("¿Desea aprobar la cotizacion?") pulsando "SI",
* **Para:** Formalizar la aprobación técnica y económica de las partidas evaluadas, congelar los montos de Mano de Obra y Materiales, y generar automáticamente la Solicitud de Creación de Orden de Compra (OC) en estado `PENDIENTE` para su atención en SAP ERP por ROBOTOC/GETEC, manteniendo el Itemplan en estado canónico `DISEÑO` (`ID 2`) hasta la atención de la OC en el Hito 9.5 (`EN OBRA`).

### 1.2 Alcance y Desacoplamiento (Modelo Jerárquico HL-133)
* **Macro-Proceso / Flujo Origen:** `FL-FIJ-RT-APROBINTERNA` ([bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md)), Hito 9.3: Validación de Cotización.
* **Dentro del Alcance:**
  * Invocación del modal de selección mediante el botón check "Validación" (`btnValidacion`) en la columna Acción de `tblCotizacionesPin`.
  * Visualización del modal `mdlSeleccionarOpcion` con título "SELECCIONAR UNA OPCIÓN" según evidencia `assets/Validación.png`.
  * Accionamiento del botón "Aprobar" (`btnAprobar`, rotulado en el As-Is como "validar"), que abre el diálogo de confirmación `mdlConfirmacionAprobacion` con la pregunta *"¿Desea aprobar la cotizacion?"* y advertencia *"Asegurese de validar la informacion!"* según evidencia `assets/Aprobación.png`.
  * Confirmación mediante botón "SI" (`btnConfirmarAprobarSi`), ejecutando la transacción backend atómica y consistente (ACID) que congela los importes económicos aprobados.
  * Generación automática del código correlativo anual de la Solicitud de Creación de OC (ej. `2026-06-02159`).
  * Inserción persistente de la Solicitud de OC en estado `PENDIENTE` asociada al Itemplan evaluado.
  * Conservación del estado canónico del Itemplan en `DISEÑO` (`ID 2`), marcando la cotización/PTR como aprobada y dejando la transición a `EN OBRA` (`ID 3`) supeditada a la atención de la OC en SAP ERP (Hito 9.5).
  * Registro inmutable de la bitácora de auditoría en la tabla `fija.log_planobra`.
  * Feedback visual reactivo: bloqueo contra doble submit con spinner `spnProcesandoAprobacion`, cierre automático de modal, notificación toast `tstNotificacionExito` con mensaje `MSG-FIJ-716` y refresco de grilla sin recarga completa.
* **Fuera del Alcance:**
  * Consulta, filtrado inicial e inspección de partidas en modal "$" (atendido en `HU-FIJ-240`).
  * Dictamen resolutivo de rechazo técnico/económico con reversión a bandeja EECC (atendido en `HU-FIJ-242`).
  * Generación y aprobación de la OC formal dentro de SAP ERP por el robot automatizado ROBOTOC o gestores de GETEC (Hito 9.4).
  * Asignación contable de grafos PEP1 y PEP2 en módulos financieros.

---

## 2. Reglas de Negocio Oficiales

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo | Mensaje Asociado |
|---|---|---|:---:|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y SoD | Dictamen exclusivo para perfiles TDP autorizados con Permiso DB ID 59. Prohibición absoluta a perfiles de contratas colaboradoras EECC (`127` y `107`). Quien cotiza no puede auto-aprobarse ni emitir órdenes de compra. | Seguridad / Bloqueante | `MSG-FIJ-711` / `MSG-FIJ-692` |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | El dictamen debe registrar obligatoriamente la bitácora transaccional en `log_planobra` con timestamp, ID de usuario gestor, montos aprobados (MO, MAT, Total), estado resultante y código correlativo de OC. | Auditoría Inmutable | — |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | El Itemplan debe encontrarse activo en estado canónico `DISEÑO` (ID `2`) con su cotización/PTR pendiente de dictamen. | Integridad de Entidad | `MSG-GLO-004` |
| `RN-FIJ-002` | Aprobación Obligatoria de Cotización por Integratel | Solo una cotización formalmente aprobada por el Gestor TDP puede generar una Solicitud de OC en HubLean. Se valida algorítmicamente la inexistencia de solicitudes previas en estado `PENDIENTE` para el mismo Itemplan. | Integridad Financiera | `MSG-FIJ-713` / `MSG-FIJ-716` |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Al corresponder a recintos técnicos cerrados (centrales, salas técnicas, MDFs), la obra no requiere licencias de vía pública y, tras la atención de la OC en SAP ERP (Hito 9.5), pasa directamente a `EN OBRA` (ID `3`). | Dominio Operativo | — |

---

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)

* **Seguridad / Permisos:** Requiere scope OAuth2 `fija:aprobacion_pin:write` (Permiso DB ID `59`). Headers obligatorios: `Authorization: Bearer {jwt_token}`. Claims evaluados: `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Endpoints API (OpenAPI 3.0 Contract):**
  * `POST /api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen`: Ejecuta la resolución transaccional de la cotización.
    * *Path Param:* `itemplan` (String, formato `^[0-9]{2}-[0-9]{10}$`).
    * *Request Body (JSON):*
      ```json
      {
        "accion": "APROBAR",
        "observaciones": null
      }
      ```
    * *Respuestas:*
      * `200 OK`: Aprobación exitosa y Solicitud de OC generada en estado `PENDIENTE` (`MSG-FIJ-716`).
      * `400 Bad Request`: Payload inválido o formato de Itemplan erróneo.
      * `401 Unauthorized`: Token JWT expirado o inexistente (`MSG-FIJ-691`).
      * `403 Forbidden`: Usuario sin scope `fija:aprobacion_pin:write` o perfil de contrata colaboradora EECC (`MSG-FIJ-711`).
      * `409 Conflict`: Existe una Solicitud de Creación de OC previa en estado `PENDIENTE` para este Itemplan (`MSG-FIJ-713`).
      * `500 Internal Server Error`: Falla de persistencia en base de datos transaccional Aurora PostgreSQL.
* **Modelo Relacional (Tablas SQL PostgreSQL):**
  * `fija.solicitud_orden_compra`: Cabecera de la solicitud de compra (`id_solicitud`, `codigo_solicitud`, `itemplan`, `monto_mo`, `monto_mat`, `monto_total`, `estado_solicitud`, `tipo_solicitud`, `origen_modulo`, `id_usuario_creacion`, `fecha_registro`).
  * `fija.itemplan_x_solicitud_oc`: Relación vinculante obra-solicitud (`id_correlativo`, `itemplan`, `id_solicitud`, `estado`, `fecha_registro`).
  * `fija.planobra` / `fija.ptr_planta_interna`: El Itemplan conserva `id_estado_plan = 2` (`DISEÑO`) y la cotización/PTR queda marcada como aprobada con montos congelados.
  * `fija.log_planobra`: Bitácora inmutable de eventos de auditoría (`id_log`, `itemplan`, `id_estado_origen`, `id_estado_destino`, `accion`, `monto_total`, `codigo_solicitud_oc`, `usuario_accion`, `fecha_registro`).
* **Eventos Asíncronos (Apache Kafka):**
  * Tópico: `telecom.fija.planta_interna.cotizacion_dictaminada.v1`
  * Evento: `com.telecom.fija.planta_interna.CotizacionAprobadaEvent`
  * Payload: `{ "itemplan": "26-6993469121", "codigoSolicitudOc": "2026-06-02159", "montoTotal": 4280.00, "usuario": "144", "timestamp": "2026-11-09T14:40:00Z" }`.

---

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-FIJ-241 @smoke @happy_path
Escenario: Aprobación exitosa de cotización y generación automática de Solicitud de OC
  Dado que el gestor TDP con scope "fija:aprobacion_pin:write" visualiza la cotización del Itemplan "26-6993469121" en la grilla
  Y la cotización tiene Valor MAT "S/ 1,450.00", Valor MO "S/ 2,830.00" y Total "S/ 4,280.00"
  Cuando hace clic en el botón "Validación" en la columna Acción
  Y en el modal "SELECCIONAR UNA OPCIÓN" presiona el botón "Aprobar"
  Y en el diálogo emergente de confirmación presiona el botón "SI"
  Entonces el sistema ejecuta la transacción atómica congelando los montos económicos
  Y genera una Solicitud de Creación de OC en estado "PENDIENTE" con código correlativo anual por "S/ 4,280.00"
  Y mantiene el estado del Itemplan en "DISEÑO" marcando la cotización/PTR como aprobada
  Y registra la bitácora transaccional en "log_planobra" con el ID del gestor y timestamp
  Y cierra el modal y muestra la notificación "MSG-FIJ-716" conteniendo el código de la solicitud de OC
  Y remueve el Itemplan de la lista de cotizaciones pendientes en la grilla.

@HU-FIJ-241 @negative @business_rule
Escenario: Bloqueo por existencia de solicitud de creación de OC previa en trámite
  Dado que el gestor intenta aprobar la cotización de un Itemplan que ya posee una solicitud de OC previa en estado PENDIENTE
  Cuando presiona "SI" en el diálogo de confirmación de aprobación
  Entonces el backend intercepta la condición algorítmica de integridad (RN-FIJ-002)
  Y rechaza la transacción con código HTTP 409 Conflict
  Y muestra en pantalla la alerta de bloqueo "MSG-FIJ-713"
  Y no genera ninguna solicitud duplicada ni modifica el estado de la obra.

@HU-FIJ-241 @negative @security
Escenario: Intento de dictamen sin permisos de escritura o rol de contrata (SoD)
  Dado que un usuario sin el scope "fija:aprobacion_pin:write" intenta invocar el endpoint de dictamen
  Cuando envía la petición de aprobación
  Entonces el sistema responde con error HTTP 403 Forbidden
  Y muestra el mensaje oficial "MSG-FIJ-711" impidiendo cualquier persistencia transaccional.

@HU-FIJ-241 @alternative @cancel
Escenario: Cancelación de la acción de aprobación en modal de opciones o confirmación
  Dado que el gestor abrió el diálogo de confirmación de aprobación
  Cuando presiona el botón "NO" o "Cancelar"
  Entonces los diálogos se cierran inmediatamente sin realizar llamadas al backend
  Y el Itemplan permanece en estado "DISEÑO" con su cotización pendiente de dictamen en la grilla principal.
```

---

## 5. Requisitos No Funcionales y Criterios DoR / DoD

* **Rendimiento y NFR SLA:** Tiempo de respuesta transaccional del endpoint de dictamen $< 500\text{ ms}$ en $p95$. Apertura y renderizado reactivo del modal $< 100\text{ ms}$.
* **Integridad Transaccional:** Ejecución atómica bajo nivel de aislamiento `Isolation.READ_COMMITTED` y propagación `Propagation.REQUIRED` con reversión total (`rollbackFor = Exception.class`) ante cualquier error de persistencia.
* **Seguridad y Auditoría:** Autenticación mandatoria mediante token JWT RFC 7519 emitido por AWS Cognito. Registro inmutable de eventos en `log_planobra` y publicación asíncrona a Amazon MSK.
* **Cobertura TDD:** Cobertura de pruebas unitarias y de integración $\ge 85\%$ en Spring Boot 3 (`MockMvc`, `DataJpaTest`) y frontend Angular (`Karma`, `Jasmine`).
* **DoR (Definition of Ready):** Especificación funcional aprobada, catálogo de 14 roles RBAC y scope de escritura catalogados, reglas `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002` y `RN-FIJ-011` consolidadas en `01_glosario/`, wireframes de modal homologados con el flujo de proceso.
* **DoD (Definition of Done):** 4 criterios BDD automatizados en verde, análisis SonarQube sin vulnerabilidades (Quality Gate Passed), contrato OpenAPI 3.0 validado, suite documental completa generada en `05_historias/HU-FIJ-241/`.
