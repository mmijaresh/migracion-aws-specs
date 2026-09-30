---
id: HU-SIT-002
title: "Especificación Técnica: Microservicio de Consulta y Ficha Técnica de Sitio"
domain: sites_inventory
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-SIT-002 -- Especificación Técnica: Microservicio de Consulta y Ficha Técnica de Sitio

> **Audiencia:** Arquitectos de Software, Desarrolladores Backend (Java / Spring Boot), Desarrolladores Frontend (Angular), Ingenieros DevOps / SRE y QA Automation.  
> **Microservicio Responsable:** `ms-sitios-inventory`  
> **Dominio / Bounded Context:** `sites_inventory`  
> **Estado:** DoR Cumplido / Listo para Implementación  
> **Última Actualización:** 2026-09-17  

---

## 1. Resumen Ejecutivo de Arquitectura

La historia `HU-SIT-002` implementa la funcionalidad de consulta consolidada y navegación reactiva para la ficha técnica de un sitio en el microservicio `ms-sitios-inventory`.

Aspectos técnicos clave:
- **Lectura Agregada Optimizada:** Recupera en un único payload agregado los datos maestros de la estación (`sitios`), las especificaciones de soporte estructural (`torres_sitio`) y la titularidad de activos (`infraestructuras_sitio`).
- **Carga de Pestaña Actividades:** La pestaña Actividades expone el endpoint secundario (`/api/v1/sitios/{codigoUnico}/actividades`) que, alineado al comportamiento As-Is, retorna una estructura vacía con la señal informativa `MSG-SIT-INF-003` ("Sin datos registrados."), y delega la visualización del contenedor Documentos a la verificación del permiso RBAC `Ver Documentos` (`RN-SIT-026`).
- **Seguridad y Segregación Empresarial (`RN-SIT-005`):** Aplicación de filtros a nivel de repositorio JPA basados en el claim `companyId` del token JWT para usuarios externos.
- **Auditoría de Acceso (`RN-SIT-025`):** Registro de eventos de auditoría mediante interceptor AOP de Spring para trazabilidad de consultas sobre infraestructuras críticas.

---

## 2. Arquitectura de Componentes y Stack Tecnológico

| Capa | Tecnología / Estándar | Rol en la Solución |
| :--- | :--- | :--- |
| **Frontend** | Angular 17+ / TypeScript / RxJS | Microfrontend de Sites Inventory con componentes enrutados (`SiteDetailComponent`, tabs reactivos). |
| **API Gateway** | AWS API Gateway / Spring Cloud Gateway | Enrutamiento perimetral, validación de tokens JWT y rate limiting. |
| **Backend** | Spring Boot 3.3.x / Java 21 LTS | Microservicio `ms-sitios-inventory` con arquitectura hexagonal (Puertos y Adaptadores). |
| **Persistencia** | PostgreSQL 15+ (Amazon Aurora) | Base de datos relacional con réplicas de lectura (Read Replicas). |
| **Caché Distribuida** | Redis 7.x (Amazon ElastiCache) | Caché de segundo nivel para datos maestros de sitios poco volátiles (TTL 15 min). |
| **Mensajería** | Apache Kafka / Amazon MSK | Publicación de eventos de auditoría y telemetría de consultas. |

---

## 3. Contrato de Integración REST (OpenAPI 3.0)

### 3.1 Consulta de Ficha Agregada de Sitio

```http
GET /api/v1/sitios/{codigoUnico} HTTP/1.1
Host: api.plandeobras.telefonica.com.pe
Authorization: Bearer <jwt_token>
X-Correlation-Id: e4a78c1b-29cf-4a33-8a94-4d89fae091b2
Accept: application/json
```

#### Respuestas HTTP:
- `200 OK`: Ficha técnica encontrada y serializada.
- `400 Bad Request`: Formato de Código Único inválido.
- `401 Unauthorized`: Token ausente, revocado o expirado.
- `403 Forbidden`: Usuario sin permisos o perteneciente a empresa no propietaria del sitio (`RN-SIT-005`).
- `404 Not Found`: Código Único no existente en la base de datos (`RN-SIT-009`, `MSG-SIT-ERR-004`).

#### Payload de Respuesta (`200 OK`):

