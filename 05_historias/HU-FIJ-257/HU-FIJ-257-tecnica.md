---
id: HU-FIJ-257
title: "Especificación Técnica: Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-038
  - RN-FIJ-039
status: Validado_Funcional
priority: High
technical_stack:
  microservice: "fija-planta-interna-service"
  runtime: "Java 21 LTS / Spring Boot 3.3.x"
  database: "Amazon Aurora Serverless v2 (PostgreSQL 15+)"
  event_broker: "Amazon MSK (Apache Kafka 3.7+)"
  object_storage: "Amazon S3"
  container: "AWS ECS Fargate"
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-257 — Validación Bloqueante de Cupo por Subproyecto, Emisión de Itemplan PIN y Confirmación Modal

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura backend Cloud-Native, contratos REST OpenAPI 3.0, persistencia relacional transaccional, mensajería dirigida por eventos (EDA) y seguridad RBAC para el componente de registro y emisión de obras de Planta Interna (PIN). 

Este componente moderniza la lógica legacy alojada en `controllers/cf_plan_obra/C_planobra_pi.php::addPlanobraPI`, migrándola a un microservicio desacoplado en **Spring Boot 3** y **Java 21 LTS** ejecutado sobre **AWS ECS Fargate**, orquestado bajo transaccionalidad ACID en **Amazon Aurora PostgreSQL Serverless v2**, almacenamiento de evidencias en **Amazon S3** y publicación asíncrona de eventos de dominio en **Amazon MSK (Apache Kafka)**.

El componente asume la responsabilidad exclusiva de:
1. Validar la integridad de los datos territoriales y técnicos recibidos del formulario.
2. Evaluar de forma preventiva y bloqueante la disponibilidad de cupos en el subproyecto (`RN-FIJ-038`) mediante bloqueo pesimista en base de datos.
3. Emitir el código correlativo unívoco de Itemplan PIN en formato canónico `YY-XXXXXXXXXX` (13 caracteres) según `RN-FIJ-039`.
4. Persistir atómicamente la obra en estado inicial `Pre-Diseño` (ID: 1) y tipología `Planta Interna` (`idTipoPlanta = 2`).
5. Migrar archivos adjuntos temporales hacia el bucket permanente de S3.
6. Asentar la traza de auditoría inmutable en `log_planobra` (`RN-GLO-002`).
7. Publicar el evento de dominio `fija.obra.creada.v1` en Amazon MSK para habilitar el consumo downstream en la Bandeja de Cotización PIN (`HU-FIJ-243`).

---

## 2. Datos de Infraestructura y Configuración Cloud

### 2.1 Especificaciones de Despliegue en AWS ECS Fargate
* **Nombre del Microservicio:** `fija-planta-interna-service`
* **Cluster ECS:** `arn:aws:ecs:us-east-1:123456789012:cluster/ecs-fija-prod`
* **Definición de Tarea:** `fija-planta-interna-task:12`
* **Asignación de Recursos:** CPU: `1024` (1 vCPU), Memoria: `2048 MB`
* **Dimensionamiento Auto-Scaling:** Mínimo: 2 réplicas, Máximo: 8 réplicas (escalamiento automático basado en CPU $> 70\%$ y latencia p95 $> 500\text{ ms}$).
* **Perfiles Spring Boot Activos:** `cloud,prod`

### 2.2 Variables de Entorno y Configuración de Sistema

