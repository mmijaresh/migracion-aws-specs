# Especificación Técnica HU-MAS-061: Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX

---

## 1. Resumen Técnico y Arquitectura de Integración

| Atributo | Detalle |
| :--- | :--- |
| **Historia de Usuario** | `HU-MAS-061` (Consola de Consulta y Visualización de Enlaces Subproyecto - Línea OPEX) |
| **Microservicio Target** | `ms-obras-mas-despliegue` (Puerto 8084) |
| **Framework Base** | Java 21 LTS / Spring Boot 3.3.x |
| **Base de Datos** | Amazon Aurora PostgreSQL 16.x Multi-AZ |
| **Persistencia** | Spring Data JPA / Hibernate 6 con proyecciones DTO y Specification |
| **Protocolo y Autenticación** | REST / JSON con OAuth2 / JWT (AWS Cognito) |
| **Scope OAuth2 Requerido** | `mas_despliegue:presupuesto:subproyecto_linea:read` |
| **Tablas Involucradas** | `subproyecto_lineaopex_combinatoria`, `subproyecto`, `lineaopex_fase`, `fase`, `combinatoria_opex` |

### 1.1. Arquitectura de Consulta Relacional y Rendimiento
La consulta de la matriz de asignaciones requiere relacionar cinco entidades de base de datos para recomponer el contexto completo de imputación OPEX:
- El **Subproyecto** técnico (`subproyecto`).
- La **Línea OPEX por Fase** (`lineaopex_fase` $\rightarrow$ `linea_opex` y `fase`).
- La **Combinatoria Contable** homologada (`combinatoria_opex`).

Para garantizar latencias menores a 100 ms en el clúster Aurora PostgreSQL, la consulta implementa un **INNER JOIN optimizado con indexación de cobertura** sobre la tabla asociativa `subproyecto_lineaopex_combinatoria`, utilizando DTO Projections con Java 21 Records que recuperan exclusivamente las columnas proyectadas en la grilla sin sobrecargar el contexto de persistencia JPA.

---

## 2. Contratos de Interfaz (OpenAPI 3.0)

