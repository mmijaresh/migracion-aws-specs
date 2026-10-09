---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-009
title: "Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-122
  - RN-SIT-123
  - RN-SIT-124
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Pérdida de Conector y Recálculo de PIRE

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-009`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Pérdida Conector")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV ultraligero para actualizar masivamente los valores de atenuación/pérdida por conector en las líneas de transmisión de celdas existentes, validando que el valor numérico esté en rango y desencadenando el recálculo automático de la Potencia Efectiva Irradiada (PIRE).
- **Valor / Beneficio (Para):** Ajustar de forma expedita las pérdidas reales medidas en campo tras calibraciones o sustitución de conectores y jumpers, asegurando que la potencia irradiada calculada del sitio se mantenga fiel a la realidad técnica.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización masiva de pérdidas y recálculos RF asociados.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Pérdida Conector"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda` y `Pérdida Conector`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo presenta únicamente 2 selectores de columnas: Código de Celda y Columna Pérdida Conector.
- Al presionar "Validar", el sistema verifica:
  - Existencia de la celda en la base de datos.
  - Que el valor de atenuación sea un número decimal dentro del rango permitido `[-999.99 a 999.99]`.
- Despliega la tabla con estados `OK` y `ERROR` (detallando si la celda no existe o si el valor excede los límites funcionales).
- Permite exportar los resultados preliminares a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo valor de pérdida exclusivamente en las celdas válidas (`OK`).
- **Disparo de recálculo crítico:** Al actualizarse la pérdida de conector, el backend recalcula automáticamente la Potencia Efectiva Irradiada (`PIRE = Potencia + Ganancia de antena - Pérdida de conector`), así como la consistencia de parámetros de haz y ganancia de antena.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Pérdida Conector** | Decimal numérico | Opcional (si se informa, se actualiza) | Atenuación en decibeles (dB). Rango permitido: `[-999.99 a 999.99]` (RN-SIT-122). Su modificación recalcula el PIRE. | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-122`** | Validación de Rango Numérico Estricto (Pérdida Conector) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-123`** | Impacto Obligatorio en Cálculos de Radiofrecuencia (Backend) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-124`** | Aislamiento Total en Pérdida de Conector | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Regla de Vaciado Explícito | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-088`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-089`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Pérdida Conector".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas mínimas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Precisar si la pérdida de conector debe ser estrictamente un valor positivo (atenuación $\ge 0$) para evitar ganancias artificiales si se ingresa un número negativo, o si se mantiene la tolerancia matemática negativa.
  2. ⚠️ **[POR DEFINIR]:** Definir si en caso de enviar `"null"`, el sistema debe asumir por defecto `0.0 dB` de pérdida o dejar el campo vacío.
