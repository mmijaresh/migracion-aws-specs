---
id: HU-SIT-001-tecnica
title: Especificación Técnica -- Consulta y Listado de Códigos Únicos en Grilla Principal
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
  - empresas
prerequisites: []
applicable_business_rules:
  - RN-GLO-002
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-007
  - RN-SIT-008
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-001 -- Especificación Técnica
## Consulta y Listado de Códigos Únicos en Grilla Principal

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña la arquitectura de backend para la consulta paginada, ordenamiento y filtrado multicriterio del inventario maestro de sitios en el microservicio `ms-sites-inventory`.

El servicio atiende a más de 17,900 registros de estaciones y sitios de infraestructura móvil, implementando consultas dinámicas no bloqueantes con Spring Data JPA Specifications sobre Amazon Aurora Serverless v2, segregación multitenant por empresa inyectada desde el token JWT (`RN-SIT-005`) y exposición de contratos OpenAPI 3.0.

```
                 [ Angular 17+ Frontend (/uniquecodes) ]
                                  │
                                  ▼ (HTTPS / OAuth2 JWT Bearer)
                    [ AWS Application Load Balancer ]
                                  │
                                  ▼
                 [ ms-sites-inventory (ECS Fargate) ]
               ├── SitioBusquedaController
               ├── SitioBusquedaSpecificationBuilder
               └── SitioBusquedaService
                                  │
                                  ▼ (Connection Pool HikariCP)
                 [ PostgreSQL Aurora Serverless v2 ]
                 - site.sitio (índices compuestos)
                 - site.empresa
```

---

## 2. Parámetros de Infraestructura y Seguridad

| Parámetro | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21 LTS, Spring Boot 3.3.x |
| **Base de Datos** | Aurora PostgreSQL Serverless v2 | Cluster Multi-AZ, Read-Replica para consultas analíticas |
| **Seguridad** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Permisos RBAC** | `sites-inventory:sitios:leer` | Concedido al rol o perfil con `Visualizar Codigo Unico` |
| **Manejo de Errores** | RFC 7807 Problem Details | Control de excepciones unificado con `@RestControllerAdvice` |

---

## 3. Contratos de Integración (REST OpenAPI 3.0)

### 3.1 Endpoint de Búsqueda Paginada y Filtrada
* **Método y Ruta:** `POST /api/v1/sites-inventory/sitios/busqueda`
* **Content-Type Solicitud:** `application/json`
* **Content-Type Respuesta:** `application/json`

#### Request Body DTO (`BusquedaSitiosRequestDTO.java`):
```json
{
  "filtros": {
    "codigosUnicos": ["PI00900", "AR00864"],
    "nombreEstacion": "LA_TORRE",
    "tipoEstacion": "EBC",
    "estadoGlobal": "ACTIVO",
    "operatividadGlobal": "OPERATIVO",
    "renta": "Con renta[infra]",
    "fechaTraficoNula": true,
    "fechaTrafico": null,
    "fechaPesNula": false,
    "fechaPes": null,
    "disolucionContractual": "Plazo forzoso",
    "propietarioServicio": "TDP"
  },
  "paginacion": {
    "pagina": 0,
    "tamanio": 10,
    "ordenarPor": "codigoUnico",
    "direccion": "ASC"
  }
}
```

#### Response 200 OK (`PageResponseDTO<SitioGrillaDTO>.java`):
```json
{
  "contenido": [
    {
      "codigoUnico": "PI00900",
      "tipoEstacion": "EBC",
      "nombreEstacion": "LA_TORRE_REEM",
      "estadoGlobal": "ACTIVO",
      "operatividadGlobal": "OPERATIVO",
      "estadoReqAlta": "finalizado-implementacion",
      "propietarioInfra": "TELEFONICA DEL PERU S.A.A."
    }
  ],
  "totalElementos": 17898,
  "totalPaginas": 1790,
  "paginaActual": 0,
  "tamanioPagina": 10
}
```

#### Response 403 Forbidden (`MSG-SIT-ERR-009`):
```json
{
  "tipo": "https://api.hublean.com/errores/acceso-denegado",
  "codigo": "MSG-SIT-ERR-009",
  "titulo": "Permisos Insuficientes",
  "detalle": "No cuenta con los permisos requeridos para ejecutar esta acción.",
  "status": 403,
  "timestamp": "2026-09-30T15:45:00Z"
}
```

---

## 4. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador / Gestor
    participant UI as Angular 17+ Frontend
    participant GW as AWS ALB / Gateway
    participant Ctrl as SitioBusquedaController
    participant Svc as SitioBusquedaService
    participant Spec as SitioSpecificationBuilder
    participant DB as Aurora PostgreSQL (Read Replica)

    Operador->>UI: Ingresa a /uniquecodes o pulsa 'FILTRAR'
    UI->>GW: POST /api/v1/sites-inventory/sitios/busqueda + JWT Bearer
    GW->>Ctrl: Enrutar petición autenticada
    
    Ctrl->>Ctrl: Validar permiso 'sites-inventory:sitios:leer' (RN-SIT-001)
    alt Token sin permiso
        Ctrl-->>UI: 403 Forbidden (MSG-SIT-ERR-009)
        UI-->>Operador: Alerta de acceso denegado
    else Token Autorizado
        Ctrl->>Svc: buscarSitiosPaginados(busquedaDTO, userSecurityContext)
        Svc->>Spec: buildSpecification(filtros, idEmpresa)
        Note over Spec: Inyectar segregación por idEmpresa si es EECC (RN-SIT-005)<br/>Construir predicados AND (tipo, estado, nulos) (RN-SIT-007, RN-SIT-008)
        Spec-->>Svc: Specification<SitioEntity> armada
        
        Svc->>DB: sitioRepository.findAll(spec, pageable)
        DB-->>Svc: Page<SitioEntity> (10 registros + totalElementos)
        
        Svc->>Svc: Mapear entidades a PageResponseDTO<SitioGrillaDTO>
        Svc-->>Ctrl: PageResponseDTO con badges de Estado/Operatividad (RN-SIT-002)
        Ctrl-->>UI: HTTP 200 OK con payload JSON
        UI-->>Operador: Renderizar grilla paginada y resumen de páginas
    end
