---
id: HU-FIJ-242
title: "Especificación Técnica: Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Técnica: HU-FIJ-242 — Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC

## 1. Alcance General y Propósito del Componente

La presente especificación técnica define la arquitectura Cloud-Native, contratos OpenAPI 3.0, modelo relacional en PostgreSQL y diagramas de secuencia para el componente transaccional de dictamen de rechazo de cotizaciones de Planta Interna (`/aprobInterna`), correspondiente al Hito 9.3 de Planta Interna bajo la Épica Madre **HL-133** y Bounded Context **Planta Interna** de Red Fija.

Este microservicio desacopla y moderniza la lógica monolítica legacy contenida en el controlador PHP `controllers/cf_plantaInterna/C_aprobacion_interna.php` (método `asignarGrafoInterna`), reemplazándola por una arquitectura orientada a servicios basada en **Spring Boot 3 (Java 21 LTS)**, persistencia transaccional sobre **Amazon Aurora Serverless v2 (PostgreSQL 15+)**, comunicación asíncrona mediante **Amazon MSK (Apache Kafka)** y un cliente web reactivo desarrollado en **Angular 18+ (LTS)** con soporte de Signals y Angular Material / SweetAlert para confirmaciones directas.

El componente garantiza la atomicidad en la reversión operativa de la cotización, la confirmación modal directa sin campos de motivos ni comentarios, el retorno automático a la bandeja de la empresa colaboradora (EECC) y la inmutabilidad de la bitácora de auditoría.

---

## 2. Datos de Infraestructura y Configuración Cloud

* **Plataforma de Cómputo:** AWS ECS Fargate (`fija-planta-interna-service`).
* **Base de Datos:** Amazon Aurora Serverless v2 (PostgreSQL 15+) con réplica Multi-AZ.
* **Autenticación y Autorización:** AWS Cognito / Spring Security OAuth2 Resource Server con validación asimétrica de tokens JWT (RS256).
* **Broker de Mensajería Asíncrona:** Amazon MSK (Managed Streaming for Apache Kafka).
* **Trazabilidad y Observabilidad:** AWS CloudWatch Metrics / Logs, OpenTelemetry Java Agent, AWS X-Ray Tracer.

### Variables de Configuración de Entorno (Spring Boot `application.yml`)

```yaml
fija:
  planta-interna:
    aprobacion:
      id-tipo-planta: 2
      estado-diseno-id: 2
    kafka:
      topic-dictamen: telecom.fija.planta_interna.dictamen.v1
spring:
  datasource:
    hikari:
      maximum-pool-size: 25
      minimum-idle: 5
      idle-timeout: 300000
      connection-timeout: 20000
      pool-name: FijaPinHikariCP
  jpa:
    open-in-view: false
    hibernate:
      ddl-auto: validate
```

---

## 3. Tabla de Monitoreo de Salud (`/actuator/health`)

| Componente | Indicador / Check | Estado Esperado | Criterio de Falla y Severidad | Acción Mitigatoria Automática |
|---|---|:---:|---|---|
| `db.aurora.write` | `DataSourceHealthIndicator` | `UP` | Conexión caída o latencia > 1000 ms. (Severidad: Crítica). | Alertar a On-Call y conmutar a nodo réplica secundario si aplica. |
| `security.oauth2` | `JwtDecoderHealthCheck` | `UP` | Falla en validación de claves JWKS con AWS Cognito. (Severidad: Alta). | Reintentar conexión con backoff exponencial. |
| `kafka.producer` | `KafkaHealthIndicator` | `UP` | Broker MSK no disponible en timeout de 3000 ms. (Severidad: Media). | Encolar eventos de rechazo en tabla outbox transaccional. |
| `disk.space` | `DiskSpaceHealthIndicator` | `UP` | Espacio libre en contenedor < 10%. (Severidad: Baja). | Disparar alarma CloudWatch para rotación de logs efímeros. |

---

## 4. Narrativa Técnica y Premisas de Arquitectura

El proceso de dictamen de rechazo ejecuta una transacción atómica fuertemente tipificada:

$$\text{Cliente Angular 18} \xrightarrow{\text{POST /dictamen [RECHAZAR]}} \text{Spring Security (Write Scope)} \xrightarrow{\text{Validar SoD + ABAC}} \text{DictamenService}$$
$$\implies \text{Aurora Primary (Atomic Transaction: Log + PTR Status)} \xrightarrow{\text{Kafka Producer}} \text{HTTP 200 OK}$$

### Premisas Técnicas y Códigos de Respuesta
* `Seguridad`: code--> `401`:message->`MSG-FIJ-691: Su sesión ha expirado, ingrese nuevamente al sistema.`
* `Autorización`: code--> `403`:message->`MSG-FIJ-711: Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.` (o `MSG-FIJ-692` si falta scope).
* `Validación de Entrada`: code--> `400`:message->`Petición inválida: el formato del Itemplan o la acción indicada es incorrecta.`
* `Recurso No Encontrado`: code--> `404`:message->`El Itemplan especificado no existe en el sistema.`
* `Conflicto Operativo`: code--> `409`:message->`El expediente ya fue procesado o el Itemplan no se encuentra en estado DISEÑO (ID 2).`
* `Transacción Exitosa`: code--> `200`:message->`MSG-FIJ-717: La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC.`
* `Error Interno`: code--> `500`:message->`Ocurrió un error interno al registrar el dictamen de rechazo.`

