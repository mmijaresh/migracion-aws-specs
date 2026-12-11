---
id: HU-FIJ-225
title: "Especificación Técnica: Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# HU-FIJ-225 — Especificación Técnica: Consulta y Filtrado en Bandeja Principal de Registros de Itemplan Madre

> **Microservicio:** `ms-obras-publicas-fija`  
> **Bounded Context:** `obras_publicas`  
> **Dominio:** `fija`  
> **Flujo Origen:** `FL-FIJ-RT-BANIMADRE`  
> **Controlador Legacy Asociado:** `controllers/cf_itemplan_madre/C_bandeja_registro.php::consultaTablaItemplanMadre` (Ruta `/banIMadre`, Permiso DB `285`)

---

## 1. Alcance General y Arquitectura Cloud Target

La arquitectura técnica se diseña siguiendo los lineamientos de gobernanza CoE y el estándar Target Spring Boot 3 en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend Web** | Angular 18+ / `MatTable` / Signals | Renderizado de grilla reactiva de 17 columnas, ordenamiento por encabezados y paginación con estado reactivo. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación de firma JWT (RS256), verificación de scopes, inyección de headers W3C y rate limiting. |
| **Backend Core** | Spring Boot 3.3+ / Java 21 (LTS) | Microservicio hexagonal con Spring Security, Spring Data JPA con especificaciones de consulta dinámica y AWS SDK v2. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Repositorio relacional ACID con réplica de lectura para consultas complejas de agregación de obras hijas. |
| **Almacenamiento Documental** | Amazon Simple Storage Service (S3) | Repositorio seguro para cartas oficiales PDF con cifrado KMS en reposo y generación de Pre-signed URLs. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Registro asíncrono de eventos de auditoría y telemetría de accesos documentales. |
| **Observabilidad** | OpenTelemetry / AWS CloudWatch / Micrometer | Métricas de latencia de consulta, rastreo distribuido y logging JSON estructurado. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC)

