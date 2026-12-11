---
id: HU-SIT-023
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Código de Cruce en Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-28
---

# HU-SIT-023 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Código de Cruce en Celdas

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Código de cruce")  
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

* **Como:** Usuario de Operaciones de Red / Planificación de Red con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero conteniendo exclusivamente el identificador de celda (`Celda`) y su clave externa de enlace (`Codigo Cruce`), validar en memoria la existencia de la celda y la longitud máxima de 31 caracteres sin restricciones de formato ni unicidad, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Garantizar la correlación y trazabilidad entre las celdas del inventario y los sistemas corporativos externos o legados (ERP, OSS, proyectos de despliegue) de manera ágil y masiva, admitiendo el vaciado explícito mediante `"null"`, preservando valores cuando la columna viene vacía y aislando por completo las variables de radiofrecuencia (cero recálculo de PIRE).

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
En la operación diaria de la red celular, las celdas se vinculan frecuentemente a iniciativas comerciales, proyectos de modernización de infraestructura y cruces contables o de despliegue que residen en sistemas externos. Para mantener sincronizados estos sistemas satélites con el inventario corporativo, el operador requiere asociar o actualizar un identificador alfanumérico denominado "Código de Cruce".

La **Opción 9 del Asistente de Carga Masiva** ("Editar celdas: Código de cruce") ofrece una vía ultraligera y focalizada de actualización mediante una plantilla de solo 2 columnas, evitando manipular la matriz completa de atributos electromagnéticos y asegurando que las variables de radiofrecuencia permanezcan intactas.

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Permisividad Total de Formato y Caracteres (`RN-SIT-129`):**
   - El sistema no impone restricciones por expresiones regulares, prefijos fijos ni forzado a mayúsculas.
   - Admite valores numéricos, alfabéticos, alfanuméricos, espacios y símbolos especiales (ej. `/`, `-`, `#`, `_`, `.`).
   - El único control restrictivo es la longitud máxima de **31 caracteres**.
2. **Sin Restricción de Unicidad entre Celdas (`RN-SIT-129`, `RN-SIT-130`):**
   - El código de cruce actúa como identificador de integración referencial, no como clave primaria ni índice único.
   - Múltiples celdas (pertenecientes al mismo nodo, sitio o a distintos proyectos) pueden compartir exactamente el mismo código de cruce sin generar alertas ni bloqueos.
3. **Mecanismo de Vaciado Explícito (`RN-SIT-104`):**
   - Para limpiar o desvincular un código de cruce previamente asignado a una celda, el usuario debe ingresar explícitamente el valor literal `"null"`.
4. **Regla de No Alteración por Campo Vacío (`RN-SIT-103`):**
   - Si la columna `Codigo Cruce` se deja en blanco o se omite para una fila, el sistema no borra ni sobreescribe el valor preexistente, preservando intacta la información en inventario.
5. **Independencia Operacional Total (`RN-SIT-130`):**
   - El código de cruce es puramente administrativo y referencial. No interviene en cálculos electromagnéticos; por ende, **no recalcula PIRE, apertura de haz ni ganancias**.

### 2.3 Matriz de Campos de la Plantilla de Entrada (2 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Comportamiento As-Is |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en inventario, se rechaza la fila con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Codigo Cruce** | Código Cruce | Texto libre (alfanumérico / especiales / espacios) | Opcional (si se informa, se actualiza) | Clave referencial externa. Máximo 31 caracteres (`RN-SIT-129`, `MSG-SIT-ERR-093`). Admite duplicados entre celdas (`RN-SIT-130`). Admite vaciado explícito con `"null"` (`RN-SIT-104`). Si viene vacío, preserva el valor original (`RN-SIT-103`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-129` [Control Estricto de Longitud de Cadena y Permisividad de Formato (Código Cruce)]:**
  El campo `Codigo Cruce` tiene una longitud máxima permitida de 31 caracteres. Admite cualquier valor numérico, alfabético, caracteres especiales y espacios sin restricción de formato ni exigencia de unicidad entre celdas. Si la longitud supera 31 caracteres, la fila se clasifica como inválida y se notifica con `MSG-SIT-ERR-093`.
