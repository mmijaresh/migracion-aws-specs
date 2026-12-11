---
id: HU-FIJ-224
title: "Especificación Técnica: Registro de Sustento Técnico y Circuito de Notificación para Subsanación"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-224 — Especificación Técnica: Registro de Sustento Técnico y Circuito de Notificación para Subsanación

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADREOBS`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_observacion.php::validarItemplan` (Ruta `/itObs`, Permiso DB `300`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se apega a los lineamientos del CoE de Arquitectura Cloud y al arquetipo estándar Spring Boot 3 / AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Modal** | Angular 18+ / `MatDialog` / Reactive Forms | Subcomponente modal reactivo `ObservacionFrenteModalComponent` con directivas de validación reactiva y contador de caracteres. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación criptográfica de tokens JWT Bearer, verificación de firma RS256 e inyección de headers de correlación. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Data JPA, Spring Security y arquitectura hexagonal / por capas. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Persistencia ACID inmutable en tabla `itemplan_observacion_log` y actualización de estado en `itemplan_vali_madre`. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación de eventos de dominio para notificación reactiva hacia la Empresa Colaboradora y servicios de correo/SES. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Micrometer | Métricas de latencia p95, trazabilidad distribuida W3C y logging estructurado JSON. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:observacion_itemplan_madre:write`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`): Emisor titular autorizado para emitir y registrar el sustento técnico.
  * `DESPLIEGUE_SOPORTE` (ID `106`) y `TI_SOPORTE` (ID `149`): Perfiles administrativos para auditoría y soporte.

### 2.2 Validación de Permisos y Segregación SoD (ABAC)

```java
@PreAuthorize("hasAuthority('fija:observacion_itemplan_madre:write')")
@PostMapping("/itemplan-hijo/{idHijo}/observacion")
public ResponseEntity<ObservacionRegistradaResponseDTO> registrarObservacion(
        @AuthenticationPrincipal Jwt jwt,
        @PathVariable("idHijo") @Pattern(regexp = "^[0-9]{2}-[0-9]{10}$") String idHijo,
        @Valid @RequestBody RegistrarObservacionRequestDTO request) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido en token JWT");
    }

    String modulo = jwt.getClaimAsString("custom:modulo");
    if (!"OBRAS_PUBLICAS".equalsIgnoreCase(modulo)) {
        throw new AccessDeniedException("Módulo no autorizado para la operación");
    }

    String usuario = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.ok(observacionService.registrarSustento(idHijo, request, usuario));
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint de Registro

```http
POST /api/v1/obras-publicas/itemplan-hijo/{idHijo}/observacion
Content-Type: application/json
Accept: application/json
Authorization: Bearer <JWT>
X-Correlation-ID: <UUID>
```

#### Path Parameter:
* `idHijo` *(String, obligatorio)*: Código canónico del Itemplan hijo (ej: `26-1549101018`).

#### Request DTO (Java 21 Record con Validación Jakarta):

```java
public record RegistrarObservacionRequestDTO(
    @NotNull(message = "El frente técnico es obligatorio")
    FrenteTecnicoEnum frente,

    @NotBlank(message = "MSG-FIJ-657: Ingrese comentario")
    @Size(max = 2000, message = "El comentario técnico no debe exceder 2000 caracteres")
    String comentario,

    @NotBlank(message = "El origen es obligatorio")
    String origen
) {}
```

#### Request Payload JSON:
```json
{
  "frente": "DISENO",
  "comentario": "El plano de interferencias presenta discrepancias en el cruce de tuberías del sector 3. Se solicita replanteo topográfico y ajuste del metrado de canalización en la partida 11000-0.",
  "origen": "BAN_MADRE_OBS"
}
```

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Escenario de Negocio / Técnico | Mensaje Asociado | Payload de Respuesta |
| :---: | :--- | :--- | :--- |
| `200 OK` | Registro de sustento exitoso y notificación emitida | `MSG-FIJ-684` | `ObservacionRegistradaResponseDTO` |
| `400 Bad Request` | Comentario vacío o espacios en blanco | `MSG-FIJ-657` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-657", "mensaje": "Ingrese comentario" }` |
| `401 Unauthorized` | Token JWT ausente o expirado | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Usuario carece de scope de escritura | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `404 Not Found` | Itemplan hijo no existe en base de datos | `MSG-FIJ-681` | `{ "error": "NOT_FOUND", "codigo": "MSG-FIJ-681", "mensaje": "Itemplan hijo inexistente" }` |
| `409 Conflict` | La obra hija no se encuentra en estado de rechazo | `MSG-FIJ-681` | `{ "error": "CONFLICT", "mensaje": "El frente no registra rechazo activo para observar" }` |
| `500 Internal Error` | Error de persistencia en Aurora o fallo de red | `MSG-FIJ-681` | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Hubo problemas al mostrar datos solicitados" }` |

