---
id: HU-SIT-027
title: Carga Masiva: Edición Segmentada de Identificadores de Red (LAC/TAC, eNodeB) y Potencia con Recálculo de PIRE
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
  - RN-SIT-140
  - RN-SIT-141
  - RN-SIT-142
  - RN-SIT-143
  - RN-SIT-144
status: Validado_Funcional
priority: High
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
  - Existencia de la celda en la base de datos (`RN-SIT-107`).
  - LAC/TAC: Valor numérico (positivo o negativo) dentro del rango permitido `[-9999.99 a 9999.99]` (`RN-SIT-140`).
  - eNodeB: Formato libre (alfanumérico / numérico) (`RN-SIT-142`). Se prohíbe vaciado explícito (`"null"`) si la celda es tecnología LTE (`RN-SIT-144`).
  - Potencia: Valor numérico (positivo o negativo) en **dBm** dentro del rango `[-999.99 a 999.99]` (`RN-SIT-141`). No requiere conversiones de unidad.
- Despliega la tabla con estados `OK` y `ERROR` (detallando valores fuera de rango o celdas no encontradas).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- **Disparo de recálculo crítico:** Si se actualiza el campo `Potencia` (en dBm), el backend recalcula automáticamente la Potencia Efectiva Irradiada (`PIRE` en dBm) usando la fórmula: `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector` (`RN-SIT-143`).
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **LAC / TAC** | Numérico decimal / entero | Opcional (si se informa, se actualiza) | Código de área de localización (GSM/UMTS) o rastreo (LTE). Admite valores negativos y positivos dentro del rango: `[-9999.99 a 9999.99]` (`RN-SIT-140`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |
| **eNodeB / Enode B** | Texto libre (alfanumérico / numérico) | Opcional (si se informa, se actualiza) | Identificador de estación base LTE. Formato libre (`RN-SIT-142`). Se rechaza vaciado (`"null"`) si la tecnología de la celda es LTE (`RN-SIT-144`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |
| **Potencia** | Decimal numérico | Opcional (si se informa, se actualiza) | Potencia de transmisión expresada en **dBm**. Admite valores negativos y positivos dentro del rango: `[-999.99 a 999.99]` (`RN-SIT-141`). Dispara recálculo automático de PIRE en dBm: `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector` (`RN-SIT-143`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Permisividad de Valores Negativos y Rangos Numéricos (As-Is):**  
>    El sistema admite magnitudes tanto positivas como negativas para `LAC/TAC` y `Potencia`. El límite máximo para `LAC/TAC` es `9999.99` (rango funcional: `[-9999.99 a 9999.99]`), mientras que para `Potencia` el rango es `[-999.99 a 999.99]`.
> 2. **Formato Libre para eNodeB (As-Is):**  
>    El identificador `eNodeB` es de formato libre (admite valores numéricos o alfanuméricos), sujeto únicamente a la restricción de que no se permite el vaciado (`"null"`) si la tecnología de la celda es LTE (`RN-SIT-142`, `RN-SIT-144`).
> 3. **Unidad Oficial de Potencia y Fórmula PIRE (As-Is):**  
>    La potencia se interpreta y procesa directamente en **dBm** (sin conversiones automáticas de unidad). Al actualizarse, detona el recálculo síncrono del PIRE según: `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector` (`RN-SIT-141`, `RN-SIT-143`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-140`** | Validación de Rango (LAC/TAC) | Admite valores positivos y negativos en rango `[-9999.99 a 9999.99]`. | ✅ [Dato Entregado] |
| **`RN-SIT-141`** | Validación de Rango y Unidad de Medida (Potencia) | Potencia en **dBm**, admite positivos y negativos en rango `[-999.99 a 999.99] dBm`. | ✅ [Dato Entregado] |
| **`RN-SIT-142`** | Formato Libre de Identificador (eNodeB) | Identificador de estación base con formato libre (numérico o alfanumérico). | ✅ [Dato Entregado] |
| **`RN-SIT-143`** | Recálculo de PIRE por Actualización de Potencia | Recálculo síncrono de `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector` (en dBm). | ✅ [Dato Entregado] |
| **`RN-SIT-144`** | Prohibición de Vaciado en eNodeB para Tecnología LTE | Prohíbe el envío de `"null"` en eNodeB si la celda es tecnología LTE. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |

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
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Rango de Magnitudes y Valores Negativos en LAC/TAC, eNodeB y Potencia:**  
     Se permiten valores negativos tanto para LAC/TAC como para Potencia. El rango permitido para LAC/TAC es `[-9999.99 a 9999.99]`, el identificador `eNodeB` es de formato libre, y el rango de `Potencia` es `[-999.99 a 999.99]` (`RN-SIT-140`, `RN-SIT-141`, `RN-SIT-142`).
  2. ✅ **[Dato Entregado]: Unidad de Medida Oficial para Potencia:**  
     La potencia se encuentra expresada y se ingresa en **dBm**, sin conversiones automáticas en backend. Su impacto en el balance de radiofrecuencia se realiza directamente mediante la fórmula: `PIRE = Potencia + Ganancia de Antena - Pérdida de Conector` (`RN-SIT-141`, `RN-SIT-143`).