### 2.1 Especificación de Scopes
* **Scope Requerido:** `fija:registro_itemplan_madre:read`
* **Permiso DB Legacy Asociado:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`
* **Perfiles Técnicos Autorizados:**
  * `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` (ID `130`) y `TERRITORIO_INGENIERIA_GESTOR` (ID `145`): Con filtro zonal (`custom:jefatura`).
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`), `TERRITORIO_PEX_HFC_OPERACIONES` (ID `151`), `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`): Sin restricción territorial.
* **Perfiles Excluidos (SoD):** `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) — Acceso bloqueado con `HTTP 403 Forbidden`.

### 2.2 Validación de Permisos y Segregación Territorial (ABAC)

```java
@PreAuthorize("hasAuthority('fija:registro_itemplan_madre:read')")
@GetMapping
public ResponseEntity<PagedModel<ItemplanMadreDTO>> listarItemplanMadre(
        @AuthenticationPrincipal Jwt jwt,
        @RequestParam(value = "itemplanMadre", required = false) 
        @Pattern(regexp = "^M-[0-9]{2}-[0-9]{2}-[0-9]{3}$", message = "MSG-FIJ-661") String itemplanMadre,
        @PageableDefault(size = 15, sort = "fechaRecepcion", direction = Sort.Direction.DESC) Pageable pageable) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido");
    }

    String modulo = jwt.getClaimAsString("custom:modulo");
    if (!"OBRAS_PUBLICAS".equalsIgnoreCase(modulo)) {
        throw new AccessDeniedException("Módulo no autorizado");
    }

    String role = jwt.getClaimAsString("custom:role");
    String jefatura = null;
    if ("TERRITORIO_INGENIERIA_PUBLICAS_GESTOR".equals(role) || "TERRITORIO_INGENIERIA_GESTOR".equals(role)) {
        jefatura = jwt.getClaimAsString("custom:jefatura");
    }

    return ResponseEntity.ok(itemplanMadreService.consultarBandeja(itemplanMadre, jefatura, pageable));
}
```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Endpoint 1: Consulta Paginada de Expedientes

```http
GET /api/v1/obras-publicas/itemplan-madre?itemplanMadre={codigo}&page={page}&size={size}&sort={sort}
Authorization: Bearer <JWT>
Accept: application/json
X-Correlation-ID: <UUID>
```

#### Query Parameters:
* `itemplanMadre` *(String, opcional)*: Código canónico (ej: `M-26-10-016`).
* `page` *(Integer, opcional, default: 0)*: Número de página (0-indexed).
* `size` *(Integer, opcional, default: 15)*: Tamaño de página (15 por defecto).
* `sort` *(String, opcional, default: "fechaRecepcion,desc")*: Criterio de ordenamiento.

#### DTO de Respuesta (Java 21 Record):
```java
public record ItemplanMadreDTO(
    String itemplanMadre,
    String cui,
    Long cantidadHijos,
    String nombrePlan,
    String pep,
    String proyecto,
    String subproyecto,
    String prioridad,
    BigDecimal monto,
    String solicitud,
    String ordenCompra,
    String eecc,
    String encargado,
    String numeroCarta,
    LocalDate fechaRecepcion,
    String estado,
    boolean tienePdf,
    String nombreArchivoPdf
) {}
```

### 3.2 Endpoint 2: Descarga Segura de Carta PDF (Pre-signed URL S3)

```http
GET /api/v1/obras-publicas/itemplan-madre/{itemplanMadre}/carta-pdf
Authorization: Bearer <JWT>
Accept: application/json
```

#### Path Parameter:
* `itemplanMadre` *(String, obligatorio)*: Código canónico de la obra madre.

---

## 4. Matriz de Respuestas y Payloads JSON

| Código HTTP | Escenario de Negocio / Técnico | Mensaje Oficial | Payload de Respuesta |
| :---: | :--- | :--- | :--- |
| `200 OK` | Consulta exitosa con registros | N/A | `PagedModel<ItemplanMadreDTO>` |
| `200 OK` | URL pre-firmada de carta PDF generada | N/A | `CartaPdfDownloadResponseDTO` |
| `400 Bad Request` | Sintaxis inválida en parámetro `itemplanMadre` | `MSG-FIJ-661` | `{ "error": "BAD_REQUEST", "codigo": "MSG-FIJ-661", "mensaje": "El formato del Itemplan Madre no es válido..." }` |
| `401 Unauthorized` | Token JWT vencido o no suministrado | `MSG-FIJ-691` | `{ "error": "UNAUTHORIZED", "codigo": "MSG-FIJ-691", "mensaje": "Su sesión ha expirado" }` |
| `403 Forbidden` | Acceso denegado o perfil contrata excluido | `MSG-FIJ-692` | `{ "error": "FORBIDDEN", "codigo": "MSG-FIJ-692", "mensaje": "Acceso denegado" }` |
| `404 Not Found` | Expediente sin carta PDF adjunta | `MSG-FIJ-663` | `{ "error": "NOT_FOUND", "codigo": "MSG-FIJ-663", "mensaje": "SIN PDF PARA DESCARGAR" }` |
| `500 Internal Error` | Error de infraestructura o base de datos | `MSG-FIJ-681` | `{ "error": "INTERNAL_SERVER_ERROR", "mensaje": "Error interno del servidor" }` |

#### Payload `200 OK` de Consulta Paginada:
```json
{
  "content": [
    {
      "itemplanMadre": "M-26-10-016",
      "cui": "2498120",
      "cantidadHijos": 4,
      "nombrePlan": "REUBICACION DE REDES AV JAVIER PRADO",
      "pep": "P/26/1001/01",
      "proyecto": "OBRAS PUBLICAS",
      "subproyecto": "MUNICIPALIDADES",
      "prioridad": "SI",
      "monto": 450000.00,
      "solicitud": "SOL-2026-0045",
      "ordenCompra": "4500891234",
      "eecc": "DOMINION PERU S.A.C.",
      "encargado": "CARLOS ALVARADO",
      "numeroCarta": "OF-2026-MML-091",
      "fechaRecepcion": "2026-02-15",
      "estado": "Registrado",
      "tienePdf": true,
      "nombreArchivoPdf": "Carta_M-26-10-016.pdf"
    }
  ],
  "page": {
    "size": 15,
    "totalElements": 1,
    "totalPages": 1,
    "number": 0
  }
}
```

#### Payload `200 OK` de Descarga de Carta:
```json
{
  "itemplanMadre": "M-26-10-016",
  "downloadUrl": "https://bucket-obras-publicas.s3.amazonaws.com/cartas/Carta_M-26-10-016.pdf?X-Amz-Signature=...",
  "expiresInSeconds": 300,
  "fileName": "Carta_M-26-10-016.pdf"
}
```

---

## 5. Matriz de Sincronización S3 / Kafka / BD

```mermaid
flowchart LR
    A["Frontend Angular 18+"] -->|GET /itemplan-madre| B["API Gateway"]
    B --> C["Spring Boot Core Engine"]
    C -->|Consulta SQL Índices| D[("PostgreSQL Aurora")]
    A -->|GET /carta-pdf| C
    C -->|Generar Pre-signed URL| E["AWS S3 Bucket Documental"]
    C -->|Evento Auditoría| F["Kafka MSK (fija.auditoria)"]
