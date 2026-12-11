---
id: HU-SIT-029
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Canalización Radio (ARFCN) en Celdas"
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
  - RN-SIT-148
  - RN-SIT-149
  - RN-SIT-150
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Edición Segmentada de Canalización Radio (ARFCN) en Celdas

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Editar celdas: ARFCN"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Validación de Longitud Máxima Permisiva (`RN-SIT-148`):** Comprobación de que la cadena del campo `ARFCN` no supere los 200 caracteres de longitud (`VARCHAR(200)`). Se admite cualquier tipo de carácter alfanumérico, numérico o delimitador sin forzar parseo numérico estricto.
* **Desacoplamiento Frente a la Banda de Frecuencia (`RN-SIT-148`, `RN-SIT-150`):** No se realiza validación cruzada matemática ni correspondencia de frecuencias contra la banda activa de la celda.
* **Política de Vaciado Condicional (`RN-SIT-149`):** El envío del valor literal `"null"` se interpreta como instrucción explícita para asignar `NULL` en base de datos.
* **Aislamiento Total de Ingeniería RF (`RN-SIT-150`):** Cero invocaciones a algoritmos de balance de enlace, potencias o recálculo de PIRE.
* **Persistencia por Lotes (JDBC Batching):** Actualización optimizada con `rewriteBatchedStatements=true` y auditoría en `tbl_auditoria_celdas`.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz web en Angular/React con subida de archivo CSV y pre-validación de longitud. |
| **Ingress / Balanceador** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de JWT y enrutamiento hacia Fargate. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validación de tamaño de cadena y JDBC Batching. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tabla principal `tbl_celdas` y tabla de auditoría `tbl_auditoria_celdas`. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `cell.inventory.arfcn.updated.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Registro de logs estructurados JSON, métricas Micrometer y trazas distribuidas. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Validación en Memoria Aislada (`/validar`):** Evalúa el archivo CSV sin generar bloqueos en Aurora. Identifica celdas inexistentes (`MSG-SIT-ERR-078`) y cadenas de ARFCN que excedan los 200 caracteres (`MSG-SIT-ERR-107`).
* **Ejecución Parcial Tolerante (`/ejecutar`):** Solo las filas que superan la validación (`OK`) se actualizan en base de datos. Los registros observados son excluidos sin bloquear la actualización de los registros conformes.
* **Optimización de Consulta Batch:** Consulta masiva `WHERE id_celda IN (...)` con chunks de hasta 1,000 registros para minimizar la latencia de red hacia Aurora.
* **Manejo Centralizado de Excepciones:** Respuestas bajo el estándar RFC 7807 (`ProblemDetail`) ante errores sintácticos o de integridad.

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** Se recibe el archivo CSV vía `multipart/form-data` en el endpoint `/validar`.
2. **Parsing Stream CSV:** Apache Commons CSV valida cabeceras requeridas (`Celda`, `ARFCN`).
3. **Validación Sintáctica de Longitud:** Se comprueba que cada valor no nulo cumpla `length <= 200`.
4. **Validación Existencial de Celdas:** Se ejecuta la consulta batch:
   ```sql
   SELECT id_celda, arfcn FROM tbl_celdas WHERE id_celda IN (...);
   ```
5. **Evaluación de Reglas de Negocio:**
   - Comprueba existencia de celdas (`RN-SIT-107`).
   - Si la cadena supera 200 caracteres, asigna código `MSG-SIT-ERR-107` (`RN-SIT-148`).
   - Evalúa tratamiento de `"null"` como vaciado (`RN-SIT-149`).
   - Evalúa coincidencia idéntica sin cambios (`RN-SIT-105`).
6. **Retorno de Pre-visualización:** El backend responde con el DTO `ResumenValidacionDTO` conteniendo las listas de filas válidas y observadas.
7. **Invocación de Confirmación (`/ejecutar`):** Al presionar "Confirmar Carga", el cliente invoca el endpoint de ejecución.
8. **Batch Update y Auditoría:**
   - Ejecuta `UPDATE tbl_celdas SET arfcn = ?, fecha_modificacion = NOW() WHERE id_celda = ?`.
   - Inserta los registros correspondientes en `tbl_auditoria_celdas`.
9. **Emisión Kafka:** Se publica el evento consolidado a MSK con garantía `acks=all`.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/arfcn/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/arfcn/ejecutar`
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
  "codigoTransaccion": "VAL-20261028-7711",
  "totalRegistros": 3,
  "registrosConformes": 2,
  "registrosRechazados": 1,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 2,
      "idCelda": "LIM-ATE-0022-L1",
      "valorIngresado": "CANAL_RADIO_ARFCN_SUPER_EXTENSO_LURIGANCHO_NORTE_SECTOR_01_FRECUENCIA_PRIMARIA_SECUNDARIA_TERCIARIA_1234567890_ABCDEFGHIJKLM_NOPQRSTUVWXYZ_AAAABBBBCCCCDDDDEEEEFFFFGGGGHHHHIIIIJJJJKKKKLLLLMMMMNNNNOOOOPPPPQQQQ",
      "campo": "arfcn",
      "codigoError": "MSG-SIT-ERR-107",
      "mensaje": "ARFCN: Longitud excedida (máx. 200 caracteres): CANAL_RADIO_ARFCN_SUPER_EXTENSO..."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "idCelda": "LIM-SJL-0010-L1",
      "arfcnPropuesto": "1850;1875;EARFCN_1200"
    },
    {
      "fila": 3,
      "idCelda": "LIM-MFL-0005-U1",
      "arfcnPropuesto": null
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-8819",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se actualizaron 2 registros de 3 evaluados.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 2,
  "omitidos": 1,
  "timestamp": "2026-10-28T14:51:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `cell.inventory.arfcn.updated.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.cell.arfcn.updated",
  "source": "/inventory/cells/batch",
  "id": "evt-9911-ddcc-3321",
  "time": "2026-10-28T14:51:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-8819",
    "usuario": "jgonzales",
    "totalModificados": 2,
    "items": [
      {
        "idCelda": "LIM-SJL-0010-L1",
        "arfcnAnterior": "1800",
        "arfcnNuevo": "1850;1875;EARFCN_1200"
      },
      {
        "idCelda": "LIM-MFL-0005-U1",
        "arfcnAnterior": "UARFCN_10562",
        "arfcnNuevo": null
      }
    ]
  }
}
```

---

## 9. Modelo de Datos DDL Aurora PostgreSQL

```sql
-- Tabla principal de celdas
CREATE TABLE IF NOT EXISTS tbl_celdas (
    id_celda VARCHAR(50) PRIMARY KEY,
    codigo_sitio VARCHAR(20) NOT NULL,
    tecnologia VARCHAR(20) NOT NULL,
    arfcn VARCHAR(200),
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_celdas_arfcn ON tbl_celdas (arfcn);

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

    User->>UI: Carga archivo CSV con ARFCN
    UI->>ALB: POST /api/v1/celdas/masivo/arfcn/validar
    ALB->>API: Enruta request multipart
    API->>API: Parsea CSV (RFC 4180) y valida longitud <= 200
    API->>DB: Consulta celdas existentes en inventario
    DB-->>API: Retorna celdas y ARFCN actual
    API->>API: Evalúa RN-SIT-148 y RN-SIT-149 ("null" -> vaciado)
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar Carga"
    UI->>ALB: POST /api/v1/celdas/masivo/arfcn/ejecutar
    ALB->>API: Ejecuta carga
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch UPDATE tbl_celdas SET arfcn = ? WHERE id_celda = ?
    API->>DB: Batch INSERT INTO tbl_auditoria_celdas (...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento cell.inventory.arfcn.updated.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado ACTUALIZADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos para endpoints `/validar` y `/ejecutar`.
* Columna `arfcn` de tipo `VARCHAR(200)` definida e indexada en base de datos.
* Esquema CloudEvents v1.0 aprobado para auditoría de canalización radio.

### Definition of Done (DoD)
* Pruebas unitarias de validación de longitud (límite de 200 caracteres) y vaciado condicional con cobertura >= 85%.
* Verificación de aislamiento estricto de RF: Cero invocaciones a librerías de balance PIRE.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Métricas Micrometer de ejecución batch integradas en CloudWatch.
