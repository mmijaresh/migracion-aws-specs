---
id: HU-SIT-023
title: Carga Masiva: Edición Segmentada de Código de Cruce en Celdas
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-129
  - RN-SIT-130
status: Validado_Funcional
priority: High
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Código de Cruce en Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-011`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Código de Cruce en Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Código de cruce")
- **Rol de Usuario (Como):** Usuario de Operaciones / Planificación de Red con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV ultraligero para actualizar o asociar masivamente códigos de cruce o identificadores externos de proyectos a celdas existentes, validando los límites de longitud de caracteres.
- **Valor / Beneficio (Para):** Garantizar la correlación y trazabilidad entre el inventario de celdas y otros sistemas corporativos legados o externos (ERP, proyectos de despliegue, OSS) sin modificar ningún parámetro técnico ni físico de la red.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización administrativa de correlación de datos (código de cruce).

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Código de cruce"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda` y `Codigo Cruce`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 2 selectores de columnas: Código de Celda y Columna Código Cruce.
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que el texto no sobrepase los 31 caracteres máximos permitidos (`RN-SIT-129`). Admite cualquier valor numérico, alfabético, caracteres especiales y espacios. No se valida unicidad (múltiples celdas pueden compartir el mismo código de cruce).
- Despliega la tabla con estados `OK` y `ERROR` (detallando si la celda no existe o si se excede la longitud).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo código de cruce exclusivamente en las celdas válidas (`OK`).
- Esta operación no impacta en variables de radiofrecuencia, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Código Cruce** | Texto libre (alfanumérico / caracteres especiales / espacios) | Opcional (si se informa, se actualiza) | Identificador externo o clave de cruce. Admite cualquier valor numérico, alfabético, alfanumérico, caracteres especiales y espacios. No requiere unicidad (múltiples celdas pueden compartir el mismo código de cruce). Longitud máxima: `31 caracteres` (`RN-SIT-129`). Si viene en blanco, preserva valor original (`RN-SIT-103`). Admite vaciado explícito mediante `"null"` (`RN-SIT-104`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Permisividad Total de Caracteres y Formato (As-Is):**  
>    El sistema no aplica filtros restrictivos por expresiones regulares ni formatos rígidos (como solo mayúsculas o guiones); se admite cualquier combinación de caracteres alfanuméricos, alfabéticos, numéricos, símbolos especiales y espacios, condicionado únicamente a respetar la longitud máxima de 31 caracteres (`RN-SIT-129`).
> 2. **Sin Restricción de Unicidad entre Celdas (As-Is):**  
>    El código de cruce es un identificador de integración referencial y no un campo único. El sistema permite que múltiples celdas (sean del mismo o de distintos proyectos/sitios) compartan idéntico código de cruce sin generar alertas ni bloqueos (`RN-SIT-130`, `RN-SIT-129`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-129`** | Control Estricto de Longitud de Cadena (Código Cruce) | Longitud máxima de 31 caracteres. Permite cualquier valor numérico, alfabético, caracteres especiales y espacios sin restricción de formato ni exigencia de unicidad entre celdas. | ✅ [Dato Entregado] |
| **`RN-SIT-130`** | Independencia Funcional de Código de Cruce | La modificación o vaciado del código de cruce tiene cero impacto técnico (no recalcula PIRE, haz ni ganancia). Su uso es referencial / externo. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Regla de Vaciado Explícito | Admite vaciado explícito mediante la palabra reservada `"null"`. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-093`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Código de cruce".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las 2 columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Formato y Caracteres Permitidos en Código de Cruce:**  
     Se permite el ingreso de cualquier valor numérico, alfabético, alfanumérico, caracteres especiales, espacios, etc., sin restricción de formato estandarizado ni patrones excluyentes. El único control funcional aplicado es el límite máximo de 31 caracteres (`RN-SIT-129`).
  2. ✅ **[Dato Entregado]: Admisión de Concurrencia y No Unicidad de Código de Cruce:**  
     El sistema admite que exista el mismo código de cruce en múltiples celdas; no existe ninguna restricción de unicidad a nivel de proyecto, sitio o celda (`RN-SIT-129`, `RN-SIT-130`).
