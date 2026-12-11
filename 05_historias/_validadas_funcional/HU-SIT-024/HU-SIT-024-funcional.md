---
id: HU-SIT-024
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-28
---

# HU-SIT-024 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Modelo de Antena y Recálculo de Parámetros de Radiación

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Modelo Antena")  
> **Microservicio Responsable:** `ms-cell-inventory`  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-28  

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

* **Como:** Usuario de Operaciones / Ingeniería de Radiofrecuencia con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero conteniendo exclusivamente el identificador de celda (`Celda`) y el nuevo modelo de antena homologado (`Modelo Antena`), validar en memoria la existencia de la celda y la pertenencia del modelo al catálogo maestro de antenas, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Gestionar modernizaciones de infraestructura radiante (*antena swap*) de manera ágil y masiva, garantizando que los parámetros derivados de radiación (amplitud de haz, ganancia de antena) y la Potencia Efectiva Irradiada (`PIRE = Potencia + G. Ant. - P. Con`) se actualicen automáticamente en backend conforme a las fichas técnicas del nuevo fabricante, sin requerir discriminación por puertos en antenas multibanda ni emitir bloqueos por discrepancia de bandas de frecuencia.

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
En los planes de optimización, modernización y expansión de cobertura celular, los operadores ejecutan frecuentemente campañas masivas de sustitución de antenas (*antena swap*). Al reemplazar físicamente una antena por un modelo más moderno o de mayor ganancia, es imperativo actualizar el inventario técnico de las celdas asociadas para reflejar las nuevas características de radiación electromagnética (ganancia, anchos de lóbulo horizontal y vertical) y recalcular la Potencia Efectiva Irradiada (PIRE).

La **Opción del Asistente de Carga Masiva** ("Editar celdas: Modelo Antena") provee un mecanismo seguro y focalizado de actualización mediante una plantilla simplificada de 2 columnas, evitando la manipulación riesgosa de la matriz completa de parámetros de la celda y garantizando la coherencia matemática de los balances de enlace en toda la red.

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Validación Estricta contra Catálogo Homologado (`RN-SIT-131`):**
   - El modelo de antena informado debe coincidir con un registro activo en el catálogo oficial de Modelos de Antena.
   - Si no coincide, la fila es rechazada con el mensaje `MSG-SIT-ERR-094`.
   - El usuario dispone en el Paso 1 de un modal "Catálogos" para descargar la lista completa de modelos vigentes.
2. **Prohibición de Vaciado en Modelo de Antena (`RN-SIT-132`):**
   - Toda celda debe tener asignado obligatoriamente un modelo físico radiante; no se tolera que una celda quede sin antena.
   - El envío explícito de `"null"` o vaciado deliberado se encuentra bloqueado y genera el mensaje de error `MSG-SIT-ERR-095`.
3. **Ausencia de Alertas por Cobertura de Banda de Frecuencia (As-Is - `RN-SIT-133`):**
   - El sistema no valida ni emite advertencias si el rango de frecuencias de operación del nuevo modelo de antena no cubre la banda de frecuencia activa de la celda.
   - El cambio de modelo procede directamente según la directiva del analista funcional.
4. **Resolución Directa de Parámetros sin Discriminación de Sub-puertos (As-Is - `RN-SIT-133`):**
   - En antenas multibanda o con múltiples puertos físicos, el sistema no exige ni valida identificadores de sub-antena o puerto específico.
   - El sistema actualiza el modelo y sus parámetros técnicos vinculados (como Ganancia de Antena - `G. Antena`), impactando directamente en la fórmula de balance de enlace PIRE.
5. **Recálculo Automático de Ingeniería RF (`RN-SIT-133`):**
   - Al modificarse el modelo de antena, el backend actualiza de forma síncrona los parámetros de haz y ganancia vinculados al modelo.
   - Recalcula de inmediato el valor de PIRE aplicando la fórmula: `PIRE = Potencia + G. Ant. - P. Con`.
