---
id: HU-SIT-022
title: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas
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
  - RN-SIT-125
  - RN-SIT-126
  - RN-SIT-127
  - RN-SIT-128
  - RN-SIT-223
  - RN-SIT-234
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

- **Código / ID de Historia:** `HU-SIT-022`  
  *(✅ Correlativo asignado para la edición segmentada de estado de servicio y fecha operacional).*
- **Título de la Historia:** Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas: Estado Servicio y Fecha Creación")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones / Control de Gestión de Red con permiso de "Editar celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo CSV para actualizar de forma masiva el ciclo de vida operacional (estado de servicio "En servicio" / "Fuera de servicio") y la fecha de creación/puesta en marcha de celdas existentes, validando que el estado pertenezca al catálogo bivalente oficial y admitiendo fechas pasadas, presentes o futuras sin recálculos de ingeniería.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Gestionar puestas en marcha comerciales y bajas lógicas de celdas en lote de forma ágil y segura sin intervenir en atributos técnicos de radiofrecuencia ni equipamiento físico.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

El flujo hereda el wizard de 3 pasos del framework base (`HU-SIT-014`), enfocado en la actualización administrativa del ciclo de vida de la celda.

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
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si viene vacío o no existe en inventario, la fila es rechazada de inmediato (`RN-SIT-107`). | ✅ [Dato Entregado] |
| **Estado Servicio** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Catálogo bivalente oficial: `"En servicio"` o `"Fuera de servicio"` (`RN-SIT-125`, `RN-SIT-234`). Al cambiar a `"Fuera de servicio"`, se ejecuta la baja del elemento y desaparece de la grilla principal. Se prohíbe el vaciado explícito mediante `"null"` (`RN-SIT-127`). Si viene en blanco, preserva valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |
| **Fecha Creación / Puesta Serv.** | Fecha (Texto estructurado) | Opcional (si se informa, se actualiza) | Fecha de inicio o integración en formato `DD/MM/AAAA` válido (`RN-SIT-126`, `RN-SIT-234`). Se permite cualquier fecha (pasada, presente o futura). Si viene en blanco o no informada, preserva el valor original (`RN-SIT-103`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Catálogo Bivalente y Efecto de Baja por "Fuera de Servicio" (As-Is):**  
>    Los únicos dos estados de las celdas en el sistema son **`"En servicio"`** y **`"Fuera de servicio"`**. Toda celda nace como `"En servicio"`. Al modificarse a `"Fuera de servicio"` (desde la carga masiva o desde el botón de acción "Editar celda"), el registro se elimina lógicamente del inventario y **desaparece de la grilla principal** de Cell Inventory (`RN-SIT-125`, `RN-SIT-234`). No existen estados intermedios ni servicios adicionales dependientes que requieran alertas.
> 2. **Permisividad de Fechas Pasadas, Presentes y Futuras (As-Is):**  
>    El sistema admite registrar cualquier fecha cronológicamente válida en formato `DD/MM/AAAA`, ya sea anterior, igual o posterior a la fecha actual, sin bloqueos ni flujos de activación programada (`RN-SIT-126`, `RN-SIT-234`).
> 3. **Independencia Operacional y Prohibición de Vaciado:**  
>    La actualización del estado de servicio y fecha no afecta balances de potencia ni parámetros de antena, por lo que **no se recalcula** PIRE, haz ni ganancia (`RN-SIT-128`). Toda celda requiere un estado de servicio; se rechaza el envío explícito de `"null"` en este atributo (`RN-SIT-127`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-125`** | Catálogo Bivalente y Efecto de Baja ("Fuera de Servicio") | Estados válidos: "En servicio" / "Fuera de servicio"; este último elimina de grilla. | ✅ [Dato Entregado] |
| **`RN-SIT-126`** | Validación Estructural y Permisividad de Fechas | Estructura DD/MM/AAAA; admite fechas pasadas, presentes y futuras. | ✅ [Dato Entregado] |
| **`RN-SIT-127`** | Prohibición de vaciado en Estado de Servicio | El envío explícito de "null" o blanco en estado ocasiona rechazo en validación. | ✅ [Dato Entregado] |
| **`RN-SIT-128`** | Independencia Operacional (Estado y Fecha) | La actualización administrativa no altera parámetros técnicos ni recalcula PIRE. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | Campos en blanco en CSV no borran ni sobreescriben valores preexistentes en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-104`** | Política de No Vaciado de Atributos por "null" | Valores en blanco o "null" omiten el campo y preservan el valor anterior. | ✅ [Dato Entregado] |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | Omite transacciones redundantes si ningún atributo difiere del estado actual en BD. | ✅ [Dato Entregado] |
| **`RN-SIT-223`** | Asignación Automática de Estado Inicial ("En servicio") | Toda nueva celda registrada o creada nace en estado "En servicio". | ✅ [Dato Entregado] |
| **`RN-SIT-234`** | Ciclo de Vida Bivalente y Fechas Operacionales (As-Is) | Estados binarios ("En servicio"/"Fuera de servicio") y fechas sin restricción futura. | ✅ Validado por funcional. |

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

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Estado Servicio y Fecha Creación")
- **Jira / Ticket Origen:** N/A
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Admisión de fechas de puesta en servicio futuras:**  
     Actualmente el sistema permite ingresar cualquier fecha en formato `DD/MM/AAAA`, sea anterior, igual o posterior a la fecha actual, sin restricciones de negocio ni bloqueos temporales. *(Reglas `RN-SIT-126` y `RN-SIT-234`)*.
  2. ✅ **[Dato Entregado]: Catálogo de estados de celda y comportamiento al pasar a "Fuera de Servicio":**  
     Los únicos dos estados de las celdas en el sistema son `"En servicio"` y `"Fuera de servicio"`. El registro nace automáticamente como `"En servicio"`, y cuando se cambia a `"Fuera de servicio"` (desde el importador masivo o desde el botón "Editar celda"), el sistema elimina lógicamente el registro y desaparece de la grilla principal de Cell Inventory. *(Reglas `RN-SIT-125` y `RN-SIT-234`)*.
