# Lineamientos del Arquetipo Spring Boot en AWS (Punto B - To-Be)

> **Propósito:** Guía de convenciones para la autogeneración e implementación de microservicios en Spring Boot 3.x / Java 21 sobre AWS. La IA utiliza estas reglas para redactar las Secciones Técnicas de las Historias de Usuario.

---

## ☕ 1. Estándar de Microservicios Spring Boot

### 1.1 Estructura del Arquetipo Corporativo
```text
com.telecom.sitios.[modulo]/
│
├── 📁 controller/          # Endpoints REST (@RestController, @RequestMapping)
│   └── SitiosBajaController.java
├── 📁 service/             # Interfaces e implementaciones de negocio (@Service)
│   └── SitiosBajaService.java
├── 📁 repository/          # Interfaces Spring Data JPA (@Repository)
│   └── SolicitudBajaRepository.java
├── 📁 model/               # Entidades JPA (@Entity, @Table)
│   └── SolicitudBajaEntity.java
├── 📁 dto/                 # Contratos inmutables de entrada y salida
│   ├── request/            # SolicitudBajaRequestDTO.java (@Valid)
│   └── response/           # SolicitudBajaResponseDTO.java
├── 📁 exception/           # Manejador global (@RestControllerAdvice)
│   └── GlobalExceptionHandler.java
└── 📁 event/               # Publicador de eventos a Kafka
    └── SitiosEventPublisher.java
```

---

## 📡 2. Convenciones de APIs REST

1. **Rutas y Métodos:**
   - Recursos en plural y formato `kebab-case`: `/api/v1/sitios/{sitioId}/requerimientos-baja`.
   - `GET`: Consultas e inventario.
   - `POST`: Creación de solicitudes y transiciones de estado.
2. **Campos JSON:**
   - Formato estricto `camelCase` (ej: `codigoUnico`, `nombreEstacion`, `esReubicacion`).
   - Fechas en formato ISO-8601 UTC (`YYYY-MM-DDTHH:mm:ssZ`).
3. **Validaciones de Entrada (`jakarta.validation`):**
   - `@NotBlank(message = "MSG-ERR-012")`
   - `@NotNull`, `@Size(max = 500)`
4. **Respuestas HTTP Estándar:**
   - `200 OK`: Consulta exitosa.
   - `201 Created`: Solicitud creada con éxito (retorna objeto con ID y mensaje `MSG-SUC-010`).
   - `400 Bad Request`: Error de validación o datos faltantes (`MSG-ERR-012`).
   - `409 Conflict`: Violación de regla de negocio (`MSG-ERR-010`, `MSG-ERR-011`).
   - `500 Internal Error`: Error no controlado (`MSG-ERR-001`).

---

## 🗄️ 3. Persistencia en Amazon Aurora PostgreSQL
- Tablas en `snake_case` y plural: `requerimientos_baja`, `sitios`, `sustentos_adjuntos`.
- Claves primarias numéricas `BIGSERIAL` / `BIGINT` o `UUID v4`.
- Auditoría estándar en todas las entidades: `fecha_creacion`, `usuario_creacion`, `fecha_modificacion`, `estado_registro`.

---

## ☁️ 4. Servicios Cloud AWS
- **Amazon S3:** Bucket `telecom-sitios-sustentos-prod` con SSE-S3. La carga se orquesta vía Multipart en el microservicio o Presigned URLs de subida directa.
- **Amazon MSK (Kafka):** Eventos de integración asíncrona hacia Facturación y Monitoreo bajo el estándar CloudEvents v1.0.
