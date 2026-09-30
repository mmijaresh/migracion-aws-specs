---
id: HU-SIT-006-funcional
title: Especificación Funcional -- Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios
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
  - RN-SIT-006
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-SIT-037
  - RN-SIT-038
  - RN-SIT-039
  - RN-SIT-040
  - RN-SIT-041
  - RN-SIT-042
status: Ready_for_Development
priority: High
---

# HU-SIT-006 -- Especificación Funcional
## Actualización Masiva de Atributos de Estado, Operatividad y Ciclo de Vida de Sitios

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-006`
* **Módulo:** CÓDIGOS ÚNICOS > IMPORTADOR MASIVO
* **Roles Autorizados:** Gestor de Operaciones, Gestor de Despliegue, Reubicador, Administrador (`ROLE_OPERACIONES`, `ROLE_DESPLIEGUE`, `ROLE_REUBICADOR`, `ROLE_ADMIN`) con asignación múltiple de roles.
* **Propósito:** Implementar la capa de validaciones semánticas especializadas para el ciclo de vida del sitio (estados, operatividad, fechas de baja, tráfico, master plan y genealogía de reubicaciones) sobre el motor base de importación en tres pasos.

---

## 2. Flujo Operativo y Matriz de Casuísticas Especializadas

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Carga de Archivo"]) --> Selector{"Casuística Elegida"}

    Selector -- "1. Estado y Operatividad" --> Val1{"¿Inactivo y Operativo?"}
    Val1 -- Sí --> Err1["🔴 Error MSG-SIT-ERR-019"]
    Val1 -- No --> Ok1["🟢 Conforme (Requiere fecha de baja)"]

    Selector -- "2. Fecha de Baja" --> Val2{"¿Blanqueo en nodo secundario?"}
    Val2 -- Sí --> Err2["🔴 Error MSG-SIT-ERR-020"]
    Val2 -- No --> Ok2["🟢 Cascada automática a Inactivo/Inoperativo"]

    Selector -- "3. Última Fecha Tráfico" --> Val3["Desduplicación en memoria: fecha más reciente"]
    Val3 --> Ok3["🟢 Conforme"]

    Selector -- "4. Código Anterior y Reubicado" --> Val4{"¿Autorreferencia o bucle?"}
    Val4 -- Sí --> Err4["🔴 Error MSG-SIT-ERR-024 / 025"]
    Val4 -- No --> Ok4["🟢 Conforme"]

    Selector -- "5. Fecha Master Plan" --> Val5{"¿Fecha válida en futuro?"}
    Val5 -- No --> Err5["🔴 Error MSG-SIT-ERR-028"]
    Val5 -- Sí --> Ok5["🟢 Admite Código Único o Seguimiento BYS"]

    Selector -- "6. Nombre de Estación" --> Val6{"¿Nombre duplicado o con obras?"}
    Val6 -- Sí --> Err6["🔴 Error MSG-SIT-ERR-030"]
    Val6 -- No --> Ok6["🟢 Conforme"]
```

---

## 3. Matriz de Roles y Permisos Granulares (RBAC Multi-Rol)

El sistema soporta la asignación múltiple de roles mediante selector de etiquetas/chips en la administración de usuarios:

| Casuística Seleccionable | Rol / Permiso Requerido | Visibilidad en Selector "¿Qué vas a actualizar?" |
| :--- | :--- | :--- |
| **Estado y operatividad global** | `ROLE_OPERACIONES` | Visible solo si el usuario posee este rol |
| **Fecha de baja de sitio** | Permiso `Edit fecha baja sitio` | Visible solo si posee permiso de baja |
| **Última fecha de tráfico** | Permiso `Edit fecha trafico` | Visible solo si posee permiso de tráfico |
| **Código anterior y reubicado** | `ROLE_REUBICADOR` | Visible solo si posee rol de reubicación |
| **Fecha de master plan** | `ROLE_DESPLIEGUE` | Visible solo si posee rol de despliegue |
| **Nombre de estación** | Permiso `Edit Nombre estacion` | Visible solo si posee permiso de nombre |

