---
id: HU-USR-003
title: "Especificación Técnica: Microservicio de Identidad, Datos Generales, EECC y Carga de Firma en S3"
domain: usuarios
service: ms-usuarios-iam
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-003 -- Especificación Técnica: Microservicio de Identidad, Datos Generales, EECC y Carga de Firma en S3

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

El microservicio `ms-usuarios-iam` expone los servicios transaccionales para el alta (`POST`) y modificación integral (`PUT`) de la ficha de identidad civil de usuarios, validación de documentos peruanos, adscripción unívoca a Empresas Colaboradoras (`EECC`), despacho de eventos para verificación OTP y carga de rúbricas gráficas en Amazon S3.

---

## 2. Datos de Infraestructura y Conexión Cloud

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Tópico Publicación** | `telecom.usuarios.eventos.v1` |
| **Tópico Notificaciones OTP** | `telecom.notificaciones.eventos.v1` |
| **Formato de Serialización** | CloudEvents v1.0 |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Esquema / Base de Datos** | `bd_usuarios_iam` / Esquema `iam` |
| **Tablas Principales** | `iam.usuarios`, `iam.empresas_colaboradoras`, `iam.outbox_eventos` |

### 2.3 Conexión a Storage (Amazon S3)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Bucket** | `telecom-usuarios-firmas-prod` |
| **Directorio de Destino** | `firmas-digitales/{usuarioId}/{hash}.png` |
| **Cifrado** | Server-Side Encryption SSE-S3 |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente | Escenario de Error | Endpoint Actuator | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **Aurora PostgreSQL** | Violación de unicidad o timeout | `/actuator/health/db` | `DOWN` | `DATABASE_UNAVAILABLE` |
| **Amazon S3** | Error en persistencia multipart | `/actuator/health/s3` | `DOWN` | `S3_PERSISTENCE_FAILURE` |
| **Amazon MSK** | Fallo de publicación en tópicos | `/actuator/health/kafka` | `DOWN` | `KAFKA_PUBLISH_ERROR` |

---

## 4. Narrativa Técnica del Proceso

### Convención de Formato de Errores
> `{Nombre_Servicio}: code--> {Código_Error}:message->{Mensaje_Detallado}`

---

### Flujo 1: Creación de Usuario (`POST /api/v1/usuarios`)
1. El frontend envía una petición HTTP `POST /api/v1/usuarios` con formato `multipart/form-data`, conteniendo:
   - Parte JSON `data`: Objeto `UsuarioCreateRequestDTO`.
   - Parte binaria opcional `firma`: Archivo rasterizado (`image/png`, `image/jpeg`).
2. El backend intercepta la solicitud y valida autorizaciones (`ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL`).
3. Valida el número de documento con la regla `RN-USR-001`:
   - DNI: Expresión regular `^[0-9]{8}$`.
   - Si no cumple: Retorna HTTP `400 Bad Request` con `codigoError=MSG-ERR-005`.
4. Consulta si el documento ya se encuentra registrado:
   ```sql
   SELECT COUNT(1) FROM iam.usuarios WHERE numero_documento = :numeroDocumento AND estado != 'ELIMINADO';
   ```
   - Si existe: Retorna HTTP `409 Conflict` con `codigoError=MSG-ERR-006: Ya existe un usuario con dicho documento`.
5. Valida el formato del correo y verifica que la `EECC` exista y se encuentre activa (`RN-USR-006`).
6. Si se adjunta imagen de firma:
   - Valida que `size <= 2,097,152` bytes y que el MIME type sea `image/png` o `image/jpeg` (`RN-USR-005`). Si supera: Retorna `400 Bad Request` con `codigoError=MSG-ERR-007`.
   - Genera key en S3: `firmas-digitales/{uuid}.png` y realiza `PutObject` con metadatos y cifrado SSE-S3.
7. En una transacción `@Transactional`:
   - Genera username normalizado (ej: primera letra del nombre + apellido paterno + sufijo contrata: `msalas_cobra`).
   - Inserta el registro en `iam.usuarios`.
   - Inserta evento Outbox para despacho de código de verificación OTP a `telecom.notificaciones.eventos.v1`.
   - Inserta evento Outbox de sincronización a `telecom.usuarios.eventos.v1`.
