---
id: HU-SIT-025
title: Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-134
  - RN-SIT-135
  - RN-SIT-136
status: Validado_Funcional
priority: High
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada del Nombre de Nodo en Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-013`
- **Título de la Historia:** Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Nombre Nodo")
- **Rol de Usuario (Como):** Usuario de Operaciones / Mantenimiento de Inventario con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar masivamente el nombre descriptivo del nodo de red asociado a celdas existentes, validando que la cadena no exceda los límites de caracteres permitidos.
- **Valor / Beneficio (Para):** Estandarizar la nomenclatura de nodos tras renombraciones operativas, homogeneizaciones de red o traspasos de sitios sin alterar parámetros de radiofrecuencia ni configuraciones lógicas.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización administrativa de la nomenclatura del nodo.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Nombre Nodo"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda` y `Nombre Nodo`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 2 selectores de columnas: Código de Celda y Columna Nombre Nodo.
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos (`RN-SIT-107`).
  - Que el nombre del nodo no exceda los 127 caracteres máximos permitidos (`RN-SIT-134`). Admite cualquier combinación de valores numéricos, alfabéticos, alfanuméricos, caracteres especiales y espacios (sin forzar mayúsculas).
  - No valida coincidencia contra el nombre del sitio en Códigos Únicos (es un campo libre).
  - Prohíbe el envío explícito de `"null"` o vaciado (`RN-SIT-135`).
- Despliega la tabla con estados `OK` y `ERROR` (detallando celdas no encontradas o longitud excedida).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo nombre del nodo en las celdas válidas (`OK`).
- No impacta en parámetros de RF, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Nombre Nodo** | Texto libre (alfanumérico / caracteres especiales / espacios) | Opcional (si se informa, se actualiza) | Nombre descriptivo o identificador del nodo. Admite cualquier valor numérico, alfabético, alfanumérico, caracteres especiales y espacios; no fuerza mayúsculas ni valida coincidencia contra el nombre de sitio en Códigos Únicos. Longitud máxima: `127 caracteres` (`RN-SIT-134`). Se prohíbe el vaciado explícito mediante `"null"` (`RN-SIT-135`). Si viene en blanco, preserva el valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Permisividad Total de Caracteres y Formato Libre (As-Is):**  
>    El sistema no fuerza mayúsculas ni restringe caracteres especiales (admite comillas, barras, guiones, símbolos, espacios, letras y números). El único control de integridad es el límite máximo de 127 caracteres (`RN-SIT-134`).
> 2. **Independencia Frente a Códigos Únicos (As-Is):**  
>    El campo `Nombre Nodo` es un valor descriptivo libre; el sistema no valida ni exige coincidencia contra el nombre oficial del sitio registrado en el módulo de Códigos Únicos (`RN-SIT-134`, `RN-SIT-136`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-134`** | Control Estricto de Longitud y Formato Permisivo (Nombre Nodo) | Longitud máxima de 127 caracteres. Admite texto libre (números, letras, caracteres especiales, espacios) sin forzar mayúsculas ni requerir coincidencia con Códigos Únicos. | ✅ [Dato Entregado] |
| **`RN-SIT-135`** | Prohibición de Vaciado en Nombre Nodo | Se prohíbe el envío explícito de `"null"` o vaciado; toda celda debe mantener un nombre de nodo asignado. | ✅ [Dato Entregado] |
| **`RN-SIT-136`** | Aislamiento Técnico (Nombre Nodo) | La modificación de la nomenclatura del nodo no altera parámetros de radiofrecuencia (PIRE, haz, ganancia) ni configuraciones lógicas. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-096`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-097`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Nombre Nodo".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Validación de Caracteres y Mayúsculas en Nombre de Nodo:**  
     Se permite el ingreso de cualquier valor numérico, alfabético, alfanumérico, espacios y caracteres especiales (incluyendo comillas, barras y signos). El sistema no fuerza mayúsculas ni restringe patrones; el único control aplicado es la longitud máxima de 127 caracteres (`RN-SIT-134`).
  2. ✅ **[Dato Entregado]: Independencia Frente a Nombre de Sitio en Códigos Únicos:**  
     El campo es libre y no valida coincidencia alguna contra el nombre de sitio registrado en el módulo de Códigos Únicos (`RN-SIT-134`, `RN-SIT-136`).
