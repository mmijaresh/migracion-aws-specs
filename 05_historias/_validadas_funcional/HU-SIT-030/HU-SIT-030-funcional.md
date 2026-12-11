---
id: HU-SIT-030
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)"
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-014
applicable_business_rules:
  - RN-SIT-103
  - RN-SIT-105
  - RN-SIT-107
  - RN-SIT-151
  - RN-SIT-152
  - RN-SIT-153
status: Validado_Funcional
priority: High
---

# Especificación Funcional: Carga Masiva - Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)

## 1. Identificación y Objetivos de Negocio

### 1.1 Propósito y Justificación Operativa
La presente especificación funcional define el comportamiento de la opción *"Editar celdas: Subtipo (EBC)"* dentro del importador masivo del módulo Cell Inventory. Esta funcionalidad permite actualizar la clasificación arquitectónica y tipológica de las estaciones base celulares (ej. Macro, Micro, Small Cell, Indoor, DAS, Repetidor, etc.) en lote para múltiples celdas activas en el inventario.

El objetivo es facilitar la estandarización y homogenización de la clasificación tipológica requerida para reportes ante entidades regulatorias, dimensionamiento de cuadrillas de mantenimiento en campo y planificación de infraestructura, asegurando un aislamiento total frente a los parámetros electromagnéticos y de radiofrecuencia.

### 1.2 Declaración de Historia de Usuario
* **Como:** Usuario Operativo / Clasificación de Infraestructura con permiso de "Edición de Celdas".
* **Quiero:** Cargar un archivo CSV para actualizar de forma masiva la categorización tipológica (Subtipo EBC) de celdas existentes, validando su correspondencia con el catálogo maestro.
* **Para:** Homogeneizar la clasificación arquitectónica del parque celular para fines de reportes regulatorios, segmentación de mantenimiento y análisis de despliegue sin impactar en parámetros técnicos de radiofrecuencia.

---

## 2. Actores y Matriz de Permisos RBAC

| Rol / Perfil Operativo | Nivel de Acceso | Operaciones Permitidas |
| :--- | :---: | :--- |
| **Operador de Infraestructura / Clasificación** | Edición | Carga de archivo CSV, mapeo de columnas, validación previa y confirmación de importación. |
| **Ingeniero de RF / Optimización** | Consulta / Edición | Descarga de plantillas base, consulta de catálogos maestros y exportación de reportes de validación. |
| **Auditor de Inventario / Soporte Técnico** | Solo Lectura | Visualización de registros actualizados y consulta de bitácoras de auditoría histórica. |
| **Usuario Sin Permiso "Edición de Celdas"** | Bloqueado | La opción no se lista en el menú desplegable del importador masivo. |

---

## 3. Flujo Funcional del Proceso (Wizard de 3 Pasos)

El proceso se ejecuta a través de un asistente guiado de 3 pasos:

### 3.1 Paso 1: Carga de Archivo y Selección de Operación
1. El usuario accede al módulo **Cell Inventory > Importador Masivo**.
2. En el menú desplegable de operaciones selecciona: **"Editar celdas: Subtipo (EBC)"**.
3. El sistema habilita la descarga de la **"Plantilla Base"**, la cual contiene únicamente las columnas necesarias: `Celda` y `Subtipo (EBC)`.
4. El usuario puede acceder al modal de **"Catálogos"** para descargar el listado oficial de Subtipos EBC activos.
5. El usuario selecciona o arrastra el archivo CSV delimitado por comas y presiona el botón **"Continuar"**.

### 3.2 Paso 2: Verificación, Mapeo y Pre-validación
1. La interfaz presenta los selectores para confirmar la correspondencia de las columnas del archivo CSV: `Código Celda` y `Subtipo (EBC)`.
2. Al presionar **"Validar"**, el sistema evalúa cada registro del lote aplicando las reglas de negocio:
   - Existencia del código de celda en el inventario (`RN-SIT-107`).
   - Pertenencia del subtipo EBC informado en el catálogo maestro activo (`RN-SIT-151`).
   - Rechazo de vaciado explícito si se envía `"null"` (`RN-SIT-152`).
   - Preservación del valor actual si la columna viene en blanco (`RN-SIT-103`).
   - Admisión de subtipos heterogéneos entre celdas del mismo nodo físico sin exigir homogeneidad intra-sitio (`RN-SIT-151`).
   - Cero validación restrictiva respecto a la tipología física de la estructura del sitio asignado.
3. Se despliega una tabla con el resultado preliminar: registros conformes (`OK`) y registros observados (`ERROR`) con el detalle del motivo de rechazo.
4. El usuario puede descargar los resultados a un archivo Excel para subsanar errores.

