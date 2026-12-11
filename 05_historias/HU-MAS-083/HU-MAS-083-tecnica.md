# Especificación Técnica (SDD): HU-MAS-083

## Importación y Procesamiento Masivo de Líneas OPEX por Proveedor vía Archivo Excel

---

## 1. Identificación Técnica y Metadatos de Arquitectura

* **Código de Historia:** `HU-MAS-083`
* **Microservicio:** `ms-obras-mas-despliegue`
* **Puerto de Servicio:** `8084`
* **Bounded Context:** `presupuesto`
* **Esquema de Base de Datos:** `presupuesto`
* **Tabla Principal:** `presupuesto.lineaopex_proveedor`
* **Runtime Backend:** Java 21 LTS (Oracle OpenJDK) con Spring Boot 3.3.x (Virtual Threads habilitados vía `spring.threads.virtual.enabled=true`)
* **Procesamiento de Archivos:** Apache POI 5.3.x (Streaming con SAX / `XSSFReader` para prevenir Out-Of-Memory en hojas extensas)
* **Framework Frontend:** Angular 18+ (Standalone Components, Signals, Reactive Forms, Material Stepper, Drag-and-Drop)
* **Base de Datos:** Amazon Aurora PostgreSQL 16.x Compatible con `reWriteBatchedInserts=true`
* **Mapeo Legacy:**
  * Ruta Legacy: `getCargaMasivaLineaOpexProveedor`
  * Permiso DB Legacy: `342` (Módulo Padre 54)
  * Endpoint Legacy: `/getCargaMasivaLineaOpexProveedor`
* **Seguridad:** Spring Security 6.x + OAuth2 Resource Server (AWS Cognito / Keycloak JWT)
* **Scope OAuth2:** `mas_despliegue:presupuesto:linea_opex_proveedor:import`
* **Roles RBAC Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`
* **Reglas de Negocio Técnicas:** `RN-MAS-010`, `RN-MAS-022`, `RN-GLO-001`, `RN-GLO-002`

---

## 2. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor
    participant UI as Angular 18 (pnlCargaMasiva)
    participant GW as AWS API Gateway / Kong
    participant Auth as Spring Security (JWT / Scope)
    participant Ctrl as LineaOpexCargaMasivaController
    participant Svc as LineaOpexCargaMasivaService
    participant Parser as Apache POI (Streaming SAX)
    participant Repo as LineaOpexProveedorRepository
    participant DB as Aurora PostgreSQL (presupuesto)

    %% Fase 1: Descarga de Plantilla
    Note over Operador, Ctrl: 1. Descarga de Plantilla Oficial Excel
    Operador->>UI: Click en 'Descargar Plantilla Excel'
    UI->>GW: GET /api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/plantilla
    GW->>Auth: Valida Scope :import
    Auth->>Ctrl: getPlantillaExcel()
    Ctrl->>Svc: generarPlantillaExcel()
    Svc-->>Ctrl: byte[] (application/vnd.openxmlformats-officedocument.spreadsheetml.sheet)
    Ctrl-->>GW: HTTP 200 OK + Attachment 'Plantilla_Carga_Masiva_OPEX.xlsx'
    GW-->>UI: Descarga binaria en navegador

    %% Fase 2: Pre-procesamiento y Diagnóstico
    Note over Operador, DB: 2. Ingesta Multipart y Pre-análisis Diagnóstico
    Operador->>UI: Arrastra archivo .xlsx y presiona 'Procesar Archivo'
    UI->>GW: POST /carga-masiva/procesar (multipart/form-data: file)
    GW->>Auth: Valida Scope :import + Bearer JWT
    Auth->>Ctrl: procesarArchivoExcel(file)
    Ctrl->>Svc: analizarLoteExcel(inputStream, authUser)
    
    Svc->>Parser: Parseo en streaming (SAX SheetHandler)
    Parser-->>Svc: Lista de filas crudas [Promotor, Origen, Proveedor, Sublínea]
    
    loop Validación por Fila contra Catálogos y Unicidad
        Svc->>Repo: Validar catálogos (promotores, líneas origen, contratistas)
        Svc->>Repo: existsByCuadrupla(promotor, origen, prov, sub)
        Repo->>DB: SELECT 1 FROM presupuesto.lineaopex_proveedor WHERE ...
        DB-->>Repo: true / false
        Svc->>Svc: Marca fila: VALIDO o ERROR_OBSERVACION
    end

    Svc-->>Ctrl: PrevalidacionBatchResponseDTO (total, validas, errores, items)
    Ctrl-->>GW: HTTP 200 OK + JSON Diagnóstico
    GW-->>UI: Renderiza tblObservacionesCarga y actualiza contadores

    %% Fase 3: Persistencia Atómica Batch
    Note over Operador, DB: 3. Aprobación y Persistencia Transaccional en Bloque
    Operador->>UI: Click en 'Aprobar y Persistir Lote'
    UI->>UI: Despliega dlgConfirmarCargaMasiva (MSG-MAS-CNF-083)
    Operador->>UI: Confirma en diálogo modal
    UI->>GW: POST /carga-masiva/confirmar (Payload: ConfirmarLoteRequestDTO)
    GW->>Auth: Valida Scope :import
    Auth->>Ctrl: confirmarLote(request, authUser)
    Ctrl->>Svc: persistirLoteBatch(registrosValidos, authUser)
    
    rect rgb(20, 30, 45)
        Note over Svc, DB: Transacción Atómica Batch (@Transactional)
        Svc->>Repo: batchInsert(registrosValidos, auditUser, timestamp)
        Repo->>DB: INSERT INTO presupuesto.lineaopex_proveedor VALUES (...) batch
        DB-->>Repo: Batch update execution (N rows affected)
    end

    Svc-->>Ctrl: LoteConfirmadoResponseDTO (filasInsertadas: N)
    Ctrl-->>GW: HTTP 201 Created + JSON
    GW-->>UI: Toast MSG-MAS-SUC-083 y redirección a HU-MAS-080
```

