---
id: HU-SIT-007-tecnica
title: Especificación Técnica -- Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-043
  - RN-SIT-044
  - RN-SIT-045
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-048
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2 (con PostGIS)
  event_broker: Apache Kafka (AWS MSK)
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-007 -- Especificación Técnica
## Actualización Masiva de Atributos de Ubicación Geográfica y Alrededor Penitenciario

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña el backend para la validación y persistencia masiva de geolocalización, límites territoriales WGS84, inferencia espacial de centros poblados e inserción de inspecciones técnicas en el microservicio `ms-sites-inventory`.
El componente aprovecha las capacidades geoespaciales de Amazon Aurora con PostGIS para resolver centros poblados mediante operadores de distancia esferoidal (`ST_DWithin`), valida jerarquías UBIGEO y clasifica la condición penitenciaria.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── UbicacionMasivaController
              ├── PostGISGeoSpatialEngine
              │    ├── CoordenadaBoundsValidator (WGS84 Perú)
              │    ├── UbigeoHierarchyValidator (Depto/Prov/Dist)
              │    └── CentroPobladoSpatialInferenceService
              └── UbicacionBatchUpdateService
                   │                  │
                   ▼                  ▼
         [ PostgreSQL Aurora PostGIS ] [ Kafka MSK Topic ]
         - sitio_codigo_unico (geom)   hublean.sites-inventory.
         - sitio_inspeccion            sitio-ubicacion-actualizado.v1
         - catalogo_centros_poblados
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/importador-masivo` | Prefijo corporativo CoE Gobierno API |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación JWKS de firma criptográfica |
| **Scopes Requeridos** | `sites-inventory:masivo:[ubicacion|penitenciario]` | RBAC para `ROLE_OPERACIONES` y `ROLE_ADMIN` |
| **Topic Kafka** | `hublean.sites-inventory.sitio-ubicacion-actualizado.v1` | Particionado por `codigoUnico`, replicación 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora PostGIS** | `db.status: UP` | Falla crítica: No se resuelven centros poblados ni geometrías. | `503 Service Unavailable` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de ubicación. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{UbicacionMasivaController}: code--> 200:message->Validación geoespacial completada exitosamente.`
2. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
3. `{SecurityService}: code--> 403:message->El usuario carece del permiso para actualización masiva de ubicación.`
4. `{CoordenadaBoundsValidator}: code--> 422:message->MSG-SIT-ERR-032: Coordenadas geográficas fuera del marco territorial de Perú.`
5. `{UbigeoHierarchyValidator}: code--> 422:message->MSG-SIT-ERR-034: Inconsistencia territorial en jerarquía departamento, provincia o distrito.`
6. `{InspeccionValidator}: code--> 422:message->MSG-SIT-ERR-037: Fecha de inspección fuera del rango permitido (1990 - fecha actual).`
7. `{PenitenciarioValidator}: code--> 422:message->MSG-SIT-ERR-040: El campo Alrededor penitenciarios solo admite 'SI' o 'NO'.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint: Validar y Procesar Ubicación y Penitenciarios
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar-ubicacion`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Request Body (Ubicación Geográfica)
```json
{
  "casuistica": "LEYENDA_UBICACION",
  "filas": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "direccion": "AV. JAVIER PRADO ESTE 4200",
      "departamento": "LIMA",
      "provincia": "LIMA",
      "distrito": "SANTIAGO DE SURCO",
      "centroPoblado": null,
      "latitud": -12.0864,
      "longitud": -76.9741,
      "msnm": 140,
      "tipoInspeccion": "REPLANTEO",
      "fechaInspeccion": "2026-08-10"
    }
  ]
}
```

### 6.2 Response 200 OK (Inferencia PostGIS de Centro Poblado)
```json
{
  "idSesionCarga": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "total": 1,
  "conformes": 1,
  "errores": 0,
  "detalles": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "centroPobladoResuelto": "MONTERRICO (Auto-resuelto por PostGIS)",
      "observacion": null
    }
  ]
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Base de Datos (Aurora PostGIS)** | Tablas `sitio_codigo_unico`, `sitio_inspeccion` | Actualización de coordenadas/dirección e inserción de inspección técnica `@Transactional`. | Inmediata (ACID) |
| **Base de Datos** | Tabla `sitio_auditoria_log` | Inserción de traza con canal `"IMPORTACIÓN MASIVA"`. | Inmediata |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitio-ubicacion-actualizado.v1` | Notificación del evento geográfico para el mapa de red. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (con PostGIS e Inspecciones)

