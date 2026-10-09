---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-007
title: "Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-107
  - RN-SIT-115
  - RN-SIT-116
  - RN-SIT-117
  - RN-SIT-118
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-007`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV especializado para actualizar de forma masiva los parámetros de identificación lógica de celda (EUTRAN, Cell ID / CI/SAC) y los parámetros físicos de apuntamiento e instalación de la antena (tilts, altura y azimut), asegurando que los valores cumplan los rangos de ingeniería permitidos.
- **Valor / Beneficio (Para):** Permitir ajustes masivos derivados de auditorías de campo, optimización de cobertura (RF tuning) o cambios físicos en torre sin alterar catálogos de equipamiento, frecuencias ni sectores.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización masiva de inclinación y orientación.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth"**.
- Descarga la **"Plantilla Base"**, la cual contiene únicamente las 7 columnas del bloque.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 7 selectores correspondientes a las columnas esperadas.
- Al presionar "Validar", el backend verifica la existencia de cada celda y valida estrictamente que cada valor informado cumpla con su tipo de dato numérico y rango permitido.
- Presenta la tabla de resultados con estados `OK` y `ERROR` (con detalle de valores fuera de rango o tipos inválidos).
- Permite exportar la validación a Excel.

### Paso 3: Confirmar e Importar
- El usuario pulsa "Confirmar e importar".
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- Esta operación no altera potencia, banda ni modelo de antena, por lo que no altera los cálculos derivados de PIRE, haz ni ganancia.
- Despliega la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en BD, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **EUTRAN** | Numérico entero | Opcional (si se informa, se actualiza) | Identificador de red. Si la celda es tecnología LTE, no puede quedar vacío (RN-SIT-117). | ✅ [Dato Entregado] |
| **Cell ID / CI-SAC** | Numérico entero | Opcional (si se informa, se actualiza) | Identificador local de celda. Requerido en tecnologías GSM y UMTS (RN-SIT-117). | ✅ [Dato Entregado] |
| **Tilt Mecánico** | Decimal | Opcional (si se informa, se actualiza) | Inclinación física de la antena. (RN-SIT-115) | ✅ [Dato Entregado] |
| **Tilt Eléctrico** | Decimal | Opcional (si se informa, se actualiza) | Inclinación por desfase de fase. (RN-SIT-115) | ✅ [Dato Entregado] |
| **Altura Antena** | Decimal | Opcional (si se informa, se actualiza) | Altura de centro de radiación en metros. (RN-SIT-115) | ✅ [Dato Entregado] |
| **Azimuth** | Entero positivo | Opcional (si se informa, se actualiza) | Grados de orientación horizontal geográfica. (RN-SIT-115) | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-115`** | Reglas de Rango Estricto para Parámetros Físicos | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-116`** | Validación de Tipos Numéricos en Parámetros Físicos | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-117`** | Consistencia de Vaciado Condicionado en Edición Física | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-118`** | Independencia de Cálculos RF en Edición Física | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-084`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-085`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-086`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Configuración inicial del Paso 1.
- `carga_masiva_cell_inventory_2.png`: Selector mostrando la opción "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las 7 columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si para el Azimuth se debe aplicar una validación de negocio más acotada de ángulo geográfico estándar (ej. 0° a 360°) o mantener la tolerancia técnica máxima de base de datos (0 a 4294967295).
  2. ⚠️ **[POR DEFINIR]:** Precisar si el Tilt Mecánico y Eléctrico debe contar con límites operativos sugeridos de radiofrecuencia (ej. típicamente entre -15° y +15°) además del límite técnico del sistema.
