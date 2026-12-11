---
id: HU-FIJ-017
title: "Registro Individual de Itemplan O&M: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO"
domain: fija
bounded_context: operaciones_mantenimiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
  - HU-FIJ-016
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-040
status: DoR_Ready
last_updated: 2026-09-17
parent_epic: PO-001
sibling_stories:
  - HU-FIJ-016
  - HU-FIJ-018
  - HU-FIJ-019
  - HU-FIJ-020
  - HU-FIJ-021
---

# HU-FIJ-017 — Registro Individual de Itemplan O&M: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO

## Sección 1: Resumen Ejecutivo

**Historia:** Como **Gestor Integratel / Registrador de Averías / Gestor de Mantenimiento** quiero resolver la Empresa Colaboradora (EECC) a partir del selector macro de Territorio en lugar de estar supeditado únicamente a la Central MDF, y validar automáticamente los atributos de infraestructura Coaxial (HFC) o Fibra Óptica (FO) del subproyecto seleccionado, para asignar la contrata mantenedora correcta según el contrato marco territorial de O&M y delimitar las actividades técnicas de reparación permitidas según la tecnología de la planta intervenida.

---

## Sección 2: Especificación Funcional

### 2.1 Selector Macro de Territorio y Cascada de EECC
En las operaciones de O&M, la asignación de la contratista se rige por contratos territoriales macro (por ejemplo: Lima Norte, Lima Sur, Lima Centro, Norte, Sur, Centro, Oriente).
- **Selección de Territorio Macro:** Al elegir el Territorio en el formulario, el sistema dispara la consulta en cascada de contratas autorizadas.
- **Filtrado de EECC:** El catálogo de contratistas se restringe reactivamente a las empresas homologadas que cuentan con contrato de mantenimiento activo en la jurisdicción territorial seleccionada.
- **Central MDF de Referencia:** La central telefónica queda vinculada al territorio seleccionado como referencia de planta física.

### 2.2 Validación Tecnológica Coaxial (HFC) vs Fibra Óptica (FO)
El sistema analiza de forma transparente las estaciones y capacidades asociadas al subproyecto de O&M seleccionado:
- **Tecnología Coaxial (HFC):** Si el subproyecto contempla infraestructura coaxial, se habilitan las tareas de sustitución de cables coaxiales, balanceo de trobas, amplificadores de RF y conectores troncales.
- **Tecnología Fibra Óptica (FO):** Si el subproyecto contempla fibra óptica, se habilitan las tareas de fusión de hilos de fibra, sustitución de mufas ópticas y pruebas de reflectometría (OTDR).
- **Validación de Consistencia:** El subproyecto debe contar con al menos una tecnología configurada; de no detectarse ninguna, el sistema notifica una advertencia operativa impidiendo avanzar.

---

## Sección 3: Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC y Autenticación | Valida sesión activa y credenciales de registrador de O&M. |
| `RN-FIJ-040` | Asignación de Contratista por Territorio y Validación Coax/FO | Resuelve la contratista a partir del macro-territorio y valida la tipología técnica (Coax/FO) según estaciones del subproyecto. |

---

## Sección 4: Mensajería

- **`MSG-FIJ-040`:** "Territorio actualizado: Empresas colaboradoras filtradas para la jurisdicción {territorio}."
- **`MSG-FIJ-040A`:** "Tecnología de red validada: Subproyecto configurado con soporte para {tecnologia_red}."

---

## Sección 5: Criterios de Aceptación BDD

```gherkin
@HU-FIJ-017 @smoke @happy_path
Escenario: Filtrado dinámico de contratas por Territorio Macro
  Dado que el gestor se encuentra en el formulario de Registro O&M
  Cuando selecciona el Territorio "LIMA NORTE"
  Entonces el sistema consulta las contratas con contrato de mantenimiento en Lima Norte
  Y el selector de EECC presenta únicamente las empresas colaboradoras homologadas para dicha jurisdicción

@HU-FIJ-017 @technology @validation
Escenario: Detección y habilitación de actividades para Fibra Óptica
  Dado que el gestor elige un subproyecto de mantenimiento de tendido de fibra
  Cuando el sistema evalúa la configuración técnica del subproyecto
  Entonces valida la presencia de la tecnología Fibra Óptica
  Y emite el mensaje informativo MSG-FIJ-040A habilitando las partidas y actividades de empalme óptico
```
