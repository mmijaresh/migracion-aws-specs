---
id: HU-MAS-036
title: "Especificación Técnica: Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-036 -- Especificación Técnica: Inspección y Descarga de Evidencias Fotográficas y Técnicas de Obra OPEX en AWS S3

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md) (Capacidad 8: Inspección de Evidencias AWS S3)  
> **Ruta Legacy de Referencia:** `/mCreacionOCItemplan` (Permiso: `283`) $\rightarrow$ `/tablaEvidenciaAws`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa los servicios REST para la consulta de metadatos y descarga segura de evidencias fotográficas y técnicas archivadas en **Amazon S3** para obras bajo órdenes de compra OPEX en Más Despliegue. Expone dos operaciones principales:
1. `GET /api/v1/mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3`: Consulta en **Amazon Aurora PostgreSQL** (`siom_obra_evidencias`) los metadatos de los archivos asociados al Itemplan y genera dinámicamente mediante el cliente de AWS SDK v2 (`S3Presigner`) URLs presignadas con vigencia temporal estricta de 15 minutos (`RN-GLO-002`).
2. `GET /api/v1/mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3/zip`: Descarga en streaming continuo (`StreamingResponseBody`) un archivo comprimido ZIP con todos los documentos y fotografías de sustento de la obra, evitando sobrecargar la memoria heap de los pods en Kubernetes.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlEvidenciasAwsOpex)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Ingress Controller"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|1. Query Metadatos| DBReader[("Amazon Aurora PostgreSQL 15+<br>(Reader Replica)")]
    DBReader -->|SELECT * FROM siom_obra_evidencias| MS
    MS -->|2. Generate Presigned URLs (15m)| S3Presigner["AWS SDK v2 S3Presigner"]
    MS -->|3. Streaming ZIP (opcional)| S3Client["Amazon S3 Bucket Corporativo"]
    MS -->|4. INSERT Auditoría| AuditTable["log_auditoria_transaccional (RN-GLO-001)"]
    MS -->|EvidenciasS3ResponseDto / Streaming ZIP| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / Angular Material 18 | Diálogo modal interactivo (`MatDialog`), tabla de metadatos paginada y gestión de descargas con blobs/URLs presignadas. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Integración con AWS SDK v2 (`software.amazon.awssdk:s3`) y Virtual Threads para I/O concurrente no bloqueante. |
| **Generación de Enlaces** | AWS SDK v2 `S3Presigner` | Emisión de URLs presignadas `GetObjectPresignRequest` con expiración parametrizable (900 segundos). |
| **Streaming ZIP** | Spring Web `StreamingResponseBody` / `ZipOutputStream` | Generación reactiva de archivos comprimidos en memoria intermedia con consumo de memoria constante O(1). |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Consulta de metadatos de evidencias en nodo Reader e inserción de auditoría en nodo Writer. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:read_evidences`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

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
                .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/orden-compra/opex/obra/*/evidencias-s3/**")
                .hasAuthority("SCOPE_mas_despliegue:orden_compra_opex:read_evidences")
                .anyRequest().authenticated()
            )
            .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()));
        return http.build();
    }
}
```

---

## 3. Contratos de API REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Evidencias AWS S3 - Más Despliegue OPEX
  description: Servicios para la inspección y descarga de evidencias fotográficas y técnicas archivadas en Amazon S3.
  version: 1.0.0
servers:
  - url: https://api.despliegue.telefonica.com.pe/api/v1
    description: Amazon API Gateway / Kubernetes Ingress
paths:
  /mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3:
    get:
      summary: Listar evidencias con URLs presignadas
      description: Retorna los metadatos de las evidencias asociadas al Itemplan con URLs presignadas de 15 minutos para descarga segura.
      operationId: listarEvidenciasOpexS3
      parameters:
        - name: itemplan
          in: path
          required: true
          description: Código unívoco de la obra (10 dígitos).
          schema:
            type: string
            pattern: '^[0-9]{10}$'
            example: "2601004589"
      responses:
        '200':
          description: Lista de evidencias obtenida exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ListaEvidenciasResponse'
        '403':
          description: Scope insuficiente o perfil no autorizado.
        '404':
          description: Obra no encontrada.

  /mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3/zip:
    get:
      summary: Descargar lote de evidencias consolidado en archivo ZIP
      description: Compila y transmite en streaming continuo todos los archivos de evidencias de la obra comprimidos en formato ZIP.
      operationId: descargarLoteEvidenciasZip
      parameters:
        - name: itemplan
          in: path
          required: true
          schema:
            type: string
            example: "2601004589"
      responses:
        '200':
          description: Archivo comprimido ZIP generado en streaming.
          content:
            application/zip:
              schema:
                type: string
                format: binary
        '404':
          description: Obra sin evidencias o no encontrada.
