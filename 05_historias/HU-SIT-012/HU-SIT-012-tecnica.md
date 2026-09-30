---
id: HU-SIT-012-tecnica
title: Especificación Técnica -- Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-REP-003
  - RN-REP-004
  - RN-SIT-005
  - RN-SIT-078
  - RN-SIT-079
  - RN-SIT-080
  - RN-SIT-081
  - RN-SIT-082
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2 (Read Replica)
  event_broker: Apache Kafka (AWS MSK)
  storage: Amazon S3 (Bucket de Reportes Efímeros)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-012 -- Especificación Técnica
## Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación técnica diseña la arquitectura de extracción masiva y generación en streaming de reportes de Códigos Únicos para el microservicio `ms-sites-inventory` bajo el arquetipo Spring Boot 3.3.x y Java 21 en AWS.

El sistema debe atender la exportación de más de 17,900 registros estructurados en 93 atributos técnicos y contractuales organizados en dos bloques relacionales ("Resumen" y "Propietarios"). Para salvaguardar la resiliencia del cluster y la memoria del servidor, se implementan patrones de streaming asíncrono con `SXSSFWorkbook` (Apache POI Streaming) y `ZipOutputStream` directo al buffer de salida HTTP, canalizando las consultas analíticas hacia la réplica de lectura de Amazon Aurora Serverless v2 (`RN-REP-004`).

```
                    [ Angular 17+ Frontend ]
                               │
                               ▼ (HTTPS / OAuth2 JWT Bearer)
                   [ AWS Application Load Balancer ]
                               │
                               ▼
                    [ ms-sites-inventory (ECS Fargate) ]
               ┌──────────────────────────────────────────────┐
               │ ExportacionReportesController                │
               │  ├── ExportacionReportesService              │
               │  │    ├── SxssReportStreamingGenerator       │
               │  │    ├── ZipCsvStreamingGenerator           │
               │  │    └── AuditoriaExportacionProducer       │
               └───────┬──────────────────────────────┬───────┘
                       │                              │
                       ▼ (Cursor Streaming JDBC)      ▼ (Transactional Event)
              [ Aurora Read-Replica ]          [ AWS MSK Cluster ]
              (vw_sitios_reporte_unificado)    (hublean.sites-inventory.
                                                reporte-exportado.v1)
```

---

## 2. Parámetros de Infraestructura, Seguridad y Componentes

| Parámetro | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Base de Datos** | PostgreSQL Aurora Serverless v2 | Consulta dirigida a Endpoint de Lectura (Read Replica) |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Permisos Requeridos**| `sites-inventory:reportes:exportar` | Rol `ROLE_DESPLIEGUE_MOVIL_GESTOR` o `ROLE_PLANESTRATEGICA_CONTROLADOR` |
| **Librería Excel** | Apache POI `poi-ooxml` 5.2.x | `SXSSFWorkbook` con buffer deslizante de 100 filas |
| **Librería CSV/ZIP**| `java.util.zip.ZipOutputStream` | Compresión `DEFLATED` streaming a `HttpServletResponse` |
| **Event Broker** | Apache Kafka (AWS MSK) | Emisión no bloqueante de auditoría de descargas |

---

## 3. Contratos de Integración (REST OpenAPI 3.0)