6. **Regla de No Alteración por Campo Vacío (`RN-SIT-103`):**
   - Si la columna `Modelo Antena` se envía en blanco para una celda válida, el sistema omite su modificación y preserva intacto el modelo previo.

### 2.3 Matriz de Campos de la Plantilla de Entrada (2 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Comportamiento As-Is |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en inventario, se rechaza la fila con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Modelo Antena** | Modelo Antena | Selector / Catálogo Maestro | Opcional (si se informa, se actualiza) | Debe coincidir exactamente con un modelo vigente en el catálogo (`RN-SIT-131`, `MSG-SIT-ERR-094`). Prohibido vaciado con `"null"` (`RN-SIT-132`, `MSG-SIT-ERR-095`). Dispara recálculo de ganancia, haz y `PIRE = Potencia + G. Ant. - P. Con` (`RN-SIT-133`). No valida discrepancia de frecuencias contra banda ni exige sub-puertos. Si viene vacío, preserva el valor original (`RN-SIT-103`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-131` [Validación Estricta de Catálogo de Antenas]:**
  El modelo de antena informado en la carga masiva debe existir obligatoriamente como un registro activo en el catálogo maestro de antenas homologadas. Si no existe, se rechaza la fila con badge `ERROR` y mensaje `MSG-SIT-ERR-094`.
* **`RN-SIT-132` [Prohibición de Vaciado en Modelo de Antena]:**
  Toda celda debe contar operativamente con un modelo físico de radiación asignado. No se permite enviar de manera explícita el valor `"null"` para vaciar el campo. Si se ingresa `"null"`, se emite `MSG-SIT-ERR-095`.
* **`RN-SIT-133` [Recálculos Automáticos Derivados en Backend (Modelo Antena)]:**
  El cambio del modelo de antena detona obligatoriamente el recálculo y actualización de los parámetros técnicos derivados para la celda afectada (amplitud del haz horizontal/vertical, ganancia de antena y recálculo total del PIRE: `Potencia + G. Ant. - P. Con`). El sistema no emite alertas si el rango de frecuencias del nuevo modelo no cubre la banda actual de la celda (aplica el cambio directamente) ni requiere identificadores de puerto/sub-antena para antenas multibanda.
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave de celda informada debe existir activamente en el inventario. Si no existe o viene en blanco, la fila es catalogada como `ERROR` y se asocia al mensaje `MSG-SIT-ERR-078`.
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si la columna `Modelo Antena` viene vacía en el archivo CSV para una celda válida, el sistema no modifica ni elimina el modelo existente en el inventario, preservando el valor anterior.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si el modelo informado es exactamente igual al que ya posee la celda en inventario, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional y del recálculo de radiación.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La presencia de filas erróneas no anula el proceso de carga masiva; todas las filas con badge `OK` son confirmadas y actualizadas con éxito tras la validación.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Verifica que el archivo subido sea un archivo CSV válido en UTF-8, separado por comas, con cabeceras requeridas y peso menor o igual a 10 MB.
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda actualizada mediante el asistente masivo registra el indicador inmutable de origen `"carga masiva"` y genera el evento de auditoría correspondiente con fecha, hora y usuario ejecutor.

---

## 4. Flujo de Interacción y Comportamiento del Sistema

### 4.1 Descripción del Asistente en 3 Pasos
1. **Paso 1: Importar Archivo:**
   - El usuario accede al módulo de Carga Masiva en Cell Inventory.
   - En el selector de tipo de importación, elige la opción: **"Editar celdas: Modelo Antena"**.
   - Descarga la **"Plantilla Base"**, la cual contiene simplificadas únicamente las columnas `Celda` y `Modelo Antena`.
   - Si lo requiere, ingresa al modal "Catálogos" y descarga el archivo con los modelos de antena homologados vigentes.
   - Adjunta el archivo CSV diligenciado y presiona "Continuar".