```

---

## 5. Diseño de Base de Datos (DDL PostgreSQL Aurora)

```sql
CREATE SCHEMA IF NOT EXISTS site;

CREATE TABLE IF NOT EXISTS site.sitio (
    id_sitio BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(20) NOT NULL UNIQUE,
    nombre_estacion VARCHAR(150) NOT NULL,
    tipo_estacion VARCHAR(30) NOT NULL,
    estado_global VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    operatividad_global VARCHAR(20) NOT NULL DEFAULT 'OPERATIVO',
    estado_requerimiento_alta VARCHAR(50),
    renta_infra VARCHAR(30),
    renta_piso VARCHAR(30),
    fecha_trafico DATE,
    fecha_pes DATE,
    disolucion_contractual VARCHAR(50),
    propietario_servicio VARCHAR(80),
    propietario_infra VARCHAR(100),
    id_empresa BIGINT NOT NULL,
    activo BOOLEAN NOT NULL DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_sitio_estado_global CHECK (estado_global IN ('ACTIVO', 'INACTIVO')),
    CONSTRAINT chk_sitio_operatividad CHECK (operatividad_global IN ('OPERATIVO', 'INOPERATIVO'))
);

-- Índices de alto rendimiento para búsqueda y filtrado dinámico
CREATE INDEX IF NOT EXISTS idx_sitio_codigo_unico ON site.sitio (codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitio_nombre ON site.sitio USING gin (to_tsvector('spanish', nombre_estacion));
CREATE INDEX IF NOT EXISTS idx_sitio_filtros_combinados ON site.sitio (id_empresa, tipo_estacion, estado_global, operatividad_global);
CREATE INDEX IF NOT EXISTS idx_sitio_fecha_trafico_nula ON site.sitio (id_empresa) WHERE fecha_trafico IS NULL;
CREATE INDEX IF NOT EXISTS idx_sitio_fecha_pes_nula ON site.sitio (id_empresa) WHERE fecha_pes IS NULL;
```

---

## 6. Lógica de Predicados Dinámicos (Spring Boot 3.3.x)

```java
@Component
public class SitioSpecificationBuilder {

    public Specification<SitioEntity> build(FiltrosSitioDTO filtros, Long idEmpresaUsuario, boolean esAdminGlobal) {
        return (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            // RN-SIT-005: Segregación estricta por empresa
            if (!esAdminGlobal && idEmpresaUsuario != null) {
                predicates.add(cb.equal(root.get("idEmpresa"), idEmpresaUsuario));
            }

            // Filtro multiselección de códigos únicos
            if (filtros.getCodigosUnicos() != null && !filtros.getCodigosUnicos().isEmpty()) {
                predicates.add(root.get("codigoUnico").in(filtros.getCodigosUnicos()));
            }

            // Búsqueda por nombre de estación (LIKE case-insensitive)
            if (StringUtils.hasText(filtros.getNombreEstacion())) {
                predicates.add(cb.like(cb.lower(root.get("nombreEstacion")), "%" + filtros.getNombreEstacion().toLowerCase() + "%"));
            }

            // Filtros de estado y operatividad (RN-SIT-002)
            if (StringUtils.hasText(filtros.getEstadoGlobal())) {
                predicates.add(cb.equal(root.get("estadoGlobal"), filtros.getEstadoGlobal()));
            }
            if (StringUtils.hasText(filtros.getOperatividadGlobal())) {
                predicates.add(cb.equal(root.get("operatividadGlobal"), filtros.getOperatividadGlobal()));
            }

            // RN-SIT-008: Banderas de fechas nulas
            if (Boolean.TRUE.equals(filtros.getFechaTraficoNula())) {
                predicates.add(cb.isNull(root.get("fechaTrafico")));
            } else if (filtros.getFechaTrafico() != null) {
                predicates.add(cb.equal(root.get("fechaTrafico"), filtros.getFechaTrafico()));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };
    }
}
```

---

## 7. Consideraciones de Rendimiento y CoE Lineamientos

1. **CoE API & Base de Datos:** Paginación estricta mediante `Pageable` con tamaño de página predeterminado de 10 elementos y máximo de 100, evitando lecturas totales en memoria de los 17,900 registros.
2. **CoE DevSecOps & Seguridad:** Inyección de `id_empresa` obtenida de los claims verificados del JWT, imposibilitando inyecciones de parámetros que alteren la visibilidad institucional (`RN-SIT-005`).
3. **CoE Observabilidad:** Métricas de latencia de consulta (`sites_inventory_query_duration_seconds`) registradas vía Micrometer hacia AWS CloudWatch.