---

## 3. Contratos de API REST / OpenAPI 3.0

### 3.1 Descarga de Plantilla Oficial Excel
* **Método:** `GET`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/plantilla`
* **Descripción:** Genera y entrega al vuelo el libro Excel estructurado con las 4 columnas canónicas requeridas.
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:import')")`
* **Content-Type:** `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* **Headers de Respuesta:** `Content-Disposition: attachment; filename="Plantilla_Carga_Masiva_OPEX.xlsx"`

---

### 3.2 Pre-validación Diagnóstica de Archivo Excel (Multipart)
* **Método:** `POST`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/procesar`
* **Content-Type:** `multipart/form-data`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:import')")`

#### Parámetros del Formulario:
* `file`: Archivo binario `.xlsx` o `.xls` (máximo 10 MB).

#### Respuestas HTTP:
* **200 OK:**
```json
{
  "totalFilas": 4,
  "filasValidas": 2,
  "filasInconsistentes": 2,
  "archivoProcesado": "Lote_Anual_OPEX.xlsx",
  "diagnostico": [
    {
      "filaExcel": 2,
      "promotor": "TELEFÓNICA DEL PERÚ S.A.A. (TDP)",
      "idPromotor": 1,
      "lineaOpexOrigen": "MANTENIMIENTO DE TRANSMISIÓN MÓVIL",
      "idLineaOpexOrigen": 101,
      "proveedor": "COBRA PERU S.A.",
      "idProveedor": 501,
      "lineaOpexProveedor": "MANTENIMIENTO PREVENTIVO MÓVIL",
      "estadoValidacion": "VALIDO",
      "observacion": "Registro apto para persistencia atómica."
    },
    {
      "filaExcel": 3,
      "promotor": "TELEFÓNICA DEL PERÚ S.A.A. (TDP)",
      "idPromotor": 1,
      "lineaOpexOrigen": "MANTENIMIENTO DE TRANSMISIÓN MÓVIL",
      "idLineaOpexOrigen": 101,
      "proveedor": "CONTRATA_INEXISTENTE_SAC",
      "idProveedor": null,
      "lineaOpexProveedor": "CORRECTIVO TX",
      "estadoValidacion": "ERROR",
      "observacion": "EL PROVEEDOR INGRESADO NO ES VÁLIDO EN CATÁLOGO."
    },
    {
      "filaExcel": 4,
      "promotor": "TELEFÓNICA MÓVILES S.A. (TCO)",
      "idPromotor": 2,
      "lineaOpexOrigen": "ENERGÍA Y CLIMATIZACIÓN",
      "idLineaOpexOrigen": 102,
      "proveedor": "CAM PERU S.R.L.",
      "idProveedor": 502,
      "lineaOpexProveedor": "CLIMATIZACIÓN ESTACIONES",
      "estadoValidacion": "VALIDO",
      "observacion": "Registro apto para persistencia atómica."
    },
    {
      "filaExcel": 5,
      "promotor": "TELEFÓNICA DEL PERÚ S.A.A. (TDP)",
      "idPromotor": 1,
      "lineaOpexOrigen": "MANTENIMIENTO DE TRANSMISIÓN MÓVIL",
      "idLineaOpexOrigen": 101,
      "proveedor": "COBRA PERU S.A.",
      "idProveedor": 501,
      "lineaOpexProveedor": "MANTENIMIENTO PREVENTIVO MÓVIL",
      "estadoValidacion": "ERROR",
      "observacion": "LA COMBINATORIA INGRESADA YA EXISTE EN EL SISTEMA."
    }
  ]
}
```
* **400 Bad Request:** Formato de archivo incompatible o extensión no permitida (`MSG-MAS-PRV-015`).
* **403 Forbidden:** Privilegios insuficientes (`MSG-MAS-PRV-003`).

