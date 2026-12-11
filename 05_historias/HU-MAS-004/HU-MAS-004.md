---
id: HU-MAS-004
title: Parametrización Técnica Móvil, Estaciones sin Ancla y Control de Cupos de Itemplan por Fase Anual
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
  - RN-MAS-001
  - RN-MAS-014
status: Validado_Funcional
priority: High
technical_stack:
  frontend: Angular 17+
  backend: Spring Boot 3.x
  database: PostgreSQL
---

# HU-MAS-004 -- Parametrización Técnica Móvil, Estaciones sin Ancla y Control de Cupos de Itemplan por Fase Anual

## 1. Historia de Usuario (Perspectiva Product Owner)
* **Como:** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`) en Más Despliegue
* **Quiero:** Configurar en el Tab 1 del modal de edición los atributos esenciales del subproyecto móvil (Proyecto, Nombre, Tipo de Planta, SLA, Promotor y Estaciones sin Ancla) y parametrizar los cupos máximos de Itemplans por fase anual
* **Para:** Establecer los límites de capacidad operativa anuales y garantizar la correcta tipificación técnica de las obras celulares de Más Despliegue controlando el volumen admisible de registros

## 2. Reglas de Negocio (RN)
* `RN-GLO-001` [Auditoría]: Todo cambio en parámetros técnicos y cupos genera un evento delta en la bitácora de auditoría con usuario y timestamp.
* `RN-MAS-001` [Integridad]: El Subproyecto y el Proyecto deben pertenecer estrictamente al dominio Más Despliegue. La combinación Proyecto+Subproyecto debe ser única.
* `RN-MAS-014` [Control de Capacidad / Bloqueante]: Si `Cantidad Registrada >= Cantidad Planificada` para la fase activa, el sistema bloquea la creación de nuevos Itemplans para dicho subproyecto hasta que un administrador amplíe formalmente la cuota.

## 3. Especificación Técnica (Perspectiva Desarrollador - SDD)
* **Seguridad / Permisos:** Rol `ROLE_ADMIN_DESPLIEGUE` con scope `mas-despliegue:subproyectos:write`.
* **Endpoints API (OpenAPI Contract):**
  * `PUT /api/v1/mas/subproyectos/movil/{id}/datos` → Actualiza los atributos del Tab 1 (parámetros técnicos y cupos de fase). `200 OK` o `422 Unprocessable Entity` (cupo menor que registrado `MSG-MAS-ERR-007`).
  * `GET /api/v1/mas/catalogos/estaciones?tipo=MOVIL` → Lista de estaciones técnicas de Más Despliegue (sin categoría de ancla).
  * `GET /api/v1/mas/catalogos/fases-cupos/{subproyectoId}` → Lista de fases anuales con `cantPlanificada` y `cantRegistrada`.
* **Modelo Relacional (DDL SQL):**
  * Tabla: `subproyectos_movil_cupos_fase` (`id`, `subproyecto_id`, `fase_anio` INT, `cant_planificada` INT, `cant_registrada` INT DEFAULT 0, `es_fase_activa` BOOLEAN).
  * Constraint: `cant_planificada >= 0`. La fase activa es la única con `can_planificada` editable; las históricas son solo lectura.
  * Validación pre-persistencia: `cant_planificada >= cant_registrada` (si se viola, emite `MSG-MAS-ERR-007`).
* **Consulta de Bloqueo (`RN-MAS-014`):** Al crear un Itemplan, `ms-obras-mas-despliegue` invoca internamente: `SELECT cant_planificada - cant_registrada FROM subproyectos_movil_cupos_fase WHERE subproyecto_id = ? AND es_fase_activa = true`. Si el resultado es `<= 0`, bloquea con `MSG-MAS-014`.

## 4. Criterios de Aceptación BDD (Perspectiva QA)

```gherkin
@HU-MAS-004 @smoke @happy_path
Scenario: Configuración de cupo anual para la fase activa 2026
  Given el usuario edita un subproyecto móvil en el Tab 1 "Datos del Sub-Proyecto"
  When ingresa una cantidad planificada de 120 obras para la fase "2026" y guarda
  Then el sistema persiste el cupo anual y habilita la creación de obras hasta dicho límite

@HU-MAS-004 @negative @capacity
Scenario: Bloqueo transaccional al superar el cupo planificado
  Given un subproyecto con 50 obras registradas y cupo planificado de 50 para la fase 2026
  When un gestor intenta crear un nuevo Itemplan para este subproyecto
  Then el sistema bloquea el alta emitiendo el mensaje MSG-MAS-014

@HU-MAS-004 @readonly
Scenario: Las fases históricas pasadas son solo lectura
  Given el usuario visualiza las fases de cupo en el modal
  Then las fases anteriores a 2026 muestran guion "-" en el campo "Cant Planificada" sin permitir edición
```

## 5. Trazabilidad y Dependencias
* **Módulo:** Mantenimiento → Subproyecto → Modal Configuración → Tab 1 "Datos del Sub-Proyecto".
* **Prerrequisito Funcional:** `HU-MAS-002` (Bandeja DataTable).
* **Habilita:** `HU-MAS-005` (Motor de Banderas), `HU-MAS-006` (Firmas), `HU-MAS-007` (Opciones Adicionales).
