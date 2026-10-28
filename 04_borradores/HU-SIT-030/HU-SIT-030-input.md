---
id: HU-SIT-030
title: Carga Masiva: Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)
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
  - RN-SIT-151
  - RN-SIT-152
  - RN-SIT-153
status: Validado_Funcional
priority: High
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-018`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Subtipo (EBC)")
- **Rol de Usuario (Como):** Usuario de Operaciones / Clasificación de Infraestructura con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar de forma masiva la categorización tipológica (Subtipo EBC: Macro, Micro, Small Cell, Indoor, DAS, etc.) de celdas existentes, validando su correspondencia con el catálogo maestro.
- **Valor / Beneficio (Para):** Homogeneizar la clasificación arquitectónica del parque celular para fines de reportes regulatorios, segmentación de mantenimiento y análisis de despliegue sin impactar en parámetros técnicos de radiofrecuencia.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización de la categorización tipológica (Subtipo EBC) de la celda.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Subtipo (EBC)"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda` y `Subtipo (EBC)`.
- Desde el modal **"Catálogos"**, puede descargar específicamente el catálogo de **Subtipo (EBC)**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 2 selectores de columnas: Código de Celda y Columna Subtipo (EBC) (con ícono de catálogo maestro).
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos (`RN-SIT-107`).
  - Que el subtipo EBC informado exista activamente en el catálogo maestro (`RN-SIT-151`).
  - Que no se intente vaciar explícitamente (`"null"`) el subtipo de la celda (`RN-SIT-152`).
  - No valida coherencia contra la estructura física del sitio asignado.
  - La actualización opera a nivel de código de celda, admitiendo subtipos heterogéneos entre celdas del mismo nodo físico o Código Único.
- Despliega la tabla con estados `OK` y `ERROR` (detallando subtipos no encontrados o celdas inexistentes).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo subtipo EBC exclusivamente en las celdas válidas (`OK`).
- No impacta en balances de potencia ni diagramas de radiación, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Subtipo (EBC)** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Clasificación tipológica de la estación (ej. Macro, Micro, Pico, DAS). Debe existir estrictamente en el catálogo de Subtipos EBC (`RN-SIT-151`). Se prohíbe el vaciado explícito (`"null"`) (`RN-SIT-152`). No valida compatibilidad con la estructura física del sitio y se asigna puntualmente por código de celda sin exigir homogeneidad en el nodo. Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Ausencia de Restricción Frente a la Estructura Física del Sitio (As-Is):**  
>    El sistema no aplica validaciones cruzadas entre el `Subtipo (EBC)` y la tipología de estructura física del sitio asignado (ej. no restringe "Macro" únicamente a torres ni "DAS" a interiores). La validación se restringe estrictamente a la existencia del valor en el catálogo maestro (`RN-SIT-151`).
> 2. **Alcance a Nivel de Celda y Admisión de Subtipos Heterogéneos en el Nodo (As-Is):**  
>    Todas las operaciones del importador masivo se gestionan a nivel de código de celda y no de nodo físico. Por ende, distintas celdas asociadas a un mismo nodo o Código Único pueden mantener o ser actualizadas con diferentes Subtipos EBC sin bloqueos (`RN-SIT-151`, `RN-SIT-153`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-151`** | Validación Estricta de Catálogo de Subtipos EBC | Debe existir en catálogo maestro. No valida coherencia con estructura física ni exige homogeneidad en celdas del mismo nodo. | ✅ [Dato Entregado] |
| **`RN-SIT-152`** | Prohibición de Vaciado en Subtipo EBC | Toda celda requiere un subtipo asignado; se prohíbe el envío explícito de `"null"` o vaciado. | ✅ [Dato Entregado] |
| **`RN-SIT-153`** | Aislamiento Técnico (Subtipo EBC) | No altera potencias, azimut, tilt, modelos de antena, sectores ni cálculos de radiofrecuencia. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-108`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-109`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Subtipo (EBC)".
- `carga_masiva_cell_inventory_3.png`: Acceso al catálogo descargable de Subtipo (EBC).
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Coherencia entre Subtipo EBC y Estructura Física del Sitio:**  
     Actualmente no existe ninguna validación en el sistema que restrinja o relacione el Subtipo EBC con la tipología de estructura física del sitio asignado; únicamente se valida que exista en el catálogo maestro (`RN-SIT-151`).
  2. ✅ **[Dato Entregado]: Granularidad de Actualización y Heterogeneidad en el Nodo:**  
     La relación de todas las cargas masivas opera exclusivamente a nivel de código de celda y no de nodo físico. Por consiguiente, se pueden actualizar distintas celdas a diferentes subtipos EBC, independientemente de si pertenecen al mismo nodo o Código Único (`RN-SIT-151`, `RN-SIT-153`).
