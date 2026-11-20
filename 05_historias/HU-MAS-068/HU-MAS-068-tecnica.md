---
id: "HU-MAS-068-tecnica"
code: "HU-MAS-068"
title: "Especificación Técnica (SDD): Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel"
status: Validado_Funcional
last_updated: "2026-11-19"
version: "1.0.0"
domain: "mas_despliegue"
bounded_context: "presupuesto"
parent_epic: "HL-134"
author: "Carlos Alvarado"
microservice_target: "ms-obras-mas-despliegue"
port: 8084
target_stack:
  backend: "Spring Boot 3.3+ / Java 21 LTS / Apache POI Streaming"
  frontend: "Angular 18+ (Signals / MatDialog / MatTable)"
  database: "AWS Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
---

# HU-MAS-068: Importación y Procesamiento Masivo de Presupuestos OPEX por Fase vía Archivo Excel

> **Documento:** Especificación Técnica de Diseño de Software (SDD)  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084)  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-FASE` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_fase.md`)  

---

## 1. Alcance General y Arquitectura de la Solución

### 1.1 Propósito Técnico
Implementar la infraestructura API RESTful y los servicios de procesamiento por lotes para la descarga de plantillas oficiales, el análisis reactivo fila por fila de archivos Excel (`.xlsx`) y la persistencia transaccional atómica de asignaciones presupuestales de Líneas OPEX por Fase anual en `ms-obras-mas-despliegue`.

```text
[ Angular 18+ Client ]
         |
         | Multipart / JSON (Bearer JWT)
         v
[ AWS ALB / API Gateway ]
         |
         v
[ ms-obras-mas-despliegue:8084 ]
    ├── SecurityFilter (OAuth2 / Resource Server / Scope Validation)
    ├── PresupuestoLineaOpexFaseImportController
    ├── ExcelStreamingParserService (Apache POI SAX / Memory-Efficient)
    ├── PresupuestoLineaFaseImportService (@Transactional)
    └── LineaOpexFaseRepository (Spring Data JPA / PostgreSQL Aurora)
```

### 1.2 Estrategia de Parsing Eficiente de Memoria (Apache POI Streaming)
Para evitar saturación de memoria heap o excepciones `OutOfMemoryError` al procesar archivos concurrentes de hasta 10 MB:
1. **Parser SAX / Streaming:** Uso de `XSSFReader` con `XSSFSheetXMLHandler` en lugar de cargar todo el DOM del libro con `XSSFWorkbook` estándar.
2. **Pre-carga en Caché de Catálogos:** Al iniciar el análisis, se cargan en mapas hash en memoria los catálogos activos de `linea_opex` (filtrados por `tipo_financiamiento = 'OPEX'`) y de `fase`, permitiendo resolución en tiempo $O(1)$ sin generar queries individuales por cada fila.
3. **Consistencia Transaccional:** La confirmación final ejecuta un `upsert` por lote mediante `EntityManager.unwrap(Session.class)` o `saveAll()` con `spring.jpa.properties.hibernate.jdbc.batch_size=50`.

---

## 2. Seguridad, Perfilamiento e Infraestructura

### 2.1 Perfilamiento y Control de Acceso (OAuth2 / RBAC / ABAC)
* **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`.
* **Scope OAuth2 Obligatorio:** `mas_despliegue:presupuesto:linea_fase:import`.
* **Claims ABAC Evaluados:**
  ```json
  {
    "custom:segmento": "MAS_DESPLIEGUE",
    "custom:tipo_financiamiento": "OPEX"
  }
  ```
* **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_fase:import') and " +
                "hasAnyRole('ROLE_ANALISTA_GETEC', 'ROLE_SUPERVISOR_FINANZAS', 'ROLE_ADMINISTRADOR')")
  ```

### 2.2 Endpoints de Salud y Monitoreo (Spring Boot Actuator)
* `/actuator/health`: Indicadores de estado de conectividad a PostgreSQL Aurora y almacenamiento temporal de archivos.
* `/actuator/metrics/presupuesto.linea_fase.import.duration`: Métrica tipo Timer para registrar la latencia de parsing y persistencia.

---

## 3. Matriz de Endpoints y Contratos OpenAPI 3.0

### 3.1 Endpoints Expuestos

