---
id: HU-SIT-041
title: "Especificación Técnica: Creación Individual y Múltiple Dinámica de Controladores"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-041 -- Especificación Técnica: Creación Individual y Múltiple Dinámica de Controladores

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

La presente especificación técnica define la arquitectura de software, contratos de API REST por lotes, persistencia atómica en Aurora PostgreSQL 16 y publicación de eventos en Apache Kafka MSK para el registro masivo y dinámico de controladores de red móvil mediante el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API REST Batch de Creación Atómica (`POST /api/v1/controladores/batch`):**
   - Recibir una lista de 1 a 50 denominaciones de controladores (`RN-SIT-213`).
   - Validar obligatoriedad y formato (`VARCHAR(50)`, alfanuméricos, espacios, guiones medios y guiones bajos - `RN-SIT-212`, `RN-SIT-216`).
   - Validar unicidad global en base de datos case-insensitive (`RN-SIT-215`).
2. **Seguridad y Control de Acceso RBAC (`RN-SIT-206`):**
   - Verificar la autoridad `sites:controllers:create` en el token JWT. Invocaciones no autorizadas retornan `HTTP 403 Forbidden` (`MSG-SIT-ERR-145`).
3. **Persistencia Transaccional Atómica con Auditoría (`RN-SIT-217`):**
   - Ejecutar inserción en lote bajo `@Transactional(rollbackFor = Exception.class)` (*all-or-nothing*).
   - Extraer el identificador o username del usuario autenticado del token JWT para poblar la columna de auditoría `created_by`.
4. **Event-Driven Architecture (Apache Kafka MSK):**
   - Publicar el evento `ControladoresCreadosBatchEvent` en el tópico `telecom.sites.cellinventory.controladores.v1` para sincronizar a sistemas satélite de radiodifusión.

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
| **`CTRL-CREATE-RBAC-403`** | Token sin scope `sites:controllers:create` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security emite MSG-SIT-ERR-145. |
| **`CTRL-DUPLICATE-409`** | Nombre de controlador preexistente en catálogo | Retorno HTTP 409 Conflict | Controller Advice emite MSG-SIT-ERR-151 conservando datos en modal. |
| **`CTRL-INVALID-BATCH-400`**| Lista vacía o que supera el límite de 50 filas | Retorno HTTP 400 Bad Request | Constraint `@Size(min = 1, max = 50)` emite validación. |
| **`CTRL-FORMAT-400`** | Nombre supera 50 caracteres o caracteres prohibidos | Retorno HTTP 400 Bad Request | Constraint `@Pattern` emite MSG-SIT-ERR-153. |
| **`CTRL-TX-FAIL-500`** | Falla de commit transaccional en base de datos | Rollback total y retorno HTTP 500 | Transacción atómica rollback y notificación MSG-SIT-ERR-152. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen estrictamente el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-145: No cuenta con los permisos necesarios para crear controladores.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-151: El controlador '{nombre_controlador}' ya se encuentra registrado en el sistema.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-153: El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres alfanuméricos).`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-152: Ocurrió un error inesperado al intentar guardar los controladores. Por favor, intente nuevamente.`

### 4.2 Pipeline de Inserción en Lote Atómica
1. **Inspección de Seguridad:** El filtro `JwtAuthenticationFilter` valida el token y la autoridad `sites:controllers:create`. Si no la posee, retorna `HTTP 403 Forbidden`.
2. **Validación de Lote y Sintaxis:**
   - Valida que la colección contenga entre 1 y 50 elementos (`@Size(min = 1, max = 50)`).
   - Valida que cada nombre cumpla la expresión regular `^[a-zA-Z0-9_\-\s]{1,50}$`.
   - Normaliza cada cadena aplicando `trim()`.
3. **Validación de Unicidad Intra-Lote y Global:**
   - Comprueba que la lista no contenga duplicados internos mediante un `HashSet` sobre nombres en mayúsculas.
   - Consulta colisión en base de datos:
     `SELECT nombre FROM cell_inventory.tbl_controladores WHERE LOWER(nombre) IN (:nombresLower)`
   - Si se encuentra alguna coincidencia, aborta la operación y lanza `DuplicateResourceException` con `HTTP 409 Conflict` y `MSG-SIT-ERR-151`.