```yaml
server:
  port: 8080
  shutdown: graceful

spring:
  application:
    name: fija-planta-interna-service
  datasource:
    url: jdbc:postgresql://${DB_HOST:aurora-pg-cluster.internal}:5432/${DB_NAME:fija_db}?currentSchema=fija
    username: ${DB_USER}
    password: ${DB_PASSWORD}
    hikari:
      pool-name: HikariPool-FijaObras
      maximum-pool-size: 25
      minimum-idle: 10
      idle-timeout: 30000
      max-lifetime: 1800000
      connection-timeout: 5000
  jpa:
    open-in-view: false
    properties:
      hibernate:
        dialect: org.hibernate.dialect.PostgreSQLDialect
        jdbc.time_zone: America/Lima
        default_schema: fija
  kafka:
    bootstrap-servers: ${KAFKA_BOOTSTRAP_SERVERS:b-1.msk-fija.internal:9092,b-2.msk-fija.internal:9092}
    producer:
      key-serializer: org.apache.kafka.common.serialization.StringSerializer
      value-serializer: org.springframework.kafka.support.serializer.JsonSerializer
      acks: all
      retries: 3
      properties:
        enable.idempotence: true
        max.in.flight.requests.per.connection: 1

cloud:
  aws:
    s3:
      bucket-staging: ${S3_BUCKET_STAGING:telecom-fija-staging-us-east-1}
      bucket-permanent: ${S3_BUCKET_PERMANENT:telecom-fija-obras-us-east-1}
      region: us-east-1

app:
  itemplan:
    pin-prefix-year: 26
    sequence-name: fija.seq_itemplan_pin
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente Monitoreado | Endpoint de Verificación | Indicador de Éxito | Métrica Micrometer / Alerta CloudWatch | Acción Correctiva Automática |
|---|---|---|---|---|
| **Base de Datos Aurora** | `/actuator/health/db` | `status: "UP"`, validación `SELECT 1` | `hikaricp.connections.active > 20` | Reciclaje de conexiones o escalamiento de instancias Aurora Reader/Writer. |
| **Broker Apache Kafka** | `/actuator/health/kafka` | `status: "UP"`, metadatos de cluster disponibles | `kafka.producer.record.error.total > 0` | Reintento con backoff exponencial y derivación a Dead Letter Queue (`DLQ`). |
| **Almacenamiento S3** | `/actuator/health/diskSpace` | `status: "UP"`, conectividad IAM a buckets | `cloudwatch.s3.5xx_errors > 5` | Reintento de migración temporal a permanente con política de reintentos AWS SDK v2. |
| **Límite de Memoria JVM** | `/actuator/health/jvm` | `status: "UP"`, heap $< 80\%$ | `jvm.memory.used / jvm.memory.max > 0.85` | Alerta CloudWatch y orquestación de reinicio de contenedor ECS sin caída de tráfico. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El alta de una obra de Planta Interna requiere sincronía estricta y aislamiento frente a condiciones de carrera concurrentes. Si dos gestores intentan crear obras simultáneamente sobre un subproyecto que dispone de un único cupo vacante, el sistema debe garantizar que únicamente una de las dos transacciones prospere, mientras la otra es rechazada ordenadamente.

Para ello, la arquitectura implementa:
1. **Bloqueo Pesimista en Base de Datos (`SELECT ... FOR UPDATE`):**
   Al invocar el guardado, la capa de servicio `ObraCommandService` ejecuta una consulta bloqueante sobre la tabla de cupos de fase (`fija.subproyecto_cupo_fase`) para la tupla `(id_subproyecto, anio_fase)`. Si `obras_registradas >= cupo_maximo`, el servicio interrumpe de inmediato la transacción y lanza una excepción controlada `CupoSubproyectoExcedidoException`, retornando HTTP `400 Bad Request` con código `MSG-FIJ-038A`.
2. **Generación Atómica de Secuencia Correlativa (`YY-XXXXXXXXXX`):**
   Una vez verificado y descontado el cupo, se invoca una secuencia PostgreSQL dedicada `fija.seq_itemplan_pin`. El valor entero se formatea con relleno de ceros a 10 dígitos y se prefija con el año de la fase (ej. `26` $\rightarrow$ `26-0000000189`), asegurando unicidad absoluta y longitud exacta de 13 caracteres.
3. **Persistencia Transaccional ACID (`@Transactional`):**
   La inserción de la cabecera en `fija.planobra`, la migración del archivo desde el bucket temporal de S3 hacia el bucket definitivo, la actualización del contador en `fija.subproyecto_cupo_fase` y el registro de auditoría en `fija.log_planobra` se ejecutan dentro del mismo límite transaccional de Spring. Cualquier fallo provoca el rollback completo sin consumir cupo ni dejar registros huérfanos.
4. **Publicación Asíncrona de Eventos Kafka:**
   Tras la confirmación exitosa del `commit` en PostgreSQL (mediante `@TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)`), se emite el evento canónico `ObraCreadaEvent` al tópico Kafka `fija.obra.creada.v1`.

### Premisas Técnicas Estandarizadas
* `FijaPlanobraService: code--> 201:message-> Operación exitosa: Se registró el nuevo plan de obra con el código {itemplan} correctamente.`
* `FijaPlanobraService: code--> 400:message-> El subproyecto superó el límite de creación de itemplan para el subproyecto.`
* `FijaPlanobraService: code--> 422:message-> Debe ingresar la fecha prevista de ejecución.`
* `FijaPlanobraService: code--> 403:message-> Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

