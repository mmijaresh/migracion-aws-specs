---
id: HU-SIT-039
title: "Especificación Técnica: Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-039 -- Especificación Técnica: Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas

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

La presente especificación técnica define la arquitectura de software, contratos de API REST, persistencia transaccional diferencial y propagación de eventos asíncronos para la modificación de modelos de antenas y la gestión de su matriz de frecuencias técnicas en el catálogo maestro de Cell Inventory mediante el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API REST de Actualización Compuesta (`PUT /api/v1/antenas/modelos/{idModeloAntena}`):**
   - Recibir la cabecera modificada y la colección completa de sub-bandas de frecuencia (existentes, nuevas y suprimidas).
   - Validar autorización RBAC mediante la autoridad `sites:antenna-models:edit` (`RN-SIT-197`).
   - Evaluar la unicidad de denominación (`nombre`) contra la base de datos excluyendo el ID del registro propio (`RN-SIT-203`).
2. **Validación de Integridad Referencial con Celdas Activas (`RN-SIT-204`):**
   - Ofrecer endpoint liviano `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias/{idFrecuencia}/validacion-uso` para validación en caliente al accionar el botón de eliminación en cliente.
   - Bloquear el borrado en base de datos si la frecuencia se encuentra asignada a celdas operativas activas (`tbl_celdas`), emitiendo `MSG-SIT-ERR-142` (`HTTP 409 Conflict`).
3. **Persistencia Transaccional Diferencial Atómica (`RN-SIT-205`):**
   - Ejecutar la actualización de cabecera en `tbl_modelo_antenas` y la reconciliación de frecuencias en `tbl_modelo_antena_frecuencias` (actualización de existentes, inserción de nuevas y borrado de eliminadas) bajo una única transacción `@Transactional(rollbackFor = Exception.class)`.
4. **Publicación Asíncrona en Apache Kafka MSK:**
   - Publicar el evento `ModeloAntenaModificadoEvent` en el tópico `telecom.sites.cellinventory.antenas.v1` con el delta de modificaciones para sincronizar sistemas satélite y disparar el recalculo de PIRE/haz en celdas activas.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Transacción de lectura/escritura primaria con aislamiento Read-Committed. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.antenas.v1`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM task execution roles. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`ANT-EDIT-RBAC-403`** | Token sin scope `sites:antenna-models:edit` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security emite MSG-SIT-ERR-140. |
| **`ANT-NOT-FOUND-404`** | ID de modelo inexistente en base de datos | Retorno HTTP 404 Not Found | GlobalExceptionHandler emite MSG-SIT-ERR-141. |
| **`ANT-DUPLICATE-409`** | Nombre de modelo preexistente en otro ID | Retorno HTTP 409 Conflict | Controller Advice emite MSG-SIT-ERR-137 manteniendo datos en drawer. |
| **`ANT-FREQ-CELL-409`** | Frecuencia a eliminar vinculada a celdas activas | Retorno HTTP 409 Conflict | Bloqueo transaccional emitiendo MSG-SIT-ERR-142. |
| **`ANT-VALIDATION-400`** | Parámetros RF inconsistentes (frecuencia superior <= inferior) | Retorno HTTP 400 Bad Request | Validación en servicio con mensajes MSG-SIT-ERR-135 y MSG-SIT-ERR-136. |
| **`ANT-EMPTY-FREQ-400`** | Arreglo de frecuencias vacío (`length == 0`) | Retorno HTTP 400 Bad Request | Constraint `@NotEmpty` en DTO con MSG-SIT-ERR-134. |
| **`ANT-TX-FAIL-500`** | Falla de conexión a base de datos durante el commit | Rollback total y retorno HTTP 500 | Transacción atómica rollback y notificación MSG-SIT-ERR-143. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen estrictamente el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-140: No cuenta con los permisos necesarios para editar modelos de antenas.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-141: No se encontró el modelo de antena especificado para edición o fue dado de baja.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-137: Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-142: No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-135: La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-143: Ocurrió un error al actualizar el modelo de antena. Intente nuevamente.`

