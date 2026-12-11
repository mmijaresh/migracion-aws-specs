---
id: HU-SIT-025
title: "Especificación Funcional: Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-28
---

# HU-SIT-025 -- Especificación Funcional: Carga Masiva: Edición Segmentada del Nombre de Nodo en Celdas

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Nombre Nodo")  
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

* **Como:** Usuario de Operaciones / Mantenimiento de Inventario con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV ultraligero conteniendo exclusivamente el identificador de celda (`Celda`) y el nuevo nombre descriptivo del nodo de red (`Nombre Nodo`), validar en memoria la existencia de la celda y el límite de longitud máxima de 127 caracteres sin restricción de caracteres especiales ni forzado de mayúsculas, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Estandarizar la nomenclatura de nodos tras renombraciones operativas, homogeneizaciones de red o traspasos de sitios sin alterar parámetros de radiofrecuencia (cero recálculo de PIRE) ni depender del nombre del sitio en Códigos Únicos, garantizando la trazabilidad y consulta ágil del nodo en la red.

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
Durante la operación continua de la red de acceso móvil, las estaciones base y nodos físicos sufren renombraciones administrativas, actualizaciones de topología o integraciones comerciales que exigen actualizar la etiqueta descriptiva ("Nombre Nodo") asociada a sus celdas. Realizar esta tarea celda por celda desde interfaces unitarias genera fricción operativa y riesgo de inconsistencias tipográficas entre sectores de un mismo nodo.

La **Opción del Asistente de Carga Masiva** ("Editar celdas: Nombre Nodo") habilita una vía ultraligera y focalizada de actualización mediante una plantilla de 2 columnas, permitiendo al operador actualizar masivamente cientos de celdas en segundos, asegurando que los parámetros electromagnéticos y lógicos permanezcan estrictamente intactos.

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Permisividad Total de Caracteres y Formato Libre (`RN-SIT-134`):**
   - El sistema no impone restricciones por expresiones regulares ni forzado de mayúsculas.
   - Admite texto libre: valores numéricos, alfabéticos, alfanuméricos, espacios y símbolos especiales (ej. comillas, barras, guiones, paréntesis, puntos).
   - El único control restrictivo de integridad es la longitud máxima de **127 caracteres**.
2. **Independencia Frente a Códigos Únicos (`RN-SIT-134`, `RN-SIT-136`):**
   - El campo `Nombre Nodo` es un valor descriptivo libre de la celda.
   - El sistema no valida ni exige coincidencia contra el nombre oficial del sitio registrado en el módulo de Códigos Únicos.
3. **Prohibición de Vaciado en Nombre Nodo (`RN-SIT-135`):**
   - Toda celda debe pertenecer o referenciar obligatoriamente a un nombre de nodo descriptivo.
   - El sistema prohíbe el envío explícito del literal `"null"` o vaciado; si se ingresa `"null"`, se emite el mensaje de error `MSG-SIT-ERR-097`.
4. **Regla de No Alteración por Campo Vacío (`RN-SIT-103`):**
   - Si la columna `Nombre Nodo` se deja en blanco o se omite para una fila en el archivo CSV, el sistema no borra ni sobreescribe el valor preexistente, preservando intacto el nombre vigente en inventario.
5. **Aislamiento Técnico Total (`RN-SIT-136`):**
   - La modificación del nombre descriptivo del nodo es puramente administrativa y de clasificación. No interviene en cálculos electromagnéticos; por ende, **no recalcula PIRE, apertura de haz ni ganancias**.

### 2.3 Matriz de Campos de la Plantilla de Entrada (2 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Comportamiento As-Is |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en inventario, se rechaza la fila con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Nombre Nodo** | Nombre Nodo | Texto libre (alfanumérico / caracteres especiales / espacios) | Opcional (si se informa, se actualiza) | Nombre descriptivo del nodo. Máximo 127 caracteres (`RN-SIT-134`, `MSG-SIT-ERR-096`). Admite cualquier combinación de texto y caracteres especiales. No valida coincidencia contra Códigos Únicos (`RN-SIT-136`). Prohibido vaciado explícito con `"null"` (`RN-SIT-135`, `MSG-SIT-ERR-097`). Si viene vacío, preserva el valor original (`RN-SIT-103`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-134` [Control Estricto de Longitud y Formato Permisivo (Nombre Nodo)]:**
  El campo `Nombre Nodo` tiene una limitante técnica de tamaño: la cadena no puede superar la longitud máxima de 127 caracteres. Admite texto libre (valores numéricos, alfabéticos, alfanuméricos, caracteres especiales y espacios) sin forzar mayúsculas ni restringir caracteres especiales, y sin exigir coincidencia contra el nombre del sitio en Códigos Únicos. Si el valor tiene 128 o más caracteres, la fila se rechaza con badge `ERROR` y mensaje `MSG-SIT-ERR-096`.