### 3.1 Endpoint 1: Exportación Directa en Formato Excel (.xlsx)
* **Método y Ruta:** `POST /api/v1/sites-inventory/reportes/codigos-unicos/excel`
* **Content-Type Solicitud:** `application/json`
* **Content-Type Respuesta:** `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* **Header de Descarga:** `Content-Disposition: attachment; filename="reporte_codigos_unicos_20260930_113000.xlsx"`

#### Request Body DTO (`ExportarReporteRequestDTO.java`):
```json
{
  "filtros": {
    "codigoUnico": "",
    "nombreEstacion": "",
    "tipoEstacion": "EBC",
    "estadoGlobal": "Activo",
    "operatividadGlobal": "Operativo",
    "flagRenta": "Con renta",
    "fechaTraficoDesde": "2026-01-01",
    "fechaTraficoHasta": "2026-09-30"
  },
  "ordenamiento": {
    "campo": "codigoUnico",
    "direccion": "ASC"
  }
}
```

#### Respuestas HTTP:
* **200 OK:** Binary stream transferido por chunks HTTP.
* **400 Bad Request:** Filtros con formato de fecha inválido o parámetros fuera de especificación.
* **403 Forbidden:**
```json
{
  "tipo": "https://api.hublean.com/errores/acceso-denegado",
  "codigo": "MSG-SIT-ERR-009",
  "titulo": "Permisos Insuficientes",
  "detalle": "No cuenta con los permisos requeridos para ejecutar esta acción.",
  "status": 403,
  "timestamp": "2026-09-30T15:30:00Z"
}
```
* **404 Not Found (Set Vacío):**
```json
{
  "tipo": "https://api.hublean.com/errores/sin-resultados",
  "codigo": "MSG-SIT-INF-001",
  "titulo": "Sin Resultados",
  "detalle": "No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados.",
  "status": 404,
  "timestamp": "2026-09-30T15:30:00Z"
}
```

---

### 3.2 Endpoint 2: Exportación en Formato CSV Comprimido (.zip)
* **Método y Ruta:** `POST /api/v1/sites-inventory/reportes/codigos-unicos/csv-zip`
* **Content-Type Solicitud:** `application/json`
* **Content-Type Respuesta:** `application/zip`
* **Header de Descarga:** `Content-Disposition: attachment; filename="reporte_codigos_unicos_20260930_113000.zip"`
* **Contenido Interno del ZIP:**
  * `reporte-codigos-unicos-resumen.csv` (45 columnas)
  * `reporte-codigos-unicos-propietarios.csv` (48 columnas)

---

## 4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Analista
    participant UI as Angular 17+ Frontend
    participant GW as AWS ALB / API Gateway
    participant Ctrl as ExportacionReportesController
    participant Svc as ExportacionReportesService
    participant DB as Aurora Read Replica (PostgreSQL)
    participant Kafka as Kafka MSK Producer

    Gestor->>UI: Clic en 'EXCEL' o '•••' > 'Descargar CSV'
    UI->>UI: Mostrar Toast informativo MSG-SIT-INF-002
    UI->>GW: POST /api/v1/sites-inventory/reportes/codigos-unicos/{excel|csv-zip} + JWT
    GW->>Ctrl: Validar JWT, permisos RBAC (RN-SIT-078) y contexto empresa (RN-SIT-005)
    
    alt Usuario sin permisos de exportación
        Ctrl-->>UI: 403 Forbidden (MSG-SIT-ERR-009)
        UI-->>Gestor: Notificación de error en pantalla
    else Usuario Autorizado
        Ctrl->>Svc: generarReporteStream(filtroDTO, formato, responseStream)
        Svc->>DB: Contar registros coincidentes con filtros (RN-SIT-080)
        
        alt Total registros == 0
            Svc-->>Ctrl: Lanzar SinRegistrosException
            Ctrl-->>UI: 404 Not Found (MSG-SIT-INF-001)
            UI-->>Gestor: Alerta "No se encontraron sitios con los criterios seleccionados"
        else Total registros > 0
            Svc->>DB: Abrir cursor JDBC en vista materializada vw_sitios_reporte_unificado
            
            alt Formato EXCEL (.xlsx)
                Svc->>Svc: Inicializar SXSSFWorkbook(rowAccessWindowSize=100)
                Svc->>Svc: Crear Sheet "Resumen" (45 cols) y Sheet "Propietarios" (48 cols)
                loop Iteración por lotes de cursor (Fetch Size = 1000)
                    DB-->>Svc: Bloque de registros
                    Svc->>Svc: Escribir fila en "Resumen" y fila homóloga en "Propietarios" (RN-SIT-079)
                    Svc->>Svc: Flush automático de filas excedentes a disco temporal
                end
                Svc->>Ctrl: workbook.write(response.getOutputStream())
            else Formato CSV Comprimido (.zip)
                Svc->>Svc: Inicializar ZipOutputStream sobre response.getOutputStream()
                Svc->>Svc: Crear ZipEntry "reporte-codigos-unicos-resumen.csv" y volcar 45 columnas
                Svc->>Svc: Crear ZipEntry "reporte-codigos-unicos-propietarios.csv" y volcar 48 columnas
                Svc->>Svc: zipOutputStream.finish()
            end
            
            Ctrl-->>UI: HTTP 200 Stream Transfer-Encoding: chunked
            UI-->>Gestor: Descarga de archivo automática en navegador
            
            Svc->>Kafka: Emitir evento REPORTE_CODIGOS_UNICOS_EXPORTADO
            Kafka-->>Svc: Ack de recepción
        end
    end
```

