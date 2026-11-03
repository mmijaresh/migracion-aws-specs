---
id: HU-SIT-038
title: "Especificación Técnica: Creación Individual de Modelos de Antenas con Frecuencias Técnicas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-038 -- Especificación Técnica: Creación Individual de Modelos de Antenas con Frecuencias Técnicas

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

La presente especificación técnica establece el diseño de arquitectura y contratos para la creación individual y atómica de modelos de antenas y sus frecuencias técnicas asociadas en el catálogo maestro de Cell Inventory mediante el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API REST de Alta Atómica (`POST /api/v1/antenas/modelos`):**
   - Recibir y validar la estructura compuesta (cabecera general + lista de sub-bandas de frecuencia) con Jakarta Validation.
   - Evaluar la unicidad de denominación (`nombre`) contra la base de datos de forma insensible a mayúsculas/minúsculas y aplicando `trim()` (`RN-SIT-195`).
2. **Validación de Reglas Físicas de Radiofrecuencia (`RN-SIT-193`, `RN-SIT-194`):**
   - Verificar que `frecuenciaSuperior > frecuenciaInferior` en cada fila.
   - Verificar que `gananciaMaximaDbi >= gananciaMinimaDbi`, admitiendo el valor `0` para ganancias mínimas no especificadas.
   - Validar que los anchos de haz vertical y horizontal se ubiquen en el rango $(0, 360]$.
3. **Persistencia Transaccional Atómica (`RN-SIT-196`):**
   - Ejecutar la inserción de la cabecera en `tbl_modelo_antenas` y la inserción por lotes en `tbl_modelo_antena_frecuencias` bajo una única anotación `@Transactional(rollbackFor = Exception.class)`.
4. **Publicación de Eventos en Amazon MSK (`RN-SIT-196`):**
   - Publicar el evento `ModeloAntenaCreadoEvent` en el tópico `telecom.sites.cellinventory.antenas.v1` para notificar a sistemas satélite y motores de cálculo RF.
5. **Seguridad y Control de Acceso RBAC (`RN-SIT-190`, `RN-SIT-005`):**
   - Validar que el token JWT del solicitante incluya el claim de permiso oficial `Crear Modelo Antenas` (scope `sites:antenna-models:create`), retornando `HTTP 403 Forbidden` (`MSG-SIT-ERR-139`) ante solicitudes no autorizadas.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Transacción de escritura primaria con Read-Committed isolation. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.antenas.v1`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM task execution roles. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`ANT-CREATE-RBAC-403`** | Token sin scope `sites:antenna-models:create` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security emite mensaje MSG-SIT-ERR-139. |
| **`ANT-DUPLICATE-409`** | Nombre de modelo preexistente (case-insensitive) | Retorno HTTP 409 Conflict | Controller Advice emite MSG-SIT-ERR-137 conservando datos en modal. |
| **`ANT-VALIDATION-400`** | Parámetros RF inconsistentes (frecuencia superior <= inferior) | Retorno HTTP 400 Bad Request | Validación en servicio con mensajes MSG-SIT-ERR-135 y MSG-SIT-ERR-136. |
| **`ANT-EMPTY-FREQ-400`** | Arreglo de frecuencias vacío (`length == 0`) | Retorno HTTP 400 Bad Request | Constraint `@NotEmpty` en DTO con MSG-SIT-ERR-134. |
| **`ANT-TX-FAIL-500`** | Falla de conexión a base de datos durante el commit | Rollback total y retorno HTTP 500 | Transacción atómica rollback y notificación MSG-SIT-ERR-138. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción siguen estrictamente el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-139: No cuenta con los permisos necesarios para crear modelos de antenas.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-137: Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-135: La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-138: Error al registrar el modelo de antena. Verifique los datos o intente nuevamente.`

### 4.2 Pipeline de Guardado Transaccional y Eventos
1. **Inspección de Seguridad:** El filtro `JwtAuthenticationFilter` valida el token y la autoridad `sites:antenna-models:create`. Si no la posee, retorna `HTTP 403 Forbidden`.
2. **Validación de Entrada (Jakarta Validation):** El controlador ejecuta validaciones declarativas `@Valid`. Si falla, retorna `HTTP 400 Bad Request`.
3. **Verificación de Unicidad On-Submit:**
   - Invoca `modeloAntenaRepository.existsByNombreIgnoreCase(dto.getNombre().trim())`.
   - Si existe coincidencia, arroja `DuplicateResourceException` que el `GlobalExceptionHandler` traduce a `HTTP 409 Conflict` con `MSG-SIT-ERR-137`.