```

* **Bucket S3:** `s3://bucket-obras-publicas-cartas/`
* **Políticas de Acceso:** Encriptación SSE-KMS, acceso privado exclusivo vía IAM Role de ECS/EKS y URLs pre-firmadas temporales (TTL 300 s).

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Índices B-Tree optimizados para la consulta de bandeja
CREATE INDEX IF NOT EXISTS idx_itemplan_madre_codigo 
    ON itemplan_madre (itemplan_madre);

CREATE INDEX IF NOT EXISTS idx_itemplan_madre_subproyecto_fecha 
    ON itemplan_madre (subproyecto_id, fecha_recepcion DESC);

CREATE INDEX IF NOT EXISTS idx_planobra_id_madre 
    ON planobra (id_madre) 
    WHERE estado <> 'CANCELADO';

-- Consulta de consolidación paginada con agregación de obras hijas
SELECT 
    m.itemplan_madre,
    m.cui,
    COUNT(h.itemplan) AS cantidad_hijos,
    m.nombre_madre AS nombre_plan,
    m.pep,
    'OBRAS PUBLICAS' AS proyecto,
    sp.nombre_subproyecto AS subproyecto,
    m.prioridad,
    m.monto,
    m.solicitud_oc AS solicitud,
    m.orden_compra,
    e.nombre_eecc AS eecc,
    u.nombre_completo AS encargado,
    m.numero_carta,
    m.fecha_recepcion,
    m.estado,
    CASE WHEN m.ruta_carta_pdf IS NOT NULL AND m.ruta_carta_pdf <> '' THEN TRUE ELSE FALSE END AS tiene_pdf,
    m.nombre_archivo_pdf
FROM itemplan_madre m
INNER JOIN subproyecto sp ON sp.id = m.subproyecto_id
LEFT JOIN eecc e ON e.id = m.eecc_id
LEFT JOIN usuario u ON u.id = m.usuario_responsable_id
LEFT JOIN planobra h ON h.id_madre = m.id AND h.estado <> 'CANCELADO'
WHERE (:itemplanMadre IS NULL OR m.itemplan_madre = :itemplanMadre)
  AND (:jefatura IS NULL OR m.jefatura = :jefatura)
GROUP BY m.id, m.itemplan_madre, m.cui, m.nombre_madre, m.pep, sp.nombre_subproyecto,
         m.prioridad, m.monto, m.solicitud_oc, m.orden_compra, e.nombre_eecc,
         u.nombre_completo, m.numero_carta, m.fecha_recepcion, m.estado,
         m.ruta_carta_pdf, m.nombre_archivo_pdf
