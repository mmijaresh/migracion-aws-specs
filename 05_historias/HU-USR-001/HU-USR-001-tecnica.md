---
id: HU-USR-001
title: "Especificación Técnica: Microservicio de Administración de Usuarios, Grilla Reactiva, Soft Delete y Firmas"
domain: usuarios
service: ms-usuarios-iam
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-001 -- Especificación Técnica: Microservicio de Administración de Usuarios, Grilla Reactiva, Soft Delete y Firmas

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.x), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Microservicio:** `ms-usuarios-iam`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Listo para Implementación (DoR Técnico Aprobado)  
> **Última Actualización:** 2026-09-17  

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Infraestructura y Conexión Cloud](#2-datos-de-infraestructura-y-conexión-cloud)
- [3. Tabla de Errores de Conectividad y Salud](#3-tabla-de-errores-de-conectividad-y-salud)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Sincronización y Eventos Kafka](#8-matriz-de-sincronización-y-eventos-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql)
- [10. Diagrama de Secuencia E2E](#10-diagrama-de-secuencia-e2e)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

El microservicio `ms-usuarios-iam` constituye el componente central del Shared Kernel de seguridad e identidades del ecosistema HubLean en AWS. Para esta historia, el microservicio expone las capacidades de:
1. Consulta paginada, ordenamiento y búsqueda multicriterio en tiempo real sobre la nómina de usuarios internos y de contratas.
2. Conmutación controlada del estado operativo del usuario (`ACTIVO` $\leftrightarrow$ `INACTIVO`) bajo el patrón de inactivación lógica (*Soft Delete*), publicando eventos de sincronización a Kafka.
3. Generación de URLs prefirmadas seguras de Amazon S3 (TTL 15 min) para la descarga y visualización de la rúbrica gráfica digital autorizada.
4. Generación y streaming de reportes multiformato (`.csv`, `.xlsx`, `.pdf`) respetando límites de memoria y codificación UTF-8 con BOM.

---

## 2. Datos de Infraestructura y Conexión Cloud

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Broker** | Apache Kafka 3.6+ gestionado en Amazon MSK |
| **URL (Bootstrap Servers)** | `b-1.msk-cluster-telecom.prod.aws.internal:9092,b-2.msk-cluster-telecom.prod.aws.internal:9092` |
| **Tópico Publicación** | `telecom.usuarios.eventos.v1` |
| **Tópico DLT (Dead Letter Topic)** | `telecom.usuarios.eventos.v1.dlt` |
| **Formato de Serialización** | CloudEvents v1.0 (JSON con Schema Registry) |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Motor** | PostgreSQL 16 (Amazon Aurora Serverless v2 / Multi-AZ) |
| **URL / Endpoint** | `aurora-pg-usuarios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_usuarios_iam` / Esquema `iam` |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 20`, `minimum-idle: 5`) |

### 2.3 Conexión a Object Storage (Amazon S3)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Servicio Storage** | Amazon Simple Storage Service (S3) |
| **Bucket Privado** | `telecom-usuarios-firmas-prod` |
| **Directorio Base** | `firmas-digitales/{usuarioId}/` |
| **Políticas de Acceso** | Cifrado SSE-KMS en reposo, bloqueo público total, acceso vía IAM Role de Pod EKS |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente / Dependencia | Escenario de Falla | Endpoint Actuator | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **Amazon MSK** | Pérdida de conectividad con clúster Kafka | `/actuator/health/kafka` | `DOWN` | `KAFKA_CLUSTER_UNAVAILABLE` |
| **Aurora PostgreSQL** | Fallo de conexión o pool agotado | `/actuator/health/db` | `DOWN` | `POSTGRES_DATABASE_UNAVAILABLE` |
| **Amazon S3** | Timeout o error de autenticación IAM en S3 | `/actuator/health/s3` | `DOWN` | `S3_STORAGE_UNREACHABLE` |

---

## 4. Narrativa Técnica del Proceso

### Convención de Formato de Errores
> Para todas las respuestas de excepción, se aplica el estándar corporativo:  
> `{Nombre_Servicio}: code--> {Código_Error}:message->{Mensaje_Detallado}`  
> *Ejemplo:* `'ms-usuarios-iam: code--> FAILED_PRECONDITION:message->El usuario se encuentra inactivo'`

---

### Flujo 1: Consulta Paginada y Búsqueda Multicriterio (`GET /api/v1/usuarios`)
1. El frontend Angular 17+ envía la petición HTTP:  
   `GET /api/v1/usuarios?search={term}&eeccId={id}&estado={estado}&page=0&size=15&sort=apellidoPaterno,asc`  
   incluyendo cabecera `Authorization: Bearer <JWT>` y `X-Correlation-Id`.
2. El API Gateway y el filtro de Spring Security validan el token JWT, verificando la presencia del rol `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` y scope `usuarios:profile:read`.  
   - **Si el token es inválido o expiró:** Retorna `401 Unauthorized` con `code--> UNAUTHENTICATED:message->Token JWT inválido o ausente`.
   - **Si carece de los roles requeridos:** Retorna `403 Forbidden` con `code--> PERMISSION_DENIED:message->No posee privilegios de administración de usuarios`.
3. La capa de persistencia `UsuarioRepository` ejecuta una consulta dinámica utilizando `Spring Data JPA Specifications` o QueryDSL sobre la vista indexada:
   ```sql
   SELECT u.id, u.username, u.nombre, u.apellido_paterno, u.apellido_materno,
          u.tipo_documento, u.numero_documento, e.id AS eecc_id, e.razon_social AS eecc_nombre,
          u.estado, (u.firma_s3_key IS NOT NULL) AS tiene_firma
   FROM iam.usuarios u
   LEFT JOIN iam.empresas_colaboradoras e ON u.eecc_id = e.id
   WHERE (:search IS NULL OR (
         LOWER(u.nombre) LIKE LOWER(CONCAT('%', :search, '%')) OR
         LOWER(u.apellido_paterno) LIKE LOWER(CONCAT('%', :search, '%')) OR
         LOWER(u.apellido_materno) LIKE LOWER(CONCAT('%', :search, '%')) OR
         LOWER(u.username) LIKE LOWER(CONCAT('%', :search, '%')) OR
         u.numero_documento LIKE CONCAT('%', :search, '%') OR
         LOWER(e.razon_social) LIKE LOWER(CONCAT('%', :search, '%'))
   ))
   AND (:eeccId IS NULL OR u.eecc_id = :eeccId)
   AND (:estado IS NULL OR u.estado = :estado)
   ORDER BY u.apellido_paterno ASC
   LIMIT :size OFFSET :offset;
   ```
4. Se mapean los resultados al DTO `PageResponse<UsuarioSummaryDTO>` y se retorna HTTP `200 OK`.

---

### Flujo 2: Conmutación de Estado Soft Delete (`PATCH /api/v1/usuarios/{usuarioId}/estado`)
1. El frontend envía la solicitud `PATCH /api/v1/usuarios/{usuarioId}/estado` con el cuerpo `{"estado": "INACTIVO"}` tras la confirmación modal del usuario.
2. El servicio valida la existencia del `usuarioId`:
   - **Si no existe:** Retorna HTTP `404 Not Found` con `code--> NOT_FOUND:message->Usuario con id {id} no existe`.
3. Se actualiza el campo `estado = 'INACTIVO'` y `updated_at = NOW()`.
4. Mediante el patrón **Transactional Outbox**, en la misma transacción ACID de PostgreSQL se inserta el evento en la tabla `iam.outbox_eventos`:
   - `aggregate_type = 'USUARIO'`
   - `event_type = 'com.telecom.usuarios.estado_actualizado'`
   - `payload = JSON({ "usuarioId": 105, "username": "jlopez_cobra", "nuevoEstado": "INACTIVO", "timestamp": "2026-09-17T12:00:00Z" })`
5. Un worker en segundo plano (Debezium CDC o Spring Scheduled Publisher) lee la tabla Outbox y publica el mensaje en Amazon MSK tópico `telecom.usuarios.eventos.v1`.
6. El microservicio responde HTTP `200 OK` con el DTO actualizado `UsuarioStatusResponseDTO`.

---

### Flujo 3: Obtención de Rúbrica Digital Segura (`GET /api/v1/usuarios/{usuarioId}/firma`)
1. El usuario presiona el botón de descarga de rúbrica en la fila correspondiente.
2. El frontend ejecuta `GET /api/v1/usuarios/{usuarioId}/firma`.
3. El backend verifica si el usuario posee `firma_s3_key`:
   - **Si es NULL:** Retorna HTTP `404 Not Found` con `codigoError=MSG-ERR-002: El usuario no cuenta con rúbrica registrada`.
4. Si existe, invoca el cliente de AWS SDK for Java v2 (`S3Presigner`) generando una URL prefirmada GET con duración de 15 minutos:
   ```java
   GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
       .signatureDuration(Duration.ofMinutes(15))
       .getObjectRequest(b -> b.bucket(bucketName).key(firmaS3Key))
       .build();
   ```
5. Retorna HTTP `200 OK` con `{ "presignedUrl": "https://...", "expiresInSeconds": 900 }`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Path | Query / Path Params | Header | Rol Requerido |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/usuarios` | `search` (String, opcional)<br>`eeccId` (Long, opcional)<br>`estado` (String: ACTIVO\|INACTIVO)<br>`page` (int, def: 0)<br>`size` (int, def: 15)<br>`sort` (String, def: id,desc) | `Authorization: Bearer <JWT>`<br>`X-Correlation-Id` | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `PATCH` | `/api/v1/usuarios/{usuarioId}/estado` | `usuarioId` (Long, requerido en Path)<br>Body JSON: `{"estado": "ACTIVO"\|"INACTIVO"}` | `Authorization: Bearer <JWT>`<br>`Content-Type: application/json` | `ROLE_ADMIN_SEGURIDAD` |
| `GET` | `/api/v1/usuarios/{usuarioId}/firma` | `usuarioId` (Long, requerido en Path) | `Authorization: Bearer <JWT>` | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `GET` | `/api/v1/usuarios/exportar` | `formato` (String: csv\|xlsx\|pdf)<br>`search` (String, opcional)<br>`estado` (String, opcional) | `Authorization: Bearer <JWT>` | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Estructura Response DTO | Descripción |
| :--- | :---: | :--- | :--- |
| `/api/v1/usuarios` | `200 OK` | `PageResponse<UsuarioSummaryDTO>` | Lista paginada con totalElements, totalPages, content. |
| `/api/v1/usuarios` | `401 Unauthorized` | `ErrorResponseDTO` | Sesión no autenticada o token inválido. |
| `/api/v1/usuarios` | `403 Forbidden` | `ErrorResponseDTO` | Permisos insuficientes para consultar usuarios. |
| `PATCH .../estado` | `200 OK` | `UsuarioStatusResponseDTO` | Confirmación con ID, nuevo estado y timestamp de actualización. |
| `PATCH .../estado` | `404 Not Found` | `ErrorResponseDTO` | Usuario no localizado para actualización. |
| `GET .../firma` | `200 OK` | `FirmaPresignedUrlDTO` | URL temporal prefirmada y tiempo de expiración. |
| `GET .../firma` | `404 Not Found` | `ErrorResponseDTO` | Rúbrica inexistente (`MSG-ERR-002`). |
| `GET .../exportar` | `200 OK` | `application/octet-stream` | Flujo binario del reporte con encabezado `Content-Disposition`. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Respuesta Exitosa Paginada: `GET /api/v1/usuarios` (HTTP 200 OK)
```json
{
  "totalElements": 248,
  "totalPages": 17,
  "currentPage": 0,
  "pageSize": 15,
  "content": [
    {
      "id": 101,
      "username": "calvarado",
      "nombre": "Carlos",
      "apellidoPaterno": "Alvarado",
      "apellidoMaterno": "Quiroz",
      "tipoDocumento": "DNI",
      "numeroDocumento": "45879632",
      "eecc": {
        "id": 1,
        "razonSocial": "TELEFÓNICA DEL PERÚ S.A.A."
      },
      "estado": "ACTIVO",
      "tieneFirma": true,
      "fechaCreacion": "2026-01-15T09:30:00Z"
    },
    {
      "id": 102,
      "username": "jlopez_cobra",
      "nombre": "Juan",
      "apellidoPaterno": "López",
      "apellidoMaterno": "Salazar",
      "tipoDocumento": "DNI",
      "numeroDocumento": "41258963",
      "eecc": {
        "id": 5,
        "razonSocial": "COBRA PERÚ S.A."
      },
      "estado": "INACTIVO",
      "tieneFirma": false,
      "fechaCreacion": "2026-02-10T14:15:00Z"
    }
  ]
}
```

### 7.2 Request y Response: `PATCH /api/v1/usuarios/102/estado`
#### Request Body:
```json
{
  "estado": "ACTIVO"
}
```
#### Response Body (HTTP 200 OK):
```json
{
  "usuarioId": 102,
  "username": "jlopez_cobra",
  "estado": "ACTIVO",
  "actualizadoPor": "calvarado",
  "fechaActualizacion": "2026-09-17T12:35:10Z"
}
```

### 7.3 Response: `GET /api/v1/usuarios/101/firma` (HTTP 200 OK)
```json
{
  "usuarioId": 101,
  "username": "calvarado",
  "presignedUrl": "https://telecom-usuarios-firmas-prod.s3.amazonaws.com/firmas-digitales/101/rubrica.png?X-Amz-Algorithm=AWS4-HMAC-SHA256&...",
  "mimeType": "image/png",
  "expiresInSeconds": 900
}
```

### 7.4 Estructura Estándar de Error (HTTP 404 Not Found)
```json
{
  "codigoError": "MSG-ERR-002",
  "errorMessage": "ms-usuarios-iam: code--> NOT_FOUND:message->El usuario seleccionado no cuenta con un archivo de firma registrado para descargar",
  "timestamp": "2026-09-17T12:36:00Z",
  "correlationId": "c4b810ef-2882-4f3a-bf31-90aefd082531"
}
```

---

## 8. Matriz de Sincronización y Eventos Kafka

* **Tópico:** `telecom.usuarios.eventos.v1`
* **Estándar:** CloudEvents v1.0

### Payload del Evento CloudEvents: `com.telecom.usuarios.estado_actualizado`
```json
{
  "specversion": "1.0",
  "type": "com.telecom.usuarios.estado_actualizado",
  "source": "/telecom/iam/ms-usuarios-iam",
  "id": "evt-77f98e21-0c5a-4cfb-8711-2efbb1c20101",
  "time": "2026-09-17T12:35:10Z",
  "datacontenttype": "application/json",
  "data": {
    "usuarioId": 102,
    "username": "jlopez_cobra",
    "numeroDocumento": "41258963",
    "eeccId": 5,
    "estadoAnterior": "INACTIVO",
    "nuevoEstado": "ACTIVO",
    "motivo": "Reincorporación laboral",
    "operador": "calvarado"
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```sql
-- Esquema dedicado para IAM
CREATE SCHEMA IF NOT EXISTS iam;

-- Tabla de Empresas Colaboradoras (EECC)
CREATE TABLE IF NOT EXISTS iam.empresas_colaboradoras (
    id BIGSERIAL PRIMARY KEY,
    razon_social VARCHAR(150) NOT NULL UNIQUE,
    ruc VARCHAR(11) NOT NULL UNIQUE,
    es_tdp BOOLEAN DEFAULT FALSE NOT NULL,
    estado VARCHAR(20) DEFAULT 'ACTIVO' NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW() NOT NULL
);

-- Tabla Maestra de Usuarios
CREATE TABLE IF NOT EXISTS iam.usuarios (
    id BIGSERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    apellido_paterno VARCHAR(100) NOT NULL,
    apellido_materno VARCHAR(100) NOT NULL,
    tipo_documento VARCHAR(20) DEFAULT 'DNI' NOT NULL,
    numero_documento VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(150) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    eecc_id BIGINT NOT NULL REFERENCES iam.empresas_colaboradoras(id),
    estado VARCHAR(20) DEFAULT 'ACTIVO' NOT NULL,
    firma_s3_key VARCHAR(255),
    firma_mime_type VARCHAR(50),
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    created_by VARCHAR(50) NOT NULL,
    updated_by VARCHAR(50) NOT NULL,
    CONSTRAINT chk_usuario_estado CHECK (estado IN ('ACTIVO', 'INACTIVO'))
);

-- Índices de alto rendimiento para búsqueda reactiva y filtros
CREATE INDEX IF NOT EXISTS idx_usuarios_busqueda_trgm 
ON iam.usuarios USING btree (username, apellido_paterno, apellido_materno, numero_documento);

CREATE INDEX IF NOT EXISTS idx_usuarios_eecc_estado 
ON iam.usuarios (eecc_id, estado);

-- Tabla de Outbox Transaccional para Eventos Kafka
CREATE TABLE IF NOT EXISTS iam.outbox_eventos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    aggregate_type VARCHAR(50) NOT NULL,
    aggregate_id VARCHAR(50) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    payload JSONB NOT NULL,
    estado VARCHAR(20) DEFAULT 'PENDIENTE' NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    published_at TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_outbox_pendientes 
ON iam.outbox_eventos (estado, created_at) WHERE estado = 'PENDIENTE';
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as "Administrador / Gestor"
    participant UI as "Angular 17+ (DataTable)"
    participant GW as "Amazon API Gateway"
    participant MS as "ms-usuarios-iam"
    participant DB as "Aurora PostgreSQL"
    participant S3 as "Amazon S3 (Firmas)"
    participant KFK as "Amazon MSK (Kafka)"

    Note over Admin,UI: Caso 1: Carga y Búsqueda Paginada
    Admin->>UI: Accede a Mantenimiento de Usuarios
    UI->>GW: GET /api/v1/usuarios?page=0&size=15&search=cobra (Bearer JWT)
    GW->>MS: Enruta con claims validados
    MS->>DB: SELECT * FROM iam.usuarios WHERE ... LIMIT 15 OFFSET 0
    DB-->>MS: Retorna 15 registros y total count (248)
    MS-->>GW: HTTP 200 OK (PageResponse<UsuarioSummaryDTO>)
    GW-->>UI: Renderiza grilla con badges semánticos

    Note over Admin,UI: Caso 2: Descarga Segura de Firma Digital
    Admin->>UI: Clic en "Descargar Firma" de usuario ID 101
    UI->>MS: GET /api/v1/usuarios/101/firma
    MS->>DB: SELECT firma_s3_key FROM iam.usuarios WHERE id=101
    DB-->>MS: firma_s3_key="firmas-digitales/101/rubrica.png"
    MS->>S3: S3Presigner.presignGetObject(TTL: 15 min)
    S3-->>MS: Genera https://s3.amazonaws.com/...
    MS-->>UI: HTTP 200 OK { presignedUrl, expiresInSeconds: 900 }
    UI->>Admin: Abre descarga directa de imagen en navegador

    Note over Admin,UI: Caso 3: Inactivación Lógica (Soft Delete)
    Admin->>UI: Clic en desactivar usuario ID 102
    UI->>Admin: Despliega modal MSG-CNF-001
    Admin->>UI: Confirma conmutación de estado
    UI->>MS: PATCH /api/v1/usuarios/102/estado { estado: "INACTIVO" }
    activate MS
    MS->>DB: BEGIN TRANSACTION
    MS->>DB: UPDATE iam.usuarios SET estado='INACTIVO' WHERE id=102
    MS->>DB: INSERT INTO iam.outbox_eventos (event_type, payload)
    MS->>DB: COMMIT TRANSACTION
    deactivate MS
    MS-->>UI: HTTP 200 OK (UsuarioStatusResponseDTO)
    UI->>Admin: Notifica éxito con MSG-SUC-001 y badge rojo
    
    Note over MS,KFK: Proceso Asíncrono Outbox
    MS->>DB: SELECT * FROM iam.outbox_eventos WHERE estado='PENDIENTE'
    MS->>KFK: send(tópico: telecom.usuarios.eventos.v1, CloudEvent)
    KFK-->>MS: ACK recibido
    MS->>DB: UPDATE iam.outbox_eventos SET estado='PUBLICADO'
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

* **Definition of Ready (DoR Técnico):**
  - [x] Contratos OpenAPI 3.0 definidos con códigos HTTP 200, 400, 401, 403, 404, 409, 500.
  - [x] Script DDL PostgreSQL para esquema `iam` con llaves foráneas e índices B-tree.
  - [x] Tópico Kafka MSK registrado y formato de evento CloudEvents v1.0 aprobado.
  - [x] Políticas de seguridad para S3 Presigned URLs con expiración estricta de 15 minutos.
* **Definition of Done (DoD Técnico):**
  - [ ] Microservicio desarrollado en Java 21 / Spring Boot 3 con cobertura unitaria $\ge 85\%$.
  - [ ] Análisis de seguridad y calidad en SonarQube con 0 vulnerabilidades (Quality Gate verde).
  - [ ] Pruebas de integración E2E con Testcontainers para PostgreSQL y Kafka ejecutadas exitosamente.
  - [ ] Pipeline CI/CD despliega en AWS EKS Staging y pasa chequeo `/actuator/health`.
