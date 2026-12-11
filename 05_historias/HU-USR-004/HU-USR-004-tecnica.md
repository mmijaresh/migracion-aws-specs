---
id: HU-USR-004
title: "Especificación Técnica: Parametrización Fija, Matriz Presupuestal Multinivel y Roles de Firma Digital"
domain: usuarios
service: ms-usuarios-iam
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-004 -- Especificación Técnica: Parametrización Fija, Matriz Presupuestal Multinivel y Roles de Firma Digital

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.x), Frontend (Angular 17+), Arquitectos de Dominio Fija y DevOps.  
> **Sistema / Microservicio:** `ms-usuarios-iam` (en coordinación con `ms-fija-core`)  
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

El microservicio `ms-usuarios-iam` gestiona la parametrización de autorizaciones específicas del dominio de Red Fija para cada usuario:
1. Asignación de $N$ perfiles operativos de Fija.
2. Persistencia de la matriz tridimensional de validación presupuestal: $\langle \text{Proyecto}, \text{Jefatura Territorial}, \text{Nivel} \rangle$.
3. Asignación de roles de firma digital institucional (Roles 1 al 4) y su vinculación con subproyectos de red fija.
4. Publicación transaccional de eventos CloudEvents a Kafka MSK para que `ms-fija-core` actualice su caché distribuida de aprobaciones y firmas.

---

## 2. Datos de Infraestructura y Conexión Cloud

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Broker** | Apache Kafka 3.6+ gestionado en Amazon MSK |
| **Tópico Publicación** | `telecom.usuarios.eventos.v1` |
| **Tópico Consumo Fija** | `telecom.fija.configuracion.v1` |
| **Formato de Serialización** | CloudEvents v1.0 |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Esquema / Base de Datos** | `bd_usuarios_iam` / Esquema `iam` |
| **Tablas Asignadas** | `usuario_perfiles_fija`, `usuario_presupuesto_fija`, `usuario_firmas_fija` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente | Escenario de Error | Endpoint Actuator | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **Aurora PostgreSQL** | Fallo en persistencia relacional en batch | `/actuator/health/db` | `DOWN` | `DATABASE_BATCH_ERROR` |
| **Amazon MSK** | Fallo en publicación de evento de parametrización | `/actuator/health/kafka` | `DOWN` | `KAFKA_PUBLISH_FAILURE` |

---

## 4. Narrativa Técnica del Proceso

### Convención de Formato de Errores
> `{Nombre_Servicio}: code--> {Código_Error}:message->{Mensaje_Detallado}`

---

### Flujo 1: Actualización de Configuración Fija (`PUT /api/v1/usuarios/{usuarioId}/parametrizacion-fija`)
1. El frontend envía la solicitud `PUT /api/v1/usuarios/{usuarioId}/parametrizacion-fija` con `ParametrizacionFijaRequestDTO`.
2. El backend valida el token JWT y los roles de seguridad (`ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL`).
3. Valida la coherencia de negocio:
   - Si `nivelValidacionPresupuestal IN ('NIVEL_1', 'NIVEL_2')` y `(proyectosIds.isEmpty() || jefaturasIds.isEmpty())`: Retorna `400 Bad Request` con `codigoError=MSG-ERR-009` (`RN-USR-007`).
   - Si `!rolesFirmaIds.isEmpty()` y `subproyectosIds.isEmpty()`: Retorna `400 Bad Request` con `codigoError=MSG-ERR-010` (`RN-USR-008`).
4. En una única transacción atómica `@Transactional`:
   - Elimina las relaciones anteriores del usuario en `usuario_perfiles_fija`, `usuario_presupuesto_fija` y `usuario_firmas_fija`.
   - Inserta en batch las nuevas filas relacionales.
   - Registra el evento en `iam.outbox_eventos`.
