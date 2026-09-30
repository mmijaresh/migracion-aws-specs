---
id: HU-SIT-009-funcional
title: Especificación Funcional -- Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue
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
  - RN-SIT-046
  - RN-SIT-047
  - RN-SIT-056
  - RN-SIT-057
  - RN-SIT-058
  - RN-SIT-059
  - RN-SIT-060
  - RN-SIT-061
  - RN-SIT-062
status: Ready_for_Development
priority: High
---

# HU-SIT-009 -- Especificación Funcional
## Actualización Masiva de Atributos de Leyenda de Estación, Puesta en Servicio y Trunco de Despliegue

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-009`
* **Módulo:** CÓDIGOS ÚNICOS > IMPORTADOR MASIVO
* **Roles Autorizados:** Gestor de Despliegue Móvil, Gestor de Planning (`ROLE_DESPLIEGUE`, `ROLE_ADMIN`).
* **Propósito:** Permitir la actualización en bloque de los estados de requerimiento de alta de obra, hitos de Puesta en Servicio (PES), formalización de proyectos truncos de despliegue o búsqueda y saneamiento, e inspecciones técnicas asociadas sobre múltiples códigos únicos mediante el asistente de 3 pasos.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Carga de Archivo Leyenda de Estación"]) --> ValEBC{"¿Tiene estación física EBC activa?"}
    ValEBC -- No --> ErrEBC["🔴 Error MSG-SIT-ERR-050"]
    ValEBC -- Sí --> EstadoReq{"Estado Requerimiento Alta"}

    EstadoReq -- "Finalizado Implementación" --> ValPES{"¿Fecha PES presente y Trunco vacío?"}
    ValPES -- No --> ErrPES["🔴 Error MSG-SIT-ERR-051 / 054"]
    ValPES -- Sí --> ValInsp{"¿Inspección válida (1990-hoy)?"}

    EstadoReq -- "Trunco Implementación/BYS" --> ValTrunco{"¿Fecha Trunco presente y sin PES/Baja previa?"}
    ValTrunco -- No --> ErrTrunco["🔴 Error MSG-SIT-ERR-052 / 055 / 056"]
    ValTrunco -- Sí --> ValInsp

    ValInsp -- No --> ErrInsp["🔴 Error MSG-SIT-ERR-058 / 059"]
    ValInsp -- Sí --> OkRow["🟢 Fila Conforme (OK)"]
```

---

## 3. Comportamiento Funcional y Estados de Despliegue

### 3.1 Precondición de Estación Celular Física
Para procesar un Código Único bajo "Leyenda de estación", el sitio debe contar con al menos una estación celular física activa (EBC o HBTS) registrada en inventario. Sitios sin infraestructura radioeléctrica se rechazan con `MSG-SIT-ERR-050`.

### 3.2 Transición a 'Finalizado Implementación'
- Exige obligatoriamente una `Fecha Puesta en Servicio (PES)` válida.
- Prohíbe terminantemente consignar `Fecha de Trunco` (`MSG-SIT-ERR-054`).
- Certifica que la obra está concluida y radiando tráfico comercial.

### 3.3 Transición a 'Trunco Implementación' o 'Trunco BYS'
- Exige obligatoriamente una `Fecha de Trunco` válida.
- Prohíbe consignar `Fecha PES` en el archivo.
- Si el sitio registraba una fecha PES previa en el inventario o mantiene una fecha de baja global, se bloquea la transición a trunco (`MSG-SIT-ERR-055`, `MSG-SIT-ERR-056`).

### 3.4 Estados en Curso (Diseño, Obras, etc.)
- Prohíben registrar fechas terminales anticipadas (ni PES ni Trunco).

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-056` [Precondición de Estación Física]:** Obligatoriedad de al menos una estación EBC activa vinculada al sitio (`MSG-SIT-ERR-050`).
* **`RN-SIT-057` [Finalizado Implementación]:** Mandatoriedad de Fecha PES y exclusión de fecha trunco (`MSG-SIT-ERR-051`, `MSG-SIT-ERR-054`).
* **`RN-SIT-058` [Trunco de Proyecto]:** Mandatoriedad de Fecha Trunco y exclusión de fecha PES (`MSG-SIT-ERR-052`, `MSG-SIT-ERR-053`).
* **`RN-SIT-059` [Bloqueo de Trunco ante PES Previa o Baja]:** Prohibición de trunco sobre sitios que ya operaban o registran baja global (`MSG-SIT-ERR-055`, `MSG-SIT-ERR-056`).
* **`RN-SIT-060` [Fechas Terminales en Fases Previas]:** Prohibición de PES o trunco en estados no concluidos (`MSG-SIT-ERR-060`).
* **`RN-SIT-061` [Inspección Técnica Mandatoria]:** Exigencia de tipo y fecha de inspección técnica válida entre 1990 y la fecha actual (`MSG-SIT-ERR-058`, `MSG-SIT-ERR-059`).
* **`RN-SIT-062` [Auditoría de Despliegue]:** Registro histórico bajo canal `"IMPORTACIÓN MASIVA"`.

---

## 5. Mensajes del Sistema

* `MSG-SIT-ERR-050`: *"El sitio no cuenta con ninguna estación física celular asociada en el inventario."*
* `MSG-SIT-ERR-051`: *"El estado Finalizado Implementación requiere obligatoriamente una Fecha Puesta en Servicio (PES).'*
* `MSG-SIT-ERR-052`: *"Los estados Trunco requieren obligatoriamente una Fecha de Trunco."*
* `MSG-SIT-ERR-053`: *"No se permite ingresar Fecha PES cuando el requerimiento es Trunco."*
* `MSG-SIT-ERR-054`: *"No se permite ingresar Fecha Trunco cuando el requerimiento es Finalizado Implementación."*
* `MSG-SIT-ERR-055`: *"No se puede marcar trunco un sitio que ya registra Puesta en Servicio (PES) previa."*
* `MSG-SIT-ERR-056`: *"No se puede marcar trunco un sitio que ya registra Fecha de Baja Global."*
* `MSG-SIT-ERR-058`: *"Tipo y fecha de inspección técnica son obligatorios al modificar estados de despliegue."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Bloqueo de proyecto trunco en sitio con radiación comercial activa
* **Dado que** un gestor carga una plantilla intentando cambiar el estado de `LI07395` a `'Trunco Implementación'`
* **Cuando** el sistema consulta el inventario y detecta que el sitio ya tiene fecha PES registrada
* **Entonces** la fila se califica con `ERROR` en el Paso 2 con mensaje `MSG-SIT-ERR-055`
* **Y** no se permite su persistencia en el Paso 3.

### Escenario 2: Asentamiento exitoso de PES e inspección de puesta en marcha
* **Dado que** el gestor sube `LI07395` con estado `'Finalizado Implementación'`, PES `2026-07-15` e inspección conforme
* **Cuando** valida en el Paso 2 y confirma en el Paso 3
* **Entonces** el sitio actualiza su requerimiento a finalizado, asienta la fecha PES y registra la inspección técnica en la bitácora.

---

## 7. Evidencias Visuales

* **Paso 1 Selección Leyenda de Estación:** `pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`
* **Plantilla Base:** `plantilla_ejemplo_actualizacion_leyenda_torre.png`
* **Paso 2 Validación de Estados PES/Trunco:** `segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 3 Resultados de Despliegue:** `tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`
