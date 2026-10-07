---
id: HU-MAS-003
title: Gestión del Ciclo de Vida Móvil, Inactivación Lógica (Soft Delete), Reactivación y Auditoría de Movimientos
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-006
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
---

# HU-MAS-003 -- Gestión del Ciclo de Vida Móvil, Inactivación Lógica (Soft Delete), Reactivación y Auditoría de Movimientos

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en Más Despliegue
* **Quiero:** Inactivar lógicamente subproyectos móviles obsoletos, reactivarlos cuando sea necesario y consultar la traza histórica completa de cambios en el modal de log de auditoría
* **Para:** Prevenir la eliminación física accidental de subproyectos históricos, asegurar la inmutabilidad de la información operativa vinculada a obras activas y auditar en tiempo real quién modificó qué parámetro

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría / Inmutabilidad]: Ningún subproyecto puede ser eliminado físicamente (`DELETE` restringido a nivel de base de datos). Toda mutación genera un registro delta en la bitácora de auditoría.
* `RN-GLO-002` [Control de Acceso RBAC]: Solo usuarios con rol administrativo (`ROLE_ADMIN_DESPLIEGUE`) pueden ejecutar las operaciones de Inactivar o Reactivar.
* `RN-GLO-006` [Consistencia Transaccional]: Al inactivar un subproyecto, las obras ya registradas continúan su flujo operativo, pero el sistema bloquea la creación de nuevos Itemplans asociados a dicho subproyecto.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scopes `mas-despliegue:subproyectos:write` y `mas-despliegue:subproyectos:audit:read`.
* **Endpoints API (OpenAPI Contract):**
  * `PATCH /api/v1/mas/subproyectos/movil/{id}/inactivar` → `200 OK` (estado: `INACTIVO`), `409 Conflict` si ya está inactivo.
  * `PATCH /api/v1/mas/subproyectos/movil/{id}/reactivar` → `200 OK` (estado: `ACTIVO`), `409 Conflict` si ya está activo.
  * `GET /api/v1/mas/subproyectos/movil/{id}/log` (Query: `page`, `size`) → `200 OK` con `Page<AuditoriaSubproyectoDTO>` (campos: `fechaHora`, `usuarioResponsable`, `accionRealizada`, `campoModificado`, `valorAnterior`, `valorNuevo`).
* **Modelo Relacional (DDL SQL):**
  * Tabla de auditoría: `auditoria_subproyectos_movil` (`id`, `subproyecto_id`, `fecha_hora` TIMESTAMP, `usuario_responsable` VARCHAR(80), `accion` VARCHAR(30), `campo_modificado` VARCHAR(100), `valor_anterior` TEXT, `valor_nuevo` TEXT).
  * La inactivación actualiza `subproyectos_movil.estado = 'INACTIVO'` y `updated_by`, `updated_at`.
* **Soft Delete Implementation:** Columna `estado` como discriminador lógico. Query de negocio aplica `WHERE estado = 'ACTIVO'` para excluir inactivos en registros de obras nuevas.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-003 @happy_path
Scenario: Inactivación lógica de un subproyecto móvil activo
  Given un subproyecto móvil en estado "ACTIVO" en la grilla
  When el usuario presiona "Inactivar" y confirma en el diálogo MSG-MAS-CNF-003
  Then el subproyecto pasa a estado "INACTIVO"
  And el botón "Editar" queda deshabilitado hasta su reactivación
  And se registra el evento en la bitácora delta de auditoría

@HU-MAS-003 @negative
Scenario: Bloqueo de edición directa sobre registro inactivo
  Given un subproyecto en estado "INACTIVO"
  When el usuario intenta invocar la edición
  Then el sistema rechaza la acción con el mensaje MSG-MAS-ERR-003

@HU-MAS-003 @audit
Scenario: Consulta del historial de cambios delta en modal de log
  Given el usuario hace clic en "Ver Log" de cualquier subproyecto
  Then el modal despliega la tabla de auditoría con columnas: Fecha, Usuario, Acción, Campo, Valor Anterior, Valor Nuevo
```

## 5. Trazabilidad y Dependencias
* **Prerrequisito Funcional:** `HU-MAS-002` (Bandeja DataTable Móvil).
* **Consistencia cross-domain:** Al inactivar, `ms-obras-mas-despliegue` debe rechazar nuevas creaciones de obras referenciando el subproyecto inactivo.