components:
  schemas:
    ListaEvidenciasResponse:
      type: object
      properties:
        itemplan:
          type: string
          example: "2601004589"
        totalEvidencias:
          type: integer
          example: 3
        evidencias:
          type: array
          items:
            $ref: '#/components/schemas/EvidenciaItemResponse'
    EvidenciaItemResponse:
      type: object
      properties:
        idEvidencia:
          type: integer
          example: 104
        nombreArchivo:
          type: string
          example: "ACTA_CONFORMIDAD_TR01.PDF"
        tipoEvidencia:
          type: string
          example: "PROTOCOLO"
        tamanioBytes:
          type: integer
          example: 1845200
        tamanioFormateado:
          type: string
          example: "1.8 MB"
        fechaSubida:
          type: string
          format: date-time
          example: "2026-11-10T16:20:00Z"
        urlPresignada:
          type: string
          example: "https://bucket-despliegue.s3.amazonaws.com/evidencias/2601004589/ACTA_CONFORMIDAD_TR01.PDF?X-Amz-Algorithm=..."
        expiracionSegundos:
          type: integer
          example: 900
```

---

## 4. Modelos DTO y Validación (Java 21 / Spring Boot 3)

### 4.1 Response DTO Principal
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.util.List;

public record ListaEvidenciasResponse(
    String itemplan,
    int totalEvidencias,
    List<EvidenciaItemResponse> evidencias
) {}
```

### 4.2 Response DTO Detalle
```java
package com.telefonica.masdespliegue.ordencompra.dto.response;

import java.time.OffsetDateTime;

public record EvidenciaItemResponse(
    Long idEvidencia,
    String nombreArchivo,
    String tipoEvidencia,
    Long tamanioBytes,
    String tamanioFormateado,
    OffsetDateTime fechaSubida,
    String urlPresignada,
    int expiracionSegundos
) {}
```

---

## 5. Modelo de Datos y Script DDL / Transaccional (Amazon Aurora PostgreSQL & Amazon S3)

### 5.1 Estructuras de Datos
```sql
-- Tabla de indexación de evidencias de obra archivadas en Amazon S3
CREATE TABLE IF NOT EXISTS siom_obra_evidencias (
    id_evidencia BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES planobra(itemplan),
    nombre_archivo VARCHAR(255) NOT NULL,
    s3_bucket VARCHAR(100) NOT NULL,
    s3_key VARCHAR(500) NOT NULL,
    tipo_evidencia VARCHAR(50) NOT NULL, -- FOTOGRAFIA, PROTOCOLO, INFORME
    tamanio_bytes BIGINT NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    usuario_subida VARCHAR(50) NOT NULL,
    fecha_subida TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_evidencias_itemplan_fecha 
ON siom_obra_evidencias (itemplan, fecha_subida DESC);

-- Estructura de prefijos en Amazon S3:
-- s3://telecom-mas-despliegue-evidencias-prod/evidencias/{itemplan}/{nombre_archivo}
```

---

## 6. Lógica de Servicio e Implementación Transaccional (Spring Boot 3 + S3Presigner)

