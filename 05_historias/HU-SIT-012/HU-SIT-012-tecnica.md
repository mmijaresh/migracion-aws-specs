---
id: HU-SIT-012
title: "Especificación Técnica: Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-012 -- Especificación Técnica: Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), Ingenieros Cloud, DevOps y Arquitectos de Software.  
> **Sistema / Servicio:** `ms-sites-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de exportación y visualización de reportes (`sites:uniquecodes:export` / `sites:uniquecodes:read`) de Sites Inventory. Resto de secciones preservadas íntegramente.

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Conexión e Infraestructura Cloud](#2-datos-de-conexión-e-infraestructura-cloud)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid)](#10-diagrama-de-secuencia-e2e-mermaid)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica define la arquitectura, contratos OpenAPI, modelo de lectura optimizado y mecanismos de streaming binario para la exportación masiva de inventario de sitios en el microservicio `ms-sites-inventory`.

### 1.1 Responsabilidades del Microservicio
1. **Extracción Dual en Streaming:** Exponer endpoints REST especializados para generar reportes en formato libro Excel (`.xlsx`) y archivo comprimido (`.zip`) con dos CSVs planos, aplicando streaming continuo (`StreamingResponseBody`) y HTTP Chunked Transfer Encoding.
2. **Generación Resiliente en Memoria y Disco:**
   * Para Excel: Utilizar Apache POI `SXSSFWorkbook` (Streaming XML Spreadsheets) manteniendo una ventana fija de 100 filas en RAM y enviando las demás a archivos temporales gzip en disco para prevenir `OutOfMemoryError` ante más de 17,900 registros y 93 columnas (`RN-SIT-082`).
   * Para CSV comprimido: Utilizar `ZipOutputStream` combinado con Apache Commons CSV `CSVPrinter` canalizando los bytes directamente al flujo de respuesta HTTP.
3. **Consistencia Relacional 1:1 Biunívoca:** Garantizar que las dos hojas del Excel ("Resumen" de 45 columnas y "Propietarios" de 48 columnas) y los dos archivos CSV homólogos contengan exactamente los mismos registros con idéntico orden determinístico (`ORDER BY s.codigo_unico ASC`) (`RN-SIT-079`).
4. **Respeto de Filtros Dinámicos y Segregación:** Aplicar dinámicamente los filtros de búsqueda provenientes de la grilla (JPA Specification / Criteria API) y la cláusula obligatoria de segregación institucional por empresa (`RN-SIT-005` / `RN-REP-003`).
5. **Auditoría y Telemetría:** Registrar en `sitios_auditoria_log` (`RN-GLO-002`) y emitir evento asíncrono a Apache Kafka MSK para telemetría de observabilidad y Data Lake.

---

## 2. Datos de Conexión e Infraestructura Cloud

| Componente Cloud | Recurso / Endpoint AWS | Configuración Técnica |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites-inventory.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, timeout 180s para streaming binario, validación JWT OAuth2. |
| **Microservicio Backend** | `ms-sites-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, contenedor con 2 vCPU / 4 GB RAM, HikariCP max 30 conexiones. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432/sites_db`. Isolation: `READ_COMMITTED`. |
| **Almacenamiento Temporal** | Volumen Ephemeral ECS Fargate (20 GB) | Directorio `/tmp/poi-sxssf-buff/` para desborde controlado de hojas XLSX. |
| **Event Broker** | Amazon MSK (Managed Streaming for Kafka) | `msk-sitios-prod.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.uniquecodes.eventos.v1`. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`STREAM-IO-ERR`** | Cancelación o cierre de conexión por el cliente | Interrupción controlada de escritura | `ClientAbortException` capturada; cierre ordenado de `ZipOutputStream` y limpieza de archivos temporales en `/tmp`. |
| **`EMPTY-DATASET`** | Filtros aplicados arrojan cero registros | Cancelación temprana HTTP 200 con Header específico o HTTP 404 | Evaluación previa `COUNT(*)` optimizada; emite `MSG-SIT-INF-001`. |
| **`HEAP-OVERFLOW`** | Alta concurrencia de exportaciones masivas | Riesgo de `OutOfMemoryError` en contenedor | `SXSSFWorkbook(100)` con compresión de filas temporales; semáforo de concurrencia máximo de 5 descargas simultáneas. |
| **`RBAC-FORBIDDEN`** | Token JWT carece de scope de exportación | Rechazo inmediato HTTP 403 Forbidden | Interceptor Spring Security; retorna `MSG-SIT-ERR-009`. |
| **`DB-TIMEOUT`** | Consulta analítica pesada excede 60s | Timeout de conexión | Vistas materializadas / índices btree específicos; consulta con cursor JDBC `setFetchSize(500)`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Pipeline de Streaming para Libro Excel (.xlsx)
1. **Recepción y Validación:** El cliente Angular despacha `GET /api/v1/sitios/exportar/excel` con query params de filtrado. El filtro de seguridad valida el scope `sites:uniquecodes:export` o `sites:uniquecodes:read` (`RN-SIT-078`).
2. **Verificación de Conteo:** El servicio ejecuta `sitioRepository.count(specification)`. Si devuelve 0, retorna cabecera `X-Empty-Report: true` con payload JSON informativo `MSG-SIT-INF-001` evitando generar un libro en blanco (`RN-SIT-080`).
3. **Inicialización de Streaming SXSSF:**
   ```java
   SXSSFWorkbook workbook = new SXSSFWorkbook(100); // Mantiene 100 filas en RAM
   workbook.setCompressTempFiles(true); // Comprime el desborde a disco temporal
   SXSSFSheet sheetResumen = workbook.createSheet("Resumen");
   SXSSFSheet sheetPropietarios = workbook.createSheet("Propietarios");
   ```
4. **Construcción de Cabeceras Estilizadas:** Se renderizan las 45 cabeceras oficiales en la Hoja 1 y las 48 cabeceras en la Hoja 2 con estilo tipográfico Calibri 11pt, fondo azul suave (`#D9E1F2`) y bordes finos.
5. **Poblado por Cursores JDBC:**
   * Utilizando JPA Stream (`Stream<SitioReporteResumenProjection>` y `Stream<SitioReportePropietariosProjection>`) con `fetchSize = 500`.
   * Para asegurar correspondencia 1:1 estricta (`RN-SIT-079`), la consulta ejecuta un `JOIN` único ordenado por `s.codigo_unico ASC`, poblando simultáneamente la fila $i$ de la Hoja 1 y la fila $i$ de la Hoja 2.
