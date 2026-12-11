---
id: HU-FIJ-007
title: Maestro de Proyectos, Parametrización de Infraestructura y Bandeja DataTable
epic: Fija / Mantenimiento de Proyectos
domain: fija
parent_flow: "FL-FIJ-RT-MANTENIMIENTO_ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: mantenimiento_proyectos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-030
  - RN-FIJ-031
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información técnica o de topología pendiente de homologación formal.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-007` ✅ **[Dato Entregado]**
- **Título de la Historia:** Maestro de Proyectos, Parametrización de Infraestructura (Tipo Central, Label, Gerencia) y DataTable de Proyectos ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan de Obras / HubLean Fija ✅ **[Dato Entregado]**
- **Módulo Funcional:** Mantenimiento de Proyectos / Tab "PROYECTO" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Gestor Integratel / Administrador de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Administrar el catálogo maestro de proyectos de red fija mediante una grilla interactiva paginada, con herramientas de exportación multiformato y un formulario modal para registrar y editar proyectos asociando tipologías de central, rotulado de red, gerencias responsables y estado operativo ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Establecer la estructura organizativa y técnica de primer nivel que agrupa los subproyectos y gobierna las obras de telecomunicaciones a nivel nacional ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El maestro de proyectos es la entidad raíz en la jerarquía de red fija. Cada proyecto define la gerencia responsable, los tipos de nodos donde puede desplegarse (MDF, Nodo, EBC) y el tipo de rotulado topológico (Central, Troba), sirviendo de base para la creación de subproyectos y planes de obra.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario autenticado accede a la opción `Mantenimiento de Proyectos` y selecciona la pestaña `PROYECTO`.
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez guardado o actualizado el proyecto, los gestores pueden asociar subproyectos, inspeccionar sus fases anuales (`HU-FIJ-008`) o configurar actividades técnicas vinculadas (`HU-FIJ-009`).
- **Premisa de Estado Operativo (✅ Entregado):**  
  Los proyectos pueden estar en estado `ACTIVO` o `INACTIVO`. Los proyectos inactivos no pueden seleccionarse para nuevas obras.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Bandeja Principal (DataTable)
- **Volumen y Paginación:** Paginador configurado a **15 filas por página** sobre un universo base de aproximadamente 198 registros ✅ **[Dato Entregado]**.
- **Herramientas de Exportación y Búsqueda:**  
  - Botones de exportación: `Copiar`, `Imprimir`, `PDF`, `Excel (.xlsx)` y `CSV` ✅ **[Dato Entregado]**.
  - Caja de búsqueda reactiva en tiempo real por coincidencia de texto en cualquier columna ✅ **[Dato Entregado]**.
- **Columnas de la Grilla:**
  1. `PROYECTO`: Nombre/descripción oficial del proyecto.
  2. `TIPO CENTRAL`: Tipologías de central asignadas (ej. MDF, NODO, EBC).
  3. `TIPO LABEL`: Tipologías de etiquetado topológico asignadas (ej. CENTRAL, TROBA).
  4. `GERENCIA`: Gerencias institucionales asociadas.
  5. `ESTADO`: Badge visual con estilo diferenciado (`ACTIVO` / `INACTIVO`).
  6. `ACCIONES`: Contenedor de botones de interacción por fila.

### 3.2 Acciones por Fila
1. **Botón "Editar" (Icono Lápiz):** Abre el modal en modo edición precargando los datos del proyecto seleccionado ✅ **[Dato Entregado]**.
2. **Botón "Ver Subproyectos por Fase" (Icono Lupa / Inspección):** Abre el modal de inspección de subproyectos y cupos por fase (`HU-FIJ-008`) ✅ **[Dato Entregado]**.

### 3.3 Modal "NUEVO PROYECTO" / "EDITAR PROYECTO"

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento y Opciones | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Proyecto** | Input Text | **Sí** | Denominación del proyecto. Se aplica `trim()` automático en extremos, codificación UTF-8 pura y validación de unicidad. | ✅ [Dato Entregado] |
| **Tipo Central** | Selector Múltiple | **Sí** | Catálogo base: `MDF`, `NODO`, `EBC`. Permite seleccionar una o varias tipologías. | ⚠️ [FALTA AGREGAR / POR DEFINIR: Definición técnica detallada de cada tipo de central] |
| **Tipo Label** | Selector Múltiple | **Sí** | Catálogo base: `CENTRAL`, `TROBA`. Permite asignación múltiple de topología. | ⚠️ [FALTA AGREGAR / POR DEFINIR: Definición formal de reglas de rotulado topológico] |
| **Gerencia** | Selector Múltiple | **Sí** | Catálogo institucional de 10 gerencias: <br>1. Despliegue y Modernización<br>2. PEX<br>3. Calidad de Redes<br>4. Proveedores<br>5. Gestión de Redes<br>6. STC Provincias<br>7. STC Lima<br>8. Planta Externa y Despliegue<br>9. Tecnología<br>10. STC y Acceso Fijo | ✅ [Dato Entregado] |
| **Estado** | Selector Dropdown | **Sí** | Opciones: `ACTIVO`, `INACTIVO`. | ✅ [Dato Entregado] |
| **Botón Cancelar** | Botón Secundario | No | Cierra el modal sin guardar cambios. | ✅ [Dato Entregado] |
| **Botón Guardar** | Botón Primario (Submit) | **Sí** | Valida campos obligatorios, persiste la configuración y actualiza la grilla reactiva. | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo usuarios con roles autorizados (Gestor Integratel / Administrador) pueden acceder a la gestión de proyectos. | ✅ Validado |
| **`RN-FIJ-030`** | **Normalización, Sanitización UTF-8 y Unicidad** | El nombre de proyecto no puede estar vacío, se recortan espacios en blanco, se valida codificación UTF-8 y se verifica que no exista duplicidad de nombres activos. | ✅ Validado |
| **`RN-FIJ-031`** | **Parametrización de Infraestructura y Gerencia** | Todo proyecto requiere al menos un Tipo de Central, un Tipo de Label y una Gerencia asignada. Los cambios aplican de forma atómica a la configuración. | ✅ Validado |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-FIJ-031`  
  *Texto oficial:* `"Parámetros de proyecto guardados exitosamente: Tipos de Central, Tipos de Label y Gerencias asociadas actualizadas."`
