---
id: HU-SIT-031
title: Carga Masiva: Baja y Eliminación Masiva de Celdas
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-107
  - RN-SIT-154
  - RN-SIT-155
  - RN-SIT-156
status: Validado_Funcional
priority: High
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
- El usuario pulsa "Confirmar e importar" (sin requerir modales de confirmación crítica adicionales, dado que el acceso a la opción está restringido por permisos RBAC de alta criticidad en el rol del usuario).
- El backend ejecuta la eliminación lógica (*soft delete*) exclusivamente de las celdas en estado `OK` (`RN-SIT-155`, `RN-SIT-156`), preservando su histórico y trazabilidad.
- La eliminación procede sin bloqueos por tráfico activo o tickets de avería, ya que dichos atributos se gestionan a nivel del Código Único del sitio (`RN-SIT-156`).
- Presenta la tabla final con estado `ELIMINADO`, omite filas con error y emite el toast de confirmación.

---

## 3. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Dato / Control | Obligatoriedad | Comportamiento Funcional y Rangos de Validación | Estado / Detalle |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador único de la celda a dar de baja/eliminar. Si viene vacío o no existe en inventario, la fila es rechazada (`RN-SIT-107`). Si existe, se procesa su baja lógica (*soft delete*) preservando el historial (`RN-SIT-156`). | ✅ [Dato Entregado] |

> 📌 **Definiciones Críticas Consolidadas por el Analista Funcional:**
> 1. **Mecanismo de Baja Lógica (Soft Delete) con Preservación Histórica (As-Is):**  
>    La eliminación de celdas se realiza estrictamente mediante borrado lógico (*soft delete*). El registro desaparece de la vista operativa activa de Cell Inventory pero se preserva en base de datos para trazabilidad y auditoría histórica (`RN-SIT-156`).
> 2. **Sin Modales de Advertencia Adicionales en Paso 3 (As-Is):**  
>    El flujo no solicita ventanas modales de confirmación crítica ni advertencias destructivas adicionales antes de ejecutar el borrado. La opción "Eliminar celdas" del importador masivo está gobernada por un permiso RBAC restrictivo (`RN-SIT-154`), por lo que los usuarios facultados ya conocen y asumen el alcance de la operación.
> 3. **Independencia de Estado Operativo, Tráfico y Tickets (As-Is):**  
>    El sistema no bloquea la baja si la celda registra tráfico activo o incidencias en sistemas externos. Las métricas de tráfico, operatividad y estado de implementación pertenecen al **Código Único** (sitio), el cual utiliza a las celdas como insumos alimentadores independientes (`RN-SIT-156`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-154`** | Control de Permisos Específicos (Eliminación de Celdas) | Requiere permiso RBAC de eliminación; restringe el acceso al dropdown y procesamiento. | ✅ [Dato Entregado] |
| **`RN-SIT-107`** | Validación de Existencia de Celda | La clave de celda debe existir activamente en la base de datos de inventario. | ✅ [Dato Entregado] |
| **`RN-SIT-155`** | Comportamiento Transaccional y Parcial (Eliminación) | Opera fila por fila; elimina las celdas en estado OK y reporta el rechazo de inválidas. | ✅ [Dato Entregado] |
| **`RN-SIT-156`** | Política de Baja Lógica (Soft Delete) e Independencia de Tráfico | Borrado lógico (*soft delete*) preservando histórico. Sin modales adicionales ni bloqueos por tráfico/tickets (asociados a Código Único). | ✅ [Dato Entregado] |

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
- **Puntos Definidos por el Analista Funcional (✅ Resueltos e Incorporados):**
  1. ✅ **[Dato Entregado]: Tipo de Eliminación (Lógica vs. Física):**  
     La eliminación es de tipo lógico (*soft delete*), preservando el histórico y la trazabilidad de la celda en base de datos (`RN-SIT-156`).
  2. ✅ **[Dato Entregado]: Modal de Confirmación Crítica Adicional:**  
     No existe ventana modal de advertencia ni confirmación adicional en el Paso 3. Cada opción del importador masivo está restringida por un permiso específico del perfil/rol, por lo que el usuario autorizado ya conoce el impacto del proceso (`RN-SIT-154`, `RN-SIT-156`).
  3. ✅ **[Dato Entregado]: Bloqueo por Tráfico Activo o Tickets de Avería:**  
     No se bloquea la eliminación. El tráfico, operatividad y estado de implementación residen y se registran a nivel de Código Único (sitio); las celdas constituyen insumos alimentadores y no bloquean el proceso de depuración (`RN-SIT-156`).