```json
{
  "codigoUnico": "AR00863",
  "nombreEstacion": "OCONA_REEM",
  "tipoEstacion": "EBC",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "estadoReqAlta": "finalizado-implementacion",
  "ubicacion": {
    "departamento": "AREQUIPA",
    "provincia": "CAMANA",
    "distrito": "OCONA",
    "direccionPredio": "CALLE PRINCIPAL S/N - PREDIO EL CARMEN",
    "coordenadas": {
      "latitud": -16.425120,
      "longitud": -73.104580
    }
  },
  "operacion": {
    "fechaPes": "2021-04-15",
    "fechaTrafico": "2021-04-20",
    "condicionRenta": "Predio Arrendado",
    "disolucionContractual": null
  },
  "torre": {
    "tipoTorre": "Autosoportada",
    "alturaMetros": 30.00,
    "titularidad": "Propiedad Integratel",
    "instalador": "CONTRATA_TORRES_SUR_SAC",
    "torreroResponsable": "TORRERO_OFICIAL_01",
    "fechaInstalacion": "2021-02-10"
  },
  "infraestructura": {
    "propietarioServicio": "TDP",
    "propietarioInfraestructura": "INTEGRATEL",
    "instalacionPublica": false,
    "suministroEnergia": {
      "tipoAcometida": "AC_COMERCIAL",
      "respaldoDc": "BATERIAS_LITIO_Y_GENERADOR",
      "estadoEnergia": "VALIDADO"
    }
  }
}
```

### 3.2 Consulta de Estado de Actividades y Expediente Documental

```http
GET /api/v1/sitios/{codigoUnico}/actividades?page=0&size=10&sort=fechaRegistro,desc HTTP/1.1
Host: api.plandeobras.telefonica.com.pe
Authorization: Bearer <jwt_token>
X-Correlation-Id: e4a78c1b-29cf-4a33-8a94-4d89fae091b2
Accept: application/json
```

#### Payload de Respuesta (`200 OK` - Comportamiento As-Is sin datos registrados):

```json
{
  "content": [],
  "pageable": {
    "pageNumber": 0,
    "pageSize": 10
  },
  "totalElements": 0,
  "totalPages": 0,
  "last": true,
  "mensajeInformativo": "Sin datos registrados."
}
```

> 🛡️ **Gobernanza del Contenedor 'Documentos' (`RN-SIT-026`):**  
> La visualización de expedientes dentro de la pestaña Actividades requiere el scope `sites_inventory:documents:read` otorgado por el permiso `Ver Documentos` del microservicio `ms-document-manager`. Si el token carece de dicho scope, el frontend renderiza el contenedor bloqueado con la advertencia: `"Usted no tiene permisos para ver esta sección"` (`MSG-SIT-WRN-001`).

---

## 4. Modelo de Datos Relacional (PostgreSQL DDL)

```sql
-- Tabla principal de Sitios / Códigos Únicos
CREATE TABLE IF NOT EXISTS sitios (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(30) NOT NULL,
    nombre_estacion VARCHAR(150) NOT NULL,
    tipo_estacion VARCHAR(50) NOT NULL,
    estado_global VARCHAR(30) NOT NULL DEFAULT 'ACTIVO',
    operatividad_global VARCHAR(30) NOT NULL DEFAULT 'OPERATIVO',
    estado_req_alta VARCHAR(60),
    departamento VARCHAR(80) NOT NULL,
    provincia VARCHAR(80) NOT NULL,
    distrito VARCHAR(80) NOT NULL,
    direccion_predio TEXT,
    latitud NUMERIC(10, 6),
    longitud NUMERIC(10, 6),
    fecha_pes DATE,
    fecha_trafico DATE,
    condicion_renta VARCHAR(80),
    disolucion_contractual VARCHAR(255),
    empresa_propietaria_id BIGINT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_sitios_codigo_unico UNIQUE (codigo_unico)
);

-- Atributos de Soporte Estructural y Torre
CREATE TABLE IF NOT EXISTS torres_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL REFERENCES sitios(id) ON DELETE CASCADE,
    tipo_torre VARCHAR(80) NOT NULL,
    altura_metros NUMERIC(6, 2) NOT NULL,
    titularidad VARCHAR(100) NOT NULL,
    instalador VARCHAR(150),
    torrero_responsable VARCHAR(120),
    fecha_instalacion DATE,
    CONSTRAINT uq_torres_sitio_sitio UNIQUE (sitio_id)
);

-- Titularidad e Infraestructura del Sitio
CREATE TABLE IF NOT EXISTS infraestructuras_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL REFERENCES sitios(id) ON DELETE CASCADE,
    propietario_servicio VARCHAR(100) NOT NULL DEFAULT 'TDP',
    propietario_infraestructura VARCHAR(100) NOT NULL DEFAULT 'INTEGRATEL',
    instalacion_publica BOOLEAN NOT NULL DEFAULT FALSE,
    tipo_acometida VARCHAR(60),
    respaldo_dc VARCHAR(100),
    estado_energia VARCHAR(40),
    CONSTRAINT uq_infraestructuras_sitio UNIQUE (sitio_id)
);

-- Bitácora de Actividades y Mantenimientos del Sitio
CREATE TABLE IF NOT EXISTS actividades_sitio (
    id BIGSERIAL PRIMARY KEY,
    sitio_id BIGINT NOT NULL REFERENCES sitios(id) ON DELETE CASCADE,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tipo_actividad VARCHAR(100) NOT NULL,
    codigo_requerimiento VARCHAR(60),
    responsable_ejecucion VARCHAR(150) NOT NULL,
    estado_actividad VARCHAR(50) NOT NULL,
    observaciones TEXT
);

-- Auditoría de Accesos y Consultas (RN-SIT-025)
CREATE TABLE IF NOT EXISTS auditorias_consulta_sitio (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(30) NOT NULL,
    usuario_id VARCHAR(80) NOT NULL,
    empresa_id BIGINT,
    ip_origen VARCHAR(45) NOT NULL,
    pestaña_consultada VARCHAR(50) NOT NULL,
    fecha_consulta TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Índices de Rendimiento
CREATE INDEX IF NOT EXISTS idx_sitios_codigo_unico ON sitios(codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitios_empresa ON sitios(empresa_propietaria_id);
CREATE INDEX IF NOT EXISTS idx_actividades_sitio_lookup ON actividades_sitio(sitio_id, fecha_registro DESC);
CREATE INDEX IF NOT EXISTS idx_auditorias_consulta ON auditorias_consulta_sitio(codigo_unico, fecha_consulta DESC);
```