* **`RN-SIT-135` [Prohibición de Vaciado en Nombre Nodo]:**
  Toda celda debe pertenecer o referenciar a un nombre de nodo. No se permite enviar de manera explícita el valor `"null"` para vaciar el campo. Si se ingresa `"null"`, se emite `MSG-SIT-ERR-097`.
* **`RN-SIT-136` [Aislamiento Técnico (Nombre Nodo)]:**
  La modificación del nombre descriptivo del nodo no altera el sector, banda, modelo de antena, potencia ni cálculos de ingeniería (PIRE, haz, ganancia).
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave de celda informada debe existir activamente en el inventario. Si no existe o viene en blanco, la fila es catalogada como `ERROR` y se asocia al mensaje `MSG-SIT-ERR-078`.
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si la columna `Nombre Nodo` viene vacía en el archivo CSV para una celda válida, el sistema no modifica ni elimina el nombre existente en el inventario, preservando el valor anterior.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si el valor provisto en el CSV es exactamente igual al que ya posee la celda en inventario, la fila se clasifica como `SIN_CAMBIOS` y se omite del procesamiento transaccional final.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La presencia de filas erróneas no anula el proceso de carga masiva; todas las filas con badge `OK` son confirmadas y actualizadas con éxito tras la validación.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Verifica que el archivo subido sea un archivo CSV válido en UTF-8, separado por comas, con cabeceras requeridas y peso menor o igual a 10 MB.
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda actualizada mediante el asistente masivo registra el indicador de origen `"carga masiva"` y genera el evento de auditoría correspondiente con fecha, hora y usuario ejecutor.

---

## 4. Flujo de Interacción y Comportamiento del Sistema

### 4.1 Descripción del Asistente en 3 Pasos
1. **Paso 1: Importar Archivo:**
   - El usuario accede al módulo de Carga Masiva en Cell Inventory.
   - En el selector de tipo de importación, elige la opción: **"Editar celdas: Nombre Nodo"**.
   - Descarga la **"Plantilla Base"**, la cual contiene simplificadas únicamente las columnas `Celda` y `Nombre Nodo`.
   - Adjunta el archivo CSV diligenciado y presiona "Continuar".
2. **Paso 2: Verificar y Validar:**
   - La interfaz despliega la grilla de verificación de mapeo con 2 selectores: `Código Celda` y `Columna Nombre Nodo`.
   - Al pulsar "Validar", el sistema analiza en memoria cada fila sin alterar el inventario:
     - Comprueba que la celda exista en el inventario (`RN-SIT-107`).
     - Comprueba que el texto no sobrepase los 127 caracteres (`RN-SIT-134`).
     - Rechaza si se intenta enviar `"null"` (`RN-SIT-135`).
     - Detecta si no hay cambios respecto al nombre actual (`RN-SIT-105`).
   - Muestra la tabla de resultados con badges `OK` y `ERROR`.
   - Permite opcionalmente exportar la grilla de previsualización a un archivo Excel.
   - El botón "Confirmar e importar" se habilita si existe al menos una fila en estado `OK`.
3. **Paso 3: Confirmar e Importar:**
   - El usuario presiona "Confirmar e importar".
   - El sistema persiste los cambios exclusivamente para las filas válidas (`OK`).
   - Garantiza aislamiento técnico: no dispara recálculos de PIRE ni altera parámetros físicos.
   - Presenta las tarjetas de resumen: Total Procesados, Actualizados y Errores.
   - La tabla final presenta los registros con estado `ACTUALIZADO`.
   - Emite el toast de confirmación `MSG-SIT-SUC-011`.
   - Permite descargar el reporte de errores en CSV/Excel en caso de haber filas rechazadas.

