---
id: HU-MAS-027
title: "Especificación Técnica: Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-027 -- Especificación Técnica: Generación, Visualización y Descarga de Acta de Certificación CAPEX en PDF con Firmas Digitales

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), DevOps y Especialistas DevSecOps.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-OC-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_orden_compra_capex.md)

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente implementa el servicio de compilación y transmisión de documentos binarios PDF para el **Acta de Certificación de Orden de Compra CAPEX** en Más Despliegue. Consolida en tiempo real desde la réplica de base de datos de Amazon Aurora PostgreSQL la información técnica y económica de la obra (subproyecto, estación, contratista, partidas liquidadas y montos) e incorpora de manera inalterable los sellos y firmas digitales de los 4 niveles jerárquicos (`RN-MAS-008`). El reporte es generado en memoria mediante un motor optimizado (OpenPDF / JasperReports) y transmitido vía streaming binario con cabeceras de visualización web segura (`inline`).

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
| **Frontend** | Angular 18+ (LTS) / TypeScript 5.4 | Componente modal maximizado, visor PDF embebido mediante Blob URL segura sanitizada. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Arquetipo empresarial corporativo con soporte para Virtual Threads y streaming binario reactivo. |
| **Base de Datos** | PostgreSQL 15+ (Amazon Aurora) | Consultas optimizadas de solo lectura contra réplicas para no cargar la instancia primaria de escritura. |
| **Motor de Generación PDF** | OpenPDF 1.3.x / JasperReports 6.21.x | Generación en memoria sin archivos temporales en disco, alta velocidad de renderizado y bajo consumo de heap. |
| **Observabilidad** | OpenTelemetry + Prometheus + Micrometer | Tracing distribuido con cabeceras W3C (`traceparent`) y métricas en `/actuator/prometheus`. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:orden_compra_capex:read_documents`
* **Roles RBAC Autorizados:**
  * `ROLE_GESTOR_DESPLIEGUE`: Gestor de Proyectos de Despliegue.
  * `ROLE_ADMIN_OC`: Administrador de Órdenes de Compra.
  * `ROLE_GETEC`: Analista de Gestión Económica y Finanzas.
  * `ROLE_EECC`: Empresa Colaboradora / Contratista.
* **Claims Evaluados (ABAC en Spring Security):**
  * `custom:dominio == "mas_despliegue"`
  * `custom:tipo_presupuesto == "CAPEX"`

### 2.2 Directivas de Seguridad en Backend
```java
@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:orden_compra_capex:read_documents')")
@GetMapping(value = "/api/v1/mas-despliegue/orden-compra/capex/solicitud/{codigoSolicitud}/acta-pdf",
            produces = MediaType.APPLICATION_PDF_VALUE)
