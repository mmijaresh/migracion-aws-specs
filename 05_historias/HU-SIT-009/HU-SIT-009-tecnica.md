---
id: HU-SIT-009
title: "Especificación Técnica: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue"
domain: sites_inventory
service: ms-sites-inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-009 -- Especificación Técnica: Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot 3), Frontend (Angular 17+), Ingenieros de Despliegue, Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sites-inventory` (Spring Boot 3.3.x / Java 21 LTS / Amazon Corretto)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de roles RBAC en alineación con los permisos de actualización masiva de ciclo de vida de despliegue, puesta en servicio y proyectos truncos de Sites Inventory. Resto de secciones preservadas íntegramente.

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Conexión e Infraestructura](#2-datos-de-conexión-e-infraestructura)
- [3. Tabla de Errores de Conectividad y Resiliencia](#3-tabla-de-errores-de-conectividad-y-resiliencia)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Event-Driven Architecture (Kafka)](#8-matriz-de-mapeo-y-event-driven-architecture-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)](#9-modelo-de-datos-y-persistencia-aurora-postgresql-ddl--erd)
- [10. Diagrama de Secuencia E2E (Mermaid)](#10-diagrama-de-secuencia-e2e-mermaid)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Esta especificación técnica diseña la arquitectura, contratos OpenAPI, componentes Spring Boot 3 y persistencia en Amazon Aurora PostgreSQL para soportar la actualización masiva de la casuística **"Leyenda de estación"** en `ms-sites-inventory`:
* **Validación de precondiciones topológicas de red:** Verificación de existencia de al menos una estación celular física activa (EBC o HBTS) asociada al sitio (`RN-SIT-056`).
* **Consistencia de ciclo de vida de despliegue:** Puesta en Servicio (PES) obligatoria y exclusión de trunco para `Finalizado Implementación` (`RN-SIT-057`), y fecha trunco obligatoria con exclusión de PES y bajas previas para estados `Trunco` (`RN-SIT-058`, `RN-SIT-059`).
* **Protección de estados preliminares:** Prohibición de fechas terminales en fases en curso (`RN-SIT-060`).
* **Integración con inspecciones técnicas:** Registro sincronizado en la bitácora técnica de inspecciones (`RN-SIT-047`, `RN-SIT-061`).
* **Control RBAC y auditoría transaccional:** Verificación del rol `Despliegue` (`RN-SIT-005`), procesamiento en chunks de 100 registros tolerante a fallos (`RN-SIT-035`) y traza inmutable bajo el canal `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-062`).

---

## 2. Datos de Conexión e Infraestructura

### 2.1 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Parámetro | Configuración / Valor |
| :--- | :--- |
| **Motor de Base de Datos** | PostgreSQL 16 (Amazon Aurora Serverless v2 Multi-AZ) |
| **Endpoint Writer** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |
| **Aislamiento Transaccional** | `READ_COMMITTED` con procesamiento por bloques (`hibernate.jdbc.batch_size: 100`) |
| **Pool de Conexiones** | HikariCP (`maximum-pool-size: 35`, `minimum-idle: 10`, `connection-timeout: 30000`) |

### 2.2 Caché de Estados de Despliegue (Amazon ElastiCache Redis)
* **Cluster:** `redis-sitios-catalogos-prod.cache.amazonaws.com:6379`
* **Propósito:** Almacenamiento en memoria de la lista de estados de requerimiento de alta (`Finalizado Implementación`, `Trunco Implementación`, etc.) y tipos de inspección técnica homologados para validación en tiempo de ejecución.

### 2.3 Event Streaming Asíncrono (Amazon Managed Streaming for Apache Kafka - MSK)
* **Cluster:** `msk-sitios-prod.kafka.us-east-1.amazonaws.com:9092`
* **Tópico Kafka:** `telecom.sites.despliegue.eventos.v1`
* **Evento Emitido:** `ImportacionMasivaEstacionCompletadaEvent`
* **Propósito:** Notificar a sistemas de Operaciones y Mantenimiento (O&M), supervisión NOC y tableros de cobertura comercial sobre la puesta en servicio o cancelación de proyectos.

---

## 3. Tabla de Errores de Conectividad y Resiliencia

| Código Error | Causa / Origen | Impacto en la Operación | Mitigación / Estrategia de Resiliencia |
| :--- | :--- | :--- | :--- |
| **`DB-CONN-TIMEOUT`** | Saturación en pool HikariCP en guardado masivo | Falla de conexión a base de datos | Reintentos exponenciales con Spring Retry (3x con backoff 500ms). Si persiste, rollback del chunk y error 503. |
| **`AUDIT-LOG-FAIL`** | Falla al insertar en bitácora histórica | Violación de integridad transaccional | Rollback atómico de la transacción del registro según `RN-SIT-036` y reporte de `MSG-SIT-ERR-013`. |
| **`NO-CELLULAR-STATION`** | El sitio no registra estaciones físicas activas | Incumplimiento de precondición | Marcación de fila como `ERROR` en Paso 2 con `MSG-SIT-ERR-050`. |
| **`LIFECYCLE-INCONSISTENCY`** | Incoherencia entre estado y fechas PES / Trunco | Inconsistencia de ciclo de vida | Marcación de fila como `ERROR` en Paso 2 con `MSG-SIT-ERR-051` a `060`. |
| **`INSPECTION-DATE-INVALID`** | Fecha de inspección futura o $< 1990$ | Fecha inválida | Marcación de fila como `ERROR` con `MSG-SIT-ERR-058` o `MSG-SIT-ERR-040`. |
| **`RBAC-FORBIDDEN`** | Usuario sin rol `Despliegue` intenta validar/ejecutar | Intento no autorizado | Rechazo inmediato con HTTP 403 Forbidden (`MSG-SIT-ERR-009`). |

---

## 4. Narrativa Técnica del Proceso

1. **Filtro de Seguridad y Control RBAC (`RN-SIT-005`):**
   - El interceptor `DeploymentSecurityInterceptor` extrae los claims del JWT y valida que el usuario posea el rol `DESPLIEGUE` (o `ADMINISTRADOR`). De carecer de él, interrumpe el flujo con `HTTP 403 Forbidden` (`MSG-SIT-ERR-009`).
2. **Validación Sintáctica y Semántica en Paso 2:**
   - El componente `StationImportValidationEngine` procesa el stream del archivo (`.xlsx` o `.csv`):
     - **Existencia y Precondición Celular (`RN-SIT-032`, `RN-SIT-056`):** Consulta la base de datos para verificar que el Código Único exista en inventario activo y que registre al menos una estación activa en `estaciones_celulares` (`count > 0`). Si no registra estaciones, emite `MSG-SIT-ERR-050`.
     - **Validación de Estado Finalizado (`RN-SIT-057`):** Si `estado = 'Finalizado Implementación'`, comprueba que `fechaPes` no sea nula y cumpla formato `DD/MM/YYYY` $\ge 01/01/1990$ (`MSG-SIT-ERR-051`, `057`), y que `fechaTrunco` venga vacía tanto en archivo como en la base de datos (`MSG-SIT-ERR-052`, `054`).
     - **Validación de Estado Trunco (`RN-SIT-058`, `RN-SIT-059`):** Si `estado` es Trunco, comprueba que `fechaTrunco` no sea nula (`MSG-SIT-ERR-056`), que `fechaPes` venga vacía en archivo (`MSG-SIT-ERR-052`), que el sitio no registre fecha PES previa en BD (`MSG-SIT-ERR-053`) y que el sitio no posea fecha de baja global previa (`MSG-SIT-ERR-055`).
     - **Validación de Estados en Curso (`RN-SIT-060`):** Si el estado corresponde a etapas iniciales o intermedias, verifica que `fechaPes` y `fechaTrunco` se encuentren vacías (`MSG-SIT-ERR-060`).
     - **Inspección Técnica (`RN-SIT-061`, `RN-SIT-046`):** Valida que el `tipoInspeccion` pertenezca al catálogo (`Gabinete`, `Campo`, `MSG-SIT-ERR-059`) y que `fechaInspeccion` sea una fecha válida entre `01/01/1990` y `current_date` (`MSG-SIT-ERR-058`).
   - Los resultados preliminares se almacenan en `sitio_importacion_filas` bajo `sessionImportId`.
3. **Persistencia Parcial Segura en Paso 3 (`RN-SIT-035`):**
   - Al recibir la confirmación con `sessionImportId`, recupera **exclusivamente las filas con estado OK**.
   - Procesa en chunks de 100 registros:
     - Actualiza `sitio_despliegue_hitos` (estado de requerimiento, fecha PES y fecha trunco).
     - Si el estado es `Finalizado Implementación`, actualiza la operatividad en `sitios` a `Operativo` (1). Si es Trunco, a `Inoperativo` (0).
     - Inserta una fila en `sitios_inspecciones` con `fuente = 'actualizacion_masiva_codigos_unicos'` (`RN-SIT-047`).
     - Inserta los registros comparativos en `sitios_auditoria_log` con origen `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`, `RN-SIT-062`).
4. **Publicación Asíncrona en Kafka y Respuesta:**
   - Publica el evento `ImportacionMasivaEstacionCompletadaEvent` en Kafka MSK.
   - Retorna `200 OK` con el conteo de actualizados y `MSG-SIT-SUC-003`.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

| Método | Endpoint | Parámetros / Body | Descripción |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/sitios/importacion-masiva/estacion/validar` | Multipart (`file`: archivo binario, `casuistica`: "leyenda-estacion", `mapping`: JSON string) | Valida el archivo cargado y retorna la grilla preliminar con badges OK/ERROR. |
| `POST` | `/api/v1/sitios/importacion-masiva/estacion/ejecutar` | JSON Body (`sessionImportId`: UUID) | Ejecuta la persistencia exclusiva de registros válidos y registra auditoría. |
| `GET` | `/api/v1/sitios/importacion-masiva/plantillas/leyenda-estacion` | Ninguno | Descarga la plantilla Excel (.xlsx) preformateada de Leyenda de Estación. |
| `GET` | `/api/v1/sitios/importacion-masiva/catalogos/leyenda-estacion` | Ninguno | Descarga el archivo Excel con los maestros de estados de requerimiento y tipos de inspección. |