### 3.3 Paso 3: Confirmación e Importación Definitiva
1. Al presionar **"Confirmar Carga"**, el sistema procesa exclusivamente las filas en estado `OK`.
2. Se actualiza el subtipo EBC en las celdas correspondientes sin modificar potencias, antenas, tilts, azimut ni recálculo de PIRE (`RN-SIT-153`).
3. Se presenta la grilla final con el estado `ACTUALIZADO`, el conteo consolidado de registros procesados y omitidos, y se despliega una notificación flotante (Toast) de éxito.

### 3.4 Diagrama de Flujo del Proceso

```mermaid
flowchart TD
    id_start(["🟢 Inicio"]) --> Step1["Paso 1: Carga de Archivo CSV"]
    Step1 --> OptSelect["Seleccionar Opción: Editar celdas: Subtipo (EBC)"]
    OptSelect --> TemplateDL["Descargar Plantilla Base (Celda, Subtipo EBC)"]
    TemplateDL --> UploadFile["Adjuntar Archivo CSV"]
    UploadFile --> Step2["Paso 2: Validación y Mapeo"]
    
    Step2 --> CheckCell{"¿Celda existe en inventario? (RN-SIT-107)"}
    CheckCell -- No --> ErrCell["Marcar ERROR: MSG-SIT-ERR-078"]
    CheckCell -- Sí --> CheckNull{"¿Valor es 'null'? (RN-SIT-152)"}
    
    CheckNull -- Sí --> ErrNull["Marcar ERROR: MSG-SIT-ERR-109 (Vaciado prohibido)"]
    CheckNull -- No --> CheckBlank{"¿Valor en blanco? (RN-SIT-103)"}
    
    CheckBlank -- Sí --> KeepPrev["Preservar Subtipo EBC actual en celda"]
    KeepPrev --> RowOK["Marcar OK"]
    
    CheckBlank -- No --> CheckCat{"¿Existe en Catálogo Subtipo EBC? (RN-SIT-151)"}
    CheckCat -- No --> ErrCat["Marcar ERROR: MSG-SIT-ERR-108"]
    CheckCat -- Sí --> CheckHetero["Admitir subtipo sin validar estructura física ni homogeneidad de nodo"]
    CheckHetero --> RowOK
    
    RowOK --> Step3["Paso 3: Confirmación e Importación"]
    ErrCell --> Step3Summary["Resumen de Validación (Exportable a Excel)"]
    ErrNull --> Step3Summary
    ErrCat --> Step3Summary
    
    Step3 --> PersistDB["Persistencia en inventario"]
    PersistDB --> NoRFRecalc["Aislamiento RF: Cero recálculo de PIRE, azimut o tilt (RN-SIT-153)"]
    NoRFRecalc --> id_end(["🔴 Fin: Toast MSG-SIT-SUC-011"])
```

---

## 4. Matriz de Datos y Campos de la Interfaz

| Campo en Pantalla / Columna | Tipo de Control | Obligatoriedad | Comportamiento Funcional y Validaciones | Estado / Trazabilidad |
| :--- | :--- | :---: | :--- | :--- |
| **Celda / Código Celda** | Texto alfanumérico | **MANDATORIO (Sí)** | Identificador único de la celda existente en inventario. Si no se encuentra en el sistema, la fila se rechaza con error bloqueante (`RN-SIT-107`, `MSG-SIT-ERR-078`). | ✅ [Dato Entregado] |
| **Subtipo (EBC)** | Selector / Catálogo | Opcional (si se informa, se actualiza) | Clasificación tipológica de la estación (ej. Macro, Micro, Pico, DAS, Small Cell). Debe existir en el catálogo maestro (`RN-SIT-151`). Prohibido vaciar con `"null"` (`RN-SIT-152`, `MSG-SIT-ERR-109`). Si viene en blanco, preserva el valor preexistente (`RN-SIT-103`). Admite valores heterogéneos entre celdas del mismo nodo y no valida contra la estructura física del sitio. | ✅ [Dato Entregado] |

---

## 5. Reglas de Negocio Detalladas

### `RN-SIT-151`: Validación Estricta de Catálogo de Subtipos EBC
* **Descripción:** El valor enviado para el campo `Subtipo (EBC)` debe coincidir exactamente con una entrada activa en el catálogo maestro de Subtipos EBC (ej. Macro, Micro, Pico, DAS, Small Cell, Repetidor).
* **Criterios de Flexibilidad As-Is:**
  1. **Sin validación cruzada con estructura física:** El sistema no restringe subtipos según el tipo de torre o infraestructura física del sitio (ej. no bloquea "Macro" en sitios con estructuras menores ni "DAS" en exteriores).
  2. **Granularidad a nivel de celda:** La actualización opera de forma independiente por código de celda, permitiendo que celdas asociadas al mismo nodo físico o Código Único posean distintos subtipos EBC sin bloqueos.