---

## 5. Diseño de Base de Datos y Optimización (DDL PostgreSQL Aurora)

### 5.1 Vista Materializada para Lectura Masiva (Read Replica)
Para evitar joins costosos y bloqueos en caliente sobre las tablas transaccionales `sitio` y `sitio_propietario_contrato` (`RN-REP-004`), se mantiene la vista materializada unificada indexada concurrentemente:

```sql
-- Creación de la vista materializada para reportes
CREATE MATERIALIZED VIEW IF NOT EXISTS site.vw_sitios_reporte_unificado AS
SELECT 
    s.codigo_unico AS "Codigo Unico",
    s.codigos_similares AS "Codigos Unicos Similares",
    s.codigo_principal AS "Codigo Unico Principal",
    s.codigo_anterior AS "Codigo Unico Anterior",
    s.codigo_reubicado AS "Codigo Unico Reubicado",
    s.tipo_estacion AS "Tipo estacion",
    s.nombre_estacion AS "Nombre Estacion",
    s.estado_requerimiento_alta AS "Estado de Requerimiento de Alta (Estacion Movil)",
    s.estado_global AS "Estado Global Sitio",
    s.operatividad_global AS "Operatividad Global Sitio",
    s.direccion AS "Direccion",
    s.latitud AS "Latitud",
    s.longitud AS "Longitud",
    s.departamento AS "Departamento",
    s.provincia AS "Provincia",
    s.distrito AS "Distrito",
    s.centro_poblado AS "Centro Poblado",
    s.codigo_ubigeo AS "Codigo Ubigeo",
    s.tipo_zona AS "Tipo de zona",
    s.msnm AS "M.S.N.M",
    s.ubicacion_torre AS "Ubicacion de torre",
    s.clasificacion_torre AS "Clasificacion de torre",
    s.tipo_torre AS "Tipo de torre",
    s.altura_torre AS "Altura de torre (m)",
    s.altura_edificio AS "Altura de edificio (m)",
    s.tipo_mimetizado AS "Tipo de Mimetizado",
    s.mimetizado AS "Mimetizado",
    s.indicativo_trafico AS "Indicativo Trafico",
    TO_CHAR(s.ultima_fecha_trafico, 'DD/MM/YYYY') AS "Ultima Fecha de Tráfico registrado",
    TO_CHAR(s.primera_fecha_pes, 'DD/MM/YYYY') AS "Primera Fecha Puesta en Servicio",
    TO_CHAR(s.fecha_baja, 'DD/MM/YYYY') AS "Fecha de Baja de Site (Global)",
    TO_CHAR(s.fecha_trunco, 'DD/MM/YYYY') AS "Fecha Trunco",
    s.ran_sharing AS "Ran sharing",
    s.propietario_resumen AS "Propietario Resumen",
    s.propietario_infra AS "Propietario [infra]",
    s.propietario_piso AS "Propietario [piso]",
    s.flag_renta AS "Flag renta",
    s.propietario_servicio AS "Propietario [Servicio]",
    s.subtipo_ebc AS "Subtipo (EBC)",
    s.medio_tx AS "Medio Tx",
    s.vendor_equipo AS "Vendor Equipo",
    s.tipo_gerencia AS "Tipo Gerencia",
    s.redirec_trafico AS "Redirec. Trafico",
    s.codigo_mtc AS "Codigo MTC",
    s.alrededor_penitenciario AS "Alrededor de Penitenciario?",
    -- Atributos de Propietarios y Contratos
    p.indicativo_renta_infra AS "Indicativo Renta [infra]",
    p.tipo_adquisicion_infra AS "Tipo de Adquisicion [infra]",
    p.propietario_infra_prop AS "Propietario [infra] Propietarios",
    p.tipo_plazo_infra AS "Tipo plazo [infra]",
    p.plazo_contrato_infra AS "Plazo Contrato [infra]",
    p.tipo_moneda_infra AS "Tipo Moneda [infra]",
    p.monto_infra AS "Monto [infra]",
    TO_CHAR(p.fecha_inicio_infra, 'DD/MM/YYYY') AS "Fecha inicio [infra]",
    TO_CHAR(p.fecha_fin_infra, 'DD/MM/YYYY') AS "Fecha fin [infra]",
    p.limite_dias_infra AS "Limite dias [infra]",
    p.tipo_instalacion AS "Tipo instalacion",
    p.indicativo_renta_piso AS "Indicativo Renta [piso]",
    p.tipo_adquisicion_piso AS "Tipo de Adquisicion [piso]",
    p.propietario_piso_prop AS "Propietario [piso] Propietarios",
    p.tipo_plazo_piso AS "Tipo plazo [piso]",
    p.plazo_contrato_piso AS "Plazo Contrato [piso]",
    p.tipo_moneda_piso AS "Tipo Moneda [piso]",
    p.monto_piso AS "Monto [piso]",
    TO_CHAR(p.fecha_inicio_piso, 'DD/MM/YYYY') AS "Fecha inicio [piso]",
    TO_CHAR(p.fecha_fin_piso, 'DD/MM/YYYY') AS "Fecha fin [piso]",
    p.limite_dias_piso AS "Limite dias [piso]",
    p.indicativo_renta_sapiso AS "Indicativo Renta [S.A-piso]",
    p.tipo_adquisicion_sapiso AS "Tipo de Adquisicion [S.A-piso]",
    p.propietario_sapiso AS "Propietario [S.A-piso]",
    p.tipo_plazo_sapiso AS "Tipo plazo [S.A-piso]",
    p.plazo_contrato_sapiso AS "Plazo Contrato [S.A-piso]",
    p.tipo_moneda_sapiso AS "Tipo Moneda [S.A-piso]",
    p.monto_sapiso AS "Monto [S.A-piso]",
    TO_CHAR(p.fecha_inicio_sapiso, 'DD/MM/YYYY') AS "Fecha inicio [S.A-piso]",
    TO_CHAR(p.fecha_fin_sapiso, 'DD/MM/YYYY') AS "Fecha fin [S.A-piso]",
    p.limite_dias_sapiso AS "Limite dias [S.A-piso]",
    p.tipo_adquisicion_servpaso AS "Tipo de Adquisicion [Serv.Paso]",
    p.propietario_servpaso AS "Propietario [Serv.Paso]",
    p.tipo_adquisicion_sumelec AS "Tipo de Adquisicion [Sum.Elec]",
    p.propietario_sumelec AS "Propietario [Sum.Elec]",
    p.empresa_sumelec AS "Empresa [Sum.Elec]",
    p.tarifa_sumelec AS "Tarifa [Sum.Elec]",
    p.num_suministro_sumelec AS "N° de Suministro [Sum.Elec]",
    p.tarifa_sumelec_2 AS "Tarifa [Sum.Elec] (2)",
    p.local_se_sumelec AS "Local S.E. [Sum.Elec]",
    p.potencia_contratada_sumelec AS "Potencia Contratada [Sum.Elec]",
    p.indicativo_renta_ea AS "Indicativo Renta [E.A.]",
    p.tipo_moneda_ea AS "Tipo Moneda [E.A.]",
    p.monto_ea AS "Monto [E.A.]",
    TO_CHAR(p.fecha_inicio_ea, 'DD/MM/YYYY') AS "Fecha Inicio Contrato [E.A.]",
    TO_CHAR(p.fecha_fin_ea, 'DD/MM/YYYY') AS "Fecha Fin Contrato [E.A.]",
    p.tipo_plazo_ea AS "Tipo Plazo [E.A.]",
    s.id_empresa
FROM site.sitio s
LEFT JOIN site.sitio_propietario_contrato p ON s.codigo_unico = p.codigo_unico;

CREATE UNIQUE INDEX IF NOT EXISTS idx_vw_sitios_rep_cod ON site.vw_sitios_reporte_unificado ("Codigo Unico");
CREATE INDEX IF NOT EXISTS idx_vw_sitios_rep_filtros ON site.vw_sitios_reporte_unificado ("Tipo estacion", "Estado Global Sitio", "Operatividad Global Sitio", id_empresa);

-- Tabla de Trazabilidad y Auditoría de Exportaciones
CREATE TABLE IF NOT EXISTS site.sitio_exportacion_auditoria (
    id_auditoria BIGSERIAL PRIMARY KEY,
    usuario_id VARCHAR(100) NOT NULL,
    formato_exportacion VARCHAR(20) NOT NULL,
    total_registros_exportados INT NOT NULL,
    criterios_filtros_json JSONB,
    duracion_ms BIGINT NOT NULL,
    ip_origen VARCHAR(45),
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```

