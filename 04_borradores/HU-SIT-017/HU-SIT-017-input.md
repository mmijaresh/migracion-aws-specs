---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-005
title: "Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-095
  - RN-SIT-096
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-108
  - RN-SIT-109
  - RN-SIT-110
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Sector Físico y Sector Lógico de Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-005`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Sector Físico y Sector Lógico")
- **Rol de Usuario (Como):** Usuario de Operaciones con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV específico para actualizar de forma masiva y exclusiva los sectores físicos y lógicos de las celdas existentes, garantizando que el resto de atributos permanezcan inalterados.
- **Valor / Beneficio (Para):** Agilizar reconfiguraciones de sectores en la red móvil mediante una plantilla ligera y focalizada, reduciendo el riesgo de sobreescritura accidental sobre otros parámetros de radiofrecuencia o equipamiento.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), adaptado a la actualización exclusiva de los atributos de sector.

### Paso 1: Importar Archivo
- El usuario adjunta un archivo CSV delimitado por comas.
- Selecciona la opción de importación: **"Editar celdas: Sector Físico y Sector Lógico"**.
- Puede descargar la **"Plantilla Base"**, la cual se genera dinámicamente incluyendo únicamente las 3 columnas relevantes: `Celda`, `Sector Físico` y `Sector Lógico`.
- Presiona "Continuar" para ingestar la data.

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico despliega únicamente 3 selectores de columnas correspondientes a la plantilla.
- El usuario asocia las columnas del archivo subido con los 3 campos esperados.
- Al presionar "Validar", el motor orquestador ejecuta la validación:
  - Valida la existencia de la celda (clave primaria) en la Base de Datos.
  - Verifica que los valores ingresados en sector físico y lógico correspondan a números enteros válidos.
- Se presenta una tabla de pre-visualización donde cada fila asume un estado (`OK` o `ERROR`). En caso de error, la celda respectiva concatena el motivo exacto del rechazo (ej. valor no numérico, celda no encontrada, vaciado ilegal de LTE).
- Se dispone de un botón para exportar la matriz de validación a un archivo Excel (.xlsx).

### Paso 3: Confirmar e Importar
- Tras revisar las validaciones, el usuario presiona confirmar.
- El backend procesa **únicamente las filas válidas**.
- La persistencia ejecuta un `UPDATE` afectando **estrictamente** los campos `Sector Físico` y/o `Sector Lógico`.
- **Aislamiento Funcional:** No se disparan los recálculos de ingeniería de radiofrecuencia (PIRE, Haz, Ganancia) dado que estos no dependen de los sectores.
- La pantalla final muestra una tabla de resumen con las filas procesadas (estado `ACTUALIZADO`), omitiendo las que presentaron error.
- Se muestra un feedback visual tipo Toast de confirmación general.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato | Obligatoriedad | Comportamiento Funcional y Reglas | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato. | ✅ [Dato Entregado] |
| **Sector Físico** | Entero numérico | Opcional (si se informa, se actualiza) | Debe ser un número entero. Si viene vacío (celda en blanco en CSV), se mantiene el valor actual de la celda en BD (RN-SIT-103). | ✅ [Dato Entregado] |
| **Sector Lógico** | Entero numérico | Opcional (si se informa, se actualiza) | Debe ser un número entero. Admite vaciado explícito vía "null" para GSM/UMTS, pero rechaza el vaciado si la celda es de tecnología LTE (RN-SIT-110). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-108`** | Aislamiento de Atributos | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-109`** | Validación de Tipo Numérico | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-110`** | Instrucción de Vaciado Condicionado | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-079`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-080`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Configuración inicial del Paso 1.
- `carga_masiva_cell_inventory_2.png`: Selección específica en dropdown ("Editar celdas: Sector Físico y Sector Lógico").
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de edición mostrando 3 columnas.
- `carga_masiva_cell_inventory_5.png`: Ejecución final con estados "ACTUALIZADO".

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si existe un rango límite máximo (ej. límite duro de `1` a `99`) para los valores numéricos ingresados en Sector Físico y Sector Lógico.
  2. ⚠️ **[POR DEFINIR]:** Precisar si el motor debe efectuar una validación transaccional adicional para evitar duplicidad de Sector Físico dentro del mismo sitio/nodo (ej. bloquear asignación si otra celda de la misma banda ya ocupa dicho sector).
