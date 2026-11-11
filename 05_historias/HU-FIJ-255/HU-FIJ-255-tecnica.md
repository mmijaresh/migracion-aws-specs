---
id: "HU-FIJ-255"
title: "Especificación Técnica: Despliegue de Modal y Resolución Territorial de Central y EECC"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
status: "Validado_Funcional"
priority: "High"
technical_stack:
  frontend: "Angular 18+ (Reactive Forms / Signals / Tailwind CSS)"
  backend: "Genesis / Spring Boot 3 (Java 21 LTS)"
  database: "PostgreSQL 15+ (Amazon Aurora Serverless v2)"
  cache: "Amazon ElastiCache Redis 7.x"
  event_broker: "Apache Kafka (AWS MSK)"
last_updated: "2026-11-11"
---

# Especificación Técnica: HU-FIJ-255 — Despliegue de Modal y Resolución Territorial de Central y EECC

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo de persistencia relacional en Amazon Aurora Serverless v2 PostgreSQL y servicios REST stateless para el componente de apertura del modal interactivo "AGREGAR PLAN OBRA", selectores en cascada reactiva de proyectos y subproyectos de Planta Interna, y resolución territorial determinística de centrales, zonales y empresas colaboradoras bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** (`planta_interna`).

Este componente sustituye de forma definitiva el código monolítico legacy implementado en PHP CodeIgniter 3 (`cf_plan_obra/C_planobra_pi.php`, métodos `getEECCPI`, `getZonalPI`) y la vista acoplada `vf_plan_obra/v_registro_individual_pi.php`. La solución objetivo desacopla la lógica de presentación en un cliente SPA desarrollado en **Angular 18+**, orquestado por microservicios en **Spring Boot 3 (Java 21 LTS)**, protegidos mediante **Spring Security OAuth2 Resource Server** y acelerados mediante **Amazon ElastiCache Redis** para el catálogo maestro de 935 sitios técnicos.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo Backend:** AWS ECS Fargate (`fija-planta-interna-service`), cluster multi-AZ con autoescalado de tareas basado en consumo de CPU y memoria.
* **Base de Datos Relacional:** Amazon Aurora Serverless v2 (PostgreSQL 15+), configuración Multi-AZ con réplicas de lectura automáticas (0.5 a 16 ACUs).
* **Caché Distribuida:** Amazon ElastiCache Redis 7.x (Cluster Mode Enabled) para almacenamiento en memoria del catálogo maestro de 935 centrales telefónicas y nodos MDF.
* **Broker de Eventos:** Amazon Managed Streaming for Apache Kafka (Amazon MSK), tópico `telecom.fija.planta-interna.auditoria.v1`.
* **Seguridad y Gestión de Identidad:** AWS Cognito User Pools / WSO2 Identity Server federado con protocolo OpenID Connect (OIDC) y tokens JWT RFC 7519.
* **API Gateway:** Kong Gateway Enterprise / AWS API Gateway con rate limiting y políticas de throttling.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    catalogo:
      tipo-planta-pin-id: 2
      centrales-cache-ttl-minutes: 1440
      eecc-excluida-id: 11
    seguridad:
      permiso-estandar-claim: "fija:pin:gestor"
      permiso-sin-zona-claim: "fija:pin:nacional"
      perfil-contratista-id: 123
    kafka:
      topic-auditoria: "telecom.fija.planta-interna.auditoria.v1"
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.postgresql` | `DataSourceHealthIndicator` | `UP` | Conexión caída al cluster Aurora o latencia de query > 1000 ms. (Severidad: Crítica). | Fallover automático a réplica de lectura Aurora. Reintentos con HikariCP. |
| `cache.redis.centrales` | `RedisHealthIndicator` | `UP` | Imposibilidad de conectar a ElastiCache o timeout > 500 ms. (Severidad: Alta). | Degradación graceful: fallback automático a consulta directa a base de datos Aurora. |
| `security.jwt.decoder` | `JwtDecoderHealthCheck` | `UP` | Error de conexión con JWKS endpoint de Cognito. (Severidad: Alta). | Empleo de claves JWKS cacheadas con TTL de 24 horas y reintento con backoff exponencial. |
| `kafka.msk.producer` | `KafkaHealthIndicator` | `UP` | Broker MSK inaccesible para eventos de auditoría. (Severidad: Media). | Buffer local en disco con Circuit Breaker Resilience4j y reintentos asíncronos. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El componente opera bajo un patrón de consumo reactivo desacoplado en Angular 18 con Signals y servicios REST stateless en Spring Boot 3:

1. **Apertura y Carga Inicial:** Al hacer clic en `#btnOpenModalAdd`, el cliente Angular 18 invoca `GET /api/v1/fija/planta-interna/proyectos-activos`. El backend valida el token JWT (`fija:pin:gestor` o `fija:pin:nacional`) y consulta en Aurora los proyectos con `id_tipo_planta = 2`.
2. **Cascada de Subproyectos:** Al seleccionar un proyecto, un Signal de Angular dispara `GET /api/v1/fija/proyectos/{idProyecto}/subproyectos-pin`. El selector de subproyecto se habilita reactivamente.
3. **Catálogo de Centrales y Caché:** El selector `#cboCentral` consume `GET /api/v1/fija/centrales`. Dicho catálogo (935 registros) se encuentra cacheado en Redis (`centrales::lista_completa`) con TTL de 24 horas, garantizando latencias menores a 15 ms en $p95$.
4. **Resolución Territorial Determinística:** Al seleccionar una central, el frontend invoca `GET /api/v1/fija/centrales/{idCentral}/resolucion-territorial?modoSinRestriccion={bool}`.
   * El backend evalúa la zonal y la EECC natural asociada según la tabla `fija_catalogo.central`.
   * Si `modoSinRestriccion == false`, retorna la EECC fija con bandera `permiteSeleccionLibreEECC: false`.
   * Si `modoSinRestriccion == true`, el backend verifica que el token JWT del usuario contenga el claim `fija:pin:nacional` (`REF-604`). Si es válido, retorna `permiteSeleccionLibreEECC: true`, permitiendo al cliente desplegar la lista completa de contratas obtenidas de `GET /api/v1/fija/empresas-colaboradoras`.

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad OIDC`: code--> `401`:message->`Token JWT expirado, ausente o con firma criptográfica inválida.`
* `Autorización RBAC`: code--> `403`:message->`MSG-SEC-001: Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna.`
* `Validación Subproyecto`: code--> `422`:message->`MSG-FIJ-9203: Seleccionar subproyecto.`
* `Central No Encontrada`: code--> `404`:message->`Central técnica no identificada en el catálogo maestro de sitios.`
* `Resolución Conforme`: code--> `200`:message->`Datos territoriales y de contrata resueltos exitosamente.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Permitidos | Parámetros Principales | Propósito y Reglas |
|---|:---:|---|---|---|
| `/api/v1/fija/planta-interna/proyectos-activos` | `GET` | `fija:pin:gestor` / `fija:pin:nacional` | Ninguno | Retorna proyectos activos clasificados estrictamente como Planta Interna (`idTipoPlanta = 2`). |
| `/api/v1/fija/proyectos/{idProyecto}/subproyectos-pin` | `GET` | `fija:pin:gestor` / `fija:pin:nacional` | `idProyecto` (path, integer) | Retorna subproyectos activos dependientes del proyecto PIN seleccionado. |
| `/api/v1/fija/centrales` | `GET` | `fija:pin:gestor` / `fija:pin:nacional` | `query` (query, opcional, texto/código) | Retorna catálogo de 935 sitios técnicos con soporte de búsqueda predictiva. Acelerado por Redis. |
| `/api/v1/fija/centrales/{idCentral}/resolucion-territorial` | `GET` | `fija:pin:gestor` / `fija:pin:nacional` | `idCentral` (path, integer), `modoSinRestriccion` (query, boolean) | Resuelve determinísticamente Zonal y EECC natural. Evalúa claim para permitir o bloquear cambio de EECC. |
| `/api/v1/fija/empresas-colaboradoras` | `GET` | `fija:pin:nacional` | Ninguno | Retorna catálogo nacional de EECC homologadas para selección libre en modalidad sin restricción. Excluye EECC ID 11. |

