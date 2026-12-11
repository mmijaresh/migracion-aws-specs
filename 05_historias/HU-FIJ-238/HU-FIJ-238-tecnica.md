---
id: HU-FIJ-238
title: "Especificación Técnica: Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública"
epic: "HL-133"
domain: fija
bounded_context: obras_publicas
status: Validado_Funcional
priority: High
last_updated: 2026-10-20
---

# Especificación Técnica: HU-FIJ-238 — Georreferenciación Cartográfica y Asignación de EECC en Registro de Obra Pública

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo de persistencia espacial y servicios backend para la captura interactiva de coordenadas cartográficas, resolución territorial de centrales y asignación de Empresa Colaboradora (EECC) en el registro de obras públicas (`/getRegItemOp` y `/getRegItemOp?zona=true`) bajo la Épica Madre **HL-133** y Bounded Context **Obras Públicas**.

Este componente sustituye la resolución monolítica en PHP CodeIgniter (`C_registro_itemplan_op.php::getCoordCentral`) y la carga directa de archivos KMZ en el navegador del cliente, migrando el procesamiento espacial hacia **Amazon Aurora Serverless v2 (PostgreSQL 15+ con extensión PostGIS)** orquestado por **Spring Boot 3 (Java 21 LTS)** y desacoplado en el cliente mediante **Angular 18+ (@angular/google-maps)**.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Ejecución:** AWS ECS Fargate (`fija-obras-publicas-service`).
* **Base de Datos Espacial:** Amazon Aurora Serverless v2 (PostgreSQL 15+ con PostGIS 3.3+).
* **Gestor de Seguridad y JWT:** AWS Cognito / Spring Security OAuth2 Resource Server.
* **SDK Cartográfico Frontend:** `@angular/google-maps` (Google Maps JavaScript API v3).
* **Trazabilidad y Métricas:** AWS CloudWatch Metrics, OpenTelemetry Tracer, AWS X-Ray.

### Variables de Configuración de Entorno (Spring Boot)

```yaml
fija:
  obras-publicas:
    georreferenciacion:
      srid: 4326
      bounds:
        lat-min: -18.5
        lat-max: 0.0
        lng-min: -81.5
        lng-max: -68.5
      cache-centrales-ttl-minutes: 1440
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.postgis.spatial` | `SpatialDataSourceHealthIndicator` | `UP` | Error en función `ST_Contains` o latencia > 1500 ms. (Severidad: Crítica). | Alertar en CloudWatch y verificar índices GiST. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Imposibilidad de validar firma JWKS de Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `maps.api.quota` | `GoogleMapsQuotaHealthCheck` | `UP` | Cuota de peticiones Google Maps JS API al 90%. (Severidad: Media). | Notificar a DevOps para ampliación de cuota. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El componente opera bajo un patrón de captura reactiva con operador `debounceTime` en Angular y consulta geoespacial indexada en backend:

$$\text{Cliente Angular 18 (Pin / Input X, Y)} \xrightarrow{\text{POST /resolver-coordenadas}} \text{Spring Boot 3 Service} \xrightarrow{\text{ST\_Contains(poligono, Point(lng, lat))}} \text{Aurora PostGIS}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-692: Acceso denegado: No cuenta con el permiso requerido para esta acción.`
* `Validación Coordenadas`: code--> `400`:message->`Coordenadas geográficas fuera del rango territorial del Perú o formato inválido.`
* `Discrepancia Contrata Estándar`: code--> `422`:message->`MSG-FIJ-702: La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.`
* `Resolución Conforme`: code--> `200`:message->`Datos de central, jefatura, zonal y contrata resuelta.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Permitidos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/obras-publicas/registro-itemplan/resolver-coordenadas` | `POST` | `fija:registro_itemplan_op:read`<br>`fija:registro_itemplan_op:unrestricted_zone` | Resuelve Central, Jefatura, Zonal y EECC asociada por intersección PostGIS a partir de latitud/longitud. |
| `/api/v1/obras-publicas/registro-itemplan/empresas-colaboradoras` | `GET` | `fija:registro_itemplan_op:unrestricted_zone` | Retorna catálogo de contratas activas para selección manual libre en `cboEmpresaColaboradora` (`RN-FIJ-OP-02`). |

---

## 6. Esquema de Payloads JSON

### 6.1 Request Payload: POST /resolver-coordenadas

```json
{
  "latitud": -12.121540,
  "longitud": -77.029810
}
```

### 6.2 Response 200 OK: POST /resolver-coordenadas

```json
{
  "idCentral": 45,
  "codigoCentral": "LIM-01",
  "nombreCentral": "CENTRAL MIRAFLORES",
  "idJefatura": 12,
  "nombreJefatura": "JEFATURA LIMA SUR",
  "idZonal": 1,
  "nombreZonal": "LIMA",
  "idEmpresaColab": 8,
  "empresaColab": "DOMINION"
}
```

### 6.3 Response 200 OK: GET /empresas-colaboradoras (`RN-FIJ-OP-02`)

```json
[
  { "idEmpresaColab": 8, "nombre": "DOMINION", "activo": true },
  { "idEmpresaColab": 14, "nombre": "TECHTRONIC", "activo": true },
  { "idEmpresaColab": 6, "nombre": "CONFICA", "activo": true },
  { "idEmpresaColab": 19, "nombre": "COBRA", "activo": true }
]
```

### 6.4 Response 422 Unprocessable Entity: Discrepancia Territorial (`MSG-FIJ-702`)

```json
{
  "timestamp": "2026-10-20T00:15:00Z",
  "status": 422,
  "error": "Unprocessable Entity",
  "code": "MSG-FIJ-702",
  "message": "La EECC del Itemplan hijo debe ser igual a la del Itemplan Madre.",
  "details": {
    "eeccMadre": "DOMINION",
    "eeccHijoResuelta": "TECHTRONIC",
    "regla": "RN-FIJ-OP-01"
  },
  "path": "/api/v1/obras-publicas/registro-itemplan/resolver-coordenadas"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Modo | Protocolo | Propósito |
|---|:---:|:---:|---|
| `central_poligono` | Síncrono | PostGIS / JDBC | Evaluación espacial de polígonos de central y resolución de MDF. |
| `jefatura` / `zonal` | Síncrono | JDBC / PostgreSQL | Enlace de jerarquía técnica operativa. |
| `empresa_colaboradora` | Síncrono | JDBC / PostgreSQL | Catálogo de contratas y resolución de adjudicación territorial. |

---

## 8. Modelo de Datos PostgreSQL con PostGIS (Aurora Serverless v2)

```sql
-- Extensión Geoespacial PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Tabla de Cobertura Espacial de Centrales Telefónicas
CREATE TABLE IF NOT EXISTS fija_cobertura.central_poligono (
    id_central_poligono SERIAL PRIMARY KEY,
    id_central INT NOT NULL REFERENCES fija_catalogo.central(id_central),
    id_empresa_colab INT NOT NULL REFERENCES fija_catalogo.empresa_colaboradora(id_empresa_colab),
    geometria GEOMETRY(Polygon, 4326) NOT NULL,
    estado VARCHAR(20) DEFAULT 'ACTIVO',
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índice Espacial GiST para consultas en tiempo real (< 20 ms)
CREATE INDEX IF NOT EXISTS idx_central_poligono_gist 
ON fija_cobertura.central_poligono USING GIST (geometria);

-- Consulta Espacial de Resolución de Central y Contrata
-- SELECT c.id_central, c.codigo AS codigo_central, c.nombre AS nombre_central,
--        j.id_jefatura, j.nombre AS nombre_jefatura,
--        z.id_zonal, z.nombre AS nombre_zonal,
--        ec.id_empresa_colab, ec.empresa_colab_desc
-- FROM fija_cobertura.central_poligono cp
-- JOIN fija_catalogo.central c ON cp.id_central = c.id_central
-- JOIN fija_catalogo.jefatura j ON c.id_jefatura = j.id_jefatura
-- JOIN fija_catalogo.zonal z ON c.id_zonal = z.id_zonal
-- JOIN fija_catalogo.empresa_colaboradora ec ON cp.id_empresa_colab = ec.id_empresa_colab
-- WHERE cp.estado = 'ACTIVO'
--   AND ST_Contains(cp.geometria, ST_SetSRID(ST_Point(:longitud, :latitud), 4326))
-- LIMIT 1;
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP
    participant UI as Formulario Angular 18+
    participant Maps as Google Maps JS API
    participant Gateway as API Gateway (Kong / AWS)
    participant Backend as Backend Spring Boot 3
    participant PostGIS as Aurora PostgreSQL (PostGIS)

    Note over Gestor,PostGIS: Fase 1: Marcación Geográfica
    Gestor->>UI: Clic en mapa o ingreso de Coord X / Coord Y
    UI->>Maps: Renderizar marcador interactivo en coordenadas
    UI->>UI: Aplicar debounceTime(300ms)

    Note over UI,PostGIS: Fase 2: Resolución Territorial Asíncrona
    UI->>Gateway: POST /api/v1/obras-publicas/registro-itemplan/resolver-coordenadas
    Gateway->>Backend: Validar JWT (Scope fija:registro_itemplan_op:read o unrestricted)
    Backend->>PostGIS: ST_Contains(geometria, Point(lng, lat))
    PostGIS-->>Backend: Record (Central LIM-01, Jefatura LIMA SUR, Zonal LIMA, EECC DOMINION)
    Backend-->>Gateway: HTTP 200 OK (Datos Territoriales)
    Gateway-->>UI: HTTP 200 OK

    UI->>UI: Autocompletar txtCentral, txtJefatura y txtZonal

    Note over Gestor,UI: Fase 3: Evaluación de Modalidad de Ruta
    alt Modalidad Estándar (/getRegItemOp)
        UI->>UI: Autocompletar txtEmpresaColaboradora = "DOMINION" (bloqueado)
        alt EECC Hijo == EECC Madre (RN-FIJ-OP-01)
            UI-->>Gestor: Indicador conforme (Verde): Habilita guardado
        else EECC Hijo != EECC Madre (RN-FIJ-OP-01)
            UI-->>Gestor: Alerta preventiva: Mismatch territorial detectado
        end
    else Modalidad Sin Restricción (/getRegItemOp?zona=true - Permiso 423)
        UI->>Gateway: GET /api/v1/obras-publicas/registro-itemplan/empresas-colaboradoras
        Gateway->>Backend: Enrutar con scope unrestricted_zone
        Backend-->>Gateway: Lista de Contratas Activas
        Gateway-->>UI: Poblar selector cboEmpresaColaboradora
        Gestor->>UI: Selecciona manualmente contrata libremente (RN-FIJ-OP-02)
        UI-->>Gestor: Bypass de consistencia territorial autorizado
    end
```

---

## 10. Lineamientos CoE y Consideraciones Cloud

* **Gobierno API:**
  * Uso de POST para consultas espaciales con cuerpo de coordenadas a fin de evitar truncamiento de precisión de números flotantes en URLs.
  * Respuestas normalizadas con RFC 7807 (`ProblemDetail`) para códigos 400 y 422.
* **CoE Seguridad & DevSecOps:**
  * La habilitación del selector libre de EECC no depende del frontend; el backend comprueba que el token OAuth2 posea el scope `fija:registro_itemplan_op:unrestricted_zone`.
  * Validación de límites geográficos (`bounding box`) para prevenir ataques de inyección espacial o coordenadas corruptas.
* **CoE Observabilidad:**
  * Métricas Micrometer `timer("geo.spatial.resolution")` para monitorear el tiempo de ejecución de `ST_Contains`.
  * Integración con AWS X-Ray para rastreo de latencias de extremo a extremo entre Gateway, Backend y PostGIS.

---

## 11. Quality Gates Técnicos

* **DoR Técnico:**
  - [x] Contrato OpenAPI 3.0 definido para resolución de coordenadas y catálogo de contratas.
  - [x] Modelo DDL espacial PostGIS con índice GiST optimizado documentado.
  - [x] Diagrama de secuencia E2E estructurado con sintaxis nativa poka-yoke.
* **DoD Técnico:**
  - [ ] Cobertura de pruebas unitarias y de integración espacial con Testcontainers $\ge 85\%$.
  - [ ] Prueba de rendimiento: tiempo de respuesta de `ST_Contains` $< 50\text{ ms}$.
  - [ ] Análisis SonarQube con 0 vulnerabilidades de inyección SQL o fallos de seguridad.
  - [ ] Pipeline CI/CD ejecutado exitosamente con despliegue en ambiente Staging.