---

## 6. Matriz de Parámetros de Salida (Response)

| Endpoint | Código HTTP | Estructura Response | Descripción |
| :--- | :---: | :--- | :--- |
| `/estacion/validar` | `200 OK` | `sessionImportId`, `totalRegistros`, `totalValidos`, `totalErrores`, `filas[]` | Detalle fila por fila con badge y observaciones. |
| `/estacion/validar` | `400 Bad Request` | `codigoError`, `mensaje` (`MSG-SIT-ERR-017` o `018`) | Archivo no soportado o vacío. |
| `/estacion/validar` | `403 Forbidden` | `codigoError`, `mensaje` (`MSG-SIT-ERR-009`) | Rol insuficiente para la casuística. |
| `/estacion/ejecutar` | `200 OK` | `sessionImportId`, `totalActualizados`, `estado`, `mensaje` (`MSG-SIT-SUC-003`) | Resumen de ejecución y confirmación de persistencia. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Response de Validación (`POST /estacion/validar`)
```json
{
  "sessionImportId": "e1f2a3b4-5678-4901-abcd-ef0123456789",
  "casuistica": "leyenda-estacion",
  "totalRegistros": 20,
  "totalValidos": 19,
  "totalErrores": 1,
  "filas": [
    {
      "filaNumero": 2,
      "codigoUnico": "LI00001",
      "estado": "OK",
      "observacion": null,
      "payloadValidado": {
        "estadoRequerimiento": "Finalizado Implementación",
        "fechaPes": "2026-08-15",
        "fechaTrunco": null,
        "tipoInspeccion": "Campo",
        "fechaInspeccion": "2026-08-16"
      }
    },
    {
      "filaNumero": 3,
      "codigoUnico": "LI99999",
      "estado": "ERROR",
      "observacion": "No existen estaciones registradas para este código único en el inventario.",
      "codigoMensaje": "MSG-SIT-ERR-050",
      "payloadValidado": null
    }
  ]
}
```