public ResponseEntity<StreamingResponseBody> obtenerActaCertificacionPdf(
        @AuthenticationPrincipal Jwt jwt,
        @PathVariable("codigoSolicitud") @Pattern(regexp = "^20\\d{2}-\\d{2}-\\d{5}$") String codigoSolicitud,
        HttpServletResponse response) {
    String username = jwt.getClaimAsString("preferred_username");
    return actaCertificacionService.generarStreamActaPdf(codigoSolicitud, username, response);
}
```

---

## 3. Monitoreo de Salud y Resiliencia (`/actuator/health`)

| Componente | Indicador Actuator | Tipo de Chequeo | Criterio de Salud (`UP`) | Acción Fallback / Alerta en `DOWN` |
|---|---|---|---|---|
| **Base de Datos (Lectura)** | `db.readReplica` | Liveness / Readiness | Conexión activa a réplica Aurora PostgreSQL ($< 40\text{ ms}$). | Enrutamiento temporal hacia réplica secundaria o master. |
| **Motor de Reportes** | `reportEngine` | Readiness | Plantilla `.jasper` precompilada cargada en memoria. | Recarga en caliente o respuesta 503 con alerta DevOps. |
| **Consumo de Memoria** | `jvm.memory.used` | Liveness | Uso de Heap $< 80\%$ en contenedores ECS/Fargate. | Auto-escalado horizontal de tareas y alertas en CloudWatch. |

---

## 4. Narrativa Técnica de Integración y Fallback

* **Solicitud Inexistente en Base de Datos:**  
  `{ConsultorSolicitud}: code--> 404:message-> "Hoja de Gestión o Solicitud no válida."`
* **Acceso No Autorizado por Carencia de Scope:**  
  `{FiltroSeguridadOAuth2}: code--> 403:message-> "No cuenta con el scope mas_despliegue:orden_compra_capex:read_documents."`
* **Error en la Compilación del Documento:**  
  `{GeneradorReportePdf}: code--> 500:message-> "Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."`

---

## 5. Contratos de Interfaz REST (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Generación de Actas de Certificación CAPEX - Más Despliegue
  version: 1.0.0
  description: Microservicio para la compilación, visualización y descarga en formato PDF del Acta de Certificación oficial.
paths:
  /api/v1/mas-despliegue/orden-compra/capex/solicitud/{codigoSolicitud}/acta-pdf:
    get:
      summary: Genera y transmite el documento PDF del Acta de Certificación
      operationId: obtenerActaCertificacionPdf
      security:
        - OAuth2Bearer: ["mas_despliegue:orden_compra_capex:read_documents"]
      parameters:
        - name: codigoSolicitud
          in: path
          required: true
          description: Código unívoco de la solicitud de certificación
          schema:
            type: string
            pattern: '^20\d{2}-\d{2}-\d{5}$'
            example: "2026-03-00089"
      responses:
        '200':
          description: Stream binario del archivo PDF oficial del Acta de Certificación
          headers:
            Content-Disposition:
              schema:
                type: string
                example: 'inline; filename="Acta_Certificacion_2026-03-00089.pdf"'
          content:
            application/pdf:
              schema:
                type: string
                format: binary
        '400':
          description: Formato inválido del código de solicitud
        '403':
          description: Acceso denegado por falta de scope o permisos RBAC
        '404':
          description: Solicitud o datos de acta no encontrados (MSG-MAS-ADM-009)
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
            mas_despliegue:orden_compra_capex:read_documents: Permiso para consultar y descargar documentos oficiales de OC CAPEX
```

---

## 6. Modelado de Datos y Consultas SQL (Amazon Aurora PostgreSQL)

```sql
-- Consulta Relacional de Solo Lectura para la Generación del Acta de Certificación en PDF

-- 1. Consulta de metadatos de la solicitud, obra y contratista
SELECT 
    soc.codigo_solicitud,
    soc.nro_certificacion,
    soc.fecha_valida AS fecha_certificacion,
    soc.monto_solicitud,
    po.itemplan,
    po.nombre_obra,
    po.costo_sap,
    po.pep2,
    sp.nombre_subproyecto,
    est.nombre_estacion,
    ec.razon_social AS contratista,
    ec.ruc AS ruc_contratista
FROM solicitud_orden_compra soc
JOIN planobra po ON soc.itemplan = po.itemplan
JOIN subproyecto sp ON po.id_subproyecto = sp.id_subproyecto
JOIN estacion est ON po.id_estacion = est.id_estacion
JOIN empresa_colaboradora ec ON po.id_empresa_colaboradora = ec.id_empresa_colaboradora
WHERE soc.codigo_solicitud = :codigo_solicitud;

-- 2. Consulta de partidas de mano de obra liquidadas
SELECT 
    pb.codigo_partida,
    pb.descripcion_partida,
    pb.unidad_medida,
    paz.precio_unitario,
    paz.cantidad_liquidada,
    (paz.precio_unitario * paz.cantidad_liquidada) AS subtotal_linea
FROM ptr_x_actividades_x_zonal paz
JOIN partidas_baremo pb ON paz.id_partida = pb.id_partida
JOIN planobra po ON paz.itemplan = po.itemplan
JOIN solicitud_orden_compra soc ON po.itemplan = soc.itemplan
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
JOIN solicitud_orden_compra soc ON po.itemplan = soc.itemplan
WHERE soc.codigo_solicitud = :codigo_solicitud
ORDER BY dof.nivel_firma ASC;

-- 4. Registro inmutable de auditoría de descarga documental (RN-GLO-001)
INSERT INTO log_auditoria_descargas (
    id_log_descarga,
    codigo_solicitud,
    tipo_documento,
    usuario_descarga,
    ip_origen,
    fecha_descarga
) VALUES (
    gen_random_uuid(),
    :codigo_solicitud,
    'ACTA_CERTIFICACION_PDF',
    :usuario_ejecutor,
    :ip_origen,
    NOW()
);
```

---

## 7. Arquitectura del Motor de Reportes y Compilación en Memoria

