---
id: HU-FIJ-013
title: "Especificación Funcional: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan"
domain: fija
bounded_context: gestion_obras
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-036
  - RN-FIJ-037
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-013 — Especificación Funcional: Cascada Reactiva Territorial y Gobernanza EECC

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** HubLean → Gestión Integratel → Registro Obra → Sección Territorial y Asignación de Contrata

---

## 1. Declaración de la Historia

**Como** Gestor Integratel / Gestor de Obra / Gestor OO.PP  
**Quiero** Obtener automáticamente la Zonal, Jefatura territorial y Empresa Colaboradora (EECC) predeterminada al seleccionar o detectar la Central telefónica, disponer del filtrado reactivo de contratas según el modo zonal y generar el Nombre del Plan estandarizado mediante la regla de combinación de Indicador y Central  
**Para** Garantizar la correcta asignación territorial y tarifaria de la obra, hacer cumplir la gobernanza corporativa de empresas colaboradoras prohibiendo asignaciones no autorizadas y estandarizar la nomenclatura corporativa del plan de obra.

---

## 2. Descripción del Requerimiento

### 2.1 Cascada Determina Central → Zonal y Jefatura (`RN-FIJ-036`)
- Al confirmarse la Central telefónica (MDF), el sistema resuelve de forma unívoca la **Zonal** (ej: `LIMA`, `AREQUIPA`, `TRUJILLO`) y la **Jefatura Territorial** (`1: LIMA`, `2: PROVINCIA`).
- La Zonal y Jefatura son campos protegidos de **solo lectura** para evitar incongruencias operativas.

### 2.2 Gobernanza y Restricción de EECC (`RN-FIJ-037`)
- **Modo Estándar (`zona = false`):** La contrata de ID 11 (`NO ASIGNADA / RESTRINGIDA`) se presenta con el atributo `disabled="disabled"`, impidiendo su selección.
- **Modo Zona Restringida (`zona = true`):** El selector despliega únicamente contratas nacionales no zonales, alertando con `MSG-FIJ-037`.

### 2.3 Nomenclatura del Plan de Obra
- Al ingresar el **Indicador (Código de Sitio)** (ej. `5655`), el campo **Nombre del Plan** se autocompleta inmediatamente:
  $$\text{Nombre del Plan} = \text{"\{INDICADOR\} - \{CENTRAL\}"}$$
- El gestor puede agregar sufijos descriptivos complementarios.

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-002` | Control RBAC | Perfiles GESTOR, GESTOR DE OBRA, GESTOR OO.PP |
| `RN-FIJ-036` | Cascada Central → Zonal | Toda Central impone de forma determinística e inmutable su Zonal y Jefatura |
| `RN-FIJ-037` | Gobernanza de EECC | Bloqueo de contrata ID 11 en modo estándar y filtro nacional en zona restringida |

---

## 4. Mensajería del Sistema

| Código | Tipo | Mensaje Oficial |
| :--- | :--- | :--- |
| `MSG-FIJ-036` | Informativo | "Cascada territorial actualizada: Central {central} asignada a Zonal {zonal} y Jefatura {jefatura}." |
| `MSG-FIJ-037` | Alerta | "Atencion: Subproyecto en modo zona restringida. Se listan unicamente Empresas Colaboradoras nacionales no zonales." |

---

## 5. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Central confirmada en paso previo"]) --> FetchTerritory["Consulta Zonal y Jefatura asociada a la Central (RN-FIJ-036)"]
    FetchTerritory --> SetZonal["Fija Zonal y Jefatura en modo solo lectura"]
    SetZonal --> CheckZonaMode{"¿Subproyecto con flag zona = true?"}
    CheckZonaMode -- "SÍ" --> LoadNacionales["Carga solo EECC nacionales y emite MSG-FIJ-037 (RN-FIJ-037)"]
    CheckZonaMode -- "NO" --> LoadZonales["Carga EECC zonales y deshabilita ID 11 (RN-FIJ-037)"]
    LoadNacionales --> InputIndicador["Gestor ingresa Indicador / Código de Sitio"]
    LoadZonales --> InputIndicador
    InputIndicador --> AutoName["Autocompleta Nombre del Plan = '{INDICADOR} - {CENTRAL}'"]
    AutoName --> NextStep(["🔴 Pasa a Formalización de Obra (HU-FIJ-014)"])
```

---

## 6. Criterios de Aceptación BDD

```gherkin
@HU-FIJ-013 @smoke @happy_path
Escenario: Cascada determinística y concatenación de Nombre del Plan
  Dado que la Central seleccionada es "LINCE"
  Cuando el sistema resuelve la cascada territorial
  Entonces el campo Zonal se bloquea con "LIMA" y la Jefatura se asigna como "LIMA" (RN-FIJ-036)
  Y cuando el gestor escribe "5655" en Indicador
  Entonces el Nombre del Plan se completa como "5655 - LINCE"

@HU-FIJ-013 @validation @negative
Escenario: Bloqueo de contrata restringida en modo estándar
  Dado un subproyecto con modo estándar (zona = false)
  Cuando el gestor abre el selector de Contratistas (EECC)
  Entonces la opción de contrata con ID 11 aparece deshabilitada e inseleccionable (RN-FIJ-037)
```
