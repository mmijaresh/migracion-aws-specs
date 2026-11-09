---
id: HU-SIT-014
title: Motor Transaccional y Asistente Base de Importación Masiva
epic: Operaciones Masivas y Actualización en Lote de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites: []
applicable_business_rules:
  - RN-SIT-092
  - RN-SIT-093
  - RN-SIT-094
  - RN-SIT-095
  - RN-SIT-096
  - RN-SIT-097
  - RN-SIT-098
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado (Definiciones Consolidadas)  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-09  
> **Fecha de Actualización:** 2026-10-23  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida o pendiente (0 pendientes tras aclaración).

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-014`  
  *(✅ Correlativo asignado para la importación masiva).*
- **Título de la Historia:** Motor Transaccional y Asistente Base de Importación Masiva Celdas
  *(✅ Dato entregado).*
- **Sistema Origen (Legacy):** Sites Inventory (Módulo de Cargas Masivas Celdas)  
  *(✅ Dato entregado).*
- **Módulo Funcional:** Importador Masivo de Celdas y Frecuencias  
  *(✅ Dato entregado).*
- **Rol de Usuario (Como):** Usuario con permisos RBAC granulares (Administrador, Ingeniero RF, Gestor de Operaciones).  
  *(✅ Dato entregado).*
- **Acción / Necesidad (Quiero):** Acceder a un wizard de 3 pasos que me permita ejecutar de manera segura operaciones masivas en lote (altas, bajas, y ediciones) utilizando plantillas CSV estructuradas, con un motor de validación transaccional y persistencia parcial con tolerancia a fallos.  
  *(✅ Dato entregado).*
- **Valor / Beneficio (Para):** Agilizar la actualización de grandes volúmenes de datos técnicos sin bloquear el sistema y garantizando que solo los registros íntegros sean persistidos.  
  *(✅ Dato entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Las actualizaciones masivas requieren un marco (framework) resiliente para procesar hasta 18 tipos de operaciones distintas. Un error en una fila no debe abortar toda la operación de lote.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa a la sección de "Carga Masiva" desde el menú lateral.
- **Paso posterior en la operación (✅ Entregado):**  
  El usuario puede descargar un Excel de rechazos para los registros que no lograron pasar la validación en el Paso 3.
- **Premisa de Estado Operativo (✅ Entregado):**  
  La ejecución está supeditada al control RBAC reactivo: las opciones de importación (18 operaciones) solo se muestran si el usuario cuenta con los permisos necesarios (Ocultamiento dinámico - Denegación silenciosa).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

El framework se compone de un Wizard de 3 Pasos:

### Paso 1: Ingesta de Archivo (Selección y Carga)
| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Tipo de Importación** | Lista Desplegable (Select) | **Sí** | Ofrece hasta 18 operaciones (Altas, Bajas, Ediciones). Sujeto a ocultamiento dinámico vía RBAC (`RN-SIT-093`). | ✅ Dato entregado. |
| **Descargar Plantilla** | Enlace / Botón | No | Descarga el CSV base correspondiente al tipo seleccionado. | ✅ Dato entregado. |
| **Uploader CSV** | Área de arrastrar y soltar (Drag & Drop) | **Sí** | Límite máximo 10MB. Valida estructura CSV con fila de cabeceras (`RN-SIT-092`). | ✅ Dato entregado. |
| **Botón Siguiente** | Botón Primario | **Sí** | Avanza al Paso 2 si la carga y formato base son correctos. | ✅ Dato entregado. |

### Paso 2: Mapeo y Validación (Backend sin persistencia)
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Grilla de Previsualización** | Tabla de Datos | Presenta cada fila con un Badge de "OK" o "ERROR". | ✅ Dato entregado. |
| **Motor de Validación** | Proceso en Memoria (Backend) | Aplica validaciones numéricas, estructurales, condicionales tecnológicas e integridad referencial (`RN-SIT-094`, `RN-SIT-096`, `RN-SIT-097`). | ✅ Dato entregado. |
| **Botón Confirmar** | Botón Primario | Habilitado siempre, incluso con filas erróneas, para avanzar al Paso 3 (`RN-SIT-095`). | ✅ Dato entregado. |

### Paso 3: Confirmación y Persistencia (Tolerancia a fallos)
| Componente | Tipo de Control | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Resumen de Lote** | Tarjetas de KPI | Muestra "Total Procesados", "Éxitos" y "Errores". | ✅ Dato entregado. |
| **Exportar Errores** | Botón de Acción Secundaria | Permite descargar el CSV con el detalle de errores para corrección. | ✅ Dato entregado. |
| **Persistencia Parcial** | Acción Automática | Solo los registros en "OK" son consolidados de forma atómica en BD. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-092`** | Validación Estructural CSV | 10 MB máx, cabeceras obligatorias, formato CSV. | ✅ Validado. |
| **`RN-SIT-093`** | Enrutamiento RBAC | Habilita 18 operaciones reactivamente según permisos de Crear/Editar/Eliminar Celda. | ✅ Validado. |
| **`RN-SIT-094`** | Identificadores Principales | Obliga la preexistencia de Código Único (Alta) o Código Celda (Mod/Baja). | ✅ Validado. |
| **`RN-SIT-095`** | Procesamiento Parcial | No bloquea por filas erróneas. En Paso 3 persiste solo las exitosas. | ✅ Validado. |
| **`RN-SIT-096`** | Rangos Numéricos y Longitudes | Valida Tilt, Altura, Azimuth, etc. (Ej: Tilt [-999.99, 999.99]). | ✅ Validado. |
| **`RN-SIT-097`** | Validaciones Condicionales (LTE/UMTS) | Condiciona atributos requeridos según tecnología (Ej: EUTRAN en LTE). | ✅ Validado. |
| **`RN-SIT-098`** | Autocálculo de Derivados | Deduce PIRE, Amplitud Beam y Ganancia posterior a la validación. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**
  - `MSG-SIT-SUC-011`: *"Archivo procesado con éxito."*
- **Mensajes de Error:**
  - `MSG-SIT-ERR-073`: *"El archivo supera el límite máximo permitido de 10 MB o se encuentra corrupto."*
  - `MSG-SIT-ERR-074`: *"El formato es inválido o carece de fila de encabezados. Asegúrese de cargar un CSV separado por comas."*
  - `MSG-SIT-ERR-075`: *"{nombre_columna} - El valor excede el rango numérico permitido."*
  - `MSG-SIT-ERR-076`: *"{nombre_columna} - La longitud de texto excede el máximo permitido."*
  - `MSG-SIT-ERR-077`: *"El identificador base (Código Único / Código de Celda) no existe en la base de datos."*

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

- **URL Sistema Actual:** `N/A` (Nueva funcionalidad / Framework Target)
- **Jira / Ticket Origen:** `N/A`
- **Figma / UX:** Infraestructura visual estándar (Capturas de Asistente de Carga Masiva)
