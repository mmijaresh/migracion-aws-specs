---
id: HU-SIT-027
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE"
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
  - RN-SIT-140
  - RN-SIT-141
  - RN-SIT-142
  - RN-SIT-143
  - RN-SIT-144
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Edición Segmentada de Identificadores de Red y Potencia con Recálculo de PIRE

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Editar celdas: Lac Tac, eNodeB y potencia"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Validación de Rangos Numéricos:** Soporte para valores positivos y negativos en LAC/TAC dentro de `[-9999.99 a 9999.99]` (`RN-SIT-140`) y en Potencia de transmisión en dBm dentro de `[-999.99 a 999.99]` (`RN-SIT-141`).
* **Flexibilidad de Formato eNodeB:** Cadenas numéricas o alfanuméricas de hasta 50 caracteres (`RN-SIT-142`).
* **Protección de Integridad LTE:** Bloqueo de vaciado o envío de `"null"` en eNodeB si la celda es de tecnología LTE (`RN-SIT-144`).
* **Cálculo Matemático Síncrono de PIRE:** Recálculo exacto del balance de enlace en dBm mediante:
  $$\text{PIRE} = \text{potencia} + \text{ganancia\_antena} - \text{perdida\_conector}$$
  garantizando consistencia electromagnética inmediata en `tbl_celdas` (`RN-SIT-143`).
* **Persistencia Transaccional por Lotes (JDBC Batching):** Actualización optimizada con `rewriteBatchedStatements=true` y auditoría en `tbl_auditoria_celdas`.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz web en Angular/React con subida de archivo CSV y validación visual de rangos. |
| **Ingress / Balanceador** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de JWT y enrutamiento hacia Fargate. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validación de tolerancias, motor de cálculo de PIRE y JDBC Batching. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tabla principal `tbl_celdas` y tabla de auditoría `tbl_auditoria_celdas`. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `cell.inventory.rf-parameters.updated.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Registro de trazas de cálculo numérico, logs JSON y métricas de latencia batch. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Validación Previa en Memoria (`/validar`):** Evalúa el archivo CSV sin bloquear tablas en Aurora. Detecta celdas inexistentes (`MSG-SIT-ERR-078`), valores fuera de rango en LAC/TAC (`MSG-SIT-ERR-101`), potencia fuera de tolerancia (`MSG-SIT-ERR-102`) y vaciados indebidos de eNodeB en LTE (`MSG-SIT-ERR-104`).
* **Ejecución Parcial Tolerante (`/ejecutar`):** Solo las filas conformes (`OK`) se actualizan en base de datos. Las filas observadas se omiten sin cancelar la actualización del resto del lote.
* **Consistencia Numérica en Balances de Enlace:** En caso de que la celda carezca de `ganancia_antena` o `perdida_conector` (nulos en BD), el cálculo matemático asume 0.0 para pérdidas y preserva el PIRE anterior o genera advertencia no bloqueante.
* **Manejo Centralizado de Excepciones:** Respuestas bajo el estándar RFC 7807 (`ProblemDetail`) ante errores de parsing o validación de tipos.

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** Se recibe el archivo CSV vía `multipart/form-data` en el endpoint `/validar`.
2. **Parsing Stream CSV:** Apache Commons CSV valida cabeceras obligatorias (`Celda`, `Lac Tac`, `Enode B`, `Potencia`).
3. **Consulta Batch de Celdas:** Se consultan en Aurora las celdas coincidentes:
   ```sql
   SELECT id_celda, tecnologia, ganancia_antena, perdida_conector, lac_tac, enodeb, potencia, pire 
   FROM tbl_celdas WHERE id_celda IN (...);
   ```
4. **Validación de Reglas de Negocio:**
   - Comprueba existencia de celdas (`RN-SIT-107`).
   - Valida rango numérico de LAC/TAC `[-9999.99 a 9999.99]` (`RN-SIT-140`).
   - Si la celda es LTE y se envió `"null"` en eNodeB, marca error `MSG-SIT-ERR-104` (`RN-SIT-144`).
   - Valida rango numérico de Potencia `[-999.99 a 999.99]` dBm (`RN-SIT-141`).
5. **Retorno de Pre-visualización:** El backend genera el DTO `ResumenValidacionDTO` con conteos y detalle de filas.
6. **Invocación de Confirmación (`/ejecutar`):** Al presionar "Confirmar Carga", el cliente invoca el endpoint de ejecución.
7. **Recálculo de PIRE y Batch Update:**
   - Si se informa `potencia`, calcula: $\text{PIRE} = \text{potencia} + \text{ganancia\_antena} - \text{perdida\_conector}$.
   - Ejecuta `UPDATE tbl_celdas SET lac_tac = ?, enodeb = ?, potencia = ?, pire = ?, fecha_modificacion = NOW() WHERE id_celda = ?`.
   - Inserta los registros correspondientes en `tbl_auditoria_celdas`.
8. **Emisión Kafka:** Se publica el evento consolidado a MSK con garantía `acks=all`.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/lac-tac-enodeb-potencia/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/lac-tac-enodeb-potencia/ejecutar`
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
| **`400 Bad Request`** | Formato de archivo inválido, cabeceras faltantes o tipos numéricos corruptos. | `ProblemDetail` con código `INVALID_CSV_DATA`. |
| **`401 Unauthorized`** | Token JWT no enviado o expirado. | Cabecera `WWW-Authenticate`. |
| **`403 Forbidden`** | Usuario sin scope `sites:cells:write`. | `ProblemDetail` con código `ACCESS_DENIED`. |
| **`422 Unprocessable`** | Lote completamente inválido por violaciones de rangos. | `ProblemDetail` con lista de errores detectados. |
| **`500 Internal Error`** | Error en base de datos Aurora o falla de broker Kafka. | `ProblemDetail` con `traceId` para CloudWatch. |