### 7.2 Request y Response de Ejecución (`POST /estacion/ejecutar`)
```json
// Request
{
  "sessionImportId": "e1f2a3b4-5678-4901-abcd-ef0123456789"
}

// Response
{
  "sessionImportId": "e1f2a3b4-5678-4901-abcd-ef0123456789",
  "totalActualizados": 19,
  "totalOmitidos": 1,
  "estado": "COMPLETADO",
  "mensaje": "Importación masiva completada exitosamente. Se actualizaron 19 registros.",
  "timestamp": "2026-10-02T14:40:00Z"
}
```

---

## 8. Matriz de Mapeo y Event-Driven Architecture (Kafka)

### 8.1 Contrato del Evento Kafka
* **Tópico:** `telecom.sites.despliegue.eventos.v1`
* **Clave del Mensaje (Key):** `sessionImportId`
* **Payload Avro / JSON Schema:**
```json
{
  "eventId": "evt-88b9c0d1-2233-4455-6677-8899aabbccdd",
  "eventType": "ImportacionMasivaEstacionCompletadaEvent",
  "version": "1.0",
  "timestamp": "2026-10-02T14:40:01Z",
  "sessionImportId": "e1f2a3b4-5678-4901-abcd-ef0123456789",
  "casuistica": "leyenda-estacion",
  "usuarioId": "usr_calvarado",
  "totalSitiosActualizados": 19,
  "sitiosActualizados": ["LI00001", "LI00003", "LI00004"]
}
```

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL DDL & ERD)

