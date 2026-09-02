# Stack Tecnológico Corporativo (Arquitectura Cloud AWS To-Be)

> **Propósito:** Define las tecnologías, frameworks, versiones y estándares oficiales aprobados para la nueva plataforma en Amazon Web Services (AWS).  
> **Uso:** Guía vinculante para desarrolladores Backend, Frontend, DevOps y para la autogeneración de especificaciones técnicas por la IA.

---

## 🏛️ 1. Matriz de Tecnologías y Estándares Oficiales

| Capa / Componente | Tecnología Seleccionada | Versión Mínima | Rol y Justificación Técnica |
| :--- | :--- | :---: | :--- |
| **Lenguaje Backend** | **Java** | **21 LTS** | Soporte a Virtual Threads (Project Loom), Record Patterns y rendimiento empresarial. |
| **Framework Backend** | **Spring Boot** | **3.3.x** | Soporte nativo Jakarta EE 10, observabilidad integrada y Spring Cloud AWS v3. |
| **Frontend Web** | **Angular** | **17+** | Arquitectura basada en Standalone Components, Signals y TypeScript 5+. |
| **Base de Datos Relacional** | **Amazon Aurora PostgreSQL** | **16.x** | Motor relacional cloud escalable, compatible con ACID, replicación multi-AZ y JSONB. |
| **Event Streaming / Mensajería**| **Amazon MSK (Apache Kafka)** | **3.7+** | Integración asíncrona desacoplada con estándar CloudEvents v1.0 y tópicos DLT. |
| **Almacenamiento de Objetos** | **Amazon S3** | N/A | Repositorio de archivos, sustentos técnicos y adjuntos con cifrado SSE-S3. |
| **Autenticación y Seguridad** | **OAuth2 / OIDC / JWT** | RFC 7519 | Tokens JWT Bearer transmitidos vía `Authorization` y roles RBAC corporativos. |
| **Observabilidad y Trazabilidad**| **OpenTelemetry + Micrometer** | 1.30+ | Trazas distribuidas vía `X-Correlation-Id`, métricas y logs en AWS CloudWatch. |
| **Monitoreo y Salud** | **Spring Boot Actuator** | 3.3.x | Endpoints estandarizados `/actuator/health`, `/actuator/info` y `/actuator/metrics`. |
| **Contenedores y Runtime** | **Docker / Amazon EKS** | K8s 1.29+ | Contenedores base Eclipse Temurin 21 distroless desplegados en clúster Kubernetes EKS. |
| **Migraciones de Base de Datos**| **Flyway** | 10.x | Control de versiones de esquemas y DDL en PostgreSQL (`V1__...sql`). |

---

## 🌐 2. Estándares de Integración y Comunicación

### 2.1 APIs RESTful Sincrónicas (HTTP/S)
* **Protocolo:** HTTPS / TLS 1.3 mandatorio.
* **Formato de Carga:** JSON UTF-8 (`application/json`) y `multipart/form-data` para carga de archivos.
* **Nomenclatura de URLs:** Recursos en plural y minúsculas con guiones medios (`/api/v1/sitios/{sitioId}/requerimientos-baja`).
* **Nomenclatura de Atributos:** Formato estricto `camelCase` en requests y responses.
* **Códigos HTTP Oficiales:**
  * `200 OK`: Consulta exitosa con cuerpo de datos.
  * `201 Created`: Recurso creado exitosamente (retorna correlativo y mensaje `MSG-SUC`).
  * `400 Bad Request`: Error de validación de sintaxis o campos faltantes (`MSG-ERR-012`).
  * `404 Not Found`: Recurso inexistente en base de datos (`MSG-ERR-040`).
  * `409 Conflict`: Violación de regla de negocio (`RN-SIT-001`, `RN-SIT-002`).
  * `500 Internal Server Error`: Fallo técnico de infraestructura (`MSG-ERR-001`).

### 2.2 Eventos Asíncronos (Amazon MSK / Kafka)
* **Estándar de Eventos:** **CloudEvents v1.0** en formato JSON.
* **Estructura de Tópicos:** `telecom.<dominio>.<evento>.v<version>` (ej: `telecom.sitios.eventos.v1`).
* **Resiliencia y Manejo de Errores:**
  * Implementación del patrón **Transactional Outbox** para evitar pérdidas entre PostgreSQL y Kafka.
  * Tópicos de descarte **DLT (Dead Letter Topic)**: `telecom.sitios.eventos.v1.dlt` con premisa de error `{Servicio}: code--> {code}:message->{message}`.

---

## 📦 3. Almacenamiento de Archivos (Amazon S3)

* **Convención de Nombres de Buckets:** `telecom-<dominio>-<entorno>-<region>` (ej: `telecom-sitios-sustentos-prod`).
* **Estructura de Claves (S3 Keys):**
  `/sustentos/<tipo_tramite>/<año>/<mes>/<codigo_solicitud>_<nombre_archivo>`
* **Seguridad:** Bloqueo total de acceso público (Block Public Access) y cifrado en reposo SSE-S3 habilitado.
