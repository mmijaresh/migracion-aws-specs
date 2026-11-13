---
id: HU-MAS-028
title: "Especificación Técnica: Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-028 -- Especificación Técnica: Exploración y Descarga de Evidencias Fotográficas y Técnicas de Obra en AWS S3

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Ingenieros DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico proporciona las capacidades de consulta, visualización segura y descarga de evidencias técnicas (fotografías de avance, actas de campo y protocolos de prueba) asociadas a una obra (`Itemplan`) en Más Despliegue. Los artefactos residen en buckets seguros de **Amazon S3** organizados bajo una estructura jerárquica por subproyecto e Itemplan. Para garantizar el cumplimiento de `RN-GLO-002` (Seguridad Cloud), el microservicio genera URLs presignadas temporales con un TTL de 15 minutos (900 segundos) para acceso directo, y expone un endpoint de streaming reactivo para la descarga empaquetada en formato ZIP sin persistencia temporal en disco efímero.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Modal pnlEvidenciasFotograficas)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Read-Only| AuroraReplica[("Amazon Aurora PostgreSQL 15+<br>(siom_obra_evidencias)")]
    MS -->|Generate Presigned URL / TTL 15 min| S3Presigner["AWS SDK v2 S3Presigner<br>(IAM Role ECS Task)"]
    MS -->|GetObject Stream| S3Bucket[("Amazon S3 Bucket<br>s3://telefonica-mas-despliegue-evidencias/")]
    S3Presigner -.->|Signed URL direct link| Client
    Client -.->|Direct Download via GET| S3Bucket
    MS -->|Streaming ZipOutputStream| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Vista modal responsive, visor de imágenes lightbox, miniaturas lazy-loading y descarga de ZIP. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo reactivo/bloqueante no intrusivo con soporte de Virtual Threads (`Loom`) para concurrencia de streaming. |
| **SDK Cloud** | AWS SDK for Java v2 (`software.amazon.awssdk:s3`) | Generación criptográfica de URLs presignadas SigV4 con credenciales rotadas por AWS IAM Role de ECS Task. |
| **Base de Datos** | Amazon Aurora PostgreSQL 15+ | Consultas optimizadas con índices B-Tree sobre `(itemplan, activo, codigo_estacion)`. |
| **Empaquetado Binario** | `java.util.zip.ZipOutputStream` | Streaming reactivo chunked directamente a `HttpServletResponse.getOutputStream()`, cero consumo de disco local. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_descargas`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de descargas y accesos. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:read_evidences`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra CAPEX.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`

### 2.2 Directivas de Seguridad en Backend
```java
@RestController
@RequestMapping("/api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3")
@RequiredArgsConstructor
@Validated
public class EvidenciasS3Controller {

    private final EvidenciasS3Service evidenciasS3Service;

    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read_evidences')")
    @GetMapping(produces = MediaType.APPLICATION_JSON_VALUE)
    public ResponseEntity<List<EvidenciaS3ResponseDto>> listarEvidencias(
            @AuthenticationPrincipal Jwt jwt,
            @PathVariable("itemplan") @Pattern(regexp = "^\\d{2}-\\d{8,12}$") String itemplan,
            @RequestParam(value = "estacion", required = false) String codigoEstacion,
            HttpServletRequest request) {
        String username = jwt.getClaimAsString("preferred_username");
        String clientIp = request.getRemoteAddr();
        return ResponseEntity.ok(evidenciasS3Service.obtenerEvidenciasConUrlsPresignadas(itemplan, codigoEstacion, username, clientIp));
    }

    @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read_evidences')")
    @GetMapping(value = "/zip", produces = "application/zip")
    public ResponseEntity<StreamingResponseBody> descargarEvidenciasZip(
            @AuthenticationPrincipal Jwt jwt,
            @PathVariable("itemplan") @Pattern(regexp = "^\\d{2}-\\d{8,12}$") String itemplan,
            HttpServletRequest request,
            HttpServletResponse response) {
        String username = jwt.getClaimAsString("preferred_username");
        String clientIp = request.getRemoteAddr();
        return evidenciasS3Service.generarStreamZipEvidencias(itemplan, username, clientIp, response);
    }
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Lectura)** | `db.readReplica` | Liveness / Readiness | Conexión activa a réplica Aurora PostgreSQL ($< 30\text{ ms}$). | Conmutación temporal hacia réplica secundaria o master. |
| **Conectividad AWS S3** | `aws.s3.bucket` | Readiness | `HeadBucket` exitoso sobre `s3://telefonica-mas-despliegue-evidencias/`. | Alerta crítica CloudWatch y bloqueo de descarga masiva ZIP con HTTP 503. |
| **Uso de Memoria Heap** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ durante streaming de ZIP. | Virtual Threads y buffer acotado a 64 KB por stream para evitar OOM. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Itemplan Inexistente en Base de Datos:**  
  `{ValidadorItemplan}: code--> 404:message-> "El Itemplan especificado no existe o no se encuentra registrado en Más Despliegue."`