2. **Paso 2: Verificar y Validar:**
   - La interfaz despliega la grilla de verificación de mapeo con 2 selectores: `Código Celda` y `Columna Modelo Antena` (acompañado de ícono que indica enlace a catálogo maestro).
   - Al presionar "Validar", el sistema analiza en memoria cada fila sin alterar el inventario:
     - Comprueba que la celda exista en el inventario (`RN-SIT-107`).
     - Comprueba que el modelo exista activamente en el catálogo maestro (`RN-SIT-131`).
     - Rechaza si se intenta enviar `"null"` (`RN-SIT-132`).
     - No aplica alertas por discrepancia de bandas de frecuencia ni exige sub-puertos (`RN-SIT-133`).
     - Detecta si no hay cambios respecto al modelo actual (`RN-SIT-105`).
   - Muestra la tabla de resultados con badges `OK` y `ERROR`.
   - Permite opcionalmente exportar la grilla de previsualización a un archivo Excel.
   - El botón "Confirmar e importar" se habilita si existe al menos una fila en estado `OK`.
3. **Paso 3: Confirmar e Importar:**
   - El usuario presiona "Confirmar e importar".
   - El sistema persiste los cambios exclusivamente para las filas válidas (`OK`).
   - El backend actualiza los parámetros técnicos vinculados (Ganancia de Antena, Amplitud de Haz) y recalcula automáticamente el `PIRE = Potencia + G. Ant. - P. Con` (`RN-SIT-133`).
   - Presenta las tarjetas de resumen: Total Procesados, Actualizados y Errores.
   - La tabla final presenta los registros con estado `ACTUALIZADO`.
   - Emite el toast de confirmación `MSG-SIT-SUC-011`.
   - Permite descargar el reporte de errores en CSV/Excel en caso de haber filas rechazadas.

### 4.2 Diagrama de Flujo Operativo (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_p1 ["Paso 1: Ingesta de Archivo y Catálogos"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción:<br>'Editar celdas: Modelo Antena'"]
        p1_select --> p1_download["Descargar Plantilla Base (2 columnas:<br>Celda, Modelo Antena)"]
        p1_select -.-> p1_catalog["Opcional: Descargar Catálogo de Modelos de Antena (modal)"]
        p1_download --> p1_upload["Adjuntar archivo CSV diligenciado"]
        p1_upload --> p1_eval_file{"¿Archivo <= 10MB y CSV UTF-8?<br>(RN-SIT-096)"}
        p1_eval_file -- "No" --> p1_err_file["Emitir notificación de error de formato"]
        p1_eval_file -- "Sí" --> p1_next["Clic en 'Continuar'"]
    end

    subgraph sub_p2 ["Paso 2: Mapeo y Validación en Memoria"]
        p1_next --> p2_parse["Backend analiza archivo en memoria (sin persistir)"]
        p2_parse --> p2_eval_celda{"¿Celda existe en inventario?<br>(RN-SIT-107)"}
        p2_eval_celda -- "No existe" --> p2_mark_err_celda["Marcar fila: ERROR<br>(MSG-SIT-ERR-078)"]
        p2_eval_celda -- "Existe" --> p2_eval_null{"¿Valor es 'null' o vaciado explícito?<br>(RN-SIT-132)"}
        p2_eval_null -- "Es null" --> p2_mark_err_null["Marcar fila: ERROR<br>(MSG-SIT-ERR-095)"]
        p2_eval_null -- "No es null" --> p2_eval_cat{"¿Modelo existe activo en catálogo?<br>(RN-SIT-131)"}
        p2_eval_cat -- "No en catálogo" --> p2_mark_err_cat["Marcar fila: ERROR<br>(MSG-SIT-ERR-094)"]
        p2_eval_cat -- "En catálogo" --> p2_eval_diff{"¿Difiere del modelo actual en inventario?<br>(RN-SIT-105)"}
        p2_eval_diff -- "Idéntico" --> p2_mark_same["Clasificar: SIN_CAMBIOS (Omisión segura)"]
        p2_eval_diff -- "Difiere" --> p2_mark_ok["Marcar fila: OK (Apta para actualizar y recalcular)"]
        
        p2_mark_err_celda --> p2_render_grid["Renderizar Grilla de Verificación:<br>Badges OK / ERROR y detalle funcional"]
        p2_mark_err_null --> p2_render_grid
        p2_mark_err_cat --> p2_render_grid
        p2_mark_same --> p2_render_grid
        p2_mark_ok --> p2_render_grid
        
        p2_render_grid --> p2_confirm_btn{"¿Existen filas OK?<br>(RN-SIT-095)"}
        p2_confirm_btn -- "Sí" --> p2_click_confirm["Clic en 'Confirmar e importar'"]
        p2_confirm_btn -- "No" --> p2_no_data["Botón confirmar deshabilitado"]
    end

    subgraph sub_p3 ["Paso 3: Confirmación, Recálculo y Persistencia"]
        p2_click_confirm --> p3_tx["Actualizar modelo de antena solo para filas OK<br>(Marca origen = 'carga masiva', RN-SIT-099)"]
        p3_tx --> p3_rf["Ejecutar recálculo de ingeniería RF:<br>- Actualizar Ganancia Antena y Anchos de Haz<br>- Recalcular PIRE = Potencia + G. Ant. - P. Con<br>(RN-SIT-133)"]
        p3_rf --> p3_kpi["Presentar Tarjetas KPI de Resumen:<br>- Total Procesados<br>- Éxitos (Actualizados)<br>- Errores (Omitidos)"]
        p3_kpi --> p3_toast["Emitir Toast de Éxito (MSG-SIT-SUC-011)"]
        p3_toast --> p3_end(["🔴 Fin: Inventario Actualizado y Radiación Recalculada"])
    end
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Paso 1: Configuración de la Carga
* **Componente Dropdown:** Selector "Tipo de Importación" con la opción `"Editar celdas: Modelo Antena"`.
* **Botón de Descarga de Plantilla:** Enlace para obtener `plantilla_editar_modelo_antena.csv` con cabeceras `Celda,Modelo Antena`.
* **Modal de Catálogos:** Botón interactivo que despliega el modal para descargar `catalogo_modelos_antena.csv`.
* **Área Drag & Drop:** Zona interactiva para soltar el archivo CSV con barra de progreso de carga.

