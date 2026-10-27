---
id: HU-SIT-022
title: "Especificación Funcional: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas"
domain: sites_inventory
service: ms-cell-inventory
bounded_context: gestion_celdas
epic: "Operaciones Masivas y Actualización en Lote de Celdas"
status: Validado_Funcional
last_updated: 2026-10-23
---

# HU-SIT-022 -- Especificación Funcional: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas

> **Audiencia:** Analistas Funcionales, Product Owners, Diseñadores UX/UI, Ingenieros QA y Desarrolladores Frontend/Backend.  
> **Sistema Origen:** Sites Inventory (Módulo Cargas Masivas > "Editar celdas: Estado Servicio y Fecha Creación")  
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

* **Como:** Usuario de Operaciones de Red y Control de Gestión de Inventario con permiso específico de `Editar celdas`.
* **Quiero:** Cargar un archivo estructurado CSV conteniendo exclusivamente el identificador de celda (`Celda`), el ciclo de vida operacional (`Estado Servicio`) y su fecha de puesta en marcha (`Fecha Creacion`), validar que el estado pertenezca al catálogo bivalente oficial y que la fecha posea formato cronológico válido en memoria, y persistir los cambios confirmados de forma masiva en el inventario.
* **Para:** Gestionar de forma ágil puestas en servicio comerciales y bajas lógicas de celdas en lote (provocando que las celdas en "Fuera de servicio" desaparezcan de la grilla principal), admitiendo fechas pasadas, presentes o futuras sin restricciones temporales (As-Is), prohibiendo el vaciado del estado de servicio y garantizando la total independencia de parámetros electromagnéticos (cero recálculo de PIRE).

---

## 2. Necesidad de Negocio y Matriz de Campos de Interfaz

### 2.1 Contexto de Negocio
La administración del ciclo de vida de la infraestructura de telecomunicaciones requiere activar comercialmente nuevas celdas puestas en servicio o registrar el desmontaje / desactivación temporal de sectores en torre.

La **Opción 8 del Asistente de Carga Masiva** ("Editar celdas: Estado Servicio y Fecha Creación") permite actualizar de forma masiva y puramente administrativa estos dos atributos operacionales mediante una plantilla simplificada de 3 columnas, aislando completamente las variables técnicas de radiofrecuencia (PIRE, potencias, frecuencias, tilts).

### 2.2 Definiciones Críticas Consolidadas por el Negocio (As-Is)
1. **Catálogo Bivalente y Efecto de Baja por "Fuera de Servicio" (`RN-SIT-125`, `RN-SIT-234`):**
   - El catálogo de estados de celda en el sistema es **estrictamente bivalente**: consta únicamente de `"En servicio"` y `"Fuera de servicio"`.
   - Toda celda nace en estado `"En servicio"` (`RN-SIT-223`).
   - Al modificarse a `"Fuera de servicio"` (ya sea por carga masiva o desde el botón de acción individual "Editar celda"), el registro se marca como baja lógica y **desaparece de la grilla principal** de Cell Inventory.
   - No existen estados intermedios ni servicios dependientes que requieran alertas operativas adicionales.
2. **Permisividad de Fechas Pasadas, Presentes y Futuras (`RN-SIT-126`, `RN-SIT-234`):**
   - El sistema opera bajo una política temporal completamente permisiva: admite cualquier fecha cronológicamente válida en formato `DD/MM/AAAA`.
   - No existen bloqueos, advertencias ni flujos de activación programada para fechas futuras, admitiéndose fechas anteriores, iguales o posteriores a la fecha actual.
3. **Prohibición de Vaciado en Estado de Servicio (`RN-SIT-127`):**
   - Una celda no puede existir sin un estado de servicio asignado. Por ende, enviar `"null"` o cadenas vacías en este atributo es rechazado en la validación con `MSG-SIT-ERR-092`. Si la columna no se informa en el CSV, el sistema preserva el valor preexistente (`RN-SIT-103`).
4. **Independencia Operacional Total (`RN-SIT-128`):**
   - Esta operación no altera potencias, ganancias de antena, pérdidas ni orientaciones; por consiguiente, **no dispara recálculos** de PIRE ni afecta parámetros electromagnéticos.