---

## 7. Ejemplos de Payloads JSON

### 7.1 Respuesta de Validación con Observaciones (`HTTP 200 OK`)
```json
{
  "codigoTransaccion": "VAL-20261028-3388",
  "totalRegistros": 3,
  "registrosConformes": 1,
  "registrosRechazados": 2,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 2,
      "idCelda": "LIM-ATE-0020-L1",
      "valorIngresado": "15000.50",
      "campo": "lac_tac",
      "codigoError": "MSG-SIT-ERR-101",
      "mensaje": "LAC/TAC: Valor fuera de rango permitido (-9999.99 a 9999.99): 15000.50"
    },
    {
      "fila": 3,
      "idCelda": "LIM-LIN-0012-L1",
      "valorIngresado": "null",
      "campo": "enodeb",
      "codigoError": "MSG-SIT-ERR-104",
      "mensaje": "Enode B: No se permite vaciar el identificador eNodeB para celdas de tecnología LTE."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "idCelda": "LIM-SJL-0015-L1",
      "lacTacPropuesto": 4501.00,
      "enodebPropuesto": "ENB_SJL_01",
      "potenciaPropuesta": 43.00,
      "pireProyectado": 60.00
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-9912",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se actualizaron 1 registros de 3 evaluados.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 1,
  "omitidos": 2,
  "timestamp": "2026-10-28T14:32:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `cell.inventory.rf-parameters.updated.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.cell.rf-parameters.updated",
  "source": "/inventory/cells/batch",
  "id": "evt-7731-ffaa-3319",
  "time": "2026-10-28T14:32:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-9912",
    "usuario": "cvallejo",
    "totalModificados": 1,
    "items": [
      {
        "idCelda": "LIM-SJL-0015-L1",
        "lacTacAnterior": 4500.00,
        "lacTacNuevo": 4501.00,
        "enodebAnterior": "ENB_SJL_OLD",
        "enodebNuevo": "ENB_SJL_01",
        "potenciaAnterior": 40.00,
        "potenciaNueva": 43.00,
        "pireAnterior": 57.00,
        "pireNuevo": 60.00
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
    lac_tac NUMERIC(7,2),
    enodeb VARCHAR(50),
    potencia NUMERIC(5,2),
    ganancia_antena NUMERIC(5,2) DEFAULT 0.00,
    perdida_conector NUMERIC(5,2) DEFAULT 0.00,
    pire NUMERIC(6,2),
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_celdas_lac_tac ON tbl_celdas (lac_tac);
CREATE INDEX IF NOT EXISTS idx_celdas_enodeb ON tbl_celdas (enodeb);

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

    User->>UI: Carga archivo CSV con LAC/TAC, eNodeB y Potencia
    UI->>ALB: POST /api/v1/celdas/masivo/lac-tac-enodeb-potencia/validar
    ALB->>API: Enruta request multipart
    API->>API: Parsea CSV (RFC 4180) y valida rangos numéricos
    API->>DB: Consulta celdas existentes, tecnología y parámetros RF
    DB-->>API: Retorna celdas, tecnología, ganancia y pérdida
    API->>API: Valida no vaciado de eNodeB en LTE y calcula PIRE proyectado
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar Carga"
    UI->>ALB: POST /api/v1/celdas/masivo/lac-tac-enodeb-potencia/ejecutar
    ALB->>API: Ejecuta carga
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch UPDATE tbl_celdas SET lac_tac = ?, enodeb = ?, potencia = ?, pire = ? WHERE id_celda = ?
    API->>DB: Batch INSERT INTO tbl_auditoria_celdas (...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento cell.inventory.rf-parameters.updated.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado ACTUALIZADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos para endpoints `/validar` y `/ejecutar`.
* Validación de tolerancias numéricas y algoritmo de recálculo de PIRE homologado por Ingeniería RF.
* Esquema CloudEvents v1.0 aprobado para auditoría de parámetros electromagnéticos.

### Definition of Done (DoD)
* Pruebas unitarias de cálculo de PIRE y validación de rangos numéricos con cobertura >= 85%.
* Verificación de persistencia transaccional JDBC Batch y rollback ante caídas de BD.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Métricas Micrometer de recálculo de PIRE integradas en CloudWatch.