- **Mensaje de Error de Validación:** `MSG-FIJ-030`  
  *Texto oficial:* `"El nombre del proyecto es obligatorio, debe ser único y contener caracteres válidos en codificación UTF-8."`

---

## 6. Evidencias Visuales y Referencias

- **Pestaña UI Origen:** Módulo Mantenimiento de Proyectos -> Tab `PROYECTO`.
- **Modo de Operación:** Grilla interactiva con modales de alta/edición y visor de subproyectos.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @mantenimiento_proyectos_fija
Característica: Maestro de Proyectos Red Fija, Edición de Parámetros y Matriz de Gerencias

  @smoke @happy_path
  Escenario: Edición exitosa del nombre y parámetros macro de un Proyecto Fija
    Dado que el usuario accede al Maestro de Proyectos Fija
    Cuando edita la descripción del proyecto "Planta Externa 2026"
    Y selecciona las gerencias operativas elegibles
    Entonces el sistema valida la unicidad del nombre y persiste los cambios con MSG-FIJ-031

  @validation @negative
  Escenario: Rechazo de creación de proyecto con nombre duplicado
    Dado un proyecto registrado con el nombre "PROYECTO MAYORISTA"
    Cuando el usuario intenta crear un nuevo proyecto con el mismo nombre
    Entonces el sistema bloquea la acción emitiendo el mensaje MSG-FIJ-030
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 156 (`HU-FIJ-007`)
- **Jira / Requerimiento:** `REQ-FIJ-007 / HU-FIJ-007`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_proyectos.md`