8. Retorna HTTP `201 Created` con `UsuarioDetailDTO` y mensaje `MSG-SUC-003`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Path | Tipo Contenido | Parámetros | Rol Requerido |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/usuarios` | `multipart/form-data` | Parte `data` (JSON: UsuarioCreateDTO)<br>Parte `firma` (MultipartFile, opcional) | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `PUT` | `/api/v1/usuarios/{id}` | `multipart/form-data` | `id` (Path)<br>Parte `data` (JSON: UsuarioUpdateDTO)<br>Parte `firma` (MultipartFile, opcional) | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `GET` | `/api/v1/usuarios/{id}` | `application/json` | `id` (Path, Long) | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | DTO Response | Descripción |
| :--- | :---: | :--- | :--- |
| `POST /api/v1/usuarios` | `201 Created` | `UsuarioDetailDTO` | Datos completos del usuario creado, ID y username generado. |
| `POST /api/v1/usuarios` | `400 Bad Request` | `ErrorResponseDTO` | Documento inválido, correo mal formado o firma excesiva. |
| `POST /api/v1/usuarios` | `409 Conflict` | `ErrorResponseDTO` | Documento o username ya registrado. |
| `PUT /api/v1/usuarios/{id}` | `200 OK` | `UsuarioDetailDTO` | Confirmación de actualización de filiación. |
| `GET /api/v1/usuarios/{id}` | `200 OK` | `UsuarioDetailDTO` | Consulta de ficha de identidad y metadatos de firma. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Parte JSON `data` en Request Multipart (`POST /api/v1/usuarios`)
```json
{
  "tipoDocumento": "DNI",
  "numeroDocumento": "72145896",
  "nombre": "Marco Antonio",
  "apellidoPaterno": "Salas",
  "apellidoMaterno": "Vargas",
  "celular": "987456123",
  "email": "msalas@cobra.com.pe",
  "eeccId": 5
}
```

### 7.2 Response Exitoso: `POST /api/v1/usuarios` (HTTP 201 Created)
```json
{
  "id": 105,
  "username": "msalas_cobra",
  "tipoDocumento": "DNI",
  "numeroDocumento": "72145896",
  "nombre": "Marco Antonio",
  "apellidoPaterno": "Salas",
  "apellidoMaterno": "Vargas",
  "celular": "987456123",
  "email": "msalas@cobra.com.pe",
  "emailVerificado": false,
  "eecc": {
    "id": 5,
    "razonSocial": "COBRA PERÚ S.A."
  },
  "estado": "ACTIVO",
  "tieneFirma": true,
  "firmaS3Key": "firmas-digitales/105/rubrica_msalas.png",
  "fechaCreacion": "2026-09-17T12:50:00Z"
}
```

---

## 8. Matriz de Sincronización y Eventos Kafka

* **Tópico:** `telecom.usuarios.eventos.v1`
* **Evento:** `com.telecom.usuarios.usuario_creado` (CloudEvents v1.0)

```json
{
  "specversion": "1.0",
  "type": "com.telecom.usuarios.usuario_creado",
  "source": "/telecom/iam/ms-usuarios-iam",
  "id": "evt-usr-99c812d1-5c20-493b-8522-61ffabb30303",
  "time": "2026-09-17T12:50:00Z",
  "datacontenttype": "application/json",
  "data": {
    "usuarioId": 105,
    "username": "msalas_cobra",
    "numeroDocumento": "72145896",
    "eeccId": 5,
    "email": "msalas@cobra.com.pe",
    "tieneFirma": true
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```sql
-- Columnas adicionales de identidad y verificación en iam.usuarios
ALTER TABLE iam.usuarios 
ADD COLUMN IF NOT EXISTS celular VARCHAR(20),
ADD COLUMN IF NOT EXISTS email_verificado BOOLEAN DEFAULT FALSE NOT NULL,
ADD COLUMN IF NOT EXISTS email_verification_token VARCHAR(6),
ADD COLUMN IF NOT EXISTS email_token_expires_at TIMESTAMPTZ;

CREATE INDEX IF NOT EXISTS idx_usuarios_documento 
ON iam.usuarios (tipo_documento, numero_documento);
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as "Administrador / Gestor"
    participant UI as "Angular 17+ (Formulario Identidad)"
    participant GW as "Amazon API Gateway"
    participant MS as "ms-usuarios-iam"
    participant S3 as "Amazon S3 (Firmas)"
    participant DB as "Aurora PostgreSQL"
    participant KFK as "Amazon MSK (Kafka)"

    Admin->>UI: Completa formulario y adjunta firma PNG (450 KB)
    Admin->>UI: Clic en "Guardar Datos"
    UI->>GW: POST /api/v1/usuarios (Multipart: data JSON + firma file)
    GW->>MS: Enruta con Bearer JWT
    MS->>DB: SELECT COUNT(1) FROM iam.usuarios WHERE numero_documento='72145896'
    DB-->>MS: 0 (No existe duplicado)
    MS->>S3: PutObject(bucket="telecom-usuarios-firmas-prod", key="firmas/105/...", SSE-S3)
    S3-->>MS: 200 OK ETag
    activate MS
    MS->>DB: BEGIN TRANSACTION
    MS->>DB: INSERT INTO iam.usuarios (username, nombre, email, eecc_id, firma_s3_key)
    MS->>DB: INSERT INTO iam.outbox_eventos (type='usuario_creado')
    MS->>DB: INSERT INTO iam.outbox_eventos (type='email_otp_despacho')
    MS->>DB: COMMIT TRANSACTION
    deactivate MS
    MS-->>GW: HTTP 201 Created (UsuarioDetailDTO)
    GW-->>UI: Renderiza confirmación con MSG-SUC-003

    Note over MS,KFK: Publicación Outbox Asíncrona
    MS->>KFK: send(tópico: telecom.usuarios.eventos.v1, usuario_creado)
    MS->>KFK: send(tópico: telecom.notificaciones.eventos.v1, email_otp)
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

* **DoR Técnico:** Contrato OpenAPI multipart definido, validaciones de regex DNI/Carnet y manejo de subida S3 con SSE.
* **DoD Técnico:** Pruebas unitarias de validación y carga en S3 con Mockito, cobertura $\ge 85\%$ y SonarQube verde.