### 2.3 Matriz de Campos de la Plantilla de Entrada (3 Columnas)

| Columna en CSV | Nombre en Grilla Paso 2 | Tipo de Control / Formato | Obligatoriedad | Validación Funcional y Comportamiento As-Is |
| :--- | :--- | :--- | :---: | :--- |
| **Celda** | Código Celda | Texto alfanumérico (`C00000000X`) | **MANDATORIO (Sí)** | Identificador clave de la celda existente. Si está vacío o no existe en inventario, se rechaza la fila con badge `ERROR` (`RN-SIT-107`, `MSG-SIT-ERR-078`). |
| **Estado Servicio** | Estado Servicio | Selector / Catálogo Bivalente | Opcional (si se informa, se actualiza) | Solo admite `"En servicio"` o `"Fuera de servicio"` (`RN-SIT-125`, `RN-SIT-234`, `MSG-SIT-ERR-090`). Al pasar a `"Fuera de servicio"`, la celda desaparece de la grilla principal. Se prohíbe vaciar con `"null"` (`RN-SIT-127`, `MSG-SIT-ERR-092`). Si viene vacío, preserva valor original (`RN-SIT-103`). |
| **Fecha Creacion** | Fecha Puesta en Servicio | Fecha estructurada (`DD/MM/AAAA`) | Opcional (si se informa, se actualiza) | Fecha de inicio o integración. Debe tener formato cronológico válido (`RN-SIT-126`, `MSG-SIT-ERR-091`). Admite fechas pasadas, presentes o futuras sin restricciones (`RN-SIT-234`). Si viene vacía, preserva dato anterior (`RN-SIT-103`). |

---

## 3. Reglas de Negocio Oficiales del Dominio

* **`RN-SIT-125` [Catálogo Bivalente y Efecto de Baja por Estado "Fuera de Servicio" (As-Is)]:**
  El catálogo de `Estado Servicio` consta exclusivamente de dos estados oficiales: `"En servicio"` y `"Fuera de servicio"`. Al cambiar a `"Fuera de servicio"`, la celda es dada de baja lógicamente y deja de mostrarse en la grilla principal de `Cell Inventory`. Valores no reconocidos conllevan rechazo con `MSG-SIT-ERR-090`.
* **`RN-SIT-126` [Validación Estructural y Permisividad de Fechas Pasadas y Futuras (As-Is)]:**
  El campo `Fecha Creacion` debe ser cronológicamente válido en formato `DD/MM/AAAA`. El sistema admite cualquier fecha pasada, presente o futura sin bloqueos ni requerir activaciones programadas. Formatos inválidos arrojan `MSG-SIT-ERR-091`.
* **`RN-SIT-127` [Prohibición de Vaciado en Estado de Servicio]:**
  No se permite vaciar o anular el estado de servicio mediante el literal `"null"` o texto en blanco si se intenta editar dicho campo; el intento se rechaza con `MSG-SIT-ERR-092`.
* **`RN-SIT-128` [Independencia Operacional (Estado y Fecha)]:**
  La actualización de estado y fecha no altera parámetros técnicos de RF ni dispara recálculos de PIRE, haz o ganancia.
* **`RN-SIT-223` [Asignación Automática de Estado Inicial ("En servicio")]:**
  Toda nueva celda creada en el inventario nace automáticamente con estado `"En servicio"`.
* **`RN-SIT-234` [Ciclo de Vida Bivalente y Fechas Operacionales (As-Is)]:**
  Formaliza que el ciclo de vida de celdas es binario y que las fechas operacionales son temporalmente permisivas sin restricciones de fechas futuras.
* **`RN-SIT-107` [Validación de Existencia de Celda]:**
  La clave `codigo_celda` debe existir previamente en el inventario. Si no existe, la fila es catalogada como `ERROR` (`MSG-SIT-ERR-078`).
* **`RN-SIT-103` [Regla de No Alteración por Campo Vacío]:**
  Si alguna de las columnas se recibe en blanco en el CSV, el sistema omite su actualización y preserva intacto el valor vigente en la base de datos.
