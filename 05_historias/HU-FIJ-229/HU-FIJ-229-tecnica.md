---
id: HU-FIJ-229
title: "Especificación Técnica: Gestión de Solicitud y Registro de Sustento Técnico Presupuestal"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-229 — Especificación Técnica: Gestión de Solicitud y Registro de Sustento Técnico Presupuestal

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php::gestionarSolHabPresuMadre` (Ruta `/gestionarSolHabPresuMadre`, Permiso DB `406`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se alinea a los lineamientos CoE y al estándar Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Reactive Forms / MatDialog / Signals | Modales interactivos desacoplados, validación reactiva de longitud de sustento, control preventivo de doble clic y feedback inmediato con Toasts. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes OAuth2, rate limiting e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Security, Spring Data JPA, transaccionalidad declarativa ACID y productor Kafka MSK. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para actualización atómica condicionada a estado `PENDIENTE` y registro inmutable en `solicitud_habilitacion_presupuestal_log`. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación del evento de integración de dominio `fija.obras-publicas.habilitacion-presupuestal-gestionada.v1`. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:habilitacion_presupuestal:manage`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`), `TERRITORIO_INGENIERIA_GESTOR` (ID `145`), `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `PLANESTRATEGICA_CONTROLADOR` (ID `112`), `TI_SOPORTE` (ID `149`), `DESPLIEGUE_SOPORTE` (ID `106`).
* **Perfiles Excluidos por Segregación de Funciones (SoD):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido el acceso con `HTTP 403 Forbidden` (`RN-FIJ-001`).

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@RestController
@RequestMapping("/api/v1/obras-publicas/habilitacion-presupuestal")
@RequiredArgsConstructor
@Validated
public class HabilitacionPresupuestalGestionController {

    private final HabilitacionPresupuestalGestionService gestionService;

    @PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:manage')")
    @PutMapping("/{id}/gestionar")
    public ResponseEntity<SolicitudGestionadaResponseDTO> gestionarSolicitud(
            @PathVariable @Positive Long id,
            @RequestBody @Valid GestionarSolicitudPresupuestalRequestDTO request,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        String usuario = jwt.getClaimAsString("preferred_username");

        return ResponseEntity.ok(gestionService.transicionarAGestionado(id, request.comentario(), usuario));
    }

    @PreAuthorize("hasAuthority('fija:habilitacion_presupuestal:manage')")
    @GetMapping("/{id}/comentario")
    public ResponseEntity<SolicitudComentarioResponseDTO> consultarComentario(
            @PathVariable @Positive Long id,
            @AuthenticationPrincipal Jwt jwt) {

        validarClaimsSegmento(jwt);
        return ResponseEntity.ok(gestionService.obtenerComentario(id));
    }