```yaml
openapi: 3.0.3
info:
  title: API de Enlaces Subproyecto - Línea OPEX (+Despliegue)
  version: 1.0.0
  description: Endpoints para consulta, filtrado y catálogos de vinculaciones Subproyecto - Línea OPEX y Combinatoria Contable.
servers:
  - url: https://api.despliegue.telefonica.com.pe/ms-obras-mas-despliegue/api/v1
    description: Gateway Corporativo AWS
paths:
  /presupuesto/subproyectos-lineas:
    get:
      tags:
        - Configuración Subproyecto - Línea OPEX
      summary: Consultar matriz de configuraciones con paginación y filtros
      operationId: listarSubproyectosLineas
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:subproyecto_linea:read
      parameters:
        - name: idSubproyecto
          in: query
          description: Filtro por ID del subproyecto
          required: false
          schema:
            type: integer
            example: 102
        - name: idLineaOpex
          in: query
          description: Filtro por ID de la línea OPEX
          required: false
          schema:
            type: integer
            example: 15
        - name: idFase
          in: query
          description: Filtro por ID de la fase anual
          required: false
          schema:
            type: integer
            example: 2026
        - name: page
          in: query
          description: Número de página (base 0)
          required: false
          schema:
            type: integer
            default: 0
        - name: size
          in: query
          description: Tamaño de página (elementos por página)
          required: false
          schema:
            type: integer
            default: 25
      responses:
        '200':
          description: Listado paginado de asignaciones retornado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/PaginaSubproyectoLineaDTO'
        '401':
          $ref: '#/components/responses/NoAutorizado'
        '403':
          $ref: '#/components/responses/Prohibido'
        '500':
          $ref: '#/components/responses/ErrorInterno'

  /presupuesto/subproyectos-lineas/catalogos:
    get:
      tags:
        - Configuración Subproyecto - Línea OPEX
      summary: Obtener listas maestras para poblar los filtros desplegables
      operationId: obtenerCatalogosFiltros
      security:
        - OAuth2Bearer:
            - mas_despliegue:presupuesto:subproyecto_linea:read
      responses:
        '200':
          description: Catálogos de subproyectos, líneas OPEX y fases
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CatalogosFiltrosDTO'

components:
  securitySchemes:
    OAuth2Bearer:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.telefonica.com.pe/oauth2/token
          scopes:
            mas_despliegue:presupuesto:subproyecto_linea:read: Consulta de asignaciones presupuestarias OPEX

  schemas:
    PaginaSubproyectoLineaDTO:
      type: object
      properties:
        content:
          type: array
          items:
            $ref: '#/components/schemas/SubproyectoLineaDetalleDTO'
        pageNumber:
          type: integer
          example: 0
        pageSize:
          type: integer
          example: 25
        totalElements:
          type: integer
          example: 84
        totalPages:
          type: integer
          example: 4
        last:
          type: boolean
          example: false

    SubproyectoLineaDetalleDTO:
      type: object
      properties:
        idRelacion:
          type: integer
          format: int64
          example: 204
        idSubproyecto:
          type: integer
          example: 102
        subproyectoDesc:
          type: string
          example: "MÓVIL PIN 2026"
        idLineaOpex:
          type: integer
          example: 15
        lineaOpexDesc:
          type: string
          example: "LÍNEA SBE MANTENIMIENTO"
        idFase:
          type: integer
          example: 2026
        faseDesc:
          type: string
          example: "2026"
        ceco:
          type: string
          example: "PEN100100"
        cuenta:
          type: string
          example: "601101"
        areaFuncional:
          type: string
          example: "F001"
        estado:
          type: integer
          example: 1
        usuarioRegistro:
          type: string
          example: "calvarado"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-10-20T11:00:00Z"

    CatalogosFiltrosDTO:
      type: object
      properties:
        subproyectos:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        lineasOpex:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'
        fases:
          type: array
          items:
            $ref: '#/components/schemas/ItemCatalogoDTO'

    ItemCatalogoDTO:
      type: object
      properties:
        id:
          type: integer
          example: 102
        descripcion:
          type: string
          example: "MÓVIL PIN 2026"

    ErrorRespuestaDTO:
      type: object
      properties:
        timestamp:
          type: string
          format: date-time
        codigo:
          type: string
          example: "MSG-MAS-SEC-002"
        mensaje:
          type: string
          example: "Acceso denegado: no cuenta con privilegios para consultar configuraciones de línea OPEX."

  responses:
    NoAutorizado:
      description: Token JWT expirado o no enviado
    Prohibido:
      description: El token no posee el scope requerido
    ErrorInterno:
      description: Error inesperado en el servidor
```

---

## 3. Modelos de Dominio y DTOs (Java 21 Records)

### 3.1. DTOs Inmutables
```java
package com.telefonica.masdespliegue.presupuesto.dto;

import java.time.Instant;
import java.util.List;

public final class SubproyectoLineaDTOs {

    private SubproyectoLineaDTOs() {}

    public record SubproyectoLineaDetalleResponse(
        Long idRelacion,
        Integer idSubproyecto,
        String subproyectoDesc,
        Integer idLineaOpex,
        String lineaOpexDesc,
        Integer idFase,
        String faseDesc,
        String ceco,
        String cuenta,
        String areaFuncional,
        Integer estado,
        String usuarioRegistro,
        Instant fechaRegistro
    ) {}

    public record FiltroSubproyectoLineaRequest(
        Integer idSubproyecto,
        Integer idLineaOpex,
        Integer idFase
    ) {}

    public record CatalogosFiltrosResponse(
        List<ItemCatalogo> subproyectos,
        List<ItemCatalogo> lineasOpex,
        List<ItemCatalogo> fases
    ) {
        public record ItemCatalogo(Integer id, String descripcion) {}
    }

    public record PaginaRespuesta<T>(
        List<T> content,
        int pageNumber,
        int pageSize,
        long totalElements,
        int totalPages,
        boolean last
    ) {}
}
```