### Contrato OpenAPI 3.0 (YAML Canónico)

```yaml
openapi: 3.0.3
info:
  title: API Transaccional de Gestión de Obras de Red Fija
  description: Microservicio para el registro, formalización y emisión de obras de Planta Interna (PIN).
  version: 1.0.0
servers:
  - url: https://api.telecom.com.pe/api/v1/fija
    description: Servidor de Producción API Gateway
paths:
  /obras:
    post:
      summary: Alta y formalización de nuevo Itemplan PIN
      description: Valida disponibilidad de cupo, emite código unívoco de 13 caracteres, persiste la obra en estado Pre-Diseño y asienta auditoría.
      operationId: registrarObraPlantaInterna
      security:
        - OAuth2Bearer:
            - fija:pin:gestor
            - fija:pin:nacional
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RegistrarObraRequest'
      responses:
        '201':
          description: Obra registrada exitosamente
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/RegistrarObraResponse'
        '400':
          description: Cupo de subproyecto agotado o parámetros de negocio inválidos
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '401':
          description: Token de autenticación ausente o inválido
        '403':
          description: Acceso restringido por segregación de funciones (SoD)
        '422':
          description: Validación de formulario fallida (campos obligatorios incompletos)
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'
        '500':
          description: Error interno de servidor en persistencia transaccional

components:
  securitySchemes:
    OAuth2Bearer:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    RegistrarObraRequest:
      type: object
      required:
        - idProyecto
        - idSubproyecto
        - idCentral
        - idZonal
        - idEmpresaColab
        - lugar
        - fechaInicio
        - fechaPrevEjec
      properties:
        idProyecto:
          type: integer
          example: 52
          description: Identificador maestro del proyecto PIN
        idSubproyecto:
          type: integer
          example: 310
          description: Identificador del subproyecto dependiente
        idCentral:
          type: integer
          example: 120
          description: Identificador de la central o MDF
        idZonal:
          type: integer
          example: 8
          description: Identificador zonal territorial
        idEmpresaColab:
          type: integer
          example: 3
          description: Identificador de la Empresa Colaboradora
        lugar:
          type: string
          maxLength: 100
          example: "SALA DE TRANSMISION PISO 1"
          description: Detalle físico específico del ambiente
        fechaInicio:
          type: string
          format: date
          example: "2026-11-10"
        fechaPrevEjec:
          type: string
          format: date
          example: "2026-12-15"
        itemplanPe:
          type: string
          maxLength: 15
          nullable: true
          example: "26-0000000452"
          description: Código opcional de Itemplan de Planta Externa vinculado
        archivoSustentoTempId:
          type: string
          format: uuid
          nullable: true
          example: "e58ed763-928c-4155-bee9-fdbaaadc15f3"
          description: UUID del archivo cargado en staging S3
        esModalidadSinZona:
          type: boolean
          default: false
          example: false
          description: Bandera de excepción zonal (Permiso REF-604)

    RegistrarObraResponse:
      type: object
      properties:
        itemplan:
          type: string
          example: "26-0000000189"
          description: Código correlativo unívoco emitido (13 caracteres)
        idEstadoPlan:
          type: integer
          example: 1
          description: Estado inicial de la obra (1 = Pre-Diseño)
        estadoPlanDesc:
          type: string
          example: "Pre-Diseño"
        idTipoPlanta:
          type: integer
          example: 2
          description: Tipología (2 = Planta Interna)
        nombrePlan:
          type: string
          example: "15 DE ENERO - SALA DE TRANSMISION PISO 1"
        fechaRegistro:
          type: string
          format: date-time
          example: "2026-11-09T18:30:00Z"
        mensaje:
          type: string
          example: "Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente."

    ErrorResponse:
      type: object
      properties:
        codigoError:
          type: string
          example: "MSG-FIJ-038A"
        mensaje:
          type: string
          example: "El subproyecto superó el límite de creación de itemplan para el subproyecto."
        timestamp:
          type: string
          format: date-time
          example: "2026-11-09T18:30:05Z"
        detalles:
          type: array
          items:
            type: string
```

