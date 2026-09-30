---
id: HU-SIT-011-funcional
title: Especificación Funcional -- Edición Individual de Código Único para Asociación de Reubicación de Sitio
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-027
  - RN-SIT-072
  - RN-SIT-073
  - RN-SIT-074
  - RN-SIT-075
  - RN-SIT-076
  - RN-SIT-077
status: Ready_for_Development
priority: High
---

# HU-SIT-011 -- Especificación Funcional
## Edición Individual de Código Único para Asociación de Reubicación de Sitio

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-011`
* **Módulo:** CÓDIGOS ÚNICOS > EDICIÓN DE CÓDIGO ÚNICO (Subflujo de Reubicación)
* **Roles Autorizados:** Gestor de Despliegue Móvil, Reubicador, Administrador (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_REUBICADOR`, `ROLE_ADMIN`) con permisos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`.
* **Propósito:** Permitir que, durante la edición individual de un código único nuevo o receptor, el gestor asocie el código único anterior que está siendo sustituido por reubicación, aplicando un apagado automático y atómico sobre el sitio de origen (inactivo e inoperativo) e insertando la referencia cruzada de trazabilidad en ambas fichas técnicas.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Abrir modal edición de sitio receptor (UC00254)"]) --> ToggleReub{"¿Activa toggle 'Reubicación'?"}
    ToggleReub -- No --> EdicionNormal["Edición normal de atributos de estación"]
    ToggleReub -- Sí --> DespliegaSelector["Desplegar selector 'Código unico (Anterior)' (Obligatorio)"]
    DespliegaSelector --> BuscaAnterior["Buscar sitio anterior (excluye autorreferencia y ya reubicados)"]
    BuscaAnterior --> SeleccionaAnterior["Selecciona UC00253 y pulsa GUARDAR"]
    SeleccionaAnterior --> ModalConf["Modal MSG-SIT-CNF-004: Confirmar inactividad e inoperatividad"]
    ModalConf --> Transaccion["Transacción Atómica en BD:<br>1. Receptor: código_anterior = 'UC00253'<br>2. Anterior: Inactivo, Inoperativo, aviso reubicado"]
    Transaccion --> Fin(["🔴 Grilla actualizada y Toast MSG-SIT-SUC-001"])
```

---

## 3. Dinámica de Pantalla y Controles de Interfaz

### 3.1 Modal "EDITAR CÓDIGO ÚNICO" (Pestaña Resumen > Sección ESTACIÓN GENERAL)
1. **Toggle Switch "Reubicación":**
   - Control conmutador (`ON`/`OFF`). Por defecto apagado (`OFF`).
   - Al encenderse (`ON`), despliega inmediatamente el campo condicional dependiente.
2. **Selector Predictivo "Código unico (Anterior)":**
   - Campo obligatorio con búsqueda sensitiva (autocomplete con debounce).
   - Excluye al código receptor actual para evitar autorreferencia (`RN-SIT-073`).
   - Excluye códigos que ya figuren como anteriores en otras reubicaciones (`RN-SIT-074`).
3. **Acción "GUARDAR" y Modal de Confirmación:**
   - Despliega diálogo de confirmación `MSG-SIT-CNF-004` informando la inactividad del sitio previo.

### 3.2 Impacto en Ficha del Sitio Anterior
- Su estado cambia a **Inactivo** (rojo) y su operatividad a **Inoperativo**.
- En la sección `ESTACIÓN GENERAL` se despliega el aviso fijo de solo lectura: *"Codigo único reubicado en: [CODIGO_RECEPTOR]"* (`RN-SIT-076` / `MSG-SIT-INF-007`).

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-072` [Despliegue y Obligatoriedad]:** Encender el switch "Reubicación" despliega el selector "Código unico (Anterior)" y lo hace estrictamente obligatorio (`MSG-SIT-ERR-065`).
* **`RN-SIT-073` [Exclusión de Autorreferencia]:** Un sitio no puede ser su propio código anterior (`MSG-SIT-ERR-024`).
* **`RN-SIT-074` [Exclusión de Reubicaciones Previas]:** Códigos que ya fueron sustituidos en otra reubicación no pueden volver a seleccionarse (`MSG-SIT-ERR-066`).
* **`RN-SIT-075` [Transacción Atómica y Apagado en Cascada]:** La persistencia conmuta el sitio anterior a `Inactivo` e `Inoperativo` de forma atómica con rollback integral ante fallas (`MSG-SIT-ERR-067`).
* **`RN-SIT-076` [Aviso de Reubicación]:** La ficha del sitio anterior expone el microtexto de solo lectura *"Codigo único reubicado en: [CODIGO_RECEPTOR]"*.
* **`RN-SIT-077` [Permisos Granulares]:** Requiere los permisos conjuntos `Editar Codigo Unico` y `Editar Codigo Unico Anterior`.

---

## 5. Mensajes del Sistema

* `MSG-SIT-CNF-004`: *"Al guardar la reubicación, el código único anterior pasará automáticamente a estado Inactivo e Inoperativo. ¿Desea confirmar esta acción?"*
* `MSG-SIT-INF-007`: *"Codigo único reubicado en: {codigo_unico_receptor}"*
* `MSG-SIT-SUC-001`: *"El código unico se ha actualizado correctamente."*
* `MSG-SIT-ERR-065`: *"Debe seleccionar un código único anterior para formalizar la reubicación."*
* `MSG-SIT-ERR-066`: *"El código seleccionado ya se encuentra vinculado a otra reubicación activa."*
* `MSG-SIT-ERR-067`: *"Error transaccional al actualizar el código anterior. La reubicación no pudo completarse."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Reubicación exitosa con apagado de sitio anterior
* **Dado que** el gestor edita `UC00254` (Activo y Operativo)
* **Cuando** activa el switch "Reubicación", selecciona `UC00253` como anterior y confirma `MSG-SIT-CNF-004`
* **Entonces** el sistema guarda la reubicación, `UC00254` se mantiene Activo/Operativo y `UC00253` pasa de inmediato a Inactivo/Inoperativo con aviso de reubicación en `UC00254`.

### Escenario 2: Intento de selección de código anterior ya reubicado
* **Dado que** el código `UC00100` ya fue reubicado en otra estación
* **Cuando** el gestor intenta buscarlo en el selector de código anterior
* **Entonces** el sistema lo omite del listado predictivo y no permite su vinculación.

---

## 7. Evidencias Visuales

* **Ficha Técnica de Código Reubicado:** `codigo_unico_reubicado_1.png`
* **Detalle de Reubicación:** `codigo_unico_reubicado_2.png`
* **Modal de Edición con Toggle Reubicación:** `codigo_unico_reubicado_3.png`
* **Aviso de Microtexto en Sitio Anterior:** `codigo_unico_reubicado_4.png`
