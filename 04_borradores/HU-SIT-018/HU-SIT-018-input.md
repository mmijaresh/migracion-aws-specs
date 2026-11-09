---
id: HU-SIT-018
title: Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora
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
  - RN-SIT-111
  - RN-SIT-112
  - RN-SIT-113
  - RN-SIT-114
  - RN-SIT-229
  - RN-SIT-230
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

- **Código / ID de Historia:** `HU-SIT-018`  
  *(✅ Correlativo asignado para la edición segmentada de frecuencia y portadora).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Banda Frecuencia y Número Portadora")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar masivamente la banda de frecuencia y/o la portadora de celdas existentes, validando su correspondencia con los catálogos oficiales y recalculando automáticamente los parámetros de radiofrecuencia derivados.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Permitir refarming o reasignaciones de espectro y portadoras sin alterar los demás atributos de instalación física ni de configuración lógica de las celdas, garantizando la consistencia técnica de la red.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), adaptado a la actualización exclusiva de Banda y Portadora.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción de importación: **"Editar celdas: Banda Frecuencia y Número Portadora"**.
- Puede descargar la **"Plantilla Base"**, la cual contiene únicamente las columnas: `Celda`, `Banda Frecuencia` y `Número Portadora`.
- Desde el botón "Descargar Catálogos", puede consultar de forma dirigida los catálogos oficiales de **Banda Frecuencia** y **Portadora**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico presenta 3 selectores de columnas (Celda, Banda, Portadora), incluyendo un indicador visual de dependencia a catálogo maestro para Banda y Portadora.
- Al presionar "Validar", el orquestador valida la existencia de la celda y que los valores informados existan activamente en las tablas maestras respectivas.
- Despliega la tabla con estados `OK` y `ERROR`, detallando si el valor de catálogo no existe, si la celda es inválida o si incumple obligatoriedad por tecnología UMTS.
- Se dispone de un botón para exportar la matriz de validación a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los cambios en las celdas válidas (`OK`).
- **Disparo de recálculo (Impacto Crítico):** Al modificarse la Banda de Frecuencia, el backend recalcula de forma síncrona la amplitud del haz, la ganancia de la antena y el PIRE.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Reglas | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Banda Frecuencia** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir estrictamente en el catálogo maestro de Bandas (`RN-SIT-111`). No se valida compatibilidad con el modelo de antena preexistente (`RN-SIT-229`) ni exclusividad tecnológica (admite LTE, GSM, UMTS, CAMBIUM, NR) (`RN-SIT-230`). Su modificación dispara el recálculo síncrono de ingeniería de RF (`RN-SIT-113`). | ✅ [Dato Entregado] |
| **Número Portadora** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir en el catálogo maestro de Portadoras (`RN-SIT-111`). Si la celda es tecnología UMTS, la portadora es obligatoria (`RN-SIT-112`). Si viene en blanco o no informada, preserva el valor original en BD (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Independencia Operativa Banda vs. Modelo de Antena (As-Is):**  
>    Actualmente no existe ninguna relación ni validación de compatibilidad entre la nueva banda asignada y el modelo de antena preexistente en la celda. El sistema no rechaza el cambio si la nueva banda cae fuera del rango operativo de la antena instalada (`RN-SIT-229`).
> 2. **Universalidad de Bandas sin Exclusividad Tecnológica (As-Is):**  
>    No existe banda exclusiva de tecnología en el sistema; mientras la banda exista en el catálogo maestro, se puede asociar válidamente a cualquier tecnología (`LTE`, `GSM`, `UMTS`, `CAMBIUM`, `NR`) (`RN-SIT-230`).
> 3. **Aislamiento Funcional y Recálculos Derivados de RF:**  
>    Esta operación actualiza exclusivamente Banda de Frecuencia y Número de Portadora (`RN-SIT-114`). La modificación de la banda detona el recálculo síncrono de los parámetros de ingeniería de RF: amplitud del haz horizontal/vertical, ganancia nominal y PIRE (`RN-SIT-113`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-111`** | Validación Estricta de Catálogos (Banda y Portadora) | Los valores informados deben existir activamente en sus respectivos catálogos maestros. | ✅ [Dato Entregado] |
| **`RN-SIT-112`** | Dependencia Condicional con Tecnología (UMTS) | Para celdas en tecnología UMTS, el campo Número Portadora es estructuralmente mandatorio. | ✅ [Dato Entregado] |
| **`RN-SIT-113`** | Recálculo Automático Derivado por Cambio de Banda | La alteración de banda detona recálculo síncrono de haz, ganancia nominal y PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-114`** | Aislamiento de Atributos en Edición de Frecuencia | Alcance de escritura exclusivo sobre banda y portadora; demás atributos permanecen intactos. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-229`** | Independencia Operativa Banda vs. Modelo Antena | No restringe compatibilidad entre nueva banda y antena preexistente (sin bloqueos). | ✅ Validado por funcional. |
| **`RN-SIT-230`** | Universalidad de Bandas sin Restricción Tecnológica | Toda banda del catálogo puede asociarse a cualquier tecnología (LTE, GSM, UMTS, CAMBIUM, NR). | ✅ Validado por funcional. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-081`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-082`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-083`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Configuración inicial del Paso 1.
- `carga_masiva_cell_inventory_2.png`: Selección específica en dropdown ("Editar celdas: Banda Frecuencia y Número Portadora").
- `carga_masiva_cell_inventory_3.png`: Acceso a la descarga de catálogos específicos de Banda Frecuencia y Portadora.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas involucradas.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Banda Frecuencia y Número Portadora")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Compatibilidad entre nueva banda asignada y modelo de antena:**  
     Actualmente no existe ninguna relación ni validación de compatibilidad entre estos dos valores. El sistema no bloquea ni rechaza la actualización si la nueva banda cae totalmente fuera del rango operativo de la antena instalada. *(Regla `RN-SIT-229`)*.
  2. ✅ **[Dato Entregado]: Exclusividad tecnológica de banda de frecuencia:**  
     No existe banda exclusiva de tecnología en el sistema; mientras la banda exista en el catálogo maestro, se puede asociar libremente a cualquier tecnología (`LTE`, `GSM`, `UMTS`, `CAMBIUM`, `NR`) sin restricciones por tecnología de celda. *(Regla `RN-SIT-230`)*.
