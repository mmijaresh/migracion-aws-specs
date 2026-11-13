---
id: HU-MAS-051
title: "Especificación Técnica: Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel"
domain: mas_despliegue
status: Generated
last_updated: "2026-11-11"
---

# HU-MAS-051 -- Especificación Técnica: Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel

> **Audiencia:** Arquitectos Cloud, Desarrolladores Backend (Java 21 / Spring Boot 3), Desarrolladores Frontend (Angular 18+), Especialistas DevSecOps e Ingenieros Cloud AWS.  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `presupuesto`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-PRE-BOLSA-PEP`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bolsa_pep.md)  
> **Ruta Legacy de Referencia:** `/getBoPep` (Permiso: `320`) $\longrightarrow$ `/presupuesto/importBolsaPep`

---

## 1. Alcance General y Propósito Técnico del Microservicio

El componente técnico implementa el servicio REST y pipeline de procesamiento batch para la importación masiva de **Bolsas Presupuestales PEP** vinculadas a inversiones **CAPEX** en Más Despliegue mediante archivos de hoja de cálculo Excel (`.xlsx` / `.xls`). Provee dos capacidades principales:

1. **Generación Dinámica de Plantilla Oficial:** Expone un endpoint `GET` que genera y transmite un archivo binario `.xlsx` estructurado con cabeceras normalizadas y validadores de datos.
2. **Parser y Validador Batch en Memoria (Apache POI):** Procesa archivos multipart de hasta 5 MB (máximo 5,000 filas) utilizando un enfoque de lectura eficiente en memoria, comparando cada fila contra catálogos cacheados de Subproyectos, Fases, Estaciones y Tipos de PEP ($O(1)$ lookup).
3. **Validación Algorítmica de Fechas y Vigencia:** Valida que cada fecha de programación cumpla con el estándar ISO-8601 (`YYYY-MM-DD`) y que su vigencia sea estrictamente futura respecto a `LocalDate.now()` conforme a `RN-MAS-016`.
4. **Principio Transaccional All-or-Nothing:** Si se detecta al menos un error en cualquier fila del archivo, la transacción se aborta de forma inmediata sin insertar ningún registro en base de datos, retornando la estructura de inconsistencias detallada (HTTP 422 Unprocessable Entity).
5. **Persistencia Batch de Alto Rendimiento:** Si el lote es 100% conforme, persiste las entidades en `bolsa_pep` mediante `JdbcTemplate.batchUpdate` en bloques de 100 registros con nivel de aislamiento `@Transactional(isolation = Isolation.READ_COMMITTED)`.

```mermaid
flowchart TD
    Client["Angular 18+ Frontend<br>(mdlImportacionBolsaPep)"] -->|POST /importar-masivo (MultipartFile)| APIGW["Amazon API Gateway / Ingress"]
    APIGW -->|Validación JWT & Scope| MS["ms-obras-mas-despliegue<br>(Spring Boot 3.3 / Java 21)"]
    
    subgraph BatchEngine ["Motor de Procesamiento Batch (Apache POI)"]
        MS -->|1. Stream Excel Workbook| Parser["ExcelBatchParserService"]
        Parser -->|2. Cargar Mapas en Memoria| Cache["CatalogoCacheService (Subproyectos, Fases, Estaciones)"]
        Parser -->|3. Iterar Filas y Validar Reglas| ValEngine{"¿Errores en Filas?"}
        ValEngine -- ">= 1 Error" --> ErrorCollector["Recolectar Inconsistencias (List<InconsistenciaFilaDto>)"]
        ValEngine -- "0 Errores" --> BatchPersist["4. Ejecutar Batch Insert JDBC (bolsa_pep)"]
    end
    
    ErrorCollector -->|HTTP 422 Unprocessable Entity| Client
    BatchPersist -->|Commit Transaccional| DBWriter[("Amazon Aurora PostgreSQL 15+<br>(Writer Node)")]
    BatchPersist -->|HTTP 201 Created (MSG-MAS-SUC-051)| Client