---

## 6. Payloads JSON Canónicos

### 6.1 Request Payload (`POST /api/v1/fija/obras`)

```json
{
  "idProyecto": 52,
  "idSubproyecto": 310,
  "idCentral": 120,
  "idZonal": 8,
  "idEmpresaColab": 3,
  "lugar": "SALA DE TRANSMISION PISO 1",
  "fechaInicio": "2026-11-10",
  "fechaPrevEjec": "2026-12-15",
  "itemplanPe": "26-0000000452",
  "archivoSustentoTempId": "e58ed763-928c-4155-bee9-fdbaaadc15f3",
  "esModalidadSinZona": false
}
```

### 6.2 Success Response (`201 Created`)

```json
{
  "itemplan": "26-0000000189",
  "idEstadoPlan": 1,
  "estadoPlanDesc": "Pre-Diseño",
  "idTipoPlanta": 2,
  "nombrePlan": "15 DE ENERO - SALA DE TRANSMISION PISO 1",
  "fechaRegistro": "2026-11-09T18:30:00Z",
  "mensaje": "Operación exitosa: Se registró el nuevo plan de obra con el código 26-0000000189 correctamente."
}
```

### 6.3 Error Response - Cupo Agotado (`400 Bad Request` / `RN-FIJ-038`)

```json
{
  "codigoError": "MSG-FIJ-038A",
  "mensaje": "El subproyecto superó el límite de creación de itemplan para el subproyecto.",
  "timestamp": "2026-11-09T18:30:05Z",
  "detalles": [
    "Subproyecto ID: 310 alcanzó su capacidad máxima de 10 obras para la fase 2026."
  ]
}
```

### 6.4 Error Response - Campos Incompletos (`422 Unprocessable Entity`)

```json
{
  "codigoError": "MSG-FIJ-9202",
  "mensaje": "Debe ingresar la fecha prevista de ejecución.",
  "timestamp": "2026-11-09T18:30:10Z",
  "detalles": [
    "El campo 'fechaPrevEjec' es obligatorio y no puede ser nulo."
  ]
}
```

### 6.5 Error Response - Acceso Denegado SoD (`403 Forbidden` / `RN-GLO-001`)

```json
{
  "codigoError": "MSG-FIJ-754",
  "mensaje": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "timestamp": "2026-11-09T18:30:15Z",
  "detalles": [
    "El rol del usuario autenticado pertenece a contratistas EECC (SoD violation)."
  ]
}
```

### 6.6 Evento Kafka Canónico (`fija.obra.creada.v1`)

