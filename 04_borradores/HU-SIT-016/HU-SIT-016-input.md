---
id: HU-SIT-016
title: Carga Masiva Edición y Actualización Integral de Celdas Existentes
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-104
  - RN-SIT-105
  - RN-SIT-106
  - RN-SIT-107
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-09  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-016`  
  *(✅ Correlativo asignado para la edición masiva de celdas).*
- **Título de la Historia:** Carga Masiva: Edición y Actualización Integral de Celdas Existentes  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Editar celdas")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario de Operaciones con permiso específico de "Editar Celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo estructurado con identificadores de celdas existentes y sus atributos modificados, validar la consistencia de los datos informados sin sobreescribir valores no alterados, y persistir los cambios masivos recalculando los parámetros derivados de radiofrecuencia.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Permitir el mantenimiento masivo y corrección de parámetros operativos y de ingeniería en celdas ya desplegadas, asegurando que solo se modifiquen los campos intencionales y preservando los datos existentes en los campos no informados.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia corresponde a la Opción 2 del Importador Masivo ("Editar celdas") y hereda el comportamiento general del framework documentado en el Motor de Importación (`HU-SIT-014`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa al Motor de Importación Masiva.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario exporta el detalle de los errores, o consulta las celdas actualizadas en el inventario.
- **Premisa de Estado Operativo (✅ Entregado):**  
  El usuario debe contar obligatoriamente con el permiso "Editar Celdas" para poder visualizar y ejecutar esta opción en el Wizard.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

El flujo en el Asistente sigue el modelo de 3 pasos del Framework:

### Paso 1: Importar Archivo
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Importación** | Dropdown | **Sí** | El usuario selecciona la opción "Editar celdas". | ✅ Dato entregado. |
| **Plantilla Base** | Botón de Descarga | No | Descarga plantilla CSV con la columna identificadora de celda y atributos editables. | ✅ Dato entregado. |
| **Uploader de Archivo** | Drag & Drop | **Sí** | Permite adjuntar el archivo CSV (máx. 10 MB). | ✅ Dato entregado. |

### Paso 2: Verificar y Validar (Mapeo)
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Selectores de Mapeo** | Dropdowns Dinámicos | **Sí** | Se presentan los selectores dinámicos correspondientes a la edición. | ✅ Dato entregado. |
| **Botón Validar** | Botón Primario | **Sí** | Verifica preexistencia de celdas y valida sintaxis/catálogos solo sobre campos con datos. | ✅ Dato entregado. |
| **Tabla de Resultados** | Grilla de Datos | **Sí** | Despliega filas con Badge `OK` o `ERROR` (indicando si la celda no existe o qué campo falló). | ✅ Dato entregado. |
| **Botón Exportar** | Botón Secundario | No | Permite exportar los resultados preliminares a Excel. | ✅ Dato entregado. |

### Paso 3: Confirmar e Importar
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Confirmar e importar** | Botón Primario | **Sí** | Persiste exclusivamente filas en estado `OK` sin sobreescribir no informados, y recalcula RF si corresponde. | ✅ Dato entregado. |
| **Feedback Visual** | Badges y Toast | **Sí** | Muestra registros en estado `ACTUALIZADO`, omite con `ERROR` y presenta Toast de éxito. | ✅ Dato entregado. |

### Matriz de Lógica de Actualización en Edición

| Columna | Tipo de Dato | Obligatoriedad | Regla de Negocio / Rango / Catálogo | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código de Celda** | Alfanumérico | **MANDATORIO (Sí)** | **Clave principal de búsqueda**. Debe existir en BD. Si vacío o no existe, fila rechazada. | ✅ Validado |
| **Código Único** | Alfanumérico | Opcional | Si se envía, valida existencia en catálogo de sitios y coincidencia con la celda. | ✅ Validado |
| **Sector Físico** | Entero | Opcional | Si se informa, valida que sea numérico entero. | ✅ Validado |
| **Sector Lógico** | Entero | Opcional | Si se informa, valida numérico y consistencia para LTE. | ✅ Validado |
| **Banda Frecuencia** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo maestro. Dispara recálculo de RF. | ✅ Validado |
| **Número Portadora** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo de portadoras. Coherencia en UMTS. | ✅ Validado |
| **EUTRAN** | Numérico | Opcional | Si se informa, valida tipo numérico. | ✅ Validado |
| **CI / SAC** | Numérico | Opcional | Si se informa, valida numérico. | ✅ Validado |
| **Tilt Mecánico** | Decimal | Opcional | Si se informa, rango [-999.99 a 999.99]. | ✅ Validado |
| **Tilt Eléctrico** | Decimal | Opcional | Si se informa, rango [-999.99 a 999.99]. | ✅ Validado |
| **Altura Antena** | Decimal | Opcional | Si se informa, rango [-999.99 a 999.99]. | ✅ Validado |
| **Azimuth** | Entero | Opcional | Si se informa, rango [0 a 4294967295]. | ✅ Validado |
| **Modelo Jumper** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo maestro de Jumpers. | ✅ Validado |
| **Longitud Jumper** | Entero | Opcional | Si se informa, rango [0 a 65535]. | ✅ Validado |
| **Pérdida Conector** | Decimal | Opcional | Si se altera, rango [-999.99 a 999.99]. Dispara recálculo de PIRE. | ✅ Validado |
| **Estado Servicio** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo de estados de servicio. | ✅ Validado |
| **Fecha Creación / Puesta Serv.** | Fecha (Texto) | Opcional | Si se envía, formato válido DD/MM/AAAA. | ✅ Validado |
| **Código Cruce** | Texto | Opcional | Si se envía, longitud máxima hasta 31 caracteres. | ✅ Validado |
| **Modelo Antena** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo. Dispara recálculo de haz y ganancia. | ✅ Validado |
| **Nombre Nodo** | Texto | Opcional | Si se envía, longitud máxima hasta 127 caracteres. | ✅ Validado |
| **Tecnología** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo y validar compatibilidad de atributos. | ✅ Validado |
| **Controlador** | Selector / Catálogo | Opcional | Si se envía, debe existir en catálogo maestro de controladores. | ✅ Validado |
| **LAC / TAC** | Entero | Opcional | Si se informa, rango [-32768 a 32767]. | ✅ Validado |
| **EnodeB** | Numérico | Opcional | Si se informa, valida tipo numérico. | ✅ Validado |
| **Potencia** | Decimal | Opcional | Si se altera, rango [-999.99 a 999.99]. Dispara recálculo de PIRE. | ✅ Validado |
| **Modelo Equipo** | Selector / Catálogo | Opcional | Si se envía, debe existir en catálogo maestro de equipos. | ✅ Validado |
| **ARFCN** | Texto | Opcional | Si se envía, longitud máxima hasta 200 caracteres. | ✅ Validado |
| **Subtipo EBC** | Selector / Catálogo | Opcional | Si se altera, debe existir en catálogo de subtipos. | ✅ Validado |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-103`** | Regla de No Alteración por Campo Vacío | (Ver regla en catálogo oficial) | ✅ Validado. |
| **`RN-SIT-104`** | Regla de Vaciado Explícito | (Ver regla en catálogo oficial) | ✅ Validado. |
| **`RN-SIT-105`** | Omisión Segura de Filas Sin Cambios | (Ver regla en catálogo oficial) | ✅ Validado. |
| **`RN-SIT-106`** | Disparadores de Recálculo Automático RF | (Ver regla en catálogo oficial) | ✅ Validado. |
| **`RN-SIT-107`** | Casuísticas de Rechazo Exclusivas Edición | (Ver regla en catálogo oficial) | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Interfaz en Wizard:**
  - Badge de estado: `OK`, `ERROR`, `ACTUALIZADO`.
  - Detalle concatenado en celda con ERROR.
  - `MSG-SIT-ERR-078` (Ver catálogo de mensajes en Sites Inventory).
  - `MSG-SIT-SUC-011` (Ver catálogo de mensajes en Sites Inventory).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual: Capturas del Sistema As-Is
- `carga_masiva_cell_inventory_1.png`: Configuración inicial del Paso 1.
- `carga_masiva_cell_inventory_2.png`: Selección "Editar celdas".
- `carga_masiva_cell_inventory_4.png`: Pantalla de verificación y mapeo de edición.
- `carga_masiva_cell_inventory_5.png`: Ejecución final con estados "ACTUALIZADO".

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Definir si se bloquea la edición del Código Único para evitar traslados involuntarios de estación o si se permite la reasignación de sitio.
  2. ⚠️ **[POR DEFINIR]:** Confirmar campos específicos con prohibición de vaciado explícito mediante "null" (ej. Sector Físico o Tecnología).
  3. ⚠️ **[POR DEFINIR]:** Precisar si el reporte final debe incluir columna comparativa de auditoría ("Valor Anterior" vs "Valor Nuevo").