6. **Escritura en Response HTTP:** Spring `StreamingResponseBody` vuelca los bytes binarios directamente a `HttpServletResponse.getOutputStream()`. Al finalizar, se invoca `workbook.dispose()` para purgar los temporales en disco.

---

### 4.2 Pipeline de Streaming para CSV Comprimido (.zip)
1. **Recepción y Handshake:** El cliente invoca `GET /api/v1/sitios/exportar/csv` con los mismos filtros activos.
2. **Estructura del ZIP:** Se abre un `ZipOutputStream` montado sobre el stream del response.
3. **Escritura del Archivo 1 (`reporte-codigos-unicos-resumen.csv`):**
   * Se añade `ZipEntry("reporte-codigos-unicos-resumen.csv")`.
   * Se inicializa `CSVPrinter` con formato RFC-4180 y codificación UTF-8 con BOM para correcta apertura en Excel.
   * Se escriben las 45 columnas de cabecera y se itera sobre los registros aplicando flushing por bloques de 1,000 filas.
   * Se cierra la entrada ZIP (`closeEntry()`).
4. **Escritura del Archivo 2 (`reporte-codigos-unicos-propietarios.csv`):**
   * Se añade `ZipEntry("reporte-codigos-unicos-propietarios.csv")`.
   * Se escribe la cabecera de 48 columnas y se transmiten las mismas filas en idéntico orden determinístico (`RN-SIT-081`).
   * Se cierra la entrada ZIP.
