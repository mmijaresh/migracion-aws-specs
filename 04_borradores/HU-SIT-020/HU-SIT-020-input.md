---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-008
title: "Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-119
  - RN-SIT-120
  - RN-SIT-121
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Modelo y Longitud de Jumpers de Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-008`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Modelo Jumper y Longitud Jumper")
- **Rol de Usuario (Como):** Usuario de Operaciones / Infraestructura Pasiva con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar masivamente las especificaciones del cableado jumper (modelo homologado y longitud en metros) asociado a las celdas existentes, validando la existencia en catálogo y límites técnicos.
- **Valor / Beneficio (Para):** Garantizar la actualización precisa del inventario de cableado coaxial/RF tras sustituciones, adecuaciones de torre o mantenimiento preventivo, evitando la modificación inadvertida de otros atributos de celda.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización masiva de cableado físico.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Modelo Jumper y Longitud Jumper"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda`, `Modelo Jumper` y `Longitud Jumper`.
- Desde el modal "Catálogos", puede descargar específicamente el catálogo oficial de **Modelo Jumper**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico presenta 3 selectores de columnas (Código de Celda, Columna Modelo Jumper, Columna Longitud Jumper), indicando visualmente que el Modelo Jumper es un campo de catálogo.
- Al presionar "Validar", el sistema valida:
  - Existencia de la celda en la base de datos.
  - Correspondencia del modelo de jumper con el catálogo maestro.
  - Que la longitud informada cumpla con el rango técnico permitido.
- Despliega la tabla con estados `OK` y `ERROR` (detallando el motivo de rechazo por campo).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Modelo Jumper** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe coincidir exactamente con un modelo activo en el catálogo maestro (RN-SIT-119). | ✅ [Dato Entregado] |
| **Longitud Jumper** | Entero numérico | Opcional (si se informa, se actualiza) | Longitud física del cableado. Rango permitido: `[0 a 65535]` (RN-SIT-120). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-119`** | Validación Estricta de Catálogo de Jumpers | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-120`** | Validación de Rango Numérico para Longitud | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-121`** | Independencia de Parámetros de Radiofrecuencia (Jumpers) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Regla de Vaciado Explícito | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-087`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-084`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-086`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Modelo Jumper y Longitud Jumper".
- `carga_masiva_cell_inventory_3.png`: Modal de catálogos donde se ubica el catálogo descargable de Modelo Jumper.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Precisar la unidad de medida estándar de la longitud del jumper (metros o milímetros) y si se debería admitir decimales en caso de longitudes cortas de parcheo (ej. 1.5 m).
  2. ⚠️ **[POR DEFINIR]:** Definir si el sistema debe sugerir o advertir un límite operacional máximo más realista para la longitud de un jumper (ej. advertir si supera los 30 metros).
