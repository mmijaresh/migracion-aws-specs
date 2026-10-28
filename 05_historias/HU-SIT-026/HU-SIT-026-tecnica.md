---
id: HU-SIT-026
title: "Especificación Técnica: Carga Masiva: Edición Segmentada de Tecnología y Controlador de Red en Celdas"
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
  - RN-SIT-137
  - RN-SIT-138
  - RN-SIT-139
status: Validado_Funcional
priority: High
---

# Especificación Técnica: Carga Masiva - Edición Segmentada de Tecnología y Controlador de Red en Celdas

## 1. Alcance General y Contexto Arquitectural

La presente especificación técnica norma el diseño e implementación backend y de integración para la opción *"Editar celdas: Tecnología y Controlador"* del microservicio `ms-cell-inventory`.

### 1.1 Principios Arquitecturales
* **Validación Contra Catálogos Maestros (`RN-SIT-137`):** Comprobación referencial de la columna `Tecnología` contra la tabla maestra `tbl_catalogo_tecnologias` y de la columna `Controlador` contra `tbl_catalogo_controladores`.
* **Desacoplamiento Técnico As-Is:** No se exige coherencia tecnológica entre el controlador y la generación de red asignada, ni se valida la preexistencia de campos mandatorios por tecnología (como Sector Lógico o identificador EUTRAN).
* **Integridad y Prohibición de Vaciado en Tecnología (`RN-SIT-138`):** Toda celda requiere obligatoriamente una tecnología; el envío del literal `"null"` o vaciado deliberado se rechaza con `MSG-SIT-ERR-100`.
* **Vaciado Condicional en Controlador (`RN-SIT-139`):** El envío de `"null"` en el campo Controlador está plenamente admitido para admitir arquitecturas de control distribuido (eNodeB / gNodeB).
* **Aislamiento Total de Ingeniería RF:** Cero llamadas o invocaciones a librerías de balance de enlace o recálculo de PIRE.

---

## 2. Componentes e Infraestructura Cloud AWS Target

| Componente | Servicio AWS Target | Responsabilidad Técnica |
| :--- | :--- | :--- |
| **Frontend SPA** | Amazon CloudFront + S3 | Interfaz de usuario en Angular/React con subida de archivo CSV y pre-validación sintáctica. |
| **Ingress / Balanceo** | AWS Application Load Balancer (ALB) | Terminación TLS 1.3, validación de token JWT y enrutamiento hacia contenedores ECS. |
| **Microservicio** | Amazon ECS Fargate (Java 21 / Spring Boot 3.3.x) | `ms-cell-inventory`: Parsing RFC 4180, validaciones batch contra BD Aurora y JDBC Batching. |
| **Base de Datos** | Amazon Aurora PostgreSQL Serverless v2 | Tablas `tbl_celdas`, `tbl_catalogo_tecnologias`, `tbl_catalogo_controladores` y auditoría. |
| **Broker de Mensajería** | Amazon Managed Streaming for Apache Kafka (MSK) | Emisión del evento CloudEvents `cell.inventory.tech-controller.updated.v1`. |
| **Observabilidad** | AWS CloudWatch + AWS X-Ray | Recolección de logs estructurados JSON, métricas Micrometer y trazas distribuidas. |

---

## 3. Estrategias de Resiliencia, Fallback y Manejo de Errores

* **Procesamiento de Validación Aislado (`/validar`):** Se realiza en memoria sin abrir transacciones de escritura. Permite identificar de antemano todas las filas con celdas inexistentes (`MSG-SIT-ERR-078`), tecnologías no homologadas (`MSG-SIT-ERR-098`), controladores inválidos (`MSG-SIT-ERR-099`) o violaciones de vaciado (`MSG-SIT-ERR-100`).
* **Ejecución Parcial y Tolerante (`/ejecutar`):** Solo las filas que superan la validación (`OK`) entran al lote de persistencia. Los registros observados son excluidos sin bloquear la actualización de los registros conformes.
* **Transaccionalidad por Lotes (JDBC Batching):** Las actualizaciones se ejecutan en bloques de 500 registros con `rewriteBatchedStatements=true` bajo aislamiento `READ_COMMITTED`.
* **Manejo de Errores Global (`@ControllerAdvice`):** Captura de excepciones `ConstraintViolationException`, `DataAccessException` y errores de parsing, retornando respuestas estructuradas bajo RFC 7807 (`ProblemDetail`).

---

## 4. Narrativa de Proceso Técnico de Ejecución