```java
package com.telefonica.masdespliegue.ordencompra.service.impl;

import com.telefonica.masdespliegue.ordencompra.dto.response.EvidenciaItemResponse;
import com.telefonica.masdespliegue.ordencompra.dto.response.ListaEvidenciasResponse;
import com.telefonica.masdespliegue.ordencompra.entity.SiomObraEvidencia;
import com.telefonica.masdespliegue.ordencompra.exception.ResourceNotFoundException;
import com.telefonica.masdespliegue.ordencompra.repository.LogAuditoriaTransaccionalRepository;
import com.telefonica.masdespliegue.ordencompra.repository.SiomObraEvidenciasRepository;
import com.telefonica.masdespliegue.ordencompra.service.EvidenciasS3Service;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import software.amazon.awssdk.services.s3.model.GetObjectRequest;
import software.amazon.awssdk.services.s3.presigner.S3Presigner;
import software.amazon.awssdk.services.s3.presigner.model.GetObjectPresignRequest;

import java.text.DecimalFormat;
import java.time.Duration;
import java.util.List;
import java.util.UUID;

@Slf4j
@Service
@RequiredArgsConstructor
public class EvidenciasS3ServiceImpl implements EvidenciasS3Service {

    private final SiomObraEvidenciasRepository evidenciasRepository;
    private final LogAuditoriaTransaccionalRepository auditoriaRepository;
    private final S3Presigner s3Presigner;

    @Value("${aws.s3.bucket-evidencias}")
    private String defaultBucket;

    private static final int PRESIGNED_TTL_SECONDS = 900; // 15 minutos (RN-GLO-002)

    @Override
    @Transactional(readOnly = true)
    public ListaEvidenciasResponse listarEvidenciasConUrls(String itemplan) {
        String currentUser = SecurityContextHolder.getContext().getAuthentication().getName();
        log.info("Consultando evidencias en S3 para Itemplan: {} por usuario: {}", itemplan, currentUser);

        List<SiomObraEvidencia> entidades = evidenciasRepository.findAllByItemplanOrderByFechaSubidaDesc(itemplan);

        List<EvidenciaItemResponse> items = entidades.stream().map(e -> {
            String urlPresignada = generarUrlPresignada(e.getS3Bucket(), e.getS3Key());
            return new EvidenciaItemResponse(
                e.getIdEvidencia(),
                e.getNombreArchivo(),
                e.getTipoEvidencia(),
                e.getTamanioBytes(),
                formatearTamanio(e.getTamanioBytes()),
                e.getFechaSubida(),
                urlPresignada,
                PRESIGNED_TTL_SECONDS
            );
        }).toList();

        // Registro de auditoría inmutable de consulta (RN-GLO-001)
        auditoriaRepository.registrarAuditoria(
            UUID.randomUUID(),
            "siom_obra_evidencias",
            itemplan,
            "CONSULTA_EVIDENCIAS_S3_OPEX",
            currentUser,
            String.format("{\"totalEvidencias\":%d,\"itemplan\":\"%s\"}", items.size(), itemplan)
        );

        return new ListaEvidenciasResponse(itemplan, items.size(), items);
    }

    private String generarUrlPresignada(String bucket, String key) {
        GetObjectRequest getObjectRequest = GetObjectRequest.builder()
            .bucket(bucket != null ? bucket : defaultBucket)
            .key(key)
            .build();

        GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
            .signatureDuration(Duration.ofSeconds(PRESIGNED_TTL_SECONDS))
            .getObjectRequest(getObjectRequest)
            .build();

        return s3Presigner.presignGetObject(presignRequest).url().toString();
    }

    private String formatearTamanio(Long bytes) {
        if (bytes == null || bytes <= 0) return "0 B";
        final String[] unidades = new String[] { "B", "KB", "MB", "GB" };
        int digitGroups = (int) (Math.log10(bytes) / Math.log10(1024));
        return new DecimalFormat("#,##0.#").format(bytes / Math.pow(1024, digitGroups)) + " " + unidades[digitGroups];
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Auditor Técnico (ROLE_ADMIN_OC)
    participant UI as Angular 18+ (mdlEvidenciasAwsOpex)
    participant GW as AWS API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Reader)
    participant S3P as AWS SDK S3Presigner
    participant S3 as Amazon S3 Bucket

    Auditor->>UI: Clic en icnVerEvidenciasAws
    UI->>UI: Desplegar modal & activar spnCargandoEvidencias
    UI->>GW: GET /obra/{itemplan}/evidencias-s3 (JWT Bearer)
    GW->>GW: Validar JWT & Scope: mas_despliegue:orden_compra_opex:read_evidences
    GW->>MS: Forward request con claims validados
    MS->>DB: SELECT * FROM siom_obra_evidencias WHERE itemplan = ?
    DB-->>MS: Retorna registros (nombres, s3_keys, tamaños)
    loop Por cada archivo
        MS->>S3P: presignGetObject(bucket, s3_key, TTL=900s)
        S3P-->>MS: URL Presignada HTTPS
    end
    MS->>DB: INSERT INTO log_auditoria_transaccional (RN-GLO-001)
    MS-->>GW: 200 OK (ListaEvidenciasResponse)
    GW-->>UI: 200 OK JSON con URLs presignadas
    UI->>UI: Renderizar tblEvidenciasAwsOpex
    alt Descarga de Archivo Individual
        Auditor->>UI: Clic en btnDescargarEvidenciaIndividual
        UI->>S3: GET /evidencias/... (URL Presignada directa)
        S3-->>Auditor: Descarga binaria directa sin pasar por el microservicio
    else Descarga Masiva ZIP
        Auditor->>UI: Clic en btnDescargarTodasZip
        UI->>GW: GET /obra/{itemplan}/evidencias-s3/zip
        GW->>MS: Enrutar petición de compresión
        MS->>S3: Streaming getObject de archivos
        MS-->>UI: StreamingResponseBody (application/zip)
        UI-->>Auditor: Descarga del archivo Evidencias_OPEX_{itemplan}.zip
    end
```

