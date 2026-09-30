---
id: HU-SIT-003-tecnica
title: Especificación Técnica -- Creación manual de Código Único de Sitio desde Formulario
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-006
  - RN-SIT-012
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2 (con PostGIS)
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-003 -- Especificación Técnica
## Creación manual de Código Único de Sitio desde Formulario

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para el alta y persistencia atómica de nuevos Códigos Únicos de Sitio en el microservicio `ms-sites-inventory`.
El servicio expone endpoints REST bajo OpenAPI 3.0, valida la jerarquía territorial contra catálogos UBIGEO, ejecuta validaciones geoespaciales con PostGIS para verificar contorno territorial peruano, persiste en Aurora PostgreSQL y emite eventos hacia Kafka MSK.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
               [ ms-sites-inventory ]
             ├── SitioCreacionController
             ├── SitioValidationEngine (WGS84 Perú / Nomenclatura)
             ├── UbigeoValidationService
             └── SitioPersistenciaService
                  │                  │
                  ▼                  ▼
        [ PostgreSQL Aurora PostGIS ] [ Kafka MSK Topic ]
        - sitio_codigo_unico          hublean.sites-inventory.
        - sitio_torre                 sitio-creado.v1
        - sitio_propietario
        - sitio_ubicacion (geom Point)
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/sitios` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scope Requerido** | `SCOPE_sites-inventory:sitio:crear` | RBAC para `ROLE_ADMIN` y `ROLE_CREADOR_CU` |
| **Topic Kafka** | `hublean.sites-inventory.sitio-creado.v1` | Particionado por clave `nombreEstacion`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora PostGIS** | `db.status: UP` | Falla crítica: Rollback transaccional completo. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Falla de publicación: Derivación a Outbox en BD. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{SitioCreacionController}: code--> 201:message->MSG-SIT-SUC-002: El código unico se ha creado correctamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece del permiso crear codigo unico.`
4. `{SitioValidationEngine}: code--> 409:message->MSG-SIT-ERR-001: El nombre de estación ya existe en el sistema.`
5. `{GeoSpatialValidator}: code--> 422:message->MSG-SIT-ERR-002: Coordenadas geográficas fuera del marco territorial de Perú.`
6. `{SitioValidationEngine}: code--> 422:message->MSG-SIT-ERR-003: Atributos de torre inválidos o altura menor o igual a cero.`
7. `{SitioValidationEngine}: code--> 400:message->MSG-SIT-ERR-005: Campos obligatorios incompletos en el formulario.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Crear Código Único de Sitio
* **Ruta:** `POST /api/v1/sites-inventory/sitios`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body: Creación Completa de Sitio
```json
{
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "tipoEstacion": "EBC",
  "medioTx": "FIBRA OPTICA",
  "tipoAdquisicion": "Propio",
  "propietarioServicio": "INTEGRATEL PERU S.A.A.",
  "codigoMtc": "MTC-7712",
  "ubicacion": {
    "departamentoId": "04",
    "provinciaId": "0401",
    "distritoId": "040101",
    "centroPoblado": "AREQUIPA",
    "direccion": "AV. EJERCITO 1020",
    "latitud": -16.3988,
    "longitud": -71.5369
  },
  "estacionMovil": {
    "estadoRequerimientoAlta": "Inicio de implementación"
  },
  "torre": {
    "tipoTorre": "VENTISQUERO",
    "alturaTorre": 36.0,
    "tipoMimetizado": "PALMERA"
  },
  "propietario": {
    "titularTerreno": "PRIVADO",
    "titularTorre": "INTEGRATEL",
    "titularEnergia": "SEAL",
    "titularContenedor": "PROPIO",
    "titularMimetizado": "PROPIO"
  }
}
```

### 6.2 Response 201 Created
```json
{
  "codigo": "MSG-SIT-SUC-002",
  "mensaje": "El código unico se ha creado correctamente.",
  "idSitio": 10452,
  "nombreEstacion": "CIUDAD_BLANCA_1",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "fechaCreacion": "2026-09-30T16:30:00Z"
}
```

### 6.3 Response 422 Unprocessable Entity (Coordenadas Inválidas)
```json
{
  "timestamp": "2026-09-30T16:30:00Z",
  "status": 422,
  "error": "Unprocessable Entity",
  "codigo": "MSG-SIT-ERR-002",
  "mensaje": "Coordenadas geográficas fuera del marco territorial de Perú (Lat: [-18.5, 0.0], Long: [-81.5, -68.5]).",
  "path": "/api/v1/sites-inventory/sitios"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (Aurora PostGIS)** | Tablas `sitio_codigo_unico`, `sitio_torre`, `sitio_propietario` | Inserción atómica relacional `@Transactional`. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-creado.v1` | Notificación de alta para sistemas consumidores (Plan Obras). | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (con PostGIS)

```sql
-- Extensión Geoespacial
CREATE EXTENSION IF NOT EXISTS postgis;

-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_codigo_unico (
    id_sitio BIGSERIAL PRIMARY KEY,
    nombre_estacion VARCHAR(100) NOT NULL UNIQUE,
    tipo_estacion VARCHAR(20) NOT NULL,
    medio_tx VARCHAR(30) NOT NULL,
    tipo_adquisicion VARCHAR(20) NOT NULL,
    propietario_servicio VARCHAR(100) NOT NULL,
    codigo_mtc VARCHAR(50) NULL,
    departamento_id VARCHAR(2) NOT NULL,
    provincia_id VARCHAR(4) NOT NULL,
    distrito_id VARCHAR(6) NOT NULL,
    centro_poblado VARCHAR(150) NULL,
    direccion VARCHAR(255) NOT NULL,
    latitud NUMERIC(10, 6) NOT NULL,
    longitud NUMERIC(10, 6) NOT NULL,
    coordenada_geom GEOMETRY(Point, 4326) NOT NULL,
    estado_global VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    operatividad_global VARCHAR(20) NOT NULL DEFAULT 'OPERATIVO',
    estado_requerimiento_alta VARCHAR(40) NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    created_by VARCHAR(80) NOT NULL,
    CONSTRAINT chk_coordenadas_peru CHECK (
        latitud BETWEEN -18.5 AND 0.0 AND 
        longitud BETWEEN -81.5 AND -68.5
    )
);

CREATE INDEX IF NOT EXISTS idx_sitio_geom 
    ON sites_inventory.sitio_codigo_unico USING GIST(coordenada_geom);

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_torre (
    id_sitio BIGINT PRIMARY KEY REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    tipo_torre VARCHAR(50) NOT NULL,
    altura_torre NUMERIC(6, 2) NOT NULL CHECK (altura_torre > 0),
    tipo_mimetizado VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_propietario (
    id_sitio BIGINT PRIMARY KEY REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    titular_terreno VARCHAR(100) NOT NULL,
    titular_torre VARCHAR(100) NOT NULL,
    titular_energia VARCHAR(100) NOT NULL,
    titular_contenedor VARCHAR(100) NOT NULL,
    titular_mimetizado VARCHAR(100) NOT NULL
);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Sitios (Frontend)
    participant API as SitioCreacionController
    participant Svc as SitioPersistenciaService
    participant Val as SitioValidationEngine
    participant DB as Aurora PostgreSQL PostGIS
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /api/v1/sites-inventory/sitios {sitioPayload}
    API->>Val: validarNomenclaturaYUnicidad(nombreEstacion)
    Val->>DB: SELECT COUNT(*) FROM sitio_codigo_unico WHERE nombre = ?
    DB-->>Val: 0 (No existe, Unicidad OK)

    API->>Val: validarCoordenadasPerú(latitud, longitud)
    Val-->>API: Coordenadas Conformes (WGS84 Perú)

    API->>Svc: registrarSitio(sitioDto, usuarioAuth)
    rect rgb(245, 243, 255)
        Note over Svc,DB: Transacción Atómica Relacional
        Svc->>DB: INSERT INTO sitio_codigo_unico (datos generales, ST_SetSRID(...))
        Svc->>DB: INSERT INTO sitio_torre (tipo, altura, mimetizado)
        Svc->>DB: INSERT INTO sitio_propietario (5 titulares)
    end

    Svc->>MSK: Publish Event (SITIO_CREADO)
    Svc-->>API: DTO Sitio Creado (idSitio: 10452)
    API-->>Gestor: 201 Created (MSG-SIT-SUC-002)
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Uso de PostGIS y Tipos Espaciales:**
   - La columna `coordenada_geom` se indexa espacialmente con índice GiST para búsquedas de proximidad y cruce de capas cartográficas.
2. **CoE Seguridad y DevSecOps:**
   - Cero confianza: Inyección de `ST_SetSRID(ST_MakePoint(?, ?), 4326)` mediante Hibernate Spatial parametrizado.
   - Auditoría de usuario con claim `sub` del JWT en columna `created_by`.
3. **CoE Observabilidad:**
   - Monitoreo de latencia de inserción geoespacial expuesta en métricas Micrometer.

---

## 11. Quality Gates Técnicos

* [x] Restricción CHECK DDL a nivel de base de datos para límites de coordenadas en Perú.
* [x] Índice espacial GiST habilitado sobre tabla principal.
* [x] Evento de dominio estructurado publicado a Kafka MSK.
