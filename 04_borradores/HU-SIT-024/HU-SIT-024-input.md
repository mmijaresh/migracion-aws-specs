---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-012
title: "Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-131
  - RN-SIT-132
  - RN-SIT-133
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-012`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Modelo Antena")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar de forma masiva el modelo de antena instalado en celdas existentes, validando que el modelo pertenezca al catálogo homologado y recalculando automáticamente en backend los parámetros derivados de radiación (amplitud de haz, ganancia y PIRE).
- **Valor / Beneficio (Para):** Gestionar modernizaciones de infraestructura radiante (antena swap) de manera ágil y masiva, garantizando que los diagramas de radiación y la potencia efectiva de la red se actualicen conforme a las fichas técnicas del nuevo fabricante.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización y recálculo físico-técnico del elemento radiante.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Modelo Antena"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda` y `Modelo Antena`.
- Desde el modal "Catálogos", puede descargar específicamente el catálogo oficial de **Modelo Antena**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo presenta 2 selectores de columnas: Código de Celda y Columna Modelo Antena (con ícono de catálogo maestro).
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que el modelo de antena exista activamente en el catálogo maestro.
- Despliega la tabla con estados `OK` y `ERROR` (detallando modelos inexistentes o celdas no encontradas).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo modelo de antena exclusivamente en las celdas válidas (`OK`).
- **Disparo de recálculo crítico de ingeniería:** Al sustituirse el modelo, el backend reevalúa las curvas técnicas según la banda de la celda y recalcula automáticamente: amplitud del haz vertical/horizontal, ganancia de la antena y Potencia Efectiva Irradiada (PIRE).
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Modelo Antena** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe coincidir exactamente con un modelo vigente en el catálogo (RN-SIT-131). Prohibido vaciado nulo (RN-SIT-132). Su cambio dispara recálculos derivados (RN-SIT-133). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-131`** | Validación Estricta de Catálogo de Antenas | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-132`** | Prohibición de Vaciado en Modelo de Antena | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-133`** | Recálculos Automáticos Derivados en Backend (Modelo Antena) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-094`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-095`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Modelo Antena".
- `carga_masiva_cell_inventory_3.png`: Acceso al modal de catálogos y descarga de Modelo Antena.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si el sistema debe alertar si el nuevo modelo de antena posee un rango de frecuencias que no cubre la banda de frecuencia actual de la celda.
  2. ⚠️ **[POR DEFINIR]:** Precisar si en caso de antenas multibanda o con múltiples puertos, el modelo define de forma unívoca los parámetros o si requiere un identificador de puerto/sub-antena adicional en los cálculos de radiofrecuencia.
