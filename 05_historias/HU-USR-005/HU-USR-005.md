---
id: HU-USR-005
title: "Parametrización Más Despliegue: Perfiles de Transporte/Móvil, Asignación de Proyectos/Subproyectos a Firmar y Gobernanza EECC"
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
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-USR-006
  - RN-USR-008
shared_dependencies:
  - mas_despliegue
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
  - HU-USR-003
---

# HU-USR-005 -- Parametrización Más Despliegue: Perfiles de Transporte/Móvil, Asignación de Proyectos/Subproyectos a Firmar y Gobernanza EECC

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Seguridad / Gestor Integratel (Módulo HUBLEAN - Gestión de Usuarios)
* **Quiero:** Parametrizar los perfiles de acceso para las operaciones de Más Despliegue (Transporte FO, Red Móvil Celular, Adecuaciones de Sitio) y asociar los roles institucionales junto con los proyectos y subproyectos específicos autorizados para la firma digital de actas
* **Para:** Delimitar las atribuciones operativas en campañas de despliegue masivo y garantizar que la firma de Actas de Certificación móvil esté reservada a los supervisores y contratistas formalmente acreditados en su Empresa Colaboradora

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Bloqueante]: Exige sesión autenticada con rol `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` y scope `usuarios:admin:write`.
* `RN-GLO-005` [Gobernanza / Firmas]: Circuito de firmas jerárquico secuencial de 4 niveles: Nivel 1 (Jefe EECC) $\rightarrow$ Nivel 2 (Supervisor Integratel) $\rightarrow$ Nivel 3 (Jefe TDP) $\rightarrow$ Nivel 4 (Gerente TDP). Ningún firmante superior puede visar sin la previa aprobación del nivel inferior.
* `RN-USR-006` [Bloqueante / Organizacional]: Principio de Contrata Unitaria: todo usuario con rol `Rol 3: Jefe EECC` solo puede suscribir actas de obras que correspondan a su única Empresa Colaboradora empleadora. Intentos de asignación cruzada bloquean con `MSG-ERR-012`.
* `RN-USR-008` [Gobernanza de Firmas]: La asignación de roles de firma en Más Despliegue exige vincular al menos un proyecto y subproyecto de despliegue móvil. De omitirse, bloquear con `MSG-ERR-011`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere roles `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` / Scopes `usuarios:admin:write` y `usuarios:profile:read`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/usuarios/{usuarioId}/parametrizacion-mas-despliegue` (Respuesta: 200 OK con `ParametrizacionDespliegueResponseDTO` / 404 Not Found)
  * `PUT /api/v1/usuarios/{usuarioId}/parametrizacion-mas-despliegue` (Body JSON: `ParametrizacionDespliegueRequestDTO`; Respuesta: 200 OK / 400 Bad Request / 404 Not Found / 409 Conflict)
* **Modelo Relacional (DDL PostgreSQL Aurora):**
  * Tablas impactadas en esquema `iam`: `usuario_perfiles_despliegue` (`usuario_id`, `perfil_despliegue_id`), `usuario_firmas_despliegue` (`usuario_id`, `rol_firma_id`, `proyecto_id`, `subproyecto_id`), `outbox_eventos`.
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.usuarios.eventos.v1`
  * Evento: `com.telecom.usuarios.parametrizacion_despliegue_actualizada` (CloudEvents v1.0).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-USR-005 @smoke @happy_path
Scenario: Parametrización exitosa de perfiles y firmas en Más Despliegue
  Given el administrador abre la configuración Más Despliegue del usuario "calvarado"
  When selecciona los perfiles "GESTOR_DESPLIEGUE_MOVIL" y "SUPERVISOR_CAMPO_MOVIL"
  And asigna el rol "Rol 4 (Supervisor)" con proyectos "MÓVIL" y "TRANSPORTE FO"
  And vincula los subproyectos "5G_RADIO_ACCESS" y "FO_BACKHAUL"
  And presiona guardar configuración
  Then el sistema persiste los privilegios en base de datos
  And publica el evento en Kafka para sincronización con el orquestador móvil
  And retorna HTTP 200 OK con mensaje "MSG-SUC-005"

@HU-USR-005 @negative @validation
Scenario: Rechazo de firma de subproyectos ajenos a la Empresa Colaboradora
  Given un usuario con rol "Rol 3 (Jefe EECC)" vinculado a la contrata "COBRA PERÚ S.A."
  When el administrador intenta asignarle subproyectos ejecutados por otra EECC
  Then el sistema detiene la asignación en base a la regla RN-USR-006
  And presenta el mensaje de error "MSG-ERR-012"

@HU-USR-005 @negative @validation
Scenario: Rechazo por asignación de subproyectos sin proyecto padre
  Given el formulario de parametrización Más Despliegue abierto
  When el administrador selecciona subproyectos pero deja vacío el selector de proyectos
  Then el sistema emite la alerta de validación "MSG-ERR-011"
  And mantiene deshabilitado el guardado

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta $< 200\text{ ms}$ en $p95$ para persistencia relacional.
* **DoR Checklist:** Reglas `RN-USR-006` y `RN-USR-008` en SSOT, catálogo de perfiles y proyectos de Más Despliegue auditado.
* **DoD Checklist:** Pruebas unitarias $\ge 85\%$, eventos Kafka validados por el consumidor del microservicio `ms-despliegue-orchestrator`.
