---
id: HU-SIT-005-tecnica
title: Especificación Técnica -- Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
status: Ready_for_Development
priority: High
technical_stack:
  runtime: Java 21 LTS
  framework: Spring Boot 3.3.x
  database: PostgreSQL Aurora Serverless v2
  event_broker: Apache Kafka (AWS MSK)
  storage: Amazon S3
  security: Spring Security 6 / OAuth2 Resource Server (JWT)
---

# HU-SIT-005 -- Especificación Técnica
## Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos

---

## 1. Alcance General y Arquitectura Cloud Target

La presente especificación diseña la arquitectura backend del motor de importación masiva en lote para actualización de atributos de Códigos Únicos en el microservicio `ms-sites-inventory`.
El flujo desacopla la carga de archivos grandes almacenando temporalmente el artefacto en Amazon S3, procesa el parseo streaming (evitando problemas de memoria heap), ejecuta validaciones contra inventario y catálogos en PostgreSQL Aurora, persiste en lote las filas conformes y publica eventos consolidadores a Kafka MSK.

```
            [ Angular 17+ Client (Gestor Sitios) ]
                          │
                          ▼ (HTTPS / OAuth2 JWT)
              [ AWS API Gateway / ALB ]
                          │
                          ▼
                [ ms-sites-inventory ]
              ├── ImportadorMasivoController
              ├── FileStagingService (Amazon S3)
              ├── BatchValidationEngine (Streaming Excel/CSV)
              └── BatchUpdateService (JPA Batch Persist)
                   │              │              │
                   ▼              ▼              ▼
              [ Amazon S3 ] [ PostgreSQL ] [ Kafka MSK ]
              - Staged xlsx   - sitio_import  hublean.sites-inventory.
                              - detalle_row   sitios-importados-masivo.v1
                              - auditoria
```

---

## 2. Datos de Infraestructura, Seguridad y Kafka

| Componente | Configuración Target | Detalle Operativo |
| :--- | :--- | :--- |
| **Microservicio** | `ms-sites-inventory` | Contenedor ECS Fargate, Java 21, Spring Boot 3.3.x |
| **Context Path** | `/api/v1/sites-inventory/importador-masivo` | Prefijo corporativo CoE Gobierno API |
| **Storage Temporal** | Amazon S3 (`hublean-sites-inventory-imports`) | Retención de archivos en bucket con ciclo de vida de 7 días |
| **Autenticación** | OAuth2 Resource Server (JWT) | Validación de claims y firma criptográfica JWKS |
| **Scope Requerido** | `SCOPE_sites-inventory:masivo:importar` | RBAC para `ROLE_ADMIN` y `ROLE_DESPLIEGUE_MOVIL_GESTOR` |
| **Topic Kafka** | `hublean.sites-inventory.sitios-importados-masivo.v1`| Particionado por `idSesionCarga`, replicación factor 3 |

---

## 3. Tabla de Errores y Verificación de Salud (`/actuator/health`)

| Componente | Health Indicator | Comportamiento ante Caída | Código HTTP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL Aurora** | `db.status: UP` | Falla crítica: No se registran resultados de validación. | `503 Service Unavailable` |
| **Amazon S3** | `s3.status: UP` | Falla en carga de archivo multipart: Rechazo inmediato. | `502 Bad Gateway` |
| **Kafka MSK Broker** | `kafka.status: UP` | Derivación a Outbox en BD sin abortar persistencia de sitios. | `500 Internal Server Error` |

---

## 4. Narrativa Técnica del Servicio

Premisas de ejecución `{Servicio}: code--> {code}:message->{message}`:

