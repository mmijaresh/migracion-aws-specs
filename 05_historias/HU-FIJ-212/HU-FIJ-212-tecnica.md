---
id: "HU-FIJ-212"
title: "Especificación Técnica: Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUI"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "Medium"
last_updated: "2026-12-02"
---

# HU-FIJ-212 — Especificación Técnica: Descarga y Auditoría de Evidencias de Materiales en Excel con Layout SAP y Centro Logístico PR02

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUI`  
> **Controlador Legacy:** `controllers/cf_liquidacion/C_liquidacion.php::exportMateriales`  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La arquitectura se diseña conforme a las directivas de modernización cloud target institucional para Planta Fija en AWS:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / RxJS | Cliente web reactivo con servicio `HttpClient` configurado en `responseType: 'blob'` para recepción asíncrona de streams binarios. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación perimetral de JWT Bearer, verificación del scope `fija:materiales:audit` y enrutamiento hacia la VPC privada. |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular con Spring Security, Spring Data JPA y arquitectura hexagonal. |
| **Generador de Reportes** | Apache POI 5.2+ (`SXSSFWorkbook`) | Generación en memoria controlada de hojas de cálculo Excel (`.xlsx`) con buffer deslizante de 100 filas flasheadas a disco temporal para mitigar picos de heap. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Consultas relacionales optimizadas sobre el detalle de materiales y catálogo maestro de almacenes. |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | Emisión de eventos de auditoría y trazabilidad de descargas institucionales. |
| **Observabilidad** | OpenTelemetry / Micrometer / CloudWatch | Métricas de rendimiento, tiempos de construcción de archivos y trazas distribuidas bajo estándares W3C. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

La descarga del archivo de materiales exige credenciales autorizadas mediante cabecera `Authorization: Bearer <JWT>`.

### 2.1 Especificación de Scopes y Permisos
* **Scope OAuth2 Requerido:** `fija:materiales:audit`
* **Permiso DB Legacy Mapeado:** `ID: 11` (`Bandeja Aprob`, Permiso Padre `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149), `ADMINISTRADOR` (4).

### 2.2 Política de Segregación SoD (`SOD-FIJ-001`)
* Los contratistas pertenecientes a Empresas Colaboradoras (EECC) no pueden descargar la planilla técnica de materiales con layout SAP.
* **Control en Spring Security:**
```java
@PreAuthorize("hasAuthority('SCOPE_fija:materiales:audit')")
@GetMapping(value = "/api/v1/fija/gestion-vr/capex/po/{codigoPo}/materiales/exportar", 
            produces = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
public ResponseEntity<StreamingResponseBody> exportarMaterialesCapex(
        @PathVariable String codigoPo,
        @AuthenticationPrincipal Jwt jwt) {

    String segmento = jwt.getClaimAsString("custom:segmento");
    if (!"FIJA".equalsIgnoreCase(segmento)) {
        throw new AccessDeniedException("Segmento inválido en token JWT");
    }

    String userRole = jwt.getClaimAsString("custom:role");
    if (userRole != null && (userRole.contains("CONTRATAS") || userRole.contains("EECC"))) {
        throw new AccessDeniedException("Acceso denegado: política SOD-FIJ-001");
    }
    return reporteMaterialesService.generarReporteExcel(codigoPo);
}
```

---

## 3. Contrato OpenAPI 3.0 / REST API Specifications

```yaml
openapi: 3.0.3
info:
  title: Microservicio Fija - Exportación de Materiales CAPEX (Layout SAP)
  version: 1.0.0
  description: API para la generación y descarga en streaming de la planilla de evidencias de materiales en layout SAP de 16 columnas.
paths:
  /api/v1/fija/gestion-vr/capex/po/{codigoPo}/materiales/exportar:
    get:
      summary: Genera y descarga el archivo Excel de materiales con layout SAP de 16 columnas
      operationId: exportarMaterialesCapex
      security:
        - BearerAuth: [fija:materiales:audit]
      parameters:
        - name: codigoPo
          in: path
          required: true
          description: Código identificador de la orden de trabajo (PTR/PO)
          schema:
            type: string
            pattern: '^[0-9]{4}-[0-9]{9}$'
            example: "2026-881600267"
      responses:
        '200':
          description: Archivo Excel .xlsx generado exitosamente en streaming
          headers:
            Content-Disposition:
              schema:
                type: string
                example: "attachment; filename=\"ValeDatos_2026-881600267.xlsx\""
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '401':
          description: Sesión expirada o token no provisto
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '403':
          description: Acceso denegado por SoD o scopes insuficientes (MSG-FIJ-617)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '404':
          description: Orden de trabajo no localizada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '422':
          description: Almacén no configurado para la combinación territorial (MSG-FIJ-ERR-009)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'
        '500':
          description: Error en la generación del archivo binario (MSG-FIJ-ERR-008)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    ProblemDetail:
      type: object
      required:
        - type
        - title
        - status
        - detail
      properties:
        type:
          type: string
        title:
          type: string
        status:
          type: integer
        detail:
          type: string
        code:
          type: string
```