### 4.2 Diagrama de Flujo Operativo (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph sub_p1 ["Paso 1: Ingesta de Archivo"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción:<br>'Editar celdas: Nombre Nodo'"]
        p1_select --> p1_download["Descargar Plantilla Base (2 columnas:<br>Celda, Nombre Nodo)"]
        p1_download --> p1_upload["Adjuntar archivo CSV diligenciado"]
        p1_upload --> p1_eval_file{"¿Archivo <= 10MB y CSV UTF-8?<br>(RN-SIT-096)"}
        p1_eval_file -- "No" --> p1_err_file["Emitir notificación de error de formato"]
        p1_eval_file -- "Sí" --> p1_next["Clic en 'Continuar'"]
    end

    subgraph sub_p2 ["Paso 2: Mapeo y Validación en Memoria"]
        p1_next --> p2_parse["Backend analiza archivo en memoria (sin persistir)"]
        p2_parse --> p2_eval_celda{"¿Celda existe en inventario?<br>(RN-SIT-107)"}
        p2_eval_celda -- "No existe" --> p2_mark_err_celda["Marcar fila: ERROR<br>(MSG-SIT-ERR-078)"]
        p2_eval_celda -- "Existe" --> p2_eval_null{"¿Valor es 'null' o vaciado explícito?<br>(RN-SIT-135)"}
        p2_eval_null -- "Es null" --> p2_mark_err_null["Marcar fila: ERROR<br>(MSG-SIT-ERR-097)"]
        p2_eval_null -- "No es null" --> p2_eval_len{"¿Longitud Nombre Nodo <= 127 car.?<br>(RN-SIT-134)"}
        p2_eval_len -- "Excede (> 127)" --> p2_mark_err_len["Marcar fila: ERROR<br>(MSG-SIT-ERR-096)"]
        p2_eval_len -- "Válido" --> p2_eval_diff{"¿Difiere del nombre actual en inventario?<br>(RN-SIT-105)"}
        p2_eval_diff -- "Idéntico" --> p2_mark_same["Clasificar: SIN_CAMBIOS (Omisión segura)"]
        p2_eval_diff -- "Difiere" --> p2_mark_ok["Marcar fila: OK (Apta para actualizar)"]
        
        p2_mark_err_celda --> p2_render_grid["Renderizar Grilla de Verificación:<br>Badges OK / ERROR y detalle funcional"]
        p2_mark_err_null --> p2_render_grid
        p2_mark_err_len --> p2_render_grid
        p2_mark_same --> p2_render_grid
        p2_mark_ok --> p2_render_grid
        
        p2_render_grid --> p2_confirm_btn{"¿Existen filas OK?<br>(RN-SIT-095)"}
        p2_confirm_btn -- "Sí" --> p2_click_confirm["Clic en 'Confirmar e importar'"]
        p2_confirm_btn -- "No" --> p2_no_data["Botón confirmar deshabilitado"]
    end

    subgraph sub_p3 ["Paso 3: Confirmación y Persistencia"]
        p2_click_confirm --> p3_tx["Actualizar nombre de nodo solo para filas OK<br>(Marca origen = 'carga masiva', RN-SIT-099)"]
        p3_tx --> p3_rf["Garantizar aislamiento electromagnético:<br>Cero recálculo de PIRE o haz (RN-SIT-136)"]
        p3_rf --> p3_kpi["Presentar Tarjetas KPI de Resumen:<br>- Total Procesados<br>- Éxitos (Actualizados)<br>- Errores (Omitidos)"]
        p3_kpi --> p3_toast["Emitir Toast de Éxito (MSG-SIT-SUC-011)"]
        p3_toast --> p3_end(["🔴 Fin: Inventario Actualizado"])
    end
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Paso 1: Configuración de la Carga
* **Componente Dropdown:** Selector "Tipo de Importación" con la opción `"Editar celdas: Nombre Nodo"`.
* **Botón de Descarga:** Enlace para obtener `plantilla_editar_nombre_nodo.csv` con cabeceras `Celda,Nombre Nodo`.
* **Área Drag & Drop:** Zona interactiva para soltar el archivo CSV con barra de progreso de carga.

