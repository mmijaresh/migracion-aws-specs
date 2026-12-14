---
id: HU-USR-002
title: Gestión Segura de Credenciales, Modal Cambio de Contraseña, Atajo DNI con Expiración Forzada y Notificación CoE
epic: Mantenimiento de Maestros (HL-134)
bounded_context: seguridad
domain: usuarios
status: Obsoleto
replaced_by: HU-USR-006
priority: N/A
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL Aurora
  event_broker: Apache Kafka MSK
  security: BCrypt / Argon2id
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-002
  - RN-USR-003
shared_dependencies:
  - administracion_usuarios
  - notificaciones
prerequisites:
  - HU-USR-001
---

# HU-USR-002 -- Gestión Segura de Credenciales, Modal Cambio de Contraseña, Atajo DNI con Expiración Forzada y Notificación CoE

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Seguridad / Gestor Integratel (Módulo HUBLEAN - Gestión de Usuarios)
* **Quiero:** Restablecer o actualizar la contraseña de un usuario mediante un diálogo modal seguro, disponiendo de la opción de reseteo rápido asignando el número de documento como contraseña temporal de expiración forzada y despachando una notificación inmediata por correo al titular
* **Para:** Cumplir con las directivas corporativas de ciberseguridad (CoE Seguridad), prevenir contraseñas débiles y garantizar que toda credencial temporal deba ser sustituida obligatoriamente en el primer inicio de sesión del usuario

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Bloqueante]: Exige autenticación activa y rol `ROLE_ADMIN_SEGURIDAD` con scope `usuarios:security:write`. Intentos sin autorización deniegan con `MSG-ERR-001`.
* `RN-USR-002` [Validación / CoE Seguridad]: La contraseña debe cumplir con una longitud mínima de 8 y máxima de 64 caracteres, al menos 1 letra mayúscula, 1 minúscula, 1 dígito y 1 carácter especial (`@$!%*?&#._-`). El hashing es obligatorio mediante BCrypt con factor de costo $\ge 12$. Debe enviarse una notificación por correo al usuario con fecha, hora e IP de origen.
* `RN-USR-003` [Transición / Forzado]: Al aplicar el atajo "Establecer como DNI", el sistema asigna el documento del usuario como clave, activa la bandera `mustChangePassword = true` e intercepta el siguiente inicio de sesión para forzar la actualización antes de habilitar el acceso a los módulos.
* `RN-USR-010` [Integridad de Entrada]: Los campos "Nueva Contraseña" y "Repetir Contraseña" deben ser idénticos tras aplicar `trim()`. De existir discrepancia, la acción de guardado se bloquea emitiendo `MSG-ERR-003`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere rol `ROLE_ADMIN_SEGURIDAD` / Scope `usuarios:security:write`.
* **Endpoints API (OpenAPI Contract):**
  * `POST /api/v1/usuarios/{usuarioId}/credenciales/password` (Body JSON: `{"nuevaPassword": "...", "repetirPassword": "...", "establecerDniTemporal": boolean}`; Respuesta: 200 OK / 400 Bad Request / 401 Unauthorized / 403 Forbidden / 404 Not Found / 409 Conflict)
* **Modelo Relacional (DDL PostgreSQL Aurora):**
  * Columnas en `iam.usuarios`: `password_hash VARCHAR(255)`, `must_change_password BOOLEAN DEFAULT FALSE`, `password_updated_at TIMESTAMPTZ`, `failed_login_attempts INT DEFAULT 0`.
  * Tabla `iam.outbox_eventos`: registro transaccional para Kafka.
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.usuarios.eventos.v1` (Evento: `com.telecom.usuarios.password_actualizado`)
  * Tópico Notificaciones: `telecom.notificaciones.eventos.v1` (Evento: `com.telecom.notificaciones.email_despachado`)

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-USR-002 @smoke @happy_path
Scenario: Restablecimiento rápido con atajo DNI y forzado de cambio
  Given el administrador localiza al usuario "jlopez_cobra" con DNI "41258963" en la bandeja
  When pulsa la acción de cambiar contraseña y se despliega el modal
  And presiona el botón "Establecer como DNI"
  And el sistema despliega el mensaje de advertencia "MSG-WRN-001"
  And el administrador confirma en "MSG-CNF-002"
  Then el sistema almacena el hash de la clave temporal con BCrypt
  And marca la bandera mustChangePassword en verdadero
  And despacha la notificación por correo al buzón corporativo del usuario
  And muestra la notificación de éxito "MSG-SUC-002"

@HU-USR-002 @negative @validation
Scenario: Rechazo por incumplimiento de política de complejidad de contraseña
  Given el modal de cambio de contraseña abierto para el usuario "calvarado"
  When el administrador ingresa la clave "clave123" en ambos campos
  Then el sistema valida reactivamente los requisitos de seguridad
  And resalta el campo en rojo mostrando la alerta "MSG-ERR-004"
  And mantiene deshabilitado el botón "Aceptar"

@HU-USR-002 @negative @validation
Scenario: Rechazo por discrepancia entre contraseñas ingresadas
  Given el modal de cambio de contraseña abierto
  When el administrador ingresa "Temporal@2026" en nueva contraseña y "Temporal@2025" en repetir contraseña
  Then el sistema detecta la no coincidencia en tiempo real
  And presenta el mensaje informativo "MSG-ERR-003"
  And bloquea el envío de la solicitud

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR Criptografía:** Algoritmo BCrypt con factor de costo 12 ($2^{12}$ rondas de hashing), tiempo de hashing entre 250 ms y 400 ms.
* **NFR Tiempos de Entrega:** Despacho asíncrono de evento de notificación a Kafka en $< 50\text{ ms}$.
* **DoR Checklist:** Reglas `RN-USR-002` y `RN-USR-003` catalogadas en SSOT, política de contraseñas alineada a CoE Seguridad.
* **DoD Checklist:** Pruebas BDD en verde, auditoría estática SAST (SonarQube) libre de exposición de credenciales en logs o dumps.