ORDER BY m.fecha_recepcion DESC
LIMIT :size OFFSET :offset;
```

---

## 7. Lógica de Servicio Spring Boot 3 y S3 Presigner

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class ItemplanMadreService {

    private final ItemplanMadreRepository repository;
    private final S3Presigner s3Presigner;
    private final KafkaTemplate<String, Object> kafkaTemplate;

    @Value("${aws.s3.bucket-cartas}")
    private String bucketCartas;

    @Transactional(readOnly = true)
    public PagedModel<ItemplanMadreDTO> consultarBandeja(
            String itemplanMadre, 
            String jefatura, 
            Pageable pageable) {

        log.debug("Consultando bandeja IP Madre - filtro: {}, jefatura: {}", itemplanMadre, jefatura);
        Page<ItemplanMadreDTO> pageResult = repository.buscarExpedientes(itemplanMadre, jefatura, pageable);
        return PagedModel.of(pageResult.getContent(), new PagedModel.PageMetadata(
                pageResult.getSize(), pageResult.getNumber(), pageResult.getTotalElements(), pageResult.getTotalPages()
        ));
    }

    @Transactional(readOnly = true)
    public CartaPdfDownloadResponseDTO generarUrlDescargaCarta(String itemplanMadre, String usuario) {
        ItemplanMadreEntity entity = repository.findByItemplanMadre(itemplanMadre)
                .orElseThrow(() -> new ResourceNotFoundException("ItemPlan Madre no encontrado"));

        if (!StringUtils.hasText(entity.getRutaCartaPdf())) {
            throw new BusinessException("MSG-FIJ-663", "SIN PDF PARA DESCARGAR");
        }

        GetObjectRequest getObjectRequest = GetObjectRequest.builder()
                .bucket(bucketCartas)
                .key(entity.getRutaCartaPdf())
                .responseContentDisposition("attachment; filename=\"" + entity.getNombreArchivoPdf() + "\"")
                .build();

        GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
                .signatureDuration(Duration.ofMinutes(5))
                .getObjectRequest(getObjectRequest)
                .build();

        PresignedGetObjectRequest presignedObject = s3Presigner.presignGetObject(presignRequest);

        // Registro de auditoría (RN-FIJ-002)
        kafkaTemplate.send("fija.obras-publicas.auditoria-consulta.v1", itemplanMadre, Map.of(
                "tipoOperacion", "DESCARGA_CARTA_PDF",
                "itemplanMadre", itemplanMadre,
                "usuario", usuario,
                "timestamp", Instant.now().toString()
        ));

        return new CartaPdfDownloadResponseDTO(
                itemplanMadre,
                presignedObject.url().toString(),
                300,
                entity.getNombreArchivoPdf()
        );
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Consola Angular 18+ (/banIMadre)
    participant Gateway as AWS API Gateway
    participant Backend as ms-obras-publicas-fija
    participant DB as PostgreSQL Aurora Serverless v2
    participant S3 as Amazon S3 Documental
    participant MSK as Apache Kafka (AWS MSK)

    Gestor->>UI: Accede a /banIMadre
    UI->>Gateway: GET /api/v1/obras-publicas/itemplan-madre?size=15&page=0
    Gateway->>Gateway: Valida firma JWT y scope fija:registro_itemplan_madre:read
    Gateway->>Backend: Forward request con X-Correlation-ID
    
    Backend->>DB: Query optimizada con agregación de obras hijas
    DB-->>Backend: Dataset paginado de expedientes
    Backend-->>Gateway: 200 OK (PagedModel JSON)
    Gateway-->>UI: 200 OK
    UI-->>Gestor: Renderiza grilla de 17 columnas con 15 filas

    opt Filtrado por Código Específico
        Gestor->>UI: Ingresa "M-26-10-016" y presiona "CONSULTAR"
        UI->>UI: Valida formato canónico M-AA-MM-XXX
        UI->>Gateway: GET /itemplan-madre?itemplanMadre=M-26-10-016
        Gateway->>Backend: Forward con query param
        Backend->>DB: Query con filtro de clave canónica
        DB-->>Backend: Registro único coincidente
        Backend-->>UI: 200 OK con expediente filtrado
        UI-->>Gestor: Actualiza fila en grilla
    end

    opt Descarga de Carta Oficial PDF
        Gestor->>UI: Clic en icnDescargarPdf de la fila
        UI->>Gateway: GET /itemplan-madre/{id}/carta-pdf
        Gateway->>Backend: Forward request
        Backend->>DB: Verifica existencia de ruta_carta_pdf
        
        alt Sin Carta PDF Adjunta
            DB-->>Backend: ruta_carta_pdf es NULL o vacía
            Backend-->>UI: 404 Not Found (MSG-FIJ-663: "SIN PDF PARA DESCARGAR")
            UI-->>Gestor: Muestra alerta MSG-FIJ-663 en toast flotante
        else Carta PDF Existe
            Backend->>S3: Generar Pre-signed URL (TTL = 300s)
            S3-->>Backend: URL firmada temporal
            Backend->>MSK: Publicar evento de auditoría de descarga (RN-FIJ-002)
            Backend-->>UI: 200 OK con downloadUrl
            UI-->>Gestor: Dispara descarga en navegador de Carta_M-26-10-016.pdf
        end
    end
```