---

## 5. Matriz de Endpoints y Parámetros OpenAPI 3.0

| Endpoint | Método | Scopes Requeridos | Propósito y Reglas |
|---|:---:|---|---|
| `/api/v1/fija/planta-interna/cotizaciones/{itemplan}/dictamen` | `POST` | `fija:aprobacion_pin:write` | Procesa atómicamente el dictamen resolutivo (Rechazo o Aprobación) de la cotización de Planta Interna. |

### Parámetros de Ruta (Path Parameters)
* `itemplan` (String, Obligatorio): Código alfanumérico identificador de la obra (expresión regular: `^[0-9]{2}-[0-9]{10}$`, ej. `26-6993469121`).

### Estructura de Seguridad
* **Cabecera de Autenticación:** `Authorization: Bearer {jwt_token}`.
* **Scope OAuth2:** `fija:aprobacion_pin:write` (homologado con Permiso DB ID `59`).
* **Segregación de Funciones (SoD):** El filtro de seguridad `SodAuthorizationFilter` valida que el claim `custom:tipo_usuario` sea `INTERNO_TDP` y no pertenezca a roles de contrata (`127` o `107`).

---

## 6. Esquema de Payloads JSON

### 6.1 Request Payload: POST /cotizaciones/{itemplan}/dictamen (Acción RECHAZAR)

```json
{
  "accion": "RECHAZAR"
}
```

### 6.2 Response 200 OK: Dictamen de Rechazo Conforme

```json
{
  "itemplan": "26-6993469121",
  "estadoPlan": "DISEÑO",
  "mensaje": "MSG-FIJ-717: La cotización ha sido rechazada y devuelta a la Bandeja de Cotización de la EECC.",
  "fechaDictamen": "2026-11-09T14:30:00Z"
}
```

### 6.3 Response 400 Bad Request: Parámetros Inválidos