---

## 4. Lógica de Negocio y Servicio de Consulta

```java
package com.telefonica.masdespliegue.presupuesto.service;

import com.telefonica.masdespliegue.presupuesto.dto.SubproyectoLineaDTOs.*;
import com.telefonica.masdespliegue.presupuesto.dto.SubproyectoLineaDTOs.CatalogosFiltrosResponse.ItemCatalogo;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Pageable;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
public class SubproyectoLineaOpexService {

    private final JdbcTemplate jdbcTemplate;

    @Transactional(readOnly = true)
    public PaginaRespuesta<SubproyectoLineaDetalleResponse> listarConfiguraciones(
            FiltroSubproyectoLineaRequest filtro, Pageable pageable) {

        StringBuilder sql = new StringBuilder("""
            SELECT slc.id_relacion, slc.id_subproyecto, sp.subproyecto_desc,
                   lof.id_lineaopex, lo.linea_desc, lof.id_fase, f.fase_desc,
                   co.ceco, co.cuenta, co.area_funcional, slc.estado,
                   slc.id_usuario_registro, slc.fecha_registro
            FROM subproyecto_lineaopex_combinatoria slc
            JOIN subproyecto sp ON slc.id_subproyecto = sp.id_subproyecto
            JOIN lineaopex_fase lof ON slc.id_lineaopex_fase = lof.id_lineaopex_fase
            JOIN linea_opex lo ON lof.id_lineaopex = lo.id_lineaopex
            JOIN fase f ON lof.id_fase = f.id_fase
            JOIN combinatoria_opex co ON slc.id_combinatoria = co.id_combinatoria
            WHERE slc.estado = 1
            """);

        List<Object> params = new ArrayList<>();

        if (filtro.idSubproyecto() != null) {
            sql.append(" AND slc.id_subproyecto = ?");
            params.add(filtro.idSubproyecto());
        }
        if (filtro.idLineaOpex() != null) {
            sql.append(" AND lof.id_lineaopex = ?");
            params.add(filtro.idLineaOpex());
        }
        if (filtro.idFase() != null) {
            sql.append(" AND lof.id_fase = ?");
            params.add(filtro.idFase());
        }

        // Paginación y ordenamiento
        sql.append(" ORDER BY slc.fecha_registro DESC LIMIT ? OFFSET ?");
        params.add(pageable.getPageSize());
        params.add(pageable.getOffset());

        List<SubproyectoLineaDetalleResponse> resultados = jdbcTemplate.query(
            sql.toString(),
            (rs, rowNum) -> new SubproyectoLineaDetalleResponse(
                rs.getLong("id_relacion"),
                rs.getInt("id_subproyecto"),
                rs.getString("subproyecto_desc"),
                rs.getInt("id_lineaopex"),
                rs.getString("linea_desc"),
                rs.getInt("id_fase"),
                rs.getString("fase_desc"),
                rs.getString("ceco"),
                rs.getString("cuenta"),
                rs.getString("area_funcional"),
                rs.getInt("estado"),
                rs.getString("id_usuario_registro"),
                rs.getTimestamp("fecha_registro").toInstant()
            ),
            params.toArray()
        );

        long totalCount = contarRegistros(filtro);

        return new PaginaRespuesta<>(
            resultados,
            pageable.getPageNumber(),
            pageable.getPageSize(),
            totalCount,
            (int) Math.ceil((double) totalCount / pageable.getPageSize()),
            (pageable.getOffset() + pageable.getPageSize()) >= totalCount
        );
    }

    @Transactional(readOnly = true)
    public CatalogosFiltrosResponse obtenerCatalogosFiltros() {
        String sqlSubproy = "SELECT id_subproyecto, subproyecto_desc FROM subproyecto WHERE estado = 1 ORDER BY subproyecto_desc";
        String sqlLineas = "SELECT id_lineaopex, linea_desc FROM linea_opex WHERE estado = 1 ORDER BY linea_desc";
        String sqlFases = "SELECT id_fase, fase_desc FROM fase ORDER BY id_fase DESC";

        List<ItemCatalogo> subproyectos = jdbcTemplate.query(sqlSubproy, (rs, i) -> new ItemCatalogo(rs.getInt(1), rs.getString(2)));
        List<ItemCatalogo> lineas = jdbcTemplate.query(sqlLineas, (rs, i) -> new ItemCatalogo(rs.getInt(1), rs.getString(2)));
        List<ItemCatalogo> fases = jdbcTemplate.query(sqlFases, (rs, i) -> new ItemCatalogo(rs.getInt(1), rs.getString(2)));

        return new CatalogosFiltrosResponse(subproyectos, lineas, fases);
    }

    private long contarRegistros(FiltroSubproyectoLineaRequest filtro) {
        StringBuilder sql = new StringBuilder("""
            SELECT COUNT(1) FROM subproyecto_lineaopex_combinatoria slc
            JOIN lineaopex_fase lof ON slc.id_lineaopex_fase = lof.id_lineaopex_fase
            WHERE slc.estado = 1
            """);

        List<Object> params = new ArrayList<>();
        if (filtro.idSubproyecto() != null) {
            sql.append(" AND slc.id_subproyecto = ?");
            params.add(filtro.idSubproyecto());
        }
        if (filtro.idLineaOpex() != null) {
            sql.append(" AND lof.id_lineaopex = ?");
            params.add(filtro.idLineaOpex());
        }
        if (filtro.idFase() != null) {
            sql.append(" AND lof.id_fase = ?");
            params.add(filtro.idFase());
        }

        Long total = jdbcTemplate.queryForObject(sql.toString(), Long.class, params.toArray());
        return total != null ? total : 0L;
    }
}
```