* **Comportamiento ante Incumplimiento:** Si el valor no se localiza en el catálogo maestro, la fila es rechazada con `MSG-SIT-ERR-108`.

### `RN-SIT-152`: Prohibición de Vaciado en Subtipo EBC
* **Descripción:** Toda celda debe contar obligatoriamente con una clasificación tipológica asignada. Se prohíbe terminantemente el vaciado explícito mediante el envío de `"null"`.
* **Comportamiento ante Incumplimiento:** Si se ingresa `"null"`, la fila se marca con estado `ERROR` y se emite la notificación `MSG-SIT-ERR-109`.

### `RN-SIT-153`: Aislamiento Técnico (Subtipo EBC)
* **Descripción:** La modificación del subtipo EBC corresponde exclusivamente a una clasificación administrativa y tipológica de infraestructura. No altera potencias, azimut, tilt mecánico, tilt eléctrico, modelos de antena, sectores ni cálculos de radiofrecuencia (PIRE).

### `RN-SIT-107`: Validación de Existencia de Celda
* **Descripción:** Todo registro procesado exige que el código de celda informado exista activamente en el inventario. De no encontrarse, la fila se rechaza con `MSG-SIT-ERR-078`.

### `RN-SIT-103`: Regla de No Alteración por Campo Vacío
* **Descripción:** Si en el archivo CSV la columna correspondiente a `Subtipo (EBC)` se deja en blanco o vacía, el sistema preserva íntegramente el valor que la celda ya tiene asignado en inventario.

### `RN-SIT-105`: Omisión Segura de Filas Sin Cambios
* **Descripción:** Si el valor informado en el archivo es exactamente idéntico al valor que la celda ya posee, el sistema procesa la fila sin generar transacciones redundantes de modificación.

---

## 6. Catálogo de Mensajería y Feedback al Usuario

| Código Mensaje | Nivel / Tipo | Texto Oficial / Plantilla | Condición Disparadora |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-ERR-078`** | Error | *"La celda '{codigo_celda}' no existe en el inventario."* | Se envía un identificador de celda inexistente en el inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-108`** | Error | *"El Subtipo EBC '{subtipo_ebc}' no existe en el catálogo maestro."* | El subtipo no se encuentra en el catálogo maestro de Subtipos EBC (`RN-SIT-151`). |
| **`MSG-SIT-ERR-109`** | Error | *"Prohibido vaciar el Subtipo EBC. La celda requiere una clasificación obligatoria."* | Se envía la instrucción de vaciado `"null"` (`RN-SIT-152`). |
| **`MSG-SIT-SUC-011`** | Éxito | *"Carga procesada exitosamente. Se actualizaron {n} registros de {total} evaluados."* | Conclusión satisfactoria de la persistencia masiva en el Paso 3. |

---

## 7. Escenarios de Aceptación (BDD Gherkin)

```gherkin
Característica: Carga Masiva - Edición Segmentada de Subtipo de Estación Base Celular (Subtipo EBC)
  Como Usuario Operativo de Clasificación de Infraestructura
  Quiero cargar un archivo CSV con la categorización tipológica de celdas
  Para estandarizar el parque celular sin afectar parámetros de radiofrecuencia

  Escenario: Actualización conforme de Subtipo EBC en celda existente
    Dado que el usuario tiene permisos para editar celdas en Cell Inventory
    Y accede al importador masivo con la opción "Editar celdas: Subtipo (EBC)"
    Cuando sube un archivo CSV con la celda "LIM-SJL-0010-L1" y subtipo "Macro"
    Y ejecuta la acción "Validar"
    Entonces el sistema confirma que la celda existe en inventario
    Y valida que "Macro" figure activo en el catálogo maestro
    Y marca la fila con estado "OK"
    Y al confirmar la importación, actualiza la celda y muestra el mensaje MSG-SIT-SUC-011

  Escenario: Rechazo de fila por Subtipo EBC no catalogado
    Dado que el usuario procesa un lote en el Paso 2 de verificación
    Cuando una fila indica la celda "LIM-ATE-0022-L1" y subtipo "PICO_TORRE_INEXISTENTE"
    Entonces el sistema verifica que el valor no existe en el catálogo maestro
    Y marca la fila con estado "ERROR"
    Y presenta la descripción del error con el código MSG-SIT-ERR-108

  Escenario: Rechazo de fila por intento de vaciado explícito ("null")
    Dado que toda celda requiere obligatoriamente un Subtipo EBC asignado
    Cuando el archivo CSV contiene la celda "LIM-MFL-0005-U1" con el valor "null"
    Entonces el sistema bloquea el vaciado bajo la regla RN-SIT-152
    Y marca la fila con estado "ERROR"
    Y notifica el mensaje MSG-SIT-ERR-109

  Escenario: Preservación de Subtipo EBC preexistente por columna vacía
    Dado que la celda "LIM-LIN-0003-L1" posee actualmente el subtipo "Micro"
    Cuando el usuario incluye la celda en el archivo CSV dejando en blanco el Subtipo EBC
    Entonces el sistema valida la fila con estado "OK"
    Y al confirmar la carga, mantiene sin modificaciones el subtipo "Micro" en la celda

  Escenario: Aceptación de subtipos heterogéneos en celdas de un mismo nodo físico
    Dado que las celdas "LIM-SUR-0015-L1" y "LIM-SUR-0015-U1" pertenecen al mismo nodo físico
    Cuando el archivo asigna "Macro" a la primera y "DAS" a la segunda
    Entonces el sistema valida ambas celdas con estado "OK" sin exigir homogeneidad intra-nodo
```