* **`RN-SIT-130` [Independencia Funcional de Código de Cruce]:**
  La modificación o vaciado del código de cruce tiene cero impacto técnico. Su uso es estrictamente administrativo y referencial para integración con sistemas satélites; no altera potencias, ganancias, tilts ni frecuencias, y no dispara recálculos de PIRE.
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave de celda informada debe existir activamente en el inventario. Si no existe o viene en blanco, la fila es catalogada como `ERROR` y se asocia al mensaje `MSG-SIT-ERR-078`.
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si la columna `Codigo Cruce` viene vacía en el archivo CSV para una celda válida, el sistema no modifica ni elimina el código de cruce existente en el inventario.
* **`RN-SIT-104` [Regla de Vaciado Explícito]:**
  El sistema reconoce la cadena `"null"` (en minúsculas o mayúsculas) en la columna `Codigo Cruce` como una instrucción explícita de vaciado, dejando el campo sin valor asignado en el inventario.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si el valor provisto en el CSV es exactamente igual al que ya posee la celda, la fila se clasifica como `SIN_CAMBIOS` y se omite del procesamiento transaccional final.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La presencia de filas erróneas no anula el proceso de carga masiva; todas las filas con badge `OK` son confirmadas y actualizadas con éxito.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Verifica que el archivo subido sea un archivo CSV válido en UTF-8 y no supere el límite de 10 MB.
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda actualizada mediante el asistente masivo registra el indicador de origen `"carga masiva"` y genera el evento de auditoría correspondiente con fecha, hora y usuario ejecutor.

---

## 4. Flujo de Interacción y Comportamiento del Sistema

### 4.1 Descripción del Asistente en 3 Pasos
1. **Paso 1: Importar Archivo:**
   - El usuario accede al módulo de Carga Masiva en Cell Inventory.
   - En el selector de tipo de importación, elige la opción: **"Editar celdas: Código de cruce"**.
   - Descarga la **"Plantilla Base"**, la cual contiene únicamente las columnas `Celda` y `Codigo Cruce`.
   - Adjunta el archivo CSV diligenciado y presiona "Continuar".
2. **Paso 2: Verificar y Validar:**
   - La interfaz despliega la grilla de verificación de mapeo con 2 selectores: `Código Celda` y `Columna Código Cruce`.
   - Al pulsar "Validar", el sistema analiza en memoria cada fila sin alterar el inventario:
     - Comprueba que la celda exista en el inventario (`RN-SIT-107`).
     - Comprueba que el texto no sobrepase los 31 caracteres (`RN-SIT-129`).
     - Detecta si el valor es `"null"` para marcar la acción de vaciado (`RN-SIT-104`).
     - Detecta si no hay cambios respecto al valor actual (`RN-SIT-105`).
   - Muestra la tabla de resultados con badges `OK` y `ERROR`.
   - Permite opcionalmente exportar la grilla de previsualización a un archivo Excel.
   - El botón "Confirmar e importar" se habilita si existe al menos una fila en estado `OK`.
3. **Paso 3: Confirmar e Importar:**
   - El usuario presiona "Confirmar e importar".
   - El sistema persiste los cambios exclusivamente para las filas válidas (`OK`).
   - Presenta las tarjetas de resumen: Total Procesados, Actualizados y Errores.
   - La tabla final presenta los registros con estado `ACTUALIZADO`.
   - Emite el toast de confirmación `MSG-SIT-SUC-011`.
   - Permite descargar el reporte de errores en CSV/Excel en caso de haber filas rechazadas.