1. **Recepción del Request:** El cliente envía el archivo CSV a través de `multipart/form-data` al endpoint `/validar`.
2. **Parsing Stream CSV:** Se parsea el contenido con Apache Commons CSV validando las cabeceras requeridas (`Celda`, `Tecnología`, `Controlador`).
3. **Carga en Memoria de Catálogos:** Se consultan en caché distribuida (Redis / ElastiCache) o lectura directa a Aurora los catálogos activos de tecnologías y controladores.
4. **Validación Existencial de Celdas:** Se ejecuta una consulta masiva `SELECT id_celda, tecnologia, controlador_red FROM tbl_celdas WHERE id_celda IN (...)`.
5. **Evaluación de Reglas de Negocio:**
   - Comprobación de no nulidad en tecnología (`RN-SIT-138`).
   - Comprobación de existencia de tecnología en catálogo (`RN-SIT-137`).
   - Comprobación de existencia de controlador en catálogo o valor `"null"` (`RN-SIT-137`, `RN-SIT-139`).
   - Evaluación de coincidencia total sin cambios (`RN-SIT-105`).
6. **Retorno de Pre-visualización:** El backend responde con el DTO `ResumenValidacionDTO` conteniendo las listas de filas válidas y observadas.
7. **Invocación de Confirmación (`/ejecutar`):** El usuario confirma la operación enviando el identificador del lote validado o el archivo verificado.
8. **Batch Update y Auditoría:**
   - Se ejecuta el `UPDATE` batch sobre `tbl_celdas`.
   - Se insertan las filas correspondientes en `tbl_auditoria_celdas`.
9. **Publicación Asíncrona:** Se envía el evento consolidado al clúster de Kafka MSK.

---

## 5. Definición de Endpoints y Parámetros de Request

### 5.1 Endpoint de Validación
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/tecnologia-controlador/validar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo binario CSV.

### 5.2 Endpoint de Ejecución
* **Método:** `POST`
* **Ruta:** `/api/v1/celdas/masivo/tecnologia-controlador/ejecutar`
* **Content-Type:** `multipart/form-data`
* **Headers:**
  - `Authorization: Bearer <JWT>`
  - `X-Correlation-Id: <UUID>`
* **Parámetros Form-Data:**
  - `file`: Archivo binario CSV validado.

---

## 6. Parámetros de Response y Códigos HTTP

| Código HTTP | Escenario Técnico | Contenido / Payload de Retorno |
| :--- | :--- | :--- |
| **`200 OK`** | Validación completada o ejecución exitosa. | JSON `ResumenValidacionDTO` o `ResumenEjecucionDTO`. |
| **`400 Bad Request`** | Archivo no adjunto, formato corrupto o cabeceras faltantes. | `ProblemDetail` con código `INVALID_CSV_STRUCTURE`. |
| **`401 Unauthorized`** | Token JWT no enviado, inválido o expirado. | Cabecera `WWW-Authenticate` con detalle del error. |
| **`403 Forbidden`** | Usuario sin scope `sites:cells:write`. | `ProblemDetail` con código `ACCESS_DENIED`. |
| **`422 Unprocessable`** | Todo el lote posee errores bloqueantes. | `ProblemDetail` con detalle de filas observadas. |
| **`500 Internal Error`** | Falla imprevista en Aurora PostgreSQL o Kafka. | `ProblemDetail` con `traceId` para trazabilidad CloudWatch. |

---

## 7. Ejemplos de Payloads JSON

### 7.1 Respuesta de Validación con Observaciones (`HTTP 200 OK`)
```json
{
  "codigoTransaccion": "VAL-20261028-4412",
  "totalRegistros": 4,
  "registrosConformes": 2,
  "registrosRechazados": 2,
  "puedeEjecutar": true,
  "errores": [
    {
      "fila": 2,
      "idCelda": "LIM-ATE-0022-L1",
      "valorIngresado": "6G_PROT",
      "campo": "tecnologia",
      "codigoError": "MSG-SIT-ERR-098",
      "mensaje": "Tecnología: El valor no coincide con nuestro catálogo, por favor verifique: 6G_PROT"
    },
    {
      "fila": 3,
      "idCelda": "LIM-MFL-0005-U1",
      "valorIngresado": "null",
      "campo": "tecnologia",
      "codigoError": "MSG-SIT-ERR-100",
      "mensaje": "Tecnología: No se permite vaciar la tecnología de la celda."
    }
  ],
  "registrosValidos": [
    {
      "fila": 1,
      "idCelda": "LIM-SJL-0010-L1",
      "tecnologiaPropuesta": "LTE",
      "controladorPropuesto": "RNC_LIMA_02"
    },
    {
      "fila": 4,
      "idCelda": "LIM-LIN-0033-L1",
      "tecnologiaPropuesta": "LTE",
      "controladorPropuesto": null
    }
  ]
}
```

### 7.2 Respuesta de Ejecución Exitosa (`HTTP 200 OK`)
```json
{
  "codigoOperacion": "OP-MAS-20261028-8831",
  "estado": "PROCESADO",
  "mensaje": "Carga procesada exitosamente. Se actualizaron 2 registros de 4 evaluados.",
  "codigoMensaje": "MSG-SIT-SUC-011",
  "actualizados": 2,
  "omitidos": 2,
  "timestamp": "2026-10-28T14:26:00Z"
}
```

---