5. **Cierre de Contenedor:** Se ejecuta `zipOut.finish()`, completando la transmisión.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint de Exportación Excel
* **Método:** `GET`
* **Ruta:** `/api/v1/sitios/exportar/excel`
* **Content-Type Aceptado:** `*/*`

### 5.2 Endpoint de Exportación CSV Comprimido (ZIP)
* **Método:** `GET`
* **Ruta:** `/api/v1/sitios/exportar/csv`
* **Content-Type Aceptado:** `*/*`

### 5.3 Parámetros de Consulta Compartidos (Query Parameters)

| Parámetro | Tipo | Requerido | Descripción / Validación | Ejemplo |
| :--- | :---: | :---: | :--- | :--- |
| `q` | `String` | No | Búsqueda rápida por Código Único o Nombre de Estación. | `SAN_ISIDRO` |
| `tipoEstacionId` | `Integer` | No | ID del catálogo de tipo de estación (1=EBC, 2=HBTS, etc.). | `1` |
| `estadoGlobalId` | `Integer` | No | Condición administrativa (1=Activo, 2=Inactivo). | `1` |
| `operatividadGlobalId`| `Integer` | No | Disponibilidad técnica (1=Operativo, 2=Inoperativo). | `1` |
| `flagRentaId` | `Integer` | No | Obligatoriedad de canon (1=Con renta, 2=Sin renta). | `1` |
| `fechaTraficoDesde` | `LocalDate` | No | Rango inicial de tráfico detectado (`YYYY-MM-DD`). | `2026-01-01` |
| `fechaTraficoHasta` | `LocalDate` | No | Rango final de tráfico detectado (`YYYY-MM-DD`). | `2026-09-30` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Código HTTP | Content-Type | Cabeceras Principales | Descripción / Payload |
| :---: | :--- | :--- | :--- |
| **`200 OK` (Excel)** | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` | `Content-Disposition: attachment; filename="reporte-codigos-unicos-20261002T153000.xlsx"`<br>`Transfer-Encoding: chunked` | Stream binario del libro Excel bi-hoja (`RN-SIT-079`). |
| **`200 OK` (ZIP)** | `application/zip` | `Content-Disposition: attachment; filename="reporte-codigos-unicos-csv-20261002T153000.zip"`<br>`Transfer-Encoding: chunked` | Stream binario del archivo ZIP con 2 CSVs homólogos (`RN-SIT-081`). |
| **`400 Bad Request`**| `application/problem+json` | `Content-Type: application/problem+json` | Error de sintaxis en rangos de fechas de tráfico. |
| **`403 Forbidden`**  | `application/problem+json` | `Content-Type: application/problem+json` | Token JWT sin permisos de exportación (`MSG-SIT-ERR-009`). |
| **`404 Not Found`**  | `application/problem+json` | `X-Empty-Report: true` | Búsqueda filtrada arrojó cero registros (`MSG-SIT-INF-001`). |
| **`500 Internal Err`**| `application/problem+json` | `Content-Type: application/problem+json` | Interrupción en generación o streaming (`MSG-SIT-ERR-068`). |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Definición OpenAPI 3.0 (YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Exportación de Códigos Únicos - Sites Inventory
  version: 1.0.0
paths:
  /api/v1/sitios/exportar/excel:
    get:
      summary: Exportar inventario de códigos únicos en formato libro Excel bi-hoja (.xlsx)
      operationId: exportarSitiosExcel
      parameters:
        - $ref: '#/components/parameters/queryFilter'
        - $ref: '#/components/parameters/tipoEstacionFilter'
        - $ref: '#/components/parameters/estadoGlobalFilter'
        - $ref: '#/components/parameters/operatividadFilter'
        - $ref: '#/components/parameters/flagRentaFilter'
        - $ref: '#/components/parameters/fechaDesdeFilter'
        - $ref: '#/components/parameters/fechaHastaFilter'
      responses:
        '200':
          description: Flujo binario del archivo XLSX generado por streaming
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '403':
          $ref: '#/components/responses/403Forbidden'
        '404':
          $ref: '#/components/responses/404EmptyResults'

  /api/v1/sitios/exportar/csv:
    get:
      summary: Exportar inventario de códigos únicos en paquete comprimido ZIP (.zip) con 2 CSVs
      operationId: exportarSitiosCsvZip
      parameters:
        - $ref: '#/components/parameters/queryFilter'
        - $ref: '#/components/parameters/tipoEstacionFilter'
        - $ref: '#/components/parameters/estadoGlobalFilter'
        - $ref: '#/components/parameters/operatividadFilter'
        - $ref: '#/components/parameters/flagRentaFilter'
        - $ref: '#/components/parameters/fechaDesdeFilter'
        - $ref: '#/components/parameters/fechaHastaFilter'
      responses:
        '200':
          description: Flujo binario del contenedor ZIP con dos archivos CSV
          content:
            application/zip:
              schema:
                type: string
                format: binary
        '403':
          $ref: '#/components/responses/403Forbidden'
        '404':
          $ref: '#/components/responses/404EmptyResults'

components:
  parameters:
    queryFilter:
      name: q
      in: query
      schema: { type: string }
    tipoEstacionFilter:
      name: tipoEstacionId
      in: query
      schema: { type: integer }
    estadoGlobalFilter:
      name: estadoGlobalId
      in: query
      schema: { type: integer }
    operatividadFilter:
      name: operatividadGlobalId
      in: query
      schema: { type: integer }
    flagRentaFilter:
      name: flagRentaId
      in: query
      schema: { type: integer }
    fechaDesdeFilter:
      name: fechaTraficoDesde
      in: query
      schema: { type: string, format: date }
    fechaHastaFilter:
      name: fechaTraficoHasta
      in: query
      schema: { type: string, format: date }

  responses:
    403Forbidden:
      description: Permisos insuficientes para exportar
      content:
        application/problem+json:
          schema:
            type: object
            properties:
              title: { type: string, example: "Acceso Denegado" }
              status: { type: integer, example: 403 }
              detail: { type: string, example: "No cuenta con los permisos requeridos para ejecutar esta acción." }
              code: { type: string, example: "MSG-SIT-ERR-009" }
    404EmptyResults:
      description: No existen registros coincidentes
      content:
        application/problem+json:
          schema:
            type: object
            properties:
              title: { type: string, example: "Sin Resultados" }
              status: { type: integer, example: 404 }
              detail: { type: string, example: "No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados." }
              code: { type: string, example: "MSG-SIT-INF-001" }
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka)

### 8.1 Publicación de Evento de Auditoría de Exportación
* **Tópico:** `telecom.sites.uniquecodes.eventos.v1`
* **Key:** `username`
* **Nombre de Evento:** `com.telecom.sites.ReporteCodigosUnicosGeneradoEvent`

```json
{
  "eventId": "e9b21f8a-a430-4e5b-9d41-3b7c8f2a6104",
  "eventType": "ReporteCodigosUnicosGeneradoEvent",
  "timestamp": "2026-10-02T15:30:15.120Z",
  "actor": {
    "username": "calvarado",
    "role": "GESTOR_OPERACIONES_SITES",
    "empresa": "TELEFONICA_DEL_PERU",
    "ipAddress": "10.240.18.95"
  },
  "payload": {
    "formato": "EXCEL",
    "nombreArchivo": "reporte-codigos-unicos-20261002T153000.xlsx",
    "totalRegistros": 3492,
    "filtrosAplicados": {
      "tipoEstacion": "EBC",
      "estadoGlobal": "Activo",
      "operatividadGlobal": "Operativo"
    },
    "tiempoProcesamientoMs": 1420
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Vistas de Lectura Desnormalizadas (Read-Models)

```sql
-- =============================================================================
-- VISTA DE LECTURA 1: RESUMEN TECNICO Y ESTRUCTURAL (45 COLUMNAS)
-- =============================================================================
CREATE OR REPLACE VIEW v_reporte_codigos_unicos_resumen AS
SELECT 
    s.codigo_unico AS "Codigo Unico",
    COALESCE(sg.codigos_similares_str, '') AS "Codigos Unicos Similares",
    COALESCE(sg.codigo_principal, s.codigo_unico) AS "Codigo Unico Principal",
    s.codigo_unico_anterior AS "Codigo Unico Anterior",
    s.codigo_unico_reubicado AS "Codigo Unico Reubicado",
    te.descripcion AS "Tipo estacion",
    s.nombre_estacion AS "Nombre Estacion",
    s.estado_requerimiento_alta AS "Estado de Requerimiento de Alta (Estacion Movil)",
    eg.descripcion AS "Estado Global Sitio",
    og.descripcion AS "Operatividad Global Sitio",
    s.direccion AS "Direccion",
    s.latitud AS "Latitud",
    s.longitud AS "Longitud",
    dep.nombre AS "Departamento",
    prov.nombre AS "Provincia",
    dist.nombre AS "Distrito",
    cp.nombre AS "Centro Poblado",
    s.codigo_ubigeo AS "Codigo Ubigeo",
    tz.descripcion AS "Tipo de zona",
    s.msnm AS "M.S.N.M",
    ut.descripcion AS "Ubicacion de torre",
    ct.descripcion AS "Clasificacion de torre",
    tt.descripcion AS "Tipo de torre",
    s.altura_torre AS "Altura de torre (m)",
    s.altura_edificio AS "Altura de edificio (m)",
    tm.descripcion AS "Tipo de Mimetizado",
    m.descripcion AS "Mimetizado",
    CASE WHEN s.flg_trafico = TRUE THEN 'SI' ELSE 'Sin registros' END AS "Indicativo Trafico",
    TO_CHAR(s.ultima_fecha_trafico, 'DD/MM/YYYY') AS "Ultima Fecha de Tráfico registrado",
    TO_CHAR(s.primera_fecha_pes, 'DD/MM/YYYY') AS "Primera Fecha Puesta en Servicio",
    TO_CHAR(s.fecha_baja_global, 'DD/MM/YYYY') AS "Fecha de Baja de Site (Global)",
    TO_CHAR(s.fecha_trunco, 'DD/MM/YYYY') AS "Fecha Trunco",
    s.ran_sharing AS "Ran sharing",
    s.propietario_resumen AS "Propietario Resumen",
    pi.razon_social AS "Propietario [infra]",
    pp.razon_social AS "Propietario [piso]",
    fr.descripcion AS "Flag renta",
    ps.razon_social AS "Propietario [Servicio]",
    s.subtipo_ebc AS "Subtipo (EBC)",
    mtx.descripcion AS "Medio Tx",
    ve.descripcion AS "Vendor Equipo",
    ger.descripcion AS "Tipo Gerencia",
    CASE WHEN s.flg_redirec_trafico = TRUE THEN 'SI' ELSE 'NO' END AS "Redirec. Trafico",
    s.codigo_mtc AS "Codigo MTC",
    CASE WHEN s.flg_alrededor_penal = TRUE THEN 'SI' ELSE 'NO' END AS "Alrededor de Penitenciario?"
FROM sitios s
LEFT JOIN cat_tipos_estacion te ON s.tipo_estacion_id = te.id
LEFT JOIN cat_estados_globales eg ON s.estado_global_id = eg.id
LEFT JOIN cat_operatividad_global og ON s.operatividad_global_id = og.id
LEFT JOIN cat_departamentos dep ON s.departamento_id = dep.id
LEFT JOIN cat_provincias prov ON s.provincia_id = prov.id
LEFT JOIN cat_distritos dist ON s.distrito_id = dist.id
LEFT JOIN cat_centros_poblados cp ON s.centro_poblado_id = cp.id
LEFT JOIN cat_tipos_zona tz ON s.tipo_zona_id = tz.id
LEFT JOIN cat_ubicaciones_torre ut ON s.ubicacion_torre_id = ut.id
LEFT JOIN cat_clasificaciones_torre ct ON s.clasificacion_torre_id = ct.id
LEFT JOIN cat_tipos_torre tt ON s.tipo_torre_id = tt.id
LEFT JOIN cat_tipos_mimetizado tm ON s.tipo_mimetizado_id = tm.id
LEFT JOIN cat_mimetizados m ON s.mimetizado_id = m.id
LEFT JOIN empresas pi ON s.propietario_infra_id = pi.id
LEFT JOIN empresas pp ON s.propietario_piso_id = pp.id
LEFT JOIN empresas ps ON s.propietario_servicio_id = ps.id
LEFT JOIN cat_flags_renta fr ON s.flag_renta_id = fr.id
LEFT JOIN cat_medios_tx mtx ON s.medio_tx_id = mtx.id
LEFT JOIN cat_vendors_equipo ve ON s.vendor_equipo_id = ve.id
LEFT JOIN cat_gerencias ger ON s.gerencia_id = ger.id
LEFT JOIN v_sitios_similares_agrupados sg ON s.codigo_unico = sg.codigo_miembro;

-- =============================================================================
-- VISTA DE LECTURA 2: CONTRATOS, PROPIETARIOS Y SUMINISTROS (48 COLUMNAS)
-- =============================================================================
CREATE OR REPLACE VIEW v_reporte_codigos_unicos_propietarios AS
SELECT 
    s.codigo_unico AS "Codigo Unico",
    ci.indicativo_renta AS "Indicativo Renta [infra]",
    ci.tipo_adquisicion AS "Tipo de Adquisicion [infra]",
    ci.propietario_nombre AS "Propietario [infra]",
    ci.tipo_plazo AS "Tipo plazo [infra]",
    ci.plazo_contrato_meses AS "Plazo Contrato [infra]",
    ci.moneda AS "Tipo Moneda [infra]",
    ci.monto_renta AS "Monto [infra]",
    TO_CHAR(ci.fecha_inicio, 'DD/MM/YYYY') AS "Fecha inicio [infra]",
    TO_CHAR(ci.fecha_fin, 'DD/MM/YYYY') AS "Fecha fin [infra]",
    ci.limite_dias_preaviso AS "Limite dias [infra]",
    s.tipo_instalacion AS "Tipo instalacion",
    cp.indicativo_renta AS "Indicativo Renta [piso]",
    cp.tipo_adquisicion AS "Tipo de Adquisicion [piso]",
    cp.propietario_nombre AS "Propietario [piso]",
    cp.tipo_plazo AS "Tipo plazo [piso]",
    cp.plazo_contrato_meses AS "Plazo Contrato [piso]",
    cp.moneda AS "Tipo Moneda [piso]",
    cp.monto_renta AS "Monto [piso]",
    TO_CHAR(cp.fecha_inicio, 'DD/MM/YYYY') AS "Fecha inicio [piso]",
    TO_CHAR(cp.fecha_fin, 'DD/MM/YYYY') AS "Fecha fin [piso]",
    cp.limite_dias_preaviso AS "Limite dias [piso]",
    csa.indicativo_renta AS "Indicativo Renta [S.A-piso]",
    csa.tipo_adquisicion AS "Tipo de Adquisicion [S.A-piso]",
    csa.propietario_nombre AS "Propietario [S.A-piso]",
    csa.tipo_plazo AS "Tipo plazo [S.A-piso]",
    csa.plazo_contrato_meses AS "Plazo Contrato [S.A-piso]",
    csa.moneda AS "Tipo Moneda [S.A-piso]",
    csa.monto_renta AS "Monto [S.A-piso]",
    TO_CHAR(csa.fecha_inicio, 'DD/MM/YYYY') AS "Fecha inicio [S.A-piso]",
    TO_CHAR(csa.fecha_fin, 'DD/MM/YYYY') AS "Fecha fin [S.A-piso]",
    csa.limite_dias_preaviso AS "Limite dias [S.A-piso]",
    sp.tipo_adquisicion AS "Tipo de Adquisicion [Serv.Paso]",
    sp.propietario_nombre AS "Propietario [Serv.Paso]",
    se.tipo_adquisicion AS "Tipo de Adquisicion [Sum.Elec]",
    se.propietario_nombre AS "Propietario [Sum.Elec]",
    se.empresa_distribuidora AS "Empresa [Sum.Elec]",
    se.tarifa_principal AS "Tarifa [Sum.Elec]",
    se.nro_suministro AS "N° de Suministro [Sum.Elec]",
    se.tarifa_secundaria AS "Tarifa [Sum.Elec] (2)",
    se.local_subestacion AS "Local S.E. [Sum.Elec]",
    se.potencia_contratada_kw AS "Potencia Contratada [Sum.Elec]",
    cea.indicativo_renta AS "Indicativo Renta [E.A.]",
    cea.moneda AS "Tipo Moneda [E.A.]",
    cea.monto_renta AS "Monto [E.A.]",
    TO_CHAR(cea.fecha_inicio, 'DD/MM/YYYY') AS "Fecha Inicio Contrato [E.A.]",
    TO_CHAR(cea.fecha_fin, 'DD/MM/YYYY') AS "Fecha Fin Contrato [E.A.]",
    cea.tipo_plazo AS "Tipo Plazo [E.A.]"
FROM sitios s
LEFT JOIN sitio_contrato_infraestructura ci ON s.id = ci.sitio_id
LEFT JOIN sitio_contrato_piso cp ON s.id = cp.sitio_id
LEFT JOIN sitio_contrato_subarriendo csa ON s.id = csa.sitio_id
LEFT JOIN sitio_servidumbre_paso sp ON s.id = sp.sitio_id
LEFT JOIN sitio_suministro_electrico se ON s.id = se.sitio_id
LEFT JOIN sitio_contrato_espacio_adic cea ON s.id = cea.sitio_id;
```

### 9.2 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    SITIOS ||--o{ SITIO_CONTRATO_INFRAESTRUCTURA : "posee acuerdo"
    SITIOS ||--o{ SITIO_CONTRATO_PISO : "arrienda predio"
    SITIOS ||--o{ SITIO_CONTRATO_SUBARRIENDO : "subarrienda"
    SITIOS ||--o{ SITIO_SERVIDUMBRE_PASO : "acceso predial"
    SITIOS ||--o{ SITIO_SUMINISTRO_ELECTRICO : "abastece energia"
    SITIOS ||--o{ SITIO_CONTRATO_ESPACIO_ADIC : "canon complementario"
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "registra traza"

    SITIOS {
        string codigo_unico PK
        string nombre_estacion
        integer tipo_estacion_id FK
        integer estado_global_id FK
        integer operatividad_global_id FK
        decimal latitud
        decimal longitud
        string codigo_ubigeo
        boolean flg_trafico
        date primera_fecha_pes
        date fecha_baja_global
    }

    SITIO_CONTRATO_INFRAESTRUCTURA {
        bigint id PK
        string codigo_unico FK
        string indicativo_renta
        string propietario_nombre
        decimal monto_renta
        string moneda
        date fecha_inicio
        date fecha_fin
    }

    SITIO_CONTRATO_PISO {
        bigint id PK
        string codigo_unico FK
        string indicativo_renta
        string propietario_nombre
        decimal monto_renta
        string moneda
        date fecha_inicio
        date fecha_fin
    }

    SITIO_SUMINISTRO_ELECTRICO {
        bigint id PK
        string codigo_unico FK
        string nro_suministro
        string empresa_distribuidora
        string tarifa_principal
        decimal potencia_contratada_kw
    }

    SITIOS_AUDITORIA_LOG {
        bigint id PK
        string accion
        string usuario
        timestamp fecha_registro
        string detalle_json
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario (Analista / Gestor)
    participant UI as Angular Frontend (/uniquecodes)
    participant APIGW as AWS API Gateway
    participant Backend as ms-sites-inventory (Spring Boot)
    participant Aurora as Aurora PostgreSQL (Read Replica)
    participant MSK as Apache Kafka MSK

    User->>UI: Clic en botón "EXCEL" o "Descargar CSV"
    UI->>UI: Captura filtros activos de grilla
    UI->>UI: Despliega Toast MSG-SIT-INF-002 ("Generando archivo...")
    
    UI->>APIGW: GET /api/v1/sitios/exportar/{formato}?filtros... (JWT Bearer)
    APIGW->>Backend: Enruta request validado
    
    Backend->>Backend: Valida scopes JWT (RN-SIT-078)
    Backend->>Aurora: SELECT COUNT(*) FROM sitios WHERE {filtros} (RN-SIT-080)
    Aurora-->>Backend: count = 3492
    
    alt count == 0
        Backend-->>APIGW: 404 Not Found (X-Empty-Report: true)
        APIGW-->>UI: 404 Payload MSG-SIT-INF-001
        UI->>User: Muestra Toast "No se encontraron sitios coincidentes"
    else count > 0
        Backend-->>APIGW: 200 OK (Transfer-Encoding: chunked, Content-Disposition)
        
        alt Formato EXCEL
            Backend->>Backend: Inicializa SXSSFWorkbook(100)
            Backend->>Aurora: Cursor Stream JOIN v_resumen y v_propietarios ORDER BY codigo_unico ASC
            loop Cada bloque de 500 filas
                Aurora-->>Backend: Batch de registros
                Backend->>Backend: Escribe filas en Hoja "Resumen" y Hoja "Propietarios"
                Backend->>APIGW: Vuelca bytes en OutputStream
                APIGW->>UI: Stream binario (.xlsx)
            end
            Backend->>Backend: workbook.dispose() (limpia temporales)
        else Formato CSV/ZIP
            Backend->>Backend: Inicializa ZipOutputStream
            Backend->>Aurora: Cursor Stream registros
            Backend->>Backend: Escribe reporte-codigos-unicos-resumen.csv
            Backend->>Backend: Escribe reporte-codigos-unicos-propietarios.csv
            Backend->>APIGW: Vuelca bytes comprimidos en OutputStream
            APIGW->>UI: Stream binario (.zip)
        end
        
        UI->>User: Navegador inicia descarga directa del archivo
        Backend->>Aurora: INSERT INTO sitios_auditoria_log
        Backend->>MSK: Publica ReporteCodigosUnicosGeneradoEvent
    end
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### 11.1 Definition of Ready (DoR Técnico Aprobado)
* [x] Contratos OpenAPI 3.0 formalizados con schemas binarios y headers de descarga.
* [x] Definición exacta de 45 columnas para Resumen y 48 columnas para Propietarios.
* [x] Regla de consistencia relacional 1:1 verificada mediante ordenamiento común `codigo_unico ASC`.
* [x] Arquitectura de streaming sin sobrecarga de heap documentada con Apache POI SXSSF y ZipOutputStream.
* [x] Modelo de datos relacional y vistas de lectura validadas en Aurora PostgreSQL.

### 11.2 Definition of Done (DoD Técnico Requerido)
* [ ] Cobertura de pruebas unitarias $> 85\%$ sobre `SitioExportacionExcelService` y `SitioExportacionCsvService`.
* [ ] Prueba de estrés con 20,000 registros y 5 descargas concurrentes verificando consumo de RAM $< 512\text{ MB}$.
* [ ] Validación de descarga íntegra y apertura sin advertencias de formato en Microsoft Excel 2016+, Office 365 y LibreOffice.
* [ ] Integración con Apache Kafka MSK auditando eventos de exportación sin bloqueos de latencia.
* [ ] SonarQube Quality Gate en estado PASSED (0 vulnerabilidades, 0 deuda técnica bloqueante).