```

### Matriz de Componentes Tecnológicos
| Capa / Subsistema | Tecnología Seleccionada | Justificación / Estándar CoE |
|---|---|---|
| **Frontend** | Angular 18+ (LTS) / File Uploader Reactive | Carga multipart controlada, barra de progreso y tabla reactiva de inconsistencias. |
| **Backend Framework** | Spring Boot 3.3.x / Java 21 LTS | Microservicio reactivo/asíncrono con Virtual Threads (`Loom`) y Apache POI 5.2+. |
| **Parser Excel** | Apache POI / Streaming XSSF | Procesamiento seguro de hojas de cálculo evitando problemas de consumo de memoria heap (OOM). |
| **Persistencia Relacional** | Spring Data JDBC / PostgreSQL 15+ (Aurora) | `batchUpdate` optimizado para inserción en bloque reduciendo viajes de red (round-trips). |
| **Seguridad & OAuth2** | Spring Security 6.3 / AWS Cognito | Validación estricta de Bearer JWT y control de scopes de importación presupuestal. |

---

## 2. Seguridad, Perfilamiento RBAC y Contratos OAuth2

### 2.1 Contrato de Autorización y Scopes
* **Scope OAuth2 Requerido:** `mas_despliegue:presupuesto:bolsa_pep:import`
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`
* **Regla de Filtrado ABAC:** El usuario debe poseer el claim de contexto `custom:segmento == "MAS_DESPLIEGUE"` y `custom:tipo_financiamiento == "CAPEX"`.

### 2.2 Configuración Spring Security 6.3 (SecurityFilterChain)
```java
@Bean
public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
    return http
        .csrf(AbstractHttpConfigurer::disable)
        .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(HttpMethod.GET, "/api/v1/mas-despliegue/presupuesto/bolsas-pep/plantilla-excel")
                .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:import")
            .requestMatchers(HttpMethod.POST, "/api/v1/mas-despliegue/presupuesto/bolsas-pep/importar-masivo")
                .hasAuthority("SCOPE_mas_despliegue:presupuesto:bolsa_pep:import")
            .anyRequest().authenticated()
        )
        .oauth2ResourceServer(oauth2 -> oauth2.jwt(Customizer.withDefaults()))
        .build();
}
```

---

## 3. Contratos REST y Especificación OpenAPI 3.0

### 3.1 Endpoint 1: Descarga de Plantilla Oficial
* **Método y Ruta:** `GET /api/v1/mas-despliegue/presupuesto/bolsas-pep/plantilla-excel`
* **Produce:** `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
* **Headers de Respuesta:** `Content-Disposition: attachment; filename="formato_import_bolsa_pep.xlsx"`
* **Respuestas:**
  * `200 OK`: Archivo binario con encabezados `SUBPROYECTO`, `FASE`, `ESTACION`, `PEP1`, `FECHA_PROGRAMACION`, `TIPO_PEP`.
  * `401 Unauthorized` / `403 Forbidden`.

### 3.2 Endpoint 2: Importación Batch Multipart
* **Método y Ruta:** `POST /api/v1/mas-despliegue/presupuesto/bolsas-pep/importar-masivo`
* **Consumes:** `multipart/form-data`
* **Parámetros:**
  * `file`: `MultipartFile` (Obligatorio, máx. 5 MB, extensiones permitidas: `.xlsx`, `.xls`).
* **Respuestas:**
  * `201 Created`: Lote íntegramente persistido.
  * `422 Unprocessable Entity`: Errores de validación de negocio en una o más filas.
  * `400 Bad Request`: Archivo corrupto o ausencia de archivo.

### 3.3 Especificación OpenAPI 3.0 (YAML)
```yaml
openapi: 3.0.3
info:
  title: API de Importación Masiva de Bolsas PEP CAPEX - Más Despliegue
  version: 1.0.0
  description: Servicio de carga batch de asignaciones presupuestales PEP mediante hojas Excel.
