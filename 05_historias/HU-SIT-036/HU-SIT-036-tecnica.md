---
id: HU-SIT-036
title: "Especificación Técnica: Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en Repositorio Reportes"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-036 -- Especificación Técnica: Respaldo Automático Mensual de Reportes Celulares en Almacenamiento Cloud y Consulta Histórica en "Repositorio Reportes"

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

La presente especificación técnica establece el diseño de arquitectura y contratos para la orquestación desatendida del corte mensual consolidado nacional (snapshot) del inventario celular, su persistencia inmutable en Amazon S3 y la consulta/descarga segura mediante URLs prefirmadas (`S3 Presigned URLs`) a través del microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **Orquestación Batch Desatendida de Fin de Mes (`RN-SIT-179`):**
   - Ejecutar de forma automática mediante disparador programado (cron `59 59 23 L * ?` en zona horaria `America/Lima`) la extracción completa nacional de celdas (41 columnas) y geo (58 columnas) sin filtros (`RN-SIT-174`).
   - Calcular dinámicamente el último día de cada mes incluyendo años bisiestos.
2. **Cómputo Criptográfico e Integridad en Vuelo:**
   - Calcular el hash SHA-256 (`checksum_hash`) mediante flujo de streaming (`DigestOutputStream`) sin almacenar buffers completos en memoria RAM.
3. **Almacenamiento Seguro e Inmutable en Amazon S3 (`RN-SIT-180`):**
   - Cargar los snapshots en la ruta jerárquica `s3://[bucket]/snapshots/cell-inventory/YYYY/MM/` con nombres determinísticos `report-cells-DD-MM-YYYY.csv` y `report-cells-geo-DD-MM-YYYY.csv`.
   - Aplicar políticas WORM mediante *Amazon S3 Object Lock* en modo `Compliance` y cifrado del lado del servidor SSE-KMS (`aws:kms`).
4. **Registro y Control de Metadatos de Snapshot:**
   - Registrar en la tabla `tbl_control_snapshots_reportes` el periodo, tipo de reporte, ruta de almacenamiento, total de registros procesados, peso en bytes, hash SHA-256 y estado operativo (`COMPLETADO` / `FALLIDO`).
5. **API de Consulta y Filtrado Cronológico de Respaldos:**
   - Exponer `GET /api/v1/reportes/repositorio` con soporte de filtrado opcional por rango de fechas (`fechaInicio`, `fechaFin`) y paginación para alimentar la grilla de Angular 17+.
6. **Generación Desacoplada de Enlaces de Descarga (`RN-SIT-181`):**
   - Exponer `GET /api/v1/reportes/repositorio/{idSnapshot}/descargar` para emitir una URL prefirmada (`Presigned URL`) con una vigencia exacta de 15 minutos (900 segundos).
   - Transferencia directa de bytes desde Amazon S3 hacia el cliente, asegurando cero saturación de memoria RAM (`heap`) en el servidor de aplicaciones.
