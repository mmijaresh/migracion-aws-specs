---
id: HU-SIT-032
title: Carga Masiva: Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-145
  - RN-SIT-157
  - RN-SIT-158
  - RN-SIT-159
  - RN-SIT-160
status: Validado_Funcional
priority: High
---

# Levantamiento Funcional: Carga Masiva - Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-020`
- **Título de la Historia:** Carga Masiva: Registro de Rangos de Frecuencia y Parámetros Técnicos por Modelo de Antena
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Crear frecuencias")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso de "Creación de Frecuencias".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV estructurado para dar de alta masivamente rangos de frecuencia operativa (inferior y superior), aperturas de haz (horizontal y vertical) y rangos de ganancia (mínima y máxima) asociados a modelos de antena existentes.
- **Valor / Beneficio (Para):** Poblar y mantener la base de conocimiento técnico y maestros de radiofrecuencia que utiliza el backend para calcular automáticamente la ganancia, apertura de haz y PIRE durante el alta y edición de celdas en toda la plataforma.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización y poblamiento del maestro técnico de radiofrecuencia.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Crear frecuencias"**.
- Descarga la **"Plantilla Base"**, la cual contiene las 7 columnas del maestro técnico.
- Desde el modal **"Catálogos"**, puede descargar el catálogo de **Modelo Antena**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico presenta 7 selectores: Modelo Antena (con ícono de catálogo), Frecuencia Inferior, Frecuencia Superior, Ancho Haz Vertical, Ancho Haz Horizontal, Ganancia Mínima y Ganancia Máxima.
- Al presionar "Validar", el sistema valida la existencia del modelo de antena en el maestro y comprueba que todas las frecuencias, anchos de haz y ganancias cumplan con sus rangos numéricos y consistencias lógicas.
- Despliega la tabla con estados `OK` y `ERROR` (detallando modelos inexistentes, campos vacíos o valores fuera de rango).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario pulsa "Confirmar e importar".
- El backend persiste los nuevos registros de rangos de frecuencia por antena para las filas válidas (`OK`). Tolera el registro de datos idénticos o solapamiento (*overlapping*) de rangos para un mismo modelo de antena sin bloqueos.
- Presenta la tabla final con estado `CREADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Modelo Antena** | Selector / Catálogo | **MANDATORIO (Sí)** | Debe existir obligatoriamente en el catálogo de Modelos de Antena. Si no existe, la fila es rechazada (`RN-SIT-145`). Admite registrar múltiples rangos idénticos o solapados para el mismo modelo (`RN-SIT-158`, `RN-SIT-160`). | ✅ [Dato Entregado] |
| **Frecuencia Inferior** | Decimal numérico | **MANDATORIO (Sí)** | Límite inferior del rango de frecuencia en MHz. Admite negativos en el rango: [-9999.99 a 9999.99]. Debe ser < Frecuencia Superior (`RN-SIT-158`). | ✅ [Dato Entregado] |
| **Frecuencia Superior** | Decimal numérico | **MANDATORIO (Sí)** | Límite superior del rango de frecuencia en MHz. Admite negativos en el rango: [-9999.99 a 9999.99]. | ✅ [Dato Entregado] |
| **Ancho Haz Vertical** | Decimal numérico | **MANDATORIO (Sí)** | Apertura vertical del lóbulo de radiación en grados. Admite negativos en el rango: [-9999.99 a 9999.99]. | ✅ [Dato Entregado] |
| **Ancho Haz Horizontal** | Decimal numérico | **MANDATORIO (Sí)** | Apertura horizontal del lóbulo de radiación en grados. Admite negativos en el rango: [-9999.99 a 9999.99]. | ✅ [Dato Entregado] |
| **Ganancia Mínima** | Decimal numérico | Opcional | Ganancia mínima en dBi para el rango. Admite negativos en el rango: [-9999.99 a 9999.99]. Debe ser <= Ganancia Máxima si se ingresa (`RN-SIT-159`). | ✅ [Dato Entregado] |
| **Ganancia Máxima** | Decimal numérico | **MANDATORIO (Sí)** | Ganancia máxima en dBi para el rango. Admite negativos en el rango: [-9999.99 a 9999.99]. | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Tolerancia a Solapamiento y Duplicidad de Rangos (As-Is):**  
>    El sistema admite registrar los mismos datos de frecuencias, ancho de haz y ganancia para un mismo modelo de antena. No emite alertas ni restringe el solapamiento (*overlapping*) entre registros técnicos (`RN-SIT-158`, `RN-SIT-160`).
> 2. **Soporte de Valores Negativos en Parámetros Numéricos (As-Is):**  
>    Todos los campos numéricos de la plantilla (Frecuencia Inferior, Frecuencia Superior, Ancho Haz Vertical, Ancho Haz Horizontal, Ganancia Mínima y Ganancia Máxima) permiten valores numéricos negativos dentro del rango válido de `[-9999.99 a 9999.99]`. No se restringe a valores estrictamente positivos (`RN-SIT-158`, `RN-SIT-159`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-157`** | Control de Permisos (Creación de Frecuencias) | Requiere permiso de "Creación de Frecuencias" para acceder a la opción y persistir registros. | ✅ [Dato Entregado] |
| **`RN-SIT-145`** | Validación Estricta de Catálogo de Modelos de Antena | El modelo debe existir activamente en el maestro de antenas. | ✅ [Dato Entregado] |
| **`RN-SIT-158`** | Consistencia Lógica de Frecuencias (Inf < Sup) y Rango Numérico | Valida que Frecuencia Inferior < Frecuencia Superior. Admite negativos [-9999.99 a 9999.99] y solapamiento/duplicidad por modelo. | ✅ [Dato Entregado] |
| **`RN-SIT-159`** | Consistencia Lógica de Ganancias (Min <= Max) | Valida que Ganancia Mínima <= Ganancia Máxima si se informa. Admite negativos [-9999.99 a 9999.99]. | ✅ [Dato Entregado] |
| **`RN-SIT-160`** | Impacto en Motor de Cálculos (Maestro Técnico) | Alimenta cálculos de PIRE y aperturas de haz; tolera registros repetidos o solapados por antena. | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-070`** (Ver catálogo de mensajes en Sites Inventory). (Modelo de antena no coincide).
  - **`MSG-SIT-ERR-111`** (Ver catálogo de mensajes en Sites Inventory). (Campo obligatorio).
  - **`MSG-SIT-ERR-112`** (Ver catálogo de mensajes en Sites Inventory). (Inconsistencia Inf/Sup).
  - **`MSG-SIT-ERR-113`** (Ver catálogo de mensajes en Sites Inventory). (Rango excedido).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `CREADO` / `ERROR`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Crear frecuencias".
- `carga_masiva_cell_inventory_3.png`: Acceso al catálogo descargable de Modelo Antena.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las 7 columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Tolerancia a Solapamiento y Duplicidad (Overlapping):**  
     El sistema actualmente admite registrar los mismos datos de frecuencias, ancho de haz y ganancia para un mismo modelo de antena sin emitir alertas ni bloqueos (`RN-SIT-158`, `RN-SIT-160`).
  2. ✅ **[Dato Entregado]: Soporte de Magnitudes Negativas:**  
     El sistema permite ingresar valores numéricos negativos en todos los campos técnicos dentro del rango `[-9999.99 a 9999.99]`. No se limita a valores positivos (`RN-SIT-158`, `RN-SIT-159`).