---

### 3.3 Confirmación y Persistencia Atómica en Bloque
* **Método:** `POST`
* **Ruta:** `/api/v1/mas-despliegue/presupuesto/linea-opex-proveedor/carga-masiva/confirmar`
* **Content-Type:** `application/json`
* **Seguridad:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:import')")`

#### Request Payload:
```json
{
  "registros": [
    {
      "idPromotor": 1,
      "idLineaOpexOrigen": 101,
      "idProveedor": 501,
      "lineaOpexProveedor": "MANTENIMIENTO PREVENTIVO MÓVIL"
    },
    {
      "idPromotor": 2,
      "idLineaOpexOrigen": 102,
      "idProveedor": 502,
      "lineaOpexProveedor": "CLIMATIZACIÓN ESTACIONES"
    }
  ]
}
```

#### Respuestas HTTP:
* **201 Created:**
```json
{
  "filasInsertadas": 2,
  "mensaje": "Carga masiva de Líneas OPEX por Proveedor procesada exitosamente.",
  "timestamp": "2026-11-11T18:47:00Z"
}
```

---

## 4. Modelo de Datos y DDL PostgreSQL Aurora

Las inserciones masivas interactúan con la tabla `lineaopex_proveedor`. Se configuran parámetros JDBC en el datasource para maximizar el throughput de escritura:

```properties
# Configuración Spring Datasource para Inserciones Batch de Alto Rendimiento
spring.datasource.hikari.data-source-properties.reWriteBatchedInserts=true
spring.jpa.properties.hibernate.jdbc.batch_size=50
spring.jpa.properties.hibernate.order_inserts=true
```

```sql
-- Índices de Cobertura para Acelerar la Detección de Duplicados en Procesamiento Batch
CREATE INDEX IF NOT EXISTS idx_lineaopex_prov_batch_lookup 
    ON presupuesto.lineaopex_proveedor (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor);
```

---

## 5. DTOs y Mapeo en Java 21 (Records Inmutables)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import com.fasterxml.jackson.annotation.JsonInclude;
import jakarta.validation.constraints.*;
import java.util.List;

/**
 * DTO para la respuesta de diagnóstico tras el parseo del archivo Excel.
 */
public record PrevalidacionBatchResponse(
    int totalFilas,
    int filasValidas,
    int filasInconsistentes,
    String archivoProcesado,
    List<FilaDiagnosticoDTO> diagnostico
) {}

/**
 * Detalle individual de cada fila analizada.
 */
public record FilaDiagnosticoDTO(
    int filaExcel,
    String promotor,
    Integer idPromotor,
    String lineaOpexOrigen,
    Integer idLineaOpexOrigen,
    String proveedor,
    Integer idProveedor,
    String lineaOpexProveedor,
    EstadoFila estadoValidacion,
    String observacion
) {
    public enum EstadoFila {
        VALIDO,
        ERROR
    }
}