7. **Gobernanza RBAC y Seguridad API (`RN-SIT-184`):**
   - Validar en el filtro de seguridad que el token JWT incluya el scope `sites:reports:repository:read` (claim de permiso `Visualizar Repositorio Reportes`), respondiendo `HTTP 403 Forbidden` (`MSG-SIT-ERR-126`) ante usuarios no autorizados.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Scheduler Batch** | AWS EventBridge Scheduler / Spring Scheduled | Regla cron `cron(59 23 L * ? *)` en zona horaria `America/Lima` que dispara evento a ECS Task / API Batch. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos (Transaccional / Lectura)** | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db` | Amazon Aurora PostgreSQL 16 Serverless v2. Sesión `@Transactional(readOnly = true)` para el proceso de extracción batch. |
| **Repositorio de Objetos** | `s3://telecom-sites-inventory-snapshots-prod/` | Amazon S3 con Object Lock (WORM Compliance 3 años), SSE-KMS (`alias/aws/s3`), Lifecycle (Standard-IA a 365 días, Glacier a 1095 días). |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.snapshots.v1`. |
| **Gestor de Secretos e IAM** | AWS Secrets Manager / AWS IAM Task Roles | Rol de ejecución con políticas restringidas `s3:PutObject`, `s3:GetObject`, `s3:PutObjectLegalHold` y `kms:GenerateDataKey`. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`SNAP-RBAC-403`** | Token sin scope `sites:reports:repository:read` | Bloqueo inmediato HTTP 403 Forbidden | Interceptor Spring Security retorna `MSG-SIT-ERR-126`. |
| **`SNAP-DATE-400`** | `fechaInicio` mayor que `fechaFin` en request de filtro | Retorno HTTP 400 Bad Request | Validación en DTO / Controller con mensaje `MSG-SIT-ERR-127`. |
| **`SNAP-NOTFOUND-404`** | `idSnapshot` inexistente en base de datos | Retorno HTTP 404 Not Found | Notificación con mensaje `MSG-SIT-ERR-125`. |
| **`SNAP-STATUS-409`** | Snapshot en estado `FALLIDO` o `EN_PROCESO` | Retorno HTTP 409 Conflict | Bloqueo de emisión de URL prefirmada y despliegue de `MSG-SIT-ERR-125`. |
| **`SNAP-S3-EXP-403`** | Acceso a Presigned URL expirada (>15 minutos / 900 s) | Amazon S3 retorna HTTP 403 RequestExpired | Frontend captura y despliega notificación `MSG-SIT-ERR-124`. |
| **`SNAP-BATCH-RETRY`** | Falla de conexión a base de datos o timeout S3 durante el batch | Reintento automático de la tarea | Política Spring Retry con backoff exponencial: 3 reintentos (5, 15, 30 min) (`RN-SIT-183`). |
| **`SNAP-BATCH-FAIL-500`** | Agotamiento de los 3 reintentos batch | Marca estado `FALLIDO` y persiste log | Emisión de alerta prioritaria a CloudWatch / SNS y evento Kafka `SnapshotFallidoEvent`. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas (Estándar CoE)
Las trazas de excepción técnica siguen estrictamente el lineamiento corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-126: No cuenta con los permisos necesarios para acceder al repositorio de reportes históricos.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-127: El rango de fechas seleccionado es inválido. La fecha inicial no puede ser posterior a la fecha final.`
* `ms-cell-inventory: code--> 409:message->MSG-SIT-ERR-125: El reporte solicitado se encuentra en proceso de sincronización o no está disponible.`
* `ms-cell-inventory: code--> 410:message->MSG-SIT-ERR-124: El enlace de descarga ha expirado. Por favor, recargue la página e intente nuevamente.`

### 4.2 Pipeline Batch de Extracción y Respaldo Inmutable (Fin de Mes)
1. **Detonación Programada:** AWS EventBridge Scheduler dispara el evento a las 23:59:59 del último día del mes. El controlador interno `SnapshotBatchScheduler` valida la fecha y activa el job `snapshotMonthlyJob`.
2. **Generación de Registros de Control:** Inserta dos registros en `tbl_control_snapshots_reportes` con estado `EN_PROCESO` (uno para `CELDAS` y otro para `GEO`).
3. **Extracción y Cómputo Criptográfico Streaming:**
   - Abre un cursor relacional de solo lectura (`@Transactional(readOnly = true)`) en Aurora PostgreSQL con `fetchSize = 1000`.
   - Encapsula el flujo de escritura con `DigestOutputStream(sha256Digest)`.
   - Escribe línea a línea con formato CSV delimitado por pleca (`|`), UTF-8 sin BOM, comillas de protección y fechas `DD/MM/YYYY` (`RN-SIT-174`).
4. **Carga en Amazon S3 con Object Lock:**
   - Sube los bytes mediante `S3Client.putObject` con metadatos:
     * `Bucket`: `telecom-sites-inventory-snapshots-prod`
     * `Key`: `snapshots/cell-inventory/{YYYY}/{MM}/{report-name-DD-MM-YYYY}.csv`
     * `ServerSideEncryption`: `aws:kms`
     * `ObjectLockMode`: `COMPLIANCE` con retención de 3 años (`RN-SIT-180`, `RN-SIT-182`).
5. **Cierre de Transacción y Emisión de Eventos:**
   - Calcula el hash hexadecimal resultante del `DigestOutputStream`.
   - Actualiza el registro de control a estado `COMPLETADO`, guardando `tamano_bytes`, `total_registros` y `checksum_hash`.
   - Publica el evento `SnapshotGeneradoEvent` en el tópico Kafka `telecom.sites.cellinventory.snapshots.v1`.

### 4.3 Pipeline de Consulta y Descarga Segura vía Presigned URLs
1. **Consulta de Catálogo:**
   - El cliente Angular invoca `GET /api/v1/reportes/repositorio?page=0&size=10`.
   - El servicio consulta `tbl_control_snapshots_reportes` con filtros opcionales de fecha y ordenamiento descendente por fecha de ejecución.
   - Retorna la lista paginada con metadatos de los respaldos en estado `COMPLETADO`.
2. **Solicitud de Enlace de Descarga:**
   - El usuario pulsa `DESCARGAR`. Angular envía `GET /api/v1/reportes/repositorio/{idSnapshot}/descargar`.
   - El microservicio valida que el registro exista y tenga estado `COMPLETADO`.
3. **Generación de S3 Presigned URL:**
   - Utiliza `S3Presigner` del AWS SDK v2 con duración configurada a 15 minutos:
     ```java
     GetObjectRequest getObjectRequest = GetObjectRequest.builder()
         .bucket(snapshot.getRutaBucket())
         .key(snapshot.getRutaKey())
         .responseContentDisposition("attachment; filename=\"" + snapshot.getNombreArchivo() + "\"")
         .build();
     GetObjectPresignRequest presignRequest = GetObjectPresignRequest.builder()
         .signatureDuration(Duration.ofMinutes(15))
         .getObjectRequest(getObjectRequest)
         .build();
     PresignedGetObjectRequest presignedGetObjectRequest = s3Presigner.presignGetObject(presignRequest);
     ```
   - Retorna la URL generada (`presignedGetObjectRequest.url().toString()`) junto con el TTL en segundos (900 s).
4. **Transferencia Directa Desacoplada:**
   - Angular detona la descarga abriendo o asignando la URL al navegador web (`window.location.assign(url)` o etiqueta `<a>` invisible).
   - Los paquetes de red fluyen directamente desde Amazon S3 hacia la máquina del usuario final sin saturar la red ni la memoria RAM del clúster de microservicios.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/reportes/repositorio` (Consulta Paginada de Catálogo de Snapshots)

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Valores Permitidos / Formato | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `fechaInicio` | String | Query | No | Formato ISO `YYYY-MM-DD` (ej: `2026-09-01`) | Fecha inicial para acotar la búsqueda de respaldos. |
| `fechaFin` | String | Query | No | Formato ISO `YYYY-MM-DD` (ej: `2026-10-31`) | Fecha final para acotar la búsqueda de respaldos. |
| `page` | Integer | Query | No | Entero $\ge 0$ (Default `0`) | Índice de la página solicitada. |
| `size` | Integer | Query | No | Entero $\in \{10, 25, 50\}$ (Default `10`) | Cantidad de registros por página. |
| `sort` | String | Query | No | Formato `campo,direccion` (Default `fechaEjecucion,desc`) | Criterio de ordenación cronológica. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>` (Scope `sites:reports:repository:read`).

---

### 5.2 `GET /api/v1/reportes/repositorio/{idSnapshot}/descargar` (Generación de URL Prefirmada S3)

| Parámetro | Tipo | Ubicación | ¿Obligatorio? | Valores Permitidos | Descripción |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `idSnapshot` | UUID / Long | Path | **Sí** | UUID v4 o Long entero positivo | Identificador único del snapshot registrado en la tabla de control. |

* **Headers Obligatorios:** `Authorization: Bearer <JWT>` (Scope `sites:reports:repository:read`).

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 Respuestas para `GET /api/v1/reportes/repositorio`

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Consulta exitosa (con o sin resultados) | JSON con estructura de paginación `Page<SnapshotResponseDto>`. Si no hay datos, `content: []`, `totalElements: 0` (`MSG-SIT-INF-015`). |
| **`400 Bad Request`** | Parámetros inválidos (`fechaInicio > fechaFin`) | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-127`. |
| **`403 Forbidden`** | Usuario sin scope `sites:reports:repository:read` | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-126`. |
| **`500 Internal Server Error`** | Error no controlado de base de datos | JSON `ErrorResponseDto` con código estandarizado CoE. |

### 6.2 Respuestas para `GET /api/v1/reportes/repositorio/{idSnapshot}/descargar`

| Código HTTP | Escenario | Contenido / Payload |
| :---: | :--- | :--- |
| **`200 OK`** | Generación exitosa de URL prefirmada | JSON `PresignedUrlResponseDto` con URL temporal, TTL (900s), nombre de archivo y hash SHA-256. |
| **`403 Forbidden`** | Usuario no autorizado para descarga | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-126`. |
| **`404 Not Found`** | Identificador de snapshot inexistente | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-125`. |
| **`409 Conflict`** | Snapshot en estado `FALLIDO` o no completado | JSON `ErrorResponseDto` con mensaje `MSG-SIT-ERR-125`. |

---

## 7. Estructuras de Request y Responses

### 7.1 DTO de Respuesta de Snapshot (`SnapshotResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class SnapshotResponseDto {
    private Long idSnapshot;
    private String periodo;             // ej: "2026-09"
    private String tipoReporte;         // "CELDAS" o "GEO"
    private String nombreArchivo;       // ej: "report-cells-30-09-2026.csv"
    private Long totalRegistros;        // ej: 119879
    private Long tamanoBytes;           // ej: 34567890
    private String checksumSha256;      // ej: "a3f5c8..."
    private LocalDateTime fechaEjecucion; // Marca de tiempo del corte
    private String estado;              // "COMPLETADO"
}
```

### 7.2 DTO de Respuesta de URL Prefirmada (`PresignedUrlResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class PresignedUrlResponseDto {
    private Long idSnapshot;
    private String nombreArchivo;
    private String urlDescarga;         // URL firmada de Amazon S3
    private Long vigenciaSegundos;      // 900 (15 minutos)
    private String checksumSha256;      // Hash SHA-256 para validación
    private String mensajeFeedback;     // MSG-SIT-SUC-013
}
```

### 7.3 DTO Estándar de Excepciones Técnicas (`ErrorResponseDto.java`)

```java
package com.telefonica.sites.cellinventory.dto.response;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.Instant;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class ErrorResponseDto {
    private Instant timestamp;
    private Integer status;
    private String error;
    private String message;
    private String code;
    private String path;
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Publicación de Eventos en Amazon MSK

* **Tópico:** `telecom.sites.cellinventory.snapshots.v1`
* **Particionamiento:** Por clave de periodo (`periodo`, ej: `2026-09`).
* **Configuración del Tópico:** 3 particiones, factor de replicación 3, retención 30 días.

### 8.2 Estructura del Evento `SnapshotGeneradoEvent`

```json
{
  "eventId": "e9b2b528-9844-42b7-a8a2-2d93e157790b",
  "eventType": "SNAPSHOT_COMPLETADO",
  "timestamp": "2026-09-30T23:59:59Z",
  "source": "ms-cell-inventory",
  "payload": {
    "idSnapshot": 1024,
    "periodo": "2026-09",
    "tipoReporte": "CELDAS",
    "nombreArchivo": "report-cells-30-09-2026.csv",
    "rutaStorage": "s3://telecom-sites-inventory-snapshots-prod/snapshots/cell-inventory/2026/09/report-cells-30-09-2026.csv",
    "totalRegistros": 119879,
    "tamanoBytes": 34567890,
    "checksumSha256": "3a4b9c8d7e6f5a4b3c2d1e0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b",
    "fechaEjecucion": "2026-09-30T23:59:59Z",
    "estado": "COMPLETADO"
  }
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Script DDL (PostgreSQL 16 Aurora Serverless v2)

```sql
-- ============================================================================
-- Tabla de Control de Snapshots y Reportes Congelados
-- Esquema: cell_inventory
-- ============================================================================

CREATE TABLE IF NOT EXISTS cell_inventory.tbl_control_snapshots_reportes (
    id_snapshot         BIGSERIAL PRIMARY KEY,
    periodo             VARCHAR(7) NOT NULL,               -- Formato 'YYYY-MM'
    tipo_reporte        VARCHAR(10) NOT NULL,              -- 'CELDAS' | 'GEO'
    nombre_archivo      VARCHAR(255) NOT NULL,             -- ej: 'report-cells-30-09-2026.csv'
    ruta_storage        VARCHAR(500) NOT NULL,             -- URI absoluta S3
    total_registros     INTEGER NOT NULL DEFAULT 0,        -- Cantidad de celdas consolidadas
    tamano_bytes        BIGINT NOT NULL DEFAULT 0,          -- Tamaño físico del archivo
    checksum_hash       VARCHAR(64) NOT NULL,              -- Hash SHA-256
    fecha_ejecucion     TIMESTAMP WITH TIME ZONE NOT NULL, -- Marca de tiempo de ejecución
    estado              VARCHAR(20) NOT NULL,              -- 'EN_PROCESO' | 'COMPLETADO' | 'FALLIDO'
    error_detalle       TEXT NULL,                         -- Detalle técnico en caso de fallo
    created_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at          TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,

    CONSTRAINT chk_tipo_reporte CHECK (tipo_reporte IN ('CELDAS', 'GEO')),
    CONSTRAINT chk_estado_snapshot CHECK (estado IN ('EN_PROCESO', 'COMPLETADO', 'FALLIDO')),
    CONSTRAINT uq_periodo_tipo_reporte UNIQUE (periodo, tipo_reporte)
);

-- Índices de consulta optimizada para bandeja y filtros de fecha
CREATE INDEX IF NOT EXISTS idx_snapshots_fecha_ejecucion 
    ON cell_inventory.tbl_control_snapshots_reportes (fecha_ejecucion DESC);

CREATE INDEX IF NOT EXISTS idx_snapshots_periodo_estado 
    ON cell_inventory.tbl_control_snapshots_reportes (periodo, estado);

COMMENT ON TABLE cell_inventory.tbl_control_snapshots_reportes IS 
    'Tabla de auditoría y metadatos de los respaldos mensuales congelados de celdas y geo almacenados en S3.';
```

### 9.2 Diagrama Entidad-Relación (ERD Mermaid Nativo)

```mermaid
erDiagram
    TBL_CONTROL_SNAPSHOTS_REPORTES {
        bigserial id_snapshot PK
        varchar periodo "Formato YYYY-MM"
        varchar tipo_reporte "CELDAS | GEO"
        varchar nombre_archivo "report-cells-DD-MM-YYYY.csv"
        varchar ruta_storage "URI S3 s3://..."
        integer total_registros "Total celdas consolidadas"
        bigint tamano_bytes "Peso en bytes"
        varchar checksum_hash "Hash SHA-256"
        timestamp fecha_ejecucion "Fecha/hora de corte"
        varchar estado "COMPLETADO | FALLIDO | EN_PROCESO"
        text error_detalle "Detalle en caso de error"
        timestamp created_at "Creacion"
        timestamp updated_at "Modificacion"
    }
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    participant EB as AWS EventBridge
    participant MS as ms-cell-inventory (Spring Boot)
    participant DB as Aurora PostgreSQL (Read)
    participant S3 as Amazon S3 (Object Storage)
    participant KF as Apache Kafka MSK
    participant UI as Frontend Angular 17+
    participant USR as Usuario / Navegador

    Note over EB,S3: FASE 1: Orquestación Batch de Cierre de Mes (23:59:59)
    EB->>MS: Dispara evento programado fin de mes (cron 59 23 L * ?)
    MS->>DB: Inserta registro de control (estado: 'EN_PROCESO')
    MS->>DB: Abre cursor de lectura (Stream celdas/geo, fetchSize=1000)
    loop Lectura y Cómputo Streaming
        DB-->>MS: Chunks de registros de celdas
        MS->>MS: Formatea CSV (delimitador '|', UTF-8) y calcula SHA-256 en vuelo
    end
    MS->>S3: PutObject(bucket, key, data, ObjectLock: COMPLIANCE 3 años, SSE-KMS)
    S3-->>MS: 200 OK (ETag, confirmación de almacenamiento WORM)
    MS->>DB: Actualiza registro (estado: 'COMPLETADO', totalRegistros, tamano, checksum)
    MS->>KF: Publica evento SnapshotGeneradoEvent (telecom.sites.cellinventory.snapshots.v1)

    Note over UI,S3: FASE 2: Consulta y Descarga Segura vía Repositorio Reportes
    USR->>UI: Navega a Cell Inventory > Repositorio Reportes
    UI->>MS: GET /api/v1/reportes/repositorio?page=0&size=10 (Bearer JWT)
    MS->>MS: Valida permiso 'Visualizar Repositorio Reportes' (sites:reports:repository:read)
    MS->>DB: Consulta tbl_control_snapshots_reportes (ORDER BY fecha_ejecucion DESC)
    DB-->>MS: Lista de snapshots completados
    MS-->>UI: 200 OK (Page<SnapshotResponseDto>)
    UI-->>USR: Presenta grilla con fechas, nombres de archivo y botones DESCARGAR

    USR->>UI: Hace clic en botón DESCARGAR
    UI->>UI: Despliega Toast MSG-SIT-SUC-013 y spinner
    UI->>MS: GET /api/v1/reportes/repositorio/{idSnapshot}/descargar
    MS->>DB: Valida estado del snapshot ('COMPLETADO')
    DB-->>MS: Datos de ubicación S3 del archivo
    MS->>S3: S3Presigner.presignGetObject(duracion: 15 minutos / 900 s)
    S3-->>MS: Presigned URL temporal firmada
    MS-->>UI: 200 OK (PresignedUrlResponseDto con urlDescarga)
    UI->>S3: Navegador solicita descarga directa GET https://s3.amazonaws.com/... (Presigned URL)
    S3-->>USR: Descarga directa del archivo CSV (cero consumo de RAM en servidor)
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 Definition of Ready (DoR)
* [x] Contrato OpenAPI 3.0 documentado con esquemas de request, query params y response DTOs.
* [x] Reglas de Negocio formalizadas (`RN-SIT-179` a `RN-SIT-184`, `RN-SIT-174`, `RN-SIT-005`).
* [x] Aprobación formal de analista funcional respecto a la vigencia de 15 minutos de la Presigned URL.
* [x] Política de retención WORM de 36 meses definida y alineada a normativas de auditoría.

### 11.2 Definition of Done (DoD)
* [x] Pruebas unitarias de controladores, servicios y schedulers con cobertura $\ge 85\%$.
* [x] Prueba de resiliencia con simulación de fallo y verificación de 3 reintentos con backoff exponencial.
* [x] Verificación de descarga directa desacoplada sin paso de bytes por la memoria heap de la JVM.
* [x] Inspección estricta de seguridad: denegación `HTTP 403` si el token carece del scope `sites:reports:repository:read`.
* [x] Formato estandarizado de excepciones CoE implementado y validado en tests de integración.