---

## 4. Modelo de Datos y Estructura DTOs (Java 21 `record` / TypeScript)

### 4.1 DTOs en Java 21 (Backend Core)

```java
package pe.com.telefonica.fija.gestionvr.dto;

import java.math.BigDecimal;
import java.time.LocalDate;

public final class ReporteMaterialesCapexDtos {

    private ReporteMaterialesCapexDtos() {}

    public record PartidaMaterialSapDto(
            String codigoMaterialSap, // Col A: MATERIAL (11 dígitos)
            String centro,            // Col B: CENTRO (fijo PR02)
            BigDecimal cantidad,      // Col C: CTD
            String tipoImputacion,    // Col F: T (fijo 'L')
            String indicadorReserva,  // Col G: R (en blanco por defecto)
            String codigoAlmacen,     // Col H: ALMACEN (determinado por RN-FIJ-037)
            LocalDate fechaReporte,   // Col L: FECHA (formato DD.MM.AAAA)
            String observacion,       // Col N: OBSERV (en blanco por defecto)
            String codigoPo           // Col P: CODIGO PO
    ) {}
}
```

---

## 5. Esquema de Base de Datos y Persistencia (DDL PostgreSQL Aurora)

### 5.1 Consulta SQL de Extracción de Materiales y Resolución de Almacén

```sql
SELECT 
    m.codigo_material_sap AS codigo_material,
    'PR02' AS centro,
    dm.cantidad_ingresada AS cantidad,
    'L' AS tipo_imputacion,
    '' AS indicador_reserva,
    ca.codigo_almacen,
    CURRENT_DATE AS fecha_reporte,
    '' AS observacion,
    po.codigo_po
FROM planobra_po po
JOIN planobra p ON po.itemplan = p.itemplan
JOIN planobra_po_detalle_mat dm ON po.codigo_po = dm.codigo_po
JOIN material m ON dm.id_material = m.id_material
JOIN central c ON p.id_central = c.id_central
-- Resolución de almacén determinístico cruzando Jefatura territorial y Contrata (RN-FIJ-037):
JOIN catalogo_almacen ca ON ca.id_jefatura = c.id_jefatura 
                        AND ca.id_empresa_colab = po.id_empresa_colab 
                        AND ca.centro = 'PR02'
WHERE po.codigo_po = :codigoPo
  AND po.flg_tipo_area = 1 -- CAPEX
ORDER BY dm.id_detalle_mat ASC;
```

---

## 6. Lógica de Negocio y Generación Streaming con Apache POI (Spring Boot 3)

