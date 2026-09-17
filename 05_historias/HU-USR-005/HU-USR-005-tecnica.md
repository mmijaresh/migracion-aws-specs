---
id: HU-USR-005
title: "Especificación Técnica: Parametrización Más Despliegue, Perfiles Móviles, Firmas y Sincronización Kafka"
domain: usuarios
service: ms-usuarios-iam
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-USR-005 -- Especificación Técnica: Parametrización Más Despliegue, Perfiles Móviles, Firmas y Sincronización Kafka

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.x), Frontend (Angular 17+), Arquitectos Cloud y DevOps.  
> **Sistema / Microservicio:** `ms-usuarios-iam` (en coordinación con `ms-despliegue-orchestrator`)  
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

El microservicio `ms-usuarios-iam` expone la gestión transaccional de perfiles y roles de firma institucional para las operaciones de Más Despliegue (Red Móvil y Transporte de Fibra Óptica), garantizando la regla de unicidad de EECC y publicando eventos a Amazon MSK para que el orquestador móvil actualice sus listas de autorización.

---

## 2. Datos de Infraestructura y Conexión Cloud

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Broker** | Apache Kafka 3.6+ gestionado en Amazon MSK |
| **Tópico Publicación** | `telecom.usuarios.eventos.v1` |
| **Formato de Serialización** | CloudEvents v1.0 |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **Esquema / Base de Datos** | `bd_usuarios_iam` / Esquema `iam` |
| **Tablas Asignadas** | `usuario_perfiles_despliegue`, `usuario_firmas_despliegue` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente | Escenario de Error | Endpoint Actuator | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **Aurora PostgreSQL** | Error de persistencia en tablas de despliegue | `/actuator/health/db` | `DOWN` | `POSTGRES_TX_FAILED` |
| **Amazon MSK** | Fallo en publicación de evento | `/actuator/health/kafka` | `DOWN` | `MSK_PRODUCER_ERROR` |

---

## 4. Narrativa Técnica del Proceso

### Convención de Formato de Errores
> `{Nombre_Servicio}: code--> {Código_Error}:message->{Mensaje_Detallado}`

---

### Flujo: Actualización de Parámetros Móviles (`PUT /api/v1/usuarios/{usuarioId}/parametrizacion-mas-despliegue`)
1. El frontend envía la solicitud `PUT /api/v1/usuarios/{usuarioId}/parametrizacion-mas-despliegue` con `ParametrizacionDespliegueRequestDTO`.
2. El backend valida el token JWT y roles administrativos.
3. Se verifica la regla `RN-USR-006`: si el usuario tiene `rolFirma = 3 (Jefe EECC)`, valida que los `subproyectosIds` asignados correspondan contractualmente a la `eecc_id` del usuario en la base de datos.
   - Si se detecta asignación a contrata ajena: Retorna `400 Bad Request` con `codigoError=MSG-ERR-012`.
4. En una transacción `@Transactional`:
   - Elimina las relaciones previas en `usuario_perfiles_despliegue` y `usuario_firmas_despliegue`.
   - Inserta los nuevos registros en batch.
   - Registra el evento Outbox `com.telecom.usuarios.parametrizacion_despliegue_actualizada`.