* **`RN-SIT-105` [Optimización Transaccional / Omisión de Filas Sin Cambios]:**
  Si los valores provistos coinciden con los registrados en base de datos, la fila se clasifica como `SIN_CAMBIOS` y se omite de la persistencia transaccional.
* **`RN-SIT-095` [Persistencia Tolerante a Fallos Parciales]:**
  La presencia de filas erróneas no anula el proceso; las filas con badge `OK` se persisten con éxito tras la confirmación en el Paso 3.
* **`RN-SIT-096` [Validación de Formato de Datos]:**
  Verifica la integridad de las fechas y bloquea caracteres especiales.
* **`RN-SIT-099` [Auditoría / Trazabilidad de Origen]:**
  Toda celda modificada registra el atributo inmutable `origen = "carga masiva"` y genera el registro histórico en `auditoria_celdas`.

### 3.1 Catálogo Oficial de Mensajes

| Código Mensaje | Texto Oficial del Mensaje | Tipo | Causa Raíz / Activación |
| :--- | :--- | :---: | :--- |
| **`MSG-SIT-SUC-011`** | `Archivo procesado con éxito.` | Éxito | Persistencia confirmada en el Paso 3. |
| **`MSG-SIT-ERR-078`** | `Celda no existe en el sistema.` | Error | El código de celda informado no existe en inventario (`RN-SIT-107`). |
| **`MSG-SIT-ERR-090`** | `Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: {valor}` | Error | Estado informado distinto a "En servicio" o "Fuera de servicio" (`RN-SIT-125`). |
| **`MSG-SIT-ERR-091`** | `Fecha Creacion: Valor no permitido o fecha inválida: {valor} (Se espera formato DD/MM/AAAA)` | Error | Formato de fecha mal estructurado o cronológicamente imposible (`RN-SIT-126`). |
| **`MSG-SIT-ERR-092`** | `Estado Servicio: No se permite vaciar el estado de servicio de la celda.` | Error | Intento de enviar "null" o blanco en estado de servicio (`RN-SIT-127`). |
| **`MSG-SIT-ERR-003`** | `Acceso denegado: El usuario no cuenta con el permiso específico de 'Editar celdas'.` | Error | Falla en verificación RBAC. |

---

## 4. Flujo de Interacción y Comportamiento del Sistema

El flujo funcional hereda el estándar en 3 pasos del módulo de importación masiva:

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Ingesta de Archivo"]
        p1_start(["🟢 Inicio: Asistente Carga Masiva"]) --> p1_select["Seleccionar opción: 'Editar celdas: Estado Servicio y Fecha Creación'"]
        p1_select --> p1_download{"¿Requiere insumos?"}
        p1_download -- "Plantilla Base" --> p1_tpl["Descargar plantilla CSV (3 columnas)"]
        p1_download -- "Catálogo Oficial" --> p1_cat["Descargar catálogo oficial Estado Servicio"]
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
        p2_check_cell -- "Sí" --> p2_check_null_st{"¿Estado es 'null' o vaciado explícito? (RN-SIT-127)"}
        p2_check_null_st -- "Sí" --> p2_err_null_st["Badge ERROR: No se permite vaciar estado (MSG-SIT-ERR-092)"]
        p2_check_null_st -- "No" --> p2_check_cat{"¿Estado en catálogo oficial bivalente? (RN-SIT-125, RN-SIT-234)"}
        p2_check_cat -- "No coincide" --> p2_err_cat["Badge ERROR: Estado no coincide catálogo (MSG-SIT-ERR-090)"]
        p2_check_cat -- "Válido o Blanco" --> p2_check_date{"¿Fecha formato DD/MM/AAAA válido? (RN-SIT-126)"}
        p2_check_date -- "Fecha inválida" --> p2_err_date["Badge ERROR: Fecha no permitida (MSG-SIT-ERR-091)"]
        p2_check_date -- "Válida (pasada, presente o futura)" --> p2_check_delta{"¿Valores difieren de los vigentes en BD? (RN-SIT-105)"}
        p2_check_delta -- "Sin deltas" --> p2_status_nochg["Badge SIN_CAMBIOS: Valores idénticos"]
        p2_check_delta -- "Con deltas" --> p2_status_ok["Badge OK: Listo para persistir (Independencia RF RN-SIT-128)"]

        p2_err_cell --> p2_render["Renderizar Grilla de Previsualización"]
        p2_err_null_st --> p2_render
        p2_err_cat --> p2_render
        p2_err_date --> p2_render
        p2_status_nochg --> p2_render
        p2_status_ok --> p2_render

        p2_render --> p2_export_pre{"¿Desea exportar resultados?"}
        p2_export_pre -- "Sí" --> p2_do_export["Descargar Excel de previsualización"]
        p2_export_pre -- "No" --> p2_click_confirm["Clic en 'Confirmar e importar' (RN-SIT-095)"]
        p2_do_export --> p2_click_confirm
    end

    subgraph Paso3 ["Paso 3: Confirmación y Persistencia"]
        p2_click_confirm --> p3_filter["Filtrar exclusivamente filas con badge OK"]
        p3_filter --> p3_tx["Persistir cambios en tabla celdas (estado_servicio, fecha_puesta_servicio). Si pasa a Fuera de servicio desaparece de la grilla principal (RN-SIT-125)"]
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