---

## 5. Persistencia y Modelo Relacional (DDL PostgreSQL Aurora)

```sql
-- DDL Matriz de Asignación Subproyecto - Línea OPEX y Combinatoria Contable

CREATE TABLE IF NOT EXISTS subproyecto_lineaopex_combinatoria (
    id_relacion BIGSERIAL PRIMARY KEY,
    id_subproyecto INT NOT NULL,
    id_lineaopex_fase INT NOT NULL,
    id_combinatoria BIGINT NOT NULL,
    estado SMALLINT NOT NULL DEFAULT 1, -- 1: ACTIVO, 0: INACTIVO
    id_usuario_registro VARCHAR(60) NOT NULL,
    fecha_registro TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_subproyecto_linea_comb UNIQUE (id_subproyecto, id_lineaopex_fase, id_combinatoria),
    CONSTRAINT fk_subproy_rel FOREIGN KEY (id_subproyecto) REFERENCES subproyecto(id_subproyecto),
    CONSTRAINT fk_lineafase_rel FOREIGN KEY (id_lineaopex_fase) REFERENCES lineaopex_fase(id_lineaopex_fase),
    CONSTRAINT fk_comb_rel FOREIGN KEY (id_combinatoria) REFERENCES combinatoria_opex(id_combinatoria)
);

CREATE INDEX IF NOT EXISTS idx_subproy_linea_busqueda 
ON subproyecto_lineaopex_combinatoria (id_subproyecto, id_lineaopex_fase, estado);
```

---

