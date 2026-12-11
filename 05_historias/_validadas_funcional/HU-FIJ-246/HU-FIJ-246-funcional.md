---
id: HU-FIJ-246
title: "Especificación Funcional: Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-015
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-246 — Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado con perfil técnico oficial (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `DESPLIEGUE_SOPORTE` [ID 106]) y scope de seguridad `fija:po_rechazadas:read` (Permiso DB ID 103).
* **Quiero:** Acceder a la bandeja de PTRs rechazadas de Planta Interna (`/bandejaRechazados`), filtrar y segmentar la cola de órdenes desestimadas mediante una matriz superior de 6 selectores relacionales (organizados en 2 filas por 3 columnas) y un buscador dinámico reactivo, visualizando una grilla paginada de 12 columnas operativas limpias donde el código numérico crudo de estado `01` se normalice a una insignia visual legible (`RECHAZADA`), eliminando cualquier input en blanco residual de la columna de acción y disponiendo de accesos directos de valorización y edición.
* **Para:** Monitorear con exactitud técnica y financiera las peticiones de trabajo desestimadas de Planta Interna que requieren corrección de partidas y montos, garantizando una interfaz depurada, trazable y sin controles disfuncionales, previo al proceso de mantenimiento de partidas en `HU-FIJ-247`.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Dentro del ciclo de vida operativo de obras de Planta Interna de Red Fija, una Petición de Trabajo (PTR / PO) puede ser desestimada o rechazada durante las compuertas de revisión técnica o económica por registrar discrepancias en partidas presupuestadas, metrados excedentes o incongruencias en baremos de Mano de Obra y Materiales.

La Bandeja de PTR Rechazadas (`/bandejaRechazados`) opera como una consola de supervisión y mantenimiento técnico/económico excepcional para el personal de Redes TDP. En la solución To-Be, se optimiza la experiencia de usuario mediante la organización estructurada de los filtros en una matriz 2x3, la incorporación de un buscador reactivo con retardo algorítmico (debounce), la eliminación total de inputs disfuncionales en blanco heredados del sistema legacy y la normalización visual de la columna de estado operativo.

