# Especificación Técnica: HU-MAS-063 - Importación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel

## 1. Identificación y Metadatos Técnicos
- **Código de Historia:** HU-MAS-063
- **Título Técnico:** Implementación de Endpoints REST para Validación y Procesamiento Masivo de Enlaces Subproyecto - Línea OPEX vía Archivo Excel
- **Microservicio Target:** `ms-obras-mas-despliegue` (Puerto 8084)
- **Bounded Context:** `presupuesto` (Subdominio: Finanzas OPEX y Enlaces de Subproyecto)
- **Stack Tecnológico:** Java 21 LTS, Spring Boot 3.3.x, Spring Data JPA, Hibernate 6, Apache POI 5.2.x (Streaming SXSSF / SAX event parser), PostgreSQL 16 (Amazon Aurora Serverless v2), Flyway Migration, OpenAPI 3.0.
- **Protocolo de Comunicación:** REST sincrónico sobre HTTPS (Multipart/form-data para carga y JSON para confirmación).
- **Endpoints Principales:**
  - `GET /presupuesto/subproyectos-lineas/plantilla`: Descarga de archivo de plantilla estructurado.
  - `POST /presupuesto/subproyectos-lineas/validar-excel`: Carga y diagnóstico analítico fila a fila (sin persistencia).
  - `POST /presupuesto/subproyectos-lineas/importar`: Persistencia batch atómica de las filas confirmadas.
- **Operación Legacy Equivalente:** `/linea-opex/subproyecto/import` (PHP / CodeIgniter).

---

## 2. Arquitectura de Integración y Diagrama de Secuencia E2E

### 2.1 Flujo de Ejecución Técnica E2E
El flujo consta de una fase analítica de validación previa (Dry-Run) y una fase transaccional de confirmación batch:
1. El cliente envía el archivo `.xlsx` vía `multipart/form-data` al endpoint de validación.
2. El servicio procesa el archivo mediante streaming de bajo consumo de memoria (Apache POI Streaming / Event Parser), extrayendo filas y validando estructura y tipos.
3. Se resuelven los identificadores técnicos consultando los catálogos en caché o consultas optimizadas in-memory (`subproyecto`, `linea_opex_fase`, `combinatoria_contable_opex`).
4. Se verifica la regla `RN-MAS-010` (clasificación OPEX) y `RN-MAS-022` (unicidad contra registros activos en `subproyecto_lineaopex_combinatoria`).
5. Se retorna el consolidado con diagnósticos y contadores de balance al frontend.
6. El usuario confirma y el frontend invoca el endpoint de importación enviando el lote validado; el microservicio ejecuta un `batch insert` con JDBC / JPA (`spring.jpa.properties.hibernate.jdbc.batch_size=50`) con auditoría inmutable (`RN-GLO-001`).

### 2.2 Diagrama de Secuencia Mermaid

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 Analista GETEC / Finanzas
    participant FE as 🖥️ Frontend (Angular 18+)
    participant AGW as 🌐 AWS API Gateway / Kong
    participant MS as ⚙️ ms-obras-mas-despliegue
    participant DB as 🗄️ Aurora PostgreSQL

    User->>FE: Carga archivo .xlsx en modal
    User->>FE: Clic en "Procesar y Analizar Archivo"
    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas/validar-excel (Multipart, Bearer JWT)
    AGW->>AGW: Valida token y scope 'mas_despliegue:presupuesto:subproyecto_linea:import'
    AGW->>MS: Enruta archivo para validación

    MS->>MS: Parsea hoja Excel mediante Apache POI Streaming
    MS->>DB: Consultar catálogos maestros y relaciones activas existentes
    DB-->>MS: Retorna entidades maestras y relaciones vigentes

    loop Validación fila por fila
        MS->>MS: Verifica existencia y condición OPEX (RN-MAS-010)
        MS->>MS: Verifica no-duplicidad de relación (RN-MAS-022)
        MS->>MS: Asigna clasificación: APTO / RECHAZADO / DUPLICADO
    end

    MS-->>AGW: HTTP 200 OK (ResumenValidacionLoteResponse)
    AGW-->>FE: HTTP 200 OK
    FE->>FE: Renderiza grilla de diagnóstico y balance general

    User->>FE: Clic en "Confirmar Importación"
    FE->>AGW: POST /api/v1/presupuesto/subproyectos-lineas/importar (Payload Lote Aprobado)
    AGW->>MS: Ejecuta persistencia batch

    MS->>DB: INSERT INTO subproyecto_lineaopex_combinatoria VALUES (...) [JDBC Batch]
    DB-->>MS: Confirmación de N filas insertadas
    MS-->>AGW: HTTP 201 Created (MSG-MAS-SUC-063)
    AGW-->>FE: HTTP 201 Created
    FE->>FE: Cierra modal y refresca grilla HU-MAS-061
    FE-->>User: Despliega Toast oficial de éxito
