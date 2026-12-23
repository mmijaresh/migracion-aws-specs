---
id: HU-USR-002
title: "Especificación Técnica: Gestión Segura de Credenciales, Reseteo con BCrypt y Notificación Asíncrona"
domain: usuarios
service: ms-usuarios-iam
status: Obsoleto
replaced_by: HU-USR-006
last_updated: 2026-12-11
---

# [OBSOLETO] HU-USR-002 -- Especificación Técnica: Gestión Segura de Credenciales, Reseteo con BCrypt y Notificación Asíncrona

> **⚠️ AVISO DE OBSOLESCENCIA (2026-12-11):** Historia **OBSOLETA / REEMPLAZADA** por la arquitectura Target de **Amazon Cognito federado con Microsoft Entra ID (Active Directory)** y el microservicio `ms-genesis-security` (`HU-USR-006`). No implementar.

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.x), Frontend (Angular 17+), Especialistas en Ciberseguridad y DevOps.  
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

El microservicio `ms-usuarios-iam` implementa el endpoint seguro para actualización y reseteo administrativo de contraseñas. Cumple con:
1. Validación estricta de políticas de contraseñas alineadas al **CoE Seguridad**.
2. Hashing criptográfico mediante **BCrypt** con factor de trabajo (cost factor) $\ge 12$.
3. Soporte del atajo transaccional "Establecer como DNI" con activación de bandera `must_change_password = true`.
4. Publicación transaccional (Outbox Pattern) de eventos a Apache Kafka para notificar al titular por correo y actualizar el log de auditoría.

---

## 2. Datos de Infraestructura y Conexión Cloud

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Broker** | Apache Kafka 3.6+ gestionado en Amazon MSK |
| **URL (Bootstrap Servers)** | `b-1.msk-cluster-telecom.prod.aws.internal:9092,b-2.msk-cluster-telecom.prod.aws.internal:9092` |
| **Tópico Notificaciones** | `telecom.notificaciones.eventos.v1` |
| **Tópico Auditoría IAM** | `telecom.usuarios.eventos.v1` |
| **Formato de Serialización** | CloudEvents v1.0 |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Motor** | PostgreSQL 16 (Amazon Aurora Serverless v2) |
| **URL / Endpoint** | `aurora-pg-usuarios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_usuarios_iam` / Esquema `iam` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente | Escenario de Falla | Endpoint Actuator | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **Amazon MSK** | Fallo en publicación de evento de notificación | `/actuator/health/kafka` | `DOWN` | `KAFKA_PUBLISH_FAILURE` |
| **Aurora PostgreSQL** | Fallo de actualización en tabla `iam.usuarios` | `/actuator/health/db` | `DOWN` | `DATABASE_ACCESS_FAILURE` |

---

## 4. Narrativa Técnica del Proceso

### Convención de Formato de Errores
> `{Nombre_Servicio}: code--> {Código_Error}:message->{Mensaje_Detallado}`

---

### Flujo Principal: Actualización y Reseteo de Contraseña (`POST /api/v1/usuarios/{usuarioId}/credenciales/password`)

1. El frontend Angular 17+ envía la petición HTTP:  
   `POST /api/v1/usuarios/{usuarioId}/credenciales/password`  
   incluyendo cabecera `Authorization: Bearer <JWT>`, `X-Correlation-Id` y `X-Forwarded-For` (IP del cliente).
2. El filtro de seguridad valida que el invocador cuente con el rol `ROLE_ADMIN_SEGURIDAD` y scope `usuarios:security:write`.  
   - Si no está autorizado: Retorna `403 Forbidden` con `code--> PERMISSION_DENIED:message->Acceso restringido a administradores de seguridad`.
3. El backend intercepta el cuerpo `PasswordResetRequestDTO` y valida anotaciones `@Valid`:  
   - Si `nuevaPassword` y `repetirPassword` no coinciden: Retorna `400 Bad Request` con `codigoError=MSG-ERR-003`.
   - Si `establecerDniTemporal == false` y `nuevaPassword` no cumple la regex `^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#._-])[A-Za-z\d@$!%*?&#._-]{8,64}$`: Retorna `400 Bad Request` con `codigoError=MSG-ERR-004`.
4. El servicio consulta el usuario en Aurora PostgreSQL:
   ```sql
   SELECT id, username, numero_documento, email, estado 
   FROM iam.usuarios 
   WHERE id = :usuarioId;
   ```
   - Si no existe: Retorna `404 Not Found` con `code--> NOT_FOUND:message->Usuario no existe`.
5. Si `establecerDniTemporal == true`, el backend sobrescribe la contraseña en memoria con `numero_documento` y fija `must_change_password = true`.
6. Se genera el hash criptográfico mediante Spring Security Crypto:
   ```java
   BCryptPasswordEncoder encoder = new BCryptPasswordEncoder(12);
   String passwordHash = encoder.encode(passwordPlain);
   ```
7. En una transacción `@Transactional`:
   - Se actualiza `iam.usuarios`:
     ```sql
     UPDATE iam.usuarios 
     SET password_hash = :passwordHash, 
         must_change_password = :mustChangePassword,
         password_updated_at = NOW(),
         failed_login_attempts = 0,
         updated_at = NOW(),
         updated_by = :operador
     WHERE id = :usuarioId;
     ```
   - Se inserta en `iam.outbox_eventos` el evento para despachar el correo electrónico con los datos de IP y fecha/hora.