| Método | Ruta del Endpoint | Resumen Operativo | Códigos HTTP |
| :---: | :--- | :--- | :---: |
| `GET` | `/api/v1/mas-despliegue/presupuesto/lineas-fases/plantilla` | Descarga la plantilla oficial Excel (`formato_presupuesto_linea_fase.xlsx`). | 200, 401, 403 |
| `POST` | `/api/v1/mas-despliegue/presupuesto/lineas-fases/analizar-archivo` | Sube y parsea el archivo `.xlsx`, retornando el diagnóstico fila a fila. | 200, 400, 422 |
| `POST` | `/api/v1/mas-despliegue/presupuesto/lineas-fases/confirmar-importacion` | Ejecuta la inserción/actualización atómica batch de las filas aptas. | 200, 400, 422 |

### 3.2 Especificación OpenAPI 3.0 (Fragmento YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Importación Masiva de Presupuestos OPEX por Fase
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/presupuesto/lineas-fases/plantilla:
    get:
      summary: Descargar plantilla oficial de importación Excel
      operationId: descargarPlantillaPresupuestoFase
      responses:
        '200':
          description: Archivo binario Excel descargado exitosamente
          content:
            application/vnd.openxmlformats-officedocument.spreadsheetml.sheet:
              schema:
                type: string
                format: binary
        '403':
          description: Acceso denegado por falta de scope o permisos

  /api/v1/mas-despliegue/presupuesto/lineas-fases/analizar-archivo:
    post:
      summary: Parsear y diagnosticar archivo Excel de presupuestos
      operationId: analizarArchivoPresupuestoFase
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
          description: Análisis completado con grilla de diagnóstico fila por fila
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResumenAnalisisImportacionDto'
        '400':
          description: Archivo no soportado o estructura de cabecera corrupta
        '422':
          description: Archivo sin filas válidas o vacío

  /api/v1/mas-despliegue/presupuesto/lineas-fases/confirmar-importacion:
    post:
      summary: Confirmar persistencia batch de registros aptos
      operationId: confirmarImportacionPresupuestoFase
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ConfirmarImportacionRequestDto'
      responses:
        '200':
          description: Presupuestos persistidos exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ResultadoImportacionResponseDto'
        '422':
          description: Lista de confirmación vacía o inconsistencias transaccionales
```

---

## 4. Payloads JSON y Estructuras DTO (Java 21 Records)

### 4.1 Request y Response de Análisis de Archivo

```java
// DTO de Item Validado
public record ItemValidacionFaseDto(
    int numeroFila,
    Long idLineaOpex,
    String nombreLineaOpex,
    Integer faseAnual,
    BigDecimal montoPresupuesto,
    String diagnostico,
    EstadoFilaImportacion estadoFila // APTO, RECHAZADO
) {}

// DTO de Resumen de Análisis
public record ResumenAnalisisImportacionDto(
    String nombreArchivo,
    int totalFilas,
    int totalAptos,
    int totalRechazados,
    BigDecimal montoTotalApto,
    List<ItemValidacionFaseDto> detalleFilas
) {}

// Request de Confirmación Batch
public record ConfirmarImportacionRequestDto(
    @NotEmpty(message = "La lista de filas a importar no puede estar vacía")
    List<ItemConfirmacionDto> itemsAptos
) {}

public record ItemConfirmacionDto(
    @NotNull Long idLineaOpex,
    @NotNull Integer faseAnual,
    @NotNull @DecimalMin(value = "0.01", message = "El monto debe ser estrictamente mayor a 0")
    BigDecimal montoPresupuesto
) {}