### 5.1 Paso 1: Selección y Descarga de Insumos
* **Selector de Operación:** Menú desplegable con la opción: `"Editar celdas: Estado Servicio y Fecha Creación"`.
* **Botón "Descargar Plantilla Base":** Descarga un archivo CSV limpio con la cabecera:  
  `Celda,Estado Servicio,Fecha Creacion`
* **Botón "Catálogos":** Abre el modal flotante que permite descargar el catálogo oficial bivalente de **Estado Servicio** (`"En servicio"`, `"Fuera de servicio"`).
* **Área de Carga:** Zona Drag & Drop con límite de 10 MB para archivos `.csv`.

### 5.2 Paso 2: Grilla de Mapeo y Previsualización
* **Mapeo de Columnas:** 3 selectores dinámicos correspondientes a `Código Celda`, `Estado Servicio` (con ícono de catálogo maestro) y `Fecha Creación`.
* **Grilla de Resultados:** Tabla con paginación, filtros por estado y badges de color:
  * Badge verde `OK`: Fila válida lista para persistir.
  * Badge rojo `ERROR`: Fila rechazada con motivo exacto (ej. `"Estado Servicio: El valor no coincide con nuestro catálogo..."` o `"Fecha Creacion: Valor no permitido o fecha inválida..."`).
  * Badge gris `SIN_CAMBIOS`: Celda cuyos valores informados son idénticos a los vigentes en base de datos.
* **Acciones:** Botón "Exportar a Excel" y botón "Confirmar e importar" (habilitado incluso si existen filas con error, según `RN-SIT-095`).

### 5.3 Paso 3: Resumen y Persistencia Final
* **Tarjetas KPI:**
  * Total de Registros Evaluados
  * Registros Actualizados Exitosamente (badge verde `ACTUALIZADO`)
  * Registros Omitidos por Error o Sin Cambios
* **Botón "Exportar Errores":** Descarga el archivo Excel detallando las celdas que no pudieron actualizarse y su motivo de rechazo.
* **Toast Corporativo:** Presentación superior derecha con `MSG-SIT-SUC-011`.
* **Efecto en Inventario:** Las celdas confirmadas con `"Fuera de servicio"` se marcan como inactivas y dejan de renderizarse en la grilla principal de `Cell Inventory`.

---

## 6. Escenarios Operativos y Casos de Prueba Funcionales