```json
{
  "eventoId": "evt-pin-2026-00098472",
  "timestamp": "2026-11-09T18:30:00.125Z",
  "tipoEvento": "OBRA_PLANTA_INTERNA_CREADA",
  "version": "1.0",
  "datos": {
    "itemplan": "26-0000000189",
    "idTipoPlanta": 2,
    "tipoPlantaDesc": "Planta Interna",
    "idEstadoPlan": 1,
    "estadoPlanDesc": "Pre-Diseño",
    "idProyecto": 52,
    "idSubproyecto": 310,
    "idCentral": 120,
    "idZonal": 8,
    "idEmpresaColab": 3,
    "nombrePlan": "15 DE ENERO - SALA DE TRANSMISION PISO 1",
    "lugar": "SALA DE TRANSMISION PISO 1",
    "fechaInicio": "2026-11-10",
    "fechaPrevEjec": "2026-12-15",
    "itemplanPe": "26-0000000452",
    "esModalidadSinZona": false,
    "usuarioRegistro": "JCHAVEZ_TDP",
    "ipOrigen": "10.240.15.88"
  }
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Destino de Datos | Tipo de Operación | Nivel de Transaccionalidad | Clave de Correlación | Estrategia de Rollback ante Falla |
|---|---|---|---|---|
| **Aurora PostgreSQL (`fija.planobra`)** | `INSERT` cabecera de obra | `@Transactional` (JDBC) | `itemplan` (`YY-XXXXXXXXXX`) | Rollback automático de transacción ACID completa. |
| **Aurora PostgreSQL (`fija.subproyecto_cupo_fase`)** | `UPDATE` incremento de cupo usado | `@Transactional` (`FOR UPDATE`) | `(id_subproyecto, anio_fase)` | Desbloqueo de fila y reversión del contador al valor original. |
| **Amazon S3 (`telecom-fija-obras-us-east-1`)** | `CopyObject` (Staging $\rightarrow$ Permanente) | Síncrona en bloque de servicio | `tmp-uuid` $\rightarrow$ `itemplan/sustento.pdf` | Eliminación del objeto permanente huérfano si el commit falla. |
| **Aurora PostgreSQL (`fija.log_planobra`)** | `INSERT` auditoría | `@Transactional` (Mismo contexto) | `itemplan` | Reversión integral del asiento histórico. |
| **Amazon MSK (`fija.obra.creada.v1`)** | `ProducerRecord` Kafka | `@TransactionalEventListener` | Key: `itemplan` | No se publica si la transacción de BD no realiza commit (`AFTER_COMMIT`). |

---

## 8. Modelo de Datos PostgreSQL DDL (Aurora Serverless v2)

```sql
-- Creación de esquema canónico para Red Fija
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla de Control de Capacidad y Cupos por Subproyecto y Fase Anual (RN-FIJ-038)
CREATE TABLE IF NOT EXISTS fija.subproyecto_cupo_fase (
    id_subproyecto INT NOT NULL,
    anio_fase INT NOT NULL,
    cupo_maximo INT NOT NULL DEFAULT 0,
    obras_registradas INT NOT NULL DEFAULT 0,
    fecha_modificacion TIMESTAMP WITHOUT TIME ZONE DEFAULT clock_timestamp(),
    usuario_modificacion VARCHAR(50) NOT NULL,
    CONSTRAINT pk_subproyecto_cupo_fase PRIMARY KEY (id_subproyecto, anio_fase),
    CONSTRAINT chk_cupo_positivo CHECK (cupo_maximo >= 0),
    CONSTRAINT chk_registradas_positivo CHECK (obras_registradas >= 0)
);

CREATE INDEX IF NOT EXISTS idx_subproyecto_cupo_eval 
ON fija.subproyecto_cupo_fase (id_subproyecto, anio_fase);

-- Secuencia Atómica para la Emisión de Códigos Correlativos PIN (RN-FIJ-039)
CREATE SEQUENCE IF NOT EXISTS fija.seq_itemplan_pin
    INCREMENT BY 1
    MINVALUE 1
    MAXVALUE 9999999999
    START WITH 189
    NO CYCLE;

-- Tabla Maestra de Obras e Itemplans
CREATE TABLE IF NOT EXISTS fija.planobra (
    itemplan VARCHAR(13) NOT NULL, -- Formato YY-XXXXXXXXXX (13 caracteres)
    id_proyecto INT NOT NULL,
    id_subproyecto INT NOT NULL,
    id_central INT NOT NULL,
    id_zonal INT NOT NULL,
    id_empresa_colab INT NOT NULL,
    lugar VARCHAR(100) NOT NULL,
    nombre_plan VARCHAR(200) NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_prev_ejec DATE NOT NULL,
    id_estado_plan INT NOT NULL DEFAULT 1, -- 1 = Pre-Diseño
    id_tipo_planta INT NOT NULL DEFAULT 2, -- 2 = Planta Interna (RN-FIJ-001)
    itemplan_pe VARCHAR(15),
    ruta_archivo_sustento VARCHAR(255),
    es_modalidad_sin_zona BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT clock_timestamp(),
    usuario_registro VARCHAR(50) NOT NULL,
    CONSTRAINT pk_fija_planobra PRIMARY KEY (itemplan),
    CONSTRAINT chk_tipo_planta_pin CHECK (id_tipo_planta = 2),
    CONSTRAINT chk_estado_inicial_prediseno CHECK (id_estado_plan = 1)
);

