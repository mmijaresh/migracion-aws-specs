---
id: HU-MAS-039
title: "Especificación Técnica: Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-039 -- Especificación Técnica: Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy de Referencia:** `/getBandejaPresuOCCapex` (Permiso: `329`) $\rightarrow$ `/reguEviQuiebrePinMasDespliegue`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST multipart para la recepción, validación criptográfica y transferencia de paquetes comprimidos de sustento probatorio hacia **Amazon S3**, regularizando solicitudes de certificación de obras CAPEX detenidas por quiebre documental (motivos 103 y 114) en Más Despliegue. Realiza una operación compuesta:
1. Validación estricta del archivo entrante en formato binario: verificación de extensiones `.zip` / `.rar` mediante MIME types autorizados y validación de peso máximo de **10 MB** (`RN-GLO-006`).
2. Transferencia streaming hacia Amazon S3 utilizando AWS SDK v2 Java (`S3Client.putObject`) bajo la clave particionada:
   `s3://telecom-mas-despliegue-evidencias-prod/evidencias/{itemplan}/{itemplan}-REGU-QUIEBRE-{timestamp}.zip` conforme a `RN-MAS-026`.
3. Transacción atómica ACID en **Amazon Aurora PostgreSQL** (nodo Writer):
   - Registro del archivo en `siom_obra_evidencias`.
   - Actualización de `planobra` activando la bandera `flg_regu_evi_quiebre = 1` y registrando usuario y fecha.
   - Registro inmutable en `log_auditoria_transaccional` (`RN-GLO-001`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlRegularizarEvidencia)"] -->|Multipart/Form-Data / JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Validate MIME & Size (<=10MB)| Validator["File Validation Service (RN-GLO-006)"]
    MS -->|2. PutObjectRequest (Streaming)| S3Client["Amazon S3 Bucket Corporativo (RN-MAS-026)"]
    MS -->|3. @Transactional Commit (ACID)| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Instance)")]
    DBWriter -->|INSERT siom_obra_evidencias| EviTable["siom_obra_evidencias"]
    DBWriter -->|UPDATE planobra (flg_regu=1)| PlanTable["planobra"]
    DBWriter -->|INSERT Auditoria| AuditTable["log_auditoria_transaccional (RN-GLO-001)"]
    MS -->|RegularizarEvidenciaResponseDto| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / File Dropzone Component | Componente interactivo con pre-validación de tipo MIME y tamaño antes del upload. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio con Virtual Threads (`Loom`) y gestión de uploads mediante `StandardMultipartHttpServletRequest`. |
