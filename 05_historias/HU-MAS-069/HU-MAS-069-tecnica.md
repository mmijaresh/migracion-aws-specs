---
id: "HU-MAS-069-tecnica"
code: "HU-MAS-069"
title: "Especificación Técnica (SDD): Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base"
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
  backend: "Spring Boot 3.3+ / Java 21 LTS / Spring Data JPA Specifications"
  frontend: "Angular 18+ (Signals / MatTable / MatPaginator)"
  database: "AWS Aurora PostgreSQL 16+"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
---

# HU-MAS-069: Consola de Consulta y Exportación del Catálogo Maestro de Líneas OPEX Base

> **Documento:** Especificación Técnica de Diseño de Software (SDD)  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto 8084)  
> **Estado:** Validado Funcional  
> **Flujo Origen:** `FLUJO-MAS-ADM-PRE-LINEA-OPEX` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex.md`)  

---

## 1. Alcance General y Arquitectura de la Solución

### 1.1 Propósito Técnico
Proveer los endpoints RESTful de lectura paginada, filtrado dinámico multicriterio y exportación reactiva en streaming CSV para el catálogo maestro de Líneas OPEX base en el microservicio `ms-obras-mas-despliegue`.

```text
[ Angular 18+ Client ]
         |
         | GET /lineas-opex (Pageable) & GET /export/csv (Bearer JWT)
         v
[ AWS ALB / API Gateway ]
         |
         v
[ ms-obras-mas-despliegue:8084 ]
    ├── SecurityFilter (OAuth2 Resource Server / Scopes Evaluator)
    ├── LineaOpexConsultaController
    ├── LineaOpexConsultaService
    ├── LineaOpexSpecification (JPA Criteria API dinámico)
    └── LineaOpexRepository (Spring Data JPA / PostgreSQL Aurora)
```

### 1.2 Estrategia de Filtrado Dinámico y Paginación
* **Spring Data JPA Specifications:** Construcción reactiva de predicados (`CriteriaBuilder`) para permitir búsquedas combinadas opcionales por subcadena insensible a mayúsculas/minúsculas en `descripcion` (`ILIKE %term%`) y coincidencia exacta en `fase_anual` y `estado`.
* **Streaming de Exportación CSV:** En lugar de acumular la totalidad de registros en un buffer en memoria heap, el servicio utiliza `java.io.PrintWriter` canalizado directamente sobre el `OutputStream` del `HttpServletResponse`, garantizando un consumo constante de memoria $O(1)$.

---

## 2. Seguridad, Perfilamiento e Infraestructura

### 2.1 Perfilamiento y Control de Acceso (OAuth2 / RBAC / ABAC)
* **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`, `ROLE_GESTOR_MOVIL`, `ROLE_GESTOR_INTEGRATEL`.
* **Scope OAuth2 Obligatorio:** `mas_despliegue:presupuesto:linea_opex:read`.
* **Claims ABAC Evaluados:**
  ```json
  {
    "custom:segmento": "MAS_DESPLIEGUE",
    "custom:tipo_financiamiento": "OPEX"
  }
  ```
* **Anotación de Seguridad:**
  ```java
  @PreAuthorize("hasAuthority('SCOPE_mas_despliegue:presupuesto:linea_opex:read')")
  ```

### 2.2 Endpoints de Salud y Monitoreo (Spring Boot Actuator)
* `/actuator/health`: Verifica la disponibilidad del pool HikariCP hacia Aurora PostgreSQL.
* `/actuator/metrics/presupuesto.linea_opex.consulta.duration`: Métrica Timer que registra latencia de consultas paginadas y descargas CSV.

---

## 3. Matriz de Endpoints y Contratos OpenAPI 3.0

### 3.1 Endpoints Expuestos

| Método | Ruta del Endpoint | Resumen Operativo | Códigos HTTP |
| :---: | :--- | :--- | :---: |
| `GET` | `/api/v1/mas-despliegue/presupuesto/lineas-opex` | Consulta paginada y filtrada del catálogo de Líneas OPEX. | 200, 401, 403 |
| `GET` | `/api/v1/mas-despliegue/presupuesto/lineas-opex/export/csv` | Descarga en streaming del catálogo completo en archivo CSV. | 200, 401, 403 |

### 3.2 Especificación OpenAPI 3.0 (Fragmento YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Consulta y Exportación de Líneas OPEX Base
  version: 1.0.0
