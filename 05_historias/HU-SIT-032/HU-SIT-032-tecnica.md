---
id: HU-SIT-032
title: "Especificación Técnica: Carga Masiva: Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-145
  - RN-SIT-157
  - RN-SIT-158
  - RN-SIT-159
  - RN-SIT-160
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Crear frecuencias"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Validación en Memoria contra Catálogo de Antenas (`RN-SIT-145`):** Comprobación en caché de que el `modelo_antena` exista activamente en el maestro de antenas. De no coincidir, rechazo con `MSG-SIT-ERR-070`.
* **Control RBAC de Creación Técnica (`RN-SIT-157`):** Verificación obligatoria del scope `sites:frequencies:create` en el token JWT mediante Spring Security `@PreAuthorize("hasAuthority('SCOPE_sites:frequencies:create')")`.
* **Consistencia Lógica y Soporte Numérico Permisivo (`RN-SIT-158`, `RN-SIT-159`):** Validación estricta de orden (`Frecuencia Inferior < Frecuencia Superior` y `Ganancia Mínima <= Ganancia Máxima`). Soporte de magnitudes decimales y negativas en el rango `[-9999.99 a 9999.99]` (mapeo con `NUMERIC(6,2)`).
* **Tolerancia a Solapamiento (*Overlapping*) y Duplicidad (`RN-SIT-158`, `RN-SIT-160`):** El modelo de datos no impone restricciones de unicidad sobre los rangos de frecuencia por modelo de antena; permite registrar datos idénticos o solapados requeridos para diferentes variantes de sub-bandas operativas.
* **Persistencia por Lotes (JDBC Batching):** Inserción masiva optimizada mediante `rewriteBatchedStatements=true` en la tabla `tbl_maestro_frecuencias_antena` y auditoría en `tbl_auditoria_frecuencias_antena`.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz web en Angular/React con subida de archivo CSV, descarga de plantillas y pre-validación. |
| **Ingress / Balanceador** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de JWT y enrutamiento hacia Fargate. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validación de consistencia lógica de rangos y JDBC Batching. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tabla `tbl_maestro_frecuencias_antena` y tabla de auditoría `tbl_auditoria_frecuencias_antena`. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `antenna.frequencies.registered.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Registro de logs estructurados JSON, métricas Micrometer y trazas distribuidas. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Validación en Memoria Aislada (`/validar`):** Evalúa el archivo CSV sin generar bloqueos en Aurora. Detecta modelos de antena no catalogados (`MSG-SIT-ERR-070`), inconsistencias lógicas (`MSG-SIT-ERR-112`) o campos vacíos (`MSG-SIT-ERR-111`).
* **Ejecución Parcial Tolerante (`/ejecutar`):** Solo las filas que superan la validación (`OK`) se insertan en el maestro técnico. Las filas con error se descartan sin abortar la operación masiva del resto.
* **Optimización de Consulta Batch:** Verificación de modelos de antena existentes con consulta batch `WHERE modelo_antena IN (...)` con chunks de hasta 1,000 registros para minimizar la latencia de red hacia Aurora.
* **Manejo Centralizado de Excepciones:** Respuestas bajo el estándar RFC 7807 (`ProblemDetail`) ante errores sintácticos o de integridad.

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** Se recibe el archivo CSV vía `multipart/form-data` en el endpoint `/validar`.
2. **Parsing Stream CSV:** Apache Commons CSV valida la presencia de las 7 cabeceras técnicas obligatorias.
3. **Validación Existencial de Antenas:** Se ejecuta la consulta batch:
   ```sql
   SELECT DISTINCT modelo_antena FROM tbl_catalogo_antenas WHERE modelo_antena IN (...);
   ```
4. **Evaluación de Consistencia Numérica y Lógica en Memoria:**
   - Valida que todos los campos cumplan el rango `[-9999.99 a 9999.99]` (`RN-SIT-158`).
   - Comprueba `frecuencia_inferior < frecuencia_superior` (`RN-SIT-158`); si no cumple, asigna `MSG-SIT-ERR-112`.
   - Comprueba `ganancia_minima <= ganancia_maxima` si la primera fue informada (`RN-SIT-159`).
   - Tolera registros duplicados o rangos solapados para el mismo modelo (`RN-SIT-158`, `RN-SIT-160`).
5. **Retorno de Pre-visualización:** El backend responde con el DTO `ResumenValidacionDTO` conteniendo las listas de filas válidas y observadas.
6. **Invocación de Confirmación (`/ejecutar`):** Al presionar "Confirmar e importar", el cliente invoca el endpoint de ejecución.
7. **Batch Insert y Auditoría:**
   - Ejecuta `INSERT INTO tbl_maestro_frecuencias_antena (modelo_antena, frecuencia_inferior, frecuencia_superior, ancho_haz_vertical, ancho_haz_horizontal, ganancia_minima, ganancia_maxima, ...) VALUES (?, ?, ?, ?, ?, ?, ?, ...)`.
   - Inserta los registros correspondientes en `tbl_auditoria_frecuencias_antena`.
8. **Emisión Kafka:** Se publica el evento consolidado a MSK con garantía `acks=all`.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/antenas/masivo/frecuencias/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/antenas/masivo/frecuencias/ejecutar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV validado.

---

## 6. Parámetros de Response y Códigos HTTP

| Código HTTP | Escenario Técnico | Contenido / Payload de Retorno |
| :--- | :--- | :--- |
| **`200 OK`** | Validación completada o alta masiva exitosa. | JSON `ResumenValidacionDTO` o `ResumenEjecucionDTO`. |
| **`400 Bad Request`** | Archivo no adjunto, formato corrupto o cabeceras faltantes. | `ProblemDetail` con código `INVALID_CSV_STRUCTURE`. |
| **`401 Unauthorized`** | Token JWT no enviado o expirado. | Cabecera `WWW-Authenticate`. |
| **`403 Forbidden`** | Usuario sin scope `sites:frequencies:create`. | `ProblemDetail` con código `ACCESS_DENIED` (`MSG-SIT-ERR-110`). |
| **`422 Unprocessable`** | Todo el lote posee errores lógicos o modelos inválidos. | `ProblemDetail` con lista de errores detectados. |
| **`500 Internal Error`** | Error en base de datos Aurora o falla de broker Kafka. | `ProblemDetail` con `traceId` para CloudWatch. |

---

## 7. Ejemplos de Payloads JSON

### 7.1 Respuesta de Validación con Observaciones (`HTTP 200 OK`)
```json
{
  "codigoTransaccion": "VAL-20261028-4410",
  "totalRegistros": 3,
  "registrosConformes": 1,
  "registrosRechazados": 2,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 2,
      "modeloAntena": "ANT-DESCONOCIDA",
      "codigoError": "MSG-SIT-ERR-070",
      "mensaje": "El modelo de antena 'ANT-DESCONOCIDA' no existe en el catálogo maestro."
    },
    {
      "fila": 3,
      "modeloAntena": "APXVLL19P-C",
      "frecuenciaInferior": 2600.0,
      "frecuenciaSuperior": 2500.0,
      "codigoError": "MSG-SIT-ERR-112",
      "mensaje": "Inconsistencia lógica de rango: El valor inferior (2600.0) debe ser menor que el valor superior (2500.0)."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "modeloAntena": "APXVLL19P-C",
      "frecuenciaInferior": 1710.0,
      "frecuenciaSuperior": 2170.0,
      "anchoHazVertical": 6.5,
      "anchoHazHorizontal": 65.0,
      "gananciaMinima": 17.2,
      "gananciaMaxima": 18.5
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-5521",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se crearon 1 rangos de frecuencia de 3 evaluados.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 1,
  "omitidos": 2,
  "timestamp": "2026-10-28T15:32:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `antenna.frequencies.registered.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.antenna.frequencies.registered",
  "source": "/inventory/antennas/frequencies/batch",
  "id": "evt-3322-ffbb-8877",
  "time": "2026-10-28T15:32:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-5521",
    "usuario": "jgonzales",
    "totalCreados": 1,
    "items": [
      {
        "modeloAntena": "APXVLL19P-C",
        "frecuenciaInferior": 1710.0,
        "frecuenciaSuperior": 2170.0,
        "anchoHazVertical": 6.5,
        "anchoHazHorizontal": 65.0,
        "gananciaMinima": 17.2,
        "gananciaMaxima": 18.5
      }
    ]
  }
}
```

---

## 9. Modelo de Datos DDL Aurora PostgreSQL

```sql
-- Tabla principal de rangos de frecuencia por modelo de antena
CREATE TABLE IF NOT EXISTS tbl_maestro_frecuencias_antena (
    id_frecuencia_antena BIGSERIAL PRIMARY KEY,
    modelo_antena VARCHAR(100) NOT NULL,
    frecuencia_inferior NUMERIC(6,2) NOT NULL,
    frecuencia_superior NUMERIC(6,2) NOT NULL,
    ancho_haz_vertical NUMERIC(6,2) NOT NULL,
    ancho_haz_horizontal NUMERIC(6,2) NOT NULL,
    ganancia_minima NUMERIC(6,2),
    ganancia_maxima NUMERIC(6,2) NOT NULL,
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_frecuencias_orden CHECK (frecuencia_inferior < frecuencia_superior),
    CONSTRAINT chk_ganancias_orden CHECK (ganancia_minima IS NULL OR ganancia_minima <= ganancia_maxima)
);