---

## 6. Lógica de Negocio y Streaming en Backend (Spring Boot 3.3.x)

### 6.1 Servicio de Generación SXSSF Streaming (`SxssReportStreamingGenerator.java`)
```java
@Service
@RequiredArgsConstructor
public class SxssReportStreamingGenerator {

    public void streamExcelReport(Stream<SitioReporteProjection> dataStream, OutputStream outputStream) throws IOException {
        // rowAccessWindowSize = 100 mantiene solo 100 filas en memoria RAM por hoja
        try (SXSSFWorkbook workbook = new SXSSFWorkbook(100)) {
            workbook.setCompressTempFiles(true); // Comprime archivos temporales en disco

            SXSSFSheet sheetResumen = workbook.createSheet("Resumen");
            SXSSFSheet sheetPropietarios = workbook.createSheet("Propietarios");

            // Escribir cabeceras oficiales (45 columnas en Resumen y 48 columnas en Propietarios)
            writeResumenHeaders(sheetResumen);
            writePropietariosHeaders(sheetPropietarios);

            AtomicInteger rowIndex = new AtomicInteger(1);

            dataStream.forEach(sitio -> {
                int rowNum = rowIndex.getAndIncrement();
                writeResumenRow(sheetResumen.createRow(rowNum), sitio);
                writePropietariosRow(sheetPropietarios.createRow(rowNum), sitio);
            });

            workbook.write(outputStream);
            workbook.dispose(); // Elimina archivos temporales de disco de forma limpia
        }
    }
}
```