4. **Persistencia Transaccional Atómica (`@Transactional`):**
   - Extrae el username o claim `sub` del `SecurityContextHolder` para asignarlo a `created_by`.
   - Ejecuta inserción por lotes:
     `INSERT INTO cell_inventory.tbl_controladores (nombre, estado, created_by, created_at, updated_at) VALUES (?, 'ACTIVO', ?, NOW(), NOW())`
5. **Publicación en Apache Kafka MSK:**
   - Construye el evento `ControladoresCreadosBatchEvent` y lo envía al tópico `telecom.sites.cellinventory.controladores.v1`.
6. **Respuesta al Cliente:** Retorna `HTTP 201 Created` con el detalle del lote registrado.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `POST /api/v1/controladores/batch` (Alta de Controladores por Lote)

| Parámetro / Campo | Tipo | Ubicación | ¿Obligatorio? | Validaciones y Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `controladores` | List | Body | **Sí** | `@NotEmpty`, `@Size(min = 1, max = 50)`, `@Valid` | Colección de controladores a dar de alta (máx. 50 filas). |
| `controladores[i].nombre` | String | Body | **Sí** | `@NotBlank`, `@Size(max = 50)`, `@Pattern` | Denominación del nodo (ej: `Controlador prueba 1`, `BSC_01-HLV`). |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.

---

## 6. Matriz de Parámetros de Salida (Response)

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`201 Created`** | Lote persistido exitosamente en base de datos | JSON `ControladoresBatchResponseDto` con registros creados, total insertado y usuario auditor. |
| **`400 Bad Request`** | Lote vacío, exceso de 50 filas o formato inválido | JSON `ErrorResponseDto` con detalle de campos y mensajes MSG-SIT-ERR-149 / 153. |
| **`403 Forbidden`** | Usuario sin scope `sites:controllers:create` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-145`. |
| **`409 Conflict`** | Nombre de controlador colisiona con BD | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-151`. |
| **`500 Internal Server Error`** | Error durante el commit transaccional | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-152`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Solicitud en Lote (`CrearControladoresBatchRequestDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.request;