### 4.2 Diagrama de Flujo Operativo (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_p1 ["Paso 1: Ingesta de Archivo"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción:<br>'Editar celdas: Código de cruce'"]
        p1_select --> p1_download["Descargar Plantilla Base (2 columnas:<br>Celda, Codigo Cruce)"]
        p1_download --> p1_upload["Adjuntar archivo CSV diligenciado"]
        p1_upload --> p1_eval_file{"¿Archivo <= 10MB y CSV UTF-8?<br>(RN-SIT-096)"}
        p1_eval_file -- "No" --> p1_err_file["Emitir notificación de error de formato"]
        p1_eval_file -- "Sí" --> p1_next["Clic en 'Continuar'"]
    end

    subgraph sub_p2 ["Paso 2: Mapeo y Validación en Memoria"]
        p1_next --> p2_parse["Backend analiza archivo en memoria (sin persistir)"]
        p2_parse --> p2_eval_celda{"¿Celda existe en inventario?<br>(RN-SIT-107)"}
        p2_eval_celda -- "No existe" --> p2_mark_err_celda["Marcar fila: ERROR<br>(MSG-SIT-ERR-078)"]
        p2_eval_celda -- "Existe" --> p2_eval_len{"¿Longitud Codigo Cruce <= 31 car.?<br>(RN-SIT-129)"}
        p2_eval_len -- "Excede (> 31)" --> p2_mark_err_len["Marcar fila: ERROR<br>(MSG-SIT-ERR-093)"]
        p2_eval_len -- "Válido" --> p2_eval_diff{"¿Difiere del valor actual en inventario?<br>(RN-SIT-105)"}
        p2_eval_diff -- "Idéntico" --> p2_mark_same["Clasificar: SIN_CAMBIOS (Omisión segura)"]
        p2_eval_diff -- "Difiere / null" --> p2_mark_ok["Marcar fila: OK (Apta para actualizar)"]
        
        p2_mark_err_celda --> p2_render_grid["Renderizar Grilla de Verificación:<br>Badges OK / ERROR y detalle funcional"]
        p2_mark_err_len --> p2_render_grid
        p2_mark_same --> p2_render_grid
        p2_mark_ok --> p2_render_grid
        
        p2_render_grid --> p2_confirm_btn{"¿Existen filas OK?<br>(RN-SIT-095)"}
        p2_confirm_btn -- "Sí" --> p2_click_confirm["Clic en 'Confirmar e importar'"]
        p2_confirm_btn -- "No" --> p2_no_data["Botón confirmar deshabilitado"]
    end

    subgraph sub_p3 ["Paso 3: Confirmación y Persistencia"]
        p2_click_confirm --> p3_tx["Actualizar código de cruce solo para filas OK<br>(Marca origen = 'carga masiva', RN-SIT-099)"]
        p3_tx --> p3_rf["Garantizar aislamiento electromagnético:<br>Cero recálculo de PIRE o haz (RN-SIT-130)"]
        p3_rf --> p3_kpi["Presentar Tarjetas KPI de Resumen:<br>- Total Procesados<br>- Éxitos (Actualizados)<br>- Errores (Omitidos)"]
        p3_kpi --> p3_toast["Emitir Toast de Éxito (MSG-SIT-SUC-011)"]
        p3_toast --> p3_end(["🔴 Fin: Inventario Actualizado"])
    end
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Paso 1: Configuración de la Carga
* **Componente Dropdown:** Selector "Tipo de Importación" con la opción `"Editar celdas: Código de cruce"`.
* **Botón de Descarga:** Enlace para obtener `plantilla_editar_codigo_cruce.csv` con cabecera `Celda,Codigo Cruce`.
* **Área Drag & Drop:** Zona interactiva para soltar el archivo CSV con barra de progreso de carga.

### 5.2 Paso 2: Grilla de Mapeo y Verificación
* **Selectores de Mapeo:**
  - Selector 1: `Código Celda` (mapeado automáticamente a columna `Celda`).
  - Selector 2: `Columna Código Cruce` (mapeado a columna `Codigo Cruce`).