paths:
  /api/v1/mas-despliegue/presupuesto/bolsas-pep/plantilla-excel:
    get:
      summary: Descarga de plantilla Excel estructurada
      operationId: descargarPlantillaExcelBolsaPep
      responses:
        '200':
          description: Plantilla Excel binaria generada exitosamente.
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '403':
          description: Scope insuficiente.
  /api/v1/mas-despliegue/presupuesto/bolsas-pep/importar-masivo:
    post:
      summary: Carga y procesamiento batch de archivo Excel con bolsas PEP
      operationId: importarBolsasPepBatch
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required:
                - file
              properties:
                file:
                  type: string
                  format: binary
                  description: Archivo Excel .xlsx o .xls con registros de bolsas PEP.
      responses:
        '201':
          description: Archivo procesado e inserción masiva concluida exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ImportBolsaPepResponseDto'
        '422':
          description: Inconsistencias de catálogo, fechas o duplicidad encontradas en el lote.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/BatchValidationErrorResponseDto'
        '400':
          description: Archivo inválido o ausente.
components:
  schemas:
    ImportBolsaPepResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-SUC-051
        mensaje:
          type: string
          example: El archivo fue procesado exitosamente. Se insertaron 50 nuevas bolsas PEP.
        totalInsertados:
          type: integer
          example: 50
        timestamp:
          type: string
          format: date-time
    BatchValidationErrorResponseDto:
      type: object
      properties:
        codigoMensaje:
          type: string
          example: MSG-MAS-PEP-ERR
        mensaje:
          type: string
          example: Se detectaron inconsistencias en el archivo. No se insertó ningún registro.
        totalErrores:
          type: integer
          example: 3
        inconsistencias:
          type: array
          items:
            $ref: '#/components/schemas/InconsistenciaFilaDto'
    InconsistenciaFilaDto:
      type: object
      properties:
        fila:
          type: integer
          example: 18
        campo:
          type: string
          example: SUBPROYECTO
        valorIngresado:
          type: string
          example: SUBP_INEXISTENTE
        codigoError:
          type: string
          example: MSG-MAS-PEP-005
        mensajeError:
          type: string
          example: No existe el subproyecto: SUBP_INEXISTENTE en nuestro catalogo.
```

---

## 4. DTOs y Modelos de Dominio (Java 21 Records)

```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;

public final class BolsaPepBatchDto {

    public record FilaExcelBolsaPepDto(
        int numeroFila,
        String subproyectoDesc,
        String faseDesc,
        String estacionDesc,
        String pep1,
        LocalDate fechaProgramacion,
        String tipoPepDesc,
        Integer idSubproyecto,
        Integer idFase,
        Integer idEstacion,
        Integer tipoPepId
    ) {}

    public record InconsistenciaFilaDto(
        int fila,
        String campo,
        String valorIngresado,
        String codigoError,
        String mensajeError
    ) {}

    public record BatchValidationErrorResponseDto(
        String codigoMensaje,
        String mensaje,
        int totalErrores,
        List<InconsistenciaFilaDto> inconsistencias,
        LocalDateTime timestamp
    ) {}

    public record ImportBolsaPepResponseDto(
        String codigoMensaje,
        String mensaje,
        int totalInsertados,
        LocalDateTime timestamp
    ) {}
}
```

---

## 5. Lógica Transaccional, Algoritmo de Negocio y Reglas Técnicas

### 5.1 Servicio de Parsing y Validación Batch (Apache POI)
```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.presupuesto.dto.BolsaPepBatchDto.*;
import org.apache.poi.ss.usermodel.*;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.InputStream;
import java.time.LocalDate;
import java.time.ZoneId;
import java.util.*;

@Service
public class ExcelBatchParserService {

    private final CatalogoCacheService catalogoCache;

    public ExcelBatchParserService(CatalogoCacheService catalogoCache) {
        this.catalogoCache = catalogoCache;
    }