// Response de Confirmación Batch
public record ResultadoImportacionResponseDto(
    int registrosProcesados,
    BigDecimal montoTotalRegistrado,
    String codigoMensaje,
    String mensajeUsuario,
    Instant timestamp
) {}
```

### 4.2 Ejemplo de Payload JSON: Respuesta de Análisis (`200 OK`)

```json
{
  "nombreArchivo": "presupuestos_opex_2026.xlsx",
  "totalFilas": 3,
  "totalAptos": 2,
  "totalRechazados": 1,
  "montoTotalApto": 830000.00,
  "detalleFilas": [
    {
      "numeroFila": 2,
      "idLineaOpex": 14,
      "nombreLineaOpex": "ENERGIA Y CLIMA LIMA",
      "faseAnual": 2026,
      "montoPresupuesto": 450000.00,
      "diagnostico": "Línea y Fase válidas. Registro nuevo.",
      "estadoFila": "APTO"
    },
    {
      "numeroFila": 3,
      "idLineaOpex": 22,
      "nombreLineaOpex": "TRANSMISION Y FIBRA",
      "faseAnual": 2026,
      "montoPresupuesto": 380000.00,
      "diagnostico": "Línea y Fase válidas.",
      "estadoFila": "APTO"
    },
    {
      "numeroFila": 4,
      "idLineaOpex": null,
      "nombreLineaOpex": "ACCESO MOVIL RAN 5G",
      "faseAnual": 2026,
      "montoPresupuesto": 120000.00,
      "diagnostico": "Línea no existe en catálogo de Líneas OPEX.",
      "estadoFila": "RECHAZADO"
    }
  ]
}
```

---

## 5. Servicios de Dominio y Lógica de Procesamiento Batch

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class PresupuestoLineaFaseImportService {

    private final LineaOpexRepository lineaOpexRepository;
    private final FaseRepository faseRepository;
    private final LineaOpexFaseRepository lineaOpexFaseRepository;
    private final AuditoriaService auditoriaService;

    @Transactional(rollbackFor = Exception.class)
    public ResultadoImportacionResponseDto confirmarImportacion(
            ConfirmarImportacionRequestDto request, String username) {

        log.info("Iniciando persistencia batch de {} registros por usuario: {}", 
                 request.itemsAptos().size(), username);

        BigDecimal sumaTotal = BigDecimal.ZERO;
        List<LineaOpexFase> entidadesPersistir = new ArrayList<>();

        for (var item : request.itemsAptos()) {
            // Buscar si ya existe la combinatoria linea + fase
            Optional<LineaOpexFase> existenteOpt = lineaOpexFaseRepository
                    .findByIdLineaOpexAndFaseAnual(item.idLineaOpex(), item.faseAnual());

            LineaOpexFase entidad;
            if (existenteOpt.isPresent()) {
                entidad = existenteOpt.get();
                // Validar que el nuevo monto no sea inferior al consumo actual
                BigDecimal consumoActual = entidad.getMontoReal().add(entidad.getMontoProyectado());
                if (item.montoPresupuesto().compareTo(consumoActual) < 0) {
                    throw new BusinessRuleException(
                        "MSG-MAS-LNF-004", 
                        "El nuevo monto no puede ser inferior a lo consumido: " + consumoActual);
                }
                entidad.setMontoAsignado(item.montoPresupuesto());
                entidad.setIdUsuarioModifica(username);
                entidad.setFechaModifica(Instant.now());
            } else {
                entidad = LineaOpexFase.builder()
                        .idLineaOpex(item.idLineaOpex())
                        .faseAnual(item.faseAnual())
                        .montoAsignado(item.montoPresupuesto())
                        .montoReal(BigDecimal.ZERO)
                        .montoProyectado(BigDecimal.ZERO)
                        .estado(1)
                        .idUsuarioRegistro(username)
                        .fechaRegistro(Instant.now())
                        .build();
            }
            entidadesPersistir.add(entidad);
            sumaTotal = sumaTotal.add(item.montoPresupuesto());
        }

        lineaOpexFaseRepository.saveAll(entidadesPersistir);

        return new ResultadoImportacionResponseDto(
            entidadesPersistir.size(),
            sumaTotal,
            "MSG-MAS-SUC-068",
            String.format("Se importaron exitosamente %d presupuestos de Líneas OPEX por Fase.", entidadesPersistir.size()),
            Instant.now()
        );
    }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Tabla principal de presupuestos por línea y fase
CREATE TABLE IF NOT EXISTS mas_despliegue.lineaopex_fase (
    id BIGSERIAL PRIMARY KEY,
    id_linea_opex BIGINT NOT NULL,
    fase_anual INTEGER NOT NULL,
    monto_asignado NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    monto_real NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    monto_proyectado NUMERIC(15, 2) NOT NULL DEFAULT 0.00,
    estado SMALLINT NOT NULL DEFAULT 1,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_modifica VARCHAR(50),
    fecha_modifica TIMESTAMPTZ,
    CONSTRAINT uk_lineaopex_fase UNIQUE (id_linea_opex, fase_anual),
    CONSTRAINT fk_lineaopex_fase_linea FOREIGN KEY (id_linea_opex) 
        REFERENCES mas_despliegue.linea_opex (id) ON DELETE RESTRICT
);

-- Índices para optimización de queries y agregaciones
CREATE INDEX IF NOT EXISTS idx_lineaopex_fase_fase ON mas_despliegue.lineaopex_fase (fase_anual);
CREATE INDEX IF NOT EXISTS idx_lineaopex_fase_estado ON mas_despliegue.lineaopex_fase (estado);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor Finanzas
    participant UI as Angular 18+ (mdlImportacionPresupuestoFase)
    participant Gateway as AWS API Gateway / Reverse Proxy
    participant Controller as PresupuestoLineaOpexFaseImportController
    participant Parser as ExcelStreamingParserService (Apache POI)
    participant Service as PresupuestoLineaFaseImportService
    participant DB as Aurora PostgreSQL (lineaopex_fase)

    Note over Operador,UI: 1. Fase de Análisis y Diagnóstico
    Operador->>UI: 1. Arrastra archivo presupuestos_2026.xlsx y pulsa "Procesar Archivo"
    UI->>Gateway: 2. POST /api/v1/.../analizar-archivo (multipart/form-data)
    Gateway->>Controller: 3. Reenvía con token JWT validado
    Controller->>Parser: 4. parseAndValidate(file.getInputStream())
    Parser->>DB: 5. Pre-cargar catálogos maestros (linea_opex, fase)
    DB-->>Parser: 6. Listado en memoria
    Parser->>Parser: 7. Validar cada fila, tipos de datos, montos > 0
    Parser-->>Controller: 8. ResumenAnalisisImportacionDto (Aptos y Rechazados)
    Controller-->>Gateway: 9. HTTP 200 OK
    Gateway-->>UI: 10. Despliega grilla tblPrevisualizacionLoteFase con diagnósticos

    Note over Operador,UI: 2. Fase de Confirmación y Persistencia
    Operador->>UI: 11. Pulsa "Confirmar Importación"
    UI->>UI: 12. Modal confirmación MSG-MAS-CNF-068
    Operador->>UI: 13. Acepta confirmación
    UI->>Gateway: 14. POST /api/v1/.../confirmar-importacion (JSON con items aptos)
    Gateway->>Controller: 15. Reenvía petición
    Controller->>Service: 16. confirmarImportacion(request, username)
    Service->>DB: 17. BEGIN TRANSACTION
    Service->>DB: 18. Batch upsert en lineaopex_fase
    DB-->>Service: 19. Confirmación OK
    Service->>DB: 20. COMMIT
    Service-->>Controller: 21. ResultadoImportacionResponseDto
    Controller-->>Gateway: 22. HTTP 200 OK (MSG-MAS-SUC-068)
    Gateway-->>UI: 23. Notificación Toast éxito y cierre modal
    UI->>UI: 24. Refresca grilla principal de presupuestos
```