* **Tabla de Previsualización:**
  - Columnas: `Fila`, `Código Celda`, `Código Cruce`, `Estado`, `Observación Funcional`.
  - Badges visuales:
    - `OK` (Fila válida lista para actualizar).
    - `SIN CAMBIOS` (Fila con valor idéntico al actual).
    - `ERROR` (Celda inexistente o longitud > 31 caracteres).
* **Botón de Exportación:** "Exportar a Excel" para descargar la tabla con observaciones.

### 5.3 Paso 3: Resumen y Resultado Final
* **Tarjetas KPI:**
  - `Total Registros`: Número total de filas leídas del CSV.
  - `Celdas Actualizadas`: Filas en estado `OK` procesadas.
  - `Registros con Error`: Filas rechazadas no persistidas.
* **Tabla de Resultados:** Grilla con registros actualizados marcados con badge `ACTUALIZADO`.
* **Descarga de Errores:** Botón "Exportar Errores" disponible si existieron rechazos.

---

## 6. Escenarios Operativos y Casos de Prueba Funcionales

| ID Escenario | Tipo de Prueba | Condición de Entrada | Comportamiento Esperado | Regla / Mensaje |
| :--- | :--- | :--- | :--- | :--- |
| **ESC-SIT-023-01** | Happy Path | Celda existente con código de cruce alfanumérico con espacios y símbolos (`PRJ-2026/LIMA SUR #5`, 20 car.) | Validación `OK`. Se persiste el nuevo código de cruce. PIRE permanece intacto. Badge final `ACTUALIZADO`. | `RN-SIT-129`, `RN-SIT-130`, `MSG-SIT-SUC-011` |
| **ESC-SIT-023-02** | Happy Path | Dos celdas distintas asignadas con el mismo código de cruce (`COMPARTIDO-01`) | Validación `OK` para ambas. No se emite alerta de duplicidad. Ambas celdas actualizadas. | `RN-SIT-129`, `RN-SIT-130` |
| **ESC-SIT-023-03** | Happy Path | Celda existente con código de cruce `"null"` | Validación `OK`. El campo código de cruce se limpia (queda vacío) en el inventario. | `RN-SIT-104` |
| **ESC-SIT-023-04** | Happy Path | Celda existente con columna `Codigo Cruce` vacía en el CSV | Validación `SIN CAMBIOS`. Preserva el código de cruce que ya tenía asignado en inventario. | `RN-SIT-103`, `RN-SIT-105` |
| **ESC-SIT-023-05** | Negativo | Celda existente con código de cruce de 32 caracteres | Fila rechazada con badge `ERROR`. Detalle: longitud excedida (máx. 31 caracteres). Fila no persistida. | `RN-SIT-129`, `MSG-SIT-ERR-093` |
| **ESC-SIT-023-06** | Negativo | Identificador de celda inexistente en inventario (`C999999999`) | Fila rechazada con badge `ERROR`. Detalle: celda no encontrada en inventario. | `RN-SIT-107`, `MSG-SIT-ERR-078` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
@HU-SIT-023 @smoke @happy_path @actualizacion_codigo_cruce
Scenario: Actualización masiva exitosa de código de cruce con caracteres alfanuméricos y espacios
  Given el usuario autenticado cuenta con rol "PLANIFICADOR_RED" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con "codigo_cruce = CRUCE-OLD-01"
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Código de cruce"
  When sube un archivo CSV con la fila:
    | Celda       | Codigo Cruce         |
    | C000193382 | PRJ-2026/LIMA SUR #5 |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "codigo_cruce" a "PRJ-2026/LIMA SUR #5"
  And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-130)
  And se registra "origen = 'carga masiva'" en la tabla "celdas"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-023 @happy_path @no_unicidad_codigo_cruce