* **Aislamiento en Memoria:** El reporte se genera mediante un objeto `JasperPrint` o `Document` de OpenPDF directamente sobre un `ByteArrayOutputStream`, evitando escritura en disco efímero y previniendo fugas de archivos huérfanos.
* **Seguridad Criptográfica de Firmas:** Las firmas digitales de los 4 niveles se estampan junto con su código QR de verificación hash, el cual apunta al validador de documentos de Telefónica.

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

    Note over Usuario,Engine: Fase 1: Petición y Consulta de Datos
    Usuario->>APIGW: GET /api/v1/mas-despliegue/orden-compra/capex/solicitud/{id}/acta-pdf (JWT)
    APIGW->>MS: Forward request con claims validados
    MS->>DB: Consultar metadatos de obra, partidas y las 4 firmas digitales (RN-MAS-008)
    alt Solicitud Inexistente
        DB-->>MS: Fila no encontrada
        MS-->>APIGW: 404 Not Found (MSG-MAS-ADM-009)
        APIGW-->>Usuario: 404 Alerta "Hoja de Gestión o Solicitud no válida."
    else Datos Conformes
        DB-->>MS: Dataset consolidado de obra, partidas y sellos
        Note over MS,Engine: Fase 2: Compilación de Documento en Memoria
        MS->>Engine: Compilar plantilla Jasper con dataset y sellos criptográficos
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
| **E1: Generación y Visualización Exitosa (Happy Path)** | `GeneradorActaPdfService` | Invocación de compilación con streaming binario | Respuesta HTTP 200 con `Content-Type: application/pdf` y visualización fluida. |
| **E2: Denegación por Falta de Scope** | `JwtSecurityInterceptor` | Verificación de claim `SCOPE_mas_despliegue:orden_compra_capex:read_documents` | Bloqueo preventivo con HTTP 403 Forbidden sin ejecución de consultas. |
| **E3: Solicitud No Encontrada** | `ActaPdfRepository` | `SELECT ... WHERE codigo_solicitud = :codigo` | Lanza `SolicitudNotFoundException` con HTTP 404 y mensaje `MSG-MAS-ADM-009`. |
| **E4: Fallo en Motor de Reportes** | `JasperCompileEngine` | Captura de `JRException` o `IOException` | Respuesta controlada HTTP 500 con log de error y mensaje `MSG-MAS-ADM-013`. |

---

## 10. Políticas de Logging, Observabilidad y Métricas

* **Métricas Micrometer:**
  * `mas_despliegue.oc.capex.acta_pdf.generaciones.count` (Tag: `resultado=[EXITO|ERROR_COMPILACION]`).
  * `mas_despliegue.oc.capex.acta_pdf.tamano_bytes` (DistributionSummary).
  * `mas_despliegue.oc.capex.acta_pdf.duracion_compilacion.seconds` (Timer).
* **Logging Estructurado (JSON):**
  ```json
  {
    "timestamp": "2026-11-11T18:15:00.120Z",
    "level": "INFO",
    "logger": "com.telefonica.masdespliegue.service.ActaPdfService",
    "message": "Acta de Certificacion en PDF generada exitosamente",
    "traceId": "4bf92f3577b34da6a3ce929d0e0e4736",
    "spanId": "00f067aa0ba902b7",
    "codigoSolicitud": "2026-03-00089",
    "tamanoBytes": 348520,
    "paginas": 4,
    "usuario": "GESTOR_DESPLIEGUE_USER"
  }
  ```

---

## 11. Matriz de Errores Técnicos y Códigos HTTP

| Código HTTP | Error Técnico / Excepción | Mensaje Retornado al Cliente | Causa Raíz / Acción de Mitigación |
|---|---|---|---|
| **400 Bad Request** | `MethodArgumentNotValidException` | `"Formato de solicitud no válido."` | El código de solicitud no cumple con la estructura regex requerida. |
| **403 Forbidden** | `AccessDeniedException` | `"No cuenta con el scope mas_despliegue:orden_compra_capex:read_documents."` | El usuario carece de los permisos RBAC o de token OAuth2 autorizado. |
| **404 Not Found** | `SolicitudNotFoundException` | `"Hoja de Gestión o Solicitud no válida."` | El identificador de solicitud no existe en la base de datos de Más Despliegue. |
| **500 Internal Server Error** | `ReportCompilationException` | `"Ocurrió un error al generar el Acta de Certificación en PDF. Intente nuevamente."` | Error imprevisto al procesar la plantilla de reporte en memoria. |