### 9.1 Diagrama de Entidad-Relación (Mermaid)

```mermaid
erDiagram
    SITIOS ||--o{ ESTACIONES_CELULARES : "contiene"
    SITIOS ||--o{ SITIO_DESPLIEGUE_HITOS : "mantiene hitos de"
    SITIOS ||--o{ SITIOS_INSPECCIONES : "registra inspeccion de"
    SITIOS ||--o{ SITIOS_AUDITORIA_LOG : "genera traza"
    SITIO_IMPORTACION_SESION ||--o{ SITIO_IMPORTACION_FILAS : "contiene"

    SITIOS {
        varchar(10) codigo_unico PK
        varchar(150) nombre_estacion
        integer estado_global
        integer operatividad_global
        date fecha_baja_sitio
    }

    ESTACIONES_CELULARES {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) codigo_estacion
        varchar(20) tecnologia
        varchar(20) estado
    }

    SITIO_DESPLIEGUE_HITOS {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(80) estado_requerimiento
        date fecha_pes
        date fecha_trunco
        timestamp fecha_actualizacion
        varchar(50) usuario_actualizacion
    }

    SITIOS_INSPECCIONES {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) tipo_inspeccion
        date fecha_inspeccion
        varchar(50) usuario
        varchar(80) fuente
        timestamp fecha_registro
    }

    SITIOS_AUDITORIA_LOG {
        bigserial id PK
        varchar(10) codigo_unico FK
        varchar(50) usuario_id
        varchar(100) usuario_nombre
        varchar(50) accion
        varchar(50) campo_modificado
        text valor_anterior
        text valor_nuevo
        timestamp fecha_creacion
        varchar(50) origen
    }

    SITIO_IMPORTACION_SESION {
        uuid id PK
        varchar(80) casuistica
        varchar(50) usuario_id
        integer total_registros
        integer total_validos
        integer total_errores
        timestamp fecha_creacion
    }

    SITIO_IMPORTACION_FILAS {
        bigserial id PK
        uuid sesion_id FK
        integer fila_numero
        varchar(10) codigo_unico
        varchar(10) estado
        text observacion
        jsonb payload_validado
    }
```

### 9.2 Script DDL de Persistencia (PostgreSQL 16)

```sql
-- Tabla de hitos de despliegue y estado de requerimiento de alta
CREATE TABLE IF NOT EXISTS sitio_despliegue_hitos (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    estado_requerimiento VARCHAR(80) NOT NULL,
    fecha_pes DATE,
    fecha_trunco DATE,
    fecha_actualizacion TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    usuario_actualizacion VARCHAR(50) NOT NULL,
    CONSTRAINT chk_pes_trunco_exclusive CHECK (NOT (fecha_pes IS NOT NULL AND fecha_trunco IS NOT NULL))
);

CREATE INDEX IF NOT EXISTS idx_sitio_despliegue_codigo ON sitio_despliegue_hitos(codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitio_despliegue_estado ON sitio_despliegue_hitos(estado_requerimiento);

-- Tabla de inspecciones técnicas de campo y gabinete
CREATE TABLE IF NOT EXISTS sitios_inspecciones (
    id BIGSERIAL PRIMARY KEY,
    codigo_unico VARCHAR(10) NOT NULL REFERENCES sitios(codigo_unico) ON DELETE RESTRICT,
    tipo_inspeccion VARCHAR(50) NOT NULL,
    fecha_inspeccion DATE NOT NULL,
    usuario VARCHAR(50) NOT NULL,
    fuente VARCHAR(80) DEFAULT 'actualizacion_masiva_codigos_unicos' NOT NULL,
    fecha_registro TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_sitios_inspecciones_codigo ON sitios_inspecciones(codigo_unico);
CREATE INDEX IF NOT EXISTS idx_sitios_inspecciones_fecha ON sitios_inspecciones(fecha_inspeccion);
```