```

---

## 3. Contratos de Interfaz OpenAPI 3.0

```yaml
openapi: 3.0.3
info:
  title: API de Importación Masiva de Enlaces Subproyecto - Línea OPEX
  version: 1.0.0
  description: Microservicio ms-obras-mas-despliegue - Endpoints para validación y procesamiento masivo de relaciones presupuestarias vía Excel.
paths:
  /presupuesto/subproyectos-lineas/plantilla:
    get:
      summary: Descargar plantilla oficial Excel estructurada
      operationId: descargarPlantillaEnlacesOpex
      tags:
        - Presupuesto OPEX - Importación
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:subproyecto_linea:import
      responses:
        '200':
          description: Archivo Excel plantilla generado exitosamente.
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary

  /presupuesto/subproyectos-lineas/validar-excel:
    post:
      summary: Validar y previsualizar archivo Excel con enlaces de subproyectos (Dry-Run)
      operationId: validarArchivoExcelEnlaces
      tags:
        - Presupuesto OPEX - Importación
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:subproyecto_linea:import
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
                  description: Archivo Excel (.xlsx) con tamaño máximo de 10 MB.
      responses:
        '200':
          description: Diagnóstico y previsualización analítica del lote procesado.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResumenValidacionLoteResponse'
        '400':
          description: Archivo inválido o sin cabeceras oficiales (MSG-MAS-ERR-063).
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

  /presupuesto/subproyectos-lineas/importar:
    post:
      summary: Confirmar e insertar por lotes las filas aptas del archivo Excel
      operationId: importarLoteEnlacesOpex
      tags:
        - Presupuesto OPEX - Importación
      security:
        - BearerAuth:
            - mas_despliegue:presupuesto:subproyecto_linea:import
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmacionImportacionRequest'
      responses:
        '201':
          description: Inserción batch completada exitosamente.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ConfirmacionImportacionResponse'
        '409':
          description: Conflicto de concurrencia o inserción duplicada detectada.
          content:
            application/problem+json:
              schema:
                $ref: '#/components/schemas/ProblemDetail'

components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    ResumenValidacionLoteResponse:
      type: object
      properties:
        totalFilas:
          type: integer
          example: 15
        totalAptas:
          type: integer
          example: 11
        totalDuplicadas:
          type: integer
          example: 2
        totalRechazadas:
          type: integer
          example: 2
        filas:
          type: array
          items:
            $ref: '#/components/schemas/FilaDiagnosticoDto'

    FilaDiagnosticoDto:
      type: object
      properties:
        nroFila:
          type: integer
          example: 2
        subproyecto:
          type: string
          example: 'SUB-MANT-FO-2024'
        lineaOpex:
          type: string
          example: 'Mantenimiento Preventivo Fibra'
        fase:
          type: string
          example: '2024'
        combinatoria:
          type: string
          example: 'CTA: 651010 | CECO: CECO-LIM-NTE | PEP: PEP-MANT-001'
        diagnostico:
          type: string
          example: 'Validación correcta'
        estado:
          type: string
          enum: [APTO, DUPLICADO, RECHAZADO]
          example: 'APTO'
        idSubProyecto:
          type: integer
          format: int64
          example: 101
        idLineaOpexFase:
          type: integer
          format: int64
          example: 201
        idCombinatoria:
          type: integer
          format: int64
          example: 301

    ConfirmacionImportacionRequest:
      type: object
      required:
        - itemsParaInsertar
      properties:
        itemsParaInsertar:
          type: array
          items:
            type: object
            required:
              - idSubProyecto
              - idLineaOpexFase
              - idCombinatoria
            properties:
              idSubProyecto:
                type: integer
                format: int64
                example: 101
              idLineaOpexFase:
                type: integer
                format: int64
                example: 201
              idCombinatoria:
                type: integer
                format: int64
                example: 301

    ConfirmacionImportacionResponse:
      type: object
      properties:
        totalInsertados:
          type: integer
          example: 11
        mensaje:
          type: string
          example: 'Se importaron exitosamente 11 configuraciones de subproyecto y línea OPEX.'
        fechaProcesamiento:
          type: string
          format: date-time
          example: '2026-11-11T17:45:00Z'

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
          example: 'https://api.telefonica.com/errors/bad-request'
        title:
          type: string
          example: 'Bad Request'
        status:
          type: integer
          example: 400
        detail:
          type: string
          example: 'El archivo cargado no contiene registros válidos o no cumple con el formato estructurado requerido.'
        instance:
          type: string
          example: '/api/v1/presupuesto/subproyectos-lineas/validar-excel'