* **Obra sin Evidencias Cargadas en S3:**  
  `{ConsultorEvidencias}: code--> 404:message-> "No se encontraron evidencias fotográficas ni técnicas cargadas para este Itemplan."`
* **Acceso Denegado por Scope Inválido:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_capex:read_evidences."`
* **Expiración de Presigned URL en S3:**  
  `{AmazonS3ClientDirect}: code--> 403:message-> "Request has expired. El enlace temporal ha caducado (TTL 15 minutos). Refresque la vista."`
* **Error de Streaming o Timeout de S3:**  
  `{ServicioStreamingZip}: code--> 500:message-> "Ocurrió un error al empaquetar las evidencias técnicas. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Exploración y Descarga de Evidencias Técnicas S3 - Más Despliegue
  version: 1.0.0
  description: Microservicio para la catalogación, generación de Presigned URLs y empaquetado en streaming ZIP de evidencias fotográficas en Amazon S3.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3:
    get:
      summary: Lista las evidencias fotográficas y técnicas con URLs presignadas de S3
      operationId: listarEvidenciasS3
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:read_evidences"]
      parameters:
        - name: itemplan
          in: path
          required: true
          description: Código único de la obra en formato fiscal
          schema:
            type: string
            pattern: '^\d{2}-\d{8,12}$'
            example: "24-00000001"
        - name: estacion
          in: query
          required: false
          description: Código de estación o nodo para filtrado opcional
          schema:
            type: string
            example: "EST-LIM-042"
      responses:
        '200':
          description: Lista de evidencias registradas con URLs presignadas válidas por 15 minutos
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/EvidenciaS3ResponseDto'
        '400':
          description: Formato inválido del código Itemplan (MSG-MAS-ADM-010)
        '403':
          description: Acceso no autorizado o credenciales insuficientes (MSG-MAS-ADM-011)
        '404':
          description: Itemplan o evidencias no encontradas (MSG-MAS-ADM-009 / MSG-MAS-ADM-012)
        '500':
          description: Error interno o falla al comunicarse con Amazon S3 (MSG-MAS-ADM-013)

  /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3/zip:
    get:
      summary: Descarga todas las evidencias técnicas de la obra empaquetadas en un archivo ZIP
      operationId: descargarEvidenciasZip
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:read_evidences"]
      parameters:
        - name: itemplan
          in: path
          required: true
          description: Código único de la obra
          schema:
            type: string
            pattern: '^\d{2}-\d{8,12}$'
            example: "24-00000001"
      responses:
        '200':
          description: Stream binario del paquete comprimido ZIP
          headers:
            Content-Disposition:
              schema:
                type: string
                example: 'attachment; filename="Evidencias_24-00000001.zip"'
            Content-Type:
              schema:
                type: string
                example: "application/zip"
          content:
            application/zip:
              schema:
                type: string
                format: binary
        '404':
          description: No existen archivos para empaquetar
        '500':
          description: Error de streaming al procesar objetos en S3

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_capex:read_evidences: Permiso para consultar y descargar evidencias técnicas en S3
  schemas:
    EvidenciaS3ResponseDto:
      type: object
      required:
        - idEvidencia
        - itemplan
        - codigoEstacion
        - nombreEstacion
        - tipoEvidencia
        - nombreArchivo
        - tamanoBytes
        - mimeType
        - presignedUrl
        - expiraEnSegundos
        - fechaCarga
      properties:
        idEvidencia:
          type: string
          format: uuid
          example: "e3b0c442-98fc-1c14-9afb-4c8996fb9242"
        itemplan:
          type: string
          example: "24-00000001"
        codigoEstacion:
          type: string
          example: "EST-LIM-042"
        nombreEstacion:
          type: string
          example: "Estación Central San Isidro"
        tipoEvidencia:
          type: string
          enum: [FOTOGRAFICA, ACTA_CAMPO, PROTOCOLO_PRUEBA]
          example: "FOTOGRAFICA"
        nombreArchivo:
          type: string
          example: "GABINETE_FRONTAL_01.jpg"
        tamanoBytes:
          type: integer
          format: int64
          example: 2457890
        mimeType:
          type: string
          example: "image/jpeg"
        hashSha256:
          type: string
          example: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
        presignedUrl:
          type: string
          format: uri
          example: "https://telefonica-mas-despliegue-evidencias.s3.us-east-1.amazonaws.com/obras/24-00000001/GABINETE_FRONTAL_01.jpg?X-Amz-Algorithm=AWS4-HMAC-SHA256..."
        expiraEnSegundos:
          type: integer
          example: 900
        fechaCarga:
          type: string
          format: date-time
          example: "2026-11-10T14:30:00Z"
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Consultas y Definición de Tablas para Evidencias de Obra en S3

-- 1. Tabla de Registro y Catalogación de Evidencias Técnicas en Amazon S3
CREATE TABLE IF NOT EXISTS siom_obra_evidencias (
    id_evidencia UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    itemplan VARCHAR(20) NOT NULL REFERENCES planobra(itemplan),
    codigo_estacion VARCHAR(20) NOT NULL,
    tipo_evidencia VARCHAR(30) NOT NULL CHECK (tipo_evidencia IN ('FOTOGRAFICA', 'ACTA_CAMPO', 'PROTOCOLO_PRUEBA')),
    nombre_archivo VARCHAR(255) NOT NULL,
    s3_bucket VARCHAR(100) NOT NULL,
    s3_key VARCHAR(500) NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    tamano_bytes BIGINT NOT NULL,
    hash_sha256 VARCHAR(64) NOT NULL,
    fecha_carga TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    usuario_carga VARCHAR(50) NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    CONSTRAINT uq_obra_archivo UNIQUE (itemplan, s3_key)
);

CREATE INDEX IF NOT EXISTS idx_evidencias_itemplan_estacion 
    ON siom_obra_evidencias (itemplan, activo, codigo_estacion);

-- 2. Consulta de metadatos de evidencias activas para una obra
SELECT 
    soe.id_evidencia,
    soe.itemplan,
    soe.codigo_estacion,
    est.nombre_estacion,
    soe.tipo_evidencia,
    soe.nombre_archivo,
    soe.s3_bucket,
    soe.s3_key,
    soe.mime_type,
    soe.tamano_bytes,
    soe.hash_sha256,
    soe.fecha_carga
FROM siom_obra_evidencias soe
LEFT JOIN estacion est ON soe.codigo_estacion = est.codigo_estacion
WHERE soe.itemplan = :itemplan
  AND soe.activo = TRUE
  AND (:codigo_estacion IS NULL OR soe.codigo_estacion = :codigo_estacion)
ORDER BY soe.codigo_estacion ASC, soe.tipo_evidencia ASC, soe.fecha_carga DESC;

-- 3. Registro inmutable de auditoría de consulta y descarga documental (RN-GLO-001)
INSERT INTO log_auditoria_descargas (
    id_log_descarga,
    itemplan,
    tipo_documento,
    metodo_descarga,
    usuario_descarga,
    ip_origen,
    fecha_descarga
) VALUES (
    gen_random_uuid(),
    :itemplan,
    'EVIDENCIAS_S3',
    :metodo_descarga, -- 'CONSULTA_URLS' | 'STREAM_ZIP'
    :usuario_ejecutor,
    :ip_origen,
    NOW()
);
```

