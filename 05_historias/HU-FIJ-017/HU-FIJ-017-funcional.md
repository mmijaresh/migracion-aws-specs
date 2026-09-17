---
id: HU-FIJ-017
title: "Especificación Funcional: Registro de Itemplan O&M - Territorio, Contratista y Tipología Coax/FO"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-040
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-017 — Especificación Funcional: Territorio, Contratista y Tipología Coax/FO

## 1. Identificación y Actores

- **Código:** HU-FIJ-017
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Asignación Territorial y Tecnológica
- **Actores:**
  - **Gestor Integratel / Registrador de Averías:** Responsable de definir la ubicación territorial de la obra y asignar la contratista de mantenimiento habilitada.
  - **Empresa Colaboradora (EECC) Asignada:** Contratista técnica encargada de realizar las actividades operativas de campo en la red fija intervenida.

---

## 2. Descripción de la Funcionalidad

El formulario de Registro de Itemplan O&M gestiona la asignación de contratistas a través de una jurisdicción macro-territorial en lugar de depender únicamente de la central telefónica individual. Al mismo tiempo, analiza las características técnicas de la red a reparar:
1. **Asignación Territorial:** Permite seleccionar la región operativa (ej. Lima Norte, Lima Sur, Provincias) y filtra reactivamente las contratas homologadas para esa zona.
2. **Validación Tecnológica (Coax vs FO):** Evalúa si la infraestructura objeto del mantenimiento corresponde a red coaxial (HFC) o red de fibra óptica (FO), activando el catálogo de tareas técnicas pertinentes para cada tecnología.

---

## 3. Matriz de Controles de Interfaz de Usuario

| Control / Campo | Tipo | Obligatoriedad | Estado Inicial | Comportamiento Funcional |
| :--- | :--- | :---: | :---: | :--- |
| **Territorio Macro** | Selector desplegable | **Sí** | Pendiente selección | Lista los macro-territorios autorizados de O&M (Lima Norte, Lima Sur, etc.). Al seleccionarse, desencadena la carga reactiva de contratistas. |
| **Empresa Colaboradora (EECC)** | Selector dependiente | **Sí** | Deshabilitado | Se activa tras elegir el Territorio, presentando únicamente las contratas con contrato de mantenimiento vigente en dicha región. |
| **Central MDF** | Selector dependiente | **Sí** | Deshabilitado | Permite escoger la central telefónica dentro de la demarcación territorial seleccionada. |
| **Indicador Tecnológico Coaxial** | Etiqueta / Badge informativo | N/A | Visible según subproyecto | Muestra si la obra involucra infraestructura HFC / Coaxial, habilitando actividades de reemplazo de cables y equipos de radiofrecuencia. |
| **Indicador Tecnológico Fibra Óptica** | Etiqueta / Badge informativo | N/A | Visible según subproyecto | Muestra si la obra involucra fibra óptica, habilitando actividades de fusión, empalme óptico y reflectometría OTDR. |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor accede a formulario de asignación O&M"]) --> SelectTerritorio["Gestor selecciona Territorio Macro (ej: LIMA NORTE)"]
    SelectTerritorio --> FetchEECC["Sistema consulta catálogo de contratas homologadas para el Territorio (RN-FIJ-040)"]
    FetchEECC --> PopulateEECC["Carga dropdown de EECC con contratistas autorizadas"]
    PopulateEECC --> SelectEECC["Gestor selecciona la Empresa Colaboradora deseada"]
    SelectEECC --> SelectCentral["Gestor selecciona la Central telefónica territorial"]
    SelectCentral --> InspectSubproject{"¿Qué tecnología posee el Subproyecto O&M?"}
    InspectSubproject -- "Fibra Óptica (FO)" --> EnableFOTasks["Habilita tareas de fusión, mufas y pruebas OTDR"]
    InspectSubproject -- "Coaxial (HFC)" --> EnableCoaxTasks["Habilita tareas de trobas, cables coaxiales y amplificadores"]
    InspectSubproject -- "Híbrido (FO + Coaxial)" --> EnableBothTasks["Habilita catálogo combinado de actividades técnicas"]
    EnableFOTasks --> EndSuccess(["🔴 Listo para definir tipificación operativa"])
    EnableCoaxTasks --> EndSuccess
    EnableBothTasks --> EndSuccess
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control de Autenticación y RBAC:** El usuario debe poseer una sesión válida para consultar los catálogos territoriales y tecnológicos.
- **`RN-FIJ-040` - Asignación de Contratista por Territorio Macro y Validación Tecnológica Coax/FO:** La lista de empresas colaboradoras elegibles se determina a partir del macro-territorio seleccionado. Adicionalmente, el sistema inspecciona las estaciones del subproyecto para determinar si aplica tecnología Coaxial, Fibra Óptica o ambas, restringiendo las actividades de campo permitidas.

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-040`:** "Territorio actualizado: Empresas colaboradoras filtradas para la jurisdicción {territorio}."
- **`MSG-FIJ-040A`:** "Tecnología de red validada: Subproyecto configurado con soporte para {tecnologia_red}."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-017
Característica: Jurisdicción por Territorio, Asignación de Contratista y Tipología Coax/FO

  Escenario: Filtrado dinámico de contratas al seleccionar Territorio Macro
    Dado que el usuario se encuentra registrando una obra de O&M
    Cuando selecciona el territorio "LIMA SUR"
    Entonces el selector de contratistas se actualiza inmediatamente
    Y muestra únicamente las empresas colaboradoras asignadas al contrato marco de Lima Sur

  Escenario: Habilitación de tareas de Coaxial en subproyecto HFC
    Dado que el gestor elige un subproyecto configurado con red Coaxial
    Cuando el sistema finaliza la inspección técnica del subproyecto
    Entonces se activan las actividades operativas de calibración de trobas y reposición de cable coaxial
    Y emite la confirmación MSG-FIJ-040A con la tecnología detectada
```
