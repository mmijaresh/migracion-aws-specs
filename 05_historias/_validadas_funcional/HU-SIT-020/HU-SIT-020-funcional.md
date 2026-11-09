---
id: HU-SIT-020
title: "Especificación Funcional: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-020 -- Especificación Funcional: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Modelo Jumper y Longitud Jumper")  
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

* **Como:** Usuario de Operaciones de Red e Infraestructura Pasiva con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), el modelo homologado de cableado jumper (`Modelo Jumper`) y su extensión física (`Longitud Jumper`), validar la correspondencia contra el catálogo oficial y tolerancias técnicas en memoria, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Garantizar la actualización precisa del inventario de cableado coaxial/RF tras adecuaciones en torre, sustituciones o mantenimiento preventivo, evitando la modificación inadvertida de otros atributos de celda, asegurando la aplicación de la política de redondeo al entero más cercano (>= 0.5 hacia arriba, < 0.5 hacia abajo), admitiendo distancias de hasta 9999.99 metros (As-Is) y sin detonar recálculos innecesarios de PIRE ni afectar potencias o modelos de antena.

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
Durante las fases de mantenimiento correctivo, modernización tecnológica de radiobases (Swap) o reordenamiento de cableado en torre (rigging), el equipo de infraestructura pasiva sustituye tramos de cableado coaxial flexible (jumpers) que conectan las unidades de radio remotas (RRU) con las antenas del sector.

La **Opción 6 del Asistente de Carga Masiva** ("Editar celdas: Modelo Jumper y Longitud Jumper") permite la actualización ágil y focalizada de este bloque de equipamiento mediante una plantilla de solo 3 columnas, aislando completamente las variables electromagnéticas, potencias y frecuencias de la celda.

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Unidad Estándar en Metros y Política de Redondeo (`RN-SIT-120`, `RN-SIT-232`):**
   - La longitud del jumper se gestiona en **metros**.
   - El sistema admite valores con decimales en el archivo CSV y efectúa automáticamente un redondeo numérico estándar hacia el entero más cercano:
     * Si la parte decimal es mayor o igual a `0.5`, redondea hacia arriba (ejemplo: `3.5 m` -> `4 m`, `5.7 m` -> `6 m`).
     * Si la parte decimal es menor a `0.5`, redondea hacia abajo (ejemplo: `3.2 m` -> `3 m`, `10.4 m` -> `10 m`).
2. **Límite Técnico Máximo y Ausencia de Advertencias de Distancia (`RN-SIT-120`, `RN-SIT-232`):**
   - El sistema valida que la longitud no supere el límite máximo de **`9999.99`** metros.
   - No se emiten advertencias operacionales, bloqueos ni sugerencias restrictivas si la distancia supera 30 metros, aceptándose cualquier valor numérico válido hasta 9999.99 metros.
   - Valores superiores a 9999.99 conllevan al rechazo de la fila con `MSG-SIT-ERR-075`.
3. **Validación Estricta contra Catálogo Maestro (`RN-SIT-119`):**
   - El campo `Modelo Jumper` debe coincidir exactamente con una entrada activa en el catálogo oficial descargable desde el modal de catálogos (`MSG-SIT-ERR-087`).
4. **Aislamiento Técnico de Radiofrecuencia (`RN-SIT-121`):**
   - La actualización de modelo y longitud de jumper no altera la potencia, bandas, tilts, azimut ni modelos de antena de la celda; por ende, **no dispara recálculos** de PIRE, ganancia ni apertura de haz.

