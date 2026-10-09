---
id: HU-SIT-015
title: Carga Masiva Creación y Alta Masiva de Celdas de Telefonía Móvil
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-099
  - RN-SIT-100
  - RN-SIT-101
  - RN-SIT-102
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

- **Código / ID de Historia:** `HU-SIT-015`  
  *(✅ Correlativo asignado para la creación masiva).*
- **Título de la Historia:** Carga Masiva: Creación y Alta Masiva de Celdas de Telefonía Móvil  
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Cell Inventory > Importador Masivo (Opción: "Crear celdas")  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario del equipo de Operaciones con permiso de "Crear celdas".  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Cargar un archivo estructurado con el inventario de nuevas celdas, verificar su consistencia de catálogos y parámetros de radiofrecuencia en una etapa previa de validación, y confirmar la creación masiva de los registros válidos.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Agilizar el despliegue y puesta en marcha de estaciones base celulares sin necesidad de registrar celda por celda manualmente, garantizando que los cálculos de ingeniería (amplitud de haz, ganancia y PIRE) se deriven automáticamente en backend.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia corresponde a la Opción 1 del Importador Masivo ("Crear celdas") y hereda el comportamiento general del framework documentado en el Motor de Importación (`HU-SIT-014`).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa al Motor de Importación Masiva.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario exporta el detalle de los errores, o consulta las nuevas celdas creadas en el inventario.
- **Premisa de Estado Operativo (✅ Entregado):**  
  El usuario debe contar obligatoriamente con el permiso "Crear celdas" para poder visualizar y ejecutar esta opción en el Wizard.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

El flujo en el Asistente sigue el modelo de 3 pasos del Framework:

### Paso 1: Importar Archivo
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Importación** | Dropdown | **Sí** | El usuario selecciona la opción "Crear celdas". | ✅ Dato entregado. |
| **Plantilla Base** | Botón de Descarga | No | Descarga plantilla CSV delimitada por comas con las 26 columnas necesarias. | ✅ Dato entregado. |
| **Catálogos de Referencia** | Botón de Descarga | No | Permite descargar los 9 catálogos vinculados a los campos. | ✅ Dato entregado. |
| **Uploader de Archivo** | Drag & Drop | **Sí** | Permite adjuntar el archivo CSV (máx. 10 MB). | ✅ Dato entregado. |

### Paso 2: Verificar y Validar (Mapeo)
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Selectores de Mapeo** | 26 Dropdowns | **Sí** | Precargados con los nombres estándar de la cabecera. | ✅ Dato entregado. |
| **Botón Validar** | Botón Primario | **Sí** | Ejecuta validaciones sintácticas, de rangos, tecnología y catálogos en backend sin persistir. | ✅ Dato entregado. |
| **Tabla de Resultados** | Grilla de Datos | **Sí** | Despliega filas con Badge `OK` o `ERROR` (con detalle de cada campo observado concatenado). | ✅ Dato entregado. |
| **Botón Exportar** | Botón Secundario | No | Permite exportar la previsualización de resultados a Excel. | ✅ Dato entregado. |

### Paso 3: Confirmar e Importar
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Confirmación de Importación** | Acción | **Sí** | Persiste exclusivamente filas en estado `OK`, calcula variables derivadas y asigna origen "carga masiva". | ✅ Dato entregado. |
| **Feedback Visual** | Badges y Toast | **Sí** | Muestra registros en estado `CREADO`, omite los de error (mantienen `ERROR`) y presenta Toast de éxito. | ✅ Dato entregado. |

### Matriz de Payload de Alta (Columnas de la Plantilla)

