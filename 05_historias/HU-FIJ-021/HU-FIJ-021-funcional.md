---
id: HU-FIJ-021
title: "Especificación Funcional: Registro de Itemplan O&M Sin Restricción de Zona"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-034
  - RN-FIJ-035
  - RN-FIJ-039
  - RN-FIJ-040
  - RN-FIJ-045
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-021 — Especificación Funcional: Registro de Itemplan O&M Sin Restricción de Zona

## 1. Identificación y Actores

- **Código:** HU-FIJ-021
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Registro de Obra No Zonal
- **Actores:**
  - **Gestor Integratel / Administrador O&M:** Usuario calificado con Permiso 405 facultado para balancear cuadrillas y adjudicar obras de contingencia a nivel nacional.
  - **Empresa Colaboradora Nacional:** Contratista homologada que presta soporte fuera de su demarcación contractual territorial regular.

---

## 2. Descripción de la Funcionalidad

La modalidad de Registro de Itemplan O&M "Sin Restricción de Zona" (No Zonal) fue diseñada para atender situaciones donde la contratista titular de un territorio se encuentra saturada o carece de equipamiento especializado para reparar una avería severa.
- **Liberación de Contratistas:** El selector de Empresas Colaboradoras no se bloquea por el territorio ni por la central; muestra el catálogo nacional de empresas colaboradoras activas, sugiriendo la contrata territorial por defecto pero permitiendo la elección libre de cualquier otra entidad habilitada.
- **Preservación Normativa Integral:** Todas las reglas de negocio de O&M (gerencias autorizadas, tipificación, cotizaciones PDF mandatorias en siniestros, pase a EN OBRA y quiebres SAP) se mantienen activas de forma invariable.

---

## 3. Matriz de Controles de Interfaz de Usuario

| Control / Campo | Tipo | Obligatoriedad | Estado Inicial | Comportamiento Funcional |
| :--- | :--- | :---: | :---: | :--- |
| **Acceso No Zonal O&M** | Enlace / Opción Menú | N/A | Condicionado | Requiere Permiso 405 activo. Despliega la interfaz con advertencia de modalidad flexible. |
| **Selector de Territorio** | Dropdown interactivo | **Sí** | Pendiente | Permite elegir el territorio de referencia pero no restringe las contratistas. |
| **Selector de Contratista (EECC)** | Dropdown interactivo editable | **Sí** | Con sugerencia local | Lista **todas las contratistas activas a nivel nacional** (excluyendo únicamente contratas inhabilitadas como ID 11). |
| **Aviso de Modalidad No Zonal** | Banner informativo | N/A | Visible permanente | Informa al usuario que la obra será auditada bajo el régimen de asignación libre territorial. |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Gestor con Permiso 405 accede a Registro O&M No Zonal"]) --> SelectTerritory["Selecciona Territorio y Central de la incidencia"]
    SelectTerritory --> SuggestEECC["Sistema sugiere contrata natural del territorio"]
    SuggestEECC --> OpenDropdown["Gestor abre selector de Empresas Colaboradoras"]
    OpenDropdown --> ShowNationalCatalog["Despliega catálogo nacional completo de EECCs homologadas (RN-FIJ-045)"]
    ShowNationalCatalog --> ChooseEECC["Gestor selecciona contratista libremente"]
    ChooseEECC --> ApplyOMRules["Aplica reglas de tipificación, cotización PDF y pase a EN OBRA"]
    ApplyOMRules --> SubmitObra["Confirma y formaliza alta del Itemplan O&M"]
    SubmitObra --> AuditLog["Registra marca de Asignación Libre Territorial en auditoría"]
    AuditLog --> EndSuccess(["🔴 Itemplan O&M creado con asignación flexible"])
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control RBAC y Autenticación:** Verifica que el usuario cuente con el Permiso 405 en su sesión.
- **`RN-FIJ-039` - Restricción de Gerencias O&M:** Limita estrictamente la lista de gerencias a PEX, STC Lima y Planta Externa/Despliegue.
- **`RN-FIJ-045` - Asignación Territorial de EECC en O&M y Excepción Libre en Modalidad No Zonal:** En modalidad No Zonal, desbloquea el selector de contratas mostrando el catálogo nacional y registra la trazabilidad geográfica bajo el régimen de asignación libre territorial.

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-045`:** "Modalidad No Zonal activada: Catálogo nacional de Empresas Colaboradoras liberado para asignación flexible O&M."
- **`MSG-FIJ-045A`:** "Auditoría geográfica registrada: Obra O&M {itemplan} persistida bajo régimen de asignación libre territorial."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-021
Característica: Registro de Itemplan O&M Sin Restricción de Zona y Liberación de Contratista por Territorio

  Escenario: Selección de contrata no perteneciente a la jurisdicción territorial
    Dado que el usuario accede al formulario O&M Sin Restricción de Zona
    Y posiciona la avería en la jurisdicción de "LIMA NORTE"
    Cuando abre el selector de contratas y elige a una EECC con base operativa en el Sur
    Entonces el sistema acepta la selección
    Y habilita la formalización de la obra registrando la auditoría de asignación libre

  Escenario: Cumplimiento de adjunto de cotización PDF en siniestro No Zonal
    Dado que el usuario registra un corte de cable coaxial en modalidad No Zonal
    Cuando intenta confirmar la creación de la obra sin adjuntar la cotización PDF
    Entonces el sistema bloquea el alta exigiendo el documento de sustento
```