---

## 6. Esquema de Payloads JSON

### 6.1 Response 200 OK: GET `/api/v1/fija/planta-interna/proyectos-activos`

```json
[
  {
    "idProyecto": 52,
    "codigoProyecto": "PRY-PIN-052",
    "nombreProyecto": "CABECERAS BANDA ANCHA",
    "idTipoPlanta": 2,
    "tipoPlantaDesc": "PLANTA INTERNA",
    "activo": true
  },
  {
    "idProyecto": 58,
    "codigoProyecto": "PRY-PIN-058",
    "nombreProyecto": "DESMANTELAMIENTOS Y APAGADOS",
    "idTipoPlanta": 2,
    "tipoPlantaDesc": "PLANTA INTERNA",
    "activo": true
  }
]
```

### 6.2 Response 200 OK: GET `/api/v1/fija/proyectos/52/subproyectos-pin`

```json
[
  {
    "idSubproyecto": 310,
    "idProyecto": 52,
    "codigoSubproyecto": "SP-CBA-001",
    "nombreSubproyecto": "ADECUACION DE SALA",
    "cantFactor": 15,
    "activo": true
  },
  {
    "idSubproyecto": 312,
    "idProyecto": 52,
    "codigoSubproyecto": "SP-CBA-002",
    "nombreSubproyecto": "AMPLIACION DE RACKS",
    "cantFactor": 8,
    "activo": true
  }
]
```

