---
id: HU-FIJ-009
title: Matriz y Parametrización de Actividades Operativas por Subproyecto
epic: Fija / Mantenimiento de Proyectos
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-028
  - RN-FIJ-032
status: Draft
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros adicionales de baremo por homologar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-009` ✅ **[Dato Entregado]**
- **Título de la Historia:** Matriz y Parametrización de Actividades Operativas por Subproyecto ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan de Obras / HubLean Fija ✅ **[Dato Entregado]**
- **Módulo Funcional:** Mantenimiento de Proyectos / Tab "ACTIVIDAD POR SUBPROYECTO" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor de Ingeniería / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Consultar, filtrar y vincular actividades técnicas operativas estandarizadas a cada subproyecto mediante un catálogo seleccionable y una grilla interactiva paginada con capacidad de edición ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Gobernar de forma granular qué tareas técnicas y operativas de campo están autorizadas para ejecutarse y liquidarse en cada tipología de subproyecto ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Cada subproyecto requiere una matriz de actividades técnicas específicas (desinstalación, desmontaje, traslado, apagado, retiro). Los gestores configuran estas asociaciones para que las contratas únicamente puedan reportar y liquidar actividades autorizadas para ese tipo de trabajo.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario accede a `Mantenimiento de Proyectos` y selecciona la pestaña `ACTIVIDAD POR SUBPROYECTO`.
- **Paso posterior en la operación (✅ Entregado):**  
  Las actividades vinculadas quedan disponibles para la generación de órdenes de trabajo y valorización de mano de obra en campo.
- **Premisa de Estado Operativo (✅ Entregado):**  
  Solo se pueden asociar actividades a subproyectos en estado `ACTIVO`.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Filtros y Cabecera
- **Selector de Subproyecto (Dropdown):** Permite filtrar la grilla por un subproyecto específico (ejemplo funcional: `ADECUACIONES MIGRACION URA SALAVERRY`) ✅ **[Dato Entregado]**.
- **Botón Primario "NUEVO ACTIVIDAD":** Abre el formulario/modal para registrar una nueva vinculación de actividad al subproyecto seleccionado ✅ **[Dato Entregado]**.

### 3.2 Grilla DataTable
- **Paginación:** 15 filas por página con selector de páginas ✅ **[Dato Entregado]**.
- **Buscador Reactivo:** Búsqueda en tiempo real por coincidencia de texto ✅ **[Dato Entregado]**.
- **Columnas de la Grilla:**
  1. `SUB PROYECTO`: Nombre del subproyecto asociado.
  2. `ACTIVIDAD`: Denominación de la actividad técnica estandarizada.
  3. `ACCION`: Botón de acción por fila.

### 3.3 Catálogo de Actividades Técnicas Mapeadas
El sistema incluye las 6 actividades técnicas iniciales del catálogo:
1. `Desinstalación Cable Enlace Multipar Cobre hasta 100 pares de 50m` ✅ **[Dato Entregado]**
2. `Desmontaje de Rack Newton` ✅ **[Dato Entregado]**
3. `Desmontaje de Gabinete Cerrado` ✅ **[Dato Entregado]**
4. `Retiro de Jumper Óptico x SITE` ✅ **[Dato Entregado]**
5. `APAGADO DE EQUIPOS` ✅ **[Dato Entregado]**
6. `TRASLADO DE TROBAS A OTRO HUB (HASTA 4 TROBAS)` ✅ **[Dato Entregado]**

### 3.4 Acciones por Registro
- **Botón "Editar" (Icono Lápiz):** Permite modificar o reasignar la relación entre el subproyecto y la actividad técnica seleccionada ✅ **[Dato Entregado]**.

| Campo en Pantalla / Modal | Tipo de Control | ¿Obligatorio? | Comportamiento | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Subproyecto** | Selector Dropdown | **Sí** | Lista de subproyectos activos disponibles. | ✅ [Dato Entregado] |
| **Actividad Técnica** | Selector Dropdown | **Sí** | Catálogo de actividades estandarizadas. | ✅ [Dato Entregado] |
| **Botón Guardar** | Botón Primario | **Sí** | Persiste la asociación en la matriz operativa. | ✅ [Dato Entregado] |
| **Botón Cancelar** | Botón Secundario | No | Cancela la operación sin registrar cambios. | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios con permisos de ingeniería o administración pueden configurar la matriz de actividades. | ✅ Validado |
| **`RN-FIJ-028`** | **Asignación Automática de Partidas por Nivel de Complejidad y Kit de Licencias** | Las actividades configuradas se integran con el esquema de baremos y partidas del subproyecto. | ✅ Validado |
| **`RN-FIJ-032`** | **Matriz Operativa M:N de Actividades Técnicas por Subproyecto** | Un subproyecto puede tener múltiples actividades y una actividad puede estar asignada a múltiples subproyectos. Se prohíbe duplicar la misma actividad en un mismo subproyecto. | ✅ Validado |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-FIJ-032`  
  *Texto oficial:* `"Actividad técnica asignada/actualizada correctamente para el subproyecto {subproyecto}."`
- **Mensaje de Error (Duplicidad):**  
  *Texto:* `"La actividad técnica seleccionada ya se encuentra asociada a este subproyecto."`

---

## 6. Evidencias Visuales y Referencias

- **Pestaña UI Origen:** Mantenimiento de Proyectos -> Tab `ACTIVIDAD POR SUBPROYECTO`.
- **Estructura Visual:** Cabecera con selector y botón "NUEVO ACTIVIDAD", seguido de DataTable paginada a 15 filas.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_proyectos
Característica: Matriz y Parametrización de Actividades Operativas por Subproyecto

  @smoke @happy_path
  Escenario: Vinculación exitosa de una actividad técnica operativa a un subproyecto
    Dado que el gestor se encuentra en la pestaña "ACTIVIDAD POR SUBPROYECTO"
    Y selecciona el subproyecto "ADECUACIONES MIGRACION URA SALAVERRY"
    Cuando presiona "NUEVO ACTIVIDAD" y selecciona "Desmontaje de Rack Newton"
    Y confirma el guardado
    Entonces el sistema asocia la actividad al subproyecto en la matriz operativa
    Y emite la confirmación MSG-FIJ-032 actualizando la tabla paginada a 15 filas

  @validation @negative
  Escenario: Bloqueo por intento de duplicidad de actividad en un mismo subproyecto
    Dado que la actividad "APAGADO DE EQUIPOS" ya se encuentra vinculada al subproyecto
    Cuando el gestor intenta asociar nuevamente la misma actividad al subproyecto
    Entonces el sistema interrumpe la acción
    Y notifica que la actividad técnica seleccionada ya se encuentra asociada
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 158 (`HU-FIJ-009`)
- **Jira / Requerimiento:** `REQ-FIJ-009 / HU-FIJ-009`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_actividades_y_firmantes_eecc.md`