```

---

## 4. Modelos de Dominio y Persistencia (DDL y JPA)

### 4.1 Entidad JPA y Mapeo de Base de Datos
La persistencia batch impacta directamente en la tabla física `subproyecto_lineaopex_combinatoria` gobernada por el índice único condicional:

```sql
-- Índice condicional único que previene inserciones concurrentes duplicadas
CREATE UNIQUE INDEX IF NOT EXISTS uq_subproyecto_linea_comb_activo
    ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_linea_opex_fase, id_combinatoria)
    WHERE estado = 1;
```

---

## 5. Lógica de Aplicación y Servicios (Spring Boot 3 / Java 21)

### 5.1 DTOs en Java 21 Records
```java
package com.telefonica.masdespliegue.presupuesto.application.dto;

import java.time.Instant;
import java.util.List;

public final class ImportacionSubproyectoLineaDto {

    public enum EstadoFila {
        APTO, DUPLICADO, RECHAZADO
    }

    public record FilaDiagnosticoDto(
        int nroFila,
        String subproyecto,
        String lineaOpex,
        String fase,
        String combinatoria,
        String diagnostico,
        EstadoFila estado,
        Long idSubProyecto,
        Long idLineaOpexFase,
        Long idCombinatoria
    ) {}

    public record ResumenValidacionLoteResponse(
        int totalFilas,
        int totalAptas,
        int totalDuplicadas,
        int totalRechazadas,
        List<FilaDiagnosticoDto> filas
    ) {}

    public record ItemImportacionRequest(
        Long idSubProyecto,
        Long idLineaOpexFase,
        Long idCombinatoria
    ) {}

    public record ConfirmacionImportacionRequest(
        List<ItemImportacionRequest> itemsParaInsertar
    ) {}

    public record ConfirmacionImportacionResponse(
        int totalInsertados,
        String mensaje,
        Instant fechaProcesamiento
    ) {}
}
```

### 5.2 Servicio de Parsing y Persistencia Batch
```java
package com.telefonica.masdespliegue.presupuesto.application.service.impl;

