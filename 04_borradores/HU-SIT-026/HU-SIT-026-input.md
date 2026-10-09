---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-014
title: "Carga Masiva: Edición Segmentada de Tecnología y Controlador de Red en Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-137
  - RN-SIT-138
  - RN-SIT-139
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada de Tecnología y Controlador de Red en Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-014`
- **Título de la Historia:** Carga Masiva: Edición Segmentada de Tecnología y Controlador de Red en Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Tecnología y Controlador")
- **Rol de Usuario (Como):** Usuario de Operaciones / Ingeniería de Acceso Móvil con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar masivamente la tecnología móvil (generación de red) y/o el equipo controlador asociado a celdas existentes, validando su concordancia con los catálogos maestros.
- **Valor / Beneficio (Para):** Permitir migraciones tecnológicas y reasignaciones masivas de controladores (BSC, RNC) en la topología de red sin alterar la estructura física ni los parámetros de radiación de las celdas.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización administrativa de la tecnología y controlador de red de la celda.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Tecnología y Controlador"**.
- Descarga la **"Plantilla Base"**, simplificada únicamente con las columnas: `Celda`, `Tecnología` y `Controlador`.
- Desde el modal **"Catálogos"**, puede descargar específicamente los catálogos de **Tecnología** y **Controlador**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo despliega 3 selectores de columnas: Código de Celda, Columna Tecnología y Columna Controlador (ambos con ícono de catálogo maestro).
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que la tecnología informada exista activamente en su catálogo maestro.
  - Que el controlador informado exista en el catálogo maestro (si se provee).
  - Que no se esté intentando vaciar la tecnología de la celda.
- Despliega la tabla con estados `OK` y `ERROR` (detallando catálogos no encontrados o celdas inválidas).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- No impacta directamente en balances de potencia, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Tecnología** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir estrictamente en el catálogo de tecnologías (ej. GSM, UMTS, LTE) (RN-SIT-137). No se permite envío de `"null"` (RN-SIT-138). | ✅ [Dato Entregado] |
| **Controlador** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe existir en el catálogo de controladores (ej. BSC, RNC) (RN-SIT-137). Opcional si la tecnología no utiliza controlador centralizado, se permite enviar `"null"` (RN-SIT-139). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-137`** | Validación Estricta de Catálogos (Tecnología y Controlador) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-138`** | Prohibición de Vaciado en Tecnología | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-139`** | Vaciado Condicional en Controlador | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-098`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-099`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-100`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Tecnología y Controlador".
- `carga_masiva_cell_inventory_3.png`: Acceso a la descarga de catálogos específicos de Tecnología y Controlador.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si cambiar la tecnología de una celda (ej. de GSM a LTE) debe validar que la celda ya cuente con los atributos mandatorios de la nueva tecnología (como Sector Lógico o EUTRAN) para evitar inconsistencias funcionales.
  2. ⚠️ **[POR DEFINIR]:** Precisar si debe validarse la coherencia de tipo de controlador con la tecnología asignada (ej. evitar asociar un BSC a una celda LTE o un RNC a GSM).
