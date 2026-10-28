---
id: HU-SIT-028
title: "Especificación Técnica: Carga Masiva: Edición Segmentada del Modelo de Equipo en Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-145
  - RN-SIT-146
  - RN-SIT-147
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Edición Segmentada del Modelo de Equipo en Celdas

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Editar celdas: Modelo Equipo"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Validación Contra Catálogo Maestro (`RN-SIT-145`):** Comprobación referencial de la columna `Modelo Equipo` contra la tabla maestra `tbl_catalogo_modelos_equipo`. Si el valor no coincide con un registro homologado y activo, la fila se rechaza con `MSG-SIT-ERR-105`.
* **Desacoplamiento Tecnológico As-Is (`RN-SIT-145`):** No se evalúa coherencia técnica entre el fabricante o modelo de equipo y la tecnología móvil de la celda.
* **Granularidad Celda por Celda As-Is (`RN-SIT-145`):** La actualización es puntual por identificador de celda, sin sincronizar forzosamente las demás celdas del mismo nodo físico.
* **Integridad y Prohibición de Vaciado (`RN-SIT-146`):** Toda celda requiere un modelo de hardware; el envío del literal `"null"` o vaciado deliberado se rechaza con `MSG-SIT-ERR-106`.
* **Aislamiento Total de Radiofrecuencia (`RN-SIT-147`):** No se alteran antenas, potencias, tilt, azimut, banda, sectores ni se recalcula el PIRE.
* **Persistencia por Lotes (JDBC Batching):** Actualización optimizada con `rewriteBatchedStatements=true` y auditoría en `tbl_auditoria_celdas`.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz web en Angular/React con subida de archivo CSV y pre-validación de catálogo. |
| **Ingress / Balanceador** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de JWT y enrutamiento hacia Fargate. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validación batch contra catálogo y JDBC Batching. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tabla `tbl_celdas`, catálogo `tbl_catalogo_modelos_equipo` y auditoría. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `cell.inventory.equipment-model.updated.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Registro de logs estructurados JSON, métricas Micrometer y trazas distribuidas. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Validación en Memoria Aislada (`/validar`):** Evalúa el archivo CSV sin generar bloqueos en Aurora. Identifica celdas inexistentes (`MSG-SIT-ERR-078`), modelos de equipo no homologados (`MSG-SIT-ERR-105`) y violaciones de vaciado (`MSG-SIT-ERR-106`).
* **Ejecución Parcial Tolerante (`/ejecutar`):** Solo las filas que superan la validación (`OK`) se actualizan en base de datos. Los registros observados son excluidos sin bloquear la actualización de los registros conformes.
* **Optimización de Consulta Batch:** Carga en caché (Redis / Caffeine) o consulta única `WHERE nombre_modelo IN (...)` para minimizar latencia.
* **Manejo Centralizado de Excepciones:** Respuestas bajo el estándar RFC 7807 (`ProblemDetail`) ante errores sintácticos o de integridad.

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** Se recibe el archivo CSV vía `multipart/form-data` en el endpoint `/validar`.
2. **Parsing Stream CSV:** Apache Commons CSV valida cabeceras requeridas (`Celda`, `Modelo Equipo`).
3. **Carga en Memoria de Catálogo:** Se consulta en caché o en `tbl_catalogo_modelos_equipo` los modelos homologados activos.
4. **Validación Existencial de Celdas:** Se ejecuta la consulta batch:
   ```sql
   SELECT id_celda, modelo_equipo FROM tbl_celdas WHERE id_celda IN (...);
   ```
5. **Evaluación de Reglas de Negocio:**
   - Comprueba existencia de celdas (`RN-SIT-107`).
   - Valida que el modelo de equipo no sea `"null"` (`RN-SIT-146`).
   - Comprueba existencia del modelo en catálogo (`RN-SIT-145`).
   - Evalúa coincidencia idéntica sin cambios (`RN-SIT-105`).
6. **Retorno de Pre-visualización:** El backend responde con el DTO `ResumenValidacionDTO` conteniendo las listas de filas válidas y observadas.
7. **Invocación de Confirmación (`/ejecutar`):** Al presionar "Confirmar Carga", el cliente invoca el endpoint de ejecución.
8. **Batch Update y Auditoría:**
   - Ejecuta `UPDATE tbl_celdas SET modelo_equipo = ?, fecha_modificacion = NOW() WHERE id_celda = ?`.
   - Inserta los registros correspondientes en `tbl_auditoria_celdas`.
9. **Emisión Kafka:** Se publica el evento consolidado a MSK con garantía `acks=all`.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/modelo-equipo/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/modelo-equipo/ejecutar`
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
| **`200 OK`** | Validación completada o ejecución exitosa. | JSON `ResumenValidacionDTO` o `ResumenEjecucionDTO`. |
| **`400 Bad Request`** | Archivo no adjunto, formato corrupto o cabeceras faltantes. | `ProblemDetail` con código `INVALID_CSV_STRUCTURE`. |
| **`401 Unauthorized`** | Token JWT no enviado o expirado. | Cabecera `WWW-Authenticate`. |
| **`403 Forbidden`** | Usuario sin scope `sites:cells:write`. | `ProblemDetail` con código `ACCESS_DENIED`. |
| **`422 Unprocessable`** | Todo el lote posee errores bloqueantes. | `ProblemDetail` con lista de errores detectados. |
| **`500 Internal Error`** | Error en base de datos Aurora o falla de broker Kafka. | `ProblemDetail` con `traceId` para CloudWatch. |

