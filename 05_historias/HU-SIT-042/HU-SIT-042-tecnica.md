---
id: HU-SIT-042
title: "Especificación Técnica: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-042 -- Especificación Técnica: Edición Individual de Nombres en el Catálogo Maestro de Controladores de Red Celular

> **Audiencia:** Desarrolladores Backend (Java 21 / Spring Boot 3.3.x), Desarrolladores Frontend (Angular 17+), DevOps, Cloud Engineers y Arquitectos de Software.  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Generated (Generado - Pendiente de Validación Técnica)  
> **Última Actualización:** 2026-11-03  

---

## Índice Técnico

- [1. Alcance General y Responsabilidades del Microservicio](#1-alcance-general-y-responsabilidades-del-microservicio)
- [2. Datos de Conexión e Infraestructura Cloud Target](#2-datos-de-conexión-e-infraestructura-cloud-target)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso y Orquestación](#4-narrativa-técnica-del-proceso-y-orquestación)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Estructuras de Request y Responses](#7-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica define la arquitectura de backend, contratos REST, persistencia relacional en Aurora PostgreSQL 16 y publicación de eventos en Apache Kafka MSK para la actualización individual y segura de nombres de controladores en el catálogo maestro gestionado por `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API REST de Actualización Individual (`PUT /api/v1/controladores/{id}`):**
   - Recibir el identificador numérico inmutable del controlador y el nuevo nombre propuesto.
   - Validar obligatoriedad, saneamiento con `trim()`, longitud máxima de 50 caracteres y juego de caracteres autorizados (`RN-SIT-216`, `RN-SIT-218`).
   - Validar unicidad global en base de datos case-insensitive excluyendo el propio ID (`RN-SIT-219`).
2. **Seguridad y Control de Acceso RBAC (`RN-SIT-206`):**
   - Validar que el token JWT contenga la autoridad `sites:controllers:edit`. Rechazar accesos no autorizados con `HTTP 403 Forbidden` (`MSG-SIT-ERR-146`).
3. **Persistencia Transaccional con Auditoría (`RN-SIT-220`, `RN-SIT-221`):**
   - Actualizar estrictamente el atributo `nombre`, `updated_at = CURRENT_TIMESTAMP` y `updated_by` (capturado desde los claims del token JWT).
   - Preservar inalterable la clave primaria `id_controlador` para salvaguardar la integridad referencial hacia `cell_inventory` y sectores.
4. **Event-Driven Architecture (Apache Kafka MSK):**
   - Emitir el evento de dominio `ControladorActualizadoEvent` en el tópico `telecom.sites.cellinventory.controladores.v1` para sincronización con sistemas satélite y analítica.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Transacción en nodo primario de escritura (Writer Endpoint). |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.controladores.v1`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM task execution roles. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`CTRL-EDIT-RBAC-403`** | Token sin claim `sites:controllers:edit` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security emite `MSG-SIT-ERR-146`. |
| **`CTRL-NOT-FOUND-404`** | `id_controlador` inexistente en catálogo | Retorno HTTP 404 Not Found | Exception Handler retorna mensaje de entidad no encontrada. |
| **`CTRL-DUPLICATE-409`** | Nombre colisiona con otro controlador activo | Retorno HTTP 409 Conflict | Controller Advice emite `MSG-SIT-ERR-151` manteniendo datos en modal. |
| **`CTRL-FORMAT-400`** | Nombre excede 50 chars o contiene caracteres prohibidos | Retorno HTTP 400 Bad Request | Constraint `@Pattern` emite `MSG-SIT-ERR-153`. |
| **`CTRL-EMPTY-400`** | Nombre vacío o solo espacios | Retorno HTTP 400 Bad Request | Constraint `@NotBlank` emite `MSG-SIT-ERR-149`. |
| **`CTRL-TX-FAIL-500`** | Falla de commit o caída de base de datos | Rollback transaccional y HTTP 500 | Transacción atómica rollback y notificación `MSG-SIT-ERR-154`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen estrictamente el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-146: No cuenta con los permisos necesarios para editar controladores.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-151: Ya existe un controlador registrado con el nombre '{nombre_controlador}'.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-149: El nombre del controlador es obligatorio.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-153: El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-154: Ocurrió un error al intentar actualizar el controlador. Por favor, intente nuevamente.`

### 4.2 Pipeline de Actualización Individual
1. **Inspección de Seguridad:** El filtro `JwtAuthenticationFilter` valida el token JWT y evalúa la presencia de la autoridad `sites:controllers:edit`. De carecer de ella, aborta con `HTTP 403 Forbidden`.
2. **Validación Sintáctica:**
   - La anotación `@Valid` sobre el DTO de entrada comprueba `@NotBlank`, longitud máxima 50 y patrón regular `^[a-zA-Z0-9_/\-\s]{1,50}$`.
   - El servicio aplica saneamiento de espacios mediante `trim()`.
3. **Verificación de Existencia y Unicidad en BD:**
   - Comprueba la existencia del registro por ID (`findById`). Si no existe, lanza `EntityNotFoundException` (`HTTP 404`).
   - Comprueba si el nuevo nombre difiere del actual (case-insensitive). Si no hay cambios en la denominación, omite la consulta de colisión y completa la operación (No-Op exitoso).
   - Si el nombre cambió, ejecuta:
     ```sql
     SELECT EXISTS (
         SELECT 1 
         FROM cell_inventory.tbl_controladores 
         WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(:nuevoNombre)) 
           AND id_controlador <> :idControlador
           AND estado = 'ACTIVO'
     );
     ```
   - Si la consulta retorna `true`, lanza `ControladorDuplicateException` resultando en `HTTP 409 Conflict` con `MSG-SIT-ERR-151`.
4. **Persistencia Transaccional con Auditoría:**
   - Extrae el usuario autenticado desde `SecurityContextHolder.getContext().getAuthentication().getName()`.
   - Asigna `updated_by = username` y `updated_at = OffsetDateTime.now()`.
   - Persiste la entidad bajo `@Transactional(rollbackFor = Exception.class)`.
5. **Publicación en Apache Kafka MSK:**
   - Construye y publica el evento `ControladorActualizadoEvent` usando `idControlador.toString()` como clave de partición Kafka.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint de Actualización
* **Método:** `PUT`
* **Ruta:** `/api/v1/controladores/{id}`
* **Seguridad:** Bearer Token (JWT con authority `sites:controllers:edit`)
* **Content-Type:** `application/json`

### 5.2 Parámetros de Solicitud

| Parámetro | Ubicación | Tipo | ¿Obligatorio? | Validaciones / Constraints | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `id` | Path | Long | **Sí** | `> 0`, numérico entero | Identificador único inmutable del controlador en catálogo. |
| `nombre` | Body (JSON) | String | **Sí** | `@NotBlank`, `@Size(max = 50)`, `@Pattern(regexp = "^[a-zA-Z0-9_/\\-\\s]{1,50}$")` | Nueva denominación propuesta para el controlador. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Códigos de Respuesta HTTP

| Código HTTP | Descripción | Condición Disparadora |
| :---: | :--- | :--- |
| **`200 OK`** | Actualización exitosa | El controlador fue actualizado satisfactoriamente en base de datos. |
| **`400 Bad Request`** | Error de validación | Nombre nulo, vacío, excede 50 chars o contiene caracteres prohibidos. |
| **`403 Forbidden`** | Acceso denegado | Token JWT no contiene la autoridad `sites:controllers:edit`. |
| **`404 Not Found`** | Recurso no encontrado | No existe un controlador con el `id` especificado en la ruta. |
| **`409 Conflict`** | Colisión de unicidad | Ya existe otro controlador activo registrado con ese mismo nombre. |
| **`500 Internal Error`**| Error de servidor | Fallo de persistencia transaccional o indisponibilidad de base de datos. |

### 6.2 Atributos del DTO de Respuesta (`ControladorResponseDto`)

| Atributo | Tipo | Descripción | Ejemplo |
| :--- | :--- | :--- | :--- |
| `idControlador` | Long | Clave primaria inmutable del controlador. | `5` |
| `nombre` | String | Denominación actualizada del controlador. | `"BSC05_HLV_MOD"` |
| `estado` | String | Estado operativo del controlador en catálogo. | `"ACTIVO"` |
| `updatedBy` | String | Username del usuario que realizó la actualización. | `"jvaldivia"` |
| `updatedAt` | OffsetDateTime | Marca de tiempo UTC de la actualización. | `"2026-11-03T22:30:00Z"` |

---

## 7. Estructuras de Request y Responses

### 7.1 Contrato OpenAPI 3.0 (YAML)

```yaml
openapi: 3.0.3
info:
  title: API de Gestión de Controladores de Red Celular
  version: 1.0.0
paths:
  /api/v1/controladores/{id}:
    put:
      summary: Actualizar individualmente el nombre de un controlador existente
      operationId: actualizarControlador
      tags:
        - Controladores
      security:
        - BearerAuth: []
      parameters:
        - name: id
          in: path
          required: true
          description: Identificador numérico del controlador
          schema:
            type: integer
            format: int64
            example: 5
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ActualizarControladorRequestDto'
      responses:
        '200':
          description: Controlador actualizado exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ControladorResponseDto'
        '400':
          description: Error de validación en parámetros de entrada
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorDto'
        '403':
          description: Denegación de acceso por falta de permisos RBAC
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorDto'
        '404':
          description: Controlador no encontrado
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorDto'
        '409':
          description: Conflicto por colisión de unicidad contra otro controlador
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorDto'
        '500':
          description: Error interno de servidor
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ApiErrorDto'

components:
  schemas:
    ActualizarControladorRequestDto:
      type: object
      required:
        - nombre
      properties:
        nombre:
          type: string
          maxLength: 50
          pattern: '^[a-zA-Z0-9_/\-\s]{1,50}$'
          example: 'BSC05_HLV_MOD'
    ControladorResponseDto:
      type: object
      properties:
        idControlador:
          type: integer
          format: int64
          example: 5
        nombre:
          type: string
          example: 'BSC05_HLV_MOD'
        estado:
          type: string
          example: 'ACTIVO'
        updatedBy:
          type: string
          example: 'jvaldivia'
        updatedAt:
          type: string
          format: date-time
          example: '2026-11-03T22:30:00Z'
    ApiErrorDto:
      type: object
      properties:
        codigo:
          type: string
          example: 'CTRL-DUPLICATE-409'
        mensaje:
          type: string
          example: "Ya existe un controlador registrado con el nombre 'BSC09HLV'."
        marcaTiempo:
          type: string
          format: date-time
          example: '2026-11-03T22:30:00Z'
```

### 7.2 Implementación de DTOs en Java (Spring Boot 3 / Jakarta Validation)

```java
package com.telecom.sites.cellinventory.dto.request;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ActualizarControladorRequestDto {

    @NotBlank(message = "El nombre del controlador es obligatorio.")
    @Size(max = 50, message = "El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).")
    @Pattern(regexp = "^[a-zA-Z0-9_/\\-\\s]{1,50}$", message = "El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).")
    private String nombre;
}
```

```java
package com.telecom.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.OffsetDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ControladorResponseDto {
    private Long idControlador;
    private String nombre;
    private String estado;
    private String updatedBy;
    private OffsetDateTime updatedAt;
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Publicación de Evento en Kafka
Tras persistir con éxito en PostgreSQL, el microservicio publica un mensaje en Apache Kafka MSK para notificar la modificación a los consumidores suscritos.

* **Tópico:** `telecom.sites.cellinventory.controladores.v1`
* **Nombre de Evento:** `ControladorActualizadoEvent`
* **Tipo de Evento:** `domain-event`
* **Partition Key:** `idControlador.toString()` (garantiza ordenamiento secuencial por controlador)

```json
{
  "eventId": "a7b3c2d1-e5f6-4a8b-9c0d-1e2f3a4b5c6d",
  "eventType": "ControladorActualizadoEvent",
  "aggregateId": "5",
  "occurredOn": "2026-11-03T22:30:00Z",
  "version": "1.0",
  "payload": {
    "idControlador": 5,
    "nombreAnterior": "BSC05HLV",
    "nombreNuevo": "BSC05_HLV_MOD",
    "estado": "ACTIVO",
    "updatedBy": "jvaldivia"
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Diagrama Entidad-Relación (Mermaid Nativo)

```mermaid
erDiagram
    CAT_CONTROLADORES ||--o{ CELL_INVENTORY : "asigna a"

    CAT_CONTROLADORES {
        BIGSERIAL id_controlador PK "Identificador único inmutable"
        VARCHAR nombre UK "Denominación del controlador (máx 50 chars)"
        VARCHAR estado "Estado operativo: ACTIVO / INACTIVO"
        VARCHAR created_by "Usuario creador desde token JWT"
        TIMESTAMP created_at "Fecha y hora de creación UTC"
        VARCHAR updated_by "Usuario modificador desde token JWT"
        TIMESTAMP updated_at "Fecha y hora de última modificación UTC"
    }

    CELL_INVENTORY {
        BIGSERIAL id_celda PK "Identificador único de celda"
        VARCHAR codigo_celda UK "Código de celda (ej. C000000001)"
        BIGINT id_controlador FK "Referencia al controlador asignado"
        VARCHAR nombre_celda "Denominación técnica de la celda"
        VARCHAR estado "Estado operativo de la celda"
    }
```

### 9.2 Script DDL PostgreSQL 16 (Aurora Serverless v2)

```sql
-- Schema de Cell Inventory
CREATE SCHEMA IF NOT EXISTS cell_inventory;

-- Tabla Maestra de Controladores
CREATE TABLE IF NOT EXISTS cell_inventory.tbl_controladores (
    id_controlador BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    created_by VARCHAR(100) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_by VARCHAR(100),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_controlador_estado CHECK (estado IN ('ACTIVO', 'INACTIVO'))
);

-- Índice único case-insensitive para garantizar unicidad de nombre
CREATE UNIQUE INDEX IF NOT EXISTS uq_controladores_nombre_lower 
ON cell_inventory.tbl_controladores (LOWER(TRIM(nombre)));

-- Consulta de verificación de unicidad excluyendo propio ID (RN-SIT-219)
-- SELECT EXISTS (
--     SELECT 1 FROM cell_inventory.tbl_controladores 
--     WHERE LOWER(TRIM(nombre)) = LOWER(TRIM(:nuevoNombre)) 
--       AND id_controlador <> :idControlador
-- );

-- Sentencia de actualización segura (RN-SIT-220, RN-SIT-221)
-- UPDATE cell_inventory.tbl_controladores 
-- SET nombre = :nombre,
--     updated_by = :currentUser,
--     updated_at = CURRENT_TIMESTAMP
-- WHERE id_controlador = :idControlador;
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario Operativo
    participant Web as Angular 17+ Frontend
    participant GW as API Gateway (Kong / AWS)
    participant Sec as Spring Security (JWT Filter)
    participant Ctrl as ControladorController
    participant Svc as ControladorService
    participant Repo as ControladorRepository (PostgreSQL)
    participant MSK as Apache Kafka (MSK)

    User->>Web: Clic en menú '⋮' y selecciona 'Editar controlador'
    Web->>Web: Abre modal 'Editar controlador' con nombre precargado
    User->>Web: Modifica nombre a 'BSC05_HLV_MOD' y pulsa 'Guardar'
    Web->>Web: Valida formato y no vacío (trim). Deshabilita botón con 'Cargando...'
    Web->>GW: PUT /api/v1/controladores/5 (Bearer Token, JSON)
    GW->>Sec: Valida firma JWT y claims
    alt Token sin claim sites:controllers:edit
        Sec-->>GW: HTTP 403 Forbidden
        GW-->>Web: HTTP 403 Forbidden (MSG-SIT-ERR-146)
        Web->>User: Despliega error de permisos
    else Token Autorizado
        Sec->>Ctrl: Despacha request con Authentication Principal
        Ctrl->>Svc: actualizarControlador(5, requestDto, "jvaldivia")
        Svc->>Repo: findById(5)
        alt Controlador No Existe
            Repo-->>Svc: Optional.empty()
            Svc-->>Ctrl: EntityNotFoundException
            Ctrl-->>GW: HTTP 404 Not Found
            GW-->>Web: HTTP 404 Not Found
            Web->>User: Muestra error de registro inexistente
        else Controlador Existe
            Repo-->>Svc: ControladorEntity(id=5, nombre="BSC05HLV")
            alt Nombre no cambió
                Note over Svc: Omite validación de colisión (No-Op)
            else Nombre cambió
                Svc->>Repo: existsByNombreLowerAndIdNot("bsc05_hlv_mod", 5)
                Repo-->>Svc: true (Colisión con otro registro)
                opt Colisión Detectada
                    Svc-->>Ctrl: ControladorDuplicateException
                    Ctrl-->>GW: HTTP 409 Conflict (MSG-SIT-ERR-151)
                    GW-->>Web: HTTP 409 Conflict
                    Web->>Web: Rehabilita botón, modal abierto con mensaje en rojo
                    Web->>User: Muestra alerta de duplicidad para corrección
                end
            end
            Note over Svc,Repo: Transacción Atómica @Transactional
            Svc->>Repo: UPDATE tbl_controladores SET nombre = 'BSC05_HLV_MOD', updated_by = 'jvaldivia', updated_at = NOW() WHERE id = 5
            Repo-->>Svc: Entity actualizado
            Svc->>MSK: Publicar ControladorActualizadoEvent
            Svc-->>Ctrl: ControladorResponseDto
            Ctrl-->>GW: HTTP 200 OK (JSON)
            GW-->>Web: HTTP 200 OK
            Web->>Web: Cierra modal automáticamente
            Web->>Web: Actualiza reactivamente la celda de la fila en grilla
            Web->>User: Despliega Toast 'Controlador guardado exitosamente' (MSG-SIT-SUC-017)
        end
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Insumo funcional auditado y acuerdos confirmados por el analista funcional (`04_borradores/HU-SIT-042/HU-SIT-042-input.md`).
* [x] Contrato OpenAPI 3.0 definido y validado con esquemas JSON de request y response.
* [x] Reglas de negocio catalogadas (`RN-SIT-005`, `RN-SIT-206`, `RN-SIT-216`, `RN-SIT-218`, `RN-SIT-219`, `RN-SIT-220`, `RN-SIT-221`).
* [x] Estándar de mensajes de error homologados contra el catálogo de Sites Inventory.

### 11.2 Definition of Done (DoD)
* [ ] Cobertura de pruebas unitarias superior al 85% en `ControladorService` y `ControladorController`.
* [ ] Pruebas de integración con Testcontainers verificando la exclusión del ID propio en la verificación de unicidad.
* [ ] Pruebas E2E de interfaz verificando el cierre directo por `✕` / `Escape` y el refresco puntual de fila sin recargar página completa.
* [ ] Verificación de trazas de observabilidad y métricas en AWS CloudWatch y OpenTelemetry.
* [ ] Análisis de seguridad estático (SAST) sin vulnerabilidades críticas o altas en SonarQube / Snyk.