5. Retorna HTTP `200 OK` con `ParametrizacionFijaResponseDTO` y mensaje `MSG-SUC-004`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Path | Parámetros | Header | Rol Requerido |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/usuarios/{id}/parametrizacion-fija` | `id` (Path, Long) | `Authorization: Bearer <JWT>` | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `PUT` | `/api/v1/usuarios/{id}/parametrizacion-fija` | `id` (Path, Long)<br>Body JSON: `ParametrizacionFijaRequestDTO` | `Authorization: Bearer <JWT>`<br>`Content-Type: application/json` | `ROLE_ADMIN_SEGURIDAD` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | DTO Response | Descripción |
| :--- | :---: | :--- | :--- |
| `GET .../parametrizacion-fija` | `200 OK` | `ParametrizacionFijaResponseDTO` | Configuración consolidada de perfiles, matriz presupuestal y firmas. |
| `PUT .../parametrizacion-fija` | `200 OK` | `ParametrizacionFijaResponseDTO` | Confirmación de actualización exitosa. |
| `PUT .../parametrizacion-fija` | `400 Bad Request` | `ErrorResponseDTO` | Violación de reglas RN-USR-007 o RN-USR-008. |
| `PUT .../parametrizacion-fija` | `404 Not Found` | `ErrorResponseDTO` | Usuario no localizado. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Request Body: `PUT /api/v1/usuarios/101/parametrizacion-fija`
```json
{
  "perfilesFijaIds": [1, 3],
  "nivelValidacionPresupuestal": "NIVEL_2",
  "proyectosPresupuestalesIds": [10, 12],
  "jefaturasTerritorialesIds": [1, 14],
  "rolesFirmaIds": [2],
  "subproyectosFirmaIds": [101, 105]
}
```

### 7.2 Response Body Exitoso (HTTP 200 OK):
```json
{
  "usuarioId": 101,
  "username": "calvarado",
  "perfilesFija": [
    { "id": 1, "codigo": "GESTOR_OBRAS_FIJA", "nombre": "Gestor de Obras Fija" },
    { "id": 3, "codigo": "VALIDADOR_LIQUIDACION", "nombre": "Validador de Liquidación" }
  ],
  "validacionPresupuestal": {
    "nivel": "NIVEL_2",
    "proyectos": [{ "id": 10, "nombre": "FTTH" }, { "id": 12, "nombre": "HFC" }],
    "jefaturas": [{ "id": 1, "nombre": "Arequipa" }, { "id": 14, "nombre": "Lima Centro" }]
  },
  "firmasFija": {
    "rolesFirma": [{ "id": 2, "codigo": "ROL_2_JEFE_TDP", "nombre": "Jefe TDP" }],
    "subproyectos": [{ "id": 101, "nombre": "FTTH_B2B" }, { "id": 105, "nombre": "RED_PRIMARIA" }]
  },
  "actualizadoPor": "calvarado",
  "fechaActualizacion": "2026-09-17T13:00:00Z"
}
```

---

## 8. Matriz de Sincronización y Eventos Kafka

* **Tópico:** `telecom.usuarios.eventos.v1`
* **Evento:** `com.telecom.usuarios.parametrizacion_fija_actualizada` (CloudEvents v1.0)

```json
{
  "specversion": "1.0",
  "type": "com.telecom.usuarios.parametrizacion_fija_actualizada",
  "source": "/telecom/iam/ms-usuarios-iam",
  "id": "evt-fij-101a23b4-6d30-494c-8633-72ffacc40404",
  "time": "2026-09-17T13:00:00Z",
  "datacontenttype": "application/json",
  "data": {
    "usuarioId": 101,
    "username": "calvarado",
    "perfilesFija": ["GESTOR_OBRAS_FIJA", "VALIDADOR_LIQUIDACION"],
    "nivelPresupuestal": "NIVEL_2",
    "proyectosIds": [10, 12],
    "jefaturasIds": [1, 14],
    "rolesFirmaIds": [2],
    "subproyectosIds": [101, 105]
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```sql
-- Perfiles Fija asociados
CREATE TABLE IF NOT EXISTS iam.usuario_perfiles_fija (
    usuario_id BIGINT NOT NULL REFERENCES iam.usuarios(id) ON DELETE CASCADE,
    perfil_fija_id INT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    PRIMARY KEY (usuario_id, perfil_fija_id)
);

-- Matriz de Validación Presupuestal Fija
CREATE TABLE IF NOT EXISTS iam.usuario_presupuesto_fija (
    id BIGSERIAL PRIMARY KEY,
    usuario_id BIGINT NOT NULL REFERENCES iam.usuarios(id) ON DELETE CASCADE,
    proyecto_id INT NOT NULL,
    jefatura_id INT NOT NULL,
    nivel_validacion VARCHAR(20) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    CONSTRAINT chk_nivel_val CHECK (nivel_validacion IN ('NINGUNO', 'NIVEL_1', 'NIVEL_2')),
    CONSTRAINT uq_usuario_proy_jef UNIQUE (usuario_id, proyecto_id, jefatura_id)
);

-- Asignación de Roles de Firma y Subproyectos
CREATE TABLE IF NOT EXISTS iam.usuario_firmas_fija (
    id BIGSERIAL PRIMARY KEY,
    usuario_id BIGINT NOT NULL REFERENCES iam.usuarios(id) ON DELETE CASCADE,
    rol_firma_id INT NOT NULL,
    subproyecto_id INT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    CONSTRAINT uq_usuario_rol_subproy UNIQUE (usuario_id, rol_firma_id, subproyecto_id)
);

CREATE INDEX idx_presupuesto_busqueda ON iam.usuario_presupuesto_fija (usuario_id, nivel_validacion);
CREATE INDEX idx_firmas_busqueda ON iam.usuario_firmas_fija (usuario_id, rol_firma_id);
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as "Administrador / Gestor"
    participant UI as "Angular 17+ (Configuración Fija)"
    participant GW as "Amazon API Gateway"
    participant MS as "ms-usuarios-iam"
    participant DB as "Aurora PostgreSQL"
    participant KFK as "Amazon MSK (Kafka)"
    participant FijaSvc as "ms-fija-core (Cache Aprobaciones)"

    Admin->>UI: Configura perfiles, proyectos, jefaturas y firmas Fija
    Admin->>UI: Clic en "Guardar Configuración Fija" y confirma MSG-CNF-004
    UI->>GW: PUT /api/v1/usuarios/101/parametrizacion-fija (JSON)
    GW->>MS: Enruta con Bearer JWT
    activate MS
    MS->>DB: BEGIN TRANSACTION
    MS->>DB: DELETE FROM iam.usuario_perfiles_fija WHERE usuario_id=101
    MS->>DB: DELETE FROM iam.usuario_presupuesto_fija WHERE usuario_id=101
    MS->>DB: DELETE FROM iam.usuario_firmas_fija WHERE usuario_id=101
    MS->>DB: INSERT BATCH INTO usuario_perfiles_fija, usuario_presupuesto_fija, usuario_firmas_fija
    MS->>DB: INSERT INTO iam.outbox_eventos (type='parametrizacion_fija_actualizada')
    MS->>DB: COMMIT TRANSACTION
    deactivate MS
    MS-->>GW: HTTP 200 OK (ParametrizacionFijaResponseDTO)
    GW-->>UI: Renderiza notificación de éxito MSG-SUC-004

    Note over MS,KFK: Publicación Outbox Asíncrona
    MS->>KFK: send(tópico: telecom.usuarios.eventos.v1, parametrizacion_fija_actualizada)
    KFK->>FijaSvc: Consume evento y refresca caché Redis de firmantes y autorizadores
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

* **DoR Técnico:** Contrato OpenAPI para parametrización Fija, validaciones de reglas `RN-USR-007` y `RN-USR-008`, esquema DDL para matrices en PostgreSQL.
* **DoD Técnico:** Cobertura de pruebas unitarias $\ge 85\%$, transacciones atómicas verificadas con Testcontainers, eventos Kafka consumidos por `ms-fija-core`.