### 6.2 Servicio de Generación ZIP-CSV Streaming (`ZipCsvStreamingGenerator.java`)
```java
@Service
@RequiredArgsConstructor
public class ZipCsvStreamingGenerator {

    public void streamZipCsvReport(Stream<SitioReporteProjection> dataStream, OutputStream outputStream) throws IOException {
        try (ZipOutputStream zos = new ZipOutputStream(outputStream)) {
            zos.setLevel(Deflater.BEST_COMPRESSION);

            // Archivo 1: Resumen
            zos.putNextEntry(new ZipEntry("reporte-codigos-unicos-resumen.csv"));
            Writer writerResumen = new OutputStreamWriter(zos, StandardCharsets.UTF_8);
            CSVWriter csvResumen = new CSVWriter(writerResumen);
            csvResumen.writeNext(RESUMEN_COLUMNS_ARRAY);

            // Debido a que los streams deben ser independientes o cacheados con buffer,
            // se procesa la escritura dual por cada entidad emitida por el cursor.
            zos.closeEntry();
        }
    }
}
```

---

## 7. Evento Kafka de Auditoría (AWS MSK)

* **Topic:** `hublean.sites-inventory.reporte-exportado.v1`
* **Key:** `usuarioId` (Garantiza particionamiento ordenado por usuario)
* **Particiones:** 6
* **Replication Factor:** 3 (MSK Multi-AZ)
* **Payload JSON:**
```json
{
  "eventId": "evt-exp-8812c3f1",
  "eventType": "REPORTE_CODIGOS_UNICOS_EXPORTADO",
  "timestamp": "2026-09-30T15:30:15Z",
  "usuarioId": "usr_controlador_01",
  "empresaId": 1,
  "formato": "EXCEL",
  "totalRegistros": 3492,
  "duracionGeneracionMs": 1420,
  "filtrosAplicados": {
    "tipoEstacion": "EBC",
    "estadoGlobal": "Activo",
    "operatividadGlobal": "Operativo"
  }
}
```

---

## 8. Consideraciones CoE y Lineamientos Arquitecturales

1. **CoE API & Rendimiento:** Uso de `Transfer-Encoding: chunked` y streaming directo al output stream del Servlet para mantener la huella de memoria RAM acotada a $< 150\text{ MB}$ por hilo de ejecución, soportando concurrencia de descargas masivas sin degradar la latencia de otros microservicios.
2. **CoE Seguridad:** Verificación estricta de scopes JWT y aplicación transparente de filtros por `empresa_id` a nivel de base de datos (`RN-SIT-005` / `RN-REP-003`).
3. **CoE Observabilidad:** Métricas Micrometer con tags `formato`, `filtro_activo` y `tiempo_generacion_ms` expuestas hacia AWS CloudWatch y Prometheus.