### 2.3 Matriz de Campos de la Plantilla de Entrada (3 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Límites Técnicos |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en BD, rechaza la fila con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Modelo Jumper** | Modelo Jumper | Selector / Catálogo | Opcional | Debe coincidir exactamente con un modelo activo en el catálogo maestro (`RN-SIT-119`, `MSG-SIT-ERR-087`). Si viene en blanco o `"null"`, preserva el valor original en BD (`RN-SIT-103`, `RN-SIT-104`). |
| **Longitud Jumper** | Longitud Jumper (m) | Numérico (decimal / entero) | Opcional | Expresado en metros. Valida números positivos hasta `9999.99` m (`RN-SIT-120`, `RN-SIT-232`, `MSG-SIT-ERR-075`). Si incluye decimales, aplica redondeo (>= 0.5 arriba, < 0.5 abajo). Si viene en blanco, preserva dato anterior (`RN-SIT-103`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-119` [Validación Estricta de Catálogo de Jumpers]:**
  El valor provisto para `Modelo Jumper` debe existir de forma exacta y activa en el catálogo maestro de jumpers de `Sites Inventory`. En caso contrario, la fila es rechazada con badge `ERROR` y mensaje `MSG-SIT-ERR-087`.
* **`RN-SIT-120` [Validación de Unidad, Rango Máximo y Redondeo para Longitud de Jumper]:**
  - Unidad de medida oficial: **metros**.
  - Rango permitido: $[0.00 \dots 9999.99]$. Valores mayores a 9999.99 son rechazados con `MSG-SIT-ERR-075`.
  - Transformación por redondeo: decimales $>= 0.5$ redondean hacia arriba al entero superior; decimales $< 0.5$ redondean hacia abajo al entero inferior.
* **`RN-SIT-121` [Independencia de Parámetros de Radiofrecuencia (Jumpers)]:**
  La actualización de jumpers no afecta potencias, modelos de antena ni pérdidas de conector; por ende, no dispara recálculos automáticos sobre la ecuación de PIRE ni altera ganancia o haz.
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave `codigo_celda` debe existir previamente en el inventario. Si no existe, la fila es catalogada como `ERROR` (`MSG-SIT-ERR-078`).
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si alguna de las columnas editables se recibe en blanco en el CSV, el sistema omite su actualización y preserva intacto el valor vigente en la base de datos.
* **`RN-SIT-104` [Política de No Vaciado de Atributos por "null"]:**
  No se admite vaciar el modelo de jumper mediante el literal `"null"` o cadenas vacías; se preserva el valor preexistente en BD.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si los valores de una fila (tras el redondeo de la longitud) coinciden con los registrados en la base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* **`RN-SIT-232` [Unidad en Metros, Límite Máximo y Política de Redondeo (As-Is)]:**
  Establece formalmente que la longitud se evalúa en metros, no emite advertencias para longitudes superiores a 30 metros hasta el límite de 9999.99 m, y ejecuta redondeo al entero más cercano.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La existencia de filas rechazadas con badge `ERROR` no anula el proceso; el usuario puede proceder y confirmar la importación de las filas íntegras con badge `OK`.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Bloquea caracteres no numéricos en la longitud o valores negativos.
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

### 3.1 Catálogo Oficial de Mensajes

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Causa Raíz / Activación |
| :--- | :--- | :---: | :--- |
| **`MSG-SIT-SUC-011`** | `Archivo procesado con éxito.` | Éxito | Persistencia confirmada en el Paso 3. |
| **`MSG-SIT-ERR-078`** | `Celda no existe en el sistema.` | Error | El código de celda informado no existe en inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-087`** | `Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error | Modelo de jumper no homologado en catálogo maestro (`RN-SIT-119`). |
| **`MSG-SIT-ERR-075`** | `Valor fuera de rango permitido: 9999.99` | Error | La longitud ingresada supera el límite máximo de 9999.99 metros (`RN-SIT-120`, `RN-SIT-232`). |
| **`MSG-SIT-ERR-076`** | `Formato de dato no válido. Se esperaba un valor numérico.` | Error | Longitud contiene caracteres alfabéticos o símbolos (`RN-SIT-096`). |
| **`MSG-SIT-ERR-003`** | `Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar celdas'.` | Error | Falla en verificación RBAC. |

---

## 4. Flujo de Interacción y Comportamiento del Sistema

El flujo funcional hereda el estándar en 3 pasos del módulo de importación masiva:

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Ingesta de Archivo"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción: 'Editar celdas: Modelo Jumper y Longitud Jumper'"]
        p1_select --> p1_download{"¿Requiere insumos?"}
        p1_download -- "Plantilla Base" --> p1_tpl["Descargar plantilla CSV (3 columnas)"]
        p1_download -- "Catálogo Oficial" --> p1_cat["Descargar catálogo oficial Modelo Jumper"]
        p1_download -- "Ya posee archivo" --> p1_upload["Arrastrar o adjuntar archivo CSV"]
        p1_tpl --> p1_upload
        p1_cat --> p1_upload
        p1_upload --> p1_validate_file{"¿Archivo CSV <= 10MB y cabecera válida?"}
        p1_validate_file -- "No" --> p1_err_file["Mostrar Toast Error de Archivo"]
        p1_validate_file -- "Sí" --> p1_next["Clic en 'Siguiente'"]
    end

    subgraph Paso2 ["Paso 2: Verificación y Validación en Memoria"]
        p1_next --> p2_parse["Backend parsea las 3 columnas del archivo"]
        p2_parse --> p2_check_cell{"¿Celda existe en inventario? (RN-SIT-107)"}
        p2_check_cell -- "No" --> p2_err_cell["Badge ERROR: Celda no existe (MSG-SIT-ERR-078)"]
        p2_check_cell -- "Sí" --> p2_check_model{"¿Modelo Jumper en catálogo? (RN-SIT-119)"}
        p2_check_model -- "No coincide" --> p2_err_model["Badge ERROR: No coincide catálogo (MSG-SIT-ERR-087)"]
        p2_check_model -- "Válido o Blanco" --> p2_check_len{"¿Longitud <= 9999.99 m? (RN-SIT-120, RN-SIT-232)"}
        p2_check_len -- "Supera límite" --> p2_err_len["Badge ERROR: Fuera de rango (MSG-SIT-ERR-075)"]
        p2_check_len -- "Dentro de rango" --> p2_rounding["Aplicar política de redondeo al entero más cercano (>= 0.5 arriba, < 0.5 abajo)"]
        p2_rounding --> p2_check_delta{"¿Valores difieren de los vigentes en BD? (RN-SIT-105)"}
        p2_check_delta -- "Sin deltas" --> p2_status_nochg["Badge SIN_CAMBIOS: Valores idénticos"]
        p2_check_delta -- "Con deltas" --> p2_status_ok["Badge OK: Listo para persistir (Aislamiento RF RN-SIT-121)"]

        p2_err_cell --> p2_render["Renderizar Grilla de Previsualización"]
        p2_err_model --> p2_render
        p2_err_len --> p2_render
        p2_status_nochg --> p2_render
        p2_status_ok --> p2_render

        p2_render --> p2_export_pre{"¿Desea exportar resultados?"}
        p2_export_pre -- "Sí" --> p2_do_export["Descargar Excel de previsualización"]
        p2_export_pre -- "No" --> p2_click_confirm["Clic en 'Confirmar e importar' (RN-SIT-095)"]
        p2_do_export --> p2_click_confirm
    end

    subgraph Paso3 ["Paso 3: Confirmación y Persistencia"]
        p2_click_confirm --> p3_filter["Filtrar exclusivamente filas con badge OK"]
        p3_filter --> p3_tx["Persistir cambios en BD en tabla antenas_celda (Registrar origen = 'carga masiva' RN-SIT-099)"]
        p3_kafka --> p3_kpi["Presentar Resumen Final KPI: Total, Actualizados, Omitidos"]
        p3_tx --> p3_kafka["Publicar evento en Kafka MSK: batch.processed.v1"]
        p3_kpi --> p3_toast["Emitir Toast de Éxito: MSG-SIT-SUC-011"]
        p3_toast --> p3_eval_err{"¿Hubo registros erróneos?"}
        p3_eval_err -- "Sí" --> p3_download_err["Botón 'Exportar Errores' habilitado"]
        p3_eval_err -- "No" --> p3_end(["🔴 Fin del Proceso"])
        p3_download_err --> p3_end
    end
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Paso 1: Selección y Descarga de Insumos
* **Selector de Operación:** Menú desplegable con la opción seleccionada: `"Editar celdas: Modelo Jumper y Longitud Jumper"`.
* **Botón "Descargar Plantilla Base":** Descarga un archivo CSV limpio con la cabecera:  
  `Celda,Modelo Jumper,Longitud Jumper`
