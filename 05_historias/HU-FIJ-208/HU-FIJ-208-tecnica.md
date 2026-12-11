---
id: "HU-FIJ-208"
title: "Especificación Técnica: Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02"
epic: "HL-133"
domain: "fija"
bounded_context: "gestion_vr"
parent_flow: "FL-FIJ-RT-LIQUIOPEX"
flow_origin_path: "../../02_contexto/flujos/fija/despliegue_fija/gestion_vr/gestion_vr-bandeja_aprobacion_opex.md"
parent_epic: "HL-133"
status: "Validado_Funcional"
priority: "High"
last_updated: "2026-12-02"
---

# HU-FIJ-208 — Especificación Técnica: Descarga y Auditoría de Evidencias de Materiales en Excel con Centro Logístico PR02

> **Microservicio:** `ms-fija-gestion-vr`  
> **Bounded Context:** `gestion_vr`  
> **Dominio:** `fija`  
> **Subdominio:** `despliegue_fija`  
> **Flujo Origen:** `FL-FIJ-RT-LIQUIOPEX`  
> **Controlador Legacy Asociado:** `controllers/cf_gestion_vr/C_gestion_vr.php::exportarMaterialesOpex`  

---

## 1. Stack Tecnológico y Arquitectura Cloud Target

La solución se apega estrictamente a las directivas de arquitectura cloud target de Telefónica del Perú:

| Capa / Componente | Tecnología Seleccionada | Justificación Arquitectural y Rol |
| :--- | :--- | :--- |
| **Frontend SPA** | Angular 18+ / TypeScript / RxJS | Cliente web reactivo con servicio `HttpClient` configurado en `responseType: 'blob'` para recepción asíncrona de streams binarios. |
| **API Gateway** | AWS API Gateway / Kong Gateway | Validación perimetral de JWT Bearer, inspección de scope `fija:materiales:audit` y enrutamiento hacia microservicio privado. |
| **Backend Core** | Genesis / Spring Boot 3.3+ / Java 21 (LTS) | Microservicio modular hexagonal con Spring Security, Spring Data JPA y Bean Validation. |
| **Generador de Reportes** | Apache POI 5.2+ (`SXSSFWorkbook`) | Generación en memoria controlada de hojas de cálculo Excel (`.xlsx`) con buffer deslizante de 100 filas flasheadas a disco temporal. |
| **Base de Datos** | Amazon Aurora PostgreSQL (Serverless v2) | Consultas relacionales optimizadas con índices compuestos sobre órdenes de trabajo y detalle de partidas. |
| **Event Broker** | Amazon Managed Streaming for Apache Kafka (MSK) | Publicación de eventos de trazabilidad y auditoría de descargas en el clúster institucional. |
| **Observabilidad** | OpenTelemetry / Micrometer / CloudWatch | Métricas de rendimiento, tiempos de construcción de archivos y trazas distribuidas con estándares W3C. |

---

## 2. Seguridad, Permisos y Scopes OAuth2 / JWT (ABAC / SoD)

El acceso al microservicio se valida mediante cabecera HTTP estándar `Authorization: Bearer <JWT>`.

### 2.1 Especificación de Scopes y Permisos
* **Scope OAuth2 Requerido:** `fija:materiales:audit`
* **Permiso DB Legacy Mapeado:** `ID_PERMISO_BANDEJA_APROBACION_OPEX = 296` (Padre `229`)
* **Perfiles Autorizados (SSOT):** `TERRITORIO_INGENIERIA_GESTOR` (145), `TERRITORIO_PEX_GESTOR` (124), `TERRITORIO_PEX_CERTIFICADOR` (150), `TERRITORIO_PEX_HFC_OPERACIONES` (151), `TERRITORIO_INGENIERIA_SOPORTE` (126), `DESPLIEGUE_SOPORTE` (106), `TI_SOPORTE` (149).