Scenario: Permisividad de código de cruce duplicado entre múltiples celdas
  Given las celdas "C000193382" y "C000193383" existen en el inventario
  When el usuario carga en el archivo CSV el mismo "Codigo Cruce = PROYECTO-COMPARTIDO-2026" para ambas celdas
  And ejecuta la validación en el Paso 2
  Then ambas filas son marcadas con badge "OK" bajo las reglas RN-SIT-129 y RN-SIT-130
  And el sistema no emite bloqueos ni alertas de duplicidad
  And al confirmar en el Paso 3 se persisten exitosamente ambas celdas con dicho código de cruce

@HU-SIT-023 @happy_path @vaciado_explicito_con_null
Scenario: Vaciado exitoso de código de cruce mediante el literal "null"
  Given la celda "C000193384" existe en base de datos con "codigo_cruce = ANTERIOR_99"
  When el usuario carga en el archivo CSV:
    | Celda       | Codigo Cruce |
    | C000193384 | null         |
  And ejecuta la validación en el Paso 2 y confirma en el Paso 3
  Then el backend actualiza en la tabla "celdas" el campo "codigo_cruce" a NULL (RN-SIT-104)
  And la grilla final muestra el estado "ACTUALIZADO"

@HU-SIT-023 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de código de cruce existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "codigo_cruce = CRUCE_VIGENTE"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Codigo Cruce" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "CRUCE_VIGENTE" sin alteración en base de datos

@HU-SIT-023 @negative @longitud_excedida
Scenario: Rechazo de fila ante código de cruce superior a 31 caracteres
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Codigo Cruce = CADENA-EXTREMADAMENTE-LARGA-CON-MAS-DE-31-CARACTERES"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-093: Código Cruce: Longitud excedida (máx. 31 caracteres): CADENA-EXTREMADAMENTE-LARGA-CON-MAS-DE-31-CARACTERES"
  And la fila se excluye de la persistencia transaccional

@HU-SIT-023 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Codigo Cruce = CRUCE-VALIDO"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda: Identificador no encontrado en inventario: C999999999"
  And la fila se excluye de la persistencia transaccional
```

---

## 8. Evidencias Visuales y Referencias de Entrada

Las evidencias de soporte se ubican en `05_historias/HU-SIT-023/assets/`:

1. `carga_masiva_cell_inventory_1.png`: Paso 1 - Pantalla principal del asistente de importación masiva.
2. `carga_masiva_cell_inventory_2.png`: Paso 1 - Menú desplegable mostrando la opción "Editar celdas: Código de cruce".
3. `carga_masiva_cell_inventory_3.png`: Acceso general a catálogos descargables del sistema.
4. `carga_masiva_cell_inventory_4.png`: Paso 2 - Pantalla de verificación y mapeo de las 2 columnas (`Celda` y `Codigo Cruce`).
5. `carga_masiva_cell_inventory_5.png`: Paso 3 - Pantalla final con tarjetas KPI de resumen y confirmación de importación.

---

## 9. Dependencias y Trazabilidad Transversal

- **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
- **Módulo Transversal:** `usuarios` (Autenticación JWT y validación del permiso `Editar celdas`).
- **Módulo Destino:** `Cell Inventory` (Visualización del código de cruce en la grilla y detalle de celdas).
- **Sistemas Externos Vinculados:** OSS / ERP / Gestores de Proyectos que consumen la correlación del código de cruce.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Regla de longitud máxima de 31 caracteres y permisividad de formato formalizada (`RN-SIT-129`).
- [x] Ausencia de restricción de unicidad documentada y aprobada por el analista funcional (`RN-SIT-130`).
- [x] Reglas de vaciado explícito mediante `"null"` y preservación por blanco formalizadas (`RN-SIT-103`, `RN-SIT-104`).
- [x] Aislamiento de cálculos electromagnéticos garantizado (`RN-SIT-130`).
- [x] Plantilla base de 2 columnas definida y validada.

### 10.2 Definition of Done (DoD)
- [x] 100% de escenarios BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de flujo Mermaid libre de errores de renderizado.
- [x] Visor interactivo funcional HTML generado y validado con badge `Generado`.
- [x] Trazabilidad completa con las evidencias visuales provistas.