---

## 8. Sincronización y Eventos Asíncronos (Apache Kafka)

* **Tópico de Auditoría:** `telecom.masdespliegue.presupuesto.eventos.v1`
* **Evento Publicado:** `com.telecom.masdespliegue.presupuesto.linea_fase_importada`
* **Estructura del Payload Kafka:**
  ```json
  {
    "evento": "PRESUPUESTO_LINEAS_FASES_IMPORTADO",
    "usuario": "calvarado",
    "registrosImportados": 15,
    "montoTotalAsignado": 2850000.00,
    "faseAfectada": 2026,
    "timestamp": "2026-11-11T17:30:00Z"
  }
  ```

---

## 9. Consideraciones de Rendimiento, Seguridad y Directivas CoE

1. **Gobierno API y Resiliencia:** Cumplimiento de estándares de nombres en endpoints kebab-case, DTOs camelCase y estructura de errores RFC 7807 (`ProblemDetails`).
2. **Protección DoS y Desbordamiento Heap:** Límite máximo de carga multipart restringido a 10 MB. Parsing mediante SAX events en un solo pase sin almacenamiento persistente de archivos temporales en disco.
3. **CoE Seguridad:** Validación de extensiones estricta (`.xlsx`) y firma mágica de archivo (`PK\x03\x04`).

---

## 10. Quality Gates Técnicos y Criterios DoD

* **Cobertura de Pruebas Unitarias:** Cobertura de código en servicios de parsing e importación $\ge 85\%$ con JUnit 5 y Mockito.
* **Pruebas de Integración:** Test de flujo completo con `@SpringBootTest` y PostgreSQL Testcontainers simulando inserción de lote y validación de rollbacks.
* **SonarQube Quality Gate:** Cero vulnerabilidades de seguridad (*Security Hotspots: 0*) y cero *code smells* críticos.

