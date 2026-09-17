---
id: HU-USR-004
title: "Parametrización Fija: Perfiles Múltiples, Validación Presupuestal Multinivel (Proyecto x Jefatura x Nivel) y Firma de Subproyectos"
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
  - RN-USR-007
  - RN-USR-008
shared_dependencies:
  - fija
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
  - HU-USR-003
---

# HU-USR-004 -- Parametrización Fija: Perfiles Múltiples, Validación Presupuestal Multinivel (Proyecto x Jefatura x Nivel) y Firma de Subproyectos

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Administrador de Seguridad / Gestor Integratel (Módulo HUBLEAN - Gestión de Usuarios)
* **Quiero:** Parametrizar los perfiles operativos del dominio Fija, configurar la matriz escalonada de validación presupuestal (Proyecto x Jefatura Territorial x Nivel) y asociar los roles institucionales y subproyectos habilitados para la firma digital de Actas de Certificación
* **Para:** Garantizar el control granular de autorizaciones sobre el gasto de inversión en obras de red fija a nivel nacional y asegurar el cumplimiento jerárquico secuencial de las firmas de liquidación de proyectos

## 2. Reglas de Negocio (RN)
* `RN-GLO-002` [Bloqueante]: Operación reservada exclusivamente para usuarios autenticados con rol `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` y scope `usuarios:admin:write`.
* `RN-GLO-005` [Gobernanza / Firmas]: El circuito de firmas de actas en obras de Fija exige el cumplimiento estricto de la jerarquía: Nivel 1 (Jefe EECC) $\rightarrow$ Nivel 2 (Supervisor Integratel) $\rightarrow$ Nivel 3 (Jefe TDP) $\rightarrow$ Nivel 4 (Gerente TDP). Ningún nivel superior puede firmar si el anterior no ha visado.
* `RN-USR-006` [Bloqueante / Organizacional]: La asignación de roles de firma de contrata (`Rol 3: Jefe EECC`) queda circunscrita exclusivamente a las obras asignadas a la única Empresa Colaboradora (EECC) a la que pertenece el usuario.
* `RN-USR-007` [Control Presupuestal]: La autorización de gasto se rige por la tupla $\langle \text{Proyecto}, \text{Jefatura Territorial (17)}, \text{Nivel (Ninguno, 1, 2)} \rangle$. Si se define Nivel 1 o 2, es obligatorio seleccionar al menos un proyecto y jefatura. Caso contrario retornar `MSG-ERR-009`.
* `RN-USR-008` [Gobernanza de Firmas]: La habilitación de un Rol de Firma Institucional (Roles 1 a 4) exige asociar al menos un subproyecto activo de red fija. De omitirse, bloquear guardado con `MSG-ERR-010`.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Requiere roles `ROLE_ADMIN_SEGURIDAD` o `ROLE_GESTOR_INTEGRATEL` / Scopes `usuarios:admin:write` y `usuarios:profile:read`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/usuarios/{usuarioId}/parametrizacion-fija` (Respuesta: 200 OK con `ParametrizacionFijaResponseDTO` / 404 Not Found)
  * `PUT /api/v1/usuarios/{usuarioId}/parametrizacion-fija` (Body JSON: `ParametrizacionFijaRequestDTO`; Respuesta: 200 OK / 400 Bad Request / 404 Not Found / 409 Conflict)
* **Modelo Relacional (DDL PostgreSQL Aurora):**
  * Tablas impactadas en esquema `iam`: `usuario_perfiles_fija` (`usuario_id`, `perfil_fija_id`), `usuario_presupuesto_fija` (`usuario_id`, `proyecto_id`, `jefatura_id`, `nivel_validacion`), `usuario_firmas_fija` (`usuario_id`, `rol_firma_id`, `subproyecto_id`), `outbox_eventos`.
* **Eventos Asíncronos Kafka:**
  * Tópico: `telecom.usuarios.eventos.v1`
  * Evento: `com.telecom.usuarios.parametrizacion_fija_actualizada` (CloudEvents v1.0).

## 4. Criterios de Aceptación BDD (Perspectiva QA)

@HU-USR-004 @smoke @happy_path
Scenario: Parametrización exitosa de permisos y niveles presupuestales en red fija
  Given el administrador abre la configuración Fija del usuario "calvarado"
  When selecciona los perfiles "GESTOR_OBRAS_FIJA" y "VALIDADOR_LIQUIDACION"
  And configura la validación presupuestal para el proyecto "FTTH" en jefaturas "Lima Centro" y "Arequipa" con "Nivel 2"
  And asigna el rol de firma "Rol 2 (Jefe TDP)" vinculando los subproyectos "FTTH_B2B" y "RED_PRIMARIA"
  And presiona guardar configuración
  Then el sistema persiste las matrices relacionales en Aurora PostgreSQL
  And publica el evento "com.telecom.usuarios.parametrizacion_fija_actualizada" en Kafka
  And retorna HTTP 200 OK con mensaje "MSG-SUC-004"

@HU-USR-004 @negative @validation
Scenario: Rechazo de rol de firma sin subproyectos asociados
  Given el formulario de parametrización Fija abierto
  When el administrador selecciona el rol de firma "Rol 3 (Jefe EECC)"
  And deja vacío el catálogo de subproyectos a firmar
  Then el sistema bloquea el guardado
  And presenta el mensaje de error "MSG-ERR-010"

@HU-USR-004 @negative @validation
Scenario: Rechazo de nivel presupuestal sin proyectos ni jefaturas asignadas
  Given el formulario de parametrización Fija abierto
  When el administrador marca "Nivel 1" de validación presupuestal
  And no selecciona ningún proyecto ni jefatura territorial
  Then el sistema detiene la transacción
  And emite el mensaje de validación "MSG-ERR-009"

## 5. Requisitos No Funcionales y Criterios DoR / DoD
* **NFR SLA:** Tiempo de respuesta de lectura y persistencia de parametrización $< 200\text{ ms}$ en $p95$.
* **DoR Checklist:** Reglas `RN-USR-007` y `RN-USR-008` validadas en SSOT, catálogo oficial de 17 jefaturas territoriales y 4 roles de firma verificado.
* **DoD Checklist:** Pruebas unitarias y de integración $\ge 85\%$, eventos CloudEvents sincronizados con el microservicio `ms-fija-core`.