/**
 * Request para la persistencia atómica definitiva de los registros conformes.
 */
public record ConfirmarLoteRequest(
    @NotEmpty(message = "El lote no puede estar vacío")
    List<@NotNull RegistroAprobadoDTO> registros
) {}

public record RegistroAprobadoDTO(
    @NotNull Integer idPromotor,
    @NotNull Integer idLineaOpexOrigen,
    @NotNull Integer idProveedor,
    @NotBlank @Size(max = 100) String lineaOpexProveedor
) {}

/**
 * Respuesta tras la ejecución exitosa de la inserción batch.
 */
public record LoteConfirmadoResponse(
    int filasInsertadas,
    String mensaje,
    java.time.Instant timestamp
) {}
```

---

## 6. Lógica de Servicio, Transaccionalidad y Motor Apache POI Streaming

El procesamiento de archivos utiliza arquitectura SAX streaming para evitar la sobrecarga de heap provocada por DOM/Workbook completo en hojas de cálculo extensas.

```java
package com.telefonica.masdespliegue.presupuesto.service.impl;

import com.telefonica.masdespliegue.presupuesto.dto.*;
import com.telefonica.masdespliegue.presupuesto.exception.*;
import com.telefonica.masdespliegue.presupuesto.repository.LineaOpexProveedorRepository;
import com.telefonica.masdespliegue.presupuesto.service.LineaOpexCargaMasivaService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.apache.poi.openxml4j.opc.OPCPackage;
import org.apache.poi.xssf.eventusermodel.XSSFReader;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.io.InputStream;
import java.sql.Timestamp;
import java.time.Instant;
import java.util.*;

@Slf4j
@Service
@RequiredArgsConstructor
public class LineaOpexCargaMasivaServiceImpl implements LineaOpexCargaMasivaService {

    private final LineaOpexProveedorRepository repository;
    private final JdbcTemplate jdbcTemplate;

    @Override
    public PrevalidacionBatchResponse analizarArchivoExcel(MultipartFile file, String username) {
        log.info("Iniciando análisis streaming de archivo: {} por usuario: {}", file.getOriginalFilename(), username);
        
        validarExtension(file);

        List<FilaDiagnosticoDTO> diagnostico = new ArrayList<>();
        int validas = 0;
        int errores = 0;

        try (InputStream is = file.getInputStream(); OPCPackage pkg = OPCPackage.open(is)) {
            XSSFReader reader = new XSSFReader(pkg);
            // Procesamiento streaming celda a celda vía SheetHandler SAX...
            // Cada fila es cotejada en memoria y contra base de datos
            // Evaluando: existencia de catálogos y unicidad previa (existsByCuadrupla)
        } catch (Exception ex) {
            log.error("Error al procesar el archivo Excel", ex);
            throw new FileProcessingException("MSG-MAS-PRV-016", "Error al procesar la estructura del archivo Excel.");
        }

        return new PrevalidacionBatchResponse(diagnostico.size(), validas, errores, file.getOriginalFilename(), diagnostico);
    }

    @Override
    @Transactional(isolation = Isolation.READ_COMMITTED)
    public LoteConfirmadoResponse persistirLoteBatch(ConfirmarLoteRequest request, String username) {
        log.info("Iniciando persistencia batch atómica de {} registros por usuario: {}", 
                request.registros().size(), username);

        String sql = """
            INSERT INTO presupuesto.lineaopex_proveedor 
            (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor, estado, usuario_registro, fecha_registro)
            VALUES (?, ?, ?, ?, 1, ?, ?)
            ON CONFLICT (id_promotor, id_lineaopex_origen, id_proveedor, lineaopex_proveedor) DO NOTHING
        """;

        Timestamp now = Timestamp.from(Instant.now());

        int[][] result = jdbcTemplate.batchUpdate(
            sql,
            request.registros(),
            50, // Batch size
            (ps, reg) -> {
                ps.setInt(1, reg.idPromotor());
                ps.setInt(2, reg.idLineaOpexOrigen());
                ps.setInt(3, reg.idProveedor());
                ps.setString(4, reg.lineaOpexProveedor().trim().toUpperCase());
                ps.setString(5, username);
                ps.setTimestamp(6, now);
            }
        );

        int totalInsertados = Arrays.stream(result).flatMapToInt(Arrays::stream).sum();
        log.info("Persistencia batch completada con éxito. Filas insertadas: {}", totalInsertados);

        return new LoteConfirmadoResponse(totalInsertados, "Carga masiva procesada exitosamente.", Instant.now());
    }

