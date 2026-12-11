---
id: HU-FIJ-226
title: "Especificación Técnica: Registro y Alta de Itemplan Madre con y sin Restricción de Zona"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-226 — Especificación Técnica: Registro y Alta de Itemplan Madre con y sin Restricción de Zona

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_registro.php::validaRegistroItemplanMadre` (Ruta `/getItemplanMadre`, Permiso DB `285`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se alinea a los lineamientos CoE y al estándar Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / Reactive Forms / Google Maps SDK | Captura y validación reactiva de metadatos, control de archivo multipart y georreferenciación cartográfica satelital. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes, cuotas de subida multipart (hasta 50 MB) e inyección de Correlation-ID. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio desacoplado con Spring Security, Spring Data JPA, AWS SDK v2 para Amazon S3 y Kafka Producer. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID para persistencia atómica en `itemplan_madre` y `itemplan_madre_log`. |
| **Almacenamiento Documental** | Amazon Simple Storage Service (S3) | Bucket seguro para almacenamiento de cartas oficiales PDF con cifrado en reposo SSE-KMS y versionado. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación del evento de integración `fija.obras-publicas.itemplan-madre-creado.v1`. |
| **Servicios Externos** | Google Maps Platform (Geocoding API) | Resolución inversa de coordenadas geográficas hacia ubigeo político y validación de cobertura de MDF. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido Estándar:** `fija:registro_itemplan_madre:write`
* **Scope Requerido Sin Restricción de Zona:** `fija:registro_itemplan_madre:unrestricted_zone`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`) y `TERRITORIO_INGENIERIA_GESTOR` (ID `145`): Alta estándar con autocompletado de EECC por central MDF.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`): Acceso habilitado a la modalidad libre sin restricción de zona (`?zona=true`).
* **Perfiles Excluidos (SoD):** `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Prohibido el acceso con `HTTP 403 Forbidden`.

### 2.2 Validación de Permisos en Controlador Spring Boot 3

```java
@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:write')")
@PostMapping(consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
public ResponseEntity<ItemplanMadreCreadoResponseDTO> registrarItemplanMadre(
        @AuthenticationPrincipal Jwt jwt,
        @RequestPart("datos") @Valid CrearItemplanMadreRequestDTO request,
        @RequestPart("cartaPdf") MultipartFile cartaPdf) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido");
    }

    // Validación de autorización para modalidad sin restricción de zona
    if (request.sinRestriccionZona()) {
        boolean hasUnrestrictedScope = jwt.hasClaim("scope") && 
                jwt.getClaimAsString("scope").contains("fija:registro_itemplan_madre:unrestricted_zone");
        String role = jwt.getClaimAsString("custom:role");
        boolean isAuthorizedRole = "TERRITORIO_INGENIERIA_JEFE".equals(role) || 
                                   "DESPLIEGUE_SOPORTE".equals(role) || 
                                   "TI_SOPORTE".equals(role);

        if (!hasUnrestrictedScope && !isAuthorizedRole) {
            throw new AccessDeniedException("No cuenta con privilegios para registrar obras sin restricción de zona");
        }
    }

    String usuario = jwt.getClaimAsString("preferred_username");
    return ResponseEntity.status(HttpStatus.CREATED)
            .body(itemplanMadreAltaService.crearItemplanMadre(request, cartaPdf, usuario));
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint Multipart

```http
POST /api/v1/obras-publicas/itemplan-madre
Authorization: Bearer <JWT>
Content-Type: multipart/form-data
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Form-Data Parameters:
* `datos` *(application/json, obligatorio)*: DTO JSON con metadatos del expediente.
* `cartaPdf` *(application/pdf, obligatorio)*: Archivo binario de carta oficial (tamaño `<= 40 MB`).