1. `{ImportadorMasivoController}: code--> 200:message->MSG-SIT-INF-005: Archivo procesado.`
2. `{ImportadorMasivoController}: code--> 200:message->MSG-SIT-SUC-003: Se han actualizado correctamente [N] registros de Códigos Únicos.`
3. `{SecurityService}: code--> 401:message->Token JWT inválido o expirado.`
4. `{SecurityService}: code--> 403:message->El usuario carece del permiso para importación masiva.`
5. `{FileValidationService}: code--> 400:message->El archivo excede el tamaño máximo permitido de 1 MB o no tiene extensión .xlsx / .csv.`
6. `{BatchValidationEngine}: code--> 422:message->MSG-SIT-ERR-014: No se pudo procesar ya que no existe o pertenece a BYS.`
7. `{BatchValidationEngine}: code--> 422:message->MSG-SIT-ERR-015: El valor no coincide con nuestro catálogo oficial.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI

### Endpoint 1: Subir Archivo y Crear Sesión de Carga (Paso 1)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/subir`
* **Consumes:** `multipart/form-data`
* **Produces:** `application/json`

### Endpoint 2: Validar Filas contra Inventario y Catálogos (Paso 2)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/validar`
* **Consumes:** `application/json`
* **Produces:** `application/json`

### Endpoint 3: Confirmar e Iniciar Actualización en Lote (Paso 3)
* **Ruta:** `POST /api/v1/sites-inventory/importador-masivo/{idSesionCarga}/confirmar`
* **Consumes:** `application/json`
* **Produces:** `application/json`

---

## 6. Payloads JSON

### 6.1 Response Paso 1 (Subida Exitosa)
```json
{
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "codigo": "MSG-SIT-INF-005",
  "mensaje": "Archivo procesado.",
  "columnasDetectadas": [
    "Codigo Unico",
    "Ubicación de torre",
    "Clasificación de torre",
    "Tipo de torre",
    "Altura de torre",
    "Altura de edificio",
    "Mimetizado tipo",
    "Mimetizado",
    "Tipo inspección",
    "Fecha inspección"
  ],
  "totalFilasDetectadas": 150
}
```

### 6.2 Response Paso 2 (Resultado de Validación)
```json
{
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "totalRegistros": 150,
  "cantidadCorrectos": 147,
  "cantidadErrores": 3,
  "mensajeResumen": "Tabla de resultados: Cantidad de errores: 3",
  "resultados": [
    {
      "fila": 2,
      "codigoUnico": "LI07395",
      "estado": "OK",
      "observacion": null
    },
    {
      "fila": 3,
      "codigoUnico": "JU00859",
      "estado": "ERROR",
      "observacion": "Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"
    }
  ]
}
```

### 6.3 Response Paso 3 (Confirmación y Actualización Parcial Segura)
```json
{
  "codigo": "MSG-SIT-SUC-003",
  "mensaje": "Se han actualizado correctamente 147 registros de Códigos Únicos.",
  "idSesionCarga": "e81d7f12-25b4-4b5d-9c31-c06283b66412",
  "totalActualizados": 147,
  "totalOmitidos": 3,
  "fechaEjecucion": "2026-09-30T17:15:00Z"
}
```

---

## 7. Matriz de Sincronización S3 / Kafka / Base de Datos

| Mecanismo | Target | Operación Transaccional | Consistencia |
| :--- | :--- | :--- | :--- |
| **Amazon S3** | `s3://hublean-sites-inventory-imports/{idSesionCarga}` | Staging del archivo cargado para streaming. | Inmediata |
| **Base de Datos** | `sitio_importacion_sesion`, `sitio_importacion_detalle` | Registro de estados intermedios y resultados. | Inmediata |
| **Base de Datos** | Tablas de dominio (`sitio_torre`, `sitio_codigo_unico`) | Actualización en lote (JDBC batch_size=50) de filas OK. | Inmediata (ACID) |
| **Kafka MSK** | Topic `hublean.sites-inventory.sitios-importados-masivo.v1` | Notificación del lote completado con resumen estadístico. | Eventual (Outbox) |

---

## 8. Modelo de Datos PostgreSQL DDL (Staging Masivo)

