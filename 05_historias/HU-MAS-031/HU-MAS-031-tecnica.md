---
id: HU-MAS-031
title: "Especificación Técnica: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-031 -- Especificación Técnica: Generación, Consulta y Descarga de Acta de Certificación OPEX en PDF con Firmas Digitales

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros de Calidad.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-OPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_opex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa el servicio de compilación en memoria y transmisión reactiva de documentos binarios en formato PDF para el **Acta de Certificación de Orden de Compra OPEX** en Más Despliegue. Consolida desde la réplica de base de datos de Amazon Aurora PostgreSQL la información de cabecera de la obra, la combinatoria contable (`RN-MAS-024`), el desglose de partidas de mano de obra de transporte liquidadas y el estampado criptográfico de las firmas digitales de los 4 niveles jerárquicos requeridos por `RN-MAS-008`. El archivo se genera sin persistencia en disco efímero a través de OpenPDF / JasperReports y se transmite al cliente HTTP mediante `StreamingResponseBody` con cabeceras de visualización segura (`inline`).

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(Blob URL / MatDialog)"] -->|HTTPS / TLS 1.3 / OAuth2 JWT| APIGW["Amazon API Gateway / Traefik Ingress"]
    APIGW -->|Reverse Proxy / Auth Validate| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    MS -->|JDBC Pool Read-Only / @Transactional readOnly=true| AuroraReplica[("Amazon Aurora PostgreSQL 15+<br>(Read Replica Cluster)")]
    MS -->|In-Memory Compile / Byte Stream| ReportEngine["JasperReports / OpenPDF Engine<br>(Precompiled Templates)"]
    ReportEngine -->|Streaming application/pdf| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Diálogo modal maximizado (`MatDialog`), visor PDF seguro mediante Blob URL sanitizada. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial con Virtual Threads para compilación y streaming concurrente de binarios. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Consultas optimizadas de solo lectura contra réplicas con índices compuestos sobre claves foráneas. |