### 6.3 Response 200 OK: GET `/api/v1/fija/centrales/120/resolucion-territorial?modoSinRestriccion=false` (Modalidad Estándar)

```json
{
  "idCentral": 120,
  "codigoCentral": "AR1E",
  "nombreCentral": "15 DE ENERO",
  "idZonal": 8,
  "nombreZonal": "AREQUIPA",
  "idJefatura": 2,
  "nombreJefatura": "JEFATURA PROVINCIA SUR",
  "idEmpresaColab": 3,
  "nombreEmpresaColab": "DOMINION",
  "permiteSeleccionLibreEECC": false,
  "modoOperativo": "ESTANDAR_CON_RESTRICCION"
}
```

### 6.4 Response 200 OK: GET `/api/v1/fija/centrales/120/resolucion-territorial?modoSinRestriccion=true` (Modalidad Sin Restricción)

```json
{
  "idCentral": 120,
  "codigoCentral": "AR1E",
  "nombreCentral": "15 DE ENERO",
  "idZonal": 8,
  "nombreZonal": "AREQUIPA",
  "idJefatura": 2,
  "nombreJefatura": "JEFATURA PROVINCIA SUR",
  "idEmpresaColab": 3,
  "nombreEmpresaColab": "DOMINION",
  "permiteSeleccionLibreEECC": true,
  "modoOperativo": "SIN_RESTRICCION_ZONAL"
}
```

### 6.5 Response 200 OK: GET `/api/v1/fija/empresas-colaboradoras` (Catálogo Nacional)

```json
[
  { "idEmpresaColab": 1, "nombreEmpresaColab": "COMFICA", "activo": true },
  { "idEmpresaColab": 3, "nombreEmpresaColab": "DOMINION", "activo": true },
  { "idEmpresaColab": 5, "nombreEmpresaColab": "LARI", "activo": true },
  { "idEmpresaColab": 7, "nombreEmpresaColab": "TECHTRONIC", "activo": true }
]
```

### 6.6 Response 403 Forbidden: Segregación SoD (`MSG-SEC-001`)

```json
{
  "timestamp": "2026-11-09T18:30:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-SEC-001",
  "message": "Acceso denegado: Su perfil no cuenta con permisos para registrar obras de Planta Interna.",
  "path": "/api/v1/fija/planta-interna/proyectos-activos"
}
```

### 6.7 Response 422 Unprocessable Entity: Validación Subproyecto (`MSG-FIJ-9203`)