---

## 7. Ejemplos de Payloads JSON

### 7.1 Respuesta de Validación con Observaciones (`HTTP 200 OK`)
```json
{
  "codigoTransaccion": "VAL-20261028-5522",
  "totalRegistros": 3,
  "registrosConformes": 1,
  "registrosRechazados": 2,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 2,
      "idCelda": "LIM-ATE-0022-L1",
      "valorIngresado": "BTS_GENERICA_CUSTOM",
      "campo": "modelo_equipo",
      "codigoError": "MSG-SIT-ERR-105",
      "mensaje": "Modelo Equipo: El valor no coincide con nuestro catálogo, por favor verifique: BTS_GENERICA_CUSTOM"
    },
    {
      "fila": 3,
      "idCelda": "LIM-MFL-0005-U1",
      "valorIngresado": "null",
      "campo": "modelo_equipo",
      "codigoError": "MSG-SIT-ERR-106",
      "mensaje": "Modelo Equipo: No se permite vaciar el modelo de equipo de la celda."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "idCelda": "LIM-SJL-0010-L1",
      "modeloEquipoPropuesto": "BBU5900_HUAWEI_V2"
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-6611",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se actualizaron 1 registros de 3 evaluados.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 1,
  "omitidos": 2,
  "timestamp": "2026-10-28T14:41:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `cell.inventory.equipment-model.updated.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.cell.equipment-model.updated",
  "source": "/inventory/cells/batch",
  "id": "evt-8844-aabb-2201",
  "time": "2026-10-28T14:41:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-6611",
    "usuario": "kparedes",
    "totalModificados": 1,
    "items": [
      {
        "idCelda": "LIM-SJL-0010-L1",
        "modeloEquipoAnterior": "BBU3900",
        "modeloEquipoNuevo": "BBU5900_HUAWEI_V2"
      }
    ]
  }
}
```

---

## 9. Modelo de Datos DDL Aurora PostgreSQL

```sql
-- Catálogo maestro de modelos de equipo
CREATE TABLE IF NOT EXISTS tbl_catalogo_modelos_equipo (
    id_modelo_equipo SERIAL PRIMARY KEY,
    nombre_modelo VARCHAR(100) NOT NULL UNIQUE,
    fabricante VARCHAR(50),
    tipo_equipo VARCHAR(30),
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_cat_modelos_nombre ON tbl_catalogo_modelos_equipo (nombre_modelo);

-- Tabla principal de celdas
CREATE TABLE IF NOT EXISTS tbl_celdas (
    id_celda VARCHAR(50) PRIMARY KEY,
    codigo_sitio VARCHAR(20) NOT NULL,
    tecnologia VARCHAR(20) NOT NULL,
    modelo_equipo VARCHAR(100) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_celdas_modelo_equipo ON tbl_celdas (modelo_equipo);

-- Tabla de auditoría
CREATE TABLE IF NOT EXISTS tbl_auditoria_celdas (
    id_auditoria BIGSERIAL PRIMARY KEY,
    id_celda VARCHAR(50) NOT NULL,
    campo_modificado VARCHAR(50) NOT NULL,
    valor_anterior TEXT,
    valor_nuevo TEXT,
    codigo_operacion VARCHAR(50) NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_auditoria_celdas_op ON tbl_auditoria_celdas (codigo_operacion);
```

---

## 10. Diagrama de Secuencia E2E de Procesamiento

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario Operativo
    participant UI as Portal Web (S3/CloudFront)
    participant ALB as ALB / Ingress
    participant API as ms-cell-inventory (ECS)
    participant DB as Aurora PostgreSQL
    participant KFK as Apache Kafka MSK

    User->>UI: Carga archivo CSV con Modelo de Equipo
    UI->>ALB: POST /api/v1/celdas/masivo/modelo-equipo/validar
    ALB->>API: Enruta request multipart
    API->>API: Parsea CSV (RFC 4180) y valida no vaciado
    API->>DB: Consulta catálogo de equipos y celdas existentes
    DB-->>API: Retorna celdas y modelos homologados activos
    API->>API: Cruza valores, evalúa RN-SIT-145 y RN-SIT-146
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar Carga"
    UI->>ALB: POST /api/v1/celdas/masivo/modelo-equipo/ejecutar
    ALB->>API: Ejecuta carga
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch UPDATE tbl_celdas SET modelo_equipo = ? WHERE id_celda = ?
    API->>DB: Batch INSERT INTO tbl_auditoria_celdas (...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento cell.inventory.equipment-model.updated.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado ACTUALIZADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos para endpoints `/validar` y `/ejecutar`.
* Catálogo de modelos de equipo homologados poblado y verificado en base de datos.
* Esquema CloudEvents v1.0 aprobado para auditoría de hardware de red.

### Definition of Done (DoD)
* Pruebas unitarias de validación contra catálogo de equipos y rechazo de `"null"` con cobertura >= 85%.
* Verificación de aislamiento estricto de RF: Cero invocaciones a librerías de balance PIRE.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Métricas Micrometer de ejecución batch integradas en CloudWatch.