### 5.2 Paso 2: Grilla de Mapeo y Verificación
* **Selectores de Mapeo:**
  - Selector 1: `Código Celda` (mapeado automáticamente a columna `Celda`).
  - Selector 2: `Columna Modelo Antena` (mapeado a columna `Modelo Antena`, acompañado de ícono que referencia catálogo maestro).
* **Tabla de Previsualización:**
  - Columnas: `Fila`, `Código Celda`, `Modelo Antena`, `Estado`, `Observación Funcional`.
  - Badges visuales:
    - `OK` (Fila válida lista para actualizar y recalcular PIRE).
    - `SIN CAMBIOS` (Fila con modelo idéntico al actual).
    - `ERROR` (Celda inexistente, modelo no en catálogo o valor "null").
* **Botón de Exportación:** "Exportar a Excel" para descargar la tabla con observaciones previas.

### 5.3 Paso 3: Resumen y Resultado Final
* **Tarjetas KPI:**
  - `Total Registros`: Número total de filas leídas del CSV.
  - `Celdas Actualizadas`: Filas en estado `OK` procesadas con nuevo modelo y PIRE recalculado.
  - `Registros con Error`: Filas rechazadas no persistidas.
* **Tabla de Resultados:** Grilla con registros actualizados marcados con badge `ACTUALIZADO`.
* **Descarga de Errores:** Botón "Exportar Errores" disponible si existieron rechazos.

---

## 6. Escenarios Operativos y Casos de Prueba Funcionales