| ID Caso | Descripción del Escenario | Celda | Estado Servicio | Fecha Ingresada | Resultado Esperado | Badge | Regla Aplicada |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **CP-01** | Baja lógica exitosa ("Fuera de servicio") | `C000193382` | `Fuera de servicio` | `15/11/2026` | Pasa validación. Desaparece de grilla principal. | `OK` | `RN-SIT-125`, `RN-SIT-234` |
| **CP-02** | Reactivación a "En servicio" | `C000193383` | `En servicio` | `20/10/2026` | Pasa validación. Vuelve a mostrarse en grilla. | `OK` | `RN-SIT-125`, `RN-SIT-223` |
| **CP-03** | Admisión de fecha futura | `C000193384` | `En servicio` | `01/01/2028` | Acepta fecha futura sin bloqueos (As-Is). | `OK` | `RN-SIT-126`, `RN-SIT-234` |
| **CP-04** | Admisión de fecha pasada | `C000193385` | `En servicio` | `12/03/2015` | Acepta fecha histórica sin bloqueos. | `OK` | `RN-SIT-126` |
| **CP-05** | Estado no perteneciente a catálogo bivalente | `C000193382` | `Desmontada` | `10/10/2026` | Rechazo: valor no coincide con catálogo oficial. | `ERROR` | `RN-SIT-125`, `MSG-SIT-ERR-090` |
| **CP-06** | Intento de vaciar estado con "null" | `C000193382` | `null` | `10/10/2026` | Rechazo: no se permite vaciar estado de servicio. | `ERROR` | `RN-SIT-127`, `MSG-SIT-ERR-092` |
| **CP-07** | Fecha cronológicamente imposible | `C000193382` | `En servicio` | `32/13/2026` | Rechazo: fecha inválida (espera DD/MM/AAAA). | `ERROR` | `RN-SIT-126`, `MSG-SIT-ERR-091` |
| **CP-08** | Celda no existe en inventario | `C999999999` | `En servicio` | `10/10/2026` | Rechazo: celda no existe en el sistema. | `ERROR` | `RN-SIT-107`, `MSG-SIT-ERR-078` |
| **CP-09** | Valores idénticos a los vigentes en BD | `C000193382` | `En servicio` | `15/10/2026` (actual) | Omite transacción innecesaria. | `SIN_CAMBIOS` | `RN-SIT-105` |
| **CP-10** | Fecha vacía preserva original | `C000193382` | `Fuera de servicio` | *(vacío)* | Actualiza estado y preserva fecha previa. | `OK` | `RN-SIT-103` |

---

## 7. Criterios de Aceptación Detallados (BDD / Gherkin)