4. **Validación de Consistencia RF:**
   - Itera sobre las frecuencias verificando `frecuenciaSuperior > frecuenciaInferior` y `gananciaMaxima >= gananciaMinima`.
5. **Persistencia Transaccional Atómica (`@Transactional`):**
   - Inserta la entidad en `tbl_modelo_antenas`, obteniendo el `id_modelo_antena` generado.
   - Mapea las frecuencias vinculando el foreign key y ejecuta `frecuenciaRepository.saveAll(frecuenciasEntities)`.
6. **Publicación Asíncrona en Kafka:**
   - Construye el payload `ModeloAntenaCreadoEvent` y lo publica en el tópico `telecom.sites.cellinventory.antenas.v1`.
7. **Respuesta al Cliente:** Retorna `HTTP 201 Created` con el DTO persistido. El cliente Angular despliega `MSG-SIT-SUC-014` y actualiza la tabla.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `POST /api/v1/antenas/modelos` (Creación de Modelo de Antena con Frecuencias)

| Parámetro / Campo | Tipo | Ubicación | ¿Obligatorio? | Validaciones y Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `nombre` | String | Body | **Sí** | `@NotBlank`, `@Size(max = 100)` | Denominación del modelo (ej: `Antena xyz`). |
| `idProveedor` | Integer | Body | **Sí** | `@NotNull`, `@Positive` | ID del fabricante (`tbl_proveedor_antenas`). |
| `idTipo` | Integer | Body | **Sí** | `@NotNull`, `@Positive` | ID de la tipología técnica (`tbl_tipo_antenas`). |
| `frecuencias` | List | Body | **Sí** | `@NotEmpty`, `@Valid`, `@Size(min = 1)` | Arreglo de sub-bandas de frecuencia del modelo. |
| `frecuencias[i].frecuenciaInferior` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")` | Cota mínima en MHz (ej: `12.00`). |
| `frecuencias[i].frecuenciaSuperior` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")` | Cota máxima en MHz (ej: `15.00`). |
| `frecuencias[i].anchoHazVertical` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")`, `@DecimalMax("360.00")` | Apertura vertical en grados (°). |
| `frecuencias[i].anchoHazHorizontal` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.01")`, `@DecimalMax("360.00")` | Apertura horizontal en grados (°). |
| `frecuencias[i].gananciaMinimaDbi` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.00")` | Ganancia mínima dBi (admite 0). |
| `frecuencias[i].gananciaMaximaDbi` | BigDecimal | Body | **Sí** | `@NotNull`, `@DecimalMin("0.00")` | Ganancia máxima dBi. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>`, `Content-Type: application/json`.

---

## 6. Matriz de Parámetros de Salida (Response)

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`201 Created`** | Modelo y frecuencias registrados con éxito | JSON `ModeloAntenaResponseDto` con IDs asignados y fecha de creación. |
| **`400 Bad Request`** | Error de formato, campos vacíos o inconsistencia RF | JSON `ErrorResponseDto` con detalle de campos y mensajes MSG-SIT-ERR-130..136. |
| **`403 Forbidden`** | Usuario sin scope `sites:antenna-models:create` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-139`. |
| **`409 Conflict`** | Nombre de modelo preexistente en catálogo | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-137`. |
| **`500 Internal Server Error`** | Error en commit transaccional o fallo de base de datos | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-138`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Solicitud de Creación (`CrearModeloAntenaRequestDto.java`)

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
public class CrearModeloAntenaRequestDto {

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
    private List<FrecuenciaRequestDto> frecuencias;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class FrecuenciaRequestDto {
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

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Publicación del Evento `ModeloAntenaCreadoEvent`
* **Tópico:** `telecom.sites.cellinventory.antenas.v1`
* **Clave de Mensaje (Key):** `idModeloAntena` (ej: `"1035"`).

```json
{
  "eventId": "f7d3a2b1-5c8e-4a9f-8b2d-1e0c3f5a7e9b",
  "eventType": "MODELO_ANTENA_CREADO",
  "timestamp": "2026-10-15T10:30:00Z",
  "source": "ms-cell-inventory",
  "payload": {
    "idModeloAntena": 1035,
    "nombre": "Antena xyz",
    "idProveedor": 1,
    "proveedorNombre": "HUAWEI",
    "idTipo": 1,
    "tipoNombre": "SECTORIAL X/Y/Z",
    "cantidadFrecuencias": 2,
    "usuarioCreador": "usuario.operativo@telefonica.com"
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

    CONSTRAINT chk_frecuencia_coherente CHECK (frecuencia_superior > frecuencia_inferior),
    CONSTRAINT chk_ganancia_coherente CHECK (ganancia_maxima_dbi >= COALESCE(ganancia_minima_dbi, 0))
);

CREATE INDEX IF NOT EXISTS idx_modelo_antenas_nombre_lower ON cell_inventory.tbl_modelo_antenas (LOWER(nombre));
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_MODELO_ANTENAS ||--|{ TBL_MODELO_ANTENA_FRECUENCIAS : "posee (1:N obligatorio)"

    TBL_MODELO_ANTENAS {
        bigserial id_modelo_antena PK
        varchar nombre "UK (AAU5356, etc.)"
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

    USR->>UI: Clic en botón "CREAR MODELO ANTENA"
    UI->>UI: Abre modal con primera fila vacía de frecuencias
    USR->>UI: Diligencia Nombre, Proveedor, Tipo y 2 filas de Frecuencias
    USR->>UI: Clic en botón "GUARDAR"
    
    UI->>UI: Validación preventiva en cliente (obligatoriedad, cotas y ganancias)
    Note over UI: Si falla: resalta bordes en rojo (MSG-SIT-ERR-130..136) y detiene submit
    
    UI->>AGW: POST /api/v1/antenas/modelos (Bearer JWT)
    AGW->>MS: Valida scope 'sites:antenna-models:create'
    
    MS->>DB: SELECT COUNT(*) FROM tbl_modelo_antenas WHERE LOWER(nombre) = LOWER('Antena xyz')
    alt Nombre duplicado
        DB-->>MS: 1 registro encontrado
        MS-->>UI: 409 Conflict (MSG-SIT-ERR-137)
        UI-->>USR: Despliega error de duplicidad manteniendo datos en modal
    else Nombre disponible
        DB-->>MS: 0 registros
        MS->>DB: BEGIN TRANSACTION
        MS->>DB: INSERT INTO tbl_modelo_antenas (...) RETURNING id_modelo_antena
        MS->>DB: INSERT INTO tbl_modelo_antena_frecuencias (batch 2 filas)
        MS->>DB: COMMIT
        MS->>KF: Publica ModeloAntenaCreadoEvent (tópico telecom.sites.cellinventory.antenas.v1)
        MS-->>UI: 201 Created (ModeloAntenaResponseDto)
        UI->>UI: Despliega Toast MSG-SIT-SUC-014 ("Modelo de antena guardado con éxito")
        UI->>UI: Cierra modal automáticamente
        UI->>AGW: GET /api/v1/antenas/modelos?page=0&size=10
        AGW->>MS: Consulta actualizada
        MS->>DB: SELECT ... ORDER BY created_at DESC
        DB-->>MS: Lista con el nuevo modelo en primera posición
        MS-->>UI: 200 OK (Page)
        UI-->>USR: Grilla principal refrescada con "Antena xyz" al inicio
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contrato OpenAPI 3.0 documentado para `POST /api/v1/antenas/modelos`.
* [x] Reglas de consistencia física (`RN-SIT-193`, `RN-SIT-194`) y cardinalidad (`RN-SIT-192`) formalizadas.
* [x] Validación de unicidad on-submit acordada por analista funcional (`RN-SIT-195`).
* [x] Soporte de valor 0 para ganancias mínimas dBi validado funcionalmente.

### 11.2 Definition of Done (DoD)
* [x] Cobertura de pruebas unitarias de servicio y validadores $\ge 85\%$.
* [x] Prueba de rollback transaccional ante error en frecuencias hijas.
* [x] Manejador de excepciones estandarizado con formato CoE `{Servicio}: code--> {code}:message->{message}`.
* [x] Prueba de denegación `HTTP 403` si el token carece del scope `sites:antenna-models:create`.