---

## 5. Diagrama de Secuencia E2E (Mermaid nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Gestor / Contratista
    participant UI as Angular SPA (Sites Inventory)
    participant GW as AWS API Gateway
    participant MS as ms-sitios-inventory
    participant Cache as Redis ElastiCache
    participant DB as PostgreSQL Aurora
    participant Kafka as Apache MSK

    User->>UI: Clic en "Ver Detalle" (/uniquecodes/AR00863)
    UI->>GW: GET /api/v1/sitios/AR00863 (Bearer JWT)
    GW->>MS: Enruta con X-Correlation-Id y User Context
    
    MS->>Cache: GET sitio:AR00863
    alt Existe en Caché Redis
        Cache-->>MS: Payload serializado
    else Miss en Caché
        MS->>DB: SELECT con JOIN sitios, torres_sitio, infraestructuras_sitio
        alt Sitio No Existe
            DB-->>MS: 0 filas retornadas
            MS-->>GW: 404 Not Found (MSG-SIT-ERR-004)
            GW-->>UI: 404 Not Found
            UI-->>User: Despliega alerta: Código Único no existe
        else Sitio Existe
            DB-->>MS: Record agregado
            MS->>Cache: SETEX sitio:AR00863 TTL=900s
        end
    end

    opt Validación RN-SIT-005 (Segregación Empresarial)
        MS->>MS: Validar claim companyId vs empresa_propietaria_id
        alt No coincide y es Contratista Externo
            MS-->>GW: 403 Forbidden (MSG-ERR-001)
            GW-->>UI: 403 Forbidden
            UI-->>User: Alerta de acceso denegado
        end
    end

    MS--)Kafka: Publish Event audit.sites.consulted (RN-SIT-025)
    MS-->>GW: 200 OK (SitioDetalleResponseDTO)
    GW-->>UI: 200 OK
    UI-->>User: Renderiza Ficha Técnica (Pestaña "Información Básica" activa)

    opt Usuario navega a Pestaña "Actividades"
        User->>UI: Clic en Tab "Actividades"
        UI->>GW: GET /api/v1/sitios/AR00863/actividades?page=0&size=10
        GW->>MS: Enruta petición
        MS->>DB: SELECT actividades_sitio WHERE sitio_id = ? ORDER BY fecha_registro DESC
        DB-->>MS: 0 registros retornados (vacío)
        MS-->>GW: 200 OK (Empty Page, MSG-SIT-INF-003)
        GW-->>UI: 200 OK
        UI-->>User: Despliega bloque "Registro de actividades" con "Sin datos registrados."
        
        alt Usuario carece de permiso "Ver Documentos" (RN-SIT-026)
            UI-->>User: Despliega bloque "Documentos" con "Usted no tiene permisos para ver esta sección"
        else Usuario posee permiso "Ver Documentos"
            UI->>GW: GET /api/v1/sitios/AR00863/documentos
            GW-->>UI: 200 OK (Expediente Documental)
            UI-->>User: Renderiza lista de documentos adjuntos
        end
    end
