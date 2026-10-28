---
id: HU-SIT-031
title: "Especificación Técnica: Carga Masiva: Baja y Eliminación Masiva de Celdas"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-107
  - RN-SIT-154
  - RN-SIT-155
  - RN-SIT-156
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Baja y Eliminación Masiva de Celdas

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Eliminar celdas"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Política de Borrado Lógico (*Soft Delete*) (`RN-SIT-156`):** Las celdas nunca son removidas físicamente (`DELETE FROM`) de Aurora PostgreSQL. Se actualiza el campo `estado = 'ELIMINADO'`, asignando `fecha_eliminacion = NOW()` y registrando el `usuario_eliminacion`. Los registros quedan excluidos de las vistas activas mediante índices parciales (`WHERE estado = 'ACTIVO'`).
* **Control RBAC de Alta Criticidad (`RN-SIT-154`):** Verificación obligatoria del scope `sites:cells:delete` en el token JWT en el gateway / filtro Spring Security `@PreAuthorize("hasAuthority('SCOPE_sites:cells:delete')")`. Denegación estricta con `HTTP 403 Forbidden` (`MSG-SIT-ERR-110`).
* **Tolerancia a Fallos y Procesamiento Parcial (`RN-SIT-155`):** El procesamiento en lote ejecuta la baja lógica exclusivamente de los registros que superaron la validación existencial (`RN-SIT-107`), descartando celdas inexistentes sin interrumpir la operación del lote.
* **Desacoplamiento Operacional de Tráfico y Averías (`RN-SIT-156`):** Cero validación cruzada con microservicios de monitoreo de tráfico o de incidencias (los cuales se gestionan a nivel del Código Único de sitio).
* **Persistencia por Lotes (JDBC Batching):** Actualización optimizada con `rewriteBatchedStatements=true` y auditoría en `tbl_auditoria_celdas`.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz web en Angular/React con subida de archivo CSV y confirmación directa. |
| **Ingress / Balanceador** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de JWT y enrutamiento hacia Fargate. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validación existencial y batch soft delete. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tabla principal `tbl_celdas` y tabla de auditoría `tbl_auditoria_celdas`. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `cell.inventory.cell.deleted.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Registro de logs estructurados JSON, métricas Micrometer y trazas distribuidas. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Validación en Memoria Aislada (`/validar`):** Evalúa el archivo CSV sin generar bloqueos en Aurora. Identifica celdas inexistentes (`MSG-SIT-ERR-078`) o códigos en blanco.
* **Ejecución Parcial Tolerante (`/ejecutar`):** Solo las celdas existentes en estado activo se procesan para baja lógica. Los registros observados son excluidos sin bloquear la eliminación del resto.
* **Optimización de Consulta Batch:** Consulta masiva `WHERE id_celda IN (...) AND estado = 'ACTIVO'` con chunks de hasta 1,000 registros para minimizar la latencia de red hacia Aurora.
* **Manejo Centralizado de Excepciones:** Respuestas bajo el estándar RFC 7807 (`ProblemDetail`) ante errores sintácticos o de integridad.

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** Se recibe el archivo CSV vía `multipart/form-data` en el endpoint `/validar`.
2. **Parsing Stream CSV:** Apache Commons CSV valida la presencia de la cabecera obligatoria `Celda`.
3. **Validación Existencial de Celdas:** Se ejecuta la consulta batch:
   ```sql
   SELECT id_celda, estado FROM tbl_celdas WHERE id_celda IN (...) AND estado = 'ACTIVO';
   ```
4. **Evaluación de Reglas de Negocio en Memoria:**
   - Celdas localizadas en estado activo se clasifican como `OK` (`RN-SIT-107`).
   - Celdas no encontradas o ya eliminadas se marcan como `ERROR` con código `MSG-SIT-ERR-078`.
5. **Retorno de Pre-visualización:** El backend responde con el DTO `ResumenValidacionDTO` conteniendo las listas de filas válidas y observadas.
6. **Invocación de Confirmación (`/ejecutar`):** Al presionar "Confirmar e importar", el cliente invoca el endpoint de ejecución.
7. **Batch Update (Soft Delete) y Auditoría:**
   - Ejecuta `UPDATE tbl_celdas SET estado = 'ELIMINADO', fecha_eliminacion = NOW(), usuario_eliminacion = ? WHERE id_celda = ?`.
   - Inserta los registros correspondientes en `tbl_auditoria_celdas` con la acción `ELIMINACION`.
8. **Emisión Kafka:** Se publica el evento consolidado a MSK con garantía `acks=all`.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/eliminar/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/eliminar/ejecutar`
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
| **`200 OK`** | Validación completada o baja masiva exitosa. | JSON `ResumenValidacionDTO` o `ResumenEjecucionDTO`. |
| **`400 Bad Request`** | Archivo no adjunto, formato corrupto o cabeceras faltantes. | `ProblemDetail` con código `INVALID_CSV_STRUCTURE`. |
| **`401 Unauthorized`** | Token JWT no enviado o expirado. | Cabecera `WWW-Authenticate`. |
| **`403 Forbidden`** | Usuario sin scope `sites:cells:delete`. | `ProblemDetail` con código `ACCESS_DENIED` (`MSG-SIT-ERR-110`). |
| **`422 Unprocessable`** | Todo el lote posee errores bloqueantes. | `ProblemDetail` con lista de errores detectados. |
| **`500 Internal Error`** | Error en base de datos Aurora o falla de broker Kafka. | `ProblemDetail` con `traceId` para CloudWatch. |