* **Botón "Catálogos":** Abre el modal flotante que permite descargar directamente el catálogo oficial de **Modelo Jumper**.
* **Área de Carga:** Zona Drag & Drop con límite de 10 MB para archivos `.csv`.

### 5.2 Paso 2: Grilla de Mapeo y Previsualización
* **Mapeo de Columnas:** 3 selectores dinámicos correspondientes a `Código Celda`, `Modelo Jumper` (marcado visualmente con icono de catálogo) y `Longitud Jumper`.
* **Grilla de Resultados:** Tabla con paginación, filtros por estado y badges de color:
  * Badge verde `OK`: Fila válida lista para persistir. Muestra el valor de longitud post-redondeo.
  * Badge rojo `ERROR`: Fila rechazada con motivo exacto (ej. `"Modelo Jumper: El valor no coincide con nuestro catálogo..."` o `"Valor fuera de rango permitido: 9999.99"`).
  * Badge gris `SIN_CAMBIOS`: Celda cuyos valores informados son idénticos a los vigentes en base de datos.
* **Acciones:** Botón "Exportar a Excel" y botón "Confirmar e importar" (habilitado incluso si existen filas con error, según `RN-SIT-095`).

### 5.3 Paso 3: Resumen y Persistencia Final
* **Tarjetas KPI:**
  * Total de Registros Evaluados
  * Registros Actualizados Exitosamente (badge verde `ACTUALIZADO`)
  * Registros Omitidos por Error o Sin Cambios