```json
{
  "timestamp": "2026-11-09T14:30:00Z",
  "status": 400,
  "error": "Bad Request",
  "message": "Petición inválida: el formato del Itemplan o la acción indicada es incorrecta.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

### 6.4 Response 403 Forbidden: Violación de SoD (`MSG-FIJ-711`)

```json
{
  "timestamp": "2026-11-09T14:30:00Z",
  "status": 403,
  "error": "Forbidden",
  "code": "MSG-FIJ-711",
  "message": "Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

### 6.5 Response 401 Unauthorized: Sesión Expirada (`MSG-FIJ-691`)

```json
{
  "timestamp": "2026-11-09T14:30:00Z",
  "status": 401,
  "error": "Unauthorized",
  "code": "MSG-FIJ-691",
  "message": "Su sesión ha expirado, ingrese nuevamente al sistema.",
  "path": "/api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen"
}
```

---

## 7. Matriz de Sincronización y Persistencia

| Entidad / Canal | Destino | Modo | Tipo de Operación | Criterio de Consistencia |
|---|---|:---:|---|---|
| Bitácora de Obra | PostgreSQL Aurora | Síncrono | `INSERT INTO fija.log_planobra` | Registro inmutable de auditoría forense con usuario, timestamp y reversión. |
| Estado PTR | PostgreSQL Aurora | Síncrono | `UPDATE fija.ptr_planta_interna SET estado_ptr = 1` | Habilitación de edición para la contrata colaboradora. |
| Evento Interno de Dictamen | Apache Kafka (MSK) | Asíncrono | `Producer.send()` con acknowledgment `acks=all` | Tópico `telecom.fija.planta_interna.dictamen.v1` con clave de partición `itemplan` para auditoría interna y read-models de bandejas (sin emitir notificaciones a la EECC; consulta directa en plataforma). |

---

## 8. Modelo de Datos Relacional PostgreSQL (DDL SQL Idempotente)

```sql
-- Esquema relacional oficial para Planta Interna
CREATE SCHEMA IF NOT EXISTS fija;

-- Tabla inmutable de Bitácora de Eventos de Obra (log_planobra)
CREATE TABLE IF NOT EXISTS fija.log_planobra (
    id_log BIGSERIAL PRIMARY KEY,
    itemplan VARCHAR(10) NOT NULL REFERENCES fija.planobra(itemplan),
    actividad VARCHAR(100) NOT NULL,
    id_estado_origen INT NOT NULL,
    id_estado_destino INT NOT NULL,
    observaciones TEXT,
    usuario VARCHAR(50) NOT NULL,
    fecha_registro TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Índices de optimización de consulta y trazabilidad
CREATE INDEX IF NOT EXISTS idx_log_planobra_itemplan ON fija.log_planobra (itemplan, fecha_registro DESC);
```

---

## 9. Diagrama de Secuencia E2E en Mermaid Nativo

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor TDP (Browser)
    participant UI as Angular 18 (Client)
    participant GW as AWS API Gateway (Cognito)
    participant Core as fija-planta-interna-service
    participant DB as Amazon Aurora (PostgreSQL)
    participant Kafka as Amazon MSK (Kafka)

    Note over Gestor,Kafka: 1. Confirmación de Dictamen de Rechazo Directo
    Gestor->>UI: Clic en botón "Validación" ([✔]) en la grilla (btnValidacion)
    UI-->>Gestor: Despliega modal "SELECCIONAR UNA OPCIÓN" (mdlSeleccionarOpcion)
    Gestor->>UI: Clic en botón "Rechazar" (btnRechazar)
    UI-->>Gestor: Despliega diálogo confirmación "¿Desea rechazar la cotizacion?" [SI] [NO]
    Gestor->>UI: Clic en botón "SI" (btnConfirmarRechazoSi)
    UI->>UI: Mostrar spinner spnProcesandoRechazo y deshabilitar controles
    UI->>GW: POST /api/v1/fija/planta-interna/cotizaciones/26-6993469121/dictamen
    GW->>GW: Validar token JWT y scope fija:aprobacion_pin:write
    GW->>Core: Enviar payload {"accion": "RECHAZAR"} con Claims TDP
    
    Note over Core,DB: 2. Transacción Atómica de Rechazo (RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-FIJ-011)
    Core->>Core: Validar segregación de funciones SoD (bloqueo contratas)
    Core->>DB: Iniciar Transacción (@Transactional)
    Core->>DB: SELECT * FROM fija.planobra WHERE itemplan = '26-6993469121' FOR UPDATE
    DB-->>Core: Registro de obra en estado 2 (DISEÑO)
    Core->>DB: INSERT INTO fija.log_planobra (itemplan, actividad, id_estado_origen, id_estado_destino, observaciones, usuario) VALUES ('26-6993469121', 'RECHAZO COTIZACION PIN', 2, 2, 'Cotización rechazada por Gestor TDP', 't_gestor')
    Core->>DB: UPDATE fija.ptr_planta_interna SET estado_ptr = 1 WHERE itemplan = '26-6993469121'
    Core->>DB: Commit Transacción
    DB-->>Core: Transacción confirmada
    
    Note over Core,Kafka: 3. Emisión de Evento Asíncrono de Devolución
    Core->>Kafka: Emitir CotizacionRechazadaEvent a telecom.fija.planta_interna.dictamen.v1
    Kafka-->>Core: ACK recibido
    
    Core-->>GW: HTTP 200 OK con mensaje MSG-FIJ-717
    GW-->>UI: HTTP 200 OK
    UI->>UI: Ocultar spinner y cerrar modales mdlConfirmacionRechazo y mdlSeleccionarOpcion
    UI->>UI: Presentar toast tstNotificacionRechazo con MSG-FIJ-717
    UI->>UI: Remover reactivamente la fila cotizada de tblCotizacionesPin
    UI-->>Gestor: Grilla actualizada y confirmación visual de devolución
```

---

## 10. Quality Gates y Criterios de Aceptación Técnicos

* **Cobertura de Pruebas Unitarias e Integración:** $\ge 85\%$ en backend Spring Boot (`@WebMvcTest`, `@DataJpaTest`) y frontend Angular (`jasmine`, `karma`).
* **Análisis Estático SonarQube:** 0 vulnerabilidades, 0 bugs de severidad alta/bloqueante, cobertura de código $\ge 80\%$ (Quality Gate A).
* **SLA de Rendimiento:** Tiempo de respuesta del endpoint de dictamen $p95 < 300\text{ ms}$ bajo concurrencia normal. Emisión asíncrona a Kafka con latencia $< 50\text{ ms}$.
* **Validación Robusta de Parámetros:** Uso mandatorio de `@Valid`, `@NotBlank` sobre el DTO `DictamenRequestDTO`.
* **Tratamiento de Excepciones:** Respuestas de error estructuradas conforme al estándar RFC 7807 (`ProblemDetail`) con correlación única `X-Correlation-Id`.

---

## 11. Lineamientos CoE y Arquitectura Empresarial

* **Gobierno API (`Gobierno API.md`):** Operación de mutación mediante verbo `POST`, URI en kebab-case, nombres en plural, payload estrictamente en JSON y códigos de estado HTTP conformes al estándar REST.
* **Seguridad (`CoE Seguridad.md`):** Principio de menor privilegio, segregación estricta de funciones SoD (bloqueo total a usuarios con perfiles de contrata), validación criptográfica de tokens JWT RS256 con tiempo de vida limitado a 15 minutos.
* **Observabilidad (`CoE Observabilidad.md`):** Emisión de logs estructurados en JSON inyectando `X-Correlation-Id`, trazas distribuidas en AWS X-Ray y contadores de métricas en Micrometer `/actuator/prometheus` (`fija.dictamen.rechazo.count`, `fija.dictamen.rechazo.duration`).
* **DevSecOps (`Lineamiento DevSecOps.md`):** Análisis SAST en pipeline CI/CD, contenedor Docker inmutable escaneado con Trivy y despliegue automatizado en AWS ECS Fargate.
