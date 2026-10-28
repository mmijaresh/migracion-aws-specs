---
id: HU-SIT-029
title: Carga Masiva: Edición Segmentada de Canalización Radio (ARFCN) en Celdas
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
  - RN-SIT-148
  - RN-SIT-149
  - RN-SIT-150
status: Validado_Funcional
priority: High
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Canalización Radio (ARFCN) en Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-017`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Canalización Radio (ARFCN) en Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: ARFCN")
- **Rol de Usuario (Como):** Usuario de Operaciones / Planificación de Frecuencias con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV ultraligero para actualizar de forma masiva los canales absolutos de radiofrecuencia (ARFCN / EARFCN / UARFCN) asignados a celdas existentes, validando que la cadena no supere la longitud técnica establecida.
- **Valor / Beneficio (Para):** Agilizar planes de reasignación de canales de frecuencia y mitigación de interferencias de radio sin alterar el hardware, la antena ni los sectores de las celdas.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización del canal absoluto de radiofrecuencia (ARFCN) asignado a la celda.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: ARFCN"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda` y `ARFCN`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 2 selectores de columnas: Código de Celda y Columna ARFCN.
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos (`RN-SIT-107`).
  - Que el campo ARFCN no exceda los 200 caracteres máximos permitidos (`RN-SIT-148`). Admite cualquier valor (numérico entero, decimal, negativo, alfabético, alfanumérico o combinaciones).
  - No valida concordancia matemática ni correlación técnica entre el ARFCN y la banda de frecuencia de la celda.
  - Admite el valor explícito `"null"` para vaciar el canal asignado (`RN-SIT-149`).
- Despliega la tabla con estados `OK` y `ERROR` (detallando celdas inexistentes o longitud de caracteres excedida).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste el nuevo valor de ARFCN exclusivamente en las celdas válidas (`OK`).
- No impacta en balances de potencia ni ganancias, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **ARFCN** | Texto libre (alfanumérico / numérico / símbolos) | Opcional (si se informa, se actualiza) | Número o lista de canales de radiofrecuencia (ARFCN, UARFCN, EARFCN). Admite cualquier valor numérico (positivo/negativo/decimal), alfabético o alfanumérico hasta `200 caracteres` (`RN-SIT-148`). No valida concordancia con la banda de frecuencia. Permite `"null"` explícito para vaciar (`RN-SIT-149`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Permisividad de Tipos y Longitud Ampliada en ARFCN (As-Is):**  
>    El campo `ARFCN` no está restringido a un número entero rígido; el sistema admite cualquier valor (numérico entero, decimal, negativo, alfabético o alfanumérico) con una extensión de hasta 200 caracteres (`RN-SIT-148`), permitiendo cadenas compuestas o referencias operativas sin validación de formato restrictiva.
> 2. **Desacoplamiento Total Frente a la Banda de Frecuencia (As-Is):**  
>    El sistema no valida concordancia matemática ni relación física entre el canal ARFCN ingresado y la banda de frecuencia activa de la celda. Ambos parámetros operan de manera totalmente independiente (`RN-SIT-148`, `RN-SIT-150`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-148`** | Control de Longitud Máxima y Permisividad de Formato (ARFCN) | Admite texto libre (números, decimales, negativos, letras) hasta 200 caracteres. No valida relación con banda. | ✅ [Dato Entregado] |
| **`RN-SIT-149`** | Preservación y Vaciado Condicional (ARFCN) | Blanco en CSV preserva valor en BD; `"null"` explícito limpia el canal en base de datos. | ✅ [Dato Entregado] |
| **`RN-SIT-150`** | Aislamiento de Atributos (ARFCN) | La actualización no modifica bandas, antenas, potencias, azimuth, tilts ni cálculos de PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-107`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: ARFCN".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Formato y Tipología de Datos en ARFCN:**  
     Actualmente el sistema admite cualquier valor en el campo ARFCN (numérico, decimal, negativo, alfabético o alfanumérico) con una extensión máxima de hasta 200 caracteres (`RN-SIT-148`).
  2. ✅ **[Dato Entregado]: Concordancia entre ARFCN y Banda de Frecuencia:**  
     Actualmente no existe ninguna validación matemática ni regla de negocio que relacione el canal ARFCN con la banda de frecuencia activa de la celda; se actualizan de forma independiente (`RN-SIT-148`, `RN-SIT-150`).