### 2.2 Política de Segregación SoD (`SOD-FIJ-001`)
* Los contratistas pertenecientes a Empresas Colaboradoras (EECC) no pueden generar ni descargar reportes de auditoría de materiales.
* **Control en Spring Security:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_fija:materiales:audit')")
  @GetMapping(value = "/api/v1/fija/gestion-vr/opex/po/{codigoPo}/materiales/exportar", 
              produces = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
  public ResponseEntity<Resource> exportarMaterialesOpex(
          @PathVariable String codigoPo,
          @AuthenticationPrincipal Jwt jwt) {

      String segmento = jwt.getClaimAsString("custom:segmento");
      if (!"FIJA".equalsIgnoreCase(segmento)) {
          throw new AccessDeniedException("Segmento inválido en token JWT");
      }

      String userRole = jwt.getClaimAsString("custom:role");
      if (userRole != null && userRole.contains("CONTRATAS")) {
          throw new AccessDeniedException("Acceso denegado a contratas (SOD-FIJ-001)");
      }

      return opexExportacionService.generarReporteMateriales(codigoPo, jwt.getSubject());
  }
  ```

---

## 3. Contratos REST OpenAPI 3.0

### 3.1 Definición del Endpoint de Exportación

```http
GET /api/v1/fija/gestion-vr/opex/po/{codigoPo}/materiales/exportar
```

#### Parámetros de Ruta:
* `codigoPo` *(String, obligatorio)*: Código alfanumérico correlativo de la orden PTR/PO (ej. `2026-030300015`).

#### Cabeceras HTTP Requeridas:
* `Authorization: Bearer <token_jwt>` *(obligatorio)*
* `Accept: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`

#### Cabeceras de Respuesta HTTP (200 OK):
* `Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* `Content-Disposition: attachment; filename="ValeDatos_2026-030300015.xlsx"`
* `Cache-Control: no-cache, no-store, must-revalidate`

### 3.2 Respuestas HTTP Oficiales

#### Respuesta Exitosa: `200 OK`
* Retorna el stream binario de la hoja de cálculo generada con el libro `"ValeDatos"` y sus 12 columnas oficiales.

#### Respuesta de Error: `404 Not Found`
```json
{
  "timestamp": "2026-11-30T12:00:00Z",
  "status": 404,
  "error": "Not Found",
  "errorCode": "MSG-FIJ-404",
  "message": "No se encontraron partidas de materiales asociadas a la orden solicitada.",
  "path": "/api/v1/fija/gestion-vr/opex/po/2026-030300015/materiales/exportar"
}
```

#### Respuesta de Error: `500 Internal Server Error`
```json
{
  "timestamp": "2026-11-30T12:00:00Z",
  "status": 500,
  "error": "Internal Server Error",
  "errorCode": "MSG-FIJ-608",
  "message": "Error al generar el reporte de materiales de la orden seleccionada.",
  "path": "/api/v1/fija/gestion-vr/opex/po/2026-030300015/materiales/exportar"
}
```

---

## 4. DTOs y Modelos de Datos en Java 21

```java
package com.telefonica.fija.gestionvr.dto;

import java.math.BigDecimal;

public record MaterialOpexDetalleDTO(
    String itemplan,
    String estadoPlan,
    String codigoPo,
    String estadoPo,
    String codigoMaterial,
    String material,
    String eecc,
    String centro,       // Invariablemente "PR02"
    String almacen,      // Resuelto por cruce Jefatura x EECC (ej. "BF12")
    BigDecimal costoMat,
    BigDecimal cantIngresada,
    BigDecimal total     // Calculado: costoMat * cantIngresada
) {}

public record ReporteMaterialesBlobDTO(
    String nombreArchivo,
    byte[] contenidoBinario,
    long tamanoBytes,
    int totalRegistros
) {}
```

---

## 5. Modelo Relacional y Consulta de Datos (PostgreSQL Aurora)

### Índices B-Tree Optimizados
```sql
CREATE INDEX IF NOT EXISTS idx_po_detalle_materiales 
    ON planobra_po_detalle_partida (codigo_po, codigo_material);

CREATE INDEX IF NOT EXISTS idx_almacen_cruce_fija 
    ON almacen_fija (id_jefatura, id_empresa_colab, centro);
```

### Consulta SQL Oficial de Extracción de Materiales
```sql
SELECT 
    p.itemplan,
    ep.estadoPlanDesc AS estadoPlan,
    po.codigo_po AS codigoPo,
    'Pre-aprobado' AS estadoPo,
    m.codigo_material_sap AS codigoMaterial,
    m.desc_material AS material,
    ec.empresaColabDesc AS eecc,
    'PR02' AS centro,
    COALESCE(af.codigo_almacen, 'ALM1') AS almacen,
    dp.costo_unitario AS costoMat,
    dp.cantidad_ingresada AS cantIngresada,
    ROUND(dp.costo_unitario * dp.cantidad_ingresada, 2) AS total
FROM planobra_po po
INNER JOIN planobra p ON p.itemplan = po.itemplan
INNER JOIN estadoplan ep ON ep.idEstadoPlan = p.idEstadoPlan
INNER JOIN empresacolab ec ON ec.idEmpresaColab = p.idEmpresaColab
INNER JOIN planobra_po_detalle_partida dp ON dp.codigo_po = po.codigo_po
INNER JOIN material m ON m.id_material = dp.id_material
LEFT JOIN central c ON c.idCentral = p.idCentral
LEFT JOIN almacen_fija af ON af.id_jefatura = c.idJefatura 
                          AND af.id_empresa_colab = p.idEmpresaColab 
                          AND af.centro = 'PR02'
WHERE po.codigo_po = :codigoPo
ORDER BY m.codigo_material_sap ASC;
```

---

## 6. Lógica de Construcción en Memoria con Streaming Apache POI

```java
package com.telefonica.fija.gestionvr.service;

import com.telefonica.fija.gestionvr.dto.MaterialOpexDetalleDTO;
import org.apache.poi.ss.usermodel.*;
import org.apache.poi.xssf.streaming.SXSSFSheet;
import org.apache.poi.xssf.streaming.SXSSFWorkbook;
import org.springframework.stereotype.Service;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.List;

@Service
public class ExcelMaterialesStreamingGenerator {

    private static final String[] CABECERAS = {
        "ITEMPLAN", "ESTADOPLAN", "CODIGO PO", "ESTADO PO", 
        "CODIGO MATERIAL", "MATERIAL", "EECC", "CENTRO", 
        "ALMACEN", "COSTO MAT", "CANT. INGRESADA", "TOTAL"
    };

    public byte[] generarLibroValeDatos(List<MaterialOpexDetalleDTO> materiales) throws IOException {
        // SXSSFWorkbook con buffer de 100 filas en memoria para optimizar Heap
        try (SXSSFWorkbook workbook = new SXSSFWorkbook(100);
             ByteArrayOutputStream out = new ByteArrayOutputStream()) {

            SXSSFSheet sheet = workbook.createSheet("ValeDatos");

            // Estilo de Cabecera
            CellStyle headerStyle = workbook.createCellStyle();
            Font font = workbook.createFont();
            font.setBold(true);
            headerStyle.setFont(font);

            // Renderizar Cabeceras (Fila 0)
            Row headerRow = sheet.createRow(0);
            for (int i = 0; i < CABECERAS.length; i++) {
                Cell cell = headerRow.createCell(i);
                cell.setCellValue(CABECERAS[i]);
                cell.setCellStyle(headerStyle);
            }

            // Renderizar Filas de Datos
            int rowIdx = 1;
            for (MaterialOpexDetalleDTO m : materiales) {
                Row row = sheet.createRow(rowIdx++);
                row.createCell(0).setCellValue(m.itemplan());
                row.createCell(1).setCellValue(m.estadoPlan());
                row.createCell(2).setCellValue(m.codigoPo());
                row.createCell(3).setCellValue(m.estadoPo());
                row.createCell(4).setCellValue(m.codigoMaterial());
                row.createCell(5).setCellValue(m.material());
                row.createCell(6).setCellValue(m.eecc());
                row.createCell(7).setCellValue("PR02");
                row.createCell(8).setCellValue(m.almacen());
                row.createCell(9).setCellValue(m.costoMat().doubleValue());
                row.createCell(10).setCellValue(m.cantIngresada().doubleValue());
                row.createCell(11).setCellValue(m.total().doubleValue());
            }

            workbook.write(out);
            workbook.dispose(); // Elimina archivos temporales de disco
            return out.toByteArray();
        }
    }
}
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular SPA (/liquiOpex)
    participant GW as AWS API Gateway
    participant Svc as Core ms-fija-gestion-vr
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>UI: Clic en botón inferior ACCIÓN (btnDescargarMateriales)
    UI->>UI: Activa micro-spinner en el botón
    UI->>GW: GET /api/v1/fija/gestion-vr/opex/po/{codigoPo}/materiales/exportar
    Note over UI,GW: Cabecera Authorization: Bearer <JWT>
    GW->>GW: Valida firma JWT y evalúa scope 'fija:materiales:audit'
    GW->>Svc: Enruta petición autorizada
    
    Svc->>Svc: Aplica regla SoD (SOD-FIJ-001: Bloqueo a contratas)
    Svc->>DB: Consulta partidas, Centro PR02 y Almacén Jefatura x EECC
    DB-->>Svc: Retorna List<MaterialOpexDetalleDTO>
    
    Svc->>Svc: Genera SXSSFWorkbook pestaña "ValeDatos" con 12 columnas
    Svc->>MSK: Publica evento telecom.fija.gestion_vr.trazabilidad.v1
    Svc-->>GW: 200 OK con binary stream y Content-Disposition
    GW-->>UI: Blob binario (.xlsx)
    
    UI->>UI: Dispara descarga automática mediante window.URL.createObjectURL
    UI->>UI: Restaura ícono del botón
    UI-->>Gestor: Archivo descargado en el navegador (ValeDatos_[TIMESTAMP].xlsx)
```

---

## 8. Eventos Asíncronos y Trazabilidad (Apache Kafka)

* **Tópico Kafka:** `telecom.fija.gestion_vr.trazabilidad.v1`
* **Key:** `CÓDIGO_PO`
* **Payload JSON:**
  ```json
  {
    "eventId": "b2c3d4e5-f6a7-8901-bcde-2345678901fa",
    "eventType": "com.telefonica.fija.gestionvr.descarga_materiales_opex",
    "timestamp": "2026-11-30T12:00:00Z",
    "userId": "JROMERO",
    "userRole": "TERRITORIO_INGENIERIA_GESTOR",
    "codigoPo": "2026-030300015",
    "centroLogistico": "PR02",
    "totalPartidas": 1,
    "montoTotalExportado": 1232.00
  }
  ```

---

## 9. Observabilidad, Métricas CoE y Health Checks

### 9.1 Endpoint de Salud (`/actuator/health`)
* `db`: Estado de la base de datos relacional para extracción de partidas.
* `diskSpace`: Espacio libre en disco para creación y purga de archivos temporales Apache POI (`poi-sxssf-sheet*.xml`).

### 9.2 Métricas Micrometer / Prometheus
* `gestion_vr.opex.export_materiales.duration`: Latencia de construcción y descarga del archivo Excel ($p50, p95, p99$).
* `gestion_vr.opex.export_materiales.bytes`: Tamaño de los reportes binarios despachados.
* `gestion_vr.opex.export_materiales.error_count`: Conteo de excepciones operativas `MSG-FIJ-608`.

---

## 10. Quality Gates Técnicos

1. **Eficiencia de Memoria Heap:** La generación mediante streaming `SXSSFWorkbook` no excede los 30 MB adicionales en memoria JVM para reportes de hasta 2,000 líneas.
2. **Cobertura de Pruebas Unitarias:** $\ge 85\%$ en capas Controller, Service y generador POI con JaCoCo.
3. **Pruebas de Integración:** Test de endpoint con MockMvc y AssertJ verificando que el stream binario contenga las 12 cabeceras y la pestaña `"ValeDatos"`.
4. **Escaneo de Seguridad SonarQube:** 0 vulnerabilidades OWASP, 0 fugas de descriptores de archivos (recursos cerrados en try-with-resources).