### 2.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+-----------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE PTR RECHAZADAS                                                                                               [GESTOR TDP] [X]|
+-----------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA (Matriz 2 Filas x 3 Columnas):                                                                           |
| [Fila 1]                                                                                                                                |
| SUB PROYECTO:                                  EECC:                                           ZONAL:                                   |
| [ Todos los Subproyectos PIN               |v] [ Todas las Contratas                       |v] [ Todas las Zonales                 |v]      |
| (#cboSubproyecto)                              (#cboEmpresaColaboradora)                       (#cboZonal)                              |
| [Fila 2]                                                                                                                                |
| MES PREVISTO EJECUCION:                        AREA:                                           USUARIO:                                 |
| [ Todos los Meses                          |v] [ Todos (MO_PIN / MAT_PIN)                  |v] [ Todos los Gestores                |v]      |
| (#cboMesPrevisto)                              (#cboArea)                                      (#cboUsuario)                            |
+-----------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                  |
| [Q Buscar registros...                     ]                                                   [= 15 Registros |v]   [Impr] [Full] [Exp]|
| (#txtBuscadorRapido)                                                                           (#cboPaginacion)                         |
+-----------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE ÓRDENES RECHAZADAS (tblPtrsRechazadas):                                                                             |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+... |
| | ACCIÓN | PTR           | ITEM PLAN     | SUB PROY                  | ZONAL      | EECC   | DES. AREA| FEC.PREV.  | VALOR MAT  |... |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+... |
| |[$][Pnc]| 2019-25060013 | 19-2520600013 | ADECUACIONES INDOOR/OUT...| ICA        | LARI   | MO_PIN   | 2020-01-01 |       0.00 |... |
| |[$][Pnc]| 2019-26110103 | 19-2611100110 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,168.50 |... |
| |[$][Pnc]| 2019-26110104 | 19-2611100113 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,367.00 |... |
| |[$][Pnc]| 2019-26110105 | 19-2611100112 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,565.50 |... |
| |[$][Pnc]| 2019-26110106 | 19-2611100114 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |   4,764.00 |... |
| |[$][Pnc]| 2019-26110107 | 19-2611100115 | VIDEO DIGITAL             | LIMA OESTE | COBRA  | MO_PIN   | 2019-12-28 |     794.00 |... |
| +--------+---------------+---------------+---------------------------+------------+--------+----------+------------+------------+... |
| Leyenda de componentes:                                                                                                                 |
| [ACCIÓN: [$] = btnValorizacion (Ícono verde) | [Pnc] = btnEditarPtr (Ícono de lápiz de edición)]                                        |
| [ESTADO: bdgEstadoPtr (As-Is: código crudo '01' / To-Be: Insignia visual destacada 'RECHAZADA')]                                       |
+-----------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

#### Zona A: Filtros Superiores de Búsqueda (Matriz 2x3)

| Identificador Control | Cabecera / Etiqueta UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Selector Desplegable | No | Filtra por subproyecto técnico de Planta Interna (`onChange`). | Despliega catálogo de subproyectos activos de PIN (ej. `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`). Actualiza reactivamente la consulta. |
| `cboEmpresaColaboradora` | `EECC` | Selector Desplegable | No | Filtra por empresa colaboradora asignada (`onChange`). | Carga listado maestro de Empresas Colaboradoras de Red Fija (ej. `LARI`, `COBRA`, `DOMINION`). |
| `cboZonal` | `ZONAL` | Selector Desplegable | No | Filtra por demarcación territorial del nodo o central (`onChange`). | Despliega zonales operativas de Planta Interna (ej. `ICA`, `LIMA OESTE`, `LIMA ESTE`). |
| `cboMesPrevisto` | `MES PREVISTO EJECUCION` | Selector Desplegable | No | Filtra por mes de ejecución programado (`onChange`). | 12 meses cronológicos (Enero a Diciembre). Permite seleccionar un mes específico o `Todos`. |
| `cboArea` | `AREA` | Selector Desplegable | No | Discrimina órdenes por área presupuestal (`onChange`). | Opciones: `TODOS`, `MO_PIN` (Mano de Obra PIN), `MAT_PIN` (Materiales PIN). |
| `cboUsuario` | `USUARIO` | Selector Desplegable | No | Filtra por usuario gestor asignado a la orden (`onChange`). | Despliega catálogo de cuentas autorizadas del sistema. |

#### Zona B: Barra de Herramientas y Utilitarios

| Identificador Control | Cabecera / Etiqueta UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|---|:---:|---|---|
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Filtrado reactivo en tiempo real en memoria (`onInput`). | Coincidencia parcial insensible a mayúsculas/minúsculas en columnas PTR, Itemplan, Subproyecto o EECC con retardo de 300 ms (*debounce*). |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Tamaño de página de la grilla (`onChange`). | Configurado por defecto en 15 registros. Opciones: 15, 30, 45, Todos. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada (`onClick`). | Lanza cuadro de diálogo del navegador formateado para reporte tabular limpio sin barras de navegación. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón Toggle | No | Maximiza el área visual de la grilla (`onClick`). | Expande la tabla a pantalla completa ocultando paneles laterales para facilitar la auditoría. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Descarga los registros en formato `.xlsx` (`onClick`). | Exporta archivo Excel preservando tipos numéricos, fechas y formatos de moneda. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Descarga los registros en formato `.csv` (`onClick`). | Genera archivo estructurado delimitado por comas con codificación UTF-8. |
| `spnCargaRechazadas` | Spinner de Progreso | Indicador UI | No | Señalizador visual de espera durante la consulta. | Se activa mientras el servicio procesa la carga y desaparece al renderizar los datos. |

#### Zona C: Grilla Principal de Órdenes Rechazadas (12 Columnas)

| Identificador Control | Cabecera Oficial | Tipo de Dato | ¿Oblig.? | Función Operativa y Formato Visual | Comportamiento To-Be y Directivas de Diseño |
|---|---|---|:---:|---|---|
| `tblPtrsRechazadas` | Grilla Principal | DataTable Reactivo | Sí | Grilla consolidada de 12 columnas operativas. | Soporta ordenamiento por encabezados de columna y selección de fila. |
| `btnValorizacion` | `ACCIÓN` (Ícono `[$]`) | Botón de Ícono | No | Consulta rápida de cotización de partidas (`onClick`). | Ícono verde con signo de dólar. Abre diálogo modal informativo de partidas cotizadas sin alterar el estado. |
| `btnEditarPtr` | `ACCIÓN` (Ícono Lápiz) | Botón de Acción | Sí | Acceso a edición de partidas de la orden (`onClick`). | Botón primario de mantenimiento. Redirige a la pantalla/modal de edición de partidas (`HU-FIJ-247`). |
| `lblPtr` | `PTR` | Alfanumérico | Sí | Código unívoco identificador de la PTR rechazada. | Solo lectura. Ejemplo: `2019-25060013`. |
| `lblItemplan` | `ITEM PLAN` | Alfanumérico (10 car.) | Sí | Identificador oficial del plan de obra vinculado. | Solo lectura en texto plano. Ejemplo: `19-2520600013`. |
| `lblSubproyecto` | `SUB PROY` | Texto Descriptivo | Sí | Denominación del subproyecto técnico. | Solo lectura. Ejemplo: `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`. |
| `lblZonal` | `ZONAL` | Texto Geográfico | Sí | Demarcación territorial de la central o nodo. | Solo lectura. Ejemplo: `ICA`, `LIMA OESTE`. |
| `lblEecc` | `EECC` | Texto | Sí | Razón social de la contratista asignada. | Solo lectura. Ejemplo: `LARI`, `COBRA`. |
| `lblDesArea` | `DES. AREA` | Alfanumérico | Sí | Clasificación técnica presupuestal. | Solo lectura. Ejemplo: `MO_PIN`, `MAT_PIN`. |
| `lblFecPrevista` | `FEC. PREVISTA` | Fecha (`YYYY-MM-DD`) | Sí | Fecha programada originalmente para la ejecución. | Solo lectura. Ejemplo: `2020-01-01`, `2019-12-28`. |
| `lblValorMat` | `VALOR MAT` | Moneda Decimal (PEN) | Sí | Importe acumulado de materiales. | Formateado con dos decimales y separador de miles: `S/ #,##0.00`. Ejemplo: `4,168.50`. |
| `lblValorMo` | `VALOR MO` | Moneda Decimal (PEN) | Sí | Importe acumulado de mano de obra. | Formateado con dos decimales y separador de miles: `S/ #,##0.00`. Ejemplo: `453.50`. |
| `lblTotal` | `TOTAL` | Moneda Decimal (PEN) | Sí | Importe consolidado de la PTR. | Solo lectura. Cumple $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$. Ejemplo: `4,622.00`. |
| `bdgEstadoPtr` | `ESTADO` | Insignia Visual / Badge | Sí | Estado operativo de la orden rechazada. | **As-Is:** Código crudo `01`. **To-Be:** Insignia visual estilizada (`mat-chip`) con texto descriptivo **`RECHAZADA`** y fondo distintivo de advertencia (rojo/ámbar). |

### 2.3 Dictamen de Modernización UI (Poka-Yoke): Normalización y Depuración

1. **Normalización del Campo ESTADO (Columna 12):**
   * *Diagnóstico As-Is:* En producción, la grilla desplegaba el valor alfanumérico crudo `01`, correspondiente al identificador numérico interno de estado devuelto o rechazado.
   * *Solución To-Be:* El frontend mapea reactivamente dicho código a un componente visual de insignia (`bdgEstadoPtr`) con texto legible `RECHAZADA`, optimizando la legibilidad para el usuario sin alterar el contrato numérico de base de datos.
2. **Erradicación del Input Disfuncional en Blanco (Columna 1):**
   * *Diagnóstico As-Is:* En el sistema legacy existía un campo de texto editable en blanco dentro de la columna Acción que no ejecutaba validaciones ni guardaba información.
   * *Solución To-Be:* Se elimina de forma definitiva dicho input residual, manteniendo exclusivamente el botón de consulta de valorización (`btnValorizacion`) y el botón de edición de partidas (`btnEditarPtr`).

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Funciones):** El acceso al módulo `/bandejaRechazados` y la ejecución de consultas y exportaciones exige obligatoriamente el **Permiso DB ID 103** (`Bandeja PO Rechazadas`), reservado exclusivamente al personal interno de Redes TDP (`DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `DESPLIEGUE_SOPORTE` [106]). Por política estricta de Segregación de Funciones (SoD), las empresas colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) tienen prohibido el acceso a esta consola, retornando una excepción de seguridad `HTTP 403 Forbidden` y el mensaje oficial `MSG-FIJ-731`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta de auditoría, aplicación de filtros y descarga de archivos preserva la inmutabilidad histórica de las órdenes. El sistema registra traza de auditoría con estampa de tiempo UTC, identificador del usuario gestor y parámetros consultados, sin alterar el estado operativo de los expedientes.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** Las peticiones de trabajo listadas en la bandeja deben pertenecer obligatoriamente a planes de obra (`Itemplan`) registrados válidamente en el maestro general de obras de Planta Interna.
* **`RN-FIJ-015` (Segmentación PIN):** La bandeja lista exclusivamente órdenes técnicas correspondientes a Planta Interna (`idTipoPlanta = 2`). Las órdenes vinculadas a Planta Externa, Rutas u otros dominios quedan estrictamente filtradas fuera de este componente.
* **`RN-FIJ-019` (Formulación de Totales):** El importe consolidado presentado en la columna TOTAL de cada fila debe computarse y validarse de forma exacta conforme a la fórmula financiera:
  $$\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$$
  Cualquier discrepancia aritmética en los importes consolidados es detectada y señalizada como inconsistencia de datos.

### 3.2 Mensajería Oficial del Sistema (SSOT)

* **`MSG-FIJ-731`:** *"Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP."* (Disparado ante intento de acceso por parte de perfiles de contratistas o usuarios sin Permiso DB ID 103).
* **`MSG-FIJ-691`:** *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Disparado cuando el token de autenticación JWT ha caducado).
* **`MSG-FIJ-692`:** *"Acceso denegado: No cuenta con el permiso requerido para esta acción."* (Disparado ante solicitudes sin el scope `fija:po_rechazadas:read`).
* **`MSG-GLO-004`:** *"No se encontraron PTRs rechazadas que coincidan con los criterios de búsqueda aplicados."* (Disparado cuando una búsqueda o combinación de filtros no produce resultados).

---

## 4. Flujo Operativo Funcional

El siguiente diagrama detalla la secuencia operativa para la consulta, filtrado, visualización y derivación de órdenes en la Bandeja de PTR Rechazadas:

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Control de Acceso (RBAC / SoD)"]
        A(["🟢 Inicio: Acceso a Bandeja de PTR Rechazadas"])
        eval_perm{"¿Usuario autenticado cuenta con Permiso DB ID 103 y es Personal Interno TDP?"}
        sec_err["🔴 Denegar Acceso (HTTP 403 Forbidden) - Mostrar MSG-FIJ-731"]
        end_denied(["🔴 Fin: Sesión Bloqueada"])
    end

    subgraph S2 ["2. Carga Inicial y Configuración de Filtros"]
        load_master["📥 Descargar catálogos maestros de filtros (Subproyectos PIN, EECC, Zonales, Meses)"]
        render_view["🖥️ Renderizar interfaz con matriz de 6 filtros (2x3) y toolbar"]
        query_default["⚙️ Ejecutar consulta inicial de órdenes rechazadas (estado = '01', idTipoPlanta = 2)"]
    end

    subgraph S3 ["3. Consulta y Filtrado Multicriterio"]
        user_filter{"¿Acción del Gestor TDP?"}
        apply_cbo["🎛️ Modificar selector de filtro (Subproyecto, EECC, Zonal, Mes, Área, Usuario)"]
        apply_search["🔍 Escribir en Buscador Rápido (Debounce 300 ms)"]
        apply_export["📊 Clic en Botón Exportar (Excel / CSV)"]
        apply_action["🖱️ Clic en control de columna ACCIÓN"]
    end

    subgraph S4 ["4. Evaluación de Resultados y Renderizado de Grilla"]
        chk_results{"¿Existen órdenes que coinciden con los criterios?"}
        show_empty["⚠️ Desplegar mensaje informativo: MSG-GLO-004"]
        show_grid["📋 Renderizar tabla 'tblPtrsRechazadas' (12 columnas)"]
        norm_estado["🏷️ Normalizar ESTADO '01' a insignia 'RECHAZADA' (bdgEstadoPtr)"]
        clean_action["🧹 Renderizar botones 'btnValorizacion' y 'btnEditarPtr' (Cero inputs en blanco)"]
    end

    subgraph S5 ["5. Acciones y Derivaciones Operativas"]
        eval_action{"¿Qué botón de ACCIÓN se pulsó?"}
        view_val["💵 Mostrar diálogo modal informativo de Valorización (Partidas cotizadas)"]
        redir_edit["✏️ Redirigir a consola 'EDITAR PTR' (HU-FIJ-247)"]
        download_file["📥 Generar y descargar archivo de reporte (XLSX / CSV)"]
        end_ok(["🔴 Fin: Operación de Consulta / Navegación Exitosa"])
    end

    A --> eval_perm
    eval_perm -->|No / Es EECC| sec_err
    sec_err --> end_denied
    eval_perm -->|Sí / TDP Autorizado| load_master
    load_master --> render_view
    render_view --> query_default
    query_default --> chk_results

    chk_results -->|No| show_empty
    chk_results -->|Sí| show_grid
    show_grid --> norm_estado
    norm_estado --> clean_action
    clean_action --> user_filter

    user_filter -->|Cambiar Selectores| apply_cbo
    apply_cbo --> query_default

    user_filter -->|Buscador Rápido| apply_search
    apply_search --> chk_results

    user_filter -->|Exportar| apply_export
    apply_export --> download_file
    download_file --> end_ok

    user_filter -->|Interacción en Grilla| apply_action
    apply_action --> eval_action

    eval_action -->|btnValorizacion| view_val
    view_val --> end_ok

    eval_action -->|btnEditarPtr| redir_edit
    redir_edit --> end_ok
```

---

## 5. Prototipos de Pantalla y Estados de Interfaz To-Be

### 5.1 Estado Inicial de Carga
* Al acceder a la ruta `/bandejaRechazados`, los 6 selectores superiores se inicializan en su opción neutra (`Todos los Subproyectos`, `Todas las Contratas`, `Todas las Zonales`, `Todos los Meses`, `Todos`, `Todos los Gestores`).
* El paginador se inicializa con el valor seleccionado `15 Registros`.
* Se muestra el indicador `spnCargaRechazadas` mientras se recupera la primera página de resultados.
* Al concluir la descarga, la grilla despliega las 12 columnas operativas ordenadas de forma descendente por la fecha prevista de ejecución (`FEC. PREVISTA`).

### 5.2 Estado con Filtros Multicriterio Aplicados
* Al seleccionar un Subproyecto (ej. `VIDEO DIGITAL`) y una Zonal (ej. `LIMA OESTE`), la grilla se refresca de forma inmediata mostrando únicamente las órdenes coincidentes.
* La columna `ACCIÓN` despliega para cada fila:
  * El ícono verde `[$]` (`btnValorizacion`).
  * El botón de ícono de lápiz (`btnEditarPtr`).
  * Queda completamente limpio de cajas de texto o inputs disfuncionales.
* La columna `ESTADO` renderiza una insignia redondeada con fondo ámbar/rojo tenue y texto legible **`RECHAZADA`**.
* Las columnas de importes (`VALOR MAT`, `VALOR MO`, `TOTAL`) se muestran alineadas a la derecha con formato monetario peruano (`S/ #,##0.00`).

### 5.3 Estado sin Coincidencias de Búsqueda
* Cuando la combinación de filtros o el texto ingresado en `txtBuscadorRapido` no produce ningún registro:
  * La grilla reemplaza el cuerpo de filas por una tarjeta centralizada con ícono informativo.
  * Se muestra el texto oficial: **`MSG-GLO-004: No se encontraron PTRs rechazadas que coincidan con los criterios de búsqueda aplicados.`**
  * Se ofrece un botón para limpiar filtros y restablecer la consulta a su estado inicial.

### 5.4 Estado de Denegación de Acceso (HTTP 403 Forbidden)
* Si un usuario perteneciente a una Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]) intenta navegar a `/bandejaRechazados`:
  * El enrutador de Angular bloquea la carga de la vista mediante el guard de seguridad.
  * Se presenta una vista de acceso denegado con el mensaje oficial: **`MSG-FIJ-731: Acceso denegado: este módulo está reservado exclusivamente a personal autorizado de Redes TDP.`**

---

## 6. Escenarios Operativos y Casos de Uso

### Caso de Uso 01: Consulta y Filtrado Multicriterio
* **Actor:** Gestor de Integratel (TDP).
* **Precondición:** Usuario autenticado con scope `fija:po_rechazadas:read`.
* **Flujo Principal:**
  1. El gestor accede a la opción de menú "Bandeja PTR Rechazadas".
  2. El sistema despliega la pantalla con la matriz de 6 selectores y la relación de órdenes rechazadas.
  3. El gestor selecciona en `cboSubproyecto` el valor `ADECUACIONES INDOOR/OUTDOOR` y en `cboZonal` el valor `ICA`.
  4. El sistema actualiza reactivamente la grilla presentando la orden `2019-25060013` vinculada al Itemplan `19-2520600013`, EECC `LARI`, área `MO_PIN`, fecha `2020-01-01`, `VALOR MAT` de 0.00, `VALOR MO` de 129.57 y `TOTAL` de 129.57, con badge `RECHAZADA`.
* **Postcondición:** Grilla filtrada con registros acordes a los criterios seleccionados.

### Caso de Uso 02: Búsqueda Reactiva en Memoria con Debounce
* **Actor:** Gestor de Integratel (TDP).
* **Flujo Principal:**
  1. Con una lista de órdenes cargada en pantalla, el gestor ingresa texto en `txtBuscadorRapido` (ej. `26110103` o `COBRA`).
  2. El sistema espera 300 ms sin nuevas pulsaciones y ejecuta el filtrado en tiempo real sobre los datos en memoria.
  3. La grilla descarta las filas no coincidentes y resalta los registros que contienen el término buscado.
* **Postcondición:** Grilla acotada dinámicamente sin requerir recargar la página.

### Caso de Uso 03: Consulta Informativa de Valorización
* **Actor:** Gestor de Integratel (TDP).
* **Flujo Principal:**
  1. El gestor localiza la orden `2019-26110103` en la grilla y pulsa el botón con ícono `[$]` en la columna ACCIÓN (`btnValorizacion`).
  2. El sistema despliega un diálogo emergente con el desglose de partidas cotizadas originalmente, cantidades y montos desglosados.
  3. El gestor revisa las partidas y cierra el diálogo sin que se altere el estado de la PTR.
* **Postcondición:** Diálogo cerrado y grilla activa.

### Caso de Uso 04: Redirección a Mantenimiento de Partidas (HU-FIJ-247)
* **Actor:** Gestor de Integratel (TDP).
* **Flujo Principal:**
  1. El gestor determina que la orden `2019-26110103` requiere modificar sus partidas de mano de obra y materiales.
  2. Hace clic en el botón con ícono de lápiz (`btnEditarPtr`) de la columna ACCIÓN.
  3. El sistema redirige la navegación a la pantalla "EDITAR PTR: 2019-26110103" (`HU-FIJ-247`), transfiriendo el identificador de la orden y del Itemplan asociado.
* **Postcondición:** Navegación exitosa a la consola de edición de partidas.

### Caso de Uso 05: Exportación de Set de Datos Tabular
* **Actor:** Gestor de Integratel (TDP).
* **Flujo Principal:**
  1. El gestor aplica los filtros deseados en la cabecera.
  2. Hace clic en el botón `btnExportarExcel` o `btnExportarCsv`.
  3. El sistema genera el archivo consolidado respetando los filtros activos y dispara la descarga en el navegador con el nombre estructurado `ptrs_rechazadas_pin_[FECHA].[ext]`.
* **Postcondición:** Archivo descargado en la estación de trabajo del usuario.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-246 @smoke @happy_path
Escenario: Filtrado de PTRs rechazadas y visualización limpia de grilla To-Be
  Dado que el Gestor de Integratel con scope "fija:po_rechazadas:read" accede a "/bandejaRechazados"
  Cuando aplica filtros por Subproyecto "VIDEO DIGITAL" y Zonal "LIMA OESTE"
  Entonces el sistema consulta las órdenes en estado rechazado que cumplen ambos criterios
  Y renderiza la tabla "tblPtrsRechazadas" estructurada en 12 columnas con paginación de 15 registros por vista
  Y la columna ACCIÓN presenta los botones de acción sin ningún campo de texto en blanco
  Y la columna ESTADO muestra la insignia "RECHAZADA" en lugar del código numérico "01"
  Y los montos de VALOR MAT, VALOR MO y TOTAL se muestran formateados con decimales y separador de miles.

@HU-FIJ-246 @functional @data_integrity
Escenario: Carga de registro de producción y verificación de totales
  Dado que la grilla carga la orden "2019-26110103" perteneciente al Itemplan "19-2611100110"
  Entonces verifica que el Subproyecto sea "VIDEO DIGITAL" y la EECC sea "COBRA"
  Y el área corresponda a "MO_PIN" con fecha prevista "2019-12-28"
  Y el VALOR MAT sea "4,168.50" y el VALOR MO sea "453.50"
  Y el TOTAL compute exactamente "4,622.00" cumpliendo la regla RN-FIJ-019.

@HU-FIJ-246 @negative @security
Escenario: Bloqueo de acceso para empresas colaboradoras (SoD)
  Dado que un usuario con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/bandejaRechazados"
  Cuando el sistema evalúa sus credenciales y scopes
  Entonces deniega el acceso respondiendo HTTP 403 Forbidden bajo la regla RN-GLO-001
  Y muestra la alerta oficial de seguridad "MSG-FIJ-731".

@HU-FIJ-246 @alternative @export
Escenario: Exportación de datos de PTRs rechazadas a Excel y CSV
  Dado que el gestor tiene una lista filtrada de órdenes en la grilla
  Cuando hace clic en "btnExportarExcel"
  Entonces descarga el archivo ".xlsx" con las 12 columnas y la integridad de metadatos
  Y al hacer clic en "btnExportarCsv" descarga el archivo delimitado por comas en codificación UTF-8.
```

---

## 8. Evidencias Visuales y Trazabilidad de Assets

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados en Producción |
|---|---|---|
| [`assets/Bandeja PTR Rechazadas.png`](assets/Bandeja%20PTR%20Rechazadas.png) | Captura de pantalla oficial de la Bandeja de PTR Rechazadas en producción (`/bandejaRechazados`). | Valida la disposición superior de los 6 selectores de filtrado en matriz 2x3 (`SUB PROYECTO`, `EECC`, `ZONAL`, `MES PREVISTO EJECUCION`, `AREA`, `USUARIO`), la barra de herramientas (buscador rápido, paginador de 15 filas, botones de impresión, pantalla completa y descargas), la grilla de 12 columnas (`ACCIÓN`, `PTR`, `ITEM PLAN`, `SUB PROY`, `ZONAL`, `EECC`, `DES. AREA`, `FEC. PREVISTA`, `VALOR MAT`, `VALOR MO`, `TOTAL`, `ESTADO`), el código crudo `01` en ESTADO normalizado a badge `RECHAZADA`, y los registros representativos de producción (`2019-25060013`, `2019-26110103`). |

---

## 9. Dependencias, Precondiciones y Postcondiciones

### 9.1 Precondiciones Operativas
* El usuario debe estar autenticado en la plataforma y contar con el Permiso DB ID 103 asignado (`fija:po_rechazadas:read`).
* Deben existir órdenes de trabajo registradas en el maestro de Planta Interna que hayan sido marcadas en estado de rechazo (código interno `01`).
* Los catálogos maestros de subproyectos activos PIN, contratistas, zonales y áreas presupuestales deben estar cargados en los servicios de soporte.

### 9.2 Postcondiciones
* La visualización y filtrado de la bandeja no altera el estado de las órdenes ni modifica sus partidas.
* Al seleccionar la acción de edición (`btnEditarPtr`), el usuario es derivado a `HU-FIJ-247` preservando el contexto de la PTR seleccionada.
* Las operaciones de consulta y descarga quedan registradas en la bitácora transaccional para auditoría técnica.

### 9.3 Trazabilidad con la Épica Madre HL-133 y Flujo Origen
* **Épica Madre:** `HL-133` (Mantenimiento y Gestión Operativa de Red Fija).
* **Flujo de Proceso:** `FL-FIJ-RT-BANDEJARECHAZADOS` ([bandeja_po_rechazadas_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_po_rechazadas_pin.md)).
* **Historias Hijas Vinculadas:**
  * `HU-FIJ-246`: Consulta y Filtrado Multicriterio de PTRs Rechazadas en Planta Interna (Esta historia).
  * `HU-FIJ-247`: Edición de Partidas de PTR Rechazada con Sustento Técnico y Comentario Obligatorio.
  * `HU-FIJ-248`: Disparo Automático de Solicitud de Exceso y Salvaguarda Anti-Orfandad en Obras Cerradas.

---

## 10. Quality Gates y Criterios de Validación Funcional

### 10.1 Checklist de Validación Funcional
* [x] **Aislamiento de Bounded Context (DDD):** El requerimiento pertenece estrictamente al dominio `fija` y contexto `planta_interna`.
* [x] **Frontera Funcional Respetada:** CERO referencias a modelos de persistencia física, estructuras relacionales de almacenamiento o entidades técnicas en este documento.
* [x] **Nomenclatura UI Estandarizada:** Todos los controles de interfaz adoptan los prefijos formales (`cbo`, `txt`, `btn`, `tbl`, `lbl`, `bdg`, `spn`).
* [x] **Normalización Poka-Yoke Validada:** El código interno `01` se normaliza a la insignia `RECHAZADA` y se descarta el input disfuncional en blanco.
* [x] **Sintaxis Mermaid Blindada:** Diagramas nativos con nodos estadio `id(["..."])`, etiquetas con comillas dobles y CERO caracteres conflictivos.
* [x] **Formato Pure Markdown:** CERO tags HTML de estructura o formateo y CERO tabuladores.
* [x] **Trazabilidad Completa:** Vinculación explícita con evidencias visuales en `assets/` y reglas de negocio del SSOT.
