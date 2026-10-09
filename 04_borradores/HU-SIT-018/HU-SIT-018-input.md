---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-006
title: "Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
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
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Banda de Frecuencia y Número de Portadora

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-006`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Banda de Frecuencia y Número de Portadora
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Banda Frecuencia y Número Portadora")
- **Rol de Usuario (Como):** Usuario de Operaciones con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV focalizado para actualizar masivamente la banda de frecuencia y/o la portadora de celdas existentes, validando su correspondencia con los catálogos oficiales y recalculando automáticamente los parámetros de radiofrecuencia derivados.
- **Valor / Beneficio (Para):** Permitir refarming o reasignaciones de espectro y portadoras sin alterar los demás atributos de instalación física ni de configuración lógica de las celdas, garantizando la consistencia técnica de la red.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), adaptado a la actualización exclusiva de Banda y Portadora.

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
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Banda Frecuencia** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir estrictamente en el catálogo maestro de Bandas (RN-SIT-111). Su modificación dispara el recálculo de ingeniería de radiofrecuencia (RN-SIT-113). | ✅ [Dato Entregado] |
| **Número Portadora** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir en el catálogo maestro de Portadoras (RN-SIT-111). Si la celda es tecnología UMTS, la portadora es obligatoria (RN-SIT-112). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-111`** | Validación Estricta de Catálogos (Banda y Portadora) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-112`** | Dependencia Condicional con Tecnología (UMTS) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-113`** | Recálculo Automático Derivado por Cambio de Banda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-114`** | Aislamiento de Atributos en Edición de Frecuencia | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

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

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si el sistema debe validar compatibilidad entre la nueva banda asignada y el modelo de antena preexistente (ej. rechazar el cambio si la nueva banda cae totalmente fuera del rango operativo de la antena instalada).
  2. ⚠️ **[POR DEFINIR]:** Precisar si debe validarse que la nueva banda corresponda a la tecnología registrada en la celda (ej. evitar asignar una banda exclusiva de LTE a una celda GSM).