#### DTO de Entrada (Java 21 Record):
```java
public record CrearItemplanMadreRequestDTO(
    @NotNull(message = "MSG-FIJ-670") Long subproyectoId,
    @NotBlank(message = "MSG-FIJ-670") String nombreObra,
    @NotNull(message = "MSG-FIJ-670") @Positive BigDecimal monto,
    @NotNull PrioridadEnum prioridad,
    @NotBlank(message = "MSG-FIJ-665") String cui,
    @NotBlank String nombreCliente,
    @NotBlank String numeroCarta,
    @NotNull LocalDate fechaRecepcion,
    @NotNull(message = "MSG-FIJ-668") Double coordX,
    @NotNull(message = "MSG-FIJ-668") Double coordY,
    @NotBlank String departamento,
    @NotBlank String provincia,
    @NotBlank String distrito,
    Long eeccId,
    boolean sinRestriccionZona
) {}
```

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Escenario de Negocio / Técnico | Mensaje Asociado | Payload de Respuesta |
| :---: | :--- | :--- | :--- |
| `201 Created` | Expediente registrado exitosamente y PDF guardado | `MSG-FIJ-667` | `ItemplanMadreCreadoResponseDTO` |
| `400 Bad Request` | Archivo excede 40 MB o no es PDF | `MSG-FIJ-664` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-664", "mensaje": "El archivo adjunto no es válido..." }` |
| `400 Bad Request` | Omisión de CUI obligatorio | `MSG-FIJ-665` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-665", "mensaje": "El CUI es requerido..." }` |
| `400 Bad Request` | Omisión de coordenadas cartográficas | `MSG-FIJ-668` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-668", "mensaje": "Debe ubicar el proyecto en el mapa..." }` |
| `400 Bad Request` | Omisión de carta oficial en PDF | `MSG-FIJ-669` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-669", "mensaje": "La carga de la Carta Oficial es obligatoria..." }` |
| `400 Bad Request` | Omisión de subproyecto, nombre o monto | `MSG-FIJ-670` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-670", "mensaje": "Subproyecto, Nombre y Monto requeridos..." }` |
| `401 Unauthorized` | Token JWT vencido o ausente | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Acceso denegado o perfil contrata excluido | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `422 Unprocessable` | Coordenadas no corresponden a ninguna central MDF | N/A | `{ "error": "UNPROCESSABLE_ENTITY", "mensaje": "Punto fuera de cobertura técnica" }` |
| `500 Internal Error` | Error de persistencia en Aurora o fallo de subida a S3 | `MSG-FIJ-681` | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Error en el procesamiento del alta" }` |

#### Payload `201 Created` de Confirmación:
```json
{
  "itemplanMadre": "M-26-10-016",
  "codigoMensaje": "MSG-FIJ-667",
  "mensaje": "Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016",
  "nombreArchivoPdf": "Carta_M-26-10-016.pdf",
  "eeccAsignada": "TECHTRONIC",
  "estado": "Registrado",
  "timestamp": "2026-10-19T17:55:00Z"
}
```

---

## 5. Matriz de Sincronización S3 / Kafka / BD

```mermaid
flowchart TD
    A["Frontend Multipart Request"] --> B["API Gateway"]
    B --> C["ms-obras-publicas-fija"]
    C -->|1. Upload Binary PDF| D["AWS S3 Bucket: bucket-obras-publicas-cartas"]
    C -->|2. Insert Record| E[("PostgreSQL Aurora: itemplan_madre")]
    C -->|3. Insert Audit Trail| F[("PostgreSQL Aurora: itemplan_madre_log")]
    C -->|4. Publish Event| G["Kafka MSK: fija.obras-publicas.itemplan-madre-creado.v1"]
```

### 5.1 Evento de Integración Apache Kafka (AWS MSK)
* **Topic:** `fija.obras-publicas.itemplan-madre-creado.v1`
* **Partition Key:** `itemplanMadre`
* **Payload:**
```json
{
  "eventId": "c71a39d2-938b-4b11-a8cf-89104ef91b72",
  "eventType": "ITEMPLAN_MADRE_CREADO",
  "timestamp": "2026-10-19T17:55:00Z",
  "version": "1.0.0",
  "data": {
    "itemplanMadre": "M-26-10-016",
    "subproyectoId": 25,
    "nombrePlan": "MEJORAMIENTO AV BRASIL",
    "monto": 150000.00,
    "cui": "2541890",
    "eeccId": 18,
    "coordenadas": { "x": -77.04285140, "y": -12.08332150 },
    "departamento": "LIMA",
    "provincia": "LIMA",
    "distrito": "JESUS MARIA",
    "gestorUsuario": "C99812",
    "sinRestriccionZona": false
  }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Estructura de la tabla maestra de expedientes madre
CREATE TABLE IF NOT EXISTS itemplan_madre (
    id BIGSERIAL PRIMARY KEY,
    itemplan_madre VARCHAR(20) NOT NULL UNIQUE,
    proyecto VARCHAR(50) DEFAULT 'OBRAS PUBLICAS' NOT NULL,
    subproyecto_id BIGINT NOT NULL REFERENCES subproyecto(id),
    fase INT DEFAULT 2026 NOT NULL,
    nombre_madre VARCHAR(255) NOT NULL,
    monto NUMERIC(15,2) NOT NULL,
    prioridad VARCHAR(2) DEFAULT 'NO' NOT NULL CHECK (prioridad IN ('SI', 'NO')),
    cui VARCHAR(50) NOT NULL,
    nombre_cliente VARCHAR(255) NOT NULL,
    numero_carta VARCHAR(100) NOT NULL,
    fecha_recepcion DATE NOT NULL,
    coord_x NUMERIC(12,8) NOT NULL,
    coord_y NUMERIC(12,8) NOT NULL,
    departamento VARCHAR(100) NOT NULL,
    provincia VARCHAR(100) NOT NULL,
    distrito VARCHAR(100) NOT NULL,
    mdf_id BIGINT REFERENCES central(id),
    eecc_id BIGINT NOT NULL REFERENCES eecc(id),
    sin_restriccion_zona BOOLEAN DEFAULT FALSE NOT NULL,
    ruta_carta_pdf VARCHAR(500) NOT NULL,
    nombre_archivo_pdf VARCHAR(255) NOT NULL,
    estado VARCHAR(50) DEFAULT 'Registrado' NOT NULL,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);

CREATE INDEX idx_itemplan_madre_num ON itemplan_madre (itemplan_madre);
CREATE INDEX idx_itemplan_madre_subp ON itemplan_madre (subproyecto_id);

-- Secuencia para generación atómica del código canónico M-AA-MM-XXX
CREATE SEQUENCE IF NOT EXISTS seq_itemplan_madre_correlativo START WITH 1 INCREMENT BY 1;
```

