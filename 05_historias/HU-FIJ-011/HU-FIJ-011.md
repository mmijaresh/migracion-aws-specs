---
id: HU-FIJ-011
title: "Interfaz de Captura de Registro Itemplan Fija: Modo Mantenimiento, Cascada Proyecto-Subproyecto, Contexto Presupuestal y Cupos Preventivos"
domain: fija
bounded_context: gestion_obras
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-003
  - HU-FIJ-005
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-038
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-011 — Interfaz de Captura, Modo Mantenimiento, Cascada Proyecto-Subproyecto y Cupos Preventivos

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Gestor de Obra / Gestor OO.PP** quiero acceder al formulario de alta de Itemplan Fija con verificación previa de modo mantenimiento (kill-switch), seleccionar Proyecto y Subproyecto en cascada, visualizar en tiempo real el contexto presupuestal de cupo en la fase activa y recibir alerta preventiva si el cupo está saturado antes de avanzar para evitar registros en módulos bloqueados y prevenir sobrecostos presupuestales.

---

## Sección 2: Especificación Funcional

### Controles de Entrada y Validación Preventiva

| Campo / Control | Tipo | Obligatorio | Comportamiento Funcional |
| :--- | :--- | :---: | :--- |
| **Interceptor Mantenimiento** | Sistema | Sí | Si está activo, deshabilita el formulario y despliega `MSG-FIJ-034` (`RN-FIJ-034`) |
| **Proyecto** | Selector Dropdown | Sí | Filtra proyectos activos elegibles. Dispara cascada de subproyectos |
| **Subproyecto** | Selector Dependiente | Sí | Carga subproyectos del proyecto. Consulta cupo de la fase activa |
| **Panel de Cupo en Pantalla** | Indicador Solo Lectura | No | Muestra Cantidad Planificada vs Cantidad Registrada para la fase 2026 |
| **Validación Preventiva Cupo**| Bloqueo UI | Bloqueante | Si `cantRegistrada >= cantPlanificada`, deshabilita el avance con `MSG-FIJ-038A` (`RN-FIJ-038`) |
| **Fase** | Texto Solo Lectura | Sí | Fijado automáticamente en el año en curso (`2026`) |
| **Fecha de Inicio** | Datepicker | Sí | Dispara cálculo automático de Fecha Prevista (`RN-FIJ-038`) |
| **Fecha Prevista de Ejecución**| Calculado / Editable | Sí | `Fecha Inicio + SLA Días` del subproyecto. Notifica con `MSG-FIJ-038B` |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles GESTOR, GESTOR DE OBRA y GESTOR OO.PP |
| `RN-FIJ-034` | Modo Mantenimiento Kill-Switch | Bandera activa bloquea de forma transversal la carga del formulario |
| `RN-FIJ-038` | Cupo Preventivo y Proyección SLA | Bloquea avance si cupo está agotado. Proyecta fecha prevista = inicio + SLA |

---

## Sección 4: Mensajería

- `MSG-FIJ-034`: "El modulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes."
- `MSG-FIJ-038A`: "Cupo preventivo agotado: El subproyecto {subproyecto} no cuenta con capacidad planificada disponible en la fase {fase}. Cupo planificado: {cantPlanificada} / Cupo registrado: {cantRegistrada}."
- `MSG-FIJ-038B`: "Fecha prevista de ejecucion calculada automaticamente ({fecha_prevista}) en base al SLA de {dias} dias del subproyecto seleccionado."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-011 @smoke @happy_path
Escenario: Carga exitosa con cupo disponible y cálculo de SLA
  Dado que el gestor accede a Registro de Obra Fija con modo mantenimiento inactivo
  Cuando selecciona el Proyecto "Planta Externa" y Subproyecto con cupo disponible
  Y completa la Fecha de Inicio "2026-10-01"
  Entonces el sistema habilita el botón de avance
  Y proyecta la Fecha Prevista sumando los días de SLA del subproyecto (RN-FIJ-038)

@HU-FIJ-011 @negative
Escenario: Bloqueo preventivo en interfaz por cupo agotado
  Dado que el gestor selecciona un subproyecto con cupo saturado en la fase 2026
  Cuando el formulario evalúa la capacidad
  Entonces deshabilita el avance y despliega la alerta MSG-FIJ-038A (RN-FIJ-038)
```