```json
{
  "timestamp": "2026-11-09T18:30:00Z",
  "status": 422,
  "error": "Unprocessable Entity",
  "code": "MSG-FIJ-9203",
  "message": "Seleccionar subproyecto",
  "details": {
    "campo": "idSubproyecto",
    "regla": "RN-FIJ-036"
  },
  "path": "/api/v1/fija/proyectos/0/subproyectos-pin"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Modo | Protocolo | Propósito Técnico |
|---|:---:|:---:|---|
| `fija_catalogo.proyecto` | Síncrono | JDBC / PostgreSQL | Consulta de proyectos activos con filtro `id_tipo_planta = 2`. |
| `fija_catalogo.subproyecto` | Síncrono | JDBC / PostgreSQL | Consulta reactiva de subproyectos dependientes por `id_proyecto`. |
| `fija_catalogo.central` | Síncrono | Redis Cache / JDBC | Catálogo de 935 sitios y resolución territorial determinística. |
| `fija_catalogo.empresa_colab` | Síncrono | JDBC / PostgreSQL | Catálogo de contratas activas homologadas a nivel nacional. |
| `telecom.fija.planta-interna.auditoria.v1` | Asíncrono | Apache Kafka | Evento de auditoría emitido ante adjudicación de contrata por bypass territorial en modo REF-604. |

---

## 8. Modelo de Datos PostgreSQL DDL (Amazon Aurora Serverless v2)

```sql
-- Esquemas dedicados para Red Fija
CREATE SCHEMA IF NOT EXISTS fija_catalogo;
CREATE SCHEMA IF NOT EXISTS fija_operativa;

-- 1. Tabla de Tipos de Planta
CREATE TABLE IF NOT EXISTS fija_catalogo.tipo_planta (
    id_tipo_planta INT PRIMARY KEY,
    nombre_tipo_planta VARCHAR(50) NOT NULL,
    descripcion VARCHAR(200),
    activo BOOLEAN DEFAULT TRUE
);

-- Inserción de Planta Interna (SSOT: idTipoPlanta = 2)
INSERT INTO fija_catalogo.tipo_planta (id_tipo_planta, nombre_tipo_planta, descripcion)
VALUES (2, 'PLANTA INTERNA', 'Obras de infraestructura en cabeceras y salas técnicas')
ON CONFLICT (id_tipo_planta) DO NOTHING;

