---
id: HU-MAS-002
title: Bandeja DataTable Móvil, Paginación, Filtros y Exportación Multiformato en Más Despliegue
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-001
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
---

# HU-MAS-002 -- Bandeja DataTable Móvil, Paginación, Filtros y Exportación Multiformato en Más Despliegue

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en el módulo Más Despliegue
* **Quiero:** Visualizar, filtrar, paginar y exportar el catálogo completo de subproyectos móviles en una grilla interactiva reactiva con herramientas de exportación multiformato (CSV, Excel, PDF, Imprimir, Copiar)
* **Para:** Garantizar la consulta rápida y gobernada de las configuraciones operativas, SLAs, responsables técnicos y estados de cada subproyecto móvil de Más Despliegue

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría]: Todos los registros del DataTable cuentan con metadatos de auditoría del sistema (usuario creador, timestamps de creación y última modificación).
* `RN-GLO-002` [Control de Acceso RBAC]: Acceso restringido exclusivamente a usuarios con rol administrativo (`ROLE_ADMIN_DESPLIEGUE`). Usuarios sin dicho perfil recibirán HTTP 403 Forbidden.
* `RN-MAS-001` [Integridad de Datos]: La grilla valida la coherencia entre el proyecto padre y sus subproyectos hijos móviles. Los datos mostrados corresponden únicamente al dominio Más Despliegue.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scope `mas-despliegue:subproyectos:read` y `mas-despliegue:subproyectos:export`.
* **Endpoints API (OpenAPI Contract):**
  * `GET /api/v1/mas/subproyectos/movil` (Query params: `q`, `page`, `size`, `sort`) → `200 OK` con `Page<SubproyectoMovilDTO>`. Los 13 campos tabulares mapeados a DTO: `nro`, `proyecto`, `subproyecto`, `tipoPlanta`, `paquetizado`, `tiempoSla`, `gerencia`, `promotor`, `supervisor`, `jefeTdp`, `gerente`, `estado`, y flag de acciones.
  * `GET /api/v1/mas/subproyectos/movil/exportar/csv` → `200 OK` (`text/csv; charset=UTF-8-BOM`).
  * `GET /api/v1/mas/subproyectos/movil/exportar/excel` → `200 OK` (`application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`).
  * `GET /api/v1/mas/subproyectos/movil/exportar/pdf` → `200 OK` (`application/pdf`), orientación landscape.
* **Modelo Relacional (DDL SQL):**
  * Tabla: `subproyectos_movil` (`id`, `proyecto_id`, `nombre_subproyecto`, `tipo_planta`, `paquetizado` BOOLEAN DEFAULT FALSE, `tiempo_sla` VARCHAR(20), `gerencia`, `promotor`, `supervisor_id`, `jefe_tdp_id`, `gerente_id`, `estado` VARCHAR(20) DEFAULT 'ACTIVO', `created_by`, `created_at`, `updated_by`, `updated_at`).
  * Índices: `idx_subproyectos_movil_estado` en `(estado)`, `idx_subproyectos_movil_proyecto` en `(proyecto_id)`.
* **Eventos Asíncronos / Observabilidad:**
  * Operación síncrona de consulta. Métricas Micrometer: `mas.subproyectos.movil.query.latency`, `mas.subproyectos.movil.export.count`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-002 @smoke @happy_path
Scenario: Carga y visualización del catálogo de subproyectos móviles
  Given un usuario con rol "ROLE_ADMIN_DESPLIEGUE" accede al módulo "Mantenimiento Subproyecto"
  When selecciona la pestaña "MÓVIL"
  Then el sistema renderiza la grilla con las 13 columnas operativas
  And carga por defecto la paginación a 10 registros ordenados por Proyecto y Subproyecto

@HU-MAS-002 @export
Scenario: Exportación del dataset filtrado a formato Excel
  Given el usuario aplica filtro de texto "5G" en el buscador general
  When presiona el botón "Excel (.xlsx)"
  Then el sistema genera y descarga un archivo .xlsx con las filas coincidentes

@HU-MAS-002 @security
Scenario: Denegación de acceso a usuario sin perfil administrativo
  Given un usuario sin rol "ROLE_ADMIN_DESPLIEGUE" intenta acceder al tab Móvil
  Then el sistema retorna HTTP 403 Forbidden con el mensaje MSG-MAS-020
```

## 5. Trazabilidad y Dependencias
* **Módulo Funcional:** Mantenimiento → Subproyecto → Pestaña MÓVIL.
* **Prerrequisito Funcional:** `HU-USR-001` (Gestión de Usuarios y Roles).
* **Habilita:** `HU-MAS-003` (Ciclo de Vida), `HU-MAS-004` a `HU-MAS-007` (Edición modal).