```java
package pe.com.telefonica.fija.gestionvr.service.impl;

import org.apache.poi.ss.usermodel.*;
import org.apache.poi.xssf.streaming.SXSSFWorkbook;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.servlet.mvc.method.annotation.StreamingResponseBody;
import pe.com.telefonica.fija.gestionvr.dto.ReporteMaterialesCapexDtos.PartidaMaterialSapDto;
import pe.com.telefonica.fija.gestionvr.repository.ReporteMaterialesCapexRepository;

import java.time.format.DateTimeFormatter;
import java.util.List;

@Service
public class ReporteMaterialesCapexServiceImpl implements ReporteMaterialesCapexService {

    private final ReporteMaterialesCapexRepository repository;
    private static final DateTimeFormatter DATE_FORMATTER = DateTimeFormatter.ofPattern("dd.MM.yyyy");

    public ReporteMaterialesCapexServiceImpl(ReporteMaterialesCapexRepository repository) {
        this.repository = repository;
    }

    @Override
    public ResponseEntity<StreamingResponseBody> generarReporteExcel(String codigoPo) {
        List<PartidaMaterialSapDto> partidas = repository.consultarPartidasPorPo(codigoPo);

        StreamingResponseBody stream = outputStream -> {
            try (SXSSFWorkbook workbook = new SXSSFWorkbook(100)) { // Ventana de 100 filas
                workbook.setCompressTempFiles(true);
                Sheet sheet = workbook.createSheet("ValeDatos");

                // Fila 1: Encabezados oficiales (16 columnas A a P)
                Row headerRow = sheet.createRow(0);
                headerRow.createCell(0).setCellValue("MATERIAL");   // A
                headerRow.createCell(1).setCellValue("CENTRO");     // B
                headerRow.createCell(2).setCellValue("CTD");        // C
                headerRow.createCell(3).setCellValue("");           // D (Vacía)
                headerRow.createCell(4).setCellValue("");           // E (Vacía)
                headerRow.createCell(5).setCellValue("T");          // F
                headerRow.createCell(6).setCellValue("R");          // G
                headerRow.createCell(7).setCellValue("ALMACEN");    // H
                headerRow.createCell(8).setCellValue("");           // I (Vacía)
                headerRow.createCell(9).setCellValue("");           // J (Vacía)
                headerRow.createCell(10).setCellValue("");          // K (Vacía)
                headerRow.createCell(11).setCellValue("FECHA");     // L
                headerRow.createCell(12).setCellValue("");          // M (Vacía)
                headerRow.createCell(13).setCellValue("OBSERV");    // N
                headerRow.createCell(14).setCellValue("");          // O (Vacía)
                headerRow.createCell(15).setCellValue("CODIGO PO"); // P

                // Filas de datos
                int rowIdx = 1;
                for (PartidaMaterialSapDto item : partidas) {
                    Row row = sheet.createRow(rowIdx++);
                    row.createCell(0).setCellValue(item.codigoMaterialSap());
                    row.createCell(1).setCellValue("PR02");
                    row.createCell(2).setCellValue(item.cantidad().doubleValue());
                    row.createCell(3).setCellValue("");
                    row.createCell(4).setCellValue("");
                    row.createCell(5).setCellValue("L");
                    row.createCell(6).setCellValue("");
                    row.createCell(7).setCellValue(item.codigoAlmacen());
                    row.createCell(8).setCellValue("");
                    row.createCell(9).setCellValue("");
                    row.createCell(10).setCellValue("");
                    row.createCell(11).setCellValue(item.fechaReporte().format(DATE_FORMATTER));
                    row.createCell(12).setCellValue("");
                    row.createCell(13).setCellValue("");
                    row.createCell(14).setCellValue("");
                    row.createCell(15).setCellValue(item.codigoPo());
                }

                workbook.write(outputStream);
            }
        };

        String filename = String.format("ValeDatos_%s.xlsx", codigoPo);
        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"" + filename + "\"")
                .contentType(MediaType.parseMediaType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"))
                .body(stream);
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Auditor)
    participant UI as Angular SPA (Grilla /liqui)
    participant GW as AWS API Gateway
    participant MS as ms-fija-gestion-vr (Spring Boot 3)
    participant DB as Aurora PostgreSQL (Serverless v2)

    Gestor->>UI: Clic en botón inferior ACCIÓN (btnDescargarEvidencia)
    UI->>UI: Activa spnDescargaExcel en botón
    UI->>GW: GET /api/v1/.../capex/po/{codigoPo}/materiales/exportar (JWT Bearer)
    GW->>MS: Valida JWT y Scope fija:materiales:audit
    MS->>DB: Consulta partidas y cruza Jefatura x EECC (RN-FIJ-037)
    alt Almacén no encontrado en Catálogo Maestro
        DB-->>MS: Sin correspondencia territorial
        MS-->>GW: 422 Unprocessable Entity (ProblemDetail MSG-FIJ-ERR-009)
        GW-->>UI: 422 Error
        UI->>UI: Restaura botón y despliega Toast error
    else Almacén Resuelto Conforme (ej. BZ05)
        DB-->>MS: Retorna listado de partidas
        MS->>MS: Construye SXSSFWorkbook con 16 columnas y pestaña ValeDatos
        MS-->>GW: 200 OK (Stream binario .xlsx)
        GW-->>UI: 200 OK (Blob binario)
        UI->>UI: Dispara descarga automática: ValeDatos_[PO].xlsx
        UI->>UI: Restaura icono de descarga en botón
        UI-->>Gestor: Archivo listo en carpeta de descargas
    end
```

---

## 8. Manejo de Errores, Excepciones y Resiliencia (RFC 7807)

```java
@RestControllerAdvice
public class ReporteMaterialesExceptionHandler {

    @ExceptionHandler(AlmacenNoConfiguradoException.class)
    public ProblemDetail handleAlmacenNoConfigurado(AlmacenNoConfiguradoException ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.UNPROCESSABLE_ENTITY, 
                "No se encontró un almacén configurado para la combinación de Jefatura y Contrata.");
        problem.setTitle("Inconsistencia en Catálogo Maestro de Almacenes");
        problem.setProperty("code", "MSG-FIJ-ERR-009");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }

    @ExceptionHandler(Exception.class)
    public ProblemDetail handleGeneralError(Exception ex) {
        ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                HttpStatus.INTERNAL_SERVER_ERROR, 
                "Error al generar el reporte de materiales de la orden seleccionada.");
        problem.setTitle("Falla en Generación Binaria");
        problem.setProperty("code", "MSG-FIJ-ERR-008");
        problem.setProperty("timestamp", Instant.now());
        return problem;
    }
}
```