5. Retorna HTTP `200 OK` con `MSG-SUC-005`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Path | Parámetros | Header | Rol Requerido |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/usuarios/{id}/parametrizacion-mas-despliegue` | `id` (Path, Long) | `Authorization: Bearer <JWT>` | `ROLE_ADMIN_SEGURIDAD`, `ROLE_GESTOR_INTEGRATEL` |
| `PUT` | `/api/v1/usuarios/{id}/parametrizacion-mas-despliegue` | `id` (Path, Long)<br>Body JSON: `ParametrizacionDespliegueRequestDTO` | `Authorization: Bearer <JWT>`<br>`Content-Type: application/json` | `ROLE_ADMIN_SEGURIDAD` |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | DTO Response | Descripción |
| :--- | :---: | :--- | :--- |
| `GET .../parametrizacion-mas-despliegue` | `200 OK` | `ParametrizacionDespliegueResponseDTO` | Consulta de perfiles y firmas asignadas a Más Despliegue. |
| `PUT .../parametrizacion-mas-despliegue` | `200 OK` | `ParametrizacionDespliegueResponseDTO` | Confirmación de actualización exitosa. |
| `PUT .../parametrizacion-mas-despliegue` | `400 Bad Request` | `ErrorResponseDTO` | Violación de contrata unitaria o subproyectos sin proyecto. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Request Body: `PUT /api/v1/usuarios/101/parametrizacion-mas-despliegue`
```json
{
  "perfilesDespliegueIds": [1, 2],
  "rolesFirmaIds": [4],
  "proyectosFirmaIds": [20, 21],
  "subproyectosFirmaIds": [201, 204]
}
```

### 7.2 Response Body Exitoso (HTTP 200 OK):
```json
{
  "usuarioId": 101,
  "username": "calvarado",
  "perfilesDespliegue": [
    { "id": 1, "codigo": "GESTOR_DESPLIEGUE_MOVIL", "nombre": "Gestor Despliegue Móvil" },
    { "id": 2, "codigo": "SUPERVISOR_CAMPO_MOVIL", "nombre": "Supervisor Campo Móvil" }
  ],
  "firmasDespliegue": {
    "rolesFirma": [{ "id": 4, "codigo": "ROL_4_SUPERVISOR", "nombre": "Supervisor Integratel" }],
    "proyectos": [{ "id": 20, "nombre": "MÓVIL" }, { "id": 21, "nombre": "TRANSPORTE FO" }],
    "subproyectos": [{ "id": 201, "nombre": "5G_RADIO_ACCESS" }, { "id": 204, "nombre": "FO_BACKHAUL" }]
  },
  "actualizadoPor": "calvarado",
  "fechaActualizacion": "2026-09-17T13:10:00Z"
}
```

---

## 8. Matriz de Sincronización y Eventos Kafka

* **Tópico:** `telecom.usuarios.eventos.v1`
* **Evento:** `com.telecom.usuarios.parametrizacion_despliegue_actualizada` (CloudEvents v1.0)

```json
{
  "specversion": "1.0",
  "type": "com.telecom.usuarios.parametrizacion_despliegue_actualizada",
  "source": "/telecom/iam/ms-usuarios-iam",
  "id": "evt-dsp-202b34c5-7e40-4a5d-9744-83ffbdd50505",
  "time": "2026-09-17T13:10:00Z",
  "datacontenttype": "application/json",
  "data": {
    "usuarioId": 101,
    "username": "calvarado",
    "perfilesDespliegue": ["GESTOR_DESPLIEGUE_MOVIL", "SUPERVISOR_CAMPO_MOVIL"],
    "rolesFirmaIds": [4],
    "proyectosIds": [20, 21],
    "subproyectosIds": [201, 204]
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```sql
-- Perfiles Más Despliegue
CREATE TABLE IF NOT EXISTS iam.usuario_perfiles_despliegue (
    usuario_id BIGINT NOT NULL REFERENCES iam.usuarios(id) ON DELETE CASCADE,
    perfil_despliegue_id INT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    PRIMARY KEY (usuario_id, perfil_despliegue_id)
);

-- Firmas y Subproyectos Más Despliegue
CREATE TABLE IF NOT EXISTS iam.usuario_firmas_despliegue (
    id BIGSERIAL PRIMARY KEY,
    usuario_id BIGINT NOT NULL REFERENCES iam.usuarios(id) ON DELETE CASCADE,
    rol_firma_id INT NOT NULL,
    proyecto_id INT NOT NULL,
    subproyecto_id INT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    CONSTRAINT uq_usuario_firma_despliegue UNIQUE (usuario_id, rol_firma_id, proyecto_id, subproyecto_id)
);

CREATE INDEX idx_firmas_despliegue_busqueda 
ON iam.usuario_firmas_despliegue (usuario_id, rol_firma_id);
```

---

## 10. Diagrama de Secuencia E2E

```mermaid
sequenceDiagram
    autonumber
    actor Admin as "Administrador / Gestor"
    participant UI as "Angular 17+ (Configuración Despliegue)"
    participant GW as "Amazon API Gateway"
    participant MS as "ms-usuarios-iam"
    participant DB as "Aurora PostgreSQL"
    participant KFK as "Amazon MSK (Kafka)"
    participant MovilSvc as "ms-despliegue-orchestrator"

    Admin->>UI: Asigna perfiles móviles, proyectos y subproyectos a firmar
    Admin->>UI: Clic en "Guardar Configuración +Despliegue" y confirma MSG-CNF-005
    UI->>GW: PUT /api/v1/usuarios/101/parametrizacion-mas-despliegue (JSON)
    GW->>MS: Enruta con Bearer JWT
    activate MS
    MS->>DB: BEGIN TRANSACTION
    MS->>DB: DELETE FROM iam.usuario_perfiles_despliegue WHERE usuario_id=101
    MS->>DB: DELETE FROM iam.usuario_firmas_despliegue WHERE usuario_id=101
    MS->>DB: INSERT BATCH INTO usuario_perfiles_despliegue, usuario_firmas_despliegue
    MS->>DB: INSERT INTO iam.outbox_eventos (type='parametrizacion_despliegue_actualizada')
    MS->>DB: COMMIT TRANSACTION
    deactivate MS
    MS-->>GW: HTTP 200 OK (ParametrizacionDespliegueResponseDTO)
    GW-->>UI: Muestra notificación MSG-SUC-005

    Note over MS,KFK: Publicación Outbox Asíncrona
    MS->>KFK: send(tópico: telecom.usuarios.eventos.v1, parametrizacion_despliegue_actualizada)
    KFK->>MovilSvc: Consume evento y refresca autorizaciones de firma móvil
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

* **DoR Técnico:** Contratos OpenAPI aprobados, validaciones de pertenencia única a EECC en firmas y DDL ejecutado.
* **DoD Técnico:** Cobertura de pruebas unitarias $\ge 85\%$, transacciones atómicas y sincronización con `ms-despliegue-orchestrator` en verde.