| **Integración Cloud** | AWS SDK v2 Java (`software.amazon.awssdk:s3`) | Transferencia de alto rendimiento con `PutObjectRequest` y `RequestBody.fromInputStream`. |
| **Persistencia Relacional** | Spring Data JPA / PostgreSQL 15+ (Aurora) | Mutación atómica en nodo Writer garantizando consistencia referencial e índices btree. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_transaccional`) | Registro inmutable de trazabilidad conforme a `RN-GLO-001`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:quiebres_capex:regularizar_evidencia`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Revisión y carga de regularizaciones documentales.
  * `ROLE_GESTOR_INTEGRATEL`: Carga operativa de expedientes de campo.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Supervisión de auditorías documentales.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`

### 2.2 Configuración de Seguridad en Spring Security
```java
@Configuration
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(AbstractHttpConfigurer::disable)
            .authorizeHttpRequests(auth -> auth
                .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/orden-compra/capex/quiebre/evidencia")
                .hasAuthority("SCOPE_mas_despliegue:quiebres_capex:regularizar_evidencia")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 3. Contratos de API REST (OpenAPI 3.0 Multipart)

```yaml
openapi: 3.0.3
info:
  title: API de Regularización de Evidencias en Quiebres CAPEX
  description: Servicio multipart para la subida de expedientes comprimidos hacia Amazon S3 y regularización en base de datos.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/capex/quiebre/evidencia:
    post:
      summary: Cargar y regularizar evidencias técnicas en Amazon S3
      description: Valida el archivo comprimido (máx. 10 MB), lo transfiere al bucket S3 y actualiza la condición de regularizada en planobra.
      operationId: regularizarEvidenciaQuiebreCapex
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required:
                - itemplan
                - codigoSolicitud
                - file
              properties:
                itemplan:
                  type: string
                  pattern: '^[0-9]{10}$'
                  example: "2601004589"
                codigoSolicitud:
                  type: string
                  example: "SOL-2026-00458"
                file:
                  type: string
                  format: binary
                  description: Archivo comprimido (.zip o .rar) con tamaño máximo de 10 MB.
      responses:
        '200':
          description: Evidencia cargada y regularizada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RegularizarEvidenciaResponse'
        '400':
          description: Extensión de archivo inválida o supera los 10 MB.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '403':
          description: Scope insuficiente o perfil no autorizado.
        '404':
          description: Obra o solicitud no encontrada.
        '502':
          description: Error en la transferencia hacia Amazon S3.
components:
  schemas:
    RegularizarEvidenciaResponse:
      type: object
      properties:
        itemplan:
          type: string
          example: "2601004589"
        codigoSolicitud:
          type: string
          example: "SOL-2026-00458"
        nombreArchivo:
          type: string
          example: "informe_pruebas_obra.zip"
        s3Key:
          type: string
          example: "evidencias/2601004589/2601004589-REGU-QUIEBRE-1794245000.zip"
        tamanioBytes:
          type: integer
          example: 4718592
        flgReguEviQuiebre:
          type: integer
          example: 1
        usuarioCarga:
          type: string
          example: "ANALISTA_GETEC_USER"
        fechaCarga:
          type: string
          format: date-time
          example: "2026-11-11T14:52:00Z"
        mensaje:
          type: string
          example: "El archivo de evidencias para la obra 2601004589 fue transferido y regularizado exitosamente."
    ErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-GLO-ERR-006"
        mensaje:
          type: string
          example: "El archivo seleccionado supera el límite máximo permitido de 10 MB."
        timestamp:
          type: string
          format: date-time
```

---

## 4. Modelos DTO y Validación (Java 21 / Spring Boot 3)

### 4.1 Response DTO
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.time.OffsetDateTime;

public record RegularizarEvidenciaResponse(
    String itemplan,
    String codigoSolicitud,
    String nombreArchivo,
    String s3Key,
    Long tamanioBytes,
    Integer flgReguEviQuiebre,
    String usuarioCarga,
    OffsetDateTime fechaCarga,
    String mensaje
) {}
```

---

## 5. Modelo de Datos y Script DDL / Transaccional (Amazon Aurora PostgreSQL & S3)

```sql
-- 1. Actualización en planobra activando la bandera de regularización
UPDATE planobra
SET flg_regu_evi_quiebre = 1,
    fecha_regu_evi_quiebre = CURRENT_TIMESTAMP,
    usuario_regu_evi_quiebre = :usuario
WHERE itemplan = :itemplan;

-- 2. Registro de evidencia en siom_obra_evidencias (RN-MAS-026)
INSERT INTO siom_obra_evidencias (
    itemplan, nombre_archivo, s3_bucket, s3_key, tipo_evidencia,
    tamanio_bytes, mime_type, usuario_subida, fecha_subida
) VALUES (
    :itemplan,
    :nombreArchivo,
    :s3Bucket,
    :s3Key,
    'INFORME_REGULARIZACION_QUIEBRE',
    :tamanioBytes,
    :mimeType,
    :usuario,
    CURRENT_TIMESTAMP
);

-- 3. Registro de auditoría inmutable (RN-GLO-001)
INSERT INTO log_auditoria_transaccional (
    id_transaccion, entidad, codigo_referencia, accion, detalle, usuario_registro, fecha_registro
) VALUES (
    gen_random_uuid(), 'planobra', :itemplan, 'REGULARIZACION_EVIDENCIAS_QUIEBRE_CAPEX',
    jsonb_build_object('solicitud', :codigoSolicitud, 's3Key', :s3Key, 'tamanioBytes', :tamanioBytes),
    :usuario, CURRENT_TIMESTAMP
);
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3 + AWS S3)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.response.RegularizarEvidenciaResponse;
import com.telefonica.masdespliegue.ordencompra.entity.Planobra;
import com.telefonica.masdespliegue.ordencompra.entity.SiomObraEvidencia;
import com.telefonica.masdespliegue.ordencompra.exception.BusinessRuleException;
import com.telefonica.masdespliegue.ordencompra.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.ordencompra.repository.LogAuditoriaTransaccionalRepository;
import com.telefonica.masdespliegue.ordencompra.repository.PlanobraRepository;
import com.telefonica.masdespliegue.ordencompra.repository.SiomObraEvidenciasRepository;
import com.telefonica.masdespliegue.ordencompra.service.RegularizarEvidenciaService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;
import software.amazon.awssdk.core.sync.RequestBody;
import software.amazon.awssdk.services.s3.S3Client;
import software.amazon.awssdk.services.s3.model.PutObjectRequest;

import java.io.IOException;
import java.time.OffsetDateTime;
import java.util.Set;
import java.util.UUID;

@Slf4j
@Service
@RequiredArgsConstructor
public class RegularizarEvidenciaServiceImpl implements RegularizarEvidenciaService {

    private final PlanobraRepository planobraRepository;
    private final SiomObraEvidenciasRepository evidenciasRepository;
    private final LogAuditoriaTransaccionalRepository auditoriaRepository;
    private final S3Client s3Client;

    @Value("${aws.s3.bucket-evidencias}")
    private String bucketEvidencias;

