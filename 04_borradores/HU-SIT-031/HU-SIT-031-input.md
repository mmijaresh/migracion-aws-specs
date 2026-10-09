---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-019
title: "Carga Masiva: Baja y Eliminación Masiva de Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-107
  - RN-SIT-154
  - RN-SIT-155
  - RN-SIT-156
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Baja y Eliminación Masiva de Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-019`
- **Título de la Historia:** Carga Masiva: Baja y Eliminación Masiva de Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Eliminar celdas")
- **Rol de Usuario (Como):** Usuario de Operaciones / Administrador con permiso crítico de "Eliminación de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV con una lista de identificadores de celdas para validar su existencia en una etapa preliminar sin afectación en base de datos, y posteriormente confirmar su eliminación o baja masiva en el sistema.
- **Valor / Beneficio (Para):** Agilizar procesos de desmantelamiento, apagado de tecnologías legadas (como 2G/3G) o depuración masiva de celdas obsoletas de manera controlada, auditada y tolerante a fallos individuales.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), adaptado para una operación destructiva controlada (eliminación).

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Eliminar celdas"**.
- Descarga la **"Plantilla Base"**, la cual contiene únicamente la columna identificadora: `Celda`.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo dinámico presenta un único selector: Código de Celda.
- Al presionar "Validar", el sistema comprueba la existencia de cada celda en la base de datos sin alterar ni borrar registros.
- Despliega la tabla con estados `OK` (celda existente lista para ser eliminada) y `ERROR` (celda inexistente o código en blanco).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario pulsa "Confirmar e importar" (acción destructiva controlada).
- El backend ejecuta la eliminación exclusivamente de las celdas en estado `OK` (RN-SIT-155).
- Presenta la tabla final con estado `ELIMINADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador único de la celda a eliminar. Si viene vacío o no existe en la base de datos, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-154`** | Control de Permisos Específicos (Eliminación de Celdas) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-155`** | Comportamiento Transaccional y Parcial (Eliminación) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-156`** | Política de Eliminación (Lógica vs. Física) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory). (Celda no encontrada).
  - **`MSG-SIT-ERR-110`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ELIMINADO` / `ERROR`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory) o mensaje análogo de éxito.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del motor:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Selector mostrando la opción "Eliminar celdas".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo del identificador de celda.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si la eliminación es lógica (soft-delete preservando histórico) o borrado físico de la base de datos.
  2. ⚠️ **[POR DEFINIR]:** Precisar si debe solicitarse un modal de confirmación crítica adicional con advertencia de impacto antes de ejecutar la eliminación en el Paso 3.
  3. ⚠️ **[POR DEFINIR]:** Confirmar si el sistema debe bloquear la eliminación de una celda si tiene servicios de tráfico activos o tickets de falla abiertos en sistemas integrados.