import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class CrearControladoresBatchRequestDto {

    @NotEmpty(message = "Debe enviar al menos un controlador.")
    @Size(min = 1, max = 50, message = "El lote no puede superar el límite de 50 controladores por transacción.")
    @Valid
    private List<ItemControladorDto> controladores;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class ItemControladorDto {
        @NotBlank(message = "El nombre del controlador es obligatorio.")
        @Size(max = 50, message = "El nombre del controlador no cumple con el formato o longitud permitida (máx. 50 caracteres).")
        @Pattern(regexp = "^[a-zA-Z0-9_\\-\\s]{1,50}$", message = "El nombre del controlador contiene caracteres no autorizados.")
        private String nombre;
    }
}
```

### 7.2 DTO de Respuesta de Lote (`ControladoresBatchResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.OffsetDateTime;
import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ControladoresBatchResponseDto {
    private int cantidadRegistrada;
    private String usuarioCreador;
    private OffsetDateTime timestamp;
    private List<ControladorCreadoDto> controladores;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class ControladorCreadoDto {
        private Long idControlador;
        private String nombre;
        private String estado;
    }
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Publicación del Evento `ControladoresCreadosBatchEvent`
* **Tópico:** `telecom.sites.cellinventory.controladores.v1`
* **Clave de Mensaje (Key):** `usuarioCreador` (ej: `"gestor.despliegue@telefonica.com"`).

```json
{
  "eventId": "c8f2a1d4-9b3e-4f7a-8c2d-3e1a5f7b9c2e",
  "eventType": "CONTROLADORES_CREADOS_BATCH",
  "timestamp": "2026-11-03T17:15:00Z",
  "source": "ms-cell-inventory",
  "payload": {
    "cantidad": 2,
    "usuarioCreador": "gestor.despliegue@telefonica.com",
    "controladores": [
      { "idControlador": 182, "nombre": "Controlador prueba 1", "estado": "ACTIVO" },
      { "idControlador": 183, "nombre": "controlador prueba 2", "estado": "ACTIVO" }
    ]
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (PostgreSQL 16 Aurora Serverless v2)

```sql
-- Tabla maestra de controladores de red celular
CREATE TABLE IF NOT EXISTS cell_inventory.tbl_controladores (
    id_controlador BIGSERIAL PRIMARY KEY,
    nombre         VARCHAR(50) NOT NULL,
    estado         VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    created_by     VARCHAR(100) NOT NULL,
    created_at     TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at     TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT uq_controlador_nombre UNIQUE (nombre),
    CONSTRAINT chk_controlador_estado CHECK (estado IN ('ACTIVO', 'INACTIVO'))
);

CREATE INDEX IF NOT EXISTS idx_controladores_nombre_lower ON cell_inventory.tbl_controladores (LOWER(nombre));
CREATE INDEX IF NOT EXISTS idx_controladores_estado ON cell_inventory.tbl_controladores (estado);
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_CONTROLADORES ||--o{ TBL_CELDAS : "gobierna (1:N)"

    TBL_CONTROLADORES {
        bigserial id_controlador PK
        varchar nombre "UK (BSC05HLV, BSC_01-HLV)"
        varchar estado "ACTIVO"
        varchar created_by "Usuario auditor JWT"
        timestamp created_at
        timestamp updated_at
    }

    TBL_CELDAS {
        bigserial id_celda PK
        varchar codigo_celda UK
        bigint id_controlador FK
        varchar estado_operativo "ACTIVO"
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    participant USR as Usuario / Navegador
    participant UI as Frontend Angular 17+
    participant AGW as API Gateway
    participant MS as ms-cell-inventory (Spring Boot)
    participant DB as Aurora PostgreSQL 16
    participant KF as Apache Kafka MSK

    USR->>UI: Clic en botón "CREAR CONTROLADOR"
    UI->>UI: Abre modal con 1 fila editable vacía
    USR->>UI: Digita "Controlador prueba 1" y pulsa "AGREGAR"
    UI->>UI: Inserta segunda fila editable
    USR->>UI: Digita "controlador prueba 2" y pulsa "GUARDAR"
    
    UI->>UI: Valida campos obligatorios y unicidad intra-modal
    Note over UI: Si colisionan en cliente: emite MSG-SIT-ERR-150 y detiene submit

    UI->>AGW: POST /api/v1/controladores/batch (Bearer JWT)
    AGW->>MS: Valida scope 'sites:controllers:create'
    
    MS->>DB: SELECT nombre FROM tbl_controladores WHERE LOWER(nombre) IN ('controlador prueba 1', 'controlador prueba 2')
    alt Nombre duplicado en base de datos
        DB-->>MS: 1 registro encontrado
        MS-->>UI: 409 Conflict (MSG-SIT-ERR-151)
        UI-->>USR: Despliega alerta de colisión manteniendo datos en modal
    else Nombres válidos y disponibles
        DB-->>MS: 0 registros
        MS->>DB: BEGIN TRANSACTION
        MS->>DB: INSERT INTO tbl_controladores (nombre, estado, created_by, created_at, updated_at) VALUES (batch 2 filas)
        MS->>DB: COMMIT
        MS->>KF: Publica ControladoresCreadosBatchEvent (tópico telecom.sites.cellinventory.controladores.v1)
        MS-->>UI: 201 Created (ControladoresBatchResponseDto)
        UI->>UI: Despliega Toast MSG-SIT-SUC-016 ("Controlador(es) guardado exitosamente")
        UI->>UI: Cierra modal automáticamente y limpia estado
        UI->>AGW: GET /api/v1/controladores?page=0&size=10
        AGW->>MS: Consulta actualizada
        MS->>DB: SELECT * ORDER BY created_at DESC LIMIT 10
        DB-->>MS: Lista con nuevos controladores al inicio (Total 183)
        MS-->>UI: 200 OK (Page)
        UI-->>USR: Grilla principal refrescada reflejando los nuevos controladores
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contrato OpenAPI 3.0 documentado para `POST /api/v1/controladores/batch`.
* [x] Reglas de lote de 1 a 50 filas (`RN-SIT-213`) y unicidad intra-modal (`RN-SIT-214`) formalizadas.
* [x] Formato con soporte de guiones (`RN-SIT-216`) y persistencia de `created_by` (`RN-SIT-217`) acordados.
* [x] Cierre directo del modal sin confirmación validado por el analista funcional.

### 11.2 Definition of Done (DoD)
* [x] Cobertura de pruebas unitarias de servicio y validadores de lote $\ge 85\%$.
* [x] Prueba de rollback transaccional ante error en cualquiera de los controladores del lote.
* [x] Formato de traza CoE validado en logs corporativos.
* [x] Prueba de denegación `HTTP 403` si el token carece del scope `sites:controllers:create`.
* [x] Prueba de integración con tópicos Kafka MSK emitiendo `ControladoresCreadosBatchEvent`.

