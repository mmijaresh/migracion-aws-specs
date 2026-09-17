---
id: HU-USR-003
title: Formulario Base de Identidad (Perú), Datos de Contacto Verificados, Unicidad de EECC y Repositorio de Firma Gráfica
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
  - RN-USR-001
  - RN-USR-004
  - RN-USR-005
  - RN-USR-006
shared_dependencies:
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
---

# HU-USR-003 -- Formulario Base de Identidad (Perú), Datos de Contacto Verificados, Unicidad de EECC y Repositorio de Firma Gráfica

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Seguridad / Gestor Integratel (Módulo HUBLEAN - Gestión de Usuarios)
* **Quiero:** Registrar y modificar los datos civiles de filiación e identidad de usuarios conforme a la normativa peruana, verificar su correo corporativo mediante código OTP, asociarlos a su única Empresa Colaboradora empleadora y custodiar su archivo de firma gráfica digitalizada en repositorio seguro
* **Para:** Garantizar la autenticidad civil de las cuentas, mantener la imputación unívoca de responsabilidades contractuales con las contratas y habilitar el estampado automático de rúbricas en las Actas de Certificación de obra

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Bloqueante]: Operación reservada exclusivamente para usuarios autenticados con rol `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` y scope `usuarios:admin:write`.
* `RN-USR-001` [Bloqueante / Integridad]: El documento de identidad debe cumplir con el formato oficial: DNI (exactamente 8 dígitos `^[0-9]{8}$`), Carnet de Extranjería (9 a 12 alfanuméricos) o Pasaporte (6 a 12 alfanuméricos). El número debe ser único para usuarios activos en el sistema. De no cumplir o duplicarse, emitir `MSG-ERR-005` o `MSG-ERR-006`.
* `RN-USR-004` [Funcional / Contacto]: La dirección de correo electrónico debe respetar RFC 5322. Al crearse o modificarse, el sistema despacha un código OTP de 6 dígitos con validez de 15 minutos para su verificación. Si el formato es erróneo, retornar `MSG-ERR-008`.
* `RN-USR-005` [Validación / Storage]: La firma gráfica debe ser archivo rasterizado PNG con transparencia o JPG, tamaño máximo de **2 MB**. Se almacena en AWS S3 privado con cifrado SSE-S3. Si excede tamaño o formato inválido, bloquear con `MSG-ERR-007`.
* `RN-USR-006` [Bloqueante / Organizacional]: Principio de Contrata Unitaria: el usuario solo puede estar adscrito a una única Empresa Colaboradora (EECC) o a TDP interno, prohibiendo la pertenencia simultánea a múltiples contratas.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere roles `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` / Scopes `usuarios:admin:write` y `usuarios:profile:read`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/usuarios` (Multipart/form-data: parte JSON `data` y opcional binario `firma`; Respuesta: 201 Created / 400 Bad Request / 409 Conflict)
  * `PUT /api/v1/usuarios/{usuarioId}` (Multipart/form-data: parte JSON `data` y opcional binario `firma`; Respuesta: 200 OK / 400 Bad Request / 404 Not Found / 409 Conflict)
  * `GET /api/v1/usuarios/{usuarioId}` (Respuesta: 200 OK con `UsuarioDetailDTO` / 404 Not Found)
* **Modelo Relacional (DDL PostgreSQL Aurora):**
  * Tablas impactadas: `iam.usuarios` (`tipo_documento`, `numero_documento`, `nombre`, `apellido_paterno`, `apellido_materno`, `telefono`, `email`, `eecc_id`, `firma_s3_key`, `firma_mime_type`, `email_verificado`), `iam.empresas_colaboradoras`, `iam.outbox_eventos`.
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.usuarios.eventos.v1`
  * Eventos: `com.telecom.usuarios.usuario_creado`, `com.telecom.usuarios.usuario_modificado` (CloudEvents v1.0).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-USR-003 @smoke @happy_path
Scenario: Registro exitoso de nuevo colaborador con rúbrica gráfica digital
  Given el administrador accede al formulario de alta de usuario
  When ingresa el DNI "72145896", nombres "Marco Antonio", apellido paterno "Salas" y materno "Vargas"
  And selecciona la EECC "COBRA PERÚ S.A." y registra el correo "msalas@cobra.com.pe"
  And adjunta el archivo de firma manuscrita "firma_msalas.png" de 450 KB
  And presiona guardar datos
  Then el sistema valida la unicidad del DNI y almacena la firma en Amazon S3
  And persiste el registro en estado "ACTIVO" con correo pendiente de verificación OTP
  And publica el evento "com.telecom.usuarios.usuario_creado" en Kafka
  And retorna HTTP 201 Created con mensaje "MSG-SUC-003"

@HU-USR-003 @negative @validation
Scenario: Rechazo de registro por DNI duplicado
  Given que ya existe un usuario activo con DNI "45879632"
  When el administrador intenta registrar un nuevo colaborador con el DNI "45879632"
  Then el sistema valida la unicidad en tiempo real
  And bloquea el guardado presentando la alerta de error "MSG-ERR-006"

@HU-USR-003 @negative @validation
Scenario: Rechazo de archivo de firma por superar 2 MB de peso
  Given el formulario de datos generales abierto
  When el administrador intenta cargar una imagen de rúbrica "firma_hd.png" de 3.5 MB
  Then el componente de carga detiene la importación
  And presenta el mensaje de error "MSG-ERR-007"

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Validación de unicidad de DNI $< 100\text{ ms}$. Carga multipart y persistencia en S3 $< 1.5\text{ s}$ en $p95$.
* **DoR Checklist:** Reglas `RN-USR-001`, `RN-USR-004`, `RN-USR-005`, `RN-USR-006` en SSOT, contrato multipart OpenAPI definido.
* **DoD Checklist:** Pruebas unitarias y de integración en verde ($\ge 85\%$), almacenamiento en S3 verificado con SSE, evento Kafka publicado.