    private void validarClaimsSegmento(Jwt jwt) {
        String segmento = jwt.getClaimAsString("custom:segmento");
        if (!"FIJA".equalsIgnoreCase(segmento)) {
            throw new AccessDeniedException("Segmento de red inválido");
        }
    }
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Endpoint 1: Transición a GESTIONADO con Sustento Técnico (PUT)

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

### 3.2 Endpoint 2: Consulta de Sustento Técnico en Solo Lectura (GET)

```http
GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/comentario
Authorization: Bearer <JWT>
Accept: application/json
```

#### Response Body DTO (Java 21 Record):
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

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Operación | Causa / Escenario Técnico | Mensaje Asociado | Payload de Respuesta |
| :---: | :---: | :--- | :--- | :--- |
| `200 OK` | `PUT` | Solicitud transicionada a GESTIONADO exitosamente | `MSG-FIJ-679` | `SolicitudGestionadaResponseDTO` |
| `200 OK` | `GET` | Consulta de sustento en solo lectura | N/A | `SolicitudComentarioResponseDTO` |
| `400 Bad Request` | `PUT` | Comentario vacío o menor a 10 caracteres | `MSG-FIJ-671` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-671", "mensaje": "Debe ingresar un comentario para gestionar la solicitud." }` |
| `401 Unauthorized` | Ambas | Token JWT ausente o expirado | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Ambas | Falta scope requerido o contrata excluida | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `404 Not Found` | Ambas | ID de solicitud presupuestal inexistente | N/A | `{ "error": "NOT_FOUND", "mensaje": "La solicitud presupuestal no existe" }` |
| `409 Conflict` | `PUT` | Solicitud no se encuentra en estado PENDIENTE | `MSG-FIJ-672` | `{ "error": "CONFLICT", "codigo": "MSG-FIJ-672", "mensaje": "Solo puede pasar a gestionado la solicitud si esta en estado pendiente." }` |
| `500 Internal Error`| Ambas | Fallo en base de datos PostgreSQL Aurora | N/A | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Error interno al gestionar la solicitud" }` |

#### Payload `200 OK` de Transición Exitosa (`PUT`):
```json
{
  "id": 104,
  "codigoSolicitud": "SHP-2026-10-00004",
  "estadoAnterior": "PENDIENTE",
  "estadoNuevo": "GESTIONADO",
  "usuarioGestion": "C99812",
  "fechaGestion": "2026-10-19T20:25:00Z",
  "codigoMensaje": "MSG-FIJ-679",
  "mensaje": "Se gestionó con éxito la solicitud"
}
```

#### Payload `200 OK` de Consulta de Sustento (`GET`):
```json
{
  "id": 104,
  "codigoSolicitud": "SHP-2026-10-00004",
  "itemplanMadre": "M-26-10-016",
  "comentario": "Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias",
  "usuarioGestion": "C99812",
  "fechaGestion": "2026-10-19T20:25:00Z"
}
```

---

## 5. Matriz de Sincronización Kafka / BD

```mermaid
flowchart TD
    A["Frontend PUT /{id}/gestionar"] --> B["API Gateway"]
    B --> C["ms-obras-publicas-fija"]
    C -->|Valida JWT y Scope| D{"¿Estado previo es PENDIENTE?"}
    D -- No --> E["Error 409 Conflict: MSG-FIJ-672"]
    D -- Sí --> F{"¿Comentario válido?"}
    F -- No --> G["Error 400 Bad Request: MSG-FIJ-671"]
    F -- Sí --> H[("PostgreSQL Aurora: UPDATE shp SET estado = 'GESTIONADO'")]
    H --> I[("PostgreSQL Aurora: INSERT INTO shp_log (Auditoría)")]
    I --> J["Kafka MSK: Publicar fija.obras-publicas.habilitacion-presupuestal-gestionada.v1"]
    J --> K["Response 200 OK: MSG-FIJ-679"]
```

### 5.1 Evento de Integración Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.habilitacion-presupuestal-gestionada.v1`
* **Partition Key:** `codigoSolicitud`
* **Payload:**
```json
{
  "eventId": "e9a1847c-4821-4d37-97d8-8547d251f092",
  "eventType": "SOLICITUD_HABILITACION_PRESUPUESTAL_GESTIONADA",
  "timestamp": "2026-10-19T20:25:00Z",
  "version": "1.0.0",
  "data": {
    "solicitudId": 104,
    "codigoSolicitud": "SHP-2026-10-00004",
    "itemplanMadre": "M-26-10-016",
    "estado": "GESTIONADO",
    "comentario": "Se requiere habilitar una pep con 50000 soles para estudio de suelos y licencias",
    "usuarioGestion": "C99812",
    "fechaGestion": "2026-10-19T20:25:00Z"
  }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Actualización atómica de estado condicionada a PENDIENTE (RN-FIJ-017)
UPDATE solicitud_habilitacion_presupuestal
SET estado = 'GESTIONADO',
    comentario = :comentario,
    usuario_gestion = :usuario,
    fecha_gestion = CURRENT_TIMESTAMP
WHERE id = :id 
  AND estado = 'PENDIENTE';

-- Registro inmutable de auditoría transaccional (RN-FIJ-002)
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

-- Consulta de comentario en solo lectura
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

## 7. Lógica de Servicio Spring Boot 3 y Transaccionalidad

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class HabilitacionPresupuestalGestionService {

    private final SolicitudHabilitacionPresupuestalRepository repository;
    private final SolicitudHabilitacionPresupuestalLogRepository logRepository;
    private final KafkaTemplate<String, Object> kafkaTemplate;

    @Transactional(rollbackFor = Exception.class)
    public SolicitudGestionadaResponseDTO transicionarAGestionado(Long id, String comentario, String usuario) {
        
        // 1. Obtener y verificar estado previo
        SolicitudHabilitacionPresupuestalEntity entity = repository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException("Solicitud no encontrada: " + id));

        if (!"PENDIENTE".equalsIgnoreCase(entity.getEstado())) {
            throw new BusinessException("MSG-FIJ-672", 
                    "Solo puede pasar a gestionado la solicitud si esta en estado pendiente.");
        }

        // 2. Persistir transición
        String estadoAnterior = entity.getEstado();
        Instant ahora = Instant.now();

        entity.setEstado("GESTIONADO");
        entity.setComentario(comentario.trim());
        entity.setUsuarioGestion(usuario);
        entity.setFechaGestion(ahora);
        repository.save(entity);

        // 3. Registrar auditoría (RN-FIJ-002)
        SolicitudHabilitacionPresupuestalLogEntity logEntity = SolicitudHabilitacionPresupuestalLogEntity.builder()
                .idSolicitud(id)
                .accion("GESTION_SUSTENTO_TECNICO")
                .estadoAnterior(estadoAnterior)
                .estadoNuevo("GESTIONADO")
                .usuarioAccion(usuario)
                .fechaAccion(ahora)
                .detalleJson(Map.of("comentario", comentario.trim()))
                .build();
        logRepository.save(logEntity);

        // 4. Publicar evento asíncrono en Kafka MSK
        publicarEventoGestionado(entity, ahora);

        return new SolicitudGestionadaResponseDTO(
                entity.getId(),
                entity.getCodigoSolicitud(),
                estadoAnterior,
                "GESTIONADO",
                usuario,
                ahora,
                "MSG-FIJ-679",
                "Se gestionó con éxito la solicitud"
        );
    }

    @Transactional(readOnly = true)
    public SolicitudComentarioResponseDTO obtenerComentario(Long id) {
        SolicitudHabilitacionPresupuestalEntity entity = repository.findById(id)
                .orElseThrow(() -> new EntityNotFoundException("Solicitud no encontrada: " + id));

        return new SolicitudComentarioResponseDTO(
                entity.getId(),
                entity.getCodigoSolicitud(),
                entity.getItemplanMadre().getItemplanMadre(),
                entity.getComentario(),
                entity.getUsuarioGestion(),
                entity.getFechaGestion()
        );
    }

    private void publicarEventoGestionado(SolicitudHabilitacionPresupuestalEntity entity, Instant timestamp) {
        // Enviar a Kafka topic fija.obras-publicas.habilitacion-presupuestal-gestionada.v1
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Formulario Angular 18+ (Modales en /getSolHabiPres)
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant MSK as Apache Kafka (AWS MSK)

    %% Flujo 1: Gestión de Solicitud (PENDIENTE -> GESTIONADO)
    Note over Gestor,MSK: 1. Transición de PENDIENTE a GESTIONADO
    Gestor->>UI: Clic en ícono de check en fila PENDIENTE
    UI->>UI: Abre modal mdlGestionarSolicitud con SOLICITUD: SHP-...
    Gestor->>UI: Ingresa comentario técnico en txtComentario
    Gestor->>UI: Clic en botón "Gestionar"
    UI->>UI: Valida comentario y abre pop-up preventivo mdlConfirmacionPreventiva
    Gestor->>UI: Clic en botón "SÍ" (btnConfirmarSi)
    UI->>Gateway: PUT /api/v1/obras-publicas/habilitacion-presupuestal/{id}/gestionar (JSON)
    Gateway->>Gateway: Valida token JWT y scope fija:habilitacion_presupuestal:manage
    Gateway->>Backend: Forward request con X-Correlation-ID
    Backend->>DB: SELECT estado FROM solicitud WHERE id = :id
    DB-->>Backend: estado = 'PENDIENTE'
    Backend->>DB: UPDATE solicitud SET estado = 'GESTIONADO', comentario = ?, usuario = ?, fecha = NOW()
    Backend->>DB: INSERT INTO solicitud_log (Auditoría)
    DB-->>Backend: Transacción confirmada
    Backend->>MSK: Publicar evento fija.obras-publicas.habilitacion-presupuestal-gestionada.v1
    Backend-->>Gateway: HTTP 200 OK (MSG-FIJ-679)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Cierra modales, despliega toast MSG-FIJ-679 y actualiza fila a GESTIONADO

    %% Flujo 2: Consulta de Sustento en Solo Lectura
    Note over Gestor,MSK: 2. Consulta de Comentario en Solo Lectura
    Gestor->>UI: Clic en ícono de check en fila GESTIONADO
    UI->>Gateway: GET /api/v1/obras-publicas/habilitacion-presupuestal/{id}/comentario
    Gateway->>Backend: Forward request
    Backend->>DB: SELECT comentario, usuario_gestion, fecha_gestion WHERE id = :id
    DB-->>Backend: Datos de sustento técnico
    Backend-->>Gateway: HTTP 200 OK (SolicitudComentarioResponseDTO)
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Despliega modal mdlVerComentario en modo solo lectura
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Monitoreo
* **URL:** `GET /actuator/health`
* **Componentes:** `db` (Aurora PostgreSQL), `kafka` (AWS MSK).

```json
{
  "status": "UP",
  "components": {
    "db": { "status": "UP", "details": { "database": "PostgreSQL", "validationQuery": "isValid()" } },
    "kafka": { "status": "UP", "details": { "clusterId": "msk-fija-prod-01" } }
  }
}
```

### 9.2 Métricas Micrometer
* `habilitacion.presupuestal.gestionadas.total`: Contador de transiciones a estado `GESTIONADO`.
* `habilitacion.presupuestal.gestion.latency`: Latencia de la transacción de actualización y auditoría.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** Endpoint `PUT` idempotente con `@RestControllerAdvice` y RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & SoD:** Segregación estricta excluyendo contratas colaboradoras mediante `@PreAuthorize`.
* **CoE Observabilidad:** Correlación E2E distribuida entre la API, base de datos y broker Kafka.

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contratos OpenAPI para `PUT` (gestión) y `GET` (comentario) documentados con Jakarta validation.
- [x] Reglas `RN-FIJ-001`, `RN-FIJ-002` y `RN-FIJ-017` homologadas en SSOT.
- [x] Evento Kafka formalizado en Schema Registry.
- [x] 6 Escenarios BDD Gherkin automatizables en QA.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio, servicio y validador con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 6 escenarios BDD en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Verificación de publicación en Kafka MSK y registro de log inmutable.
- [ ] Certificación en ambiente de Staging por el Gestor TDP.