    private void validarExtension(MultipartFile file) {
        if (file == null || file.isEmpty()) {
            throw new BusinessValidationException("MSG-MAS-PRV-014", "Debe seleccionar un archivo para procesar.");
        }
        String filename = file.getOriginalFilename();
        if (filename == null || (!filename.endsWith(".xlsx") && !filename.endsWith(".xls"))) {
            throw new BusinessValidationException("MSG-MAS-PRV-015", "Sólo puede subir archivos de tipo excel (.xls , .xlsx).");
        }
    }
}
```

---

## 7. Seguridad, Autorización y RBAC

* **Anotación de Control:** `@PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex_proveedor:import')")` en todos los endpoints de carga masiva.
* **Roles RBAC:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Protección contra DoS de Memoria:**
  * Configuración estricta en `application.yml`:
    ```yaml
    spring:
      servlet:
        multipart:
          max-file-size: 10MB
          max-request-size: 12MB
    ```
  * Uso de SAX Streaming (`XSSFReader`) para procesar archivos sin cargar el grafo DOM completo en memoria.

---

## 8. Observabilidad, Métricas y Trazabilidad

* **Métricas Micrometer:**
  * `presupuesto.lineaopex.batch.upload.count`: Contador de ejecuciones de carga masiva.
  * `presupuesto.lineaopex.batch.rows.valid`: Contador de registros conformes validados.
  * `presupuesto.lineaopex.batch.rows.invalid`: Contador de inconsistencias detectadas.
  * `presupuesto.lineaopex.batch.execution.time`: Temporizador de duración del proceso batch.
* **Logs Estructurados JSON (Ejemplo):**
```json
{
  "timestamp": "2026-11-11T18:47:15.300Z",
  "level": "INFO",
  "service": "ms-obras-mas-despliegue",
  "traceId": "fa7c89b012345678",
  "logger": "c.t.m.p.s.i.LineaOpexCargaMasivaServiceImpl",
  "message": "Persistencia batch completada con éxito. Filas insertadas: 15",
  "user": "calvarado",
  "filasProcesadas": 15
}
```

---

## 9. Estrategia de Testing

| Tipo de Prueba | Framework / Herramienta | Enfoque y Cobertura |
|---|---|---|
| **Unitarias (Parser)** | JUnit 5 + Apache POI | Parseo de libros Excel válidos, libros con celdas vacías y libros con cabeceras alteradas. |
| **Integración (Web)** | MockMvc + Multipart | Validación de endpoints de descarga binaria, subida de multipart y rechazo de tipos MIME incorrectos. |
| **Persistencia (Batch)** | Testcontainers PostgreSQL | Verificación de inserción por lotes con `batchUpdate`, consistencia atómica y constraint de unicidad. |
| **E2E / Componente** | Cucumber + WebTestClient | Ejecución de los escenarios BDD de descarga, análisis de errores y persistencia definitiva. |

---

## 10. Matriz de Cumplimiento de Lineamientos CoE

| Lineamiento CoE | Directiva Aplicada | Estado Cumplimiento |
|---|---|:---:|
| **Gobierno API** | Endpoints REST semánticos (`/carga-masiva/procesar`, `/confirmar`), multipart estandarizado y ProblemDetails. | ✅ Cumple |
| **Seguridad** | Límite estricto de subida (10 MB), validación de scopes OAuth2 y sanitización de inputs Excel. | ✅ Cumple |
| **Arquitectura Cloud** | Procesamiento streaming de archivos SAX para control de huella de memoria en contenedores ECS/Fargate. | ✅ Cumple |
| **FastData / Batch** | Persistencia optimizada con `reWriteBatchedInserts=true` y lotes de 50 registros por round-trip a la BD. | ✅ Cumple |
| **Observabilidad** | Métricas de volumen batch, trazabilidad distribuida y logs estructurados. | ✅ Cumple |