---

## 10. Diagrama de Secuencia E2E (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Despliegue
    participant UI as Angular 17 Frontend
    participant GW as API Gateway (Spring Cloud)
    participant Auth as Security Filter (JWT / RBAC)
    participant Service as ms-sites-inventory (Deployment Batch)
    participant DB as Aurora PostgreSQL 16
    participant Kafka as Amazon MSK (Eventos)

    Note over Gestor,UI: Paso 1: Selección y Carga
    Gestor->>UI: Selecciona Leyenda de estación y adjunta archivo
    UI->>GW: POST /estacion/validar (Multipart + Mapping)
    GW->>Auth: Valida Token y Rol Despliegue (RN-SIT-005)
    Auth-->>GW: Autorizado
    GW->>Service: Valida lote de despliegue

    Note over Service,DB: Paso 2: Validación Sintáctica y Semántica
    loop Por cada fila del archivo
        Service->>DB: Valida existencia de Código Único (RN-SIT-032)
        Service->>DB: Valida presencia de estación celular física activa (RN-SIT-056)
        Service->>Service: Valida exclusión mutua PES vs Trunco (RN-SIT-057, 058)
        Service->>DB: Comprueba que no tenga baja global previa (RN-SIT-059)
        Service->>Service: Valida tipo y fecha de inspección técnica (RN-SIT-061)
    end
    Service->>DB: Almacena resultados en tabla temporal de sesión
    Service-->>UI: Retorna sessionImportId, conteos y grilla de validación
    UI-->>Gestor: Muestra badges OK / ERROR y detalle de observaciones

    Note over Gestor,DB: Paso 3: Confirmación y Persistencia
    Gestor->>UI: Pulsa CONFIRMAR Y COMENZAR IMPORTACIÓN
    UI->>UI: Despliega modal MSG-SIT-CNF-002
    Gestor->>UI: Confirma modal
    UI->>Service: POST /estacion/ejecutar (sessionImportId)
    Service->>DB: Inicia transacción: recupera filas con estado OK (RN-SIT-035)
    loop En chunks de 100 registros
        Service->>DB: Persiste en sitio_despliegue_hitos y actualiza operatividad en sitios
        Service->>DB: Inserta registro en sitios_inspecciones (RN-SIT-047)
        Service->>DB: Inserta bitácora histórica origen IMPORTACIÓN MASIVA (RN-SIT-036)
    end
    Service->>Kafka: Emite ImportacionMasivaEstacionCompletadaEvent
    Service-->>UI: Retorna 200 OK con total de actualizados (MSG-SIT-SUC-003)
    UI-->>Gestor: Conmuta badges a verde ACTUALIZADO CORRECTAMENTE y botón EXPORTAR
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### 11.1 Definition of Ready (DoR Técnico)
- [x] Contratos OpenAPI formalizados para `/estacion/validar` y `/estacion/ejecutar`.
- [x] Reglas de validación topológica y ciclo de vida (`RN-SIT-056` a `RN-SIT-062`) especificadas.
- [x] Control de acceso RBAC implementado con `@PreAuthorize("hasRole('DESPLIEGUE')")`.
- [x] Esquema DDL en PostgreSQL Aurora con restricción `CHECK` de exclusión mutua PES/Trunco.
- [x] Evento Kafka estructurado en Avro/JSON Schema para sincronización con NOC y O&M.

### 11.2 Definition of Done (DoD Técnico)
- [ ] Cobertura de pruebas unitarias $> 85\%$ con JUnit 5 y Mockito para `StationImportValidationEngine`.
- [ ] Pruebas de integración con Testcontainers (`PostgreSQL 16` y `Kafka`) para validación de atomicidad de inspecciones y rollback ante fallos de auditoría (`MSG-SIT-ERR-013`).
- [ ] Prueba de rendimiento validada para archivos de 15,000 registros procesados en menos de 10 segundos en AWS Fargate.
- [ ] Análisis estático de código sin vulnerabilidades críticas en SonarQube / Snyk.