---

## 7. Integración con AWS SDK v2 y Generación de Presigned URLs (`S3Presigner`)

### 7.1 Configuración de Beans en Spring Boot
```java
@Configuration
public class AwsS3Configuration {

    @Value("${aws.region:us-east-1}")
    private String awsRegion;

    @Bean
    public S3Presigner s3Presigner() {
        return S3Presigner.builder()
                .region(Region.of(awsRegion))
                .credentialsProvider(DefaultCredentialsProvider.create()) // IAM Role de ECS Task
                .build();
    }

    @Bean
    public S3Client s3Client() {
        return S3Client.builder()
                .region(Region.of(awsRegion))
                .credentialsProvider(DefaultCredentialsProvider.create())
                .build();
    }
}
```

### 7.2 Lógica de Presigned URL y Streaming ZIP en Servicio
```java
@Service
@RequiredArgsConstructor
@Slf4j
public class EvidenciasS3ServiceImpl implements EvidenciasS3Service {

    private final S3Presigner s3Presigner;
    private final S3Client s3Client;
    private final EvidenciaRepository evidenciaRepository;
    private final AuditoriaDescargasRepository auditoriaRepository;

    private static final Duration PRESIGNED_URL_TTL = Duration.ofMinutes(15); // RN-GLO-002

    @Override
    @Transactional(readOnly = true)
    public List<EvidenciaS3ResponseDto> obtenerEvidenciasConUrlsPresignadas(
            String itemplan, String codigoEstacion, String username, String clientIp) {
        
        List<EvidenciaEntity> entidades = evidenciaRepository.buscarActivasPorItemplan(itemplan, codigoEstacion);
        if (entidades.isEmpty()) {
            throw new EvidenciasNotFoundException("No se encontraron evidencias técnicas para el Itemplan " + itemplan);
        }

        auditoriaRepository.registrarAuditoria(itemplan, "EVIDENCIAS_S3", "CONSULTA_URLS", username, clientIp);

        return entidades.stream().map(e -> {
            GetObjectRequest getObjectRequest = GetObjectRequest.builder()
                    .bucket(e.getS3Bucket())
                    .key(e.getS3Key())
                    .build();

            GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
                    .signatureDuration(PRESIGNED_URL_TTL)
                    .getObjectRequest(getObjectRequest)
                    .build();

            PresignedGetObjectRequest presignedObject = s3Presigner.presignGetObject(presignRequest);

            return EvidenciaS3ResponseDto.builder()
                    .idEvidencia(e.getIdEvidencia())
                    .itemplan(e.getItemplan())
                    .codigoEstacion(e.getCodigoEstacion())
                    .nombreEstacion(e.getNombreEstacion())
                    .tipoEvidencia(e.getTipoEvidencia())
                    .nombreArchivo(e.getNombreArchivo())
                    .tamanoBytes(e.getTamanoBytes())
                    .mimeType(e.getMimeType())
                    .hashSha256(e.getHashSha256())
                    .presignedUrl(presignedObject.url().toString())
                    .expiraEnSegundos(PRESIGNED_URL_TTL.toSeconds())
                    .fechaCarga(e.getFechaCarga())
                    .build();
        }).collect(Collectors.toList());
    }

    @Override
    public ResponseEntity<StreamingResponseBody> generarStreamZipEvidencias(
            String itemplan, String username, String clientIp, HttpServletResponse response) {
        
        List<EvidenciaEntity> entidades = evidenciaRepository.buscarActivasPorItemplan(itemplan, null);
        if (entidades.isEmpty()) {
            throw new EvidenciasNotFoundException("No existen archivos para comprimir en el Itemplan " + itemplan);
        }

        auditoriaRepository.registrarAuditoria(itemplan, "EVIDENCIAS_S3", "STREAM_ZIP", username, clientIp);

        response.setContentType("application/zip");
        response.setHeader("Content-Disposition", "attachment; filename=\"Evidencias_" + itemplan + ".zip\"");

        StreamingResponseBody stream = outputStream -> {
            try (ZipOutputStream zos = new ZipOutputStream(new BufferedOutputStream(outputStream))) {
                byte[] buffer = new byte[65536]; // Buffer optimizado de 64 KB
                for (EvidenciaEntity e : entidades) {
                    ZipEntry zipEntry = new ZipEntry(e.getCodigoEstacion() + "/" + e.getNombreArchivo());
                    zos.putNextEntry(zipEntry);

                    try (ResponseInputStream<GetObjectResponse> s3is = s3Client.getObject(
                            GetObjectRequest.builder().bucket(e.getS3Bucket()).key(e.getS3Key()).build())) {
                        int read;
                        while ((read = s3is.read(buffer)) != -1) {
                            zos.write(buffer, 0, read);
                        }
                    }
                    zos.closeEntry();
                }
                zos.finish();
            }
        };

        return ResponseEntity.ok(stream);
    }
}
```

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor Despliegue / Admin OC (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Replica)
    participant S3Presigner as AWS SDK S3Presigner
    participant S3 as Amazon S3 Bucket

    Note over Usuario,S3: Fase 1: Solicitud de Evidencias con Presigned URLs (TTL 15 min)
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3 (JWT)
    APIGW->>MS: Validar JWT Bearer (Scope mas_despliegue:orden_compra_capex:read_evidences)
    MS->>DB: Consultar evidencias activas en siom_obra_evidencias (RN-MAS-003)
    alt Obra sin evidencias registradas
        DB-->>MS: Lista vacía
        MS-->>APIGW: 404 Not Found (MSG-MAS-ADM-012)
        APIGW-->>Usuario: 404 Alerta "No se encontraron evidencias técnicas para este Itemplan."
    else Evidencias Encontradas
        DB-->>MS: Lista de registros (s3_bucket, s3_key, mime_type, hash)
        MS->>S3Presigner: presignGetObject(bucket, key, TTL=15 min) (RN-GLO-002)
        S3Presigner-->>MS: URLs presignadas generadas
        MS->>DB: INSERT INTO log_auditoria_descargas (RN-GLO-001)
        MS-->>APIGW: 200 OK con List<EvidenciaS3ResponseDto>
        APIGW-->>Usuario: 200 OK renderizar modal pnlEvidenciasFotograficas
        Usuario->>S3: GET direct link presignedUrl (Visualización de imagen o archivo individual)
        S3-->>Usuario: 200 OK contenido binario multimedia
    end

    Note over Usuario,S3: Fase 2: Descarga Masiva ZIP en Streaming Reactivo
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/capex/obra/{itemplan}/evidencias-s3/zip (JWT)
    APIGW->>MS: Forward request con Bearer token
    MS->>DB: Consultar lista de S3 Keys y nombres
    MS->>DB: INSERT INTO log_auditoria_descargas (tipo: STREAM_ZIP) (RN-GLO-001)
    loop Para cada evidencia registrada
        MS->>S3: s3Client.getObject(bucket, key)
        S3-->>MS: ResponseInputStream (Chunk 64KB)
        MS-->>Usuario: Streaming chunked ZipEntry directo al navegador
    end
    MS-->>Usuario: Cierre de stream ZIP (Evidencias_{itemplan}.zip descargado)
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Consulta Exitosa y Renderizado de URLs Presignadas (Happy Path)** | `EvidenciasS3ServiceImpl` | `buscarActivasPorItemplan` + `s3Presigner.presignGetObject` | HTTP 200 OK, array JSON con URLs seguras activas por 15 min (`RN-GLO-002`). |
| **E2: Denegación de Acceso por Carencia de Scope OAuth2** | `JwtSecurityInterceptor` | Verificación de claim `SCOPE_mas_despliegue:orden_compra_capex:read_evidences` | Bloqueo preventivo HTTP 403 Forbidden sin consultar Aurora ni S3. |
| **E3: Obra o Itemplan sin Evidencias Técnicas Registradas** | `EvidenciasS3ServiceImpl` | Validación `entidades.isEmpty()` tras query | Retorna HTTP 404 Not Found con mensaje estructurado `MSG-MAS-ADM-012`. |
| **E4: Descarga Masiva en Streaming ZIP sin Persistencia Local** | `EvidenciasS3ServiceImpl` | `generarStreamZipEvidencias` vía `ZipOutputStream` | Descarga de archivo `Evidencias_{itemplan}.zip` con HTTP 200 y registro inmutable en auditoría (`RN-GLO-001`). |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.evidencias.consultas.count` (Tag: `resultado=[EXITO|NOT_FOUND|ERROR]`).
  * `mas_despliegue.evidencias.presigned_urls.generadas.count`.
  * `mas_despliegue.evidencias.zip.descargas.count` (Tag: `itemplan`).
  * `mas_despliegue.evidencias.zip.tamano_bytes` (DistributionSummary).
  * `mas_despliegue.evidencias.zip.duracion_streaming.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T18:35:00.150Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.EvidenciasS3ServiceImpl",
    "message": "Presigned URLs generadas para evidencias tecnicas",
    "traceId": "6c45f21089a14de8b1e4599a0e0e1234",
    "spanId": "00a124bb0ca981d2",
    "itemplan": "24-00000001",
    "totalEvidencias": 14,
    "ttlSegundos": 900,
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Formato de Itemplan no válido."` | El parámetro `itemplan` no cumple con la expresión regular `^\d{2}-\d{8,12}$`. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:read_evidences."` | El token JWT carece del permiso o rol RBAC correspondiente. |
| **404 Not Found** | `EvidenciasNotFoundException` | `"No se encontraron evidencias fotográficas ni técnicas cargadas para este Itemplan."` | No existen registros activos en `siom_obra_evidencias` para el Itemplan solicitado. |
| **500 Internal Server Error** | `S3StreamingException` / `AwsServiceException` | `"Ocurrió un error al procesar las evidencias técnicas en Amazon S3. Intente nuevamente."` | Timeout de conectividad o falla transitoria de red entre el ECS Task y el bucket S3. |
| **503 Service Unavailable** | `S3BucketUnavailableException` | `"El servicio de almacenamiento de evidencias en Amazon S3 no se encuentra disponible temporalmente."` | Caída de conectividad o mantenimiento en la infraestructura de AWS S3. |