```

---

## 6. Lógica de Negocio y Algoritmos Backend

### 6.1 Servicio de Aplicación (`SitioConsultaService`)
1. **Extracción de Contexto de Seguridad:** Obtiene el `SecurityContext` de Spring. Si el rol es `ROLE_CONTRATISTA`, extrae el `companyId` del usuario.
2. **Búsqueda Agregada:** Invoca el repositorio JPA optimizado con `@EntityGraph` para evitar problemas de consultas $N+1$ sobre `torre` e `infraestructura`.
3. **Validación de Existencia:** Si el resultado es nulo, lanza `ResourceNotFoundException("MSG-SIT-ERR-004", codigoUnico)`.
4. **Validación de Segregación:** Si el usuario es contratista y `sitio.getEmpresaPropietariaId() != userCompanyId`, lanza `AccessDeniedException("MSG-ERR-001")`.
5. **Auditoría Asíncrona:** Emite un evento interno de Spring (`SitioConsultadoEvent`) que un listener asíncrono persiste en `auditorias_consulta_sitio` y publica al bus de eventos.

---

## 7. Eventos Asíncronos y FastData (Kafka / CloudEvents)

- **Tópico Kafka:** `telefónica.sites.telemetria.consultas.v1`
- **Esquema:** CloudEvents v1.0
- **Estructura del Evento:**

```json
{
  "specversion": "1.0",
  "type": "pe.com.telefonica.sites.site.consulted",
  "source": "ms-sitios-inventory",
  "id": "c7a80b19-89b2-4d22-95f0-61f67f22e8d4",
  "time": "2026-09-17T12:35:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoUnico": "AR00863",
    "usuarioId": "US_JPEREZ",
    "empresaId": 104,
    "ipOrigen": "10.240.15.88",
    "tipoAcceso": "DETALLE_COMPLETO"
  }
}
```

---

## 8. Estrategia de Caching y Resiliencia

- **Caché en Redis:** Llave `sites:detail:{codigoUnico}` con TTL de 15 minutos. Invalidation automática ante eventos de modificación (`site.updated`).
- **Resiliencia con Resilience4j:** Circuit Breaker configurado sobre las llamadas a Aurora Read Replica con fallback a caché degradada en caso de degradación de red.

---

## 9. Seguridad, Auditoría y Observabilidad (CoE)

- **Gobernanza API (CoE):** Endpoints bajo `/api/v1/sitios/`, autenticación OAuth2 con tokens JWT emitidos por el IdP central.
- **DevSecOps y Seguridad:** Análisis estático SAST con SonarQube, escaneo de dependencias con Trivy, prevención de inyección SQL mediante Spring Data JPA parametrizado.
- **Observabilidad:**
  - Métricas Micrometer: `sites.detail.requests.total`, `sites.detail.latency`.
  - Trazas distribuidas con OpenTelemetry y AWS X-Ray correlacionadas por `X-Correlation-Id`.

---

## 10. Estrategia de Pruebas Automatizadas

- **Pruebas Unitarias (JUnit 5 + Mockito):** Cobertura de lógica de negocio, validaciones de código único y control de acceso por empresa ($\ge 85\%$ line coverage).
- **Pruebas de Integración (Testcontainers + PostgreSQL/Redis):** Validación de consultas agregadas, índices y manejo de transacciones.
- **Pruebas de Contrato (Pact / Spring Cloud Contract):** Verificación de esquemas OpenAPI entre frontend y backend.
- **Pruebas E2E (Cypress / Playwright):** Validación de navegación entre pestañas y mensaje de código no encontrado.

---

## 11. Quality Gates y Criterios de Aceptación Técnica (DoD)

- [x] Contrato OpenAPI 3.0 documentado con esquemas JSON y códigos de estado HTTP estándar.
- [x] Esquema DDL PostgreSQL con tipos de datos estándar, constraints de integridad referencial e índices de cobertura.
- [x] Diagrama de secuencia E2E modelado en Mermaid nativo cumpliendo directivas poka-yoke.
- [x] Segregación empresarial implementada a nivel de servicio y repositorio (`RN-SIT-005`).
- [x] Registro de auditoría asíncrono implementado (`RN-SIT-025`).