| ID Escenario | Tipo de Prueba | Condición de Entrada | Comportamiento Esperado | Regla / Mensaje |
| :--- | :--- | :--- | :--- | :--- |
| **ESC-SIT-024-01** | Happy Path | Celda existente con nuevo modelo homologado en catálogo (`Huawei ATR4518R6`) | Validación `OK`. Se actualiza el modelo, ganancia (18.0 dBi) y se recalcula `PIRE = Potencia + 18.0 - Perdida`. Badge final `ACTUALIZADO`. | `RN-SIT-131`, `RN-SIT-133`, `MSG-SIT-SUC-011` |
| **ESC-SIT-024-02** | Happy Path | Celda en banda B7 (2600 MHz) con modelo de antena cuyo catálogo indica rango 800-900 MHz | Validación `OK`. No se emiten alertas por incompatibilidad de banda (As-Is). Se persiste y recalcula PIRE. | `RN-SIT-133` |
| **ESC-SIT-024-03** | Happy Path | Modelo de antena multibanda con 8 puertos sin ingresar selector de puerto | Validación `OK`. No se exige discriminación de puerto ni sub-antena (As-Is). Se actualizan parámetros integrales. | `RN-SIT-133` |
| **ESC-SIT-024-04** | Happy Path | Celda existente con columna `Modelo Antena` vacía en el CSV | Validación `SIN CAMBIOS`. Preserva el modelo de antena que ya tenía asignado en inventario. | `RN-SIT-103`, `RN-SIT-105` |
| **ESC-SIT-024-05** | Negativo | Celda existente con modelo de antena no registrado en catálogo (`ANTENA-DESCONOCIDA-999`) | Fila rechazada con badge `ERROR`. Detalle: modelo no coincide con catálogo. Fila no persistida. | `RN-SIT-131`, `MSG-SIT-ERR-094` |
| **ESC-SIT-024-06** | Negativo | Celda existente con valor `"null"` en la columna `Modelo Antena` | Fila rechazada con badge `ERROR`. Detalle: campo obligatorio, no admite nulo. | `RN-SIT-132`, `MSG-SIT-ERR-095` |
| **ESC-SIT-024-07** | Negativo | Identificador de celda inexistente en inventario (`C999999999`) | Fila rechazada con badge `ERROR`. Detalle: celda no encontrada en inventario. | `RN-SIT-107`, `MSG-SIT-ERR-078` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
@HU-SIT-024 @smoke @happy_path @actualizacion_modelo_antena_recalculo_pire
Scenario: Actualización masiva exitosa de modelo de antena con recálculo automático de PIRE
  Given el usuario autenticado cuenta con rol "INGENIERO_RF" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con:
    | modelo_antena      | Kathrein 742215 |
    | potencia           | 43.00           |
    | ganancia_antena    | 15.50           |
    | perdida_conector   | 2.50            |
    | pire               | 56.00           |
  And el modelo "Huawei ATR4518R6" existe activo en el catálogo maestro con:
    | ganancia_nominal   | 18.00           |
    | haz_horizontal     | 65.00           |
    | haz_vertical       | 6.50            |
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Modelo Antena"
  When sube un archivo CSV con la fila:
    | Celda       | Modelo Antena      |
    | C000193382 | Huawei ATR4518R6   |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la celda el modelo a "Huawei ATR4518R6"
  And actualiza la ganancia de antena a 18.00, amplitud de haz horizontal a 65.00 y vertical a 6.50
  And recalcula automáticamente el PIRE a 58.50 aplicando la fórmula "43.00 + 18.00 - 2.50" (RN-SIT-133)
  And se registra el origen como "carga masiva"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-024 @happy_path @tolerancia_cobertura_bandas
Scenario: Admisión directa de cambio de modelo de antena sin alerta por cobertura de banda
  Given la celda "C000193383" existe en inventario operando en banda "B7 (2600 MHz)"
  And el usuario carga un modelo "Andrew DB844H90E-XY" cuyo rango nominal en catálogo es "806-960 MHz"
  When ejecuta la validación en el Paso 2
  Then la fila es marcada con badge "OK" bajo la regla RN-SIT-133
  And el sistema no emite bloqueos ni advertencias de discrepancia de frecuencia (As-Is)
  And al confirmar en el Paso 3 se persiste exitosamente el nuevo modelo y se recalcula el PIRE