CREATE INDEX IF NOT EXISTS idx_frecuencias_antena_modelo ON tbl_maestro_frecuencias_antena (modelo_antena);
CREATE INDEX IF NOT EXISTS idx_frecuencias_antena_rango ON tbl_maestro_frecuencias_antena (frecuencia_inferior, frecuencia_superior);

-- Tabla de auditoría
CREATE TABLE IF NOT EXISTS tbl_auditoria_frecuencias_antena (
    id_auditoria BIGSERIAL PRIMARY KEY,
    id_frecuencia_antena BIGINT NOT NULL,
    modelo_antena VARCHAR(100) NOT NULL,
    codigo_operacion VARCHAR(50) NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_auditoria_frecuencias_op ON tbl_auditoria_frecuencias_antena (codigo_operacion);
```

---

## 10. Diagrama de Secuencia E2E de Procesamiento

```mermaid
sequenceDiagram
    autonumber
    actor User as Ingeniero de RF
    participant UI as Portal Web (S3/CloudFront)
    participant ALB as ALB / Ingress
    participant API as ms-cell-inventory (ECS)
    participant DB as Aurora PostgreSQL
    participant KFK as Apache Kafka MSK

    User->>UI: Carga archivo CSV con 7 columnas técnicas
    UI->>ALB: POST /api/v1/antenas/masivo/frecuencias/validar
    ALB->>API: Enruta request multipart con JWT
    API->>API: Valida permiso RBAC (sites:frequencies:create)
    API->>API: Parsea CSV (RFC 4180) y valida columnas
    API->>DB: Consulta modelos de antena en catálogo maestro
    DB-->>API: Retorna modelos existentes
    API->>API: Valida Inf < Sup, Min <= Max y rango [-9999.99 a 9999.99]
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar e importar"
    UI->>ALB: POST /api/v1/antenas/masivo/frecuencias/ejecutar
    ALB->>API: Ejecuta creación masiva
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch INSERT INTO tbl_maestro_frecuencias_antena (...)
    API->>DB: Batch INSERT INTO tbl_auditoria_frecuencias_antena (...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento antenna.frequencies.registered.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado CREADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos para endpoints `/validar` y `/ejecutar`.
* Permiso RBAC `sites:frequencies:create` registrado en el servicio de autenticación.
* DDL de `tbl_maestro_frecuencias_antena` y constraints de consistencia creados en Aurora.
* Tópico Kafka y esquema CloudEvents v1.0 aprobados para la auditoría de antenas.

### Definition of Done (DoD)
* Pruebas unitarias de validación lógica de rangos (`Inf < Sup`, `Min <= Max`) y soporte de negativos con cobertura >= 85%.
* Verificación de persistencia tolerante ante solapamiento de frecuencias para una misma antena.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Métricas Micrometer de ejecución batch integradas en CloudWatch.
