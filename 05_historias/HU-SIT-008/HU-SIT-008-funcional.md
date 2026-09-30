---
id: HU-SIT-008-funcional
title: Especificación Funcional -- Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-005
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-031
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-049
  - RN-SIT-050
  - RN-SIT-051
  - RN-SIT-052
  - RN-SIT-053
  - RN-SIT-054
  - RN-SIT-055
status: Ready_for_Development
priority: High
---

# HU-SIT-008 -- Especificación Funcional
## Actualización Masiva de Propietarios, Términos de Renta y Contratos Inmobiliarios de Sitios

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-008`
* **Módulo:** CÓDIGOS ÚNICOS > IMPORTADOR MASIVO
* **Roles Autorizados:** Gestor de Contratos y Arrendamientos (`ROLE_CONTRATOS`), Gestor de Operaciones (`ROLE_OPERACIONES`), Administrador (`ROLE_ADMIN`).
* **Propósito:** Permitir la actualización en bloque de acuerdos contractuales, titulares de infraestructura/suelo/servidumbres, cánones de renta, divisas, plazos forzosos y condiciones de instalación en vía pública sobre múltiples sitios celulares a través del asistente de 3 pasos.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Carga de Archivo de Contratos / Propietarios"]) --> Modalidad{"¿Modalidad con o sin renta?"}

    Modalidad -- "Con Renta" --> ValCanon{"¿Canon > 0 y divisa PEN/USD?"}
    ValCanon -- No --> ErrCanon["🔴 Error MSG-SIT-ERR-042 / 043"]
    ValCanon -- Sí --> ValFechas{"¿Fecha Fin > Inicio y desde 1990?"}

    Modalidad -- "Sin Renta / Vía Pública" --> ValTercero{"¿Razón social homologada?"}
    ValTercero -- No --> ErrTercero["🔴 Error MSG-SIT-ERR-046"]
    ValTercero -- Sí --> ValFechas

    ValFechas -- No --> ErrFechas["🔴 Error MSG-SIT-ERR-044 / 045"]
    ValFechas -- Sí --> OkRow["🟢 Fila Conforme (OK)"]
```

---

## 3. Matriz de Opciones Contractuales e Inmobiliarias

El sistema soporta 10 modalidades especializadas en el selector "¿Qué vas a actualizar?":

| Opción de Carga | Rol Requerido | Elementos Clave Validados |
| :--- | :--- | :--- |
| **1. Propietario de infraestructura con renta** | `ROLE_OPERACIONES` | Titular torre/mástil, canon mensual, divisa PEN/USD, vigencia |
| **2. Propietario de infraestructura sin renta** | `ROLE_OPERACIONES` | Titular torre/mástil, tipo de cesión o convenio gratuito |
| **3. Propietario de piso con renta** | `ROLE_OPERACIONES` | Titular terreno/azotea, canon, divisa, plazos de arrendamiento |
| **4. Propietario de piso sin renta** | `ROLE_OPERACIONES` | Titular predio sin erogación de renta |
| **5. Propietario de piso subarrendamiento con renta** | `ROLE_OPERACIONES` | Arrendador primario, subarrendador y canon pactado |
| **6. Propietario de piso subarrendamiento sin renta** | `ROLE_OPERACIONES` | Convenio de subarriendo no oneroso |
| **7. Propietario de espacio adicional con renta** | `ROLE_OPERACIONES` | Cuarto de equipos/generadores adicionales con canon |
| **8. Propietario de espacio adicional sin renta** | `ROLE_OPERACIONES` | Espacios cedidos sin costo |
| **9. Propietario de servidumbre de paso** | `ROLE_OPERACIONES` | Derecho de tránsito peatonal o vehicular |
| **10. Términos contractuales y vía pública** | `ROLE_CONTRATOS` | Plazo forzoso, preaviso disolución, instalación vía pública |

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-049` [Coherencia de Fechas Contractuales]:** Fecha de inicio debe ser desde 1990 y fecha de fin estrictamente mayor que fecha de inicio (`MSG-SIT-ERR-044`, `MSG-SIT-ERR-045`).
* **`RN-SIT-050` [Cánones y Divisas]:** En esquemas con renta, el canon mensual debe ser mayor a cero y la divisa debe ser exclusivamente `PEN` o `USD` (`MSG-SIT-ERR-042`, `MSG-SIT-ERR-043`).
* **`RN-SIT-051` [Plazos y Preavisos]:** Plazo contractual en años y preaviso en días deben ser números enteros no negativos (`MSG-SIT-ERR-041`).
* **`RN-SIT-052` [Homologación de Terceros]:** Razones sociales deben coincidir estrictamente con el catálogo corporativo de empresas homologadas (`MSG-SIT-ERR-046`).
* **`RN-SIT-053` [Términos de Disolución]:** Cláusulas de rescisión y penalidad deben pertenecer al catálogo oficial (`MSG-SIT-ERR-047`).
* **`RN-SIT-054` [Régimen de Vía Pública]:** Sitios en vía pública no admiten cánones de renta privados a terceros.
* **`RN-SIT-055` [Auditoría Económica]:** Toda mutación económica o de titularidad se registra de forma atómica en la bitácora con origen `"IMPORTACIÓN MASIVA"`.

---

## 5. Mensajes del Sistema

* `MSG-SIT-ERR-041`: *"El plazo en años y días de preaviso deben ser números enteros mayores o iguales a cero."*
* `MSG-SIT-ERR-042`: *"El canon mensual debe ser un monto mayor a cero para modalidades con renta."*
* `MSG-SIT-ERR-043`: *"Divisa no permitida: Solo se admiten las monedas oficiales PEN o USD."*
* `MSG-SIT-ERR-044`: *"La fecha de fin de contrato debe ser posterior a la fecha de inicio."*
* `MSG-SIT-ERR-045`: *"Fecha contractual inválida o anterior al año 1990."*
* `MSG-SIT-ERR-046`: *"La razón social ingresada no coincide con el catálogo de empresas homologadas."*
* `MSG-SIT-ERR-047`: *"El término de disolución no coincide con las opciones autorizadas."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Rechazo de divisa no corporativa en contrato con renta
* **Dado que** el gestor sube una plantilla de "Propietario de infraestructura con renta"
* **Cuando** una fila declara divisa `EUR` (Euros)
* **Entonces** el sistema marca la fila con `ERROR` en el Paso 2 con mensaje `MSG-SIT-ERR-043`
* **Y** no se permite su importación hasta corregir a `PEN` o `USD`.

### Escenario 2: Procesamiento exitoso de adenda con actualización de canon
* **Dado que** una fila declara canon `1500.00 USD` con fechas válidas `2024-01-01` a `2029-12-31`
* **Cuando** se valida en el Paso 2 y se confirma en el Paso 3
* **Entonces** el canon se actualiza en la base de datos y la bitácora registra el cambio bajo canal `"IMPORTACIÓN MASIVA"`.

---

## 7. Evidencias Visuales

* **Paso 1 Selección Contractual:** `pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 2 Validación de Cánones y Fechas:** `segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 3 Resultados de Contratos:** `tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`