paths:
  /api/v1/mas-despliegue/presupuesto/lineas-opex:
    get:
      summary: Consultar catálogo de Líneas OPEX con paginación y filtros
      operationId: consultarLineasOpex
      parameters:
        - name: descripcion
          in: query
          required: false
          schema:
            type: string
          description: Término de búsqueda parcial en la descripción.
        - name: faseAnual
          in: query
          required: false
          schema:
            type: integer
          description: Año operativo o fase (ej. 2026).
        - name: estado
          in: query
          required: false
          schema:
            type: integer
            default: 1
          description: Estado del registro (1 activo, 0 inactivo).
        - name: page
          in: query
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          required: false
          schema:
            type: integer
            default: 25
        - name: sort
          in: query
          required: false
          schema:
            type: string
            default: "descripcion,asc"
      responses:
        '200':
          description: Página de resultados obtenida satisfactoriamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PageLineaOpexResponseDto'
        '401':
          description: No autenticado o sesión expirada (MSG-MAS-LIN-001)
        '403':
          description: Acceso denegado por falta de scope (MSG-MAS-LIN-002)

  /api/v1/mas-despliegue/presupuesto/lineas-opex/export/csv:
    get:
      summary: Exportar catálogo de Líneas OPEX a CSV
      operationId: exportarLineasOpexCsv
      parameters:
        - name: descripcion
          in: query
          required: false
          schema:
            type: string
        - name: faseAnual
          in: query
          required: false
          schema:
            type: integer
        - name: estado
          in: query
          required: false
          schema:
            type: integer
            default: 1
      responses:
        '200':
          description: Stream binario de archivo CSV generado
          headers:
            Content-Disposition:
              schema:
                type: string
                example: 'attachment; filename="LineaOpex.csv"'
          content:
            text/csv:
              schema:
                type: string
                format: binary
```

---

## 4. Payloads JSON y Estructuras DTO (Java 21 Records)

### 4.1 Definición de DTOs Inmutables

```java
// DTO de Item individual en grilla
public record LineaOpexResponseDto(
    Long id,
    String descripcion,
    Integer faseAnual,
    Integer estado,
    String idUsuarioRegistro,
    Instant fechaRegistro
) {}

// DTO de Paginación Envolvente
public record PageLineaOpexResponseDto(
    List<LineaOpexResponseDto> content,
    int pageNumber,
    int pageSize,
    long totalElements,
    int totalPages,
    boolean isFirst,
    boolean isLast
) {}
```

### 4.2 Ejemplo de Payload JSON: Respuesta de Consulta (`200 OK`)

```json
{
  "content": [
    {
      "id": 14,
      "descripcion": "ENERGIA Y CLIMA LIMA",
      "faseAnual": 2026,
      "estado": 1,
      "idUsuarioRegistro": "calvarado",
      "fechaRegistro": "2026-01-10T09:30:00Z"
    },
    {
      "id": 22,
      "descripcion": "TRANSMISION Y FIBRA OPTICA",
      "faseAnual": 2026,
      "estado": 1,
      "idUsuarioRegistro": "calvarado",
      "fechaRegistro": "2026-01-12T11:15:00Z"
    }
  ],
  "pageNumber": 0,
  "pageSize": 25,
  "totalElements": 2,
  "totalPages": 1,
  "isFirst": true,
  "isLast": true
}
```

---

## 5. Servicios de Dominio y Lógica de Consulta y Exportación

```java
@Service
@RequiredArgsConstructor
@Slf4j
public class LineaOpexConsultaService {

    private final LineaOpexRepository lineaOpexRepository;

    @Transactional(readOnly = true)
    public PageLineaOpexResponseDto consultarLineasOpex(
            String descripcion, Integer faseAnual, Integer estado, Pageable pageable) {

        log.debug("Consultando líneas OPEX con filtros: desc={}, fase={}, estado={}", 
                  descripcion, faseAnual, estado);

        Specification<LineaOpex> spec = LineaOpexSpecifications.conFiltros(descripcion, faseAnual, estado);
        Page<LineaOpex> page = lineaOpexRepository.findAll(spec, pageable);

        List<LineaOpexResponseDto> items = page.getContent().stream()
                .map(this::mapToDto)
                .toList();

        return new PageLineaOpexResponseDto(
            items,
            page.getNumber(),
            page.getSize(),
            page.getTotalElements(),
            page.getTotalPages(),
            page.isFirst(),
            page.isLast()
        );
    }

    @Transactional(readOnly = true)
    public void exportarCsv(String descripcion, Integer faseAnual, Integer estado, PrintWriter writer) {
        log.info("Generando streaming CSV de catálogo de Líneas OPEX");

        // Escribir cabecera estándar CSV delimitada por punto y coma
        writer.println("ID_LINEA_OPEX;DESCRIPCION;FASE;ESTADO");

        Specification<LineaOpex> spec = LineaOpexSpecifications.conFiltros(descripcion, faseAnual, estado);
        try (Stream<LineaOpex> stream = lineaOpexRepository.streamAllBy(spec)) {
            stream.forEach(linea -> {
                writer.printf("%d;\"%s\";%d;%s%n",
                    linea.getId(),
                    linea.getDescripcion().replace("\"", "\"\""),
                    linea.getFaseAnual(),
                    linea.getEstado() == 1 ? "ACTIVO" : "INACTIVO"
                );
            });
        }
        writer.flush();
    }