### 5.2 Paso 2: Grilla de Mapeo y Verificación
* **Selectores de Mapeo:**
  - Selector 1: `Código Celda` (mapeado automáticamente a columna `Celda`).
  - Selector 2: `Columna Nombre Nodo` (mapeado a columna `Nombre Nodo`).
* **Tabla de Previsualización:**
  - Columnas: `Fila`, `Código Celda`, `Nombre Nodo`, `Estado`, `Observación Funcional`.
  - Badges visuales:
    - `OK` (Fila válida lista para actualizar).
    - `SIN CAMBIOS` (Fila con nombre idéntico al actual).
    - `ERROR` (Celda inexistente, longitud > 127 caracteres o valor "null").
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
| **ESC-SIT-025-01** | Happy Path | Celda existente con nombre de nodo descriptivo con espacios y caracteres especiales (`NODO SUR / San Borja - Sector 2 (5G)`) | Validación `OK`. Se persiste el nuevo nombre del nodo. PIRE permanece intacto. Badge final `ACTUALIZADO`. | `RN-SIT-134`, `RN-SIT-136`, `MSG-SIT-SUC-011` |
| **ESC-SIT-025-02** | Happy Path | Nombre de nodo que no coincide con el nombre de sitio en Códigos Únicos | Validación `OK`. No se emiten advertencias ni bloqueos por discrepancia de sitio (As-Is). Nombre actualizado. | `RN-SIT-134`, `RN-SIT-136` |
| **ESC-SIT-025-03** | Happy Path | Celda existente con columna `Nombre Nodo` vacía en el CSV | Validación `SIN CAMBIOS`. Preserva el nombre del nodo que ya tenía asignado en inventario. | `RN-SIT-103`, `RN-SIT-105` |
| **ESC-SIT-025-04** | Negativo | Celda existente con valor `"null"` en la columna `Nombre Nodo` | Fila rechazada con badge `ERROR`. Detalle: no se permite vaciar el nombre del nodo. Fila no persistida. | `RN-SIT-135`, `MSG-SIT-ERR-097` |
| **ESC-SIT-025-05** | Negativo | Celda existente con nombre de nodo de 128 caracteres | Fila rechazada con badge `ERROR`. Detalle: longitud excedida (máx. 127 caracteres). Fila no persistida. | `RN-SIT-134`, `MSG-SIT-ERR-096` |
| **ESC-SIT-025-06** | Negativo | Identificador de celda inexistente en inventario (`C999999999`) | Fila rechazada con badge `ERROR`. Detalle: celda no encontrada en inventario. | `RN-SIT-107`, `MSG-SIT-ERR-078` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
@HU-SIT-025 @smoke @happy_path @actualizacion_nombre_nodo
Scenario: Actualización masiva exitosa de nombre de nodo con texto libre, caracteres especiales y espacios
  Given el usuario autenticado cuenta con rol "OPERACIONES_RED" y permiso "Editar celdas"
  And la celda "C000193382" existe en base de datos con "nombre_nodo = NODO_ANTERIOR_01"
  And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Nombre Nodo"
  When sube un archivo CSV con la fila:
    | Celda       | Nombre Nodo                          |
    | C000193382 | NODO SUR / San Borja - Sector 2 (5G) |
  And avanza al Paso 2 de validación
  And hace clic en "Confirmar e importar" en el Paso 3
  Then el backend actualiza en la celda el campo nombre de nodo a "NODO SUR / San Borja - Sector 2 (5G)"
  And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-136)
  And se registra el origen como "carga masiva"
  And la grilla final muestra la celda con estado "ACTUALIZADO" y emite el toast "MSG-SIT-SUC-011"

@HU-SIT-025 @happy_path @independencia_codigos_unicos
Scenario: Permisividad de nombre de nodo sin exigir coincidencia con nombre de sitio
  Given la celda "C000193383" está asociada al sitio con nombre "ESTACION CENTRAL SUR" en Códigos Únicos
  When el usuario carga en el archivo CSV la celda "C000193383" con "Nombre Nodo = NODO_HIBRIDO_LIMA_NORTE"
  And ejecuta la validación en el Paso 2
  Then la fila es marcada con badge "OK" bajo las reglas RN-SIT-134 y RN-SIT-136
  And el sistema no emite bloqueos ni advertencias de discrepancia con el sitio
  And al confirmar en el Paso 3 se persiste exitosamente el nuevo nombre de nodo