### 4.2 Pipeline de Reconciliación Transaccional
1. **Inspección de Seguridad:** El filtro `JwtAuthenticationFilter` valida el token y la autoridad `sites:antenna-models:edit`. Si no la posee, retorna `HTTP 403 Forbidden`.
2. **Validación Declarativa:** El controlador ejecuta `@Valid` sobre el DTO. Si falla, retorna `HTTP 400 Bad Request`.
3. **Comprobación de Existencia:**
   - Verifica existencia del modelo mediante `modeloAntenaRepository.findById(idModeloAntena)`.
   - Si no existe, lanza `ResourceNotFoundException` (`HTTP 404 Not Found`, `MSG-SIT-ERR-141`).
4. **Verificación de Unicidad On-Submit (Excluyente):**
   - Ejecuta `existsByNombreIgnoreCaseAndIdNot(dto.getNombre().trim(), idModeloAntena)`.
   - Si colisiona con otro modelo, lanza `DuplicateResourceException` (`HTTP 409 Conflict`, `MSG-SIT-ERR-137`).
5. **Reconciliación Diferencial de Frecuencias:**
   - Carga las frecuencias vigentes del modelo desde `tbl_modelo_antena_frecuencias`.
   - Identifica frecuencias a **eliminar** (presentes en BD pero omitidas en el request payload).
   - Para cada frecuencia a eliminar, ejecuta verificación de integridad: `COUNT(*) FROM tbl_celdas WHERE id_frecuencia = :idFrecuencia AND estado_operativo = 'ACTIVO'`.
   - Si el conteo es mayor a cero, aborta la transacción y lanza `DataIntegrityViolationException` (`HTTP 409 Conflict`, `MSG-SIT-ERR-142`).
   - Aplica `UPDATE` a frecuencias existentes con valores modificados.
   - Aplica `INSERT` a nuevas frecuencias agregadas (`idFrecuencia == null`).
6. **Commit y Notificación Asíncrona:**
   - Al completar la transacción `@Transactional`, publica `ModeloAntenaModificadoEvent` en Kafka MSK.
   - Retorna `HTTP 200 OK` con `ModeloAntenaDetalleResponseDto`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `PUT /api/v1/antenas/modelos/{idModeloAntena}` (Actualización Compuesta del Modelo)

| Parámetro / Campo | Tipo | Ubicación | ¿Obligatorio? | Validaciones y Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `idModeloAntena` | Long | Path | **Sí** | `@NotNull`, `@Positive` | Identificador único del modelo de antena en edición. |
| `nombre` | String | Body | **Sí** | `@NotBlank`, `@Size(max = 100)` | Denominación comercial/técnica actualizada (ej: `Antena xyz abc`). |
| `idProveedor` | Integer | Body | **Sí** | `@NotNull`, `@Positive` | ID del fabricante homologado (`tbl_proveedor_antenas`). |
| `idTipo` | Integer | Body | **Sí** | `@NotNull`, `@Positive` | ID de la tipología técnica (`tbl_tipo_antenas`). |
| `frecuencias` | List | Body | **Sí** | `@NotEmpty`, `@Valid`, `@Size(min = 1)` | Arreglo de frecuencias técnicas a reconciliar. |
| `frecuencias[i].idFrecuencia` | Long | Body | No | `@Positive` | ID existente si es modificación; `null` si es una nueva fila agregada. |
| `frecuencias[i].frecuenciaInferior` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")` | Cota mínima en MHz (ej: `10.00`). |
| `frecuencias[i].frecuenciaSuperior` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")` | Cota máxima en MHz (ej: `11.00`). |
| `frecuencias[i].anchoHazVertical` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")`, `@DecimalMax("360.00")` | Apertura vertical en grados (°). |
| `frecuencias[i].anchoHazHorizontal` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")`, `@DecimalMax("360.00")` | Apertura horizontal en grados (°). |
| `frecuencias[i].gananciaMinimaDbi` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.00")` | Ganancia directiva mínima dBi (admite 0). |
| `frecuencias[i].gananciaMaximaDbi` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.00")` | Ganancia directiva máxima dBi. |

### 5.2 `GET /api/v1/antenas/modelos/{idModeloAntena}/frecuencias/{idFrecuencia}/validacion-uso`

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Descripción |
| :--- | :--- | :--- | :---: | :--- |
| `idModeloAntena` | Long | Path | **Sí** | Identificador del modelo de antena. |
| `idFrecuencia` | Long | Path | **Sí** | Identificador de la frecuencia que se desea eliminar. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.