    public ParseResult parseAndValidate(MultipartFile file) throws Exception {
        List<FilaExcelBolsaPepDto> filasConformes = new ArrayList<>();
        List<InconsistenciaFilaDto> inconsistencias = new ArrayList<>();

        Map<String, Integer> mapSubproyectos = catalogoCache.getSubproyectosMap();
        Map<String, Integer> mapFases = catalogoCache.getFasesMap();
        Map<String, Integer> mapEstaciones = catalogoCache.getEstacionesMap();
        Map<String, Integer> mapTiposPep = Map.of("MAT", 1, "MO", 2, "MAT Y MO", 3);

        Set<String> combinatoriasEnArchivo = new HashSet<>();

        try (InputStream is = file.getInputStream(); Workbook workbook = WorkbookFactory.create(is)) {
            Sheet sheet = workbook.getSheetAt(0);
            int lastRowNum = sheet.getLastRowNum();

            for (int r = 1; r <= lastRowNum; r++) { // Fila 0 es cabecera
                Row row = sheet.getRow(r);
                if (row == null || isRowEmpty(row)) continue;

                int numFila = r + 1;
                String subproyecto = getCellStringValue(row.getCell(0));
                String fase = getCellStringValue(row.getCell(1));
                String estacion = getCellStringValue(row.getCell(2));
                String pep1 = getCellStringValue(row.getCell(3));
                LocalDate fechaProg = getCellDateValue(row.getCell(4));
                String tipoPep = getCellStringValue(row.getCell(5));

                // 1. Validar Catálogo Subproyecto
                Integer idSubproyecto = mapSubproyectos.get(subproyecto.trim().toUpperCase());
                if (idSubproyecto == null) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "SUBPROYECTO", subproyecto,
                        "MSG-MAS-PEP-005", "No existe el subproyecto: " + subproyecto + " en nuestro catalogo."));
                }

                // 2. Validar Catálogo Fase
                Integer idFase = mapFases.get(fase.trim().toUpperCase());
                if (idFase == null) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "FASE", fase,
                        "MSG-MAS-PEP-006", "No existe la fase: " + fase + " en nuestro catalogo."));
                }

                // 3. Validar Catálogo Estación
                Integer idEstacion = mapEstaciones.get(estacion.trim().toUpperCase());
                if (idEstacion == null) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "ESTACION", estacion,
                        "MSG-MAS-PEP-007", "No existe la estación: " + estacion + " en nuestro catalogo."));
                }

                // 4. Validar Catálogo Tipo PEP
                Integer tipoPepId = mapTiposPep.get(tipoPep.trim().toUpperCase());
                if (tipoPepId == null) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "TIPO_PEP", tipoPep,
                        "MSG-MAS-PEP-008", "No existe el tipo de PEP: " + tipoPep + " en nuestro catalogo."));
                }

                // 5. Validar Fecha de Programación
                if (fechaProg == null || !fechaProg.isAfter(LocalDate.now())) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "FECHA_PROGRAMACION",
                        fechaProg != null ? fechaProg.toString() : "NULL",
                        "MSG-MAS-PEP-004", "Fecha incorrecta en la fila " + numFila + "."));
                }

                // 6. Validar Duplicidad dentro del mismo archivo
                String combinatoriaKey = pep1 + "|" + idSubproyecto + "|" + idFase + "|" + idEstacion;
                if (!combinatoriasEnArchivo.add(combinatoriaKey)) {
                    inconsistencias.add(new InconsistenciaFilaDto(numFila, "PEP1", pep1,
                        "MSG-MAS-PEP-009", "La combinación de Bolsa PEP, Subproyecto, Fase y Estación se encuentra duplicada en el archivo."));
                }

                if (inconsistencias.isEmpty()) {
                    filasConformes.add(new FilaExcelBolsaPepDto(numFila, subproyecto, fase, estacion, pep1,
                        fechaProg, tipoPep, idSubproyecto, idFase, idEstacion, tipoPepId));
                }
            }
        }

        return new ParseResult(filasConformes, inconsistencias);
    }

    public record ParseResult(List<FilaExcelBolsaPepDto> filasValidas, List<InconsistenciaFilaDto> inconsistencias) {}

    private boolean isRowEmpty(Row row) {
        for (int c = row.getFirstCellNum(); c < row.getLastCellNum(); c++) {
            Cell cell = row.getCell(c);
            if (cell != null && cell.getCellType() != CellType.BLANK) return false;
        }
        return true;
    }

    private String getCellStringValue(Cell cell) {
        if (cell == null) return "";
        return switch (cell.getCellType()) {
            case STRING -> cell.getStringCellValue().trim();
            case NUMERIC -> String.valueOf((long) cell.getNumericCellValue());
            default -> "";
        };
    }

    private LocalDate getCellDateValue(Cell cell) {
        if (cell == null) return null;
        if (cell.getCellType() == CellType.NUMERIC && DateUtil.isCellDateFormatted(cell)) {
            return cell.getDateCellValue().toInstant().atZone(ZoneId.systemDefault()).toLocalDate();
        }
        if (cell.getCellType() == CellType.STRING) {
            try { return LocalDate.parse(cell.getStringCellValue().trim()); } catch (Exception e) { return null; }
        }
        return null;
    }
}
```

### 5.2 Servicio Transaccional de Persistencia Batch
```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.presupuesto.dto.BolsaPepBatchDto.*;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Isolation;
import org.springframework.transaction.annotation.Transactional;