---

## 8. Evidencias Visuales y Maquetas de Interfaz

### 8.1 Selección de la Opción en Menú del Importador Masivo
El usuario inicia el asistente seleccionando la operación específica:

![Paso 1: Selección de opción Subtipo (EBC)](assets/carga_masiva_cell_inventory_2.png)

### 8.2 Descarga de Plantilla Base y Consulta de Catálogos
El sistema facilita la descarga de la plantilla CSV y la consulta del catálogo maestro de Subtipos EBC:

![Acceso a Plantilla Base y Catálogos](assets/carga_masiva_cell_inventory_3.png)

### 8.3 Mapeo y Verificación Previa (Paso 2)
Grilla interactiva que expone las columnas del archivo CSV y valida su conformidad:

![Paso 2: Mapeo y Verificación Previa](assets/carga_masiva_cell_inventory_4.png)

### 8.4 Confirmación e Importación Definitiva (Paso 3)
Resumen consolidado tras la persistencia, con desglose de registros actualizados y omitidos:

![Paso 3: Confirmación Final y Notificación](assets/carga_masiva_cell_inventory_5.png)

---

## 9. Casos de Prueba Funcionales

| ID Caso | Tipo | Condición de Entrada | Resultado Esperado | Regla Validada |
| :---: | :---: | :--- | :--- | :---: |
| **TC-SIT-30-01** | Positivo | Celda existente + Subtipo EBC válido (`Macro`). | Fila `OK`, persistencia exitosa y mensaje `MSG-SIT-SUC-011`. | `RN-SIT-151` |
| **TC-SIT-30-02** | Negativo | Celda existente + Subtipo EBC no catalogado (`TORRE_DESCONOCIDA`). | Fila `ERROR`, no se actualiza y mensaje `MSG-SIT-ERR-108`. | `RN-SIT-151` |
| **TC-SIT-30-03** | Negativo | Celda existente + Envío explícito de `"null"`. | Fila `ERROR`, vaciado bloqueado y mensaje `MSG-SIT-ERR-109`. | `RN-SIT-152` |
| **TC-SIT-30-04** | Positivo | Celda existente + Columna Subtipo EBC en blanco. | Fila `OK`, preserva subtipo original sin modificaciones. | `RN-SIT-103` |
| **TC-SIT-30-05** | Negativo | Celda no existente en inventario (`CEL-NO-EXISTE-99`). | Fila `ERROR`, mensaje de celda inexistente `MSG-SIT-ERR-078`. | `RN-SIT-107` |
| **TC-SIT-30-06** | Positivo | Celdas del mismo nodo físico con subtipos distintos (`Macro` y `DAS`). | Ambas filas `OK`, persistencia exitosa sin colisión intra-sitio. | `RN-SIT-151` |
| **TC-SIT-30-07** | Positivo | Celda existente con actualización de subtipo EBC. | Parámetros de RF (PIRE, azimut, tilts, potencia) permanecen inalterados. | `RN-SIT-153` |

---

## 10. Trazabilidad y Control de Cambios

### 10.1 Dependencias
- **Historia Base:** `HU-SIT-014` (Motor Transaccional y Wizard de Importación Masiva de Celdas).
- **Módulo Superior:** Cell Inventory / Gestión de Celdas de Telefonía Móvil.
- **Catálogo Relacionado:** Catálogo Maestro de Subtipos EBC (`Macro`, `Micro`, `Pico`, `DAS`, `Small Cell`, `Repetidor`).

### 10.2 Bitácora de Versiones

| Versión | Fecha | Autor | Alcance y Cambios Principales |
| :---: | :---: | :---: | :--- |
| **1.0.0** | 2026-10-28 | IA Antigravity | Elaboración funcional completa basada en `HU-SIT-030-input.md`. Incorpora reglas `RN-SIT-151`, `RN-SIT-152` y `RN-SIT-153` y evidencias visuales estándar. Estado: `Generated`. |
