---
id: HU-SIT-020
title: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas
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
  - RN-SIT-119
  - RN-SIT-120
  - RN-SIT-121
  - RN-SIT-232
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

- **Código / ID de Historia:** `HU-SIT-020`  
  *(✅ Correlativo asignado para la edición segmentada de modelo y longitud de jumper).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Modelo Jumper y Longitud Jumper")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones / Infraestructura Pasiva con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar masivamente las especificaciones del cableado jumper (modelo homologado y longitud en metros) asociado a las celdas existentes, validando la existencia en catálogo y tolerancias técnicas.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Garantizar la actualización precisa del inventario de cableado coaxial/RF tras sustituciones, adecuaciones de torre o mantenimiento preventivo, evitando la modificación inadvertida de otros atributos de celda.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), enfocado en la actualización masiva de cableado físico.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Modelo Jumper y Longitud Jumper"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda`, `Modelo Jumper` y `Longitud Jumper`.
- Desde el modal "Catálogos", puede descargar específicamente el catálogo oficial de **Modelo Jumper**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico presenta 3 selectores de columnas (Código de Celda, Columna Modelo Jumper, Columna Longitud Jumper), indicando visualmente que el Modelo Jumper es un campo de catálogo.
- Al presionar "Validar", el sistema valida:
  - Existencia de la celda en la base de datos.
  - Correspondencia del modelo de jumper con el catálogo maestro.
  - Que la longitud informada cumpla con el rango técnico permitido.
- Despliega la tabla con estados `OK` y `ERROR` (detallando el motivo de rechazo por campo).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Modelo Jumper** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe coincidir exactamente con un modelo activo en el catálogo maestro (`RN-SIT-119`). Si viene en blanco o no informado, preserva el valor original en BD (`RN-SIT-103`). No se admite vaciado con `"null"` (`RN-SIT-104`). | ✅ [Dato Entregado] |
| **Longitud Jumper** | Numérico decimal / entero | Opcional (si se informa, se actualiza) | Expresado en metros. Valida números positivos hasta un límite máximo de `9999.99` metros (`RN-SIT-120`, `RN-SIT-232`). Si se informan decimales, el sistema aplica redondeo estándar al entero más cercano ($\ge 0.5$ redondea arriba ej. 3.5 a 4; $< 0.5$ redondea abajo ej. 3.2 a 3). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Unidad Estándar en Metros y Política de Redondeo (As-Is):**  
>    La longitud del jumper se gestiona en **metros**. El sistema admite valores decimales en el archivo de entrada y efectúa una conversión automática mediante redondeo numérico estándar hacia el entero más cercano: redondea hacia arriba si el decimal es mayor o igual a `0.5` (ejemplo: `3.5 m` $\rightarrow$ `4 m`) y redondea hacia abajo si es menor a `0.5` (ejemplo: `3.2 m` $\rightarrow$ `3 m`) (`RN-SIT-120`, `RN-SIT-232`).
> 2. **Límite Técnico Máximo y Ausencia de Advertencias Operacionales (As-Is):**  
>    El sistema valida que la longitud no supere el límite máximo de **`9999.99`** metros. No se emiten sugerencias, bloqueos ni advertencias operativas si supera 30 metros u otras distancias estándar de parcheo (`RN-SIT-120`, `RN-SIT-232`).
> 3. **Aislamiento Técnico de Cableado Jumper:**  
>    La actualización de modelo y longitud de jumper no altera la potencia, antenas, bandas, orientaciones ni cálculos derivados de ingeniería RF (PIRE, amplitud de haz, ganancia nominal) (`RN-SIT-121`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-119`** | Validación Estricta de Catálogo de Jumpers | El modelo ingresado debe existir de forma activa en el catálogo maestro. | ✅ [Dato Entregado] |
| **`RN-SIT-120`** | Validación de Unidad, Rango Máximo y Redondeo | Unidad en metros, límite técnico 9999.99 m y redondeo al entero más cercano. | ✅ [Dato Entregado] |
| **`RN-SIT-121`** | Independencia de Parámetros de Radiofrecuencia (Jumpers) | La actualización de jumpers no altera potencias ni dispara recálculos de PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Política de No Vaciado de Atributos por "null" | Valores en blanco o "null" omiten el campo y preservan el valor anterior. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-232`** | Unidad en Metros, Límite Máximo y Política de Redondeo (As-Is) | Longitud en metros, máximo 9999.99 y redondeo ($\ge 0.5$ arriba, $< 0.5$ abajo). | ✅ Validado por funcional. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-087`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-084`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-086`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Modelo Jumper y Longitud Jumper".
- `carga_masiva_cell_inventory_3.png`: Modal de catálogos donde se ubica el catálogo descargable de Modelo Jumper.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Modelo Jumper y Longitud Jumper")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Unidad de medida estándar y redondeo de longitud de jumper:**  
     La unidad de medida es en **metros**. El sistema admite decimales en la plantilla y aplica un redondeo numérico estándar hacia el entero más cercano: redondea hacia arriba cuando la parte decimal es mayor o igual a `0.5` (ejemplo: si se registra `3.5 m` se redondea a `4 m`), y hacia abajo si es menor a `0.5` (ejemplo: si se registra `3.2 m` se redondea a `3 m`). *(Reglas `RN-SIT-120` y `RN-SIT-232`)*.
  2. ✅ **[Dato Entregado]: Límite operacional máximo de longitud:**  
     El sistema valida hasta un máximo técnico de **`9999.99`** metros. No existen advertencias ni sugerencias operacionales restrictivas si supera 30 metros, admitiéndose cualquier longitud hasta `9999.99`. *(Reglas `RN-SIT-120` y `RN-SIT-232`)*.
