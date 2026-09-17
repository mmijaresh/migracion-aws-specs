---
id: HU-USR-001
title: Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital
epic: Mantenimiento de Maestros (HL-134)
bounded_context: administracion_usuarios
domain: usuarios
status: DoR_Ready
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL Aurora
  event_broker: Apache Kafka MSK
  object_storage: AWS S3
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-006
  - RN-USR-005
shared_dependencies:
  - seguridad
  - firmas_digitales
prerequisites: []
---

# HU-USR-001 -- Bandeja DataTable de Usuarios, Búsqueda Multicriterio, Soft Delete y Descarga de Firma Digital

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Seguridad / Gestor Integratel (Módulo HUBLEAN - Gestión de Usuarios)
* **Quiero:** Visualizar, filtrar de forma reactiva, paginar, alternar el estado operativo (Soft Delete) y exportar en múltiples formatos (CSV, Excel, PDF) la nómina de usuarios del sistema, así como inspeccionar y descargar sus rúbricas digitales almacenadas
* **Para:** Garantizar el control centralizado de identidades de todo el personal interno de Telefónica y de las Empresas Colaboradoras (EECC), manteniendo la integridad referencial histórica sin eliminación física de registros y asegurando la disponibilidad de firmas para certificaciones de obra

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Bloqueante]: Prerrequisito de autenticación JWT y posesión activa de rol administrativo (`ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL`) con scopes `usuarios:profile:read` y `usuarios:admin:write`. Si el token es inválido o no posee los permisos requeridos, denegar acceso inmediato con `MSG-ERR-001`.
* `RN-GLO-006` [Validación]: Las exportaciones multiformato (CSV, Excel, PDF) deben respetar la codificación corporativa UTF-8 con BOM, límites de paginación y estructura de columnas definidas. Si el volumen supera los límites de memoria, procesar vía streaming.
* `RN-USR-005` [Validación / Almacenamiento]: La descarga de rúbrica digital opera exclusivamente sobre archivos rasterizados autorizados (`.png`, `.jpg`, máx. 2 MB) custodiados en repositorio AWS S3 privado mediante URLs prefirmadas de vigencia corta (15 min). Si el usuario no tiene firma cargada, deshabilitar la acción y mostrar etiqueta informativa sin invocar el storage. Caso contrario o falla retornar `MSG-ERR-002`.
* `RN-USR-009` [Transición / Soft Delete]: Los usuarios nunca se eliminan físicamente de la base de datos. La desactivación conmuta el estado operativo a `INACTIVO`, revoca de inmediato todas las sesiones activas en el identity provider y conserva intacta la trazabilidad histórica de obras y firmas previas.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere roles `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` / Scopes `usuarios:profile:read` y `usuarios:admin:write`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/usuarios` (Query params: `search`, `eeccId`, `estado`, `page`, `size`, `sort`; Respuesta: 200 OK Paginada / 400 Bad Request / 401 Unauthorized / 403 Forbidden)
  * `PATCH /api/v1/usuarios/{usuarioId}/estado` (Body JSON: `{"estado": "ACTIVO" | "INACTIVO"}`; Respuesta: 200 OK / 400 Bad Request / 404 Not Found / 409 Conflict)
  * `GET /api/v1/usuarios/{usuarioId}/firma` (Respuesta: 200 OK con JSON conteniendo `presignedUrl` y metadatos de expiración / 404 Not Found)
  * `GET /api/v1/usuarios/exportar` (Query params: `formato=csv|xlsx|pdf`, `search`, `estado`; Respuesta: 200 OK con binary stream `application/octet-stream`)
* **Modelo Relacional (DDL PostgreSQL Aurora):**
  * Tablas impactadas: `usuarios` (`id`, `username`, `nombre`, `apellido_paterno`, `apellido_materno`, `tipo_documento`, `numero_documento`, `eecc_id`, `estado`, `email`, `firma_s3_key`, `firma_mime_type`, `created_at`, `updated_at`), `empresas_colaboradoras` (`id`, `razon_social`, `ruc`, `estado`), `outbox_eventos` (`id`, `aggregate_type`, `payload`, `estado`).
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.usuarios.eventos.v1` (DLT: `telecom.usuarios.eventos.v1.dlt`)
  * Evento: `com.telecom.usuarios.estado_actualizado` (CloudEvents v1.0)

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-USR-001 @smoke @happy_path
Scenario: Búsqueda reactiva y paginada de usuarios en la grilla
  Given el usuario con rol "ROLE_ADMIN_SEGURIDAD" está autenticado en HubLean
  When accede a la bandeja de gestión de usuarios en "Mantenimiento -> Gestión de Usuarios"
  And selecciona la paginación de "15" registros por página
  And escribe "cobra" en el buscador general
  Then el sistema filtra reactivamente los usuarios pertenecientes a la EECC "COBRA PERÚ S.A." o cuyo username contenga el término
  And presenta las columnas "ID", "USUARIO", "NOMBRE", "APELLIDOS", "DNI", "EECC", "ESTADO" y "FIRMA"

@HU-USR-001 @happy_path
Scenario: Conmutación de estado a Inactivo (Soft Delete) con confirmación modal
  Given el administrador visualiza al usuario "jlopez_cobra" en estado "ACTIVO"
  When pulsa la acción de desactivar usuario
  And el sistema despliega el modal de confirmación con mensaje "MSG-CNF-001"
  And el administrador confirma la operación
  Then el sistema actualiza el estado a "INACTIVO" en base de datos sin borrar el registro
  And publica el evento "com.telecom.usuarios.estado_actualizado" en el tópico Kafka "telecom.usuarios.eventos.v1"
  And muestra la notificación de éxito "MSG-SUC-001" con badge rojo de estado inactivo

@HU-USR-001 @validation
Scenario: Intento de descarga de firma en usuario sin rúbrica registrada
  Given un usuario registrado en la grilla que tiene el indicador "Sin Firma"
  When el administrador intenta interactuar con el control de descarga
  Then el sistema mantiene deshabilitado el disparador de descarga
  And en caso de petición directa a la API retorna HTTP 404 Not Found con código "MSG-ERR-002"

@HU-USR-001 @smoke @happy_path
Scenario: Exportación de la nómina completa a formato Excel
  Given la bandeja contiene 250 registros de usuarios activos e inactivos
  When el administrador presiona la opción "Exportar Excel"
  Then el sistema genera y descarga un archivo binario ".xlsx" en UTF-8 con cabeceras estilizadas
  And el tiempo de respuesta de descarga es inferior a 2 segundos

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta de consulta paginada $< 250\text{ ms}$ en $p95$ para 50,000 registros indexados por `username`, `numero_documento` y `eecc_id`.
* **Seguridad:** URLs prefirmadas de S3 con tiempo de expiración estricto de 15 minutos y canal HTTPS TLS 1.3.
* **Cobertura TDD:** Cobertura de pruebas unitarias $\ge 85\%$ en Spring Boot (JUnit 5, Mockito) y Angular (Jasmine/Karma).
* **DoR Checklist:** Reglas catalogadas en `01_glosario/reglas_negocio/usuarios.md` (`RN-USR-005`, `RN-GLO-002`, `RN-GLO-006`), contratos OpenAPI definidos, DDL PostgreSQL auditado.
* **DoD Checklist:** Pruebas BDD en verde, auditoría SonarQube sin vulnerabilidades críticas, evento Kafka validado con esquema CloudEvents, pipeline CI/CD aprobado.