@HU-SIT-024 @happy_path @antena_multibanda_sin_puertos
Scenario: Procesamiento de modelo de antena multibanda sin requerimiento de sub-puerto
  Given la celda "C000193384" existe en base de datos
  And el modelo "CommScope RVV-65D-R4" es una antena multibanda con 8 puertos en el catálogo
  When el usuario carga en el archivo CSV la celda "C000193384" con dicho modelo sin especificar puerto
  And ejecuta la validación en el Paso 2 y confirma en el Paso 3
  Then la operación es procesada con éxito sin solicitar selector de puerto o sub-antena (RN-SIT-133)
  And los parámetros derivados de radiación se actualizan a nivel de la celda

@HU-SIT-024 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de modelo de antena existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "modelo_antena = Kathrein 80010677"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Modelo Antena" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "Kathrein 80010677" y el PIRE sin alteración en base de datos

@HU-SIT-024 @negative @modelo_no_en_catalogo
Scenario: Rechazo de fila ante modelo de antena no registrado en catálogo maestro
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Modelo Antena = MODELO-ANTENA-DESCONOCIDO-XYZ"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-094: Modelo Antena: El valor no coincide con nuestro catálogo, por favor verifique: MODELO-ANTENA-DESCONOCIDO-XYZ"
  And la fila se excluye de la persistencia transaccional (RN-SIT-131)

@HU-SIT-024 @negative @prohibicion_vaciado_con_null
Scenario: Rechazo de fila ante intento de vaciado de modelo de antena mediante "null"
  Given la celda "C000193384" existe en base de datos
  When el usuario carga en el archivo CSV:
    | Celda       | Modelo Antena |
    | C000193384 | null          |
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-095: Modelo Antena: El campo es obligatorio para la celda y no admite valor nulo."
  And la fila no es persistida en base de datos (RN-SIT-132)

@HU-SIT-024 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Modelo Antena = Kathrein 742215"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario."
  And la fila se excluye de la persistencia transaccional (RN-SIT-107)
```

---

## 8. Evidencias Visuales y Referencias de Entrada

Las evidencias de soporte se ubican en `05_historias/HU-SIT-024/assets/`:

1. `carga_masiva_cell_inventory_1.png`: Paso 1 - Pantalla principal del asistente de importación masiva.
2. `carga_masiva_cell_inventory_2.png`: Paso 1 - Menú desplegable mostrando la opción "Editar celdas: Modelo Antena".
3. `carga_masiva_cell_inventory_3.png`: Acceso al modal de catálogos y descarga específica del catálogo de Modelos de Antena.
4. `carga_masiva_cell_inventory_4.png`: Paso 2 - Pantalla de verificación y mapeo de las 2 columnas (`Celda` y `Modelo Antena`).
5. `carga_masiva_cell_inventory_5.png`: Paso 3 - Pantalla final con tarjetas KPI de resumen, celdas actualizadas y confirmación de importación.

---

## 9. Dependencias y Trazabilidad Transversal

- **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
- **Módulo Transversal:** `usuarios` (Autenticación JWT y validación del permiso `Editar celdas`).
- **Módulo Destino:** `Cell Inventory` (Visualización del modelo de antena y PIRE en la grilla y detalle de celdas).
- **Catálogo Maestro:** Catálogo de Modelos de Antena (gestión de especificaciones técnicas: fabricante, ganancia nominal y aperturas de haz).

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Reglas de validación contra catálogo de antenas (`RN-SIT-131`) y prohibición de vaciado (`RN-SIT-132`) formalizadas.
- [x] Regla de recálculo de radiación y balance de enlace PIRE formalizada (`RN-SIT-133`).
- [x] Comportamientos As-Is (sin alertas por cobertura de frecuencia y sin discriminación de puertos) aprobados por el analista funcional.
- [x] Regla de preservación por campo vacío aprobada (`RN-SIT-103`).
- [x] Plantilla base de 2 columnas definida y validada.

### 10.2 Definition of Done (DoD)
- [x] 100% de escenarios BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de flujo Mermaid libre de errores de renderizado.
- [x] Visor interactivo funcional HTML generado y validado con badge `Generado`.
- [x] Trazabilidad completa con las evidencias visuales provistas.