## 6. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as "Analista GETEC / Supervisor Finanzas"
    participant Front as "FrontEnd Angular 18+"
    participant Gateway as "AWS API Gateway"
    participant MS as "ms-obras-mas-despliegue"
    participant Aurora as "Aurora PostgreSQL"

    Usuario ->> Front: Ingresa a /presupuesto/linea-opex/subproyectos
    Front ->> Gateway: GET /presupuesto/subproyectos-lineas/catalogos (Token JWT)
    Gateway ->> MS: Reenvía petición con Claims JWT
    MS ->> Aurora: Consulta subproyectos, líneas y fases activas
    Aurora -->> MS: Listas maestras
    MS -->> Gateway: 200 OK (CatalogosFiltrosDTO)
    Gateway -->> Front: 200 OK (Puebla selectores cboFiltro)

    Front ->> Gateway: GET /presupuesto/subproyectos-lineas?page=0&size=25
    Gateway ->> MS: Valida Scope 'mas_despliegue:presupuesto:subproyecto_linea:read'
    MS ->> Aurora: SELECT slc.*, sp.subproyecto_desc, lo.linea_desc, f.fase_desc, c.ceco, c.cuenta, c.area_funcional FROM subproyecto_lineaopex_combinatoria slc JOIN subproyecto sp ON slc.id_subproyecto=sp.id_subproyecto JOIN lineaopex_fase lof ON slc.id_lineaopex_fase=lof.id_lineaopex_fase JOIN combinatoria_opex c ON slc.id_combinatoria=c.id_combinatoria WHERE slc.estado=1 LIMIT 25
    Aurora -->> MS: Registros de asignación
    MS -->> Gateway: 200 OK (PaginaSubproyectoLineaDTO)
    Gateway -->> Front: 200 OK
    Front -->> Usuario: Renderiza grilla tblEnlacesSubproyectoLinea con 7 columnas
```

---

## 7. Estrategia de Seguridad, Scopes OAuth2 y RBAC

- **Autenticación:** JWT emitido por AWS Cognito y validado por AWS API Gateway.
- **Autorización por Scopes:**
  - Consulta y catálogos: `mas_despliegue:presupuesto:subproyecto_linea:read`
- **Roles Autorizados:** `ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_GESTOR_INTEGRATEL`, `ROLE_GESTOR_MOVIL`, `ROLE_ADMINISTRADOR`.
- **Protección de Datos:** Queries parametrizadas vía `JdbcTemplate` para mitigación absoluta de SQL Injection.

---

## 8. Estrategia de Resiliencia y Observabilidad

- **Métricas Micrometer / Prometheus:**
  - `mas_despliegue.subproyecto.linea.consultas.total`: Contador de peticiones a la matriz.
  - `mas_despliegue.subproyecto.linea.tiempo.respuesta`: Timer de latencia en milisegundos.
- **Trazabilidad Distribuida:** Encabezados W3C Trace Context (`traceparent`) inyectados hacia AWS X-Ray.

---

## 9. Matriz de Pruebas Unitarias y de Integración

| Test ID | Tipo de Prueba | Componente / Método Evaluado | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **UT-MAS-061-01** | Unitaria | `listarConfiguraciones` | Paginación por defecto sin filtros | Retorna `PaginaRespuesta` con 25 elementos |
| **UT-MAS-061-02** | Unitaria | `listarConfiguraciones` | Filtrado por ID de Subproyecto | Genera cláusula SQL `slc.id_subproyecto = ?` |
| **UT-MAS-061-03** | Unitaria | `obtenerCatalogosFiltros` | Carga de opciones de selectores | Retorna 3 listas no vacías para filtros |
| **IT-MAS-061-01** | Integración | `GET .../subproyectos-lineas` | Petición con token JWT y scope válido | Retorna HTTP 200 en menos de 150 ms |
| **IT-MAS-061-02** | Integración | `GET .../subproyectos-lineas` | Petición sin token de autenticación | Retorna HTTP 401 Unauthorized |

---

## 10. Lineamientos CoE y Consideraciones de Despliegue Cloud

- **Gobierno API:** Convención estricta REST/JSON, URIs en kebab-case, atributos camelCase, DTOs inmutables con Records.
- **Rendimiento:** Índice compuesto `idx_subproy_linea_busqueda` sobre `(id_subproyecto, id_lineaopex_fase, estado)` garantiza scans indexados sin table scans.
- **FinOps CoE:** Consultas `readOnly = true` con streaming de conexiones JDBC en Aurora PostgreSQL.