---

## 7. Lógica de Servicio Spring Boot 3 y Transaccionalidad

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ItemplanMadreAltaService {

    private final ItemplanMadreRepository repository;
    private final CentralService centralService;
    private final S3Client s3Client;
    private final KafkaTemplate<String, Object> kafkaTemplate;

    @Value("${aws.s3.bucket-cartas}")
    private String bucketCartas;

    @Transactional(rollbackFor = Exception.class)
    public ItemplanMadreCreadoResponseDTO crearItemplanMadre(
            CrearItemplanMadreRequestDTO request,
            MultipartFile cartaPdf,
            String usuario) {

        // 1. Validar integridad del archivo PDF (RN-FIJ-019)
        validarArchivoPdf(cartaPdf);

        // 2. Resolver EECC según la modalidad (RN-FIJ-017)
        Long eeccIdFinal;
        Long mdfId = null;
        if (request.sinRestriccionZona()) {
            if (request.eeccId() == null) {
                throw new BusinessException("Debe seleccionar una EECC en la modalidad sin restricción de zona");
            }
            eeccIdFinal = request.eeccId();
        } else {
            // Resolver MDF por coordenadas (RN-FIJ-016)
            CentralMdfDTO mdf = centralService.resolverPorCoordenadas(request.coordX(), request.coordY());
            mdfId = mdf.id();
            eeccIdFinal = mdf.eeccId();
        }

        // 3. Generar código canónico M-AA-MM-XXX (RN-FIJ-020)
        String codigoMadre = generarCodigoCanonico();

        // 4. Subir carta oficial a S3
        String keyS3 = String.format("cartas/%s/Carta_%s.pdf", codigoMadre, codigoMadre);
        subirArchivoS3(cartaPdf, keyS3);

        // 5. Persistir entidad en Aurora PostgreSQL
        ItemplanMadreEntity entity = ItemplanMadreEntity.builder()
                .itemplanMadre(codigoMadre)
                .proyecto("OBRAS PUBLICAS")
                .subproyectoId(request.subproyectoId())
                .fase(2026)
                .nombreMadre(request.nombreObra().trim())
                .monto(request.monto())
                .prioridad(request.prioridad().name())
                .cui(request.cui().trim())
                .nombreCliente(request.nombreCliente().trim())
                .numeroCarta(request.numeroCarta().trim())
                .fechaRecepcion(request.fechaRecepcion())
                .coordX(request.coordX())
                .coordY(request.coordY())
                .departamento(request.departamento().trim())
                .provincia(request.provincia().trim())
                .distrito(request.distrito().trim())
                .mdfId(mdfId)
                .eeccId(eeccIdFinal)
                .sinRestriccionZona(request.sinRestriccionZona())
                .rutaCartaPdf(keyS3)
                .nombreArchivoPdf(String.format("Carta_%s.pdf", codigoMadre))
                .estado("Registrado")
                .usuarioRegistro(usuario)
                .fechaRegistro(Instant.now())
                .build();
        repository.save(entity);

        // 6. Publicar evento asíncrono en Kafka MSK
        publicarEventoKafka(entity, usuario);

        return new ItemplanMadreCreadoResponseDTO(
                codigoMadre,
                "MSG-FIJ-667",
                String.format("Se ha creado con éxito el ITEMPLAN MADRE: %s", codigoMadre),
                entity.getNombreArchivoPdf(),
                entity.getEecc().getNombreEecc(),
                "Registrado",
                Instant.now()
        );
    }

    private void validarArchivoPdf(MultipartFile file) {
        if (file == null || file.isEmpty()) {
            throw new BusinessException("MSG-FIJ-669", "La carga de la Carta Oficial en formato PDF es obligatoria");
        }
        if (!"application/pdf".equalsIgnoreCase(file.getContentType()) || file.getSize() > 41_943_040L) {
            throw new BusinessException("MSG-FIJ-664", "Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB");
        }
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Formulario Angular 18+ (/getItemplanMadre)
    participant Maps as Google Maps Platform
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant S3 as Amazon S3 Bucket
    participant MSK as Apache Kafka (AWS MSK)

    Gestor->>UI: Completa datos generales y adjunta carta PDF
    Gestor->>UI: Hace clic sobre el mapa satelital
    UI->>Maps: Geocoding Request (lat, lng)
    Maps-->>UI: Retorna Ubigeo y dirección política
    UI->>UI: Autocompleta Coordenadas X/Y y Ubigeo sin permitir edición manual

    alt Modalidad Estándar
        UI->>Backend: GET /api/v1/centrales/resolver-mdf?lat=...&lng=...
        Backend-->>UI: Retorna MDF y EECC adjudicada
        UI->>UI: Bloquea campo EECC con contrata autocompletada
    else Modalidad Sin Restricción (?zona=true)
        UI->>UI: Habilita cboEecc como menú desplegable para selección libre
        Gestor->>UI: Selecciona contrata manualmente
    end

    Gestor->>UI: Hace clic en botón "Registrar"
    UI->>Gateway: POST /api/v1/obras-publicas/itemplan-madre (Multipart FormData)
    Gateway->>Gateway: Valida token JWT y scope fija:registro_itemplan_madre:write
    Gateway->>Backend: Forward multipart request con X-Correlation-ID

    Backend->>Backend: Valida reglas de negocio (CUI, PDF, Monto, Coordenadas)
    Backend->>S3: PutObject (Carta_M-AA-MM-XXX.pdf)
    S3-->>Backend: S3 ETag confirmation
    Backend->>DB: INSERT INTO itemplan_madre (código M-AA-MM-XXX, estado 'Registrado')
    DB-->>Backend: Inserción confirmada
    Backend->>MSK: Publicar evento fija.obras-publicas.itemplan-madre-creado.v1
    Backend-->>Gateway: HTTP 201 Created (MSG-FIJ-667)
    Gateway-->>UI: HTTP 201 Created
    UI-->>Gestor: Despliega pop-up modal con check verde y código generado
    Gestor->>UI: Clic en "OK" del pop-up modal
    UI-->>Gestor: Redirección automática hacia /banIMadre
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Monitoreo
* **URL:** `GET /actuator/health`
* **Componentes:** `db` (Aurora PostgreSQL), `s3` (Bucket Cartas), `kafka` (AWS MSK).

```json
{
  "status": "UP",
  "components": {
    "db": { "status": "UP", "details": { "database": "PostgreSQL" } },
    "s3": { "status": "UP", "details": { "bucket": "bucket-obras-publicas-cartas" } },
    "kafka": { "status": "UP", "details": { "clusterId": "msk-fija-prod-01" } }
  }
}
```

### 9.2 Métricas Micrometer
* `itemplan.madre.creados.total`: Contador de altas discriminadas por modalidad (`estandar` vs `sin_zona`).
* `s3.upload.latency`: Latencia $p95$ en la carga de cartas en PDF.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** Endpoint `POST /itemplan-madre` bajo estándar REST multipart, manejo unificado de errores con `@RestControllerAdvice` y RFC 7807 (`ProblemDetail`).
* **CoE Seguridad & SoD:** Segregación estricta excluyendo contratas colaboradoras mediante `@PreAuthorize`.
* **CoE Observabilidad:** Correlación E2E distribuida entre la API, almacenamiento documental y broker Kafka.

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contrato OpenAPI Multipart documentado con validaciones Jakarta.
- [x] Modelo relacional DDL PostgreSQL estructurado con llaves foráneas y secuencia canónica.
- [x] Evento Kafka formalizado en Schema Registry.
- [x] 9 Escenarios BDD Gherkin automatizables en QA.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias de repositorio, servicio y validador con cobertura $\ge 85\%$.
- [ ] Pruebas de integración E2E automatizadas para los 9 escenarios BDD en verde.
- [ ] Análisis SonarQube aprobado (0 vulnerabilidades, 0 code smells críticos).
- [ ] Verificación de almacenamiento en bucket S3 y publicación en Kafka MSK.
- [ ] Certificación en ambiente de Staging por el Gestor TDP.