CREATE INDEX IF NOT EXISTS idx_fija_planobra_subproy ON fija.planobra (id_subproyecto);
CREATE INDEX IF NOT EXISTS idx_fija_planobra_central ON fija.planobra (id_central);
CREATE INDEX IF NOT EXISTS idx_fija_planobra_estado ON fija.planobra (id_estado_plan);

-- Tabla de Archivos de Sustento de Obras
CREATE TABLE IF NOT EXISTS fija.archivo_adjunto_obra (
    id_archivo UUID NOT NULL,
    itemplan VARCHAR(13) NOT NULL,
    nombre_archivo VARCHAR(150) NOT NULL,
    tamanio_bytes BIGINT NOT NULL,
    mime_type VARCHAR(50) NOT NULL,
    s3_bucket VARCHAR(100) NOT NULL,
    s3_key VARCHAR(255) NOT NULL,
    fecha_creacion TIMESTAMP WITHOUT TIME ZONE DEFAULT clock_timestamp(),
    CONSTRAINT pk_archivo_adjunto_obra PRIMARY KEY (id_archivo),
    CONSTRAINT fk_archivo_planobra FOREIGN KEY (itemplan) REFERENCES fija.planobra (itemplan) ON DELETE CASCADE
);

-- Tabla Inmutable de Bitácora y Auditoría de Obras (RN-GLO-002)
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL NOT NULL,
    itemplan VARCHAR(13) NOT NULL,
    id_usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE NOT NULL DEFAULT clock_timestamp(),
    accion VARCHAR(50) NOT NULL,
    id_estado_plan INT NOT NULL,
    es_excepcion_zona BOOLEAN NOT NULL DEFAULT FALSE,
    detalle JSONB,
    ip_origen VARCHAR(45),
    CONSTRAINT pk_fija_log_planobra PRIMARY KEY (id_log),
    CONSTRAINT fk_log_planobra FOREIGN KEY (itemplan) REFERENCES fija.planobra (itemplan) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_fija_log_itemplan ON fija.log_planobra (itemplan);
