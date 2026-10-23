---
id: HU-SIT-017
title: Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas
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
  - RN-SIT-108
  - RN-SIT-109
  - RN-SIT-110
  - RN-SIT-227
  - RN-SIT-228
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

- **Código / ID de Historia:** `HU-SIT-017`  
  *(✅ Correlativo asignado para la edición segmentada de sectores).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Sector Físico y Sector Lógico de Celdas  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Sector Físico y Sector Lógico")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV específico para actualizar de forma masiva y exclusiva los sectores físicos y lógicos de las celdas existentes, garantizando que el resto de atributos permanezcan inalterados.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Agilizar reconfiguraciones de sectores en la red móvil mediante una plantilla ligera y focalizada, reduciendo el riesgo de sobreescritura accidental sobre otros parámetros de radiofrecuencia o equipamiento.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), adaptado a la actualización exclusiva de los atributos de sector.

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
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Sector Físico** | Entero numérico | Opcional (si se informa, se actualiza) | Rango válido [1 a 255]. Si viene vacío o con valor `0`, se mantiene el valor actual de la celda en BD (`RN-SIT-103`, `RN-SIT-227`). Si es mayor a 255, se ajusta automáticamente a 255 (`RN-SIT-227`). Permite asignar el mismo sector a varias celdas del mismo sitio (`RN-SIT-228`). | ✅ [Dato Entregado] |
| **Sector Lógico** | Entero numérico | Opcional (si se informa, se actualiza) | Rango válido [1 a 255]. Si viene vacío o con valor `0`, se mantiene el valor actual de la celda en BD (`RN-SIT-103`, `RN-SIT-227`). Si es mayor a 255, se ajusta automáticamente a 255 (`RN-SIT-227`). Permite asignar el mismo sector a varias celdas del mismo sitio (`RN-SIT-228`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Rango Numérico, Tratamiento de Cero y Clamping Máximo:**  
>    El rango operativo permitido para `Sector Físico` y `Sector Lógico` es de **`1` a `255`**. Si el usuario ingresa **`0`**, el sistema **no cambia el valor original**, comportándose de forma análoga a un campo vacío o nulo (preservación del valor preexistente). Si se coloca un número mayor a `255` (ejemplo: `2133`), el sistema aplica un tope o ajuste automático (*clamping*), persistiendo de forma automática el valor máximo de **`255`** (`RN-SIT-227`).
> 2. **Política de Duplicidad de Sectores por Sitio (As-Is):**  
>    No existe validación restrictiva de unicidad de sector intra-sitio. El sistema permite asignar de forma permisiva el mismo sector físico o lógico a múltiples celdas pertenecientes al mismo sitio o nodo de infraestructura (`RN-SIT-228`).
> 3. **Aislamiento Estricto de Parámetros:**  
>    Esta operación afecta exclusiva y estrictamente a los campos `Sector Físico` y `Sector Lógico`. Todos los demás atributos de la celda permanecen inalterados y no se detonan recálculos automáticos de ingeniería de RF (haz, ganancia, PIRE) (`RN-SIT-108`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-108`** | Aislamiento de Atributos | La edición solo afecta Sector Físico y Sector Lógico; el resto de parámetros permanece intacto. | ✅ [Dato Entregado] |
| **`RN-SIT-109`** | Validación de Tipo Numérico | Exige valores numéricos enteros. Rechaza caracteres alfabéticos, símbolos o decimales. | ✅ [Dato Entregado] |
| **`RN-SIT-110`** | Restricción de Vaciado Condicionado | Control de consistencia condicional de sector lógico para tecnologías móviles. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-227`** | Rango de Sectores, Tratamiento de Cero y Clamping a 255 | Rango válido [1..255]. Ingresar '0' preserva el valor anterior. Valores > 255 se fijan automáticamente en 255. | ✅ Validado por funcional. |
| **`RN-SIT-228`** | Política Permisiva de Sectores Homólogos por Sitio | Permite asignar el mismo sector físico o lógico a múltiples celdas del mismo sitio sin bloqueos de duplicidad. | ✅ Validado por funcional. |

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

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Sector Físico y Sector Lógico")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Rango numérico, tratamiento de valor cero y ajuste máximo de sectores:**  
     Se permite ingresar números del **`1` al `255`**. Si se coloca **`0`**, el sistema no cambia el valor original de la celda en base de datos (opera como campo vacío u omitido, preservando el dato preexistente). Si se coloca un número mayor a `255` (ejemplo: `2133`), el sistema aplica un ajuste automático (*clamping*), asignando de forma automática el valor máximo de **`255`**. *(Regla `RN-SIT-227`)*.
  2. ✅ **[Dato Entregado]: Validación transaccional de duplicidad de sector dentro del mismo sitio:**  
     No existe ninguna validación restrictiva ni bloqueo. El sistema permite asignar a una celda del mismo sitio el mismo sector físico o lógico que otra celda ya posee, operando bajo el comportamiento permisivo As-Is. *(Regla `RN-SIT-228`)*.