8. Retorna HTTP `200 OK` con `PasswordResetResponseDTO`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Path | Parámetros | Header | Rol Requerido |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/usuarios/{usuarioId}/credenciales/password` | `usuarioId` (Long, Path)<br>Body JSON: `PasswordResetRequestDTO` | `Authorization: Bearer <JWT>`<br>`Content-Type: application/json`<br>`X-Forwarded-For` | `ROLE_ADMIN_SEGURIDAD` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | DTO | Descripción |
| :--- | :---: | :--- | :--- |
| `POST .../password` | `200 OK` | `PasswordResetResponseDTO` | Confirmación con usuarioId, username, mustChangePassword y fecha. |
| `POST .../password` | `400 Bad Request` | `ErrorResponseDTO` | Incumplimiento de complejidad o no coincidencia de contraseñas. |
| `POST .../password` | `403 Forbidden` | `ErrorResponseDTO` | Sin permisos de seguridad. |
| `POST .../password` | `404 Not Found` | `ErrorResponseDTO` | Usuario no localizado. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Request Body: `POST /api/v1/usuarios/102/credenciales/password`
```json
{
  "nuevaPassword": "Password@2026",
  "repetirPassword": "Password@2026",
  "establecerDniTemporal": false
}
```

### 7.2 Request Body (Atajo DNI):
```json
{
  "nuevaPassword": "",
  "repetirPassword": "",
  "establecerDniTemporal": true
}
```

### 7.3 Response Body Exitoso (HTTP 200 OK):
```json
{
  "usuarioId": 102,
  "username": "jlopez_cobra",
  "mustChangePassword": true,
  "actualizadoPor": "calvarado",
  "fechaActualizacion": "2026-09-17T12:45:00Z",
  "notificacionDespachada": true
}
```

---

## 8. Matriz de Sincronización y Eventos Kafka

* **Tópico Notificaciones:** `telecom.notificaciones.eventos.v1`
* **Estándar:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "com.telecom.notificaciones.email_despachado",
  "source": "/telecom/iam/ms-usuarios-iam",
  "id": "evt-pwd-88a712c9-4b10-482a-9411-50eefbb20202",
  "time": "2026-09-17T12:45:00Z",
  "datacontenttype": "application/json",
  "data": {
    "destinatarioEmail": "jlopez@cobra.com.pe",
    "nombreUsuario": "Juan López",
    "tipoNotificacion": "PASSWORD_RESET_ADMIN",
    "ipOrigen": "192.168.10.45",
    "operador": "calvarado",
    "esClaveTemporal": true
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```sql
-- Alteración de tabla usuarios para soporte de credenciales seguras
ALTER TABLE iam.usuarios 
ADD COLUMN IF NOT EXISTS password_hash VARCHAR(255) NOT NULL DEFAULT '$2a$12$e8YkYgD4F.U1xX3T7H3qU.7tK1O2P3Q4R5S6T7U8V9W0X1Y2Z3A4B',
ADD COLUMN IF NOT EXISTS must_change_password BOOLEAN DEFAULT FALSE NOT NULL,
ADD COLUMN IF NOT EXISTS password_updated_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
ADD COLUMN IF NOT EXISTS failed_login_attempts INT DEFAULT 0 NOT NULL,
ADD COLUMN IF NOT EXISTS locked_until TIMESTAMPTZ;
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as "Administrador de Seguridad"
    participant UI as "Angular 17+ (Modal Password)"
    participant GW as "Amazon API Gateway"
    participant MS as "ms-usuarios-iam"
    participant DB as "Aurora PostgreSQL"
    participant KFK as "Amazon MSK (Kafka)"
    participant MailSvc as "Worker Notificaciones"

    Admin->>UI: Clic en "Cambiar Contraseña"
    UI->>Admin: Despliega modal con validación reactiva
    Admin->>UI: Clic en "Establecer como DNI" y confirma MSG-CNF-002
    UI->>GW: POST /api/v1/usuarios/102/credenciales/password (establecerDniTemporal=true)
    GW->>MS: Enruta con Bearer JWT y headers de IP
    MS->>DB: SELECT numero_documento, email FROM iam.usuarios WHERE id=102
    DB-->>MS: Retorna DNI="41258963", Email="jlopez@cobra.com.pe"
    MS->>MS: BCrypt.hash("41258963", cost=12)
    activate MS
    MS->>DB: BEGIN TRANSACTION
    MS->>DB: UPDATE iam.usuarios SET password_hash=..., must_change_password=TRUE
    MS->>DB: INSERT INTO iam.outbox_eventos (event_type='email_despachado')
    MS->>DB: COMMIT TRANSACTION
    deactivate MS
    MS-->>UI: HTTP 200 OK (PasswordResetResponseDTO)
    UI->>Admin: Presenta toast de éxito MSG-SUC-002 y cierra modal

    Note over MS,KFK: Publicación Asíncrona Outbox
    MS->>KFK: send(tópico: telecom.notificaciones.eventos.v1, CloudEvent)
    KFK->>MailSvc: Consume evento y envía correo al usuario
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

* **DoR Técnico:**
  - [x] Contratos OpenAPI con validaciones de complejidad y códigos de respuesta.
  - [x] BCrypt con factor de costo 12 especificado según lineamiento CoE Seguridad.
  - [x] Evento CloudEvents estructurado y tópico Kafka definido.
* **DoD Técnico:**
  - [ ] Hashing unitario validado en JUnit 5 / Mockito con cobertura $\ge 85\%$.
  - [ ] Cero exposición de contraseñas en logs o traces (SonarQube SAST).
  - [ ] Prueba de integración Outbox con Testcontainers en verde.