import java.sql.Date;
import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.List;

@Service
public class BolsaPepBatchService {

    private final JdbcTemplate jdbcTemplate;

    public BolsaPepBatchService(JdbcTemplate jdbcTemplate) {
        this.jdbcTemplate = jdbcTemplate;
    }

    @Transactional(isolation = Isolation.READ_COMMITTED, rollbackFor = Exception.class)
    public int persistirLoteBolsas(List<FilaExcelBolsaPepDto> filas, String username) {
        String sql = """
            INSERT INTO bolsa_pep (
                pep1, id_subproyecto, id_fase, id_estacion, tipo_pep,
                fecha_programacion, estado, fecha_registro, usuario_registro
            ) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?)
        """;

        Timestamp now = Timestamp.valueOf(LocalDateTime.now());

        int[][] result = jdbcTemplate.batchUpdate(
            sql,
            filas,
            100, // batch size
            (ps, fila) -> {
                ps.setString(1, fila.pep1());
                ps.setInt(2, fila.idSubproyecto());
                ps.setInt(3, fila.idFase());
                ps.setInt(4, fila.idEstacion());
                ps.setInt(5, fila.tipoPepId());
                ps.setDate(6, Date.valueOf(fila.fechaProgramacion()));
                ps.setTimestamp(7, now);
                ps.setString(8, username);
            }
        );

        // Registro de Auditoría Batch
        String sqlAudit = """
            INSERT INTO auditoria_bolsa_pep (
                accion, cantidad_registros, usuario, fecha, detalle
            ) VALUES ('IMPORT_BATCH_EXCEL', ?, ?, ?, 'Carga masiva de bolsas PEP vía archivo Excel')
        """;
        jdbcTemplate.update(sqlAudit, filas.size(), username, now);

        return filas.size();
    }
}
```

---

## 6. Modelo de Datos y Script DDL (PostgreSQL Aurora)

```sql
-- =============================================================================
-- DDL: Entidad bolsa_pep y Auditoría Batch
-- Motor: PostgreSQL 15+ (Amazon Aurora)
-- =============================================================================

CREATE TABLE IF NOT EXISTS bolsa_pep (
    id BIGSERIAL PRIMARY KEY,
    pep1 VARCHAR(50) NOT NULL,
    pep2 VARCHAR(50) NULL,
    id_subproyecto INTEGER NOT NULL,
    id_fase INTEGER NOT NULL,
    id_estacion INTEGER NOT NULL,
    tipo_pep SMALLINT NOT NULL DEFAULT 1, -- 1: MAT, 2: MO, 3: MAT Y MO
    fecha_programacion DATE NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1,   -- 1: ACTIVO, 2: INACTIVO
    fecha_registro TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    usuario_registro VARCHAR(50) NOT NULL,
    fecha_cancela TIMESTAMP NULL,
    usuario_cancela VARCHAR(50) NULL,
    CONSTRAINT fk_bolsa_subproyecto FOREIGN KEY (id_subproyecto) REFERENCES subproyecto(id),
    CONSTRAINT fk_bolsa_fase FOREIGN KEY (id_fase) REFERENCES fase(id),
    CONSTRAINT fk_bolsa_estacion FOREIGN KEY (id_estacion) REFERENCES estacion(id)
);