-- 2. Tabla de Proyectos
CREATE TABLE IF NOT EXISTS fija_catalogo.proyecto (
    id_proyecto SERIAL PRIMARY KEY,
    codigo_proyecto VARCHAR(30) UNIQUE NOT NULL,
    nombre_proyecto VARCHAR(150) NOT NULL,
    id_tipo_planta INT NOT NULL REFERENCES fija_catalogo.tipo_planta(id_tipo_planta),
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_proyecto_tipo_planta 
ON fija_catalogo.proyecto (id_tipo_planta, activo);

-- 3. Tabla de Subproyectos
CREATE TABLE IF NOT EXISTS fija_catalogo.subproyecto (
    id_subproyecto SERIAL PRIMARY KEY,
    id_proyecto INT NOT NULL REFERENCES fija_catalogo.proyecto(id_proyecto),
    codigo_subproyecto VARCHAR(30) UNIQUE NOT NULL,
    nombre_subproyecto VARCHAR(150) NOT NULL,
    cant_factor INT DEFAULT 0,
    activo BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_subproyecto_proyecto 
ON fija_catalogo.subproyecto (id_proyecto, activo);

-- 4. Tabla de Zonales
CREATE TABLE IF NOT EXISTS fija_catalogo.zonal (
    id_zonal INT PRIMARY KEY,
    nombre_zonal VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT TRUE
);

-- 5. Tabla de Empresas Colaboradoras (EECC)
CREATE TABLE IF NOT EXISTS fija_catalogo.empresa_colab (
    id_empresa_colab INT PRIMARY KEY,
    nombre_empresa_colab VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT TRUE
);

-- 6. Tabla Maestra de Centrales / MDFs (935 sitios técnicos)
CREATE TABLE IF NOT EXISTS fija_catalogo.central (
    id_central SERIAL PRIMARY KEY,
    codigo_central VARCHAR(10) UNIQUE NOT NULL,
    nombre_central VARCHAR(150) NOT NULL,
    id_zonal INT NOT NULL REFERENCES fija_catalogo.zonal(id_zonal),
    id_jefatura INT NOT NULL,
    id_empresa_colab INT NOT NULL REFERENCES fija_catalogo.empresa_colab(id_empresa_colab),
    activo BOOLEAN DEFAULT TRUE,
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_central_codigo_nombre 
ON fija_catalogo.central (codigo_central, nombre_central);

-- 7. Tabla de Auditoría de Excepciones Territoriales
CREATE TABLE IF NOT EXISTS fija_operativa.log_resolucion_territorial_pi (
    id_log BIGSERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    id_perfil INT NOT NULL,
    id_central INT NOT NULL REFERENCES fija_catalogo.central(id_central),
    id_empresa_colab_natural INT NOT NULL REFERENCES fija_catalogo.empresa_colab(id_empresa_colab),
    id_empresa_colab_asignada INT NOT NULL REFERENCES fija_catalogo.empresa_colab(id_empresa_colab),
    es_excepcion_zonal BOOLEAN NOT NULL DEFAULT FALSE,
    ip_origen VARCHAR(45) NOT NULL,
    user_agent VARCHAR(255),
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_log_res_territorial_fecha 
ON fija_operativa.log_resolucion_territorial_pi (fecha_registro);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Angular 18+ (#mdlRegistrarPlanobra)
    participant Gateway as API Gateway (Kong / AWS)
    participant Core as Spring Boot 3 (Genesis Core)
    participant Redis as ElastiCache Redis
    participant DB as Aurora PostgreSQL

    Note over Gestor,DB: Fase 1: Apertura de Modal y Carga de Proyectos PIN
    Gestor->>UI: Clic en "AGREGAR PLAN OBRA" (#btnOpenModalAdd)
    UI->>Gateway: GET /api/v1/fija/planta-interna/proyectos-activos
    Gateway->>Core: Validar JWT (Claim fija:pin:gestor o fija:pin:nacional)
    alt Usuario Contratista EECC (ID 123)
        Core-->>Gateway: HTTP 403 Forbidden (MSG-SEC-001)
        Gateway-->>UI: HTTP 403 Forbidden
        UI-->>Gestor: Despliega alerta modal MSG-SEC-001 (Acceso denegado)
    else Gestor TDP Autorizado
        Core->>DB: SELECT * FROM fija_catalogo.proyecto WHERE id_tipo_planta = 2 AND activo = true
        DB-->>Core: Lista de Proyectos PIN
        Core-->>Gateway: HTTP 200 OK
        Gateway-->>UI: HTTP 200 OK
        UI-->>Gestor: Despliega modal interactivo #mdlRegistrarPlanobra con cboProyecto poblado
    end

    Note over Gestor,DB: Fase 2: Cascada Reactiva de Subproyecto
    Gestor->>UI: Selecciona Proyecto PIN (idProyecto = 52)
    UI->>Gateway: GET /api/v1/fija/proyectos/52/subproyectos-pin
    Gateway->>Core: Enrutar consulta
    Core->>DB: SELECT * FROM fija_catalogo.subproyecto WHERE id_proyecto = 52 AND activo = true
    DB-->>Core: Lista de Subproyectos
    Core-->>Gateway: HTTP 200 OK
    Gateway-->>UI: HTTP 200 OK
    UI-->>Gestor: Habilita cboSubproyecto y puebla opciones dependientes

    Note over Gestor,DB: Fase 3: Selección de Central y Cascada Determinística
    Gestor->>UI: Selecciona Central "AR1E - 15 DE ENERO" (#cboCentral)
    UI->>Gateway: GET /api/v1/fija/centrales/120/resolucion-territorial?modoSinRestriccion={bool}
    Gateway->>Core: Procesar resolución territorial
    Core->>Redis: GET central::120
    alt Cache Miss en Redis
        Redis-->>Core: null
        Core->>DB: SELECT c.*, z.nombre_zonal, ec.nombre_empresa_colab FROM central c ...
        DB-->>Core: Registro territorial de Central
        Core->>Redis: SETEX central::120 86400 (cache por 24h)
    else Cache Hit en Redis
        Redis-->>Core: JSON con datos territoriales de Central
    end

    alt Modalidad Estándar (/regindPI - Permiso 92)
        Core-->>Gateway: HTTP 200 OK (permiteSeleccionLibreEECC: false, EECC: DOMINION)
        Gateway-->>UI: HTTP 200 OK
        UI->>UI: Autocompletar txtZonal = "AREQUIPA" (ReadOnly)
        UI->>UI: Autocompletar cboEmpresaColab = "DOMINION" y bloquear (disabled = true)
        UI-->>Gestor: Formulario listo con contrata natural fija
    else Modalidad Sin Restricción (/regindPI?zona=true - Permiso REF-604)
        Core->>Core: Validar claim fija:pin:nacional en token JWT
        Core-->>Gateway: HTTP 200 OK (permiteSeleccionLibreEECC: true, EECC: DOMINION)
        Gateway-->>UI: HTTP 200 OK
        UI->>UI: Autocompletar txtZonal = "AREQUIPA" (ReadOnly)
        UI->>Gateway: GET /api/v1/fija/empresas-colaboradoras
        Gateway->>Core: Consultar catálogo de contratas activas
        Core->>DB: SELECT * FROM fija_catalogo.empresa_colab WHERE id != 11 AND activo = true
        DB-->>Core: Lista nacional de EECC
        Core-->>Gateway: HTTP 200 OK
        Gateway-->>UI: HTTP 200 OK
        UI->>UI: Desbloquear cboEmpresaColab con lista completa de contratas
        Gestor->>UI: Selecciona libremente contrata nacional (ej: LARI)
        UI-->>Gestor: Contrata seleccionada conforme con estampa de excepción
    end
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:**
  * Diseño RESTful estricto con URIs normalizadas en kebab-case y versionado en path (`/api/v1/fija/...`).
  * Respuestas normalizadas bajo el estándar RFC 7807 (`ProblemDetail`) para códigos 400, 403, 404, 422 y 500.
* **CoE Seguridad & DevSecOps:**
  * La autorización de la modalidad sin restricción (`REF-604`) no recae en el parámetro de consulta `zona=true`; es validada criptográficamente en el backend contra el claim JWT `fija:pin:nacional`.
  * Sanitización estricta de parámetros de consulta contra inyecciones SQL mediante Spring Data JPA y queries parametrizadas.
* **CoE Observabilidad:**
  * Trazabilidad distribuida con AWS X-Ray y correlación de logs estructurados mediante `traceId` y `spanId`.
  * Métricas personalizadas en Micrometer: `counter("fija.pin.modal.apertura")` y `timer("fija.pin.central.resolucion")`.
* **CoE FinOps:**
  * Uso de Amazon ElastiCache Redis para almacenar en memoria el catálogo de 935 sitios técnicos, reduciendo el consumo de ACUs en Aurora PostgreSQL en más de un 80% en horas punta.

---

## 11. Quality Gates Técnicos

* **DoR Técnico (Definition of Ready):**
  - [x] Contratos OpenAPI 3.0 documentados con esquemas de solicitud y respuesta para ambos modos.
  - [x] Modelo relacional PostgreSQL DDL estructurado con tablas maestras e índices B-tree optimizados.
  - [x] Diagrama de secuencia E2E estructurado con sintaxis nativa poka-yoke (sin errores léxicos ni tags HTML).
  - [x] Configuración de seguridad Spring Security OAuth2 Resource Server y claims JWT especificados.

* **DoD Técnico (Definition of Done):**
  - [ ] Cobertura de pruebas unitarias y de integración con Testcontainers PostgreSQL y Embedded Redis $\ge 85\%$.
  - [ ] Latencia de resolución territorial verificada $< 150\text{ ms}$ en $p95$.
  - [ ] Análisis estático SonarQube con 0 vulnerabilidades de seguridad y deuda técnica $< 5\%$.
  - [ ] Políticas de control de acceso RBAC probadas con verificación de 403 Forbidden para usuarios de contrata.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue automático en ambiente de Staging.