| Columna | Tipo de Dato | Obligatorio | Regla de Negocio / Rango / Catálogo | Estado |
| :--- | :--- | :---: | :--- | :--- |
| **Código Único** | Alfanumérico | **Sí** | Existencia obligatoria en BD de sitios. Si no, fila inválida. | ✅ Validado |
| **Sector Físico** | Entero | **Sí** | Numérico entero positivo. | ✅ Validado |
| **Sector Lógico** | Entero | Condicional | Obligatorio para LTE. | ✅ Validado |
| **Banda Frecuencia** | Selector / Catálogo | **Sí** | Debe existir en catálogo maestro. | ✅ Validado |
| **Número Portadora** | Selector / Catálogo | Condicional | Obligatorio para UMTS. | ✅ Validado |
| **EUTRAN** | Numérico | Condicional | Obligatorio para LTE. | ✅ Validado |
| **CI / SAC** | Numérico | Condicional | Obligatorio para GSM/UMTS. | ✅ Validado |
| **Tilt Mecánico** | Decimal | **Sí** | Rango [-999.99 a 999.99]. | ✅ Validado |
| **Tilt Eléctrico** | Decimal | **Sí** | Rango [-999.99 a 999.99]. | ✅ Validado |
| **Altura Antena** | Decimal | **Sí** | Rango [-999.99 a 999.99]. | ✅ Validado |
| **Azimuth** | Entero positivo | **Sí** | Rango [0 a 4294967295]. | ✅ Validado |
| **Modelo Jumper** | Selector / Catálogo | **Sí** | Debe coincidir con catálogo vigente. | ✅ Validado |
| **Longitud Jumper** | Entero | **Sí** | Rango [0 a 65535]. | ✅ Validado |
| **Pérdida Conector** | Decimal | **Sí** | Rango [-999.99 a 999.99]. | ✅ Validado |
| **Fecha Creación / Puesta Servicio** | Fecha (Texto) | **Sí** | Formato DD/MM/AAAA. | ✅ Validado |
| **Código Cruce** | Texto | No | Máx. 31 caracteres. | ✅ Validado |
| **Modelo Antena** | Selector / Catálogo | **Sí** | Base para cálculos de ingeniería. | ✅ Validado |
| **Nombre Nodo** | Texto | **Sí** | Máx. 127 caracteres. | ✅ Validado |
| **Tecnología** | Selector / Catálogo | **Sí** | Condiciona otros campos (LTE, UMTS, GSM). | ✅ Validado |
| **Controlador** | Selector / Catálogo | No | Debe existir en catálogo si se provee. | ✅ Validado |
| **LAC / TAC** | Entero | No | Rango [-32768 a 32767]. | ✅ Validado |
| **EnodeB** | Numérico | Condicional | Obligatorio para LTE. | ✅ Validado |
| **Potencia** | Decimal | **Sí** | Rango [-999.99 a 999.99]. | ✅ Validado |
| **Modelo Equipo** | Selector / Catálogo | **Sí** | Debe existir en catálogo. | ✅ Validado |
| **ARFCN** | Texto | No | Máx. 200 caracteres. | ✅ Validado |
| **Subtipo (EBC)** | Selector / Catálogo | **Sí** | Debe existir en catálogo. | ✅ Validado |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-099`** | Atribución de Origen Carga Masiva | Asigna origen "carga masiva" al persistir. | ✅ Validado. |
| **`RN-SIT-100`** | Cálculos Automáticos de Ingeniería RF | Deriva Amplitud Beam y Ganancia usando Frecuencia y Modelo. Calcula PIRE. | ✅ Validado. |
| **`RN-SIT-101`** | Aproximación por Límites de Frecuencia | Aproxima frecuencia al límite válido más cercano o devuelve nulo si no hay coincidencia. | ✅ Validado. |
| **`RN-SIT-102`** | Casuísticas de Rechazo por Fila en Alta Masiva | Controla existencia de Código Único, dependencias tecnológicas (LTE/UMTS), consistencia de 8 catálogos y rangos numéricos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Interfaz en Wizard:**
  - Badge de estado: `OK`, `ERROR`, `CREADO`.
  - Detalle concatenado en celda con ERROR (Ej: "Sector Lógico: Valor no permitido...").
  - `MSG-SIT-SUC-011`: *"Archivo procesado con éxito."* (Toast superior en Paso 3).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual: Capturas del Sistema As-Is
- `carga_masiva_cell_inventory_1.png`: Configuración inicial del Paso 1.
- `carga_masiva_cell_inventory_2.png`: Selección "Crear celdas".
- `carga_masiva_cell_inventory_3.png`: Descarga de catálogos vinculados.
- `carga_masiva_cell_inventory_4.png`: Grilla de mapeo de 26 selectores y estados.
- `carga_masiva_cell_inventory_5.png`: Ejecución final con estados "CREADO".

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** Sites Inventory (Módulo Cargas Masivas)
- **Jira / Ticket Origen:** N/A
- **Puntos por Definir por el Analista Funcional:**
  1. ⚠️ **[POR DEFINIR]:** Política de nomenclatura automática para el código de celda generado.
  2. ⚠️ **[POR DEFINIR]:** Alerta de duplicidad (Sector, Banda, Tecnología, Cód Único).
  3. ⚠️ **[POR DEFINIR]:** Estado de Servicio asignable desde plantilla o por defecto.