---

## 6. Matriz de Parámetros de Salida (Response)

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Modelo y frecuencias actualizados con éxito | JSON `ModeloAntenaDetalleResponseDto` con datos de cabecera y lista de frecuencias reconciliadas. |
| **`400 Bad Request`** | Error de formato, campos vacíos o inconsistencia RF | JSON `ErrorResponseDto` con detalle de campos y mensajes MSG-SIT-ERR-130..136. |
| **`403 Forbidden`** | Usuario sin scope `sites:antenna-models:edit` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-140`. |
| **`404 Not Found`** | ID de modelo inexistente o eliminado | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-141`. |
| **`409 Conflict`** | Colisión de nombre con otro modelo o frecuencia en uso | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-137` o `MSG-SIT-ERR-142`. |
| **`500 Internal Server Error`** | Error en commit transaccional o fallo de base de datos | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-143`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Solicitud de Actualización (`ActualizarModeloAntenaRequestDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.request;

import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.math.BigDecimal;
import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ActualizarModeloAntenaRequestDto {

    @NotBlank(message = "El nombre es requerido")
    @Size(max = 100, message = "El nombre no puede exceder 100 caracteres")
    private String nombre;

    @NotNull(message = "El proveedor es requerido")
    @Positive(message = "Identificador de proveedor inválido")
    private Integer idProveedor;

    @NotNull(message = "El tipo es requerido")
    @Positive(message = "Identificador de tipo inválido")
    private Integer idTipo;

    @NotEmpty(message = "Debe registrar al menos un rango de frecuencias para el modelo de antena.")
    @Valid
    private List<FrecuenciaItemDto> frecuencias;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class FrecuenciaItemDto {
        @Positive(message = "Identificador de frecuencia inválido")
        private Long idFrecuencia; // null para nuevas frecuencias añadidas

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.01", message = "La frecuencia inferior debe ser mayor a cero")
        private BigDecimal frecuenciaInferior;

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.01", message = "La frecuencia superior debe ser mayor a cero")
        private BigDecimal frecuenciaSuperior;

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.01", message = "El ancho de haz vertical debe ser mayor a cero")
        @DecimalMax(value = "360.00", message = "El ancho de haz vertical no puede exceder 360 grados")
        private BigDecimal anchoHazVertical;

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.01", message = "El ancho de haz horizontal debe ser mayor a cero")
        @DecimalMax(value = "360.00", message = "El ancho de haz horizontal no puede exceder 360 grados")
        private BigDecimal anchoHazHorizontal;

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.00", message = "La ganancia mínima dBi no puede ser negativa")
        private BigDecimal gananciaMinimaDbi;

        @NotNull(message = "Ingrese un valor numérico válido")
        @DecimalMin(value = "0.00", message = "La ganancia máxima dBi no puede ser negativa")
        private BigDecimal gananciaMaximaDbi;
    }
}
```

### 7.2 DTO de Respuesta de Detalle (`ModeloAntenaDetalleResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ModeloAntenaDetalleResponseDto {
    private Long idModeloAntena;
    private String nombre;
    private Integer idProveedor;
    private String proveedorNombre;
    private Integer idTipo;
    private String tipoNombre;
    private OffsetDateTime createdAt;
    private OffsetDateTime updatedAt;
    private List<FrecuenciaResponseDto> frecuencias;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class FrecuenciaResponseDto {
        private Long idFrecuencia;
        private BigDecimal frecuenciaInferior;
        private BigDecimal frecuenciaSuperior;
        private BigDecimal anchoHazVertical;
        private BigDecimal anchoHazHorizontal;
        private BigDecimal gananciaMinimaDbi;
        private BigDecimal gananciaMaximaDbi;
    }
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Publicación del Evento `ModeloAntenaModificadoEvent`
* **Tópico:** `telecom.sites.cellinventory.antenas.v1`
* **Clave de Mensaje (Key):** `idModeloAntena` (ej: `"105"`).

```json
{
  "eventId": "b3e9a1c2-7d4f-4e8a-9c1b-2f0d4e6a8f1a",
  "eventType": "MODELO_ANTENA_MODIFICADO",
  "timestamp": "2026-11-03T16:55:00Z",
  "source": "ms-cell-inventory",
  "payload": {
    "idModeloAntena": 105,
    "nombreAnterior": "Antena xyz",
    "nombreActualizado": "Antena xyz abc",
    "idProveedor": 2,
    "proveedorNombre": "ANDREW",
    "idTipo": 1,
    "tipoNombre": "SECTORIAL X/Y/Z",
    "frecuenciasTotal": 3,
    "frecuenciasAgregadas": 1,
    "frecuenciasModificadas": 2,
    "frecuenciasEliminadas": 0,
    "usuarioEditor": "ingeniero.rf@telefonica.com"
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (PostgreSQL 16 Aurora Serverless v2)

```sql
-- Tablas maestras gestionadas en cell_inventory
CREATE TABLE IF NOT EXISTS cell_inventory.tbl_modelo_antenas (
    id_modelo_antena    BIGSERIAL PRIMARY KEY,
    nombre              VARCHAR(100) NOT NULL,
    id_proveedor_antena INTEGER NOT NULL REFERENCES cell_inventory.tbl_proveedor_antenas(id_proveedor_antena),
    id_tipo_antena      INTEGER NOT NULL REFERENCES cell_inventory.tbl_tipo_antenas(id_tipo_antena),
    created_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT uq_modelo_antena_nombre UNIQUE (nombre)
);

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_modelo_antena_frecuencias (
    id_frecuencia         BIGSERIAL PRIMARY KEY,
    id_modelo_antena      BIGINT NOT NULL REFERENCES cell_inventory.tbl_modelo_antenas(id_modelo_antena) ON DELETE CASCADE,
    frecuencia_inferior   NUMERIC(7,2) NOT NULL,
    frecuencia_superior   NUMERIC(7,2) NOT NULL,
    ancho_haz_vertical    NUMERIC(5,2) NOT NULL,
    ancho_haz_horizontal  NUMERIC(7,2) NOT NULL,
    ganancia_minima_dbi   NUMERIC(5,2) NULL,
    ganancia_maxima_dbi   NUMERIC(5,2) NOT NULL,
    created_at            TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at            TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT chk_frecuencia_coherente CHECK (frecuencia_superior > frecuencia_inferior),
    CONSTRAINT chk_ganancia_coherente CHECK (ganancia_maxima_dbi >= COALESCE(ganancia_minima_dbi, 0))
);

-- Consulta para verificar asignación a celdas activas previo a borrado
-- SELECT COUNT(*) FROM cell_inventory.tbl_celdas WHERE id_frecuencia = :idFrecuencia AND estado_operativo = 'ACTIVO';
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_MODELO_ANTENAS ||--|{ TBL_MODELO_ANTENA_FRECUENCIAS : "posee (1:N obligatorio)"
    TBL_MODELO_ANTENA_FRECUENCIAS ||--o{ TBL_CELDAS : "asignada a (0:N)"

    TBL_MODELO_ANTENAS {
        bigserial id_modelo_antena PK
        varchar nombre "UK (Antena xyz abc, etc.)"
        integer id_proveedor_antena FK
        integer id_tipo_antena FK
        timestamp created_at
        timestamp updated_at
    }

    TBL_MODELO_ANTENA_FRECUENCIAS {
        bigserial id_frecuencia PK
        bigint id_modelo_antena FK
        numeric frecuencia_inferior "MHz > 0"
        numeric frecuencia_superior "MHz > inferior"
        numeric ancho_haz_vertical "Grados"
        numeric ancho_haz_horizontal "Grados"
        numeric ganancia_minima_dbi "dBi >= 0 (admit 0)"
        numeric ganancia_maxima_dbi "dBi >= minima"
        timestamp created_at
        timestamp updated_at
    }

    TBL_CELDAS {
        bigserial id_celda PK
        varchar codigo_celda UK
        bigint id_frecuencia FK
        varchar estado_operativo "ACTIVO/INACTIVO"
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

    USR->>UI: Clic en 'Editar modelo antena' en menú ⋮
    UI->>AGW: GET /api/v1/antenas/modelos/{id}
    AGW->>MS: Enruta consulta de detalle
    MS->>DB: SELECT * FROM tbl_modelo_antenas WHERE id = :id
    DB-->>MS: Retorna datos de cabecera y frecuencias
    MS-->>UI: 200 OK (ModeloAntenaDetalleResponseDto)
    UI->>UI: Abre drawer y precarga campos y frecuencias

    alt Usuario pulsa botón papelera en frecuencia
        USR->>UI: Clic en papelera de una fila de frecuencia
        UI->>AGW: GET /api/v1/antenas/modelos/{id}/frecuencias/{idFreq}/validacion-uso
        AGW->>MS: Valida celdas activas
        MS->>DB: SELECT COUNT(*) FROM tbl_celdas WHERE id_frecuencia = :idFreq AND estado = 'ACTIVO'
        alt Frecuencia con celdas activas
            DB-->>MS: Conteo > 0
            MS-->>UI: 409 Conflict (MSG-SIT-ERR-142)
            UI-->>USR: Bloquea eliminación y muestra alerta en pantalla
        else Frecuencia sin celdas
            DB-->>MS: Conteo == 0
            MS-->>UI: 200 OK (sin_uso)
            UI->>UI: Remueve la fila de pantalla
        end
    end

    USR->>UI: Modifica datos y pulsa "GUARDAR"
    UI->>UI: Validación preventiva (obligatoriedad, cotas y ganancias)
    Note over UI: Si falla: resalta bordes en rojo (MSG-SIT-ERR-130..136) y detiene submit

    UI->>AGW: PUT /api/v1/antenas/modelos/{id} (Bearer JWT)
    AGW->>MS: Valida scope 'sites:antenna-models:edit'
    
    MS->>DB: SELECT COUNT(*) FROM tbl_modelo_antenas WHERE LOWER(nombre) = LOWER(:nombre) AND id != :id
    alt Nombre colisiona con otro modelo
        DB-->>MS: 1 registro encontrado
        MS-->>UI: 409 Conflict (MSG-SIT-ERR-137)
        UI-->>USR: Despliega error de duplicidad manteniendo datos en drawer
    else Nombre disponible
        DB-->>MS: 0 registros
        MS->>DB: BEGIN TRANSACTION
        MS->>DB: UPDATE tbl_modelo_antenas SET nombre = ..., updated_at = NOW()
        MS->>DB: UPDATE / INSERT / DELETE tbl_modelo_antena_frecuencias (reconciliación)
        MS->>DB: COMMIT
        MS->>KF: Publica ModeloAntenaModificadoEvent (tópico telecom.sites.cellinventory.antenas.v1)
        MS-->>UI: 200 OK (ModeloAntenaDetalleResponseDto)
        UI->>UI: Despliega Toast MSG-SIT-SUC-015 ("El modelo de antena ha sido actualizado correctamente.")
        UI->>UI: Cierra drawer automáticamente
        UI->>AGW: GET /api/v1/antenas/modelos (refrescar grilla)
        AGW->>MS: Consulta actualizada
        MS->>DB: SELECT ...
        DB-->>MS: Lista de modelos actualizada
        MS-->>UI: 200 OK (Page)
        UI-->>USR: Grilla principal refrescada con la información modificada
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contrato OpenAPI 3.0 documentado para `PUT /api/v1/antenas/modelos/{idModeloAntena}` y `GET /.../validacion-uso`.
* [x] Reglas de consistencia física (`RN-SIT-201`, `RN-SIT-202`) y cardinalidad mínima (`RN-SIT-200`) formalizadas.
* [x] Validación de unicidad on-submit con exclusión de ID propio (`RN-SIT-203`) acordada por analista funcional.
* [x] Verificación en caliente sobre celdas operativas activas (`RN-SIT-204`) validada funcionalmente.

### 11.2 Definition of Done (DoD)
* [x] Cobertura de pruebas unitarias de servicio y validadores $\ge 85\%$.
* [x] Prueba de rollback transaccional ante error en reconciliación de frecuencias.
* [x] Formato de traza de excepciones CoE `{Servicio}: code--> {code}:message->{message}` validado.
* [x] Prueba de denegación `HTTP 403` si el token carece del scope `sites:antenna-models:edit`.
* [x] Prueba de integración con tópicos Kafka MSK emitiendo `ModeloAntenaModificadoEvent`.

