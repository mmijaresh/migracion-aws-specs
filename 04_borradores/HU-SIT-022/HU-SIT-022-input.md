---
domain: sites_inventory
epic: Operaciones Masivas y Actualización en Lote de Celdas
module: Cell Inventory
submodule: Importador Masivo
story_id: HU-SIT-INV-010
title: "Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas"
type: functional_brief
status: Draft
author: [Analista Funcional]
date_created: 2026-10-09
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-125
  - RN-SIT-126
  - RN-SIT-127
  - RN-SIT-128
shared_dependencies:
  - HU-SIT-INV-002
---

# Levantamiento Funcional: Carga Masiva - Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas

## 1. Identificación del Requerimiento

- **Dominio / Bounded Context:** `sites_inventory`
- **Epic:** Operaciones Masivas y Actualización en Lote de Celdas
- **Código / ID de Historia:** `HU-SIT-INV-010`
- **Título de la Historia:** Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas
- **Prerrequisito Arquitectural:** Motor de Importación y Actualización Masiva (`HU-SIT-INV-002`)
- **Sistema Origen:** Sites Inventory / Plan de Obras (Web Legacy)
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Estado de Servicio y Fecha de Creación")
- **Rol de Usuario (Como):** Usuario de Operaciones / Control de Gestión de Red con permiso de "Edición de Celdas".
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar de forma masiva el ciclo de vida operacional (estado de servicio activo/inactivo/en proyecto) y la fecha de puesta en servicio/creación de celdas existentes, validando que el estado pertenezca al catálogo oficial y la fecha sea cronológicamente coherente.
- **Valor / Beneficio (Para):** Gestionar puestas en marcha comerciales, suspensiones temporales y regularizaciones de inventario en lote sin intervenir en atributos técnicos de radiofrecuencia ni equipamiento físico.

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-INV-002`), enfocado en la actualización administrativa del ciclo de vida de la celda.

### Paso 1: Importar Archivo
- El usuario adjunta el archivo CSV delimitado por comas.
- Selecciona la opción: **"Editar celdas: Estado de Servicio y Fecha de Creación"**.
- Descarga la **"Plantilla Base"**, la cual viene simplificada únicamente con las columnas: `Celda`, `Estado Servicio` y `Fecha Creacion`.
- Desde el modal "Catálogos", puede descargar específicamente el catálogo oficial de **Estado Servicio**.
- Presiona "Continuar".

### Paso 2: Verificar y Validar
- La grilla de mapeo presenta 3 selectores de columnas: Código de Celda, Columna Estado Servicio (con ícono de catálogo maestro) y Columna Fecha Creación.
- Al presionar "Validar", el sistema comprueba:
  - Existencia de la celda en la base de datos.
  - Que el estado exista y esté vigente en el catálogo de estados.
  - Que la fecha tenga una estructura cronológica interpretable (`DD/MM/AAAA`).
- Despliega la tabla con estados `OK` y `ERROR` (detallando estados no reconocidos, fechas mal formateadas o rechazos de validación).
- Permite exportar los resultados a Excel.

### Paso 3: Confirmar e Importar
- El usuario confirma la importación.
- El backend persiste los nuevos valores exclusivamente en las celdas válidas (`OK`).
- Esta operación no altera parámetros de RF, por lo que **no recalcula PIRE, haz ni ganancia**.
- Presenta la tabla final con estado `ACTUALIZADO`, omite filas erróneas y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada (RN-SIT-107). | ✅ [Dato Entregado] |
| **Estado Servicio** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Debe coincidir estrictamente con un estado vigente en el catálogo maestro (RN-SIT-125). No admite vaciado `null` (RN-SIT-127). | ✅ [Dato Entregado] |
| **Fecha Creación / Puesta Serv.** | Fecha (Texto estructurado) | Opcional (si se informa, se actualiza) | Fecha de inicio o integración. Formato requerido: DD/MM/AAAA válido (RN-SIT-126). | ✅ [Dato Entregado] |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-125`** | Validación Estricta de Catálogo de Estados (Estado Servicio) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-126`** | Validación de Integridad de Fecha (Fecha de Creación) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-127`** | Prohibición de vaciado en Estado de Servicio | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-128`** | Independencia Operacional (Estado y Fecha) | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Regla de Vaciado Explícito | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ [Dato Entregado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Paso 2 (Validación Previa):**
  - **Badge de estado:** `OK` o `ERROR`.
  - **`MSG-SIT-ERR-090`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-091`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-092`** (Ver catálogo de mensajes en Sites Inventory).
  - **`MSG-SIT-ERR-078`** (Ver catálogo de mensajes en Sites Inventory).

- **Paso 3 (Confirmación Final):**
  - **Badge de estado:** `ACTUALIZADO`.
  - **`MSG-SIT-SUC-011`** (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

Se utilizará la infraestructura visual estándar del framework de carga masiva:

- `carga_masiva_cell_inventory_1.png`: Paso 1 del asistente.
- `carga_masiva_cell_inventory_2.png`: Dropdown mostrando la opción "Editar celdas: Estado Servicio y Fecha Creación".
- `carga_masiva_cell_inventory_3.png`: Modal con acceso al catálogo descargable de Estado Servicio.
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de las columnas del bloque.
- `carga_masiva_cell_inventory_5.png`: Pantalla de persistencia final con resumen de ejecución.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si el sistema debe prohibir fechas de puesta en servicio futuras o si se permiten como fecha programada de activación comercial.
  2. ⚠️ **[POR DEFINIR]:** Precisar si el paso de una celda a un estado específico (ej. "Desmontada" o "Inoperativa") debe deshabilitar o alertar automáticamente servicios de valor agregado dependientes.