import com.telefonica.masdespliegue.presupuesto.application.dto.ImportacionSubproyectoLineaDto.*;
import com.telefonica.masdespliegue.presupuesto.application.service.ImportacionSubproyectoLineaService;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.entity.SubproyectoLineaOpexCombinatoriaEntity;
import com.telefonica.masdespliegue.presupuesto.infrastructure.persistence.repository.SubproyectoLineaOpexCombinatoriaRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.sql.PreparedStatement;
import java.sql.Timestamp;
import java.time.Instant;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class ImportacionSubproyectoLineaServiceImpl implements ImportacionSubproyectoLineaService {

    private final JdbcTemplate jdbcTemplate;
    private final ExcelParserSubproyectoPort excelParser;
    private final CatalogoPresupuestoPort catalogoPort;

    @Override
    public ResumenValidacionLoteResponse validarArchivoExcel(MultipartFile archivo) {
        log.info("Iniciando validación de archivo Excel: {}, tamaño: {} bytes",
                archivo.getOriginalFilename(), archivo.getSize());

        // 1. Parsing streaming con Apache POI
        List<FilaCrudaExcel> filasCrudadas = excelParser.parsear(archivo);

        // 2. Validación fila a fila contra catálogos maestros y duplicidades
        return catalogoPort.evaluarDiagnosticoLote(filasCrudadas);
    }

    @Override
    @Transactional
    public ConfirmacionImportacionResponse ejecutarImportacionBatch(
            ConfirmacionImportacionRequest request, 
            String idUsuarioSesion) {

        log.info("Iniciando persistencia batch de {} configuraciones por usuario: {}",
                request.itemsParaInsertar().size(), idUsuarioSesion);

        String sql = """
            INSERT INTO subproyecto_lineaopex_combinatoria 
            (id_subproyecto, id_linea_opex_fase, id_combinatoria, estado, fecha_registro, id_usuario_registro) 
            VALUES (?, ?, ?, 1, ?, ?)
            ON CONFLICT (id_subproyecto, id_linea_opex_fase, id_combinatoria) WHERE estado = 1 DO NOTHING
            """;

        Instant ahora = Instant.now();
        Timestamp timestamp = Timestamp.from(ahora);

        int[][] resultadoBatch = jdbcTemplate.batchUpdate(
                sql,
                request.itemsParaInsertar(),
                50,
                (PreparedStatement ps, ItemImportacionRequest item) -> {
                    ps.setLong(1, item.idSubProyecto());
                    ps.setLong(2, item.idLineaOpexFase());
                    ps.setLong(3, item.idCombinatoria());
                    ps.setTimestamp(4, timestamp);
                    ps.setString(5, idUsuarioSesion);
                }
        );

        int totalInsertados = 0;
        for (int[] lote : resultadoBatch) {
            for (int count : lote) {
                if (count > 0) totalInsertados += count;
            }
        }

        log.info("Persistencia batch completada. Registros insertados: {}", totalInsertados);

        String mensaje = String.format("Se importaron exitosamente %d configuraciones de subproyecto y línea OPEX.", totalInsertados);

        return new ConfirmacionImportacionResponse(totalInsertados, mensaje, ahora);
    }
}
```

---

## 6. Seguridad, Autenticación y Autorización (OAuth2 / RBAC)
- **Mecanismo:** Inspección de token JWT en API Gateway y autorización `@PreAuthorize`.
- **Scope Requerido:** `mas_despliegue:presupuesto:subproyecto_linea:import`.
- **Sanitización de Archivos:** Validación MIME `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` y tamaño máximo 10 MB configurado en Spring Boot:
  ```properties
  spring.servlet.multipart.max-file-size=10MB
  spring.servlet.multipart.max-request-size=10MB
  ```

---

## 7. Lineamientos CoE y Arquitectura Empresarial
- **Gobierno API:** Separación estricta entre la operación analítica sin efectos secundarios (`/validar-excel`) y la operación transaccional idempotente (`/importar`).
- **CoE Observabilidad:** Métricas con Micrometer:
  - `counter("presupuesto.importacion_excel.filas_procesadas", "resultado", "apto")`
  - `counter("presupuesto.importacion_excel.filas_procesadas", "resultado", "duplicado")`
  - `counter("presupuesto.importacion_excel.filas_procesadas", "resultado", "rechazado")`
- **CoE Rendimiento:** Inserción JDBC Batch optimizada (`jdbcTemplate.batchUpdate`) evitando llamadas N+1 individuales.

---

## 8. Estrategia de Pruebas Unitarias y de Integración
1. **Pruebas Unitarias (JUnit 5 + Mockito):**
   - Validación de parser Apache POI con archivos Excel correctos, corruptos y sin cabeceras oficiales.
   - Evaluación de reglas algorítmicas de aptitud para filas con subproyectos inexistentes o relaciones duplicadas.
2. **Pruebas de Integración (Testcontainers PostgreSQL):**
   - Prueba de inserción batch con 500 registros para validar rendimiento y respeto del índice único `ON CONFLICT DO NOTHING`.

---

## 9. Matriz de Trazabilidad Técnica

| Componente Técnico | Identificador / Ubicación | Propósito / Regla de Negocio Satisfecha |
| :--- | :--- | :--- |
| **Endpoint Plantilla** | `GET /presupuesto/subproyectos-lineas/plantilla` | Descarga de la plantilla estructurada Excel. |
| **Endpoint Validación** | `POST /presupuesto/subproyectos-lineas/validar-excel` | Parsing Streaming y generación de diagnóstico sin persistir. |
| **Endpoint Importación** | `POST /presupuesto/subproyectos-lineas/importar` | Inserción batch transaccional (`RN-GLO-001`, `RN-MAS-022`). |
| **Parser POI** | `ExcelParserSubproyectoPort` | Lectura de archivos `.xlsx` bajo consumo de memoria. |
| **Base de Datos** | `subproyecto_lineaopex_combinatoria` | Tabla física con índice único `uq_subproyecto_linea_comb_activo`. |

---

## 10. Plan de Despliegue y Rollback
- **Estrategia de Despliegue:** Rolling update sobre Amazon ECS Fargate.
- **Rollback:** Reversión transparente de la imagen Docker en caso de inconsistencia; no requiere alteraciones de esquema en base de datos.

