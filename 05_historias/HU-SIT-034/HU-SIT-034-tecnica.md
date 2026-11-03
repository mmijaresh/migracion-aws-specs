---
id: HU-SIT-034
title: "Especificación Técnica: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-034 -- Especificación Técnica: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda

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
- [7. Payloads JSON: Estructuras de Request y Responses](#7-payloads-json-estructuras-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka-msk)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid Nativo)](#10-diagrama-de-secuencia-e2e-mermaid-nativo)
- [11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE](#11-quality-gates-técnicos-dor--dod-y-lineamientos-coe)

---

## 1. Alcance General y Responsabilidades del Microservicio

La presente especificación técnica define el diseño de software para la consulta paginada, filtrado multicriterio, cálculo diferencial de cambios (delta) y exportación streaming de la bitácora de auditoría histórica de celdas en el microservicio `ms-cell-inventory`.

### 1.1 Responsabilidades Principales
1. **API de Consulta Paginada de Auditoría:** Exponer `GET /api/v1/celdas/{codigoCelda}/auditoria` para entregar eventos de bitácora ordenados cronológicamente de forma descendente, soportando paginación por servidor con tamaño fijo de 10 registros (`RN-SIT-170`, `RN-SIT-172`).
2. **Cálculo y Enriquecimiento Delta:** Procesar en backend las columnas JSONB `valores_anteriores` y `valores_nuevos` para computar y estructurar el arreglo diferencial de campos modificados (`deltaAtributos`), optimizando la transferencia de red y facilitando la renderización en el frontend (`RN-SIT-171`).
3. **Filtrado Multicriterio Dinámico:** Aplicar criterios combinados opcionales por coincidencia exacta de `usuario` y filtrado por `fecha` calendario truncada al día (`CURRENT_DATE` o fecha específica `DD/MM/YYYY`) (`RN-SIT-173`).
4. **Seguridad y Autorización RBAC Granular (`RN-SIT-168`, `RN-SIT-005`):** Validar en el filtro de seguridad que el token JWT contenga el claim `sites:cells:audit:read` y comprobar que el usuario no pertenezca a roles de empresas colaboradoras externas (`TORRERO`, `CONTRATISTA`), emitiendo `HTTP 403 Forbidden` (`MSG-SIT-ERR-121`) en caso de incumplimiento.
5. **Garantía de Inmutabilidad (*Write-Once, Read-Only*) (`RN-SIT-169`):** Asegurar que las capas de persistencia y controladores no expongan endpoints de mutación (`POST`, `PUT`, `PATCH`, `DELETE`) sobre la entidad de auditoría histórica.
6. **API de Exportación Streaming Asíncrona:** Exponer `GET /api/v1/celdas/{codigoCelda}/auditoria/exportar` para generar y descargar en streaming bajo demanda archivos en formato CSV o Excel con el historial filtrado.

---

## 2. Datos de Conexión e Infraestructura Cloud Target

| Componente Cloud | Recurso AWS / Endpoint | Configuración Técnica Target |
| :--- | :--- | :--- |
| **API Gateway** | `apigw-sites.telecom.internal` | Enrutamiento HTTP/2, TLS 1.3, validación de claims JWT, timeout 30s. |
| **Microservicio Backend** | `ms-cell-inventory` (Amazon ECS Fargate) | Java 21 LTS, Spring Boot 3.3.x, 2 vCPU / 4 GB RAM, autoescalado de 2 a 8 tareas. |
| **Pool de Conexiones** | HikariCP | `maximum-pool-size: 25`, `minimum-idle: 5`, `connection-timeout: 20000ms`, `idle-timeout: 300000ms`. |
| **Base de Datos** | Amazon Aurora PostgreSQL 16 Serverless v2 | `aurora-cell-inventory.cluster.telecom.internal:5432/cell_inventory_db_dev`. Read-Replica para consultas analíticas de auditoría. |
| **Broker de Mensajería** | Amazon MSK (Apache Kafka 3.6) | `msk-cluster.kafka.us-east-1.amazonaws.com:9092`, Tópico `telecom.sites.cellinventory.eventos.v1`. |
| **Almacenamiento Temporal / Export** | Amazon S3 / Streaming HTTP | S3 bucket temporal `telecom-sites-exports-dev` para archivos pesados o streaming directo con `StreamingResponseBody`. |
| **Gestor de Secretos** | AWS Secrets Manager | Rotación automática de credenciales de base de datos e IAM roles para ECS task execution. |

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa Raíz / Condición | Comportamiento del Sistema | Estrategia de Mitigación / Resiliencia |
| :--- | :--- | :--- | :--- |
| **`AUDIT-RBAC-403`** | Token sin scope `sites:cells:audit:read` o usuario perteneciente a EECC | Bloqueo inmediato HTTP 403 Forbidden | Interceptor de seguridad Spring Security con mensaje `MSG-SIT-ERR-121`. |
| **`AUDIT-NOT-FOUND-404`** | La celda `{codigoCelda}` no existe en el inventario | Retorno HTTP 404 Not Found | `@RestControllerAdvice` captura `EntityNotFoundException` emitiendo `MSG-SIT-ERR-070`. |
| **`AUDIT-DATE-400`** | Formato de fecha no cumple `DD/MM/YYYY` o fecha calendario inexistente | Retorno HTTP 400 Bad Request | Validador sintáctico `@Pattern` o parser `DateTimeParseException` emitiendo `MSG-SIT-ERR-120`. |
| **`AUDIT-DB-TIMEOUT-504`** | Consulta analítica excede tiempo máximo permitido (10s) | Retorno HTTP 504 Gateway Timeout | Configuración de timeout de query en `@Transactional(readOnly = true, timeout = 10)` emitiendo `MSG-SIT-ERR-119`. |
| **`AUDIT-STREAM-500`** | Interrupción en la generación streaming del archivo CSV/Excel | Retorno HTTP 500 Internal Server Error | Limpieza de buffers en memoria y log de trazabilidad con Correlation ID. |

---

## 4. Narrativa Técnica del Proceso y Orquestación

### 4.1 Formato de Traza de Excepciones Técnicas
En estricto cumplimiento de los lineamientos de observabilidad CoE, las excepciones se estructuran bajo el estándar corporativo:
`{Servicio}: code--> {code}:message->{message}`
* `ms-cell-inventory: code--> 403:message->MSG-SIT-ERR-121: No cuenta con los permisos necesarios para visualizar el log de auditoria de celdas.`
* `ms-cell-inventory: code--> 404:message->MSG-SIT-ERR-070: La celda con codigo C000193381 no existe o no se encuentra disponible.`
* `ms-cell-inventory: code--> 400:message->MSG-SIT-ERR-120: El formato de la fecha seleccionada no es valido.`
* `ms-cell-inventory: code--> 500:message->MSG-SIT-ERR-119: Ocurrio un error al obtener el historial de auditoria de la celda. Por favor, intente nuevamente.`

### 4.2 Pipeline de Consulta Paginada (`GET /api/v1/celdas/{codigoCelda}/auditoria`)
1. **Autenticación e Inspección JWT:**
   - `JwtAuthenticationFilter` valida la firma del token y extrae claims.
   - Comprueba la presencia del scope `sites:cells:audit:read`.
   - Verifica que el claim `empresa_id` o `user_type` no corresponda a roles de contratistas (`TORRERO`, `CONTRATISTA`). Si es contratista, deniega con HTTP 403 (`RN-SIT-005`, `RN-SIT-168`).
2. **Validación Sintáctica de Parámetros:**
   - Valida el path parameter `codigoCelda` con regex `^C[0-9]{9}$`.
   - Si `fecha` está presente, valida formato estricto `DD/MM/YYYY`. Si no es válida, lanza `ValidationException` (HTTP 400).
   - Fuerza `size = 10` (tamaño de página predeterminado `RN-SIT-172`).
3. **Verificación de Existencia de la Celda:**
   - Comprueba existencia en tabla `celdas`. Si no existe, retorna HTTP 404 con `MSG-SIT-ERR-070`.
4. **Construcción de Consulta Dinámica JPA / Criteria:**
   - Aplica filtros opcionales sobre la tabla `auditoria_celdas`:
     * `codigo_celda = :codigoCelda`
     * Si `usuario != null`: `usuario_modificador = :usuario` (concordancia exacta).
     * Si `fecha != null`: `DATE(fecha_modificacion) = TO_DATE(:fecha, 'DD/MM/YYYY')`.
   - Ordena por `fecha_modificacion DESC` (`RN-SIT-170`).
5. **Cálculo Delta en Capa de Servicio:**
   - Para cada registro de tipo `ACTUALIZACION`, el servicio itera las claves del objeto JSONB `valores_nuevos` y las contrasta con `valores_anteriores`.
   - Genera una lista de objetos `AuditoriaDeltaAtributoDto` conteniendo únicamente las diferencias (`campo`, `valorAnterior`, `valorNuevo`).
6. **Construcción de Respuesta Paginada:**
   - Retorna `AuditoriaCeldaPaginadaResponseDto` con metadatos de paginación (`pageNumber`, `pageSize`, `totalElements`, `totalPages`, `isLast`) y la lista enriquecida. Si no hay elementos, retorna array vacío y el frontend expone `MSG-SIT-INF-013`.

### 4.3 Pipeline de Exportación Streaming (`GET /api/v1/celdas/{codigoCelda}/auditoria/exportar`)
1. **Inspección de Permisos y Parámetros:** Mismas validaciones que la consulta paginada.
2. **Consulta Streaming:** Utiliza `Stream<AuditoriaCeldaEntity>` gestionado por Spring Data JPA para no sobrecargar la memoria JVM.
3. **Serialización Streaming:** Escribe directamente en el `OutputStream` HTTP con formato CSV (RFC 4180) o XLSX mediante Apache POI streaming (`SXSSFWorkbook`).
4. **Cabeceras HTTP:** Emite `Content-Type: text/csv` o `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` y `Content-Disposition: attachment; filename="auditoria_celda_{codigoCelda}_{timestamp}.csv"`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 `GET /api/v1/celdas/{codigoCelda}/auditoria` (Consulta Paginada)

| Parámetro | Tipo | Ubicación | Obligatorio | Validación / Rango | Descripción Funcional |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `codigoCelda` | String | Path | Sí | Regex `^C[0-9]{9}$` | Identificador unívoco de la celda a consultar. |
| `usuario` | String | Query | No | Máx. 100 caracteres | Nombre exacto del usuario modificador (`RN-SIT-173`). |
| `fecha` | String | Query | No | Formato `DD/MM/YYYY` | Fecha de ejecución del cambio (`RN-SIT-173`). |
| `page` | Integer | Query | No | Entero $\ge 0$ (default 0) | Índice de página solicitada (0-indexed). |
| `size` | Integer | Query | No | Fijo a 10 (default 10) | Tamaño de página gobernado por backend (`RN-SIT-172`). |

### 5.2 `GET /api/v1/celdas/{codigoCelda}/auditoria/exportar` (Exportación CSV / Excel)

| Parámetro | Tipo | Ubicación | Obligatorio | Validación / Rango | Descripción Funcional |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `codigoCelda` | String | Path | Sí | Regex `^C[0-9]{9}$` | Código de la celda a exportar. |
| `usuario` | String | Query | No | Máx. 100 caracteres | Filtro por usuario exacto. |
| `fecha` | String | Query | No | Formato `DD/MM/YYYY` | Filtro por fecha de ejecución. |
| `formato` | String | Query | No | `'csv'` \| `'xlsx'` (default `'csv'`) | Formato de archivo descargable solicitado. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 6.1 DTO de Salida `AuditoriaCeldaPaginadaResponseDto` (HTTP 200 OK)

| Atributo | Tipo | Descripción |
| :--- | :---: | :--- |
| `codigoCelda` | String | Código de la celda consultada (ej: `C000193381`). |
| `pageNumber` | Integer | Número de página actual entregada. |
| `pageSize` | Integer | Tamaño de página (fijo a 10). |
| `totalElements` | Long | Total de eventos históricos coincidentes con los filtros. |
| `totalPages` | Integer | Total de páginas disponibles calculadas. |
| `isLast` | Boolean | Indica si es la última página del historial. |
| `content` | List&lt;AuditoriaCeldaItemDto&gt; | Arreglo de eventos de auditoría ordenados cronológicamente. |

### 6.2 DTO de Elemento `AuditoriaCeldaItemDto`

| Atributo | Tipo | Descripción |
| :--- | :---: | :--- |
| `idAuditoria` | Long | Identificador unívoco del evento de auditoría. |
| `codigoCelda` | String | Código de la celda intervenida. |
| `usuarioModificador` | String | Nombre del usuario responsable de la acción. |
| `tipoEvento` | String | Acción ejecutada (`'CREACION'`, `'ACTUALIZACION'`, `'ELIMINACION'`). |
| `fechaModificacion` | OffsetDateTime | Marca temporal ISO-8601 del evento (`DD/MM/YYYY HH:mm:ss`). |
| `origen` | String | Vía de ejecución (`'MANUAL'`, `'CARGA_MASIVA'`, `'API'`). |
| `deltaAtributos` | List&lt;AuditoriaDeltaDto&gt; | Lista de atributos técnicos modificados (delta en actualizaciones). |
| `valoresAnteriores` | Map&lt;String, Object&gt; | Mapa de valores previos a la acción. |
| `valoresNuevos` | Map&lt;String, Object&gt; | Mapa de valores resultantes tras la acción. |

---

## 7. Payloads JSON: Estructuras de Request y Responses

### 7.1 Response 200 OK: Consulta Paginada con Evento Delta (`GET /api/v1/celdas/C000193381/auditoria?page=0&size=10`)
```json
{
  "status": "SUCCESS",
  "code": 200,
  "data": {
    "codigoCelda": "C000193381",
    "pageNumber": 0,
    "pageSize": 10,
    "totalElements": 25,
    "totalPages": 3,
    "isLast": false,
    "content": [
      {
        "idAuditoria": 10452,
        "codigoCelda": "C000193381",
        "usuarioModificador": "operador_rf_integratel",
        "tipoEvento": "ACTUALIZACION",
        "fechaModificacion": "2026-10-12T11:22:00-05:00",
        "fechaModificacionFormateada": "12/10/2026 11:22:00",
        "origen": "MANUAL",
        "deltaAtributos": [
          {
            "campo": "azimuth",
            "etiqueta": "Azimut (°)",
            "valorAnterior": "220.00",
            "valorNuevo": "225.00"
          },
          {
            "campo": "potencia",
            "etiqueta": "Potencia (Watts)",
            "valorAnterior": "40.00",
            "valorNuevo": "45.00"
          }
        ],
        "valoresAnteriores": {
          "azimuth": 220.00,
          "potencia": 40.00
        },
        "valoresNuevos": {
          "azimuth": 225.00,
          "potencia": 45.00
        }
      },
      {
        "idAuditoria": 9821,
        "codigoCelda": "C000193381",
        "usuarioModificador": "admin_red_corporativo",
        "tipoEvento": "CREACION",
        "fechaModificacion": "2026-09-15T09:10:00-05:00",
        "fechaModificacionFormateada": "15/09/2026 09:10:00",
        "origen": "CARGA_MASIVA",
        "deltaAtributos": [],
        "valoresAnteriores": {},
        "valoresNuevos": {
          "codigo_unico_id": "PI00399",
          "sector_fisico": 3,
          "sector_logico": null,
          "tecnologia": "GSM",
          "banda_frecuencia": "850",
          "azimuth": 220.00,
          "potencia": 40.00,
          "tilt_mecanico": 0.00,
          "tilt_electrico": 6.70,
          "altura_antena": 45.00,
          "modelo_antena_id": "ESBANT2R4Y65M",
          "modelo_equipo": "BBU5900",
          "estado_servicio_id": "En Servicio"
        }
      }
    ]
  }
}
```

### 7.2 Response 200 OK: Búsqueda sin Coincidencias (`MSG-SIT-INF-013`)
```json
{
  "status": "SUCCESS",
  "code": 200,
  "message": "No se encontraron registros de auditoría para la celda seleccionada con los criterios aplicados.",
  "data": {
    "codigoCelda": "C000193381",
    "pageNumber": 0,
    "pageSize": 10,
    "totalElements": 0,
    "totalPages": 0,
    "isLast": true,
    "content": []
  }
}
```

### 7.3 Response 400 Bad Request: Formato de Fecha Inválido (`MSG-SIT-ERR-120`)
```json
{
  "status": "ERROR",
  "code": 400,
  "error": "BAD_REQUEST",
  "message": "El formato de la fecha seleccionada no es válido.",
  "codeRef": "MSG-SIT-ERR-120",
  "fieldErrors": [
    {
      "field": "fecha",
      "rejectedValue": "2026-15-32",
      "message": "La fecha debe cumplir el formato estricto DD/MM/YYYY."
    }
  ],
  "timestamp": "2026-11-03T15:10:12-05:00"
}
```

### 7.4 Response 403 Forbidden: Acceso Denegado por RBAC / EECC (`MSG-SIT-ERR-121`)
```json
{
  "status": "ERROR",
  "code": 403,
  "error": "FORBIDDEN",
  "message": "No cuenta con los permisos necesarios para visualizar el log de auditoría de celdas.",
  "codeRef": "MSG-SIT-ERR-121",
  "timestamp": "2026-11-03T15:10:15-05:00"
}
```

### 7.5 Response 404 Not Found: Celda Inexistente (`MSG-SIT-ERR-070`)
```json
{
  "status": "ERROR",
  "code": 404,
  "error": "NOT_FOUND",
  "message": "La celda con código C000999999 no existe o no se encuentra disponible.",
  "codeRef": "MSG-SIT-ERR-070",
  "timestamp": "2026-11-03T15:10:18-05:00"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka MSK)

### 8.1 Sincronización y Tópico de Integración
* **Clúster Kafka:** AWS MSK Clúster Principal (`msk-cluster.kafka.us-east-1.amazonaws.com:9092`).
* **Tópico de Eventos:** `telecom.sites.cellinventory.eventos.v1`
* **Rol del Servicio:** `ms-cell-inventory` actúa primariamente como **productor** de eventos al registrar mutaciones individuales (`HU-SIT-033`) o cargas masivas (`HU-SIT-014`). La consulta de auditoría (`HU-SIT-034`) consulta directamente la réplica de lectura relacional en PostgreSQL Aurora garantizando latencias $\le 200	ext{ms}$.

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

```mermaid
erDiagram
    celdas ||--o{ auditoria_celdas : "registra historial inmutable"
    sitios ||--o{ celdas : "aloja físicamente"

    celdas {
        varchar codigo_celda PK
        varchar codigo_unico FK
        varchar estado_servicio
        varchar tecnologia
        varchar banda_frecuencia
        numeric azimuth
        numeric potencia
        bigint version
    }

    auditoria_celdas {
        bigserial id_auditoria PK
        varchar codigo_celda FK
        varchar usuario_modificador
        varchar tipo_evento
        varchar origen
        jsonb valores_anteriores
        jsonb valores_nuevos
        timestamp fecha_modificacion
    }
```

### 9.1 Script DDL (PostgreSQL 16)
```sql
-- Tabla de auditoría inmutable de celdas
CREATE TABLE IF NOT EXISTS auditoria_celdas (
    id_auditoria BIGSERIAL PRIMARY KEY,
    codigo_celda VARCHAR(20) NOT NULL,
    usuario_modificador VARCHAR(100) NOT NULL,
    tipo_evento VARCHAR(30) NOT NULL DEFAULT 'ACTUALIZACION',
    origen VARCHAR(30) NOT NULL DEFAULT 'MANUAL',
    valores_anteriores JSONB NOT NULL DEFAULT '{}'::jsonb,
    valores_nuevos JSONB NOT NULL DEFAULT '{}'::jsonb,
    fecha_modificacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_auditoria_celda FOREIGN KEY (codigo_celda) 
        REFERENCES celdas (codigo_celda) ON DELETE CASCADE
);

-- Índices B-Tree optimizados para consultas analíticas y filtrado
CREATE INDEX IF NOT EXISTS idx_auditoria_celda_fecha 
    ON auditoria_celdas (codigo_celda, fecha_modificacion DESC);

CREATE INDEX IF NOT EXISTS idx_auditoria_celda_usuario 
    ON auditoria_celdas (codigo_celda, usuario_modificador);

CREATE INDEX IF NOT EXISTS idx_auditoria_celda_fecha_trunc 
    ON auditoria_celdas (codigo_celda, DATE(fecha_modificacion));
```

---

## 10. Diagrama de Secuencia E2E (Mermaid Nativo)

```mermaid
sequenceDiagram
    autonumber
    actor U as "Auditor / Ingeniero RF"
    participant UI as "Angular SPA (Cell Inventory)"
    participant APIGW as "API Gateway (AWS)"
    participant MS as "ms-cell-inventory (Spring Boot)"
    participant DB as "Aurora PostgreSQL 16 (Read-Replica)"

    U->>UI: Clic en Acción (⋮) de fila > 'Ver Log'
    UI->>UI: Valida en sesión permiso 'Visualizar Log Auditoria Cell' (RN-SIT-168)
    UI->>APIGW: GET /api/v1/celdas/C000193381/auditoria?page=0&size=10 (Bearer JWT)
    APIGW->>MS: Valida JWT y enruta a ms-cell-inventory
    MS->>MS: Valida scope 'sites:cells:audit:read' y exclusión EECC (RN-SIT-005)
    MS->>DB: SELECT * FROM auditoria_celdas WHERE codigo_celda='C000193381' ORDER BY fecha_modificacion DESC LIMIT 10 OFFSET 0
    DB-->>MS: Retorna 10 registros históricos con JSONB
    MS->>MS: Computa delta de atributos modificados (RN-SIT-171)
    MS-->>APIGW: AuditoriaCeldaPaginadaResponseDto (HTTP 200 OK)
    APIGW-->>UI: Payload con metadatos y lista de eventos
    UI-->>U: Renderiza cabecera 'LOG CELDA: C000193381' y tarjetas timeline

    opt Filtrado por Usuario y Fecha (RN-SIT-173)
        U->>UI: Ingresa usuario 'operador_rf_integratel' y fecha '12/10/2026'
        U->>UI: Clic en 'FILTRAR'
        UI->>UI: Valida sintaxis fecha DD/MM/YYYY
        UI->>APIGW: GET /api/v1/celdas/C000193381/auditoria?usuario=operador_rf_integratel&fecha=12/10/2026&page=0&size=10
        APIGW->>MS: Enruta petición filtrada
        MS->>DB: Consulta con filtros WHERE usuario_modificador=... AND DATE(fecha_modificacion)=...
        DB-->>MS: Retorna registros coincidentes
        MS-->>APIGW: Respuesta 200 OK
        APIGW-->>UI: Payload filtrado
        UI-->>U: Refresca grilla de tarjetas y contador del paginador
    end

    opt Exportación a CSV / Excel
        U->>UI: Clic en 'EXPORTAR' (selecciona CSV)
        UI->>APIGW: GET /api/v1/celdas/C000193381/auditoria/exportar?formato=csv
        APIGW->>MS: Solicita exportación streaming
        MS->>DB: Cursor streaming de eventos de la celda
        DB-->>MS: Registros de bitácora
        MS-->>APIGW: Stream HTTP chunked (Content-Disposition: attachment)
        APIGW-->>UI: Flujo binario de descarga
        UI-->>U: Descarga archivo 'auditoria_celda_C000193381_20261103.csv'
    end
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### 11.1 CoE Gobierno API & Arquitectura
* **Contrato OpenAPI 3.0:** Formato camelCase en atributos de respuesta y kebab-case en URLs REST.
* **Idempotencia y Métodos Seguros:** Uso estricto de verbos HTTP `GET` para todas las operaciones de consulta y exportación, sin efectos colaterales de mutación.

### 11.2 CoE Seguridad & DevSecOps
* **Aislamiento Estricto de Auditoría:** Inmutabilidad a nivel de base de datos (`REVOKE UPDATE, DELETE ON auditoria_celdas FROM app_user`).
* **Inspección de Claims JWT:** Rechazo `HTTP 403 Forbidden` (`MSG-SIT-ERR-121`) si el token pertenece a personal de empresas colaboradoras externas (`EECC`).

### 11.3 CoE Observabilidad & Resiliencia
* **Trazabilidad Distribuida:** Inclusión de `X-Correlation-Id` en logs estructurados con formato canónico `{Servicio}: code--> {code}:message->{message}`.
* **Consultas no Bloqueantes:** `@Transactional(readOnly = true, timeout = 10)` dirigido a réplica de lectura para prevenir bloqueos sobre la base transaccional principal.

### 11.4 Criterios DoR / DoD Técnicos

| Criterio | Definition of Ready (DoR) | Definition of Done (DoD) |
| :--- | :--- | :--- |
| **Contratos** | OpenAPI 3.0 definido para endpoints `/auditoria` y `/exportar`. | Swagger UI interactivo generado y validado contra esquema. |
| **Seguridad** | Scope `sites:cells:audit:read` configurado en el catálogo. | Pruebas unitarias de filtro JWT con verificación de HTTP 403 ante EECC. |
| **BD & Índices**| DDL de `auditoria_celdas` e índices por fecha/usuario definidos. | Explicación del plan de ejecución `EXPLAIN ANALYZE` con tiempo $\le 50	ext{ms}$. |
| **Pruebas** | Escenarios BDD Gherkin homologados por QA. | Cobertura de pruebas unitarias y de integración $\ge 85\%$. |
