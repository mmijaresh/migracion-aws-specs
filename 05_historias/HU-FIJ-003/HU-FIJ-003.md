---
id: HU-FIJ-003
title: "Configuración de Parámetros de Ingeniería, Complejidad de Diseño y Catálogo de 28 Estaciones"
domain: fija
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-010
  - RN-FIJ-011
  - RN-FIJ-016
  - RN-FIJ-021
  - RN-FIJ-027
  - RN-FIJ-028
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-003 — Configuración de Parámetros de Ingeniería, Complejidad de Diseño y Catálogo de 28 Estaciones

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Administrador de Red Fija** quiero parametrizar los atributos de ingeniería de red (tipo de planta, SLA, unidad promotora, capa de red, factor de medición, costo MO, obligatoriedad de diseño, nivel de complejidad y asignación de las 28 estaciones con candado de protección para estaciones con órdenes activas) para gobernar las reglas de cotización de ingeniería, la obligatoriedad de expedientes técnicos y evitar desconfiguraciones accidentales en campo.

---

## Sección 2: Especificación Funcional

### Parámetros Principales de Ingeniería (Tab 1)

| Parámetro | Tipo | Opciones / Comportamiento |
| :--- | :--- | :--- |
| **Proyecto / Subproyecto** | Selector / Texto | Proyecto padre y nombre formal con sanitización |
| **Tipo Planta** | Select | `PLANTA INTERNA` / `PLANTA EXTERNA` |
| **Tiempo (SLA)** | Select | `30 days` / `60 days` / `90 days` / `180 days` |
| **Promotor** | Select | 10 opciones: `TECNOLOGÍA`, `B2B`, `MAYORISTA`, `CONCESION`, `HFC`, `PLANIFICACION`, `TRANSPORTE`, `FITEL`, `ADMINISTRACION`, `STC` |
| **¿Realiza Diseño?** | Switch | SÍ (exige KMZ, Postes, CTO, EBC) / NO |
| **Tipo Complejidad** | Select | `MEDIA` / `ALTA` / `SIN DISEÑO` / `GENÉRICO` / `BAJA` |
| **Capa de Red** | Select | 11 opciones (Calidad, Fija, Móvil, Obra Pública, PEXT, Redes IP, Sistemas, Transporte, Apagado, O&M, Calidad Core) |
| **Factor Medición** | Select | `UIP`, `TROBA`, `CTO`, `OBRA`, `DEPARTAMENTO`, `SIN FACTOR` |
| **Costo MO Base** | Numérico | Tarifa unitaria base para valorización |
| **Estaciones** | Multiselect | Selección sobre el catálogo oficial de **28 estaciones** con candado activo |

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-FIJ-010` | Hitos Planta Externa | Si es Planta Externa con Diseño = SÍ, exige expedientes KMZ, Postes, CTO, EBC |
| `RN-FIJ-011` | Flujo Directo PIN | Planta Interna opera sin licencias viales de interferencia |
| `RN-FIJ-027` | Candado de Estaciones | Prohibido desvincular una estación si tiene órdenes de compra (PO) en curso |
| `RN-FIJ-028` | Inyección de Actividades | Nivel de complejidad y estación Licencia inyectan kits de partidas automáticos |

---

## Sección 4: Mensajería

- `MSG-FIJ-027`: "No se puede eliminar la estacion '{estacionDesc}', ya que existen obras con más de 1 PO asociada."
- `MSG-FIJ-028`: "Partidas de complejidad y kit de licencias inyectadas automáticamente en el subproyecto."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-003 @smoke
Escenario: Configuración de estaciones y partidas automáticas
  Dado que el gestor configura el subproyecto "Planta Externa FO"
  Cuando selecciona las estaciones "DISEÑO", "FO" y "LICENCIA" con complejidad "ALTA"
  Entonces el sistema asocia las estaciones e inyecta los kits automáticos de licencias (RN-FIJ-028)

@HU-FIJ-003 @negative
Escenario: Bloqueo de desvinculación con PO en curso
  Dado un subproyecto con la estación "DISEÑO" vinculada a obras con órdenes de compra activas
  Cuando el gestor desmarca la estación "DISEÑO" e intenta guardar
  Entonces el sistema bloquea el guardado emitiendo MSG-FIJ-027 (RN-FIJ-027)
```
