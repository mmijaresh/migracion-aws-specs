---
id: HU-FIJ-002
title: Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad de Cambios
epic: Dominio Fija / Mantenimiento de Maestros
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_subproyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-021
  - RN-FIJ-022
  - RN-FIJ-025
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Requerimiento y comportamiento funcional especificado por el negocio.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Definiciones o acuerdos de integración funcional pendientes por confirmar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-002` ✅ **[Dato Entregado]**
- **Título de la Historia:** Gestión del Ciclo de Vida del Subproyecto, Inactivación Controlada y Trazabilidad de Cambios ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** HubLean / Plan de Obras ✅ **[Dato Entregado]**
- **Módulo Funcional:** HubLean -> Reportes -> Mantenimiento -> Subproyecto (Fija) -> Acciones de Fila y Modal de Auditoría ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Administrar los estados del ciclo de vida del subproyecto (inactivación lógica, reactivación), asegurar que un subproyecto inactivo no sea editado accidentalmente y consultar una bitácora detallada de modificaciones que muestre el antes y después de cada dato modificado ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Proteger el historial de obras pasadas asociadas al subproyecto, evitar desalineaciones operativas por cambios en subproyectos cerrados y disponer de evidencia auditable sobre quién y cuándo modificó los parámetros del sistema ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Los subproyectos contienen la historia operativa de cientos de obras ejecutadas. No pueden ser eliminados del sistema para no romper la trazabilidad histórica de obras y certificaciones. Cuando un subproyecto ya no debe utilizarse, se inactiva; mientras esté inactivo, el sistema impide editar sus parámetros para resguardar su consistencia, permitiendo su reactivación si el negocio lo requiere.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra en la bandeja principal de subproyectos (`HU-FIJ-001`) y ubica el registro deseado.
- **Paso posterior en la operación (✅ Entregado):**  
  - Al presionar **Inactivar**, el sistema solicita confirmación obligatoria. Al aceptar, el subproyecto cambia de estado y se bloquean las opciones de edición.
  - Al presionar **Reactivar**, el subproyecto vuelve a estar disponible para edición y uso operativo.
  - Al presionar **Ver Log**, se abre una ventana con el detalle cronológico de cambios.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - Subproyecto en estado `ACTIVO`: Permite consultar auditoría, editar configuración e inactivar.
  - Subproyecto en estado `INACTIVO`: Permite consultar auditoría y reactivar. **Bloquea y oculta** la opción de edición directa.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Acciones por Registro y Comportamiento de Interfaz

| Acción / Control | Elemento Visual | Condición de Disponibilidad | Comportamiento Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- | :--- |
| **Ver Log** | Botón con icono de Ojo | Disponible en estado Activo e Inactivo | Abre una ventana modal que presenta la cronología de cambios del subproyecto, mostrando la comparación entre el valor anterior y el valor nuevo de cada campo alterado. | ✅ **[Dato Entregado]** |
| **Editar** | Botón con icono de Lápiz | Solo visible y habilitado si el subproyecto está en estado `ACTIVO` | Despliega el configurador integral del subproyecto con los datos precargados. Si el subproyecto está inactivo, el botón no se muestra. | ✅ **[Dato Entregado]** |
| **Inactivar** | Botón con icono de Inactivación/Tacho | Solo visible si el subproyecto está en estado `ACTIVO` | 1. Despliega un diálogo de confirmación: `"¿Está seguro de inactivar el suproyecto? Asegurese de validar la información!!"` con opciones **SÍ** y **NO**.<br>2. Al confirmar, el estado cambia a `INACTIVO` sin borrar información.<br>3. Registra el evento en la bitácora de trazabilidad.<br>4. Emite mensaje de éxito: `"Se inactivó el subproyecto exitosamente."`. | ✅ **[Dato Entregado]** |
| **Reactivar** | Botón con icono de Reactivación/Switch | Solo visible si el subproyecto está en estado `INACTIVO` | Solicita confirmación y, al aceptar, restituye el subproyecto al estado `ACTIVO`, habilitando nuevamente la opción de edición. | ✅ **[Dato Entregado]** |
| **Validación del Nombre del Subproyecto** | Campo de texto en formularios | En creación y edición de subproyectos | Elimina automáticamente espacios redundantes al inicio y final (`trim`), y valida que el texto no contenga caracteres especiales corruptores (`RN-FIJ-021`). | ✅ **[Dato Entregado]** |

### 3.2 Modal de Trazabilidad y Auditoría ("Ver Log")

| Columna en Modal | Tipo de Dato | Comportamiento Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **Fecha y Hora** | Fecha y hora estándar | Momento exacto en que se efectuó el cambio. | ✅ **[Dato Entregado]** |
| **Usuario Responsable** | Nombre y usuario | Identificación del operador que realizó la modificación. | ✅ **[Dato Entregado]** |
| **Acción Realizada** | Etiqueta (`Creación`, `Modificación`, `Inactivación`, `Reactivación`) | Tipo de operación ejecutada en el sistema. | ✅ **[Dato Entregado]** |
| **Campo Modificado** | Texto descriptivo | Nombre funcional del parámetro que cambió (ej: *SLA de Ejecución*, *Complejidad de Diseño*). | ✅ **[Dato Entregado]** |
| **Valor Anterior** | Texto | Valor que tenía el parámetro antes del cambio. | ✅ **[Dato Entregado]** |
| **Valor Nuevo** | Texto | Valor asignado tras la modificación. | ✅ **[Dato Entregado]** |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado / Auditoría |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios autenticados con permisos de administración pueden inactivar, reactivar o auditar subproyectos. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-021`** | **Normalización, Sanitización y Validación de Texto** | Limpieza automática de espacios en blanco y control de caracteres válidos en el nombre del subproyecto. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-022`** | **Inactivación Lógica y Bloqueo de Edición** | La baja es exclusivamente lógica para preservar la historia de obras. Bloqueo estricto de edición para registros inactivos. | ✅ **[Dato Entregado]** |
| **`RN-FIJ-025`** | **Auditoría y Trazabilidad Transaccional Delta** | Toda creación, modificación o cambio de estado genera un registro inmutable en la bitácora con detalle de valores previos y nuevos. | ✅ **[Dato Entregado]** |

---

## 5. Mensajería del Sistema

- **Diálogo de Confirmación (Inactivar):** `MSG-CNF-022`  
  *Texto oficial:* `"¿Está seguro de inactivar el suproyecto? Asegurese de validar la información!!"`
- **Mensaje de Éxito (Inactivación):** `MSG-SUC-022`  
  *Texto oficial:* `"Se inactivó el subproyecto exitosamente."`
- **Mensaje de Error (Validación de Nombre):** `MSG-FIJ-021`  
  *Texto oficial:* `"El nombre del subproyecto contiene caracteres inválidos o espacios redundantes. Aplique un formato válido."`
- **Mensaje de Error (Intento de Modificación en Inactivo):** `MSG-FIJ-022`  
  *Texto oficial:* `"No se puede editar un subproyecto en estado INACTIVO. Debe reactivarlo previamente para modificar sus parámetros."`

---

## 6. Referencias Visuales y Auditoría de Brechas

- **Ruta de Evidencias:** `04_borradores/HU-FIJ-002/assets/`
- **Descripción de Pantalla:** Diálogo modal de confirmación con botones SÍ y NO, modal de historial de cambios con tabla comparativa y actualización reactiva de botones de fila.
- **Auditoría de Brechas:**
  - ⚠️ `[FALTA AGREGAR / POR DEFINIR]`: Definir si la consulta del historial de auditoría debe permitir filtrado por rango de fechas o usuario específico.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_subproyectos_fija
Característica: Gestión del Ciclo de Vida de Subproyectos Fija, Inactivación y Bitácora Delta

  @happy_path
  Escenario: Inactivación lógica de un subproyecto Fija sin obras pendientes
    Dado un subproyecto Fija en estado "ACTIVO" sin obras en ejecución
    Cuando el gestor selecciona "Inactivar" y confirma la acción
    Entonces el estado del subproyecto cambia a "INACTIVO"
    Y registra la traza del cambio de estado en la bitácora delta

  @validation @negative
  Escenario: Rechazo de inactivación de subproyecto con obras activas
    Dado un subproyecto Fija con obras registradas en estado "EN OBRA"
    Cuando el gestor solicita inactivar el subproyecto
    Entonces el sistema bloquea la acción emitiendo el mensaje de restricción correspondiente
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 151 (`HU-FIJ-002`)
- **Jira / Requerimiento:** `REQ-FIJ-002 / HU-FIJ-002`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_subproyectos.md`
