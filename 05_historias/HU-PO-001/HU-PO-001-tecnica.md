---
id: HU-PO-001
title: "Especificación Técnica: Microservicio de Baja de Sitio con Reubicación"
domain: site
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-003
  - RN-SIT-004
service: ms-sitios-inventory
status: DoR_Ready
last_updated: 2026-09-02
---

# HU-PO-001 -- Especificación Técnica: Microservicio de Baja de Sitio con Reubicación

> **Audiencia:** Desarrolladores Backend (Java / Spring Boot), Frontend (Angular), Arquitectos Cloud y DevOps.  
> **Sistema / Servicio:** `ms-sitios-inventory` (Spring Boot 3.x / Java 21 LTS)  
> **Nube Destino:** Amazon Web Services (AWS)  
> **Estado:** Listo para Implementación (DoR Técnico Aprobado)

---

## Índice Técnico

- [1. Alcance General](#1-alcance-general)
- [2. Datos de Legado / Conexión / Infraestructura](#2-datos-de-legado--conexión--infraestructura)
- [3. Tabla de Errores de Conectividad y Salud](#3-tabla-de-errores-de-conectividad-y-salud)
- [4. Narrativa Técnica del Proceso](#4-narrativa-técnica-del-proceso)
- [5. Matriz de Endpoints y Parámetros de Entrada (Request)](#5-matriz-de-endpoints-y-parámetros-de-entrada-request)
- [6. Matriz de Parámetros de Salida (Response)](#6-matriz-de-parámetros-de-salida-response)
- [7. Payloads JSON: Estructura de Request y Responses](#7-payloads-json-estructura-de-request-y-responses)
- [8. Matriz de Mapeo y Sincronización entre Servicios y Kafka](#8-matriz-de-mapeo-y-sincronización-entre-servicios-y-kafka)
- [9. Modelo de Datos y Persistencia (Aurora PostgreSQL)](#9-modelo-de-datos-y-persistencia-aurora-postgresql)
- [10. Diagrama de Secuencia](#10-diagrama-de-secuencia)
- [11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)](#11-quality-gates-y-criterios-de-listo-dor--dod-técnico)

---

## 1. Alcance General

Se desarrollará el servicio que permita la búsqueda de información de sitios en inventario y la creación formal de la solicitud de requerimiento de baja de sitio bajo la casuística de reubicación permanente. El servicio se definirá como:

`ms-sitios-inventory`

---

## 2. Datos de Legado / Conexión / Infraestructura

### 2.1 Conexión a Broker Kafka (Amazon MSK)
| Campo | Valor de Conexión |
| :--- | :--- |
| **BackEnd** | Apache Kafka (Amazon MSK) |
| **URL (Bootstrap Servers)** | `b-1.msk-cluster-telecom.prod.aws.internal:9092,b-2.msk-cluster-telecom.prod.aws.internal:9092` |
| **Tópico Publicación** | `telecom.sitios.eventos.v1` |
| **Tópico DLT (Dead Letter)** | `telecom.sitios.eventos.v1.dlt` |

### 2.2 Conexión a Base de Datos (Amazon Aurora PostgreSQL)
| Campo | Valor de Conexión |
| :--- | :--- |
| **BackEnd** | PostgreSQL 16 (Amazon Aurora Multi-AZ) |
| **URL / Endpoint** | `aurora-pg-sitios-prod.cluster-telecom.rds.amazonaws.com:5432` |
| **Esquema / Base de Datos** | `bd_sitios_inventory` |

### 2.3 Conexión a Storage (Amazon S3)
| Campo | Valor de Conexión |
| :--- | :--- |
| **BackEnd** | Amazon Simple Storage Service (S3) |
| **Bucket** | `telecom-sitios-sustentos-prod` |
| **Ruta Base de Destino** | `/sustentos/bajas/{año}/{mes}/` |

---

## 3. Tabla de Errores de Conectividad y Salud

| Componente / Servicio | Escenario de Error | Endpoint de Salud (Spring Actuator) | code | message |
| :--- | :--- | :--- | :---: | :--- |
| **`ms-sitios-inventory`** | Error de conexión con el Broker Kafka | Se expondrá una URL para verificar el estado del broker: `/actuator/health/kafka` | `false` | `KAFKA_CONNECTION_FAILURE` |
| **`ms-sitios-inventory`** | Error de conexión con Aurora PostgreSQL | Se expondrá una URL para verificar el estado de base de datos: `/actuator/health/db` | `false` | `DATABASE_CONNECTION_FAILURE` |
| **`ms-sitios-inventory`** | Error de conexión / timeout con Amazon S3 | Se expondrá una URL para verificar el estado de Amazon S3: `/actuator/health/s3` | `false` | `S3_SERVICE_UNAVAILABLE` |

---

## 4. Narrativa Técnica del Proceso

### Premisas y Formato de Errores
> **Nota de Integración:** Para la invocación de servicios internos, validaciones de persistencia y publicación en tópicos de Kafka / DLT, se establece la siguiente estructura estándar para el campo `errorMessage`:
> 
> `{Nombre_Servicio_Error}: code--> {code de Respuesta}:message->{message de Respuesta}`  
> 
> *Ejemplo:*  
> `'ms-sitios-inventory: code--> FAILED_PRECONDITION:message->El sitio no se encuentra en estado ACTIVO o Propietario diferente de TDP'`

---

### Flujo Principal Paso a Paso

#### Fase 1: Consulta y Resolución Reactiva de Sitio (`GET /api/v1/sitios/busqueda-codigo`)

1. El frontend **Angular 17+** envía la petición `GET /api/v1/sitios/busqueda-codigo?codigo={codigoUnico}` incluyendo las cabeceras `Authorization` (JWT) y `X-Correlation-Id`.
2. El backend **`ms-sitios-inventory`** intercepta la solicitud y valida el formato del query param `codigo` mediante expresión regular `^[A-Z0-9]+$`.  
   - **Si** el formato es inválido: Retorna HTTP `400 Bad Request` con `codigoError=MSG-ERR-012` y finaliza la atención.
   - **Sino:** Continúa con el flujo.
3. El backend consulta en **Amazon Aurora PostgreSQL** la existencia del registro ejecutando:  
   `SELECT s.* FROM sitios s WHERE s.codigo_unico = :codigo;`
4. El backend valida el resultado de la consulta:  
   - **Si** el registro no existe en base de datos: Retorna HTTP `404 Not Found` con `codigoError=MSG-ERR-040: El sitio con código {codigo} no fue encontrado` y finaliza la atención.
   - **Sino:** Continúa con el flujo.
5. El backend valida la regla de negocio **`RN-SIT-001`** verificando si `estado_global IN ('ACTIVO', 'SUSPENDIDO')`:  
   - **Si** el estado es diferente de `ACTIVO` o `SUSPENDIDO`: Retorna HTTP `409 Conflict` con `codigoError=MSG-ERR-010` y `errorMessage="ms-sitios-inventory: code--> FAILED_PRECONDITION:message->El sitio no se encuentra en estado ACTIVO"`. El frontend utiliza esta respuesta para activar el **bloqueo preventivo inmediato (Poka-Yoke)**, deshabilitando todos los controles y el botón GUARDAR.
   - **Sino:** Continúa con el flujo.
6. El backend valida la regla de negocio **`RN-SIT-002`** verificando si `propietario_servicio = 'TDP'`:  
   - **Si** el propietario es diferente de `'TDP'`: Retorna HTTP `409 Conflict` con `codigoError=MSG-ERR-011` y `errorMessage="ms-sitios-inventory: code--> FAILED_PRECONDITION:message->Propietario de servicio no autorizado"`. El frontend aplica bloqueo preventivo inmediato.
   - **Sino:** Continúa con el flujo.
7. El backend construye la respuesta HTTP `200 OK` con los atributos requeridos por la pantalla (`sitioId`, `codigoUnico`, `nombreEstacion`, `estadoGlobal`, `operatividadGlobal`, `propietarioServicio`), enviándola al frontend para autocompletar la interfaz y habilitar el uploader de archivos.

---

#### Fase 2: Creación de Requerimiento de Baja con Reubicación (`POST /api/v1/sitios/{sitioId}/requerimientos-baja`)

9. El usuario en el frontend completa el formulario, activa el switch de `Reubicación`, adjunta el archivo de sustento y presiona el botón **GUARDAR**, confirmando el modal `MSG-CNF-010`.
10. El frontend envía la petición HTTP `POST /api/v1/sitios/{sitioId}/requerimientos-baja` con `Content-Type: multipart/form-data`, conteniendo la parte JSON `data` y los binarios `sustentoReubicacion` y `sustentoOpcional`.
11. El backend recibe la petición y ejecuta la validación sintáctica de anotaciones `jakarta.validation` (`@Valid`) sobre el objeto `SolicitudBajaRequestDTO`:  
    - **Si** algún campo obligatorio (`codigoUnico`, `nombreEstacion`, `esReubicacion`, `operatividadGlobal`) falta o no cumple formato: Retorna HTTP `400 Bad Request` con `codigoError=MSG-ERR-012` y detalle de validación.
    - **Sino:** Continúa con el flujo.
12. El backend valida la regla de negocio **`RN-SIT-003`** sobre el archivo `sustentoReubicacion`:  
    - **Si** `esReubicacion = true` y el archivo `sustentoReubicacion` es nulo o viene vacío: Retorna HTTP `400 Bad Request` con `codigoError=MSG-ERR-012: El motivo y sustento de baja es obligatorio` y finaliza la transacción.
    - **Sino:** Continúa con el flujo.
13. El backend valida el tamaño y extensión del archivo `sustentoReubicacion`:  
    - **Si** el tamaño del archivo supera los **10 MB** (10,485,760 bytes) o la extensión no pertenece a `[.pdf, .doc, .docx, .xls, .xlsx]`: Retorna HTTP `400 Bad Request` con `codigoError=MSG-ERR-012` y detalle técnico del archivo rechazado.
    - **Sino:** Continúa con el flujo.
14. El backend inicia un bloque transaccional `@Transactional` y bloquea la fila del sitio en BD con bloqueo pesimista:  
    `SELECT * FROM sitios WHERE id = :sitioId FOR UPDATE;`
15. El backend revalida la no existencia de solicitudes duplicadas en curso para el mismo nodo:  
    - **Si** ya existe un requerimiento con `sitio_id = :sitioId` y `estado_solicitud IN ('PENDIENTE_COMITE', 'EN_EVALUACION')`: Retorna HTTP `409 Conflict` con `codigoError=MSG-ERR-010` y `errorMessage="ms-sitios-inventory: code--> ALREADY_EXISTS:message->El sitio ya cuenta con una solicitud de baja en trámite"`.
    - **Sino:** Continúa con el flujo.
16. El backend genera el código correlativo único de solicitud bajo el patrón:  
    `codigoSolicitud = "REQ-BAJA-" + Year.now().getValue() + "-" + codigoUnico;`
17. El backend prepara el cliente **AWS S3** (`S3Client`) e invoca la operación `PutObject`:  
    - **Bucket:** `telecom-sitios-sustentos-prod`  
    - **Key:** `/sustentos/bajas/{año}/{mes}/{codigoSolicitud}_{nombreArchivoLimpio}`  
    - **Cifrado:** Server-Side Encryption `AES-256` (`ServerSideEncryption.AES256`).
18. El backend valida la respuesta de Amazon S3:  
    - **Si** la subida a S3 falla por timeout o error `5xx`: Realiza rollback transaccional, no persiste en base de datos y retorna HTTP `500 Internal Server Error` con `codigoError=MSG-ERR-001` y `errorMessage="ms-sitios-inventory: code--> INTERNAL:message->Fallo en almacenamiento S3"`.
    - **Sino:** Almacena la URI `s3Uri = "s3://" + bucket + "/" + key` y continúa.
19. El backend ejecuta la inserción transaccional en la tabla `requerimientos_baja`:  
    - `codigo_solicitud = codigoSolicitud`  
    - `sitio_id = sitioId`  
    - `es_reubicacion = true`  
    - `estado_solicitud = 'PENDIENTE_COMITE'`  
    - `comentarios = data.comentarios`  
    - `usuario_solicitante = Header.X-User-Id`
20. El backend ejecuta la inserción en la tabla `sustentos_adjuntos` vinculada al requerimiento:  
    - `requerimiento_id = requerimiento.id`  
    - `s3_key = key`  
    - `mime_type = file.getContentType()`  
    - `peso_bytes = file.getSize()`
21. El backend ejecuta la regla **`RN-SIT-004`** actualizando la operatividad en la tabla `sitios`:  
    - `operatividad_global = 'INOPERATIVO'`
22. El backend realiza el `commit` exitoso de la transacción en **Aurora PostgreSQL**.
23. El backend construye el evento **CloudEvents v1.0** para el tópico Kafka **`telecom.sitios.eventos.v1`** mapeando:  
    - `type = "com.telecom.sitios.baja.solicitud_creada"`  
    - `key = codigoUnico`  
    - `data.codigoSolicitud = codigoSolicitud`  
    - `data.sitioId = sitioId`  
    - `data.codigoUnico = codigoUnico`  
    - `data.nombreEstacion = nombreEstacion`  
    - `data.estadoSolicitud = "PENDIENTE_COMITE"`  
    - `data.s3SustentoUrl = s3Uri`
24. El backend publica el mensaje en el cluster **Amazon MSK (Kafka)**:  
    - **Si** la publicación en Kafka es exitosa (recibe `RecordMetadata` ACK): Continúa.  
    - **Sino (En caso de Timeout o Error en Kafka):** Inserta el registro en la tabla de contingencia `outbox_eventos` y publica el payload en el tópico de reintentos `telecom.sitios.eventos.v1.dlt` para procesamiento diferido, **sin abortar** la respuesta exitosa al usuario.
25. El backend retorna al frontend la respuesta HTTP `201 Created` con:  
    - `codigoSolicitud = codigoSolicitud`  
    - `estadoSolicitud = "PENDIENTE_COMITE"`  
    - `operatividad = "INOPERATIVO"`  
    - `sustentoUrl = s3Uri`  
    - `mensaje = "MSG-SUC-010: El requerimiento de baja para el sitio " + codigoUnico + " ha sido creado correctamente."`
26. El frontend recibe HTTP `201 Created`, despliega el Toast flotante verde con el mensaje `MSG-SUC-010`, cierra el modal y redirige al gestor a la Bandeja de Solicitudes.

---

## 5. Matriz de Endpoints y Parámetros de Entrada (Request)

### 5.1 Endpoint 1: Búsqueda y Resolución de Sitio
* **Método / Ruta:** `GET /api/v1/sitios/busqueda-codigo`

| Parámetro / Campo | Tipo de Dato | Ubicación | Obligatorio | Descripción y Reglas de Validación |
| :--- | :--- | :--- | :---: | :--- |
| **`Authorization`** | String | Header | **Sí** | Token JWT Bearer (`Bearer eyJhbGci...`). |
| **`X-Correlation-Id`** | UUID | Header | **Sí** | Identificador único de trazabilidad distribuida. |
| **`codigo`** | String | Query Param | **Sí** | Código único del sitio a consultar (ej: `SM00484`, regex: `^[A-Z0-9]+$`). |

---

### 5.2 Endpoint 2: Crear Requerimiento de Baja con Reubicación
* **Método / Ruta:** `POST /api/v1/sitios/{sitioId}/requerimientos-baja`
* **Content-Type:** `multipart/form-data`

#### A. Cabeceras (Headers)
| Cabecera | Tipo de Dato | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`Authorization`** | String | **Sí** | Token JWT con claims de usuario y rol `OPERADOR_ADMIN_SITIOS`. |
| **`X-Correlation-Id`** | UUID | **Sí** | Identificador de correlación OpenTelemetry. |
| **`X-User-Id`** | String | **Sí** | Identificador del usuario solicitante (ej: `integratel_operador`). |

#### B. Parámetros de Ruta (Path Params)
| Parámetro | Tipo de Dato | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`sitioId`** | Long / BigInt | **Sí** | Identificador numérico primario del sitio en base de datos. |

#### C. Cuerpo Multipart (Form-Data Parts)
| Parte / Campo | Tipo de Dato | Obligatorio | Ubicación | Descripción y Reglas de Validación |
| :--- | :--- | :---: | :--- | :--- |
| **`data.codigoUnico`** | String | **Sí** | JSON (`data`) | Código único del sitio (ej: `SM00484`). `@NotBlank`. |
| **`data.nombreEstacion`** | String | **Sí** | JSON (`data`) | Nombre de la estación resuelto (ej: `REP_SAN_FERNANDO`). |
| **`data.esReubicacion`** | Boolean | **Sí** | JSON (`data`) | Flag de casuística de reubicación (`true` / `false`). |
| **`data.operatividadGlobal`** | String | **Sí** | JSON (`data`) | Valor forzado a `INOPERATIVO` al ser reubicación. |
| **`data.propietarioValidado`**| String | **Sí** | JSON (`data`) | Debe ser estrictamente `TDP` (`@Pattern(regexp="TDP")`). |
| **`data.comentarios`** | String | No | JSON (`data`) | Observaciones opcionales (máximo 500 caracteres). |
| **`sustentoReubicacion`** | Binary File | **Sí** | Multipart Part | Archivo adjunto obligatorio. Extensiones: `.pdf, .doc, .docx, .xls, .xlsx`. Tamaño máximo: **10 MB** (10,485,760 bytes). |
| **`sustentoOpcional`** | Binary File | No | Multipart Part | Archivo complementario opcional. Extensiones: `.pdf, .xls, .xlsx`. Tamaño máximo: **10 MB**. |

---

## 6. Matriz de Parámetros de Salida (Response)

### 5.1 Respuesta Exitosa: Consulta de Sitio (`200 OK`)
| Campo de Salida | Tipo de Dato | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`sitioId`** | Long | **Sí** | ID interno del sitio en base de datos. |
| **`codigoUnico`** | String | **Sí** | Código identificador del nodo. |
| **`nombreEstacion`** | String | **Sí** | Nombre oficial de la estación. |
| **`estadoGlobal`** | String | **Sí** | Estado del nodo (`ACTIVO`, `SUSPENDIDO`, `INACTIVO`). |
| **`operatividadGlobal`** | String | **Sí** | Operatividad actual (`OPERATIVO`, `INOPERATIVO`). |
| **`propietarioServicio`** | String | **Sí** | Titular del servicio (ej: `TDP`). |
| **`servicios`** | Array[Object] | No | Lista de antenas, enlaces o contratos asociados. |

---

### 5.2 Respuesta Exitosa: Creación de Requerimiento (`201 Created`)
| Campo de Salida | Tipo de Dato | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`codigoSolicitud`** | String | **Sí** | Identificador único de solicitud generado (ej: `REQ-BAJA-2026-00484`). |
| **`sitioId`** | Long | **Sí** | ID del sitio impactado. |
| **`codigoUnico`** | String | **Sí** | Código único del sitio. |
| **`nombreEstacion`** | String | **Sí** | Nombre de la estación. |
| **`estadoSolicitud`** | String | **Sí** | Estado inicial de la solicitud (`PENDIENTE_COMITE`). |
| **`operatividad`** | String | **Sí** | Estado operativo resultante (`INOPERATIVO`). |
| **`sustentoUrl`** | String | **Sí** | URI del archivo de sustento almacenado en Amazon S3. |
| **`mensaje`** | String | **Sí** | Texto oficial de confirmación (`MSG-SUC-010`). |
| **`fechaRegistro`** | ISO-8601 String | **Sí** | Marca de tiempo UTC de creación en formato `YYYY-MM-DDTHH:mm:ssZ`. |

---

### 5.3 Parámetros Estándar de Respuesta de Error (`4xx` / `5xx`)
| Campo de Salida | Tipo de Dato | Obligatorio | Descripción |
| :--- | :--- | :---: | :--- |
| **`codigoError`** | String | **Sí** | Código oficial de error del glosario (`MSG-ERR-001`, `MSG-ERR-010`, `MSG-ERR-012`). |
| **`mensaje`** | String | **Sí** | Descripción entendible del error para el usuario o sistema. |
| **`detalles`** | Array[String] | No | Lista de errores específicos de validación de campos. |
| **`timestamp`** | ISO-8601 String | **Sí** | Marca de tiempo UTC en que ocurrió el error. |
| **`traceId`** | String | **Sí** | ID de trazabilidad distribuida para rastreo en logs de AWS CloudWatch. |

---

## 7. Payloads JSON: Estructura de Request y Responses

### 7.1 Payloads de Consulta (GET)

#### `GET /api/v1/sitios/busqueda-codigo?codigo=SM00484`
Response 200 OK:
```json
{
  "sitioId": 88421,
  "codigoUnico": "SM00484",
  "nombreEstacion": "REP_SAN_FERNANDO",
  "estadoGlobal": "ACTIVO",
  "operatividadGlobal": "OPERATIVO",
  "propietarioServicio": "TDP",
  "servicios": [
    {
      "servicioId": "SRV-102",
      "tipo": "ANTENA_4G",
      "tipoAdquisicion": "PROPIO",
      "propietarioServicio": "TDP"
    }
  ]
}
```

---

### 7.2 Payloads de Creación y Respuestas Exitosas (POST 201)

#### `POST /api/v1/sitios/88421/requerimientos-baja`
**Parte Multipart `data` (application/json):**
```json
{
  "codigoUnico": "SM00484",
  "nombreEstacion": "REP_SAN_FERNANDO",
  "esReubicacion": true,
  "operatividadGlobal": "INOPERATIVO",
  "comentarios": "Solicitud de reubicación hacia nuevo predio norte aprobada por zona técnica.",
  "propietarioValidado": "TDP"
}
```

**Response `201 Created`:**
```json
{
  "codigoSolicitud": "REQ-BAJA-2026-00484",
  "sitioId": 88421,
  "codigoUnico": "SM00484",
  "nombreEstacion": "REP_SAN_FERNANDO",
  "estadoSolicitud": "PENDIENTE_COMITE",
  "operatividad": "INOPERATIVO",
  "sustentoUrl": "s3://telecom-sitios-sustentos-prod/2026/09/SM00484_sustento.pdf",
  "mensaje": "MSG-SUC-010: El requerimiento de baja para el sitio SM00484 - REP_SAN_FERNANDO ha sido creado correctamente.",
  "fechaRegistro": "2026-09-02T13:55:00Z"
}
```

---

### 7.3 Payloads de Respuestas de Error (400, 404, 409, 500)

#### `400 Bad Request` (Error de validación / RN-SIT-003):
```json
{
  "codigoError": "MSG-ERR-012",
  "mensaje": "El sustento de reubicación es obligatorio y debe cumplir con las extensiones permitidas (máx. 10MB).",
  "detalles": [
    "El archivo 'documento.zip' tiene una extensión no permitida.",
    "El peso supera el límite máximo de 10 MB."
  ],
  "timestamp": "2026-09-02T13:55:00Z",
  "traceId": "7c3aed-9876-4321-bcde"
}
```

#### `404 Not Found` (Sitio inexistente):
```json
{
  "codigoError": "MSG-ERR-040",
  "mensaje": "El sitio con código SM00999 no fue encontrado en el inventario activo.",
  "timestamp": "2026-09-02T13:55:00Z",
  "traceId": "7c3aed-9876-4321-bcde"
}
```

#### `409 Conflict` (Violación de Regla de Negocio RN-SIT-001 / RN-SIT-002):
```json
{
  "codigoError": "MSG-ERR-010",
  "mensaje": "El sitio SM00484 no se encuentra en estado ACTIVO o el propietario no corresponde a TDP.",
  "detalles": [
    "Estado actual: INACTIVO (Se requiere ACTIVO o SUSPENDIDO)",
    "Propietario actual: CLARO_OPERADOR (Se requiere TDP)"
  ],
  "timestamp": "2026-09-02T13:55:00Z",
  "traceId": "7c3aed-9876-4321-bcde"
}
```

#### `500 Internal Server Error` (Fallo técnico de BD / S3 / Infraestructura):
```json
{
  "codigoError": "MSG-ERR-001",
  "mensaje": "Error interno del servidor. Por favor intente nuevamente más tarde.",
  "timestamp": "2026-09-02T13:55:00Z",
  "traceId": "7c3aed-9876-4321-bcde"
}
```

---

## 8. Matriz de Mapeo y Sincronización entre Servicios y Kafka

### 8.1 Mapeo Request $\rightarrow$ Persistencia (S3 & PostgreSQL)

| Campo en Request Multipart | Destino Técnico | Tabla / Bucket AWS | Columna / Clave Destino | Transformación / Regla |
| :--- | :--- | :--- | :--- | :--- |
| **`Path.sitioId`** | PostgreSQL | `requerimientos_baja` | `sitio_id` | Mapeo directo de clave foránea. |
| **`data.esReubicacion`** | PostgreSQL | `requerimientos_baja` | `es_reubicacion` | Booleano (`TRUE`). |
| **`data.comentarios`** | PostgreSQL | `requerimientos_baja` | `comentarios` | Texto plano (máx. 500 caracteres). |
| **`Header.X-User-Id`** | PostgreSQL | `requerimientos_baja` | `usuario_solicitante`| Auditoría de usuario creador. |
| *Generado por Backend* | PostgreSQL | `requerimientos_baja` | `codigo_solicitud` | Secuencia: `REQ-BAJA-{YYYY}-{codigoUnico}`. |
| *Estado Inicial* | PostgreSQL | `requerimientos_baja` | `estado_solicitud` | Valor fijo: `PENDIENTE_COMITE`. |
| **`sustentoReubicacion`** | Amazon S3 | `telecom-sitios-sustentos-prod` | `s3_key` | Ruta: `/sustentos/bajas/{año}/{mes}/{codigoSolicitud}_{archivo}`. |
| *Metadata Archivo* | PostgreSQL | `sustentos_adjuntos` | `peso_bytes`, `mime_type` | Extraído del stream multipart antes de subir a S3. |

---

### 8.2 Mapeo Request/Response $\rightarrow$ Evento Asíncrono Kafka

El microservicio toma los datos del Request validado y del Response generado para construir el evento publicado al tópico **`telecom.sitios.eventos.v1`**:

| Campo en el Evento Kafka (`CloudEvents`) | Fuente de Origen del Dato | Descripción en el Mensaje Kafka |
| :--- | :--- | :--- |
| **`id`** | Generado por Spring Boot (`UUID`) | Identificador único del evento emitido. |
| **`source`** | Configuración de Microservicio | `/servicios/ms-sitios-inventory` |
| **`type`** | Constante de Dominio | `com.telecom.sitios.baja.solicitud_creada` |
| **`time`** | `Response.fechaRegistro` | Timestamp UTC ISO-8601 del registro. |
| **`data.codigoSolicitud`** | `Response.codigoSolicitud` | Código correlativo `REQ-BAJA-2026-00484`. |
| **`data.sitioId`** | `Request.sitioId` | ID numérico del sitio. |
| **`data.codigoUnico`** | `Request.data.codigoUnico` | Código único del sitio (`SM00484`). |
| **`data.nombreEstacion`** | `Request.data.nombreEstacion` | Nombre de la estación (`REP_SAN_FERNANDO`). |
| **`data.esReubicacion`** | `Request.data.esReubicacion` | Flag de reubicación (`true`). |
| **`data.estadoSolicitud`**| `Response.estadoSolicitud` | `PENDIENTE_COMITE`. |
| **`data.propietarioServicio`**| `Request.data.propietarioValidado` | `TDP`. |
| **`data.s3SustentoUrl`** | `Response.sustentoUrl` | URI S3 del archivo para que los comités lo descarguen. |
| **`data.usuarioSolicitante`**| `Header.X-User-Id` | Usuario que originó la solicitud. |

---

### 8.3 Mapeo de Respuestas para Servicios Downstream

Los microservicios que consumen este evento utilizan los campos para disparar sus propios procesos de negocio:

```mermaid
flowchart TD
    Event["📡 Evento Kafka: SolicitudBajaSitioCreada"] -->|Consume data.codigoSolicitud + data.sitioId| S1["💳 Microservicio Facturación (ms-bss-billing)"]
    Event -->|Consume data.codigoUnico + data.operatividad| S2["📡 Microservicio Monitoreo NOC (ms-con-noc)"]
    Event -->|Consume data.codigoSolicitud + data.s3SustentoUrl| S3["📋 Microservicio Comités de Revisión (ms-comites)"]

    S1 --> R1["Suspende cobros de mantenimiento y arriendo"]
    S2 --> R2["Silencia alarmas de antenas caídas en nodo"]
    S3 --> R3["Crea ticket de dictamen técnico y financiero"]
```

| Microservicio Consumidor | Campos Consumidos del Evento | Acción Ejecutada en el Sistema Destino |
| :--- | :--- | :--- |
| **`ms-bss-billing` (Facturación)** | `sitioId`, `codigoUnico`, `time` | Suspende el devengo de costos de mantenimiento y alquiler de torre. |
| **`ms-con-noc` (Monitoreo de Red)** | `codigoUnico`, `operatividad: INOPERATIVO` | Pone el nodo en modo mantenimiento para no alertar al NOC. |
| **`ms-comites-revision`** | `codigoSolicitud`, `s3SustentoUrl`, `usuarioSolicitante` | Abre la bandeja de dictamen para que los comités revisen el PDF y aprueben. |

---

## 9. Modelo de Datos y Persistencia (Aurora PostgreSQL)

```mermaid
erDiagram
    SITIOS ||--o{ REQUERIMIENTOS_BAJA : genera
    REQUERIMIENTOS_BAJA ||--|{ SUSTENTOS_ADJUNTOS : contiene

    SITIOS {
        bigint id PK
        varchar codigo_unico UK
        varchar nombre_estacion
        varchar estado_global
        varchar operatividad_global
        varchar propietario_servicio
    }

    REQUERIMIENTOS_BAJA {
        bigint id PK
        varchar codigo_solicitud UK
        bigint sitio_id FK
        boolean es_reubicacion
        varchar estado_solicitud
        text comentarios
        varchar usuario_solicitante
        timestamp fecha_creacion
    }

    SUSTENTOS_ADJUNTOS {
        bigint id PK
        bigint requerimiento_id FK
        varchar tipo_sustento
        varchar s3_key
        varchar mime_type
        bigint peso_bytes
    }
```

---

## 10. Diagrama de Secuencia

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor / Frontend (Angular 17+)
    participant MS as ms-sitios-inventory
    participant S3 as Amazon S3
    participant DB as Aurora PostgreSQL
    participant Kafka as Amazon MSK (Kafka)

    Note over Gestor,MS: Fase 1: Consulta y Resolución de Sitio
    Gestor->>MS: GET /api/v1/sitios/busqueda-codigo?codigo=SM00484
    MS->>DB: SELECT * FROM sitios WHERE codigo_unico = 'SM00484'
    DB-->>MS: Registro sitio (estado: ACTIVO, propietario: TDP)
    MS-->>Gestor: 200 OK (datos del sitio para autocompletar)

    Note over Gestor,Kafka: Fase 2: Registro de Requerimiento de Baja
    Gestor->>MS: POST /api/v1/sitios/88421/requerimientos-baja (Multipart: data + PDF)
    
    rect rgb(240, 245, 255)
        Note over MS,S3: 1. Almacenamiento de Sustento
        MS->>S3: PutObject(bucket, key, fileStream, metadata)
        S3-->>MS: 200 OK (s3Uri confirmada)
    end

    rect rgb(240, 255, 245)
        Note over MS,DB: 2. Transacción Relacional
        MS->>DB: INSERT INTO requerimientos_baja (codigo, sitio_id, estado='PENDIENTE_COMITE', ...)
        MS->>DB: UPDATE sitios SET operatividad_global='INOPERATIVO' WHERE id=88421
        MS->>DB: INSERT INTO sustentos_adjuntos (s3_key, mime_type, ...)
        DB-->>MS: COMMIT Exitoso
    end

    rect rgb(255, 245, 240)
        Note over MS,Kafka: 3. Publicación de Evento Asíncrono
        MS->>Kafka: Publish telecom.sitios.eventos.v1 (CloudEvents v1.0)
        alt Publicación Exitosa
            Kafka-->>MS: ACK RecordMetadata
        else Timeout / Fallo Kafka
            MS->>DB: INSERT INTO outbox_eventos (payload, estado='PENDIENTE')
            MS->>Kafka: Publish telecom.sitios.eventos.v1.dlt
        end
    end

    MS-->>Gestor: 201 Created (codigoSolicitud, INOPERATIVO, MSG-SUC-010)
    Gestor-->>Gestor: Despliega Toast MSG-SUC-010 y redirige a Bandeja
```

---

## 11. Quality Gates y Criterios de Listo (DoR / DoD Técnico)

### Definition of Ready (DoR Técnico - Cumplido)
- [x] Contratos de API REST OpenAPI (GET / POST) documentados con tablas de parámetros de entrada/salida y payloads JSON.
- [x] Códigos HTTP de éxito (`200`, `201`) y error (`400`, `404`, `409`, `500`) con sus mensajes `MSG-ERR-XXX`.
- [x] Matriz de mapeo transaccional hacia Amazon S3, Aurora PostgreSQL y Amazon MSK Kafka.
- [x] Mapeo de consumo para servicios downstream (Facturación, NOC, Comités).

### Definition of Done (DoD Técnico - Cierre de Implementación)
- [ ] Endpoints implementados en Java 21 / Spring Boot 3 con cobertura JUnit 5 $\ge 85\%$.
- [ ] Pruebas de integración con Testcontainers (PostgreSQL, Kafka y LocalStack S3).
- [ ] SonarQube Clean Code Quality Gate superado con 0 vulnerabilidades.
- [ ] Pipeline CI/CD desplegado en AWS Staging.