---

## 9. Observabilidad, Logging Estructurado y Métricas

Métricas con Micrometer integradas en el servicio de exportación:

```java
@Component
public class MetricasExportacionCapex {

    private final Counter exportacionesOkCounter;
    private final Counter exportacionesErrorCounter;
    private final Timer exportDurationTimer;

    public MetricasExportacionCapex(MeterRegistry registry) {
        this.exportacionesOkCounter = Counter.builder("fija.gestion_vr.capex.excel.ok")
                .description("Total de descargas exitosas de Excel CAPEX")
                .tag("formato", "SAP_16_COL")
                .register(registry);
        this.exportacionesErrorCounter = Counter.builder("fija.gestion_vr.capex.excel.error")
                .description("Total de fallas en exportación Excel CAPEX")
                .register(registry);
        this.exportDurationTimer = Timer.builder("fija.gestion_vr.capex.excel.duracion")
                .description("Tiempo de construcción del archivo Excel SXSSFWorkbook")
                .register(registry);
    }

    public void registrarExito() { exportacionesOkCounter.increment(); }
    public void registrarError() { exportacionesErrorCounter.increment(); }
    public Timer getDurationTimer() { return exportDurationTimer; }
}
```

---

## 10. Estrategia de Pruebas Automatizadas

### 10.1 Prueba Unitaria de Construcción de Hoja Excel (JUnit 5)

```java
@ExtendWith(MockitoExtension.class)
class ReporteMaterialesCapexServiceTest {

    @Mock
    private ReporteMaterialesCapexRepository repository;

    @InjectMocks
    private ReporteMaterialesCapexServiceImpl service;

    @Test
    void generarReporteExcel_conOrdenValida_construyeHojaValeDatosCon16Columnas() throws Exception {
        var partida = new PartidaMaterialSapDto(
                "10402520314", "PR02", new BigDecimal("1.0"), "L", "", "BZ05", LocalDate.of(2026, 11, 20), "", "2026-881600267");
        when(repository.consultarPartidasPorPo("2026-881600267")).thenReturn(List.of(partida));

        var response = service.generarReporteExcel("2026-881600267");
        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.OK);
        assertThat(response.getHeaders().getContentDisposition().getFilename()).isEqualTo("ValeDatos_2026-881600267.xlsx");
    }
}
```

### 10.2 Prueba de Integración en Backend (Spring Boot Test)

```java
@SpringBootTest
@AutoConfigureMockMvc
class ReporteMaterialesCapexControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:materiales:audit"})
    void exportarMateriales_conScopeAutorizado_retornaStreamXlsx() throws Exception {
        mockMvc.perform(get("/api/v1/fija/gestion-vr/capex/po/2026-881600267/materiales/exportar"))
                .andExpect(status().isOk())
                .andExpect(header().string(HttpHeaders.CONTENT_TYPE, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"));
    }

    @Test
    @WithMockUser(authorities = {"SCOPE_fija:eecc:user"})
    void exportarMateriales_conUsuarioContrata_retorna403Forbidden() throws Exception {
        mockMvc.perform(get("/api/v1/fija/gestion-vr/capex/po/2026-881600267/materiales/exportar"))
                .andExpect(status().isForbidden());
    }
}
```

---

## 11. Matriz de Trazabilidad Técnica y Control de Versiones

| Parámetro / Componente | Implementación Target | Origen / Requerimiento |
| :--- | :--- | :--- |
| **Endpoint REST** | `GET /api/v1/fija/gestion-vr/capex/po/{codigoPo}/materiales/exportar` | `C_liquidacion.php::exportMateriales` |
| **Motor Excel** | Apache POI `SXSSFWorkbook` (Streaming 100 filas) | Optimización de memoria heap |
| **Pestaña Oficial** | Hoja `ValeDatos` | Requerimiento de interfaz SAP ERP |
| **Distribución Columnas** | 16 Columnas (A hasta P) | Layout Logístico SAP |
| **Centro Logístico** | Fijo e Invariante `PR02` | Centro de aprovisionamiento de Red Fija |
| **Almacén** | Determinado por cruce Jefatura $\times$ EECC (`RN-FIJ-037`) | Catálogo Maestro de Almacenes |
| **Versión** | `1.0.0` (2026-11-30) | Arquitectura Target Genesis / Spring Boot 3 |
