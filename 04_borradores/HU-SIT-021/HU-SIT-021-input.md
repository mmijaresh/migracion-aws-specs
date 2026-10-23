---
id: HU-SIT-021
title: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE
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
  - RN-SIT-122
  - RN-SIT-123
  - RN-SIT-124
  - RN-SIT-233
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

- **Código / ID de Historia:** `HU-SIT-021`  
  *(✅ Correlativo asignado para la edición segmentada de pérdida de conector).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Pérdida Conector")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV ultraligero para actualizar masivamente los valores de atenuación/pérdida por conector en las líneas de transmisión de celdas existentes, validando que el valor numérico esté en rango (> 0 y hasta 999.99 dB) y desencadenando el recálculo automático de la Potencia Efectiva Irradiada (PIRE).  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Ajustar de forma expedita las pérdidas reales medidas en campo tras calibraciones o sustitución de conectores y jumpers, asegurando que la potencia irradiada calculada del sitio se mantenga fiel a la realidad técnica.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), enfocado en la actualización masiva de pérdidas y recálculos RF asociados.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Pérdida Conector"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda` y `Pérdida Conector`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo presenta únicamente 2 selectores de columnas: Código de Celda y Columna Pérdida Conector.
- Al presionar "Validar", el sistema verifica:
  - Existencia de la celda en la base de datos (`RN-SIT-107`).
  - Que el valor de atenuación sea mayor a 0 y no supere el límite máximo de `999.99` dB (`RN-SIT-122`, `RN-SIT-233`).
  - Si el valor informado es `0`, vacío o `"null"`, no se altera el dato original (`RN-SIT-103`, `RN-SIT-104`).
- Despliega la tabla con estados `OK` y `ERROR` (si excede 999.99 muestra el mensaje *"Valor fuera de rango permitido: 999.99"*).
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
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Pérdida Conector** | Decimal numérico | Opcional (si se informa, se actualiza) | Atenuación en decibeles (dB). Debe ser mayor a `0` (`> 0`) y hasta un máximo de `999.99` (`RN-SIT-122`, `RN-SIT-233`). Si se envía `0`, vacío o `"null"`, no cambia el valor original (`RN-SIT-103`, `RN-SIT-104`). Valores mayores a 999.99 arrojan error de fuera de rango. Su actualización detona el recálculo síncrono del PIRE (`RN-SIT-123`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Condición Estricta de Actualización y Límite Técnico Máximo (As-Is):**  
>    Para actualizar el valor de atenuación de la celda, el valor informado debe ser estrictamente **mayor a 0** (`> 0`) y encontrarse dentro del límite máximo de **`999.99`** dB (`RN-SIT-122`, `RN-SIT-233`). Si el valor excede este límite, la fila se rechaza en la grilla arrojando el mensaje: *"Valor fuera de rango permitido: 999.99"*.
> 2. **Tratamiento de Valor Cero, Vacío o "null" (As-Is):**  
>    Si en el archivo se coloca el valor `0`, se envía el campo vacío o se incluye el literal `"null"`, el sistema asume que no se debe realizar ninguna modificación, preservando intacto el valor original preexistente en la celda (`RN-SIT-103`, `RN-SIT-104`, `RN-SIT-233`).
> 3. **Impacto Síncrono en Balances de RF y Aislamiento:**  
>    La modificación de la pérdida de conector altera directamente la ecuación de balance de enlace, recalculando en el backend la Potencia Efectiva Irradiada (`PIRE = Potencia + Ganancia de antena - Pérdida de conector`) y revalidando la consistencia de parámetros derivados (`RN-SIT-123`). Los demás atributos de la celda permanecen intactos (`RN-SIT-124`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-122`** | Validación de Rango y Preservación en Pérdida de Conector | Debe ser mayor a 0 y hasta 999.99 dB; cero, vacío o "null" preservan valor actual. | ✅ [Dato Entregado] |
| **`RN-SIT-123`** | Impacto Obligatorio en Cálculos de Radiofrecuencia | La modificación de pérdida de conector recalcula de forma síncrona el PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-124`** | Aislamiento Total en Pérdida de Conector | Alcance de escritura exclusivo sobre pérdida y PIRE; demás atributos intactos. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Política de No Vaciado de Atributos por "null" | Valores en blanco o "null" omiten el campo y preservan el valor anterior. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-233`** | Criterios de Actualización (>0), Límite Máximo y Preservación (As-Is) | Actualiza solo si >0 y <=999.99; cero/"null" no modifican; >999.99 arroja fuera de rango. | ✅ Validado por funcional. |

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

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Pérdida Conector")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Rango válido de pérdida de conector y mensaje por fuera de rango:**  
     Para actualizar el valor de atenuación, el dato informado debe ser estrictamente **mayor a 0** (`> 0`) y hasta un máximo de **`999.99`** dB. Si el valor supera este límite máximo, el sistema rechaza la fila en la grilla de verificación emitiendo el mensaje: *"Valor fuera de rango permitido: 999.99"*. En caso de registrarse el valor `0`, el sistema no cambia el dato anterior. *(Reglas `RN-SIT-122` y `RN-SIT-233`)*.
  2. ✅ **[Dato Entregado]: Tratamiento de "null", campo vacío o valor en 0:**  
     Si en la plantilla se informa `"null"`, se deja el campo vacío o se coloca `0`, el sistema asume que no se debe realizar ninguna modificación, preservando intacto el valor original preexistente en la celda. *(Reglas `RN-SIT-103`, `RN-SIT-104`, `RN-SIT-122` y `RN-SIT-233`)*.