## 8. Eventos Kafka MSK (Arquitectura EDA)

* **Tópico:** `cell.inventory.tech-controller.updated.v1`
* **Key:** `codigo_operacion`
* **Esquema:** CloudEvents v1.0

```json
{
  "specversion": "1.0",
  "type": "pe.telefonica.sites.cell.tech-controller.updated",
  "source": "/inventory/cells/batch",
  "id": "evt-5511-ccee-9921",
  "time": "2026-10-28T14:26:00Z",
  "datacontenttype": "application/json",
  "data": {
    "codigoOperacion": "OP-MAS-20261028-8831",
    "usuario": "mrodriguez",
    "totalModificados": 2,
    "items": [
      {
        "idCelda": "LIM-SJL-0010-L1",
        "tecnologiaAnterior": "UMTS",
        "tecnologiaNueva": "LTE",
        "controladorAnterior": "RNC_LIMA_01",
        "controladorNuevo": "RNC_LIMA_02"
      },
      {
        "idCelda": "LIM-LIN-0033-L1",
        "tecnologiaAnterior": "GSM",
        "tecnologiaNueva": "LTE",
        "controladorAnterior": "BSC_LIMA_CENTRO",
        "controladorNuevo": null
      }
    ]
  }
}
```

---

## 9. Modelo de Datos DDL Aurora PostgreSQL

```sql
-- Tablas maestras de catálogos
CREATE TABLE IF NOT EXISTS tbl_catalogo_tecnologias (
    id_tecnologia SERIAL PRIMARY KEY,
    nombre_tecnologia VARCHAR(20) NOT NULL UNIQUE,
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

CREATE TABLE IF NOT EXISTS tbl_catalogo_controladores (
    id_controlador SERIAL PRIMARY KEY,
    nombre_controlador VARCHAR(50) NOT NULL UNIQUE,
    tipo_controlador VARCHAR(20),
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO'
);

-- Tabla principal de celdas
CREATE TABLE IF NOT EXISTS tbl_celdas (
    id_celda VARCHAR(50) PRIMARY KEY,
    codigo_sitio VARCHAR(20) NOT NULL,
    tecnologia VARCHAR(20) NOT NULL,
    controlador_red VARCHAR(50),
    estado VARCHAR(20) NOT NULL DEFAULT 'ACTIVO',
    usuario_creacion VARCHAR(50) NOT NULL,
    fecha_creacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    usuario_modificacion VARCHAR(50),
    fecha_modificacion TIMESTAMP WITH TIME ZONE
);

CREATE INDEX IF NOT EXISTS idx_celdas_tech_ctrl ON tbl_celdas (tecnologia, controlador_red);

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

    User->>UI: Carga archivo CSV con Tecnología y Controlador
    UI->>ALB: POST /api/v1/celdas/masivo/tecnologia-controlador/validar
    ALB->>API: Enruta request multipart
    API->>API: Parsea CSV (RFC 4180) y valida no vaciado en tecnología
    API->>DB: Consulta catálogos maestros y celdas existentes
    DB-->>API: Retorna celdas y listas de tecnologías y controladores
    API->>API: Cruza valores, evalúa RN-SIT-137, RN-SIT-138 y RN-SIT-139
    API-->>UI: Retorna JSON Resumen (conteo válidos / errores)
    UI-->>User: Despliega grilla con estados OK y ERROR y habilita "Confirmar Carga"

    User->>UI: Clic en "Confirmar Carga"
    UI->>ALB: POST /api/v1/celdas/masivo/tecnologia-controlador/ejecutar
    ALB->>API: Ejecuta carga
    API->>DB: BEGIN TRANSACTION
    API->>DB: Batch UPDATE tbl_celdas SET tecnologia = ?, controlador_red = ? WHERE id_celda = ?
    API->>DB: Batch INSERT INTO tbl_auditoria_celdas (...)
    API->>DB: COMMIT TRANSACTION
    API->>KFK: Emite evento cell.inventory.tech-controller.updated.v1
    API-->>UI: Retorna HTTP 200 OK (MSG-SIT-SUC-011)
    UI-->>User: Muestra estado ACTUALIZADO y emite Toast de confirmación
```

---

## 11. Quality Gates Técnicos (DoR / DoD) y Lineamientos CoE

### Definition of Ready (DoR)
* Contratos OpenAPI 3.0 definidos y publicados en Swagger Hub / Redoc.
* Esquemas relacionales y catálogos de tecnología y controladores validados en base de datos.
* Esquema CloudEvents v1.0 aprobado por el equipo de FastData y Gobernanza API.

### Definition of Done (DoD)
* Pruebas unitarias de validación de catálogos y rechazo de `"null"` en tecnología con cobertura >= 85%.
* Verificación de persistencia transaccional y rollback ante caídas de conexión.
* Diagrama de secuencia Mermaid E2E validado sintácticamente.
* Integración con CloudWatch Metrics y alarmas de observabilidad activas.