```sql
-- Esquema: sites_inventory
CREATE SCHEMA IF NOT EXISTS sites_inventory;

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_importacion_sesion (
    id_sesion UUID PRIMARY KEY,
    entidad_objetivo VARCHAR(50) NOT NULL,
    nombre_archivo VARCHAR(255) NOT NULL,
    s3_uri VARCHAR(500) NOT NULL,
    total_filas INT NOT NULL DEFAULT 0,
    filas_ok INT NOT NULL DEFAULT 0,
    filas_error INT NOT NULL DEFAULT 0,
    estado_sesion VARCHAR(30) NOT NULL DEFAULT 'CARGADO', -- CARGADO, VALIDADO, CONFIRMADO, FINALIZADO
    usuario VARCHAR(80) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sites_inventory.sitio_importacion_detalle (
    id_detalle BIGSERIAL PRIMARY KEY,
    id_sesion UUID NOT NULL REFERENCES sites_inventory.sitio_importacion_sesion(id_sesion) ON DELETE CASCADE,
    numero_fila INT NOT NULL,
    codigo_unico VARCHAR(30) NOT NULL,
    payload_fila JSONB NOT NULL,
    estado VARCHAR(20) NOT NULL, -- OK, ERROR
    observacion TEXT NULL,
    procesado BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_importacion_detalle_sesion 
    ON sites_inventory.sitio_importacion_detalle(id_sesion, estado);
```

---

## 9. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Sitios (Frontend)
    participant API as ImportadorMasivoController
    participant S3 as Amazon S3 Bucket
    participant Val as BatchValidationEngine
    participant Svc as BatchUpdateService
    participant DB as Aurora PostgreSQL
    participant MSK as Apache Kafka (MSK)

    Gestor->>API: POST /subir (archivo .xlsx, entidad)
    API->>S3: Subir archivo temporal (s3://.../session.xlsx)
    API->>DB: INSERT INTO sitio_importacion_sesion (idSesion, CARGADO)
    API-->>Gestor: 200 OK (idSesionCarga, columnasDetectadas)

    Gestor->>API: POST /{idSesion}/validar (columnasMapeadas)
    API->>Val: procesarStreamingValidacion(idSesion)
    Val->>DB: Validar existencia de sitios y cruce de catálogos
    Val->>DB: INSERT INTO sitio_importacion_detalle (filas OK / ERROR)
    Val-->>API: Resumen (147 OK, 3 Errores)
    API-->>Gestor: 200 OK (Tabla de resultados)

    Gestor->>API: POST /{idSesion}/confirmar
    API->>Svc: aplicarPersistenciaParcial(idSesion)
    rect rgb(245, 243, 255)
        Note over Svc,DB: Batch Update Transaccional (Solo filas OK)
        Svc->>DB: UPDATE sitio_torre / sitio_codigo_unico (Batch 50)
        Svc->>DB: INSERT INTO sitio_auditoria_log (canal = 'IMPORTACIÓN MASIVA')
        Svc->>DB: UPDATE sitio_importacion_sesion (FINALIZADO)
    end
    Svc->>MSK: Publish Event (SITIOS_IMPORTADOS_MASIVO)
    Svc-->>API: 200 OK (MSG-SIT-SUC-003, totalActualizados: 147)
    API-->>Gestor: 200 OK
```

---

## 10. Lineamientos CoE y Consideraciones DevSecOps

1. **Eficiencia de Memoria y Streaming:**
   - Empleo de `StreamingSheetReader` (Apache POI SXSSF / Excel Streaming) para evitar `OutOfMemoryError` en cargas concurrentes de archivos grandes.
2. **CoE Seguridad y DevSecOps:**
   - Sanitización de extensiones MIME y escaneo antivirus en S3 Bucket mediante AWS GuardDuty.
   - Parcheo estricto de canal de auditoría: las actualizaciones automáticas quedan selladas con `"IMPORTACIÓN MASIVA"`.
3. **CoE FinOps:**
   - Política de ciclo de vida de S3 (Lifecycle Rule): eliminación automática de archivos staged a los 7 días.

---

## 11. Quality Gates Técnicos

* [x] Procesamiento streaming verificado con consumo plano de memoria JVM.
* [x] Persistencia atómica por lotes (`hibernate.jdbc.batch_size=50`).
* [x] Política de procesamiento parcial seguro: filas con `ERROR` no abortan registros con `OK`.
* [x] Auditoría integral con canal `"IMPORTACIÓN MASIVA"` en `sitio_auditoria_log`.