---

## 9. Health Checks y Observabilidad

### 9.1 Endpoint de Monitoreo
* **URL:** `GET /actuator/health`
* **Dependencias:** `db` (Aurora PostgreSQL), `s3` (Amazon S3 Bucket Cartas), `diskSpace`.

```json
{
  "status": "UP",
  "components": {
    "db": {
      "status": "UP",
      "details": { "database": "PostgreSQL", "validationQuery": "isValid()" }
    },
    "s3": {
      "status": "UP",
      "details": { "bucket": "bucket-obras-publicas-cartas", "region": "us-east-1" }
    }
  }
}
```

### 9.2 Métricas Micrometer
* `http.server.requests`: Latencia $p95$ en `/api/v1/obras-publicas/itemplan-madre`.
* `s3.presigned_urls.generated`: Contador de URLs de descarga de cartas generadas.

---

## 10. Consideraciones CoE Aplicables

* **Gobierno API:** URIs pluralizadas, filtrado por query params, paginación alineada con Spring HATEOAS y trazabilidad W3C con `X-Correlation-ID`.
* **CoE Seguridad & SoD:** Exclusión explícita de contratas colaboradoras mediante ABAC en `@PreAuthorize`. Cero tokens de acceso público para S3 mediante generación de URLs pre-firmadas temporales.
* **CoE Observabilidad:** Traza distribuida correlacionada entre Gateway, Backend, PostgreSQL y AWS S3.

---

## 11. Quality Gates Técnicos y Matriz DoR / DoD

### 11.1 Criterios DoR (Definition of Ready)
- [x] Contrato REST OpenAPI 3.0 documentado con paginación y descarga documental.
- [x] Modelo relacional optimizado con índices compuestos en Aurora PostgreSQL.
- [x] Mecanismo de Pre-signed URLs para Amazon S3 validado con AWS SDK v2.
- [x] 7 Escenarios BDD Gherkin automatizables en QA.

### 11.2 Criterios DoD (Definition of Done)
- [ ] Pruebas unitarias en Spring Boot 3 con Mockito y Testcontainers (cobertura $\ge 85\%$).
- [ ] Pruebas de integración E2E automatizadas para los 7 escenarios BDD en verde.
- [ ] Escaneo SonarQube aprobado (0 vulnerabilidades, 0 bloqueantes).
- [ ] Verificación de descarga segura de cartas PDF mediante integración con Amazon S3.
- [ ] Aprobación en ambiente de Staging por el Gestor TDP.
