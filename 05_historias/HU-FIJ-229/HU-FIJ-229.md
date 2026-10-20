---
id: HU-FIJ-229
title: "Gestión de Solicitud y Registro de Sustento Técnico Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-FIJ-228
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-002
  - RN-FIJ-017
status: Validado_Funcional
priority: High
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / MatDialog / Angular Signals)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: 2026-10-20
---

# HU-FIJ-229 — Gestión de Solicitud y Registro de Sustento Técnico Presupuestal

## Sección 1: Resumen Ejecutivo e Historia de Usuario

| Atributo | Valor |
| :--- | :--- |
| **Código Historia** | `HU-FIJ-229` |
| **Épica Madre** | `HL-133` (Mantenimiento y Control de Proyectos de Obras Públicas) |
| **Dominio de Negocio** | `fija` (Red Fija y Despliegue) |
| **Bounded Context** | `obras_publicas` |
| **Módulo Funcional** | HubLean → Obras Públicas → Modales de Gestión de Solicitud (`#modalGestion` e `#modalVerComentario`) |
| **Flujo Origen** | `FL-FIJ-RT-BANSOLHABPRE` ([bandeja_solicitud_habilitacion_presupuestal_madre.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/obras_publicas/bandeja_solicitud_habilitacion_presupuestal_madre.md)) |
| **Actores Principales** | Gestor de Integratel (TDP) [Titular operativo] |
| **Permiso RBAC / DB ID** | `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL` (ID `406`) |
| **Scope OAuth2** | `fija:habilitacion_presupuestal:manage` |