CREATE INDEX IF NOT EXISTS idx_fija_log_fecha ON fija.log_planobra (fecha_registro);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (TDP)
    participant UI as Angular UI (/regindPI)
    participant GW as API Gateway / Security
    participant Ctrl as ObraCommandController
    participant Svc as ObraCommandService
    participant DB as Aurora PostgreSQL (Writer)
    participant S3 as Amazon S3 Storage
    participant MSK as Apache Kafka (MSK)

    Note over Gestor,UI: 1. Confirmación de Formulario en Modal
    Gestor->>UI: Clic en botón "Save Changes" (#btnSavePlanobra)
    UI->>UI: Validar campos obligatorios en formulario reactivo
    UI->>GW: POST /api/v1/fija/obras (Bearer JWT + Payload)

    Note over GW,Ctrl: 2. Validación de Seguridad y RBAC (RN-GLO-001)
    GW->>GW: Verificar firma JWT y scopes ("fija:pin:gestor" o "fija:pin:nacional")
    GW->>Ctrl: Enrutar petición autenticada
    Ctrl->>Svc: registrarObraPlantaInterna(command)

    Note over Svc,DB: 3. Validación Bloqueante de Cupo (RN-FIJ-038)
    Svc->>DB: SELECT cupo_maximo, obras_registradas FROM fija.subproyecto_cupo_fase FOR UPDATE
    
    alt Cupo Agotado (obras_registradas >= cupo_maximo)
        DB-->>Svc: Cupo colmado
        Svc-->>Ctrl: Lanza CupoSubproyectoExcedidoException
        Ctrl-->>GW: 400 Bad Request (MSG-FIJ-038A)
        GW-->>UI: 400 Bad Request
        UI-->>Gestor: Despliega Alerta Modal Bloqueante (#modalAlertaCupo)
    else Cupo Disponible (obras_registradas < cupo_maximo)
        DB-->>Svc: Cupo vacante disponible

        Note over Svc,DB: 4. Generación Atómica de Identificador y Persistencia (RN-FIJ-039)
        Svc->>DB: UPDATE fija.subproyecto_cupo_fase SET obras_registradas = obras_registradas + 1
        Svc->>DB: SELECT nextval('fija.seq_itemplan_pin')
        DB-->>Svc: Retorna correlativo 189 -> Genera "26-0000000189"
        
        opt Archivo de sustento presente
            Svc->>S3: CopyObject de bucket-staging a bucket-permanent
            S3-->>Svc: URL permanente confirmada
        end

        Svc->>DB: INSERT into fija.planobra (itemplan, idEstadoPlan=1, idTipoPlanta=2, ...)
        Svc->>DB: INSERT into fija.log_planobra (itemplan, id_usuario, es_excepcion_zona, ...)
        DB-->>Svc: Commit transaccional exitoso (ACID)

        Note over Svc,MSK: 5. Publicación Asíncrona de Evento de Dominio
        Svc->>MSK: Send ProducerRecord tópico "fija.obra.creada.v1" (Key: itemplan)
        MSK-->>Svc: Ack confirmada

        Ctrl-->>GW: 201 Created (RegistrarObraResponse con MSG-FIJ-9200)
        GW-->>UI: 201 Created
        UI-->>Gestor: Despliega Modal de Éxito con botón OK (#modalExitoRegistro)
        UI-->>Gestor: Proyecta banner de notificación superior
        Gestor->>UI: Clic en botón "OK" (#btnOkExito)
        UI->>UI: Cierra modales y refresca grilla de consola
        Note over UI: Obra encolada hacia Bandeja de Cotización PIN (HU-FIJ-243)
    end
```

---

## 10. Lineamientos CoE y Consideraciones de Arquitectura Cloud

### 10.1 Gobierno de API y Contratos REST
* El diseño cumple estrictamente con el estándar OpenAPI 3.0, nomenclaturas de URI en plural (`/obras`) y uso de verbos semánticos HTTP (`POST`).
* DTOs serializados en estricto `camelCase` sin abreviaciones ambiguas. Códigos de error centralizados bajo `@RestControllerAdvice`.

### 10.2 CoE de Seguridad y Segregación de Funciones (SoD)
* Cumplimiento estricto de la directiva `RN-GLO-001`: los usuarios con perfiles de contratistas (EECC perfiles 127 y 107) son bloqueados a nivel de API Gateway / SecurityFilter con HTTP `403 Forbidden`.
* Sanitización de cadenas libres en el campo `lugar` para mitigar vectores de Cross-Site Scripting (XSS) e inyección SQL.

### 10.3 FastData y Arquitectura Dirigida por Eventos (Kafka)
* La publicación en el tópico `fija.obra.creada.v1` garantiza el desacoplamiento total entre el registro inicial y los servicios consumidores posteriores (Bandeja de Cotización y Módulo de Analítica; no se emiten notificaciones automáticas a usuarios finales, quienes consultan sus bandejas en la plataforma).
* Uso de partición basada en clave `itemplan` para preservar el orden estricto de eventos por obra.

### 10.4 CoE de Observabilidad
* Trazabilidad distribuida con AWS X-Ray y Micrometer Tracing. Propagación de encabezados W3C (`traceparent`, `b3`).
* Logs en formato JSON estructurado con contexto MDC: `traceId`, `spanId`, `itemplan`, `subproyecto`, `userId`.

---

## 11. Quality Gates Técnicos

* **QG-T1: Cobertura de Pruebas Unitarias e Integración:** Cobertura de código superior al $85\%$ verificada mediante JaCoCo, incluyendo pruebas de concurrencia y aislamiento con Testcontainers (PostgreSQL y Kafka).
* **QG-T2: Integridad Transaccional y Rollback:** Verificación automatizada de que cualquier excepción en la migración de archivos S3 revierte completamente la asignación de cupo y la inserción en base de datos.
* **QG-T3: Análisis Estático SonarQube:** Cero vulnerabilidades críticas, cero bugs y deuda técnica inferior a 30 minutos (Quality Gate SonarQube Passed).
* **QG-T4: Validación de Rendimiento SLA:** Tiempos de respuesta para el alta completa $< 600\text{ ms}$ en percentil $p95$ medidos en pruebas de carga con k6.