* **Botón "Exportar Errores":** Descarga el archivo Excel detallando las celdas que no pudieron actualizarse y su motivo de rechazo.
* **Toast Corporativo:** Presentación superior derecha con `MSG-SIT-SUC-011`.

---

## 6. Escenarios Operativos y Casos de Prueba Funcionales

| ID Caso | Descripción del Escenario | Celda | Modelo Jumper | Longitud Ingresada | Resultado Esperado | Badge | Regla Aplicada |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **CP-01** | Actualización exitosa estándar | `C000193382` | `1/2 Superflexible` | `5` | Pasa validación. Persiste modelo y 5 m. | `OK` | `RN-SIT-119`, `RN-SIT-120` |
| **CP-02** | Redondeo decimal hacia arriba (>= 0.5) | `C000193383` | `7/8 Foam Dielectric` | `3.5` | Redondea a 4 metros. Persiste longitud = 4. | `OK` | `RN-SIT-120`, `RN-SIT-232` |
| **CP-03** | Redondeo decimal hacia abajo (< 0.5) | `C000193384` | `1/2 Superflexible` | `3.2` | Redondea a 3 metros. Persiste longitud = 3. | `OK` | `RN-SIT-120`, `RN-SIT-232` |
| **CP-04** | Longitud técnica superior a 30 m | `C000193385` | `1/2 Superflexible` | `150.0` | Acepta valor sin advertencias. Persiste 150 m. | `OK` | `RN-SIT-232` |
| **CP-05** | Modelo no existe en catálogo maestro | `C000193382` | `Jumper Desconocido XYZ` | `3` | Rechazo: valor no coincide con catálogo. | `ERROR` | `RN-SIT-119`, `MSG-SIT-ERR-087` |
| **CP-06** | Longitud supera límite máximo de 9999.99 m | `C000193382` | `1/2 Superflexible` | `10000.50` | Rechazo: supera límite técnico permitido. | `ERROR` | `RN-SIT-120`, `MSG-SIT-ERR-075` |
| **CP-07** | Celda inexistente en inventario | `C999999999` | `1/2 Superflexible` | `5` | Rechazo: celda no existe en el sistema. | `ERROR` | `RN-SIT-107`, `MSG-SIT-ERR-078` |
| **CP-08** | Longitud no numérica (letras) | `C000193382` | `1/2 Superflexible` | `cinco metros` | Rechazo: formato de dato no válido. | `ERROR` | `RN-SIT-096`, `MSG-SIT-ERR-076` |
| **CP-09** | Valores idénticos a los vigentes en BD | `C000193382` | `1/2 Superflexible` | `5` (actual en BD) | Omite transacción innecesaria. | `SIN_CAMBIOS` | `RN-SIT-105` |
| **CP-10** | Modelo en blanco / preservación | `C000193382` | *(vacío)* | `8` | Preserva modelo actual y actualiza longitud a 8 m. | `OK` | `RN-SIT-103` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada de Modelo y Longitud de Jumpers de Celdas (HU-SIT-020)
  Como Usuario de Operaciones de Red con permiso de "Editar celdas"
  Quiero cargar un archivo CSV con el modelo y longitud de jumper de celdas existentes
  Para actualizar el inventario físico sin alterar configuraciones de radiofrecuencia

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de modelo y longitud de jumper
    Given el usuario se encuentra autenticado con permiso de "Editar celdas"
    And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Modelo Jumper y Longitud Jumper"
    When sube un archivo CSV con la fila:
      | Celda       | Modelo Jumper      | Longitud Jumper |
      | C000193382 | 1/2 Superflexible  | 5               |
    And hace clic en "Siguiente" para validar en el Paso 2
    Then la fila es catalogada con badge "OK"
    When hace clic en "Confirmar e importar" en el Paso 3
    Then el sistema actualiza en base de datos el modelo_jumper a "1/2 Superflexible" y longitud_jumper a 5
    And los parámetros de PIRE, Ganancia, Potencia y Tilts permanecen intactos sin recálculos
    And se registra "origen = 'carga masiva'"
    And la grilla final muestra la celda con estado "ACTUALIZADO" y el toast "MSG-SIT-SUC-011"

  @happy_path
  Scenario: Aplicación de redondeo hacia arriba para longitud de jumper con decimal mayor o igual a 0.5
    Given la celda "C000193383" existe en inventario
    When el usuario carga en el archivo CSV "Longitud Jumper = 3.5"
    And ejecuta la validación en el Paso 2
    Then el sistema aprueba la fila con badge "OK"
    And aplica el redondeo a 4 metros según las reglas RN-SIT-120 y RN-SIT-232
    And al confirmar en el Paso 3 se persiste "longitud_jumper = 4" en la base de datos

  @happy_path
  Scenario: Aplicación de redondeo hacia abajo para longitud de jumper con decimal menor a 0.5
    Given la celda "C000193384" existe en inventario
    When el usuario carga en el archivo CSV "Longitud Jumper = 3.2"
    And ejecuta la validación en el Paso 2
    Then el sistema aprueba la fila con badge "OK"
    And aplica el redondeo a 3 metros según las reglas RN-SIT-120 y RN-SIT-232
    And al confirmar en el Paso 3 se persiste "longitud_jumper = 3" en la base de datos

  @happy_path
  Scenario: Aceptación de longitud superior a 30 metros hasta el límite máximo de 9999.99 metros
    Given la celda "C000193385" existe en inventario
    When el usuario carga en el archivo CSV "Longitud Jumper = 150.0"
    And ejecuta la validación en el Paso 2
    Then el sistema valida la fila con badge "OK" sin emitir advertencias de distancia (RN-SIT-232)
    And al confirmar en el Paso 3 se persiste "longitud_jumper = 150" en base de datos

  @negative
  Scenario: Rechazo de fila ante modelo de jumper que no existe en el catálogo maestro
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Modelo Jumper = Jumper Desconocido XYZ"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-087: Modelo Jumper: El valor no coincide con nuestro catálogo, por favor verifique: Jumper Desconocido XYZ"
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante longitud de jumper mayor a 9999.99 metros
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Longitud Jumper = 10000.50"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-075: Valor fuera de rango permitido: 9999.99"
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante código de celda inexistente en el inventario
    When el usuario carga en el archivo una fila con "Celda = C999999999"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-078: Celda no existe en el sistema."
    And la fila se excluye de la persistencia transaccional

  @validation
  Scenario: Detección y omisión de fila sin cambios respecto al inventario actual
    Given la celda "C000193382" tiene actualmente "modelo_jumper = 1/2 Superflexible" y "longitud_jumper = 5"
    When el usuario carga en el archivo "Modelo Jumper = 1/2 Superflexible" y "Longitud Jumper = 5.0"
    And avanza a la verificación del Paso 2
    Then la grilla clasifica la fila con badge "SIN_CAMBIOS"
    And al ejecutar la persistencia en el Paso 3 se omite la escritura transaccional sobre dicha celda