---

## 7. Ejemplos de Payloads JSON

### 7.1 Respuesta de Validación con Observaciones (`HTTP 200 OK`)
```json
{
  "codigoTransaccion": "VAL-20261028-1120",
  "totalRegistros": 3,
  "registrosConformes": 2,
  "registrosRechazados": 1,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 3,
      "idCelda": "CEL-INEXISTENTE-01",
      "codigoError": "MSG-SIT-ERR-078",
      "mensaje": "La celda 'CEL-INEXISTENTE-01' no existe en el inventario."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "idCelda": "LIM-SJL-0010-L1",
      "estadoActual": "ACTIVO"
    },
    {
      "fila": 2,
      "idCelda": "LIM-MFL-0005-U1",
      "estadoActual": "ACTIVO"
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-3390",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se eliminaron 2 celdas de 3 evaluadas.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 2,
  "omitidos": 1,
  "timestamp": "2026-10-28T15:12:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `cell.inventory.cell.deleted.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.cell.batch.deleted",
  "source": "/inventory/cells/batch",
  "id": "evt-1100-eeaa-9988",
  "time": "2026-10-28T15:12:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-3390",
    "usuario": "jgonzales",
    "totalEliminados": 2,
    "items": [
      {
        "idCelda": "LIM-SJL-0010-L1",
        "codigoSitio": "LIM-0010",
        "tecnologia": "LTE",
        "accion": "SOFT_DELETE"
      },
      {
        "idCelda": "LIM-MFL-0005-U1",
        "codigoSitio": "LIM-0005",
        "tecnologia": "UMTS",
        "accion": "SOFT_DELETE"
      }
    ]
  }
}
```

---

## 9. Modelo de Datos DDL Aurora PostgreSQL

```sql
-- Tabla principal de celdas con soporte de soft delete
CREATE TABLE IF NOT EXISTS tbl_celdas (
    id_celda VARCHAR(50) PRIMARY KEY,
    codigo_sitio VARCHAR(20) NOT NULL,
    tecnologia VARCHAR(20) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE,
    usuario_eliminacion VARCHAR(50),
    fecha_eliminacion TIMESTAMP WITH TIME ZONE
);

-- Índice parcial para optimizar búsquedas operativas de celdas activas
CREATE INDEX IF NOT EXISTS idx_celdas_activas ON tbl_celdas (id_celda) WHERE estado = 'ACTIVO';
CREATE INDEX IF NOT EXISTS idx_celdas_sitio_activo ON tbl_celdas (codigo_sitio) WHERE estado = 'ACTIVO';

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
    actor User as Usuario Operativo / Admin
    participant UI as Portal Web (S3/CloudFront)
    participant ALB as ALB / Ingress
    participant API as ms-cell-inventory (ECS)
    participant DB as Aurora PostgreSQL
    participant KFK as Apache Kafka MSK

    User->>UI: Carga archivo CSV con celdas a eliminar
    UI->>ALB: POST /api/v1/celdas/masivo/eliminar/validar
    ALB->>API: Enruta request multipart con JWT
    API->>API: Valida permiso RBAC (sites:cells:delete)
    API->>API: Parsea CSV (RFC 4180) y extrae identificadores
    API->>DB: Consulta celdas activas WHERE id_celda IN (...) AND estado = 'ACTIVO'
    DB-->>API: Retorna celdas existentes
    API->>API: Clasifica OK (existentes) y ERROR (inexistentes)
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar e importar" (Sin modales adicionales)
    UI->>ALB: POST /api/v1/celdas/masivo/eliminar/ejecutar
    ALB->>API: Ejecuta baja masiva
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch UPDATE tbl_celdas SET estado = 'ELIMINADO', fecha_eliminacion = NOW() WHERE id_celda = ?
    API->>DB: Batch INSERT INTO tbl_auditoria_celdas (campo = 'estado', valor_anterior = 'ACTIVO', valor_nuevo = 'ELIMINADO', ...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento cell.inventory.cell.deleted.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado ELIMINADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos para endpoints `/validar` y `/ejecutar`.
* Permiso RBAC `sites:cells:delete` configurado en el catálogo de seguridad y perfiles autorizados.
* Índices parciales sobre celdas activas verificados en el schema DDL de Aurora.
* Tópico Kafka y esquema CloudEvents v1.0 aprobados para la auditoría de bajas.

### Definition of Done (DoD)
* Pruebas unitarias de validación existencial y ejecución de soft delete con cobertura >= 85%.
* Verificación de persistencia de trazabilidad histórica: celda mantiene integridad en auditoría.
* Verificación de independencia: cero dependencias síncronas contra módulos de tráfico o tickets.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Métricas Micrometer de ejecución batch integradas en CloudWatch.