```sql
-- Extensión PostGIS
CREATE EXTENSION IF NOT EXISTS postgis;

-- Tabla de Inspecciones Técnicas
CREATE TABLE IF NOT EXISTS sites_inventory.sitio_inspeccion (
    id_inspeccion BIGSERIAL PRIMARY KEY,
    id_sitio BIGINT NOT NULL REFERENCES sites_inventory.sitio_codigo_unico(id_sitio) ON DELETE CASCADE,
    tipo_inspeccion VARCHAR(50) NOT NULL,
    fecha_inspeccion DATE NOT NULL,
    usuario_responsable VARCHAR(80) NOT NULL,
    origen VARCHAR(60) NOT NULL DEFAULT 'actualizacion_masiva_codigos_unicos',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_sitio_inspeccion_sitio 
    ON sites_inventory.sitio_inspeccion(id_sitio, fecha_inspeccion DESC);

-- Columna regulatoria de proximidad penitenciaria
ALTER TABLE sites_inventory.sitio_codigo_unico 
    ADD COLUMN IF NOT EXISTS alrededor_penitenciario VARCHAR(2) NOT NULL DEFAULT 'NO';
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Sitios (Frontend)
    participant API as UbicacionMasivaController
    participant Val as PostGISGeoSpatialEngine
    participant Svc as UbicacionBatchUpdateService
    participant DB as Aurora PostgreSQL PostGIS
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /validar-ubicacion {casuistica, filas}
    API->>Val: validarLimitesWGS84(lat, lon)
    Val-->>API: Coordenadas Conformes (Perú)

    API->>Val: validarJerarquiaUbigeo(depto, prov, dist)
    Val-->>API: Ubigeo Conforme

    opt Centro Poblado Omitido
        API->>DB: SELECT nombre FROM catalogo_centros_poblados WHERE ST_DWithin(geom, ST_MakePoint(lon, lat), 5000) ORDER BY geom <-> ST_MakePoint(lon, lat) LIMIT 1
        DB-->>API: "MONTERRICO" (Auto-resuelto por PostGIS)
    end

    API-->>Gestor: 200 OK (Detalle con estado OK)

    Gestor->>API: POST /confirmar
    rect rgb(245, 243, 255)
        Note over Svc,DB: Batch Persist Atómico
        Svc->>DB: UPDATE sitio_codigo_unico SET coordenada_geom = ST_SetSRID(ST_MakePoint(lon, lat), 4326), direccion = ?, ...
        Svc->>DB: INSERT INTO sitio_inspeccion (tipo, fecha, usuario, origen)
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'IMPORTACIÓN MASIVA')
    end

    Svc->>MSK: Publish Event (UBICACION_ACTUALIZADA)
    Svc-->>API: 200 OK (MSG-SIT-SUC-003)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Optimización Espacial PostGIS:**
   - La inferencia espacial de centro poblado utiliza el operador KNN `<->` indexado por GiST para responder en menos de 5 ms.
2. **CoE Seguridad y DevSecOps:**
   - Validación estricta de coordenadas decimales numéricas mediante `@DecimalMin` y `@DecimalMax` para mitigar inyecciones espaciales.
3. **CoE Observabilidad:**
   - Monitoreo del tiempo de resolución espacial y tasa de éxito de auto-inferencia de centros poblados.

---

## 11. Quality Gates Técnicos

* [x] Validación de límites geográficos territoriales de Perú verificada.
* [x] Inferencia PostGIS de centro poblado funcional con radio máximo de 5 km.
* [x] Inserción atómica en `sitio_inspeccion` ligada a la actualización de ubicación.
* [x] Clasificación binaria estricta (`SI` / `NO`) para la columna penitenciaria.