| **Motor de Generación PDF** | OpenPDF 1.3.x / JasperReports 6.21.x | Compilación en memoria sin archivos temporales en disco, previniendo fuga de descriptores y sobrecarga de I/O. |
| **Auditoría & Trazabilidad** | Amazon Aurora PostgreSQL (`log_auditoria_descargas`) | Cumplimiento estricto de `RN-GLO-001` para trazabilidad inmutable de descargas documentales. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_opex:read_documents`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Despliegue Móvil.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra y Certificación.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_EECC`: Empresa Colaboradora / Contratista adjudicada.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "OPEX"`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_opex:read_documents')")
@GetMapping(value = "/api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/acta-pdf",
            produces = MediaType.APPLICATION_PDF_VALUE)
public ResponseEntity<StreamingResponseBody> obtenerActaCertificacionOpexPdf(
        @AuthenticationPrincipal Jwt jwt,
        @PathVariable("codigoSolicitud") @Pattern(regexp = "^20\\d{2}-\\d{2}-\\d{5}$") String codigoSolicitud,
        HttpServletRequest request,
        HttpServletResponse response) {
    String username = jwt.getClaimAsString("preferred_username");
    String clientIp = request.getRemoteAddr();
    return actaCertificacionOpexService.generarStreamActaPdf(codigoSolicitud, username, clientIp, response);
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Lectura)** | `db.readReplica` | Liveness / Readiness | Conexión activa a réplica Aurora PostgreSQL ($< 30\text{ ms}$). | Enrutamiento temporal hacia réplica secundaria o master. |
| **Motor de Reportes** | `reportEngine` | Readiness | Plantilla `.jasper` precompilada cargada en caché de memoria. | Recarga en caliente o respuesta HTTP 503 con alerta DevOps. |
| **Consumo de Memoria Heap** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ durante streaming con Virtual Threads. | Auto-escalado horizontal de tareas y alertas en CloudWatch. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "Hoja de Gestión o Solicitud no válida."`
* **Acceso Denegado por Carencia de Scope:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_opex:read_documents."`
* **Error en la Compilación del Documento:**  
  `{GeneradorReportePdf}: code--> 500:message-> "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Generación de Actas de Certificación OPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la compilación, visualización y descarga en formato PDF del Acta de Certificación OPEX oficial.
paths:
  /api/v1/mas-despliegue/orden-compra/opex/solicitud/{codigoSolicitud}/acta-pdf:
    get:
      summary: Genera y transmite el stream binario del Acta de Certificación OPEX en PDF
      operationId: obtenerActaCertificacionOpexPdf
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_opex:read_documents"]
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código correlativo unívoco de la solicitud de certificación
          schema:
            type: string
            pattern: '^20\d{2}-\d{2}-\d{5}$'
            example: "2026-03-00045"
      responses:
        '200':
          description: Stream binario del archivo PDF oficial del Acta de Certificación OPEX
          headers:
            Content-Disposition:
              schema:
                type: string
                example: 'inline; filename="Acta_Certificacion_OPEX_2026-03-00045.pdf"'
            Content-Type:
              schema:
                type: string
                example: "application/pdf"
          content:
            application/pdf:
              schema:
                type: string
                format: binary
        '400':
          description: Formato inválido del código de solicitud
        '403':
          description: Acceso no autorizado por falta de scope o permisos RBAC
        '404':
          description: Solicitud o datos de acta no encontrados (MSG-MAS-OPE-002)
        '500':
          description: Error en el motor de compilación de reportes (MSG-MAS-ADM-013)

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: https://auth.telefonica.com/oauth2/authorize
          scopes:
            mas_despliegue:orden_compra_opex:read_documents: Permiso para consultar y descargar actas y documentos oficiales OPEX
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Consultas Relacionales de Solo Lectura para la Generación del Acta de Certificación OPEX

-- 1. Consulta consolidada de metadatos de obra, combinatoria contable y solicitud
SELECT 
    soc.codigo_solicitud,
    soc.codigo_certificacion,
    soc.fecha_validacion AS fecha_certificacion,
    soc.monto_solicitud,
    po.itemplan,
    po.nombre_obra,
    sp.nombre_subproyecto,
    zo.nombre_zonal,
    ec.razon_social AS contratista,
    ec.ruc AS ruc_contratista,
    po.contrato_padre,
    clo.nombre_linea_opex AS linea_opex,
    soc.ceco,
    soc.cuenta_contable,
    soc.area_funcional
FROM itemplan_solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
JOIN zonal zo ON po.id_zonal = zo.id_zonal
JOIN empresa_colaboradora ec ON po.id_empresa_colaboradora = ec.id_empresa_colaboradora
LEFT JOIN config_linea_opex clo ON soc.id_linea_opex = clo.id_linea_opex
WHERE soc.codigo_solicitud = :codigo_solicitud
  AND soc.tipo_presupuesto = 'OPEX';

-- 2. Consulta de partidas de mano de obra de transporte liquidadas
SELECT 
    pb.codigo_partida,
    pb.descripcion_partida,
    pb.baremo,
    ptd.precio AS precio_unitario,
    ptd.cantidad_final AS cantidad_liquidada,
    (ptd.precio * ptd.cantidad_final) AS subtotal_linea
FROM ptr_transporte_detalle ptd
JOIN partidas_baremo pb ON ptd.id_partida = pb.id_partida
JOIN planobra po ON ptd.itemplan = po.itemplan
JOIN itemplan_solicitud_orden_compra soc ON po.itemplan = soc.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
ORDER BY pb.codigo_partida ASC;

-- 3. Consulta de las 4 firmas digitales suscritas (RN-MAS-008)
SELECT 
    dof.nivel_firma, -- 1: Supervisor EECC, 2: Jefe EECC, 3: Gestor TDP, 4: Jefatura TDP
    dof.nombre_firmante,
    dof.cargo_firmante,
    dof.documento_identidad,
    dof.fecha_firma,
    dof.sello_digital_hash,
    dof.id_estado_firma
FROM detalle_obra_firmas dof
JOIN planobra po ON dof.itemplan = po.itemplan
JOIN itemplan_solicitud_orden_compra soc ON po.itemplan = soc.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
ORDER BY dof.nivel_firma ASC;

-- 4. Registro inmutable de auditoría de descarga documental (RN-GLO-001)
INSERT INTO log_auditoria_descargas (
    id_log_descarga,
    codigo_solicitud,
    tipo_documento,
    metodo_descarga,
    usuario_descarga,
    ip_origen,
    fecha_descarga
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    'ACTA_CERTIFICACION_OPEX_PDF',
    'STREAM_INLINE',
    :usuario_ejecutor,
    :ip_origen,
    NOW()
);
```

---

## 7. Arquitectura del Motor de Reportes y Compilación en Memoria