---

## 8. Manejo de Errores y Excepciones Técnicas

| Excepción de Backend | Código HTTP | Mensaje Retornado | Manejo en Frontend |
|---|---|---|---|
| `ResourceNotFoundException` | `404 NOT_FOUND` | "No se encontraron evidencias para la obra seleccionada" | Presenta estado vacío en modal con mensaje `MSG-MAS-ADM-014`. |
| `S3Exception` | `502 BAD_GATEWAY` | "No fue posible acceder al archivo en el repositorio de evidencias" | Muestra alerta Toast `MSG-MAS-ADM-015`. |
| `AccessDeniedException` | `403 FORBIDDEN` | "Acceso denegado: falta de scope o permisos insuficientes" | Bloqueo de apertura del modal y redirección a pantalla de error. |

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus / Micrometer:**
  * `http_server_requests_seconds_count{uri="/api/v1/mas-despliegue/orden-compra/opex/obra/{itemplan}/evidencias-s3",status="200"}`
  * `evidencias_presigned_urls_generated_total{tipo="OPEX"}`
* **Logs Estructurados JSON (CoE Observabilidad):**
  ```json
  {
    "timestamp": "2026-11-11T14:42:00.105Z",
    "level": "INFO",
    "traceId": "a1b2c3d4e5f60718",
    "spanId": "1234567890abcdef",
    "service": "ms-obras-mas-despliegue",
    "class": "EvidenciasS3ServiceImpl",
    "message": "Evidencias S3 consultadas exitosamente",
    "itemplan": "2601004589",
    "totalEvidencias": 3,
    "usuario": "ADMIN_OC_USER"
  }
  ```

---

## 10. Pruebas Unitarias y de Integración (JUnit 5 / MockMvc)

```java
@WebMvcTest(controllers = EvidenciasS3Controller.class)
class EvidenciasS3ControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private EvidenciasS3Service service;

    @Test
    @WithMockUser(authorities = "SCOPE_mas_despliegue:orden_compra_opex:read_evidences")
    void listarEvidencias_Exitoso_Retorna200Ok() throws Exception {
        ListaEvidenciasResponse response = new ListaEvidenciasResponse(
            "2601004589", 1,
            List.of(new EvidenciaItemResponse(
                101L, "FOTO_CAMPO_01.JPG", "FOTOGRAFIA", 1024000L, "1 MB",
                OffsetDateTime.now(), "https://s3.amazonaws.com/presigned-url", 900
            ))
        );

        Mockito.when(service.listarEvidenciasConUrls("2601004589")).thenReturn(response);

        mockMvc.perform(get("/api/v1/mas-despliegue/orden-compra/opex/obra/2601004589/evidencias-s3"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.itemplan").value("2601004589"))
            .andExpect(jsonPath("$.totalEvidencias").value(1))
            .andExpect(jsonPath("$.evidencias[0].nombreArchivo").value("FOTO_CAMPO_01.JPG"));
    }
}
```

---

## 11. Estrategia DevSecOps y Despliegue en AWS EKS

* **Rol IAM para Pods (IRSA):** Permiso restringido mediante AWS IAM Roles for Service Accounts autorizando exclusivamente la acción `s3:GetObject` sobre el bucket institucional `arn:aws:s3:::telecom-mas-despliegue-evidencias-prod/evidencias/*`.
* **Cifrado en Reposo y en Tránsito:** Encriptación en reposo con AWS KMS Customer Managed Keys (CMK) y TLS 1.3 en todas las transmisiones de datos.
* **Políticas de Red:** NetworkPolicies en Kubernetes limitando la conectividad de egress únicamente hacia el endpoint de Amazon S3 en la VPC (S3 VPC Endpoint Gateway).