@HU-SIT-025 @happy_path @preservacion_por_campo_vacio
Scenario: Preservación de nombre de nodo existente cuando la columna viene en blanco
  Given la celda "C000193385" existe en base de datos con "nombre_nodo = NODO_ACTIVO_VIGENTE"
  When el usuario carga en el archivo CSV la celda "C000193385" con la columna "Nombre Nodo" vacía
  And ejecuta la validación en el Paso 2
  Then el sistema clasifica la fila como "SIN_CAMBIOS" (RN-SIT-103, RN-SIT-105)
  And preserva el valor "NODO_ACTIVO_VIGENTE" sin alteración en base de datos

@HU-SIT-025 @negative @prohibicion_vaciado_con_null
Scenario: Rechazo de fila ante intento de vaciado de nombre de nodo mediante "null"
  Given la celda "C000193384" existe en base de datos
  When el usuario carga en el archivo CSV:
    | Celda       | Nombre Nodo |
    | C000193384 | null        |
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-097: Nombre Nodo: No se permite vaciar el nombre del nodo."
  And la fila no es persistida en base de datos (RN-SIT-135)

@HU-SIT-025 @negative @longitud_excedida
Scenario: Rechazo de fila ante nombre de nodo superior a 127 caracteres
  Given la celda "C000193382" existe en base de datos
  When el usuario carga en el archivo CSV un "Nombre Nodo" con 128 caracteres
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-096: Nombre Nodo: Longitud excedida (máx. 127 caracteres): {valor}"
  And la fila se excluye de la persistencia transaccional (RN-SIT-134)

@HU-SIT-025 @negative @celda_inexistente
Scenario: Rechazo de fila ante identificador de celda inexistente en inventario
  Given el identificador "C999999999" no existe en la base de datos
  When el usuario carga en el archivo CSV la celda "C999999999" con "Nombre Nodo = NODO_VALIDO"
  And avanza a la verificación del Paso 2
  Then la grilla asigna a la fila el badge "ERROR"
  And el detalle indica "MSG-SIT-ERR-078: Celda no encontrada: C999999999 no existe en inventario."
  And la fila se excluye de la persistencia transaccional (RN-SIT-107)
```

---

## 8. Evidencias Visuales y Referencias de Entrada

Las evidencias de soporte se ubican en `05_historias/HU-SIT-025/assets/`:

1. `carga_masiva_cell_inventory_1.png`: Paso 1 - Pantalla principal del asistente de importación masiva.
2. `carga_masiva_cell_inventory_2.png`: Paso 1 - Menú desplegable mostrando la opción "Editar celdas: Nombre Nodo".
3. `carga_masiva_cell_inventory_3.png`: Acceso general a catálogos descargables del sistema.
4. `carga_masiva_cell_inventory_4.png`: Paso 2 - Pantalla de verificación y mapeo de las 2 columnas (`Celda` y `Nombre Nodo`).
5. `carga_masiva_cell_inventory_5.png`: Paso 3 - Pantalla final con tarjetas KPI de resumen y confirmación de importación.

---

## 9. Dependencias y Trazabilidad Transversal

- **Historia Prerrequisito:** `HU-SIT-014` (Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos).
- **Módulo Transversal:** `usuarios` (Autenticación JWT y validación del permiso `Editar celdas`).
- **Módulo Destino:** `Cell Inventory` (Visualización del nombre de nodo en la grilla y detalle de celdas).
- **Módulo Relacionado:** `Códigos Únicos` (Sin dependencia de acoplamiento rígido de nombres).

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Regla de longitud máxima de 127 caracteres y formato permisivo formalizada (`RN-SIT-134`).
- [x] Regla de prohibición de vaciado mediante `"null"` formalizada (`RN-SIT-135`).
- [x] Independencia confirmada frente a Códigos Únicos (`RN-SIT-136`).
- [x] Aislamiento de cálculos electromagnéticos garantizado (`RN-SIT-136`).
- [x] Plantilla base de 2 columnas definida y validada.

### 10.2 Definition of Done (DoD)
- [x] 100% de escenarios BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de flujo Mermaid libre de errores de renderizado.
- [x] Visor interactivo funcional HTML generado y validado con badge `Generado`.
- [x] Trazabilidad completa con las evidencias visuales provistas.