* **Aislamiento en Memoria:** El reporte se compila mediante un objeto `JasperPrint` o `Document` de OpenPDF directamente sobre un `ByteArrayOutputStream`, transmitiéndose por trozos (chunks) a la respuesta HTTP sin escribir archivos en disco efímero.
* **Seguridad Criptográfica y Validación QR:** Las firmas digitales de los 4 niveles se estampan junto con su código QR de verificación hash, el cual enlaza con la URL corporativa de validación documental de Telefónica.

---

## 8. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Gestor / Admin OC / Contratista (Frontend)
    participant APIGW as Amazon API Gateway
    participant MS as ms-obras-mas-despliegue
    participant DB as Aurora PostgreSQL (Replica)
    participant Engine as Report Engine (OpenPDF/Jasper)

    Note over Usuario,Engine: Fase 1: Petición y Consulta de Datos OPEX
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/opex/solicitud/{id}/acta-pdf (JWT)
    APIGW->>MS: Forward request con claims validados (Scope read_documents)
    MS->>DB: Consultar datos de obra, partidas de transporte y firmas digitales (RN-MAS-008)
    alt Solicitud Inexistente
        DB-->>MS: Fila no encontrada
        MS-->>APIGW: 404 Not Found (MSG-MAS-OPE-002)
        APIGW-->>Usuario: 404 Alerta "Hoja de Gestión o Solicitud no válida."
    else Datos Conformes
        DB-->>MS: Dataset consolidado de obra, partidas y firmas
        Note over MS,Engine: Fase 2: Compilación de Documento en Memoria
        MS->>Engine: Compilar plantilla de Acta OPEX con dataset y sellos criptográficos
        Engine-->>MS: Stream binario (application/pdf)
        MS->>DB: INSERT INTO log_auditoria_descargas (RN-GLO-001)
        MS-->>APIGW: 200 OK (Content-Type: application/pdf, Content-Disposition: inline)
        APIGW-->>Usuario: 200 OK (Renderizar en modal pnlVisorPdf o descargar a disco)
    end
```

---

## 9. Matriz de Trazabilidad Técnica vs Criterios BDD

| Criterio de Aceptación / Escenario BDD | Componente Backend / Servicio | Consulta / Operación Técnica | Validación / Resultado Esperado |
|---|---|---|---|
| **E1: Generación y Visualización Exitosa (Happy Path)** | `GeneradorActaOpexPdfService` | Invocación de compilación con streaming binario | Respuesta HTTP 200 con `Content-Type: application/pdf` y renderizado fluido en visor. |
| **E2: Denegación por Falta de Scope** | `JwtSecurityInterceptor` | Verificación de claim `SCOPE_mas_despliegue:orden_compra_opex:read_documents` | Bloqueo preventivo HTTP 403 Forbidden sin ejecución de consultas SQL. |
| **E3: Solicitud No Encontrada** | `ActaOpexPdfRepository` | `SELECT ... WHERE codigo_solicitud = :codigo` | Lanza `SolicitudNotFoundException` con HTTP 404 y mensaje `MSG-MAS-OPE-002`. |
| **E4: Fallo en Motor de Reportes** | `JasperCompileEngine` | Captura de `JRException` o `IOException` | Respuesta controlada HTTP 500 con log de error y mensaje `MSG-MAS-ADM-013`. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.opex.acta_pdf.generaciones.count` (Tag: `resultado=[EXITO|ERROR_COMPILACION]`).
  * `mas_despliegue.oc.opex.acta_pdf.tamano_bytes` (DistributionSummary).
  * `mas_despliegue.oc.opex.acta_pdf.duracion_compilacion.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T19:05:00.120Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.ActaOpexPdfService",
    "message": "Acta de Certificacion OPEX en PDF generada exitosamente",
    "traceId": "9f34b54018a14de8b1e4599a0e0e7890",
    "spanId": "00d789aa0ca981d2",
    "codigoSolicitud": "2026-03-00045",
    "tamanoBytes": 312450,
    "paginas": 3,
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Formato de solicitud no válido."` | El parámetro `codigoSolicitud` no cumple con la expresión regular requerida. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_opex:read_documents."` | El usuario carece del permiso o token OAuth2 con el scope necesario. |
| **404 Not Found** | `SolicitudNotFoundException` | `"Hoja de Gestión o Solicitud no válida."` | El código de solicitud no existe en la base de datos de Más Despliegue (`MSG-MAS-OPE-002`). |
| **500 Internal Server Error** | `ReportCompilationException` | `"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."` | Error imprevisto al procesar la plantilla de reporte en memoria (`MSG-MAS-ADM-013`). |