    private LineaOpexResponseDto mapToDto(LineaOpex entity) {
        return new LineaOpexResponseDto(
            entity.getId(),
            entity.getDescripcion(),
            entity.getFaseAnual(),
            entity.getEstado(),
            entity.getIdUsuarioRegistro(),
            entity.getFechaRegistro()
        );
    }
}
```

---

## 6. Modelo de Datos Relacional (PostgreSQL Aurora)

```sql
-- Tabla principal de Líneas OPEX Base
CREATE TABLE IF NOT EXISTS mas_despliegue.lineaopex (
    id BIGSERIAL PRIMARY KEY,
    descripcion VARCHAR(255) NOT NULL,
    fase_anual INTEGER NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1,
    id_usuario_registro VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario_modifica VARCHAR(50),
    fecha_modifica TIMESTAMPTZ,
    CONSTRAINT uk_lineaopex_desc_fase UNIQUE (descripcion, fase_anual)
);

-- Índices B-Tree para optimización de queries y ordenamiento
CREATE INDEX IF NOT EXISTS idx_lineaopex_fase ON mas_despliegue.lineaopex (fase_anual);
CREATE INDEX IF NOT EXISTS idx_lineaopex_estado ON mas_despliegue.lineaopex (estado);
CREATE INDEX IF NOT EXISTS idx_lineaopex_desc_trgm ON mas_despliegue.lineaopex USING gin (descripcion gin_trgm_ops);
```

---

## 7. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC / Supervisor Finanzas
    participant UI as Angular 18+ Client (/presupuesto/linea-opex)
    participant GW as AWS API Gateway / Reverse Proxy
    participant CTRL as LineaOpexConsultaController
    participant SVC as LineaOpexConsultaService
    participant DB as Aurora PostgreSQL (mas_despliegue.lineaopex)

    Note over Operador,UI: 1. Flujo de Consulta Paginada
    Operador->>UI: 1. Accede a la consola de Líneas OPEX
    UI->>GW: 2. GET /api/v1/mas-despliegue/presupuesto/lineas-opex?page=0&size=25
    GW->>CTRL: 3. Valida JWT y scope linea_opex:read
    CTRL->>SVC: 4. consultarLineasOpex(desc, fase, estado, pageable)
    SVC->>DB: 5. SELECT * FROM lineaopex WHERE estado = 1 LIMIT 25 OFFSET 0
    DB-->>SVC: 6. Dataset de entidades
    SVC-->>CTRL: 7. PageLineaOpexResponseDto
    CTRL-->>GW: 8. HTTP 200 OK con JSON
    GW-->>UI: 9. Renderiza grilla tblLineasOpex

    Note over Operador,UI: 2. Flujo de Exportación CSV en Streaming
    Operador->>UI: 10. Clic en "Descargar CSV"
    UI->>GW: 11. GET /api/v1/.../export/csv
    GW->>CTRL: 12. Reenvía petición
    CTRL->>SVC: 13. exportarCsv(desc, fase, estado, response.getWriter())
    SVC->>DB: 14. SELECT cursor/stream FROM lineaopex WHERE estado = 1
    DB-->>SVC: 15. Stream de registros
    SVC-->>CTRL: 16. Escribe líneas CSV directamente en buffer HTTP
    CTRL-->>GW: 17. HTTP 200 OK (Content-Type: text/csv, LineaOpex.csv)
    GW-->>UI: 18. Descarga de archivo iniciada en navegador
```

---

## 8. Sincronización y Eventos Asíncronos (Apache Kafka)

* Al ser una operación de consulta y exportación de sólo lectura, no emite eventos mutacionales de dominio.
* Los eventos de auditoría de acceso se registran a través de métricas y logs estructurados JSON distribuidos hacia Amazon CloudWatch y Datadog.

---

## 9. Consideraciones de Rendimiento, Seguridad y Directivas CoE

1. **Gobierno API y Convenciones:** Cumplimiento estricto de lineamientos CoE API (nombres de endpoints kebab-case, parámetros de paginación normalizados `page`, `size`, `sort`).
2. **Protección Heap y Evitación de OOM:** Exportación CSV mediante streams de base de datos (`@QueryHints`) evitando la carga simultánea de miles de registros en la memoria JVM.
3. **Optimización de Índices:** Creación de extensión `pg_trgm` con índice GIN en `descripcion` para acelerar consultas de coincidencia parcial (`ILIKE %...%`).

---

## 10. Quality Gates Técnicos y Criterios DoD

* **Cobertura de Pruebas Unitarias:** Cobertura de código $\ge 85\%$ en capas Controller, Service y Specification con JUnit 5 y Mockito.
* **Pruebas de Integración:** MockMvc probando endpoints con validación de roles, filtros y contenido de descarga CSV.
* **SonarQube Quality Gate:** Cero vulnerabilidades de seguridad (*Security Hotspots: 0*) y cero *code smells* críticos.

