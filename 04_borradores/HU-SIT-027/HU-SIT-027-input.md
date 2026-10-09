---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-015
title: "Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-140
  - RN-SIT-141
  - RN-SIT-142
  - RN-SIT-143
  - RN-SIT-144
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Identificadores de Red y Potencia

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-015`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Lac Tac, eNodeB y potencia")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar de forma masiva los identificadores de enrutamiento móvil (LAC/TAC, eNodeB) y la potencia de transmisión de celdas existentes, validando los rangos numéricos y recalculando automáticamente la Potencia Efectiva Irradiada (PIRE).
- **Valor / Beneficio (Para):** Ajustar masivamente configuraciones de potencia de salida y áreas de localización tras cambios de core o rebalanceos de red, garantizando el recálculo preciso de la potencia efectiva sin modificar parámetros mecánicos ni frecuencias.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización de identificadores de red (LAC/TAC, eNodeB) y la potencia (con recálculo de PIRE asociado).

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Lac Tac, eNodeB y potencia"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda`, `Lac Tac`, `Enode B` y `Potencia`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 4 selectores de columnas: Código de Celda, Columna Lac Tac, Columna Enode B y Columna Potencia.
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que LAC/TAC, eNodeB y Potencia cumplan con sus tipos de datos y rangos numéricos permitidos.
  - Reglas de integridad de datos (ej. prohibición de vaciado de eNodeB en tecnología LTE).
- Despliega la tabla con estados `OK` y `ERROR` (detallando valores fuera de rango o celdas no encontradas).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- **Disparo de recálculo crítico:** Si se actualiza el campo `Potencia`, el backend recalcula automáticamente la Potencia Efectiva Irradiada (PIRE) usando la fórmula `PIRE = Potencia + Ganancia - Pérdida de Conector`.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **LAC / TAC** | Entero numérico | Opcional (si se informa, se actualiza) | Código de área de localización (GSM/UMTS) o rastreo (LTE). Rango permitido: `[-32768 a 32767]` (RN-SIT-140). | ✅ [Dato Entregado] |
| **eNodeB / Enode B** | Numérico entero | Opcional (si se informa, se actualiza) | Identificador de estación base LTE. Debe ser numérico entero (RN-SIT-142). Se rechaza vaciado (`"null"`) si la tecnología de la celda es LTE (RN-SIT-144). | ✅ [Dato Entregado] |
| **Potencia** | Decimal numérico | Opcional (si se informa, se actualiza) | Potencia de transmisión en dBm/Watts. Rango permitido: `[-999.99 a 999.99]` (RN-SIT-141). Dispara recálculo de PIRE (RN-SIT-143). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-140`** | Validación de Rango (LAC/TAC) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-141`** | Validación de Rango (Potencia) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-142`** | Validación de Tipo de Dato (eNodeB) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-143`** | Recálculo de PIRE por Actualización de Potencia | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-144`** | Prohibición de Vaciado en eNodeB para Tecnología LTE | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-101`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-102`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-103`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-104`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Lac Tac, eNodeB y potencia".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Precisar si para LAC/TAC y Potencia se deben admitir valores negativos o si deben acotarse estrictamente a magnitudes positivas según la norma de ingeniería de la operadora.
  2. ⚠️ **[POR DEFINIR]:** Definir la unidad de medida oficial esperada para la potencia en la carga masiva (dBm o Watts) y si se requiere conversión automática en backend.