#### Payload de Éxito (`200 OK`):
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

---

## 5. Matriz de Sincronización S3 / Kafka / BD

```mermaid
flowchart LR
    A["API Request POST /observacion"] --> B["Spring Boot Core Engine"]
    B --> C["PostgreSQL Aurora (Log inmutable + Update)"]
    B --> D["Kafka MSK (Evento Observación)"]
    D --> E["Notification Worker (SES / Email EECC)"]
    D --> F["Audit & BI Consumer (Data Lakehouse)"]
```

### 5.1 Evento de Dominio Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.observacion-registrada.v1`
* **Schema Registry:** JSON Schema / Avro
* **Clave de Partición:** `itemplan`
* **Payload:**
```json
{
  "eventId": "e67b9c24-4f81-4b13-8a9d-53182b8a01f9",
  "eventType": "OBSERVACION_TECNICA_REGISTRADA",
  "timestamp": "2026-10-19T17:35:00Z",
  "version": "1.0.0",
  "data": {
    "itemplanHijo": "26-1549101018",
    "itemplanMadre": "M-26-10-016",
    "frente": "DISENO",
    "comentario": "El plano de interferencias presenta discrepancias en el cruce de tuberías del sector 3.",
    "eeccId": 45,
    "gestorUsuario": "C99812",
    "requiresValidationReactivation": true
  }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Bitácora inmutable de observaciones de obras hijas
CREATE TABLE IF NOT EXISTS itemplan_observacion_log (
    id BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(30) NOT NULL,
    frente VARCHAR(20) NOT NULL CHECK (frente IN ('DISENO', 'OPERACION')),
    comentario TEXT NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    notificado_eecc BOOLEAN DEFAULT TRUE NOT NULL,
    activo BOOLEAN DEFAULT TRUE NOT NULL,
    CONSTRAINT chk_obs_comentario_not_empty CHECK (LENGTH(TRIM(comentario)) > 0)
);

CREATE INDEX idx_itemplan_obs_log_itemplan ON itemplan_observacion_log (itemplan, frente);
CREATE INDEX idx_itemplan_obs_log_fecha ON itemplan_observacion_log (fecha_registro DESC);

-- Actualización atómica en la tabla de control de validación
-- Al registrarse la observación:
UPDATE itemplan_vali_madre
SET 
    observacion_diseno = CASE WHEN :frente = 'DISENO' THEN :comentario ELSE observacion_diseno END,
    observacion_operacion = CASE WHEN :frente = 'OPERACION' THEN :comentario ELSE observacion_operacion END,
    fecha_observacion = CURRENT_TIMESTAMP,
    usuario_observacion = :usuario,
    subsanado = FALSE
WHERE itemplan = :itemplan;
```

---

