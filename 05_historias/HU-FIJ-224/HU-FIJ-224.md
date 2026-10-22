---
id: HU-FIJ-224
title: "Registro de Sustento Técnico y Circuito de Notificación para Subsanación"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-223
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / MatDialog)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
  notification_service: "AWS SES / EventBridge"
last_updated: 2026-10-20
---

# HU-FIJ-224 — Registro de Sustento Técnico y Circuito de Notificación para Subsanación

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-224` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modales de Observación Técnica (Diseño y Operación) |
| **Flujo Origen** | `FL-FIJ-RT-BANIMADREOBS` ([bandeja_observacion_itemplan_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_observacion_itemplan_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) [Emisor] / Empresa Colaboradora (EECC) [Receptor] |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE` (ID `300`) |
| **Scope OAuth2** | `fija:observacion_itemplan_madre:write` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`),
* **Quiero:** Registrar obligatoriamente el sustento técnico y justificación de no conformidad en los modales de observación de Diseño u Operación de una obra hija, persistir la observación en bitácora inmutable y formalizar la notificación correctiva hacia la Empresa Colaboradora (EECC),
* **Para:** Garantizar la trazabilidad contractual de las causas de rechazo y habilitar la reactivación automática de la obra en la Bandeja de Validación (`/banIMadreVali`) una vez que la EECC cargue los levantamientos técnicos corregidos en el diseño ejecutado.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Exclusivo para usuarios autenticados con credenciales vigentes y perfil habilitado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`). Sin el rol correspondiente se emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Toda petición mutacional `POST` debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante | **Control de Acceso por Módulo:** Requiere el permiso DB `300`. Los contratistas (`ID 127`) tienen acceso de solo lectura o recepción de avisos, restringiéndose la emisión de observaciones al Gestor TDP titular. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría de Estados de Obra:** Toda observación técnica debe persistir de manera inmutable en la bitácora `itemplan_observacion_log`: fecha/hora oficial UTC, ID del Gestor TDP firmante, frente evaluado (`DISEÑO` u `OPERACIÓN`) y el texto íntegro del sustento técnico. | N/A |
| `RN-FIJ-018` | Bloqueante | **Obligatoriedad del Sustento Técnico:** Prohibido registrar o confirmar una observación técnica con el campo de comentario vacío (`txtComentario.trim().length > 0`). Límite máximo de 2000 caracteres. Si el usuario intenta guardar sin contenido, se bloquea la mutación y se emite la advertencia `MSG-FIJ-657`. | `MSG-FIJ-657` |
| `RN-FIJ-019` | Automatización | **Reactivación Automática en Validación tras Subsanación:** Tras la carga de correcciones técnicas por la EECC en el diseño ejecutado, el sistema no exige reingresos manuales en `/banIMadreObs`; automáticamente en `/banIMadreVali` se vuelve a habilitar el ícono de lápiz para que el Gestor TDP ejecute la reevaluación. | `MSG-FIJ-689` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-657` [Advertencia]: *"Ingrese comentario"*
* `MSG-FIJ-684` [Éxito]: *"Se validó correctamente"*
* `MSG-FIJ-689` [Información]: *"Observación técnica registrada. Notificación generada para subsanación por parte de la EECC"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:observacion_itemplan_madre:write`
* **Evaluación en Backend:** Decorador `@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:write')")`.
* **Claims ABAC Evaluados:** `custom:segmento == "FIJA"`, `custom:modulo == "OBRAS_PUBLICAS"`.

### 3.2 Contrato REST OpenAPI 3.0

```http
POST /api/v1/obras-publicas/itemplan-hijo/{idHijo}/observacion
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
```

#### Path Parameter:
* `idHijo` *(String, obligatorio)*: Código único del Itemplan hijo (ej: `26-1549101018`).

#### Request Payload:
```json
{
  "frente": "DISENO",
  "comentario": "El plano de interferencias presenta discrepancias en el cruce de tuberías del sector 3. Se solicita replanteo topográfico.",
  "usuario": "C99812",
  "origen": "BAN_MADRE_OBS"
}
```

#### Códigos de Respuesta HTTP:
* `200 OK`: Retorna `ObservacionRegistradaResponseDTO` con mensaje `MSG-FIJ-684`.
* `400 Bad Request`: Comentario vacío (`MSG-FIJ-657`), frente inválido o payload malformado.
* `401 Unauthorized`: Token ausente o caducado (`MSG-FIJ-691`).
* `403 Forbidden`: Sin privilegios o rol no autorizado (`MSG-FIJ-692`).
* `404 Not Found`: Itemplan hijo inexistente.
* `409 Conflict`: Obra hija en estado no observable o subsanación previa en curso.
* `500 Internal Server Error`: Fallo transaccional en Aurora PostgreSQL o Kafka MSK.

#### Response Payload (`200 OK`):
```json
{
  "idObservacion": 45892,
  "itemplan": "26-1549101018",
  "frente": "DISENO",
  "estado": "OBSERVADO",
  "codigoMensaje": "MSG-FIJ-684",
  "mensaje": "Se validó correctamente",
  "notificacionEeccGenerada": true,
  "timestamp": "2026-10-19T17:35:00Z"
}
```