-- Índice único parcial para evitar combinatorias duplicadas en estado activo
CREATE UNIQUE INDEX IF NOT EXISTS uq_bolsa_pep_combinatoria 
ON bolsa_pep (pep1, id_subproyecto, id_fase, id_estacion) 
WHERE estado = 1;

-- Índice para optimizar consultas por filtros en consola
CREATE INDEX IF NOT EXISTS idx_bolsa_pep_lookup 
ON bolsa_pep (id_subproyecto, id_fase, estado);

-- Tabla de Auditoría Inmutable para Operaciones Batch
CREATE TABLE IF NOT EXISTS auditoria_bolsa_pep (
    id BIGSERIAL PRIMARY KEY,
    accion VARCHAR(50) NOT NULL,
    cantidad_registros INTEGER NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    fecha TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    detalle TEXT NULL
);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Finanzas
    participant UI as Angular 18 (mdlImportacionBolsaPep)
    participant APIGW as AWS API Gateway (Cognito)
    participant Ctrl as BolsaPepImportController
    participant Parser as ExcelBatchParserService (POI)
    participant Cache as CatalogoCacheService
    participant Service as BolsaPepBatchService
    participant DB as Aurora PostgreSQL (Writer)

    Operador->>UI: 1. Sube archivo "bolsas_2026.xlsx" y pulsa "Procesar Archivo"
    UI->>UI: 2. Valida extensión y tamaño (<= 5MB)
    UI->>APIGW: 3. POST /importar-masivo (FormData: file)
    APIGW->>APIGW: 4. Valida Bearer JWT y Scope mas_despliegue:presupuesto:bolsa_pep:import
    APIGW->>Ctrl: 5. Reenvía MultipartFile al microservicio
    Ctrl->>Parser: 6. parseAndValidate(file)
    Parser->>Cache: 7. Obtener catálogos en memoria (Subproyectos, Fases, Estaciones)
    
    loop Validación Fila por Fila (desde fila 2)
        Parser->>Parser: 8. Validar catálogo Subproyecto (PEP-005)
        Parser->>Parser: 9. Validar catálogo Fase (PEP-006)
        Parser->>Parser: 10. Validar catálogo Estación (PEP-007)
        Parser->>Parser: 11. Validar Tipo PEP (PEP-008)
        Parser->>Parser: 12. Validar fecha_programacion > hoy (PEP-004)
        Parser->>Parser: 13. Validar no colisión en lote (PEP-009)
    end

    alt Errores encontrados (inconsistencias > 0)
        Parser-->>Ctrl: 14. Retorna lista de InconsistenciaFilaDto
        Ctrl-->>APIGW: 15. HTTP 422 Unprocessable Entity (Detalle errores)
        APIGW-->>UI: 16. JSON con inconsistencias
        UI->>UI: 17. Renderiza tblResultadoValidacionBatch con filas observadas
    else Lote 100% Conforme
        Parser-->>Ctrl: 18. Retorna lista de FilaExcelBolsaPepDto
        Ctrl->>Service: 19. persistirLoteBolsas(filas, username)
        Service->>DB: 20. BEGIN TRANSACTION (READ_COMMITTED)
        Service->>DB: 21. batchUpdate INSERT INTO bolsa_pep (bloques de 100)
        Service->>DB: 22. INSERT INTO auditoria_bolsa_pep
        Service->>DB: 23. COMMIT TRANSACTION
        Service-->>Ctrl: 24. Retorna cantidad de registros insertados
        Ctrl-->>APIGW: 25. HTTP 201 Created (MSG-MAS-SUC-051)
        APIGW-->>UI: 26. Respuesta exitosa JSON
        UI->>UI: 27. Cierra modal y refresca grilla principal
        UI->>Operador: 28. Notificación flotante verde de confirmación
    end