## 7. Lógica de Servicio Spring Boot 3 y Transaccionalidad

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ObservacionItemplanService {

    private final ItemplanObservacionLogRepository logRepository;
    private final ItemplanValiMadreRepository valiMadreRepository;
    private final KafkaTemplate<String, Object> kafkaTemplate;

    private static final String TOPIC_OBS = "fija.obras-publicas.observacion-registrada.v1";

    @Transactional(rollbackFor = Exception.class)
    public ObservacionRegistradaResponseDTO registrarSustento(
            String itemplan,
            RegistrarObservacionRequestDTO request,
            String usuario) {

        log.info("Iniciando registro de observacion para itemplan: {}, frente: {}, usuario: {}", 
                itemplan, request.frente(), usuario);

        // 1. Validar que la obra hija exista y registre rechazo en el frente
        ItemplanValiMadre valiEntity = valiMadreRepository.findById(itemplan)
                .orElseThrow(() -> new ResourceNotFoundException("ItemPlan no encontrado"));

        if (request.frente() == FrenteTecnicoEnum.DISENO && !"RECHAZAR".equalsIgnoreCase(valiEntity.getEstadoDi())) {
            throw new BusinessException("El frente de Diseño no registra rechazo activo");
        }
        if (request.frente() == FrenteTecnicoEnum.OPERACION && !"RECHAZAR".equalsIgnoreCase(valiEntity.getEstadoOpe())) {
            throw new BusinessException("El frente de Operación no registra rechazo activo");
        }

        // 2. Persistir registro inmutable en bitacora (RN-FIJ-002)
        ItemplanObservacionLog logEntry = ItemplanObservacionLog.builder()
                .itemplan(itemplan)
                .frente(request.frente().name())
                .comentario(request.comentario().trim())
                .usuarioRegistro(usuario)
                .fechaRegistro(Instant.now())
                .notificadoEecc(true)
                .activo(true)
                .build();
        logRepository.save(logEntry);

        // 3. Actualizar registro en itemplan_vali_madre
        if (request.frente() == FrenteTecnicoEnum.DISENO) {
            valiEntity.setObservacionDiseno(request.comentario().trim());
        } else {
            valiEntity.setObservacionOperacion(request.comentario().trim());
        }
        valiEntity.setSubsanado(false);
        valiMadreRepository.save(valiEntity);

        // 4. Publicar evento asincrono en Kafka MSK
        ObservacionRegistradaEvent event = ObservacionRegistradaEvent.builder()
                .eventId(UUID.randomUUID().toString())
                .eventType("OBSERVACION_TECNICA_REGISTRADA")
                .timestamp(Instant.now())
                .itemplanHijo(itemplan)
                .itemplanMadre(valiEntity.getItemplanMadre())
                .frente(request.frente().name())
                .comentario(request.comentario().trim())
                .gestorUsuario(usuario)
                .build();
        
        kafkaTemplate.send(TOPIC_OBS, itemplan, event);

        return new ObservacionRegistradaResponseDTO(
                logEntry.getId(),
                itemplan,
                request.frente().name(),
                "OBSERVADO",
                "MSG-FIJ-684",
                "Se validó correctamente",
                true,
                Instant.now()
        );
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant Modal as Modal Observación (Angular 18+)
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant MSK as Apache Kafka (AWS MSK)
    participant Worker as Notification Worker / SES
    participant Contrata as Empresa Colaboradora (EECC)

    Gestor->>Modal: Redacta sustento en txtComentario y hace clic en "Aceptar"
    Modal->>Modal: Validación reactiva (txtComentario no vacío, longitud <= 2000)
    
    alt Comentario Vacío
        Modal-->>Gestor: Muestra alerta MSG-FIJ-657 ("Ingrese comentario") y detiene envío
    else Comentario Válido
        Modal->>Gateway: POST /api/v1/obras-publicas/itemplan-hijo/{id}/observacion (Bearer JWT)
        Gateway->>Gateway: Valida firma JWT y scope fija:observacion_itemplan_madre:write
        Gateway->>Backend: Forward request con X-Correlation-ID
        
        Backend->>Backend: Verifica permiso de usuario y valida estado de rechazo previo
        Backend->>DB: INSERT INTO itemplan_observacion_log (RN-FIJ-002)
        Backend->>DB: UPDATE itemplan_vali_madre (observacion, subsanado=FALSE)
        DB-->>Backend: Commit transaccional exitoso
        
        Backend->>MSK: Publicar evento en fija.obras-publicas.observacion-registrada.v1
        Backend-->>Gateway: 200 OK (MSG-FIJ-684: "Se validó correctamente")
        Gateway-->>Modal: HTTP 200 OK con payload de confirmación
        Modal-->>Gestor: Despliega Toast MSG-FIJ-684 y cierra el diálogo modal
        
        MSK->>Worker: Consume evento OBSERVACION_TECNICA_REGISTRADA
        Worker->>Contrata: Envía notificación técnica con sustento de rechazo
        
        Note over Contrata,DB: EECC elabora subsanaciones en ingeniería y campo
        Contrata->>Backend: Carga expediente corregido en diseño ejecutado
        Backend->>DB: UPDATE itemplan_vali_madre SET subsanado=TRUE
        Note over Backend,DB: RN-FIJ-019: Reactiva automáticamente lápiz en /banIMadreVali
    end
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Diagnóstico y Salud
* **URL:** `GET /actuator/health`
* **Componentes Monitoreados:**
  * `db`: Estado de conexión al clúster Aurora PostgreSQL.
  * `kafka`: Liveness y conectividad al cluster AWS MSK.
  * `diskSpace`: Espacio disponible en disco.

```json
{
  "status": "UP",
  "components": {
    "db": {
      "status": "UP",
      "details": {
        "database": "PostgreSQL",
        "validationQuery": "isValid()"
      }
    },
    "kafka": {
      "status": "UP",
      "details": {
        "clusterId": "msk-fija-prod-01"
      }
    }
  }
}
```

### 9.2 Métricas Operativas Micrometer
* `http.server.requests`: Latencia $p95$ y tasa de errores por status code en `/itemplan-hijo/{id}/observacion`.
* `observaciones.registradas.total`: Contador acumulado de observaciones por frente (`DISENO` vs `OPERACION`).
* `kafka.producer.errors`: Conteo de fallas de publicación hacia el broker Kafka.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** Cumplimiento estricto de URI REST pluralizada en minúsculas con prefijo de versionamiento `/api/v1/obras-publicas/`, códigos de estado HTTP estándar y trazabilidad mediante cabecera `X-Correlation-ID`.
* **CoE Seguridad & DevSecOps:** Token JWT validado criptográficamente en API Gateway y verificado a nivel método mediante `@PreAuthorize`. Cero credenciales expuestas en código; secretos administrados mediante AWS Secrets Manager.
* **FastData & Event-Driven:** Desacoplamiento total de la emisión de notificaciones mediante eventos asíncronos Kafka MSK con política de reintentos exponenciales y Dead Letter Queue (DLQ).
* **Gobernanza de Base de Datos:** Llaves primarias `BIGSERIAL`, campos temporales con zona horaria `TIMESTAMP WITH TIME ZONE` e índices B-tree sobre `(itemplan, frente)` para maximizar el rendimiento.

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contrato REST OpenAPI 3.0 documentado con validaciones Jakarta completas.
- [x] Modelo relacional DDL PostgreSQL optimizado con índices y constraints.
- [x] Estructura del evento Kafka formalizada en Schema Registry.
- [x] Diagrama de secuencia E2E alineado con la arquitectura Spring Boot 3 / AWS.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio y servicio con Mockito/JUnit 5 (cobertura $\ge 85\%$).
- [ ] Pruebas de integración con `@SpringBootTest` y `Testcontainers` (PostgreSQL y Kafka).
- [ ] Pipeline CI/CD ejecutado con escaneo SonarQube sin vulnerabilidades ni bloqueantes.
- [ ] Verificación de entrega de evento Kafka en ambiente de desarrollo y staging.
- [ ] Documentación del endpoint sincronizada en Swagger UI / Developer Portal.