```

---

## 8. Evidencias Visuales y Referencias de Entrada

A continuación se vinculan las capturas del asistente correspondientes al flujo operativo:

1. **Paso 1: Selección de Operación y Carga de Archivo:**  
   ![Paso 1: Carga Masiva](assets/carga_masiva_cell_inventory_1.png)

2. **Menú de Operaciones Masivas (Opción: Editar celdas: Modelo Jumper y Longitud Jumper):**  
   ![Selector de Operaciones](assets/carga_masiva_cell_inventory_2.png)

3. **Modal de Catálogos (Descarga oficial de catálogo Modelo Jumper):**  
   ![Modal Catálogos](assets/carga_masiva_cell_inventory_3.png)

4. **Paso 2: Grilla de Mapeo y Previsualización con Badges OK / ERROR:**  
   ![Paso 2: Previsualización](assets/carga_masiva_cell_inventory_4.png)

5. **Paso 3: Pantalla de Confirmación y Persistencia Final:**  
   ![Paso 3: Persistencia](assets/carga_masiva_cell_inventory_5.png)

---

## 9. Dependencias y Trazabilidad Transversal

* **Dependencias de Dominio (`shared_dependencies`):**
  * Dominio `usuarios`: Autenticación OAuth2 / JWT y validación del scope RBAC `sites:cells:edit`.
* **Prerrequisito Funcional:**
  * `HU-SIT-014`: Motor Transaccional y Asistente Base de Importación Masiva en 3 Pasos.
* **Trazabilidad de Auditoría (`RN-SIT-099`):**
  * Toda celda persistida actualiza su campo `origen` al valor inmutable `"carga masiva"` e inserta un registro en la tabla `auditoria_celdas` registrando usuario, timestamp UTC y valores anteriores versus nuevos.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Reglas de tolerancia As-Is (unidad en metros, redondeo >= 0.5, límite 9999.99 m) formalizadas (`RN-SIT-120`, `RN-SIT-232`).
- [x] Regla de aislamiento sin recálculo de RF formalizada (`RN-SIT-121`).
- [x] Catálogo oficial de modelos de jumper homologados disponible para validación y descarga.
- [x] Plantilla base de 3 columnas definida y aprobada.

### 10.2 Definition of Done (DoD)
- [x] 100% de los criterios de aceptación BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de interacción Mermaid nativo validado sin errores de sintaxis.
- [x] Evidencias visuales copiadas localmente a la carpeta `assets/`.
- [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