```

---

## 8. Estrategia de Testing (Unitario y BDD/Gherkin)

### 8.1 Prueba Unitaria con Mockito y Apache POI (JUnit 5)
```java
@ExtendWith(MockitoExtension.class)
class ExcelBatchParserServiceTest {

    @Mock
    private CatalogoCacheService catalogoCache;

    @InjectMocks
    private ExcelBatchParserService parserService;

    @Test
    @DisplayName("Debe rechazar el lote si una fila contiene un subproyecto inexistente")
    void testRechazoPorSubproyectoInexistente() throws Exception {
        when(catalogoCache.getSubproyectosMap()).thenReturn(Map.of("FTTH_LIMA", 101));
        when(catalogoCache.getFasesMap()).thenReturn(Map.of("FASE 2026", 201));
        when(catalogoCache.getEstacionesMap()).thenReturn(Map.of("EST_CENTRAL", 301));

        MockMultipartFile file = new MockMultipartFile(
            "file", "test.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            crearExcelPrueba("SUBP_NO_EXISTE", "FASE 2026", "EST_CENTRAL", "PEP1-999", LocalDate.now().plusDays(30), "MO")
        );

        var result = parserService.parseAndValidate(file);

        assertFalse(result.inconsistencias().isEmpty());
        assertEquals("MSG-MAS-PEP-005", result.inconsistencias().get(0).codigoError());
        assertEquals(0, result.filasValidas().size());
    }
}
```

---

## 9. Observabilidad, Métricas y Trazabilidad Distribuida

* **Métricas Prometheus (Micrometer):**
  * `presupuesto_bolsa_pep_imported_total{segmento="MAS_DESPLIEGUE",status="SUCCESS|REJECTED"}`: Contador de importaciones batch ejecutadas.
  * `presupuesto_bolsa_pep_batch_rows_count`: Histograma de filas procesadas por lote.
  * `presupuesto_bolsa_pep_import_duration_seconds`: Tiempo total de parsing, validación y persistencia batch.
* **Logging Estructurado (JSON via Logback / CloudWatch):**
  * `INFO`: Inicio de procesamiento batch con nombre de archivo y peso en KB.
  * `WARN`: Rechazo de lote con desglose de cantidad de filas observadas y códigos de error (`MSG-MAS-PEP-005`, etc.).
  * `INFO`: Persistencia exitosa indicando `totalInsertados`, `usuario` y `durationMs`.
* **Distributed Tracing (AWS X-Ray / OpenTelemetry):** Propagación del encabezado `X-Amzn-Trace-Id` o `traceparent` desde API Gateway a través de los métodos de servicio.

---

## 10. Matriz de Trazabilidad Técnica

| Componente Técnico | Responsabilidad | Entrada / Parámetro | Salida / Efecto Colateral | Regla / Mensaje |
|---|---|---|---|---|
| `BolsaPepImportController` | Exposición REST y control HTTP | `MultipartFile file` | HTTP 201 / HTTP 422 | `RN-GLO-002` |
| `ExcelBatchParserService` | Parsing de hoja Excel y validación | Hoja de cálculo binaria | `ParseResult` (filas o errores) | `RN-MAS-010`, `RN-MAS-016` |
| `CatalogoCacheService` | Caché en memoria de maestros | Consultas DB iniciales | Mapas ID/Descripción ($O(1)$) | Catálogos Maestros |
| `BolsaPepBatchService` | Inserción en lote `JdbcTemplate` | `List<FilaExcelBolsaPepDto>` | Registros en `bolsa_pep` | `RN-MAS-013`, `RN-GLO-001` |
| `tblResultadoValidacionBatch` | Renderizado UI de inconsistencias | `List<InconsistenciaFilaDto>` | Visualización de filas con error | `MSG-MAS-PEP-004`..`009` |