---

## 4. Reglas de Negocio Oficiales

* **`RN-SIT-037` [Consistencia Estado vs Operatividad]:** Un sitio no puede ser `INACTIVO` y `OPERATIVO` al mismo tiempo. Al pasar a inactivo, la operatividad cambia a `INOPERATIVO` y se exige fecha de baja (`MSG-SIT-ERR-019`).
* **`RN-SIT-038` [Cascada de Fecha de Baja y Reversión]:** La asignación de fecha de baja dispara automáticamente el apagado del sitio. La reversión de baja (blanqueo) solo está permitida sobre el nodo principal de un clúster (`MSG-SIT-ERR-020`).
* **`RN-SIT-039` [Desduplicación Heurística de Tráfico]:** Si el archivo contiene el mismo Código Único repetido con fechas de tráfico diferentes, el sistema conserva automáticamente la fecha más reciente y descarta las anteriores sin generar error.
* **`RN-SIT-040` [Anti-Colisión en Reubicaciones]:** Un sitio no puede ser código anterior ni reubicado de sí mismo. Se bloquean asignaciones que generen bucles de reubicación (`MSG-SIT-ERR-024`, `MSG-SIT-ERR-025`).
* **`RN-SIT-041` [Identificación Dual en Master Plan]:** Se permite cargar fechas de master plan utilizando el Código Único o el Código de Seguimiento de BYS, proyectando siempre fechas a futuro (`MSG-SIT-ERR-028`).
* **`RN-SIT-042` [Unicidad Global de Nombre]:** Se valida que el nuevo nombre no exista en otra estación ni registre obras activas en ejecución (`MSG-SIT-ERR-030`).

---

## 5. Mensajes del Sistema

* `MSG-SIT-ERR-019`: *"Inconsistencia: Un sitio con estado INACTIVO debe registrar operatividad INOPERATIVO y fecha de baja obligatoria."*
* `MSG-SIT-ERR-020`: *"La reversión de baja (blanqueo de fecha) solo está permitida para el nodo principal de la estación."*
* `MSG-SIT-ERR-024`: *"El código anterior no puede ser igual al código único procesado (autorreferencia no permitida)."*
* `MSG-SIT-ERR-025`: *"El código reubicado ya se encuentra registrado y activo en otra estación."*
* `MSG-SIT-ERR-028`: *"Fecha de master plan inválida o anterior a la fecha actual."*
* `MSG-SIT-ERR-030`: *"El nombre de estación ya existe en inventario o registra obras en ejecución activas."*

---

## 6. Criterios de Aceptación (Escenarios BDD)

### Escenario 1: Rechazo por inconsistencia entre estado administrativo y operatividad
* **Dado que** un usuario con rol `ROLE_OPERACIONES` carga una plantilla de "Estado y operatividad global"
* **Cuando** una fila especifica `INACTIVO` como estado y `OPERATIVO` como operatividad
* **Entonces** la fila se marca con `ERROR` en el Paso 2 con mensaje `MSG-SIT-ERR-019`
* **Y** no se permite su persistencia en el Paso 3.

### Escenario 2: Desduplicación automática de fechas de tráfico en el mismo archivo
* **Dado que** un archivo contiene dos filas para el sitio `LI07395` con fechas `2026-08-10` y `2026-09-15`
* **Cuando** se ejecuta la validación del Paso 2
* **Entonces** el sistema unifica el registro en memoria manteniendo la fecha más reciente `2026-09-15` con estado `OK`.

---

## 7. Evidencias Visuales

* **Gestión de Roles Múltiples:** `asignacion_multiple_roles_usuario.png`
* **Paso 1 Selección de Casuística:** `pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 2 Validación Semántica:** `segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`
* **Paso 3 Resultados de Ciclo de Vida:** `tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`