```gherkin
Feature: Carga Masiva: Edición Segmentada del Estado de Servicio y Fecha Operacional de Celdas (HU-SIT-022)
  Como Usuario de Operaciones de Red con permiso de "Editar celdas"
  Quiero cargar un archivo CSV con el estado de servicio y fecha operacional de celdas existentes
  Para gestionar puestas en marcha y bajas lógicas sin alterar parámetros de radiofrecuencia

  @smoke @happy_path
  Scenario: Actualización masiva exitosa de estado de servicio a Fuera de Servicio y fecha operacional
    Given el usuario se encuentra autenticado con permiso de "Editar celdas"
    And la celda "C000193382" existe en base de datos con "estado_servicio = En servicio"
    And accede al Asistente de Carga Masiva y selecciona "Editar celdas: Estado Servicio y Fecha Creación"
    When sube un archivo CSV con la fila:
      | Celda       | Estado Servicio   | Fecha Creacion |
      | C000193382 | Fuera de servicio | 15/11/2026     |
    And hace clic en "Siguiente" para validar en el Paso 2
    Then la fila es catalogada con badge "OK"
    When hace clic en "Confirmar e importar" en el Paso 3
    Then el sistema actualiza en base de datos estado_servicio a "Fuera de servicio" y fecha_puesta_servicio a "2026-11-15"
    And la celda queda en estado inactivo y desaparece de la grilla principal de Cell Inventory (RN-SIT-125)
    And los parámetros de PIRE, Potencia, Ganancia, Tilts y Frecuencias permanecen intactos (RN-SIT-128)
    And se registra "origen = 'carga masiva'"
    And la grilla final muestra la celda con estado "ACTUALIZADO" y el toast "MSG-SIT-SUC-011"

  @happy_path
  Scenario: Aceptación de fecha de puesta en servicio futura según política temporal permisiva As-Is
    Given la celda "C000193383" existe en inventario
    When el usuario carga en el archivo CSV "Fecha Creacion = 01/01/2028"
    And ejecuta la validación en el Paso 2
    Then el sistema valida la fila con badge "OK" bajo las reglas RN-SIT-126 y RN-SIT-234
    And no emite bloqueos ni advertencias de activación programada
    And al confirmar en el Paso 3 se persiste "fecha_puesta_servicio = 2028-01-01" en la base de datos

  @happy_path
  Scenario: Aceptación de fecha de puesta en servicio pasada
    Given la celda "C000193384" existe en inventario
    When el usuario carga en el archivo CSV "Fecha Creacion = 12/03/2015"
    And ejecuta la validación en el Paso 2
    Then el sistema valida la fila con badge "OK" bajo la regla RN-SIT-126
    And al confirmar se persiste "fecha_puesta_servicio = 2015-03-12"

  @negative
  Scenario: Rechazo de fila ante estado de servicio que no pertenece al catálogo bivalente
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Estado Servicio = Desmontada"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-090: Estado Servicio: El valor no coincide con nuestro catálogo, por favor verifique: Desmontada"
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante intento explícito de vaciar el estado de servicio con "null"
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Estado Servicio = null"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-092: Estado Servicio: No se permite vaciar el estado de servicio de la celda."
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante fecha cronológicamente inexistente o mal formateada
    Given la celda "C000193382" existe en base de datos
    When el usuario carga en el archivo "Fecha Creacion = 32/13/2026"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-091: Fecha Creacion: Valor no permitido o fecha inválida: 32/13/2026 (Se espera formato DD/MM/AAAA)"
    And la fila se excluye de la persistencia transaccional

  @negative
  Scenario: Rechazo de fila ante código de celda inexistente en el inventario
    When el usuario carga en el archivo una fila con "Celda = C999999999" y "Estado Servicio = En servicio"
    And avanza a la verificación del Paso 2
    Then la grilla asigna a la fila el badge "ERROR"
    And el detalle indica "MSG-SIT-ERR-078: Celda no existe en el sistema."
    And la fila se excluye de la persistencia transaccional

  @validation
  Scenario: Detección y omisión de fila sin cambios respecto al inventario actual
    Given la celda "C000193382" tiene actualmente "estado_servicio = En servicio" y "fecha_puesta_servicio = 2026-10-15"
    When el usuario carga en el archivo "Estado Servicio = En servicio" y "Fecha Creacion = 15/10/2026"
    And avanza a la verificación del Paso 2
    Then la grilla clasifica la fila con badge "SIN_CAMBIOS"
    And al ejecutar la persistencia en el Paso 3 se omite la escritura transaccional sobre dicha celda
```

---

## 8. Evidencias Visuales y Referencias de Entrada

A continuación se vinculan las capturas del asistente correspondientes al flujo operativo:

1. **Paso 1: Selección de Operación y Carga de Archivo:**  
   ![Paso 1: Carga Masiva](assets/carga_masiva_cell_inventory_1.png)

2. **Menú de Operaciones Masivas (Opción: Editar celdas: Estado Servicio y Fecha Creación):**  
   ![Selector de Operaciones](assets/carga_masiva_cell_inventory_2.png)

3. **Modal de Catálogos (Descarga oficial de catálogo Estado Servicio):**  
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
  * Toda celda persistida actualiza su campo `origen` al valor inmutable `"carga masiva"` e inserta un registro en la tabla `auditoria_celdas` registrando usuario, timestamp UTC y valores anteriores versus nuevos de estado y fecha.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
- [x] Reglas de tolerancia As-Is (catálogo bivalente, permisividad de fechas pasadas/futuras) formalizadas (`RN-SIT-125`, `RN-SIT-126`, `RN-SIT-234`).
- [x] Regla de prohibición de vaciado de estado formalizada (`RN-SIT-127`).
- [x] Regla de independencia de cálculos de RF formalizada (`RN-SIT-128`).
- [x] Plantilla base CSV de 3 columnas definida y aprobada.

### 10.2 Definition of Done (DoD)
- [x] 100% de los criterios de aceptación BDD Gherkin especificados sin ambigüedades.
- [x] Diagrama de interacción Mermaid nativo validado sin errores de sintaxis y sin tags HTML.
- [x] Evidencias visuales copiadas localmente a la carpeta `assets/`.
- [x] Visores interactivos HTML funcional y técnico generados con badge `Generado`.