### 3.3 Evento de Integración Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.observacion-registrada.v1`
* **Partition Key:** `itemplan`
* **Payload Evento:**
```json
{
  "eventId": "e67b9c24-4f81-4b13-8a9d-53182b8a01f9",
  "eventType": "OBSERVACION_TECNICA_REGISTRADA",
  "timestamp": "2026-10-19T17:35:00Z",
  "data": {
    "itemplanHijo": "26-1549101018",
    "itemplanMadre": "M-26-10-016",
    "frente": "DISENO",
    "comentario": "El plano de interferencias presenta discrepancias en el cruce de tuberías del sector 3.",
    "eeccId": 45,
    "gestorUsuario": "C99812"
  }
}
```

### 3.4 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
CREATE TABLE IF NOT EXISTS itemplan_observacion_log (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL,
    frente VARCHAR(20) NOT NULL CHECK (frente IN ('DISENO', 'OPERACION')),
    comentario TEXT NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    notificado_eecc BOOLEAN DEFAULT TRUE NOT NULL,
    activo BOOLEAN DEFAULT TRUE NOT NULL
);

CREATE INDEX idx_itemplan_obs_log_itemplan ON itemplan_observacion_log (itemplan, frente);
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de sustento técnico para frente de Diseño
  Dado que el Gestor de Integratel con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" abre el modal "mdlObservacionFrente" para el frente "DISEÑO"
  Y el modal muestra el título "OBSERVACIÓN DE DISEÑO" y el código del Itemplan hijo correspondiente
  Cuando ingresa en "txtComentario" el sustento: "Plano de interferencia vial presenta discrepancia en sector 3"
  Y presiona el botón "btnAceptar"
  Entonces el sistema valida la presencia de texto y persiste el registro en bitácora de auditoría
  Y muestra la notificación de éxito "MSG-FIJ-684": "Se validó correctamente"
  Y emite el evento Kafka "fija.obras-publicas.observacion-registrada.v1" notificando a la EECC
  Y cierra el modal retornando a la grilla de hijos

@HU-FIJ-224 @smoke @happy_path
Escenario: Registro exitoso de sustento técnico para frente de Operación
  Dado que el Gestor de Integratel con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" abre el modal "mdlObservacionFrente" para el frente "OPERACIÓN"
  Cuando ingresa un sustento técnico válido en "txtComentario" y pulsa "btnAceptar"
  Entonces el sistema persiste la observación de operación con estampa de tiempo y usuario
  Y notifica a la contrata para el levantamiento de observaciones

@HU-FIJ-224 @negative @validation
Escenario: Bloqueo de guardado por comentario obligatorio vacío
  Dado que el usuario tiene abierto el modal de observación técnica
  Cuando deja el campo "txtComentario" vacío o ingresa únicamente espacios en blanco
  Y presiona el botón "btnAceptar"
  Entonces el sistema bloquea el envío hacia el servidor
  Y despliega la alerta de validación "MSG-FIJ-657": "Ingrese comentario"
  Y mantiene el modal abierto con foco en el área de texto

@HU-FIJ-224 @alternative @cancel
Escenario: Cancelación voluntaria del registro de observación
  Dado que el usuario redactó un comentario preliminar en "txtComentario"
  Cuando presiona el botón "btnCancelar" o la tecla Escape
  Entonces el sistema descarta el texto ingresado sin persistir en base de datos
  Y cierra el diálogo modal preservando intacto el estado previo de la obra hija

@HU-FIJ-224 @integration @reactivacion_automatica
Escenario: Reactivación automática de la obra en validación tras subsanación de la EECC
  Dado que se registró exitosamente la observación técnica para el Itemplan hijo
  Cuando la EECC carga los levantamientos técnicos corregidos en el expediente de diseño ejecutado
  Entonces el sistema reactiva automáticamente el ícono de lápiz en la Bandeja de Validación "/banIMadreVali"
  Y no exige reingresos ni pasos adicionales en la bandeja de observaciones
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta transaccional para persistencia y emisión asíncrona menor a 300 ms ($p95$).
* **Concurrencia:** Capacidad para procesar hasta 100 observaciones simultáneas por minuto con bloqueo optimista en `itemplan_vali_madre`.
* **Idempotencia:** Manejo de cabecera `X-Correlation-ID` en API Gateway para prevenir duplicidad en envíos múltiples accidentales.
* **Resiliencia de Notificaciones:** Desacoplamiento asíncrono con Dead Letter Queue (DLQ) en Kafka MSK para notificaciones fallidas hacia EECC.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Reglas de sustento obligatorio (`RN-FIJ-018`) y reactivación automática (`RN-FIJ-019`) homologadas en SSOT.
- [x] Contrato OpenAPI, DTOs y eventos Kafka formalizados.
- [x] Prerrequisito `HU-FIJ-223` completado y en estado `Generated`.
- [x] 5 Escenarios BDD definidos para QA automatizado.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias en Spring Boot 3 y Angular 18+ con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 5 escenarios BDD en verde.
- [ ] Análisis de seguridad y calidad SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Validación de la publicación del evento en tópico Kafka MSK y notificación hacia EECC.
- [ ] Certificación en ambiente de Staging por el Gestor TDP y Product Owner.
