---
id: HU-SIT-019
title: Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-095
  - RN-SIT-096
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-115
  - RN-SIT-116
  - RN-SIT-117
  - RN-SIT-118
  - RN-SIT-231
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado (Definiciones Consolidadas)  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-09  
> **Fecha de Actualización:** 2026-10-22  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o pendiente (0 pendientes tras aclaración).

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-019`  
  *(✅ Correlativo asignado para la edición segmentada de parámetros de radio y orientación física).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Parámetros de Radio, Inclinación y Orientación Física de Celdas  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV especializado para actualizar de forma masiva los parámetros de identificación lógica de celda (EUTRAN, Cell ID / CI/SAC) y los parámetros físicos de apuntamiento e instalación de la antena (tilts, altura y azimut), asegurando que los valores cumplan las tolerancias técnicas permitidas.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Permitir ajustes masivos derivados de auditorías de campo, optimización de cobertura (RF tuning) o cambios físicos en torre sin alterar catálogos de equipamiento, frecuencias ni sectores.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), enfocado en la actualización masiva de inclinación y orientación.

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
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **EUTRAN** | Numérico entero | Opcional (si se informa, se actualiza) | Identificador de red. Valida números enteros positivos hasta un máximo de `999999999` (`RN-SIT-115`, `RN-SIT-231`). Si la celda es tecnología LTE, no puede quedar vacío (`RN-SIT-117`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |
| **Cell ID / CI-SAC** | Numérico entero | Opcional (si se informa, se actualiza) | Identificador local de celda. Valida números enteros positivos hasta un máximo de `999999999` (`RN-SIT-115`, `RN-SIT-231`). Requerido en tecnologías GSM y UMTS (`RN-SIT-117`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |
| **Tilt Mecánico** | Numérico decimal | Opcional (si se informa, se actualiza) | Inclinación física de la antena. Valida exclusivamente que no supere `999.99` (`RN-SIT-115`, `RN-SIT-231`). No aplican restricciones operativas acotadas de RF (ej. [-15°, +15°]). | ✅ [Dato Entregado] |
| **Tilt Eléctrico** | Numérico decimal | Opcional (si se informa, se actualiza) | Inclinación por desfase de fase. Valida exclusivamente que no supere `999.99` (`RN-SIT-115`, `RN-SIT-231`). No aplican restricciones operativas acotadas de RF (ej. [-15°, +15°]). | ✅ [Dato Entregado] |
| **Altura Antena** | Numérico decimal | Opcional (si se informa, se actualiza) | Altura de centro de radiación en metros. Valida exclusivamente que no supere `999.99` (`RN-SIT-115`, `RN-SIT-231`). | ✅ [Dato Entregado] |
| **Azimuth** | Numérico entero | Opcional (si se informa, se actualiza) | Grados de orientación horizontal. Valida números enteros positivos hasta un máximo de `999999999` (`RN-SIT-115`, `RN-SIT-231`). No se restringe al ángulo geográfico estándar de 0° a 360°. | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Límites de Tolerancia en Parámetros Físicos de Antena (As-Is):**  
>    Para **Tilt Mecánico**, **Tilt Eléctrico** y **Altura Antena**, el sistema únicamente valida que sean números válidos y que no superen el valor de **`999.99`** (`RN-SIT-115`, `RN-SIT-231`). No existen límites operativos sugeridos de radiofrecuencia (como el rango típico [-15° a +15°] para tilts), admitiéndose cualquier valor decimal hasta `999.99`.
> 2. **Límites Máximos en Identificadores Lógicos y Azimuth (As-Is):**  
>    Para **EUTRAN**, **Cell ID / CI-SAC** y **Azimuth**, el sistema valida que correspondan a números enteros positivos hasta un valor máximo de **`999999999`** (`RN-SIT-115`, `RN-SIT-231`). Para el campo **Azimuth**, no se impone la restricción de ángulo geográfico convencional de `[0° a 360°]`, permitiéndose cualquier entero hasta `999999999`.
> 3. **Independencia Operativa de Cálculos RF:**  
>    La actualización de tilts, altura, azimut, EUTRAN y Cell ID no modifica la potencia, banda ni modelo de antena, por lo que **no dispara recálculos** de PIRE, ancho de haz ni ganancia (`RN-SIT-118`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-115`** | Reglas de Rango Estricto para Parámetros Físicos y Lógicos | Tilts y altura no superan 999.99; EUTRAN, Cell ID y Azimuth validan hasta 999999999. | ✅ [Dato Entregado] |
| **`RN-SIT-116`** | Validación de Tipos Numéricos en Parámetros Físicos | Enteros para EUTRAN, Cell ID y Azimuth; decimales con punto para Tilts y Altura. | ✅ [Dato Entregado] |
| **`RN-SIT-117`** | Consistencia de Vaciado Condicionado en Edición Física | Vaciado condicionado por tecnología; celdas en blanco preservan valor original. | ✅ [Dato Entregado] |
| **`RN-SIT-118`** | Independencia de Cálculos RF en Edición Física | La modificación física no altera balances de potencia, ganancia ni dispara recálculo de PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-231`** | Tolerancias Técnicas y Límites Máximos (As-Is) | Máximo 999.99 en tilts/altura y 999999999 en EUTRAN/Cell ID/Azimuth (sin límite 360°). | ✅ Validado por funcional. |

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

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Eutran, Cell ID, Tilt Mecánico, Tilt Eléctrico, Altura Antena y Azimuth")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Validación y rango de Azimuth:**  
     Para el campo Azimuth, el sistema no restringe la validación al ángulo geográfico estándar de 0° a 360°; valida números enteros hasta un límite máximo de **`999999999`**. *(Reglas `RN-SIT-115` y `RN-SIT-231`)*.
  2. ✅ **[Dato Entregado]: Límites operativos para Tilts y Altura Antena vs. Identificadores Lógicos:**  
     Para **Tilt Mecánico**, **Tilt Eléctrico** y **Altura Antena**, el sistema únicamente valida que no superen el valor de **`999.99`** (no aplican límites operativos sugeridos de radiofrecuencia como [-15° a +15°]). Para **EUTRAN**, **Cell ID** y **Azimuth**, el sistema valida enteros hasta un valor máximo de **`999999999`**. *(Reglas `RN-SIT-115` y `RN-SIT-231`)*.
