---
id: HU-SIT-010-funcional
title: Especificación Funcional -- Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual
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
  - RN-SIT-038
  - RN-SIT-063
  - RN-SIT-064
  - RN-SIT-065
  - RN-SIT-066
  - RN-SIT-067
  - RN-SIT-068
  - RN-SIT-069
  - RN-SIT-070
  - RN-SIT-071
  - RN-SIT-083
status: Ready_for_Development
priority: High
---

# HU-SIT-010 -- Especificación Funcional
## Gestión y Vinculación de Códigos Únicos Similares con Jerarquía de Código Principal en Edición Individual

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-010`
* **Módulo:** CÓDIGOS ÚNICOS > EDICIÓN DE CÓDIGO ÚNICO (Ruta `/uniquecodes`)
* **Roles Autorizados:** Gestor de Despliegue Móvil, Administrador (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_ADMIN`) con permiso `Editar codigos unicos similares`.
* **Propósito:** Permitir agrupar sitios homónimos o derivados bajo un mismo clúster de códigos similares, designando un único código principal que concentra el estado activo y la operatividad, mientras que los secundarios pasan automáticamente a estado inactivo e inoperativo para evitar duplicidad de inventario.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Abrir modal de edición individual"]) --> ToggleSim{"¿Activa toggle 'Codigo único similar'?"}
    ToggleSim -- Desactivar (OFF) --> ModalDesv["Modal MSG-SIT-CNF-005: Desvincular del grupo"]
    ModalDesv --> GuardarDesv["Guardar: Remover del cluster de similares"]

    ToggleSim -- Activar (ON) --> TogglePrinc{"¿Activa toggle 'Principal'?"}
    TogglePrinc -- Sí (ON) --> SelSimilares["Seleccionar códigos similares (excluye autorreferencia)"]
    SelSimilares --> ModalConf["Modal MSG-SIT-CNF-003: Alerta de cascada a secundarios"]
    ModalConf --> PersistirPrinc["Guardar: Principal ACTIVO / Secundarios INACTIVOS"]

    TogglePrinc -- No (OFF) --> ModoSecundario["Permanecer como miembro secundario sin jerarquía rectora"]
```

---

## 3. Controles en Pantalla y Dinámica de Interfaz

### 3.1 Pestaña Resumen > Sección ESTACIÓN GENERAL
1. **Toggle Switch "Codigo único similar":**
   - Habilita la agrupación de similares. Si ya estaba agrupado y se apaga (`OFF`), despliega el modal `MSG-SIT-CNF-005` para confirmar la desvinculación.
2. **Toggle Switch "Principal":**
   - Determina si el sitio actual es el nodo rector del grupo. Solo un sitio por grupo puede tener este switch en `ON`.
3. **Selector Múltiple Predictivo "Código único":**
   - Permite buscar y seleccionar otros sitios existentes para incorporarlos como miembros similares.
   - Excluye automáticamente al propio sitio en edición (`RN-SIT-063`) y a sitios ya vinculados a otros grupos (`RN-SIT-064`).
   - Muestra las selecciones como etiquetas o chips removibles.

### 3.2 Visualización en la Grilla Principal (`/uniquecodes`)
- La columna **"Código Únicos"** muestra el grupo completo:
  - El código principal se resalta mediante un badge con fondo azul sólido.
  - Los códigos secundarios se presentan con badges estilo outline (contorno neutro visible y fondo transparente).

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-063` [Exclusión de Autorreferencia]:** Un sitio no puede seleccionarse como similar de sí mismo.
* **`RN-SIT-064` [Pertenencia Exclusiva a un Grupo]:** Un sitio no puede formar parte de más de un clúster simultáneamente.
* **`RN-SIT-065` [Unicidad de Principal]:** Solo puede existir un único código principal por grupo. Si se designa un nuevo principal, el anterior pierde automáticamente dicha condición.
* **`RN-SIT-066` [Cascada de Inactividad en Secundarios]:** Al establecer el código principal, los códigos secundarios pasan de inmediato a `Inactivo` e `Inoperativo` (`MSG-SIT-CNF-003`).
* **`RN-SIT-067` [Reactivación por Excepción]:** Un código secundario puede ser reactivado individualmente después de la agrupación si existe justificación operativa.
* **`RN-SIT-068` [Sincronización Bidireccional]:** La relación de pertenencia al grupo se refleja en todos los miembros involucrados.
* **`RN-SIT-069` [Badges en Grilla]:** Distinción visual clara entre código principal (sólido) y secundarios (outline).
* **`RN-SIT-070` [Permiso Granular]:** Requiere permiso explícito `Editar codigos unicos similares`.
* **`RN-SIT-083` [Desvinculación Explícita]:** Desactivar el agrupamiento requiere confirmación modal `MSG-SIT-CNF-005` y desvincula el sitio del cluster.

---

## 5. Mensajes del Sistema

* `MSG-SIT-CNF-003`: *"Al marcar este código como Principal, los códigos secundarios vinculados pasarán automáticamente a estado Inactivo e Inoperativo. ¿Desea continuar?"*
* `MSG-SIT-CNF-005`: *"¿Está seguro de desactivar la agrupación de códigos similares? El código único {codigo_unico} será desvinculado del grupo y dejará de compartir jerarquía con los demás sitios asociados."*
* `MSG-SIT-SUC-001`: *"El código unico se ha actualizado correctamente."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Creación de clúster con código principal y apagado de secundarios
* **Dado que** el gestor edita `LI07395`, activa el switch "Codigo único similar" y activa "Principal"
* **Y asocia** a `LI07395A` y `LI07395B` como similares
* **Cuando** confirma el diálogo `MSG-SIT-CNF-003` y pulsa "GUARDAR"
* **Entonces** `LI07395` se guarda como principal activo, mientras que `LI07395A` y `LI07395B` quedan como secundarios en estado `Inactivo` e `Inoperativo`.

### Escenario 2: Desvinculación de un código secundario del grupo
* **Dado que** el gestor edita el código secundario `LI07395A` y desactiva el switch "Codigo único similar"
* **Cuando** confirma el diálogo modal `MSG-SIT-CNF-005` y pulsa "GUARDAR"
* **Entonces** `LI07395A` se desvincula del clúster y deja de mostrarse en la lista de similares de `LI07395`.

---

## 7. Evidencias Visuales

* **Grilla Principal con Badges Sólido y Outline:** `listado_codigos_unicos_casos_similares_1.png`
* **Modal de Edición con Toggles de Similares:** `listado_codigos_unicos_casos_similares_3.png`
* **Toast de Confirmación:** `toast_actualizado_correctamente_codigo_unico.png`