### Declaración de la Historia de Usuario
* **Como:** Gestor de Integratel (TDP) con perfil operativo autorizado (`TERRITORIO_INGENIERIA_PUBLICAS_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `PLANESTRATEGICA_CONTROLADOR`, `TI_SOPORTE`, `DESPLIEGUE_SOPORTE`),
* **Quiero:** Disponer de las acciones en fila de la bandeja presupuestal para: (1) abrir el modal interactivo `GESTIONAR SOLICITUD` sobre un expediente en estado `PENDIENTE`, ingresar la justificación técnica obligatoria del requerimiento de fondos, confirmar la operación en el pop-up preventivo y transicionar la solicitud a estado `GESTIONADO`; y (2) abrir el modal de visualización en solo lectura para inspeccionar el sustento registrado en solicitudes gestionadas,
* **Para:** Justificar formalmente la necesidad presupuestal de la obra pública macro ante el equipo de Planificación Financiera (FinOps), garantizando la consistencia técnica previa a la asignación y liquidación del código PEP1 en SAP ERP.

---

## Sección 2: Reglas de Negocio Oficiales (SSOT)

| Código Regla | Categoría | Condición de Negocio y Validación Algorítmica | Mensaje Asociado |
| :--- | :---: | :--- | :--- |
| `RN-GLO-001` | Bloqueante | **Autenticación Centralizada y RBAC:** Acceso restringido exclusivamente a usuarios autenticados con credenciales vigentes y perfiles autorizados (`130`, `145`, `132`, `112`, `149`, `106`). De lo contrario, emite `HTTP 403 Forbidden`. | `MSG-FIJ-692` |
| `RN-GLO-002` | Validación | **Integridad del Token JWT:** Cada petición HTTP debe portar la cabecera `Authorization: Bearer <JWT>` con claims `custom:segmento == "FIJA"` y `custom:modulo == "OBRAS_PUBLICAS"`. | `MSG-FIJ-691` |
| `RN-FIJ-001` | Bloqueante / SoD | **Control de Acceso por Módulo y Exclusión de Contratas:** Requiere el permiso DB `406`. Las contratas colaboradoras (EECC, ID `127`) tienen prohibido terminantemente el acceso a la justificación o consulta de presupuestos internos. | `MSG-FIJ-692` |
| `RN-FIJ-002` | Auditoría | **Trazabilidad y Auditoría Transaccional:** La mutación de estado registra en base de datos de forma inmutable: usuario responsable (`usuario_gestion`), marca temporal oficial UTC (`fecha_gestion = NOW()`) y el texto del sustento en `solicitud_habilitacion_presupuestal_log`. | N/A |
| `RN-FIJ-017` | Transición / Bloqueante | **Justificación Técnica Obligatoria en Transición a GESTIONADO:** La transición de `PENDIENTE` a `GESTIONADO` exige el ingreso de un comentario descriptivo no vacío en `txtComentario` (`MSG-FIJ-671`), condición de estado previo `PENDIENTE` (`MSG-FIJ-672`) y confirmación explícita en pop-up preventivo (`MSG-FIJ-678`). | `MSG-FIJ-671`, `MSG-FIJ-672`, `MSG-FIJ-678`, `MSG-FIJ-679` |

### Mensajería Oficial Vinculada
* `MSG-FIJ-671` [Bloqueante]: *"Debe ingresar un comentario para gestionar la solicitud."*
* `MSG-FIJ-672` [Bloqueante]: *"Solo puede pasar a gestionado la solicitud si esta en estado pendiente."*
* `MSG-FIJ-678` [Confirmación]: *"¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"*
* `MSG-FIJ-679` [Éxito]: *"Se gestionó con éxito la solicitud"*
* `MSG-FIJ-691` [Seguridad]: *"Su sesión ha expirado, ingrese nuevamente al sistema."*
* `MSG-FIJ-692` [Seguridad]: *"Acceso denegado: No cuenta con el permiso requerido para esta acción."*

---

## Sección 3: Especificación Técnica (SDD Cloud Target)

### 3.1 Seguridad, Perfiles y Scopes OAuth2
* **Scope Requerido:** `fija:habilitacion_presupuestal:manage`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Evaluación en Backend:** `@PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:manage')")` en el controlador REST.

### 3.2 Contratos REST OpenAPI 3.0

#### 1. Endpoint para Gestionar Solicitud con Sustento Técnico (PUT):
```http
PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/gestionar
Authorization: Bearer <JWT>
Content-Type: application/json
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Request Body DTO (Java 21 Record):
```java
public record GestionarSolicitudPresupuestalRequestDTO(
    @NotBlank(message = "MSG-FIJ-671")
    @Size(min = 10, max = 1000, message = "El comentario debe tener entre 10 y 1000 caracteres")
    String comentario
) {}
```

#### Response Body DTO (Java 21 Record):
```java
public record SolicitudGestionadaResponseDTO(
    Long id,
    String codigoSolicitud,
    String estadoAnterior,
    String estadoNuevo,
    String usuarioGestion,
    Instant fechaGestion,
    String codigoMensaje,
    String mensaje
) {}
```

#### 2. Endpoint para Consultar Comentario de Sustento (GET):
```http
GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/comentario
Authorization: Bearer <JWT>
Accept: application/json
```

```java
public record SolicitudComentarioResponseDTO(
    Long id,
    String codigoSolicitud,
    String itemplanMadre,
    String comentario,
    String usuarioGestion,
    Instant fechaGestion
) {}
```

### 3.3 Evento de Dominio Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.habilitacion-presupuestal-gestionada.v1`
* **Partition Key:** `codigoSolicitud`
* **Payload Evento:**
```json
{
  "eventId": "e9a1847c-4821-4d37-97d8-8547d251f092",
  "eventType": "SOLICITUD_HABILITACION_PRESUPUESTAL_GESTIONADA",
  "timestamp": "2026-10-19T20:25:00Z",
  "data": {
    "solicitudId": 104,
    "codigoSolicitud": "SHP-2026-10-00004",
    "itemplanMadre": "M-26-10-016",
    "estado": "GESTIONADO",
    "comentario": "Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias MTC",
    "usuarioGestion": "C99812",
    "fechaGestion": "2026-10-19T20:25:00Z"
  }
}
```

### 3.4 Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Transición atómica de estado PENDIENTE a GESTIONADO (RN-FIJ-017)
UPDATE solicitud_habilitacion_presupuestal
SET estado = 'GESTIONADO',
    comentario = :comentario,
    usuario_gestion = :usuario,
    fecha_gestion = CURRENT_TIMESTAMP
WHERE id = :id 
  AND estado = 'PENDIENTE';

-- Registro de bitácora inmutable de auditoría (RN-FIJ-002)
INSERT INTO solicitud_habilitacion_presupuestal_log (
    id_solicitud,
    accion,
    estado_anterior,
    estado_nuevo,
    usuario_accion,
    fecha_accion,
    detalle_json
) VALUES (
    :id,
    'GESTION_SUSTENTO_TECNICO',
    'PENDIENTE',
    'GESTIONADO',
    :usuario,
    CURRENT_TIMESTAMP,
    jsonb_build_object('comentario', :comentario)
);

-- Consulta en solo lectura de sustento registrado
SELECT 
    shp.id,
    shp.codigo_solicitud,
    im.itemplan_madre,
    shp.comentario,
    shp.usuario_gestion,
    shp.fecha_gestion
FROM solicitud_habilitacion_presupuestal shp
JOIN itemplan_madre im ON shp.id_itemplan_madre = im.id
WHERE shp.id = :id;
```

---

## Sección 4: Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-FIJ-229 @smoke @happy_path @gestionar
Escenario: Transición exitosa de solicitud de PENDIENTE a GESTIONADO con sustento técnico
  Dado que el usuario autenticado con perfil "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR" visualiza en la grilla una solicitud en estado "PENDIENTE" con código "SHP-2026-10-00004"
  Cuando presiona el ícono de check "icnGestionar"
  Entonces el sistema abre el diálogo modal "mdlGestionarSolicitud" mostrando en cabecera "SOLICITUD: SHP-2026-10-00004"
  Cuando ingresa en "txtComentario" el texto "Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias"
  Y presiona el botón "btnGestionar"
  Entonces el sistema despliega el pop-up interactivo "mdlConfirmacionPreventiva" con el mensaje oficial "MSG-FIJ-678": "¿Está seguro de realizar la siguiente operación? Asegúrese de validar la información"
  Cuando el usuario presiona el botón "btnConfirmarSi" ("SÍ")
  Entonces el microservicio backend actualiza el estado a "GESTIONADO", registra el usuario y fecha actual de gestión
  Y emite la notificación oficial "MSG-FIJ-679": "Se gestionó con éxito la solicitud"
  Y cierra los modales refrescando la fila en la grilla con el badge "GESTIONADO"

@HU-FIJ-229 @negative @validation_comentario_vacio
Escenario: Bloqueo de gestión por omitir el comentario técnico obligatorio
  Dado que el Gestor se encuentra en el modal "mdlGestionarSolicitud" con el campo "txtComentario" vacío
  Cuando presiona el botón "btnGestionar"
  Entonces el sistema bloquea el avance al pop-up preventivo
  Y despliega la alerta de validación oficial "MSG-FIJ-671": "Debe ingresar un comentario para gestionar la solicitud."
  Y mantiene el foco en el área de texto

@HU-FIJ-229 @alternative @cancel_confirmacion
Escenario: Cancelación de la confirmación preventiva y preservación de datos
  Dado que el Gestor ingresó un comentario válido y visualiza el pop-up preventivo "mdlConfirmacionPreventiva"
  Cuando presiona el botón secundario "btnConfirmarNo" ("NO")
  Entonces el pop-up preventivo se cierra sin persistir cambios en backend
  Y retorna el foco al modal "mdlGestionarSolicitud" preservando intacto el texto ingresado en "txtComentario"

@HU-FIJ-229 @happy_path @ver_comentario
Escenario: Visualización en solo lectura del comentario técnico en estado GESTIONADO
  Dado que el Gestor visualiza en la grilla una solicitud que ya se encuentra en estado "GESTIONADO"
  Cuando presiona el ícono de check "icnVerComentario"
  Entonces el sistema abre el diálogo modal informativo "mdlVerComentario"
  Y el campo "lblComentarioRegistrado" se muestra bloqueado para edición en modo solo lectura exhibiendo el sustento histórico
  Cuando presiona el botón "btnCerrarVerComentario"
  Entonces el modal se cierra retornando el foco a la bandeja sin aplicar cambios

@HU-FIJ-229 @negative @invalid_state
Escenario: Bloqueo de gestión si la solicitud no se encuentra en estado PENDIENTE
  Dado que un usuario intenta enviar una petición de gestión sobre una solicitud que ya está en estado "GESTIONADO" o "ATENDIDO"
  Cuando el microservicio intercepta la solicitud
  Entonces deniega la transición y emite la alerta bloqueante "MSG-FIJ-672": "Solo puede pasar a gestionado la solicitud si esta en estado pendiente."

@HU-FIJ-229 @security @forbidden
Escenario: Bloqueo de mutación a usuarios de Empresa Colaboradora (EECC)
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" intenta gestionar una solicitud presupuestal
  Cuando el microservicio backend intercepta la solicitud HTTP PUT
  Entonces deniega el acceso retornando error HTTP 403 Forbidden
```

---

## Sección 5: Requisitos No Funcionales y Criterios DoR / DoD

### 5.1 Requisitos No Funcionales (NFR)
* **Performance SLA:** Tiempo de respuesta transaccional para la transición a `GESTIONADO` menor a 400 ms ($p95$).
* **Concurrencia Optimista:** Verificación de condición atómica `WHERE id = :id AND estado = 'PENDIENTE'` para prevenir colisiones o dobles transiciones por clics concurrentes.
* **Idempotencia:** Inyección de `X-Correlation-ID` en el request `PUT` para evitar duplicidad de transacciones.
* **Auditoría Estricta:** Registro diferencial inmutable en `solicitud_habilitacion_presupuestal_log` conteniendo el usuario y estado previo/nuevo.

### 5.2 Criterios DoR (Definition of Ready)
- [x] Regla de justificación obligatoria (`RN-FIJ-017`) y exclusión de contratas (`RN-FIJ-001`) homologadas en SSOT.
- [x] Contratos REST OpenAPI documentados para `PUT` (gestión) y `GET` (comentario).
- [x] Prerrequisito `HU-FIJ-228` completado y en estado `Generated`.
- [x] 6 Escenarios BDD Gherkin automatizables en QA.

### 5.3 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio, servicio y validador con Mockito/JUnit 5 (cobertura $\ge 85\%$).
- [ ] Pruebas de integración con `@SpringBootTest`, Testcontainers PostgreSQL y Kafka Broker embebido.
- [ ] Verificación de los 6 escenarios BDD automatizados en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Aprobación en ambiente de Staging por el Gestor TDP titular.
