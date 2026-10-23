---
id: HU-SIT-021
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-021 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Pérdida Conector")  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Estado:** Generado  
> **Última Actualización:** 2026-10-22  

---

## Índice Funcional

- [1. Declaración de la Historia de Usuario](#1-declaración-de-la-historia-de-usuario)
- [2. Necesidad de Negocio y Matriz de Campos de Interfaz](#2-necesidad-de-negocio-y-matriz-de-campos-de-interfaz)
- [3. Reglas de Negocio Oficiales del Dominio](#3-reglas-de-negocio-oficiales-del-dominio)
- [4. Flujo de Interacción y Comportamiento del Sistema](#4-flujo-de-interacción-y-comportamiento-del-sistema)
- [5. Prototipos de Pantalla y Estados de Interfaz To-Be](#5-prototipos-de-pantalla-y-estados-de-interfaz-to-be)
- [6. Escenarios Operativos y Casos de Prueba Funcionales](#6-escenarios-operativos-y-casos-de-prueba-funcionales)
- [7. Criterios de Aceptación Detallados (BDD / Gherkin)](#7-criterios-de-aceptación-detallados-bdd--gherkin)
- [8. Evidencias Visuales y Referencias de Entrada](#8-evidencias-visuales-y-referencias-de-entrada)
- [9. Dependencias y Trazabilidad Transversal](#9-dependencias-y-trazabilidad-transversal)
- [10. Quality Gates Funcionales (DoR / DoD)](#10-quality-gates-funcionales-dor--dod)

---

## 1. Declaración de la Historia de Usuario

* **Como:** Usuario de Operaciones de Red e Ingeniería de Radiofrecuencia con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero conteniendo exclusivamente el identificador de celda (`Celda`) y el valor de atenuación en decibeles (`Pérdida Conector`), validar que el valor numérico esté en rango (> 0 y hasta 999.99 dB) en memoria, y persistir los cambios confirmados de forma masiva desencadenando automáticamente el recálculo síncrono de la Potencia Efectiva Irradiada (PIRE).
* **Para:** Ajustar de forma expedita las pérdidas reales medidas en campo tras calibraciones o sustitución de conectores y jumpers, asegurando que la potencia irradiada calculada del sitio se mantenga fiel a la realidad técnica bajo la fórmula PIRE = Potencia + Ganancia de Antena - Pérdida de Conector, preservando los valores preexistentes cuando se informe 0, vacío o "null", y sin alterar inadvertidamente ningún otro atributo de la celda.

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
En la infraestructura celular, la línea de transmisión que conecta la unidad de radio (RRU/BBU) con el sistema radiante introduce una atenuación de señal debida a la inserción de conectores coaxiales, adaptadores y tramos de puenteo. Este parámetro físico se denomina **Pérdida de Conector** (expresado en dB).

Cualquier variación en la atenuación de conector impacta directamente en el balance de enlace de radiofrecuencia, específicamente en la **Potencia Efectiva Irradiada (PIRE)**:

`PIRE (dBm) = Potencia (dBm) + Ganancia de Antena (dBi) - Pérdida de Conector (dB)`

La **Opción 7 del Asistente de Carga Masiva** ("Editar celdas: Pérdida Conector") provee un mecanismo ultraligero de 2 columnas para actualizar este valor tras mediciones de reflectometría (VSWR/PIM) o calibraciones de campo, asegurando que el backend recalcule síncronamente el PIRE sin modificar potencias nominales, antenas ni frecuencias.

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Condición Estricta de Actualización y Límite Técnico Máximo (`RN-SIT-122`, `RN-SIT-233`):**
   - Para actualizar la atenuación de la celda en base de datos, el valor ingresado debe ser estrictamente **mayor a 0** (`> 0`) y menor o igual al límite técnico máximo de **`999.99`** dB.
   - Si el valor excede `999.99`, la fila es rechazada en la grilla de verificación con el mensaje: *"Valor fuera de rango permitido: 999.99"* (`MSG-SIT-ERR-075` / `MSG-SIT-ERR-088`).
2. **Tratamiento de Valor Cero, Vacío o "null" (Preservación As-Is) (`RN-SIT-103`, `RN-SIT-104`, `RN-SIT-122`, `RN-SIT-233`):**
   - Si en el archivo se coloca el valor `0`, se envía la columna vacía o se incluye el literal `"null"`, el sistema asume que no se debe realizar ninguna modificación sobre la celda y preserva intacto el valor original preexistente en la base de datos.
3. **Impacto Obligatorio y Recálculo Síncrono de PIRE (`RN-SIT-123`):**
   - A diferencia de las opciones de edición física pura (tilts, jumpers, sectores), la actualización de pérdida de conector **sí detona el recálculo automático** de la Potencia Efectiva Irradiada (`PIRE`), así como la revalidación de consistencia de los parámetros derivados de apertura de haz y ganancia en `antenas_celda`.
4. **Aislamiento Total de Atributos (`RN-SIT-124`):**
   - La transacción solo impacta la pérdida de conector y el recálculo de PIRE; ningún otro parámetro (potencia, azimut, tilts, banda, portadora, modelo de equipo) sufre alteraciones.

### 2.3 Matriz de Campos de la Plantilla de Entrada (2 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Límites Técnicos |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en inventario, la fila es rechazada de inmediato con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Pérdida Conector** | Pérdida Conector (dB) | Decimal numérico (`NUMERIC(5,2)`) | Opcional (si se informa, se actualiza) | Atenuación en decibeles. Debe ser mayor a 0 y hasta un máximo de `999.99` dB (`RN-SIT-122`, `RN-SIT-233`). Si es `0`, vacío o `"null"`, preserva valor actual (`RN-SIT-103`, `RN-SIT-104`). Su actualización detona el recálculo síncrono del PIRE (`RN-SIT-123`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-122` [Validación de Rango y Preservación en Pérdida de Conector]:**
  - Condición de actualización: el valor informado debe ser mayor a 0 y no superar `999.99` dB.
  - Preservación: valores iguales a `0`, vacíos o con el literal `"null"` no modifican la celda y conservan el valor original en base de datos.
  - Rechazo por exceso: valores superiores a 999.99 conllevan al rechazo de la fila con `MSG-SIT-ERR-075` / `MSG-SIT-ERR-088`.
* **`RN-SIT-123` [Impacto Obligatorio en Cálculos de Radiofrecuencia (Backend)]:**
  La modificación del campo `Pérdida Conector` altera directamente la ecuación de balance de enlace (`PIRE = Potencia + Ganancia de Antena - Pérdida de Conector`). El sistema debe recalcular síncronamente el valor de PIRE y revalidar los parámetros derivados de amplitud de haz y ganancia asociados a la antena de la celda.
* **`RN-SIT-124` [Aislamiento Total en Pérdida de Conector]:**
  La actualización masiva de la pérdida de conector está aislada operativamente. Ningún otro parámetro de la celda (potencia, azimut, tilts, modelo de antena, equipo, sectores, frecuencias) sufre modificaciones colaterales.
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave `codigo_celda` debe existir previamente en el inventario. Si no existe, la fila es catalogada como `ERROR` (`MSG-SIT-ERR-078`).
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si la columna de pérdida se recibe en blanco en el CSV, el sistema omite su actualización y preserva intacto el valor vigente en la base de datos.
* **`RN-SIT-104` [Política de No Vaciado de Atributos por "null"]:**
  No se admite vaciar la pérdida de conector mediante el literal `"null"`; el sistema conserva el valor preexistente en BD.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si el valor informado coincide exactamente con el registrado en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional y del recálculo de PIRE.
* **`RN-SIT-233` [Criterios de Actualización (>0), Límite Máximo y Preservación (As-Is)]:**
  Establece formalmente que solo valores mayores a 0 y hasta 999.99 dB son persistidos; el valor 0 actúa como orden de preservación; valores superiores a 999.99 conllevan rechazo.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La existencia de filas rechazadas con badge `ERROR` no anula el proceso; el usuario puede proceder y confirmar la importación de las filas íntegras con badge `OK`.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Bloquea caracteres no numéricos o valores negativos (`MSG-SIT-ERR-089`).
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

### 3.1 Catálogo Oficial de Mensajes

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Causa Raíz / Activación |
| :--- | :--- | :---: | :--- |
| **`MSG-SIT-SUC-011`** | `Archivo procesado con éxito.` | Éxito | Persistencia confirmada en el Paso 3. |
| **`MSG-SIT-ERR-078`** | `Celda no existe en el sistema.` | Error | El código de celda informado no existe en inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-075`** | `Valor fuera de rango permitido: 9999.99` | Error | Valor numérico excede el límite máximo permitido (`RN-SIT-122`, `RN-SIT-233`). |
| **`MSG-SIT-ERR-088`** | `Pérdida Conector: Valor fuera de rango permitido (-999.99 a 999.99): {valor}` | Error | Valor de atenuación fuera de rango permitido (`RN-SIT-122`). |
| **`MSG-SIT-ERR-089`** | `Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: {valor}` | Error | Formato de dato no decimal o caracteres inválidos (`RN-SIT-096`). |
| **`MSG-SIT-ERR-003`** | `Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar celdas'.` | Error | Falla en verificación RBAC. |

---

## 4. Flujo de Interacción y Comportamiento del Sistema

El flujo funcional hereda el estándar en 3 pasos del módulo de importación masiva:

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Ingesta de Archivo"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción: 'Editar celdas: Pérdida Conector'"]
        p1_select --> p1_download{"¿Requiere plantilla?"}
        p1_download -- "Sí" --> p1_tpl["Descargar plantilla CSV (Celda, Pérdida Conector)"]
        p1_download -- "No" --> p1_upload["Arrastrar o adjuntar archivo CSV"]
        p1_tpl --> p1_upload
        p1_upload --> p1_validate_file{"¿Archivo CSV <= 10MB y cabecera válida?"}
        p1_validate_file -- "No" --> p1_err_file["Mostrar Toast Error de Archivo"]
        p1_validate_file -- "Sí" --> p1_next["Clic en 'Siguiente'"]
    end

    subgraph Paso2 ["Paso 2: Verificación y Validación en Memoria"]
        p1_next --> p2_parse["Backend parsea las 2 columnas del archivo"]
        p2_parse --> p2_check_cell{"¿Celda existe en inventario? (RN-SIT-107)"}
        p2_check_cell -- "No" --> p2_err_cell["Badge ERROR: Celda no existe (MSG-SIT-ERR-078)"]
        p2_check_cell -- "Sí" --> p2_check_zero{"¿Valor es 0, vacío o 'null'? (RN-SIT-103, RN-SIT-104)"}
        p2_check_zero -- "Sí" --> p2_status_nochg_zero["Badge SIN_CAMBIOS: Preserva valor actual (RN-SIT-122, RN-SIT-233)"]
        p2_check_zero -- "No (> 0)" --> p2_check_format{"¿Es número decimal válido? (RN-SIT-096)"}
        p2_check_format -- "No" --> p2_err_format["Badge ERROR: Formato decimal inválido (MSG-SIT-ERR-089)"]
        p2_check_format -- "Sí" --> p2_check_range{"¿Pérdida <= 999.99 dB? (RN-SIT-122, RN-SIT-233)"}
        p2_check_range -- "Mayor a 999.99" --> p2_err_range["Badge ERROR: Fuera de rango 999.99 (MSG-SIT-ERR-075)"]
        p2_check_range -- "En rango (> 0 y <= 999.99)" --> p2_check_delta{"¿Valor difiere del vigente en BD? (RN-SIT-105)"}
        p2_check_delta -- "Sin deltas" --> p2_status_nochg["Badge SIN_CAMBIOS: Valor idéntico"]
        p2_check_delta -- "Con deltas" --> p2_status_ok["Badge OK: Listo para persistir y recalcular PIRE (RN-SIT-123)"]

        p2_err_cell --> p2_render["Renderizar Grilla de Previsualización"]
        p2_err_format --> p2_render
        p2_err_range --> p2_render
        p2_status_nochg_zero --> p2_render
        p2_status_nochg --> p2_render
        p2_status_ok --> p2_render

        p2_render --> p2_export_pre{"¿Desea exportar resultados?"}
        p2_export_pre -- "Sí" --> p2_do_export["Descargar Excel de previsualización"]
        p2_export_pre -- "No" --> p2_click_confirm["Clic en 'Confirmar e importar' (RN-SIT-095)"]
        p2_do_export --> p2_click_confirm
    end

    subgraph Paso3 ["Paso 3: Confirmación, Persistencia y Recálculo"]
        p2_click_confirm --> p3_filter["Filtrar exclusivamente filas con badge OK"]
        p3_filter --> p3_calc_pire["Calcular síncronamente: PIRE = Potencia + Ganancia - Pérdida (RN-SIT-123)"]
        p3_calc_pire --> p3_tx["Persistir en BD en tabla antenas_celda (perdida_conector, pire) y auditoría (RN-SIT-099)"]
        p3_tx --> p3_kafka["Publicar evento en Kafka MSK: batch.processed.v1"]
        p3_kafka --> p3_kpi["Presentar Resumen Final KPI: Total, Actualizados, Omitidos"]
        p3_kpi --> p3_toast["Emitir Toast de Éxito: MSG-SIT-SUC-011"]
        p3_toast --> p3_eval_err{"¿Hubo registros erróneos?"}
        p3_eval_err -- "Sí" --> p3_download_err["Botón 'Exportar Errores' habilitado"]
        p3_eval_err -- "No" --> p3_end(["🔴 Fin del Proceso"])
        p3_download_err --> p3_end
    end
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Paso 1: Selección y Carga de Archivo
* **Selector de Operación:** Menú desplegable con la opción seleccionada: `"Editar celdas: Pérdida Conector"`.
* **Botón "Descargar Plantilla Base":** Descarga un archivo CSV limpio con la cabecera:  
  `Celda,Pérdida Conector`
* **Área de Carga:** Zona Drag & Drop con límite de 10 MB para archivos `.csv`.

### 5.2 Paso 2: Grilla de Mapeo y Previsualización
* **Mapeo de Columnas:** 2 selectores dinámicos correspondientes a `Código Celda` y `Pérdida Conector`.
* **Grilla de Resultados:** Tabla con paginación, filtros por estado y badges de color:
  * Badge verde `OK`: Fila válida lista para persistir. Muestra el nuevo valor de pérdida de conector.
  * Badge rojo `ERROR`: Fila rechazada con motivo exacto (ej. `"Valor fuera de rango permitido: 999.99"` o `"Pérdida Conector: Se esperaba un valor numérico decimal..."`).
  * Badge gris `SIN_CAMBIOS`: Celda cuyo valor informado es idéntico al actual en base de datos o donde se informó `0`, vacío o `"null"`.
* **Acciones:** Botón "Exportar a Excel" y botón "Confirmar e importar" (habilitado incluso si existen filas con error, según `RN-SIT-095`).

### 5.3 Paso 3: Resumen y Persistencia Final
* **Tarjetas KPI:**
  * Total de Registros Evaluados
  * Registros Actualizados Exitosamente (badge verde `ACTUALIZADO`) con PIRE recalculado
  * Registros Omitidos por Error o Sin Cambios
* **Botón "Exportar Errores":** Descarga el archivo Excel detallando las celdas que no pudieron actualizarse y su causa de rechazo.
* **Toast Corporativo:** Presentación superior derecha con `MSG-SIT-SUC-011`.

---

## 6. Escenarios Operativos y Casos de Prueba Funcionales

| ID Caso | Descripción del Escenario | Celda | Pérdida Ingresada | Potencia (BD) | Ganancia (BD) | PIRE Resultante | Badge | Regla Aplicada |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **CP-01** | Actualización exitosa y recálculo de PIRE | `C000193382` | `1.50` | 43.00 | 18.00 | **59.50 dBm** | `OK` | `RN-SIT-122`, `RN-SIT-123` |
| **CP-02** | Preservación ante valor 0 | `C000193383` | `0` | 43.00 | 18.00 | 58.00 dBm (intacto) | `SIN_CAMBIOS` | `RN-SIT-122`, `RN-SIT-233` |
| **CP-03** | Preservación ante literal "null" | `C000193384` | `null` | 40.00 | 17.50 | 55.50 dBm (intacto) | `SIN_CAMBIOS` | `RN-SIT-104`, `RN-SIT-233` |
| **CP-04** | Preservación ante campo vacío | `C000193385` | *(vacío)* | 43.00 | 18.00 | 58.50 dBm (intacto) | `SIN_CAMBIOS` | `RN-SIT-103`, `RN-SIT-233` |
| **CP-05** | Pérdida supera límite de 999.99 dB | `C000193382` | `1200.50` | - | - | Sin recálculo | `ERROR` | `RN-SIT-122`, `MSG-SIT-ERR-075` |
| **CP-06** | Formato no numérico (letras) | `C000193382` | `dos dB` | - | - | Sin recálculo | `ERROR` | `RN-SIT-096`, `MSG-SIT-ERR-089` |
| **CP-07** | Celda no existe en inventario | `C999999999` | `2.00` | - | - | Sin recálculo | `ERROR` | `RN-SIT-107`, `MSG-SIT-ERR-078` |
| **CP-08** | Pérdida idéntica a la vigente en BD | `C000193382` | `2.50` (actual) | 43.00 | 18.00 | 58.50 dBm (intacto) | `SIN_CAMBIOS` | `RN-SIT-105` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada de Pérdida de Conector y Recálculo de PIRE (HU-SIT-021)
  Como Usuario de Operaciones de Red con permiso de "Editar celdas"
  Quiero cargar un archivo CSV con la pérdida de conector de celdas existentes
  Para ajustar la atenuación real y recalcular síncronamente el PIRE sin alterar otros parámetros

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de pérdida de conector y recálculo síncrono de PIRE
    Given el usuario se encuentra autenticado con permiso de "Editar celdas"
    And la celda "C000193382" tiene "potencia = 43.00", "ganancia_antena = 18.00" y "perdida_conector = 3.00" (PIRE = 58.00 dBm)
    And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Pérdida Conector"
    When sube un archivo CSV con la fila:
      | Celda       | Pérdida Conector |
      | C000193382 | 1.50             |
    And hace clic en "Siguiente" para validar en el Paso 2
    Then la fila es catalogada con badge "OK"
    When hace clic en "Confirmar e importar" en el Paso 3
    Then el sistema actualiza en base de datos la perdida_conector a 1.50 dB
    And recalcula automáticamente el PIRE a 59.50 dBm bajo la fórmula Potencia + Ganancia - Pérdida (RN-SIT-123)
    And los parámetros de Potencia, Ganancia, Tilts, Azimut y Frecuencias permanecen intactos (RN-SIT-124)
    And se registra "origen = 'carga masiva'"
    And la grilla final muestra la celda con estado "ACTUALIZADO" y el toast "MSG-SIT-SUC-011"

  @happy_path
  Scenario: Preservación del valor original de pérdida ante registro de valor 0
    Given la celda "C000193383" tiene actualmente "perdida_conector = 2.50" y "pire = 58.50"
    When el usuario carga en el archivo CSV "Pérdida Conector = 0"
    And ejecuta la validación en el Paso 2
    Then el sistema clasifica la fila con badge "SIN_CAMBIOS" bajo las reglas RN-SIT-122 y RN-SIT-233
    And al ejecutar el Paso 3 preserva intacto el valor de 2.50 dB y no altera el PIRE

  @happy_path
  Scenario: Preservación del valor original de pérdida ante registro de "null" o campo vacío
    Given la celda "C000193384" tiene actualmente "perdida_conector = 2.00"
    When el usuario carga en el archivo CSV "Pérdida Conector = null"
    And ejecuta la validación en el Paso 2
    Then el sistema clasifica la fila con badge "SIN_CAMBIOS" bajo las reglas RN-SIT-104 y RN-SIT-233
    And al ejecutar el Paso 3 preserva intacto el valor de 2.00 dB en base de datos

  @negative
  Scenario: Rechazo de fila ante pérdida de conector mayor a 999.99 dB
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Pérdida Conector = 1200.50"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "Valor fuera de rango permitido: 999.99"
    And la fila se excluye de la persistencia transaccional y del recálculo de PIRE

  @negative
  Scenario: Rechazo de fila ante formato no numérico
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Pérdida Conector = dos dB"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-089: Pérdida Conector: Se esperaba un valor numérico decimal y se recibió: dos dB"
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante código de celda inexistente en inventario
    When el usuario carga en el archivo una fila con "Celda = C999999999" y "Pérdida Conector = 1.50"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-078: Celda no existe en el sistema."
    And la fila se excluye de la persistencia transaccional

  @validation
  Scenario: Detección y omisión de fila sin cambios respecto al inventario actual
    Given la celda "C000193382" tiene actualmente "perdida_conector = 2.50"
    When el usuario carga en el archivo "Pérdida Conector = 2.50"
    And avanza a la verificación del Paso 2
    Then la grilla clasifica la fila con badge "SIN_CAMBIOS"
    And al ejecutar la persistencia en el Paso 3 se omite la escritura y el recálculo sobre dicha celda
```

---

## 8. Evidencias Visuales y Referencias de Entrada

A continuación se vinculan las capturas del asistente correspondientes al flujo operativo:

1. **Paso 1: Selección de Operación y Carga de Archivo:**  
   ![Paso 1: Carga Masiva](assets/carga_masiva_cell_inventory_1.png)

2. **Menú de Operaciones Masivas (Opción: Editar celdas: Pérdida Conector):**  
   ![Selector de Operaciones](assets/carga_masiva_cell_inventory_2.png)

3. **Paso 2: Grilla de Mapeo y Previsualización con Badges OK / ERROR:**  
   ![Paso 2: Previsualización](assets/carga_masiva_cell_inventory_4.png)

4. **Paso 3: Pantalla de Confirmación y Persistencia Final con KPI:**  
   ![Paso 3: Persistencia](assets/carga_masiva_cell_inventory_5.png)

---

## 9. Dependencias y Trazabilidad Transversal

* **Dependencias de Dominio (`shared_dependencies`):**
  * Dominio `usuarios`: Autenticación OAuth2 / JWT y validación del scope RBAC `sites:cells:edit`.
* **Prerrequisito Funcional:**
  * `HU-SIT-014`: Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos.
* **Trazabilidad de Auditoría (`RN-SIT-099`):**
  * Toda celda persistida actualiza su campo `origen` al valor inmutable `"carga masiva"` e inserta un registro en la tabla `auditoria_celdas` registrando usuario, timestamp UTC, valor previo de pérdida y PIRE versus los nuevos valores calculados.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Reglas de tolerancia As-Is (actualización > 0 y <= 999.99 dB, preservación ante 0/"null") formalizadas (`RN-SIT-122`, `RN-SIT-233`).
- [x] Regla de recálculo obligatorio de PIRE formalizada (`RN-SIT-123`).
- [x] Regla de aislamiento total de RF aprobada (`RN-SIT-124`).
- [x] Plantilla base CSV de 2 columnas definida y aprobada.

### 10.2 Definition of Done (DoD)
- [x] 100% de los criterios de aceptación BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de interacción Mermaid nativo validado sin errores de sintaxis y sin tags HTML.
- [x] Evidencias visuales copiadas localmente a la carpeta `assets/`.
- [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
