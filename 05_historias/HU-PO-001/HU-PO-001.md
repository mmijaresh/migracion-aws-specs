---
id: HU-PO-001
title: Crear Solicitud de Baja de Sitio con Reubicación en Sites Inventory
epic: Sites Inventory / Plan de Obras
bounded_context: sites_inventory
domain: sites_inventory
status: DoR_Ready
priority: High
applicable_business_rules:
  - RN-SIT-001
  - RN-SIT-002
  - RN-SIT-003
  - RN-SIT-004
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
  event_broker: Apache Kafka
  object_storage: AWS S3
---

# HU-PO-001 -- Crear Solicitud de Baja de Sitio con Reubicación en Sites Inventory

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Gestor de Desmontaje / Operador de Infraestructura de Red (Módulo HUBLEAN - Site Inventory)
* **Quiero:** Registrar una solicitud formal de baja de sitio bajo la casuística de reubicación permanente, validando la titularidad TDP, el estado activo del nodo y adjuntando el sustento técnico obligatorio
* **Para:** Detener de manera controlada la operación de antenas y enlaces en la estación origen, registrar la inoperatividad transitoria y derivar el expediente a los Comités de Revisión para habilitar la futura alta del nodo en la nueva ubicación geográfica

## 2. Reglas de Negocio (RN)
* `RN-SIT-001` [Bloqueante]: Solo los sitios cuyo estado actual sea `ACTIVO` o `SUSPENDIDO` permiten registrar solicitud de baja. Si el sitio no está activo, el formulario aplica bloqueo preventivo inmediato de controles. Caso contrario retornar `MSG-ERR-010`.
* `RN-SIT-002` [Bloqueante]: El propietario del servicio del sitio debe ser estrictamente `TDP`. Si pertenece a un operador externo sin convenio activo, la operación queda bloqueada. Caso contrario retornar `MSG-ERR-011`.
* `RN-SIT-003` [Validación]: Al activar la opción de reubicación, la carga del archivo de sustento técnico es estrictamente obligatoria (formatos `.pdf, .doc, .docx, .xls, .xlsx`, máx. 10 MB). Si no se adjunta o supera el tamaño, retornar `MSG-ERR-012`.
* `RN-SIT-004` [Transición]: Al activar el switch de reubicación, la operatividad global del sitio cambia automáticamente a `INOPERATIVO` en la pantalla y en el registro resultante.
* `RN-SIT-005` [Alcance Delimitado]: El flujo de creación de la solicitud finaliza formalmente en la acción de guardado y confirmación del modal. La gestión y visualización de servicios vinculados de terceros queda expresamente excluida de esta historia.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol `ROLE_SITE_INVENTORY_ADMIN` o `ROLE_GESTOR_DESMONTAJE` / Scopes `site-inventory:sites:read` y `site-inventory:requests:write`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/sitios/busqueda-codigo?codigo={codigoUnico}` (Respuesta: 200 OK / 400 Bad Request / 404 Not Found / 409 Conflict)
  * `POST /api/v1/sitios/{sitioId}/requerimientos-baja` (Multipart/form-data: parte JSON `data` y binario `sustentoReubicacion`; Respuesta: 201 Created / 400 Bad Request / 409 Conflict)
* **Modelo Relacional (DDL SQL):**
  * Tablas impactadas: `sitios` (`id`, `codigo_unico`, `nombre_estacion`, `estado_global`, `operatividad_global`, `propietario_servicio`), `requerimientos_baja` (`id`, `codigo_solicitud`, `sitio_id`, `es_reubicacion`, `estado_solicitud`, `comentarios`, `usuario_solicitante`, `fecha_creacion`), `sustentos_adjuntos` (`id`, `requerimiento_id`, `tipo_sustento`, `s3_key`, `mime_type`, `peso_bytes`), `outbox_eventos` (`id`, `aggregate_type`, `payload`, `estado`).
* **Eventos Asíncronos:**
  * Tópico: `telecom.sitios.eventos.v1` (DLT: `telecom.sitios.eventos.v1.dlt`)
  * Evento: `com.telecom.sitios.baja.solicitud_creada` (Estándar CloudEvents v1.0)

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-PO-001 @smoke @happy_path
Scenario: Creación exitosa de requerimiento de baja con reubicación
  Given el usuario con rol "ROLE_GESTOR_DESMONTAJE" está autenticado en Sites Inventory
  And el sitio con código único "SM00484" existe en estado "ACTIVO" con propietario "TDP"
  When el gestor digita el código "SM00484" y el sistema autocompleta el nombre "REP_SAN_FERNANDO"
  And activa el switch de reubicación y la operatividad pasa a "INOPERATIVO"
  And adjunta el archivo obligatorio "REQUERIMIENTO (2).pdf" de 4.5 MB
  And presiona la acción de guardar y confirma el modal con mensaje "MSG-CNF-010"
  Then el sistema crea la solicitud con estado "PENDIENTE_COMITE" y asigna el correlativo "REQ-BAJA-2026-00484"
  And almacena el sustento en el bucket S3 y emite el evento de dominio a Kafka
  And retorna el código de respuesta HTTP 201 Created con mensaje "MSG-SUC-010"

@HU-PO-001 @negative @validation
Scenario: Bloqueo preventivo inmediato por sitio inactivo o propietario no TDP
  Given el usuario está autenticado en el sistema
  When ingresa el código único "SM99999" correspondiente a un sitio en estado "INACTIVO" o de operador externo
  Then el sistema valida inmediatamente el estado y titularidad en tiempo real
  And bloquea de forma preventiva el formulario deshabilitando la carga de sustentos y el switch de reubicación
  And mantiene la acción de guardar permanentemente deshabilitada
  And presenta la alerta informativa "MSG-ERR-010"

@HU-PO-001 @negative @validation
Scenario: Rechazo de carga por sustento mandatorio ausente o archivo que excede 10 MB
  Given el gestor resolvió un sitio válido "SM00484" y activó el switch de reubicación
  When intenta guardar sin haber adjuntado el sustento obligatorio o adjunta un archivo de 15 MB
  Then el sistema detiene el proceso y resalta el componente de carga
  And presenta el mensaje de error "MSG-ERR-012"
  And no despliega el modal de confirmación

@HU-PO-001 @smoke @happy_path
Scenario: Cancelación voluntaria en el modal de confirmación
  Given el formulario contiene datos válidos y el sustento adjunto cargado
  When el gestor presiona guardar y se despliega el modal "MSG-CNF-010"
  And hace clic en la opción de cancelar
  Then el modal se cierra sin persistir ningún cambio en la base de datos
  And los datos y archivos ingresados se conservan intactos en la pantalla

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta backend en resolución de sitio $< 300\text{ ms}$ en $p95$. Procesamiento multipart y subida a S3 $< 2\text{ s}$ para archivos de 10 MB.
* **Cobertura TDD:** Cobertura de pruebas unitarias backend (JUnit 5 / Mockito) y frontend (Jasmine / Karma) $\ge 85\%$. Cero issues bloqueantes en SonarQube.
* **DoR Checklist:** Reglas `RN-SIT` catalogadas en `01_glosario/dominios/sites_inventory.md`, contratos API OpenAPI aprobados, esquema PostgreSQL con Flyway definido, alcance delimitado hasta la acción de guardado.
* **DoD Checklist:** Pruebas BDD automatizadas ejecutadas en verde, almacenamiento en S3 con cifrado SSE-S3 validado, evento CloudEvents publicado en Kafka MSK, PR aprobado por pares y desplegado en ambiente Staging.