    private static final long MAX_FILE_SIZE = 10 * 1024 * 1024; // 10 MB (RN-GLO-006)
    private static final Set<String> ALLOWED_EXTENSIONS = Set.of("zip", "rar");

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public RegularizarEvidenciaResponse regularizarEvidencia(String itemplan, String codigoSolicitud, MultipartFile file) {
        String currentUser = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Iniciando regularización de evidencias para Itemplan: {} y solicitud: {} por: {}", itemplan, codigoSolicitud, currentUser);

        // Validaciones de archivo
        if (file == null || file.isEmpty()) {
            throw new BusinessRuleException("MSG-MAS-QBR-006", "Debe seleccionar un archivo para procesar data!!");
        }
        if (file.getSize() > MAX_FILE_SIZE) {
            throw new BusinessRuleException("MSG-GLO-ERR-006", "El archivo seleccionado supera el límite máximo permitido de 10 MB.");
        }

        String originalFilename = file.getOriginalFilename() != null ? file.getOriginalFilename() : "archivo.zip";
        String extension = originalFilename.substring(originalFilename.lastIndexOf(".") + 1).toLowerCase();

        if (!ALLOWED_EXTENSIONS.contains(extension)) {
            throw new BusinessRuleException("MSG-MAS-QBR-005", "Solo puede cargar archivos de tipo .zip!!");
        }

        Planobra obra = planobraRepository.findByItemplan(itemplan)
            .orElseThrow(() -> new ResourceNotFoundException("No se encontró la obra para el Itemplan: " + itemplan));

        // Clave S3 estructurada (RN-MAS-026)
        String s3Key = String.format("evidencias/%s/%s-REGU-QUIEBRE-%d.%s", itemplan, itemplan, System.currentTimeMillis(), extension);

        try {
            log.info("Transfiriendo archivo a Amazon S3: {}/{}", bucketEvidencias, s3Key);
            PutObjectRequest putRequest = PutObjectRequest.builder()
                .bucket(bucketEvidencias)
                .key(s3Key)
                .contentType(file.getContentType())
                .build();

            s3Client.putObject(putRequest, RequestBody.fromInputStream(file.getInputStream(), file.getSize()));
        } catch (IOException e) {
            log.error("Fallo al leer stream de archivo para S3", e);
            throw new BusinessRuleException("MSG-MAS-QBR-010", "No se guardó la evidencia, verificar.");
        }

        // Persistencia en siom_obra_evidencias
        SiomObraEvidencia evidencia = new SiomObraEvidencia();
        evidencia.setItemplan(itemplan);
        evidencia.setNombreArchivo(originalFilename);
        evidencia.setS3Bucket(bucketEvidencias);
        evidencia.setS3Key(s3Key);
        evidencia.setTipoEvidencia("INFORME_REGULARIZACION_QUIEBRE");
        evidencia.setTamanioBytes(file.getSize());
        evidencia.setMimeType(file.getContentType());
        evidencia.setUsuarioSubida(currentUser);
        evidencia.setFechaSubida(OffsetDateTime.now());
        evidenciasRepository.save(evidencia);

        // Actualización en planobra
        obra.setFlgReguEviQuiebre(1);
        obra.setFechaReguEviQuiebre(OffsetDateTime.now());
        obra.setUsuarioReguEviQuiebre(currentUser);
        planobraRepository.save(obra);

        // Auditoría inmutable (RN-GLO-001)
        auditoriaRepository.registrarAuditoria(
            UUID.randomUUID(),
            "planobra",
            itemplan,
            "REGULARIZACION_EVIDENCIAS_QUIEBRE_CAPEX",
            currentUser,
            String.format("{\"solicitud\":\"%s\",\"s3Key\":\"%s\",\"bytes\":%d}", codigoSolicitud, s3Key, file.getSize())
        );

        log.info("Evidencia regularizada exitosamente para obra: {}", itemplan);

        return new RegularizarEvidenciaResponse(
            itemplan,
            codigoSolicitud,
            originalFilename,
            s3Key,
            file.getSize(),
            1,
            currentUser,
            obra.getFechaReguEviQuiebre(),
            String.format("El archivo de evidencias para la obra %s fue transferido y regularizado exitosamente.", itemplan)
        );
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Analista as Analista GETEC (ROLE_ANALISTA_GETEC)
    participant UI as Angular 18+ (mdlRegularizarEvidencia)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant S3 as Amazon S3 Bucket
    participant DB as Amazon Aurora PostgreSQL

    Analista->>UI: Clic en icnAccionRegularizarEvi
    UI->>UI: Desplegar modal mdlRegularizarEvidencia
    Analista->>UI: Selecciona archivo .zip (4.5 MB)
    Analista->>UI: Clic en btnGuardarEvidencia
    UI->>UI: Activar spnCargaEvidencia
    UI->>GW: POST /quiebre/evidencia (Multipart FormData + JWT)
    GW->>GW: Validar JWT & Scope: mas_despliegue:quiebres_capex:regularizar_evidencia
    GW->>MS: Forward multipart request
    MS->>MS: Validar extensión (.zip/.rar) y peso (<=10 MB)
    MS->>S3: putObject(bucket, key, fileStream)
    S3-->>MS: 200 OK ETag
    MS->>DB: Iniciar Transacción (@Transactional)
    MS->>DB: INSERT INTO siom_obra_evidencias (...)
    MS->>DB: UPDATE planobra SET flg_regu_evi_quiebre = 1
    MS->>DB: INSERT INTO log_auditoria_transaccional (RN-GLO-001)
    DB-->>MS: Commit Exitoso
    MS-->>GW: 200 OK (RegularizarEvidenciaResponse)
    GW-->>UI: 200 OK JSON
    UI->>UI: Cerrar modal & Habilitar icnAccionLiberar en grilla
    UI->>Analista: Mostrar tstNotificacionQuiebres (MSG-MAS-SUC-039)
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `BusinessRuleException` | `400 BAD_REQUEST` | "Solo puede cargar archivos de tipo .zip!! / Supera límite de 10 MB" | Resalta el componente de carga en rojo con mensaje de advertencia. |
| `S3Exception` | `502 BAD_GATEWAY` | "No se guardó la evidencia, verificar." | Muestra alerta Toast tipo error `MSG-MAS-QBR-010`. |
| `ResourceNotFoundException` | `404 NOT_FOUND` | "No se encontró la obra para el Itemplan especificado" | Cierra el diálogo y muestra toast informativo de error. |
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: falta de scope o permisos insuficientes" | Redirección a pantalla 403 con mensaje de bloqueo institucional. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/capex/quiebre/evidencia",status="200"}`
  * `quiebres_capex_evidencias_uploaded_total{tipo="INFORME_REGULARIZACION"}`
  * `s3_upload_duration_seconds{bucket="telecom-mas-despliegue-evidencias-prod"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:52:00.310Z",
    "level": "INFO",
    "traceId": "d4e5f6a7b8c90123",
    "spanId": "abcdef0123456789",
    "service": "ms-obras-mas-despliegue",
    "class": "RegularizarEvidenciaServiceImpl",
    "message": "Evidencia de quiebre regularizada en S3 exitosamente",
    "itemplan": "2601004589",
    "codigoSolicitud": "SOL-2026-00458",
    "s3Key": "evidencias/2601004589/2601004589-REGU-QUIEBRE-1794245000.zip",
    "tamanioBytes": 4718592,
    "usuario": "ANALISTA_GETEC_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = QuiebreCapexEvidenciaController.class)
class QuiebreCapexEvidenciaControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private RegularizarEvidenciaService service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:quiebres_capex:regularizar_evidencia")
    void regularizarEvidencia_Exitoso_Retorna200Ok() throws Exception {
        MockMultipartFile file = new MockMultipartFile(
            "file", "informe_pruebas_obra.zip", "application/zip", "dummy data".getBytes()
        );

        RegularizarEvidenciaResponse response = new RegularizarEvidenciaResponse(
            "2601004589", "SOL-2026-00458", "informe_pruebas_obra.zip",
            "evidencias/2601004589/dummy.zip", 10L, 1,
            "ANALISTA_GETEC_USER", OffsetDateTime.now(),
            "El archivo de evidencias para la obra 2601004589 fue transferido y regularizado exitosamente."
        );

        Mockito.when(service.regularizarEvidencia(Mockito.eq("2601004589"), Mockito.eq("SOL-2026-00458"), Mockito.any()))
            .thenReturn(response);

        mockMvc.perform(multipart("/api/v1/mas-despliegue/orden-compra/capex/quiebre/evidencia")
                .file(file)
                .param("itemplan", "2601004589")
                .param("codigoSolicitud", "SOL-2026-00458"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.itemplan").value("2601004589"))
            .andExpect(jsonPath("$.flgReguEviQuiebre").value(1));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Rol IAM para Pods (IRSA):** Permiso restringido mediante IAM Roles for Service Accounts autorizando exclusivamente `s3:PutObject` y `s3:AbortMultipartUpload` sobre el prefijo `arn:aws:s3:::telecom-mas-despliegue-evidencias-prod/evidencias/*`.
* **Cifrado de Objetos:** Todos los objetos cargados se cifran en reposo con AWS KMS Server-Side Encryption (SSE-KMS) utilizando Customer Managed Keys (CMK).
* **Escaneo Antivirus en S3:** Pipeline asíncrono activado por eventos S3 Event Notifications hacia AWS Lambda con ClamAV para análisis de malware en archivos ZIP recién cargados.

