---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-016
title: "Carga Masiva: Edición Segmentada del Modelo de Equipo en Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-145
  - RN-SIT-146
  - RN-SIT-147
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada del Modelo de Equipo en Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-016`
- **Título de la Historia:** Carga Masiva: Edición Segmentada del Modelo de Equipo en Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Modelo Equipo")
- **Rol de Usuario (Como):** Usuario de Operaciones / Gestión de Hardware con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar de forma masiva el modelo de equipo de hardware (eNodeB/BTS/BBU) asociado a celdas existentes, validando que el modelo pertenezca al catálogo maestro homologado.
- **Valor / Beneficio (Para):** Mantener actualizado el inventario de equipamiento activo tras modernizaciones de hardware (hardware swap), renovaciones tecnológicas o cambios de proveedor sin afectar la configuración lógica ni física de radiofrecuencia.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización del hardware asociado a la celda.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Modelo Equipo"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda` y `Modelo Equipo`.
- Desde el modal **"Catálogos"**, puede descargar específicamente el catálogo de **Modelo Equipo**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 2 selectores de columnas: Código de Celda y Columna Modelo Equipo (con ícono de catálogo maestro).
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que el modelo de equipo informado exista en la tabla maestra de equipos homologados.
  - Que no se intente vaciar explícitamente (`"null"`) el modelo de equipo.
- Despliega la tabla con estados `OK` y `ERROR` (detallando modelos inexistentes o celdas no encontradas).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo modelo de equipo exclusivamente en las celdas válidas (`OK`).
- Esta operación no impacta en balances de potencia ni diagramas de antena, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Modelo Equipo** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe coincidir estrictamente con un modelo registrado en el catálogo maestro de Equipos (ej. BTS, BBU, macro/micro) (RN-SIT-145). Se prohíbe el vaciado explícito (`"null"`) (RN-SIT-146). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-145`** | Validación Estricta de Catálogo de Equipos (Modelo Equipo) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-146`** | Prohibición de Vaciado en Modelo Equipo | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-147`** | Aislamiento Técnico (Modelo Equipo) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-105`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-106`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Modelo Equipo".
- `carga_masiva_cell_inventory_3.png`: Acceso al catálogo descargable de Modelo Equipo.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si debe validarse coherencia entre el fabricante del nuevo modelo de equipo y la tecnología móvil de la celda (ej. equipamiento exclusivo 4G vs tecnología de celda 3G).
  2. ⚠️ **[POR DEFINIR]:** Precisar si el modelo de equipo debe actualizarse de forma sincronizada para todas las celdas que conviven en el mismo nodo físico.
