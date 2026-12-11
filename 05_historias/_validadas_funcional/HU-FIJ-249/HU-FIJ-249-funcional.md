---
id: HU-FIJ-249
title: "Especificación Funcional: Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-015
  - RN-FIJ-017
  - RN-FIJ-018
  - RN-FIJ-019
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-249 — Consulta y Filtrado Multicriterio de PTRs en Ejecución de Planta Interna

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) y Operador de Empresa Colaboradora (EECC) con perfil técnico autorizado con Permiso DB ID 65 (perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149], scope `fija:ptr_pendiente_pin:read`).
* **Quiero:** Acceder a la bandeja de órdenes de Planta Interna en ejecución (`EN OBRA`), consultar y filtrar peticiones de trabajo mediante selectores superiores de Proyecto, Subproyecto autocompletable y/o código de Itemplan (eliminando el selector redundante de Tipo Planta), y visualizar una grilla paginada de 11 columnas operativas con cabecera `MDF/NODO` y el código de Itemplan en texto plano inmutable sin hipervínculos.
* **Para:** Monitorear con exactitud la cartera viva de órdenes en salas técnicas y centrales MDF, localizando de forma inmediata las PTRs asignadas y optimizando la interfaz mediante la eliminación de controles obsoletos y navegación accidental fuera del entorno de auditoría.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

Dentro del ciclo de vida integral de Planta Interna, una vez aprobada la cotización económica (Hito 9.3) y emitida la correspondiente Orden de Compra ante SAP/ROBOTOC (Hito 9.5), las órdenes adquieren el estado de ejecución física activa (`EN OBRA`). Durante esta fase, el equipo de supervisión de Integratel (TDP) y las empresas colaboradoras contratistas (EECC) requieren auditar de manera constante las Peticiones de Trabajo (PTR) vigentes asignadas a centrales técnicas y salas de distribución MDF, fiscalizando los costos acumulados y las fechas límite comprometidas antes de ingresar a la fase de preliquidación técnica (Hito 9.6).

En el sistema legacy existía una sobrecarga visual innecesaria generada por un selector desplegable denominado `"Combo select - TIPO PLANTA"`, el cual obligaba al usuario a seleccionar `"PLANTA INTERNA"` a pesar de que el 100% de los registros de esta bandeja pertenecen única y exclusivamente a dicha tipología por definición operativa del módulo. Asimismo, existía el riesgo latente de que los auditores hicieran clic accidental sobre los códigos de obra o hipervínculos de fila, provocando saltos no deseados hacia otras pantallas durante jornadas intensivas de control de gestión.

La presente historia resuelve estas deficiencias funcionales implementando una consola reactiva optimizada en Angular 18+ que:
1. Elimina de la interfaz el selector legacy "TIPO PLANTA", fijando de manera transparente e inmutable el filtro de Planta Interna en el servicio backend (`RN-FIJ-015`).
2. Consolida la cabecera en tres filtros limpios y funcionales: Proyecto corporativo, Subproyecto con autocompletado en caliente y búsqueda puntual por código de Itemplan.
3. Despliega una grilla operativa estructurada estrictamente en 11 columnas con la cabecera homologada `MDF/NODO`, paginación fija configurable fijada por defecto en 15 registros por vista y renderizado de Itemplan en **texto plano inmutable sin hipervínculos** (`RN-FIJ-017`).

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Control de acceso por perfil y directiva de seguridad sobre la ruta `/bandPendientes` con validación del Permiso DB ID 65 y scope `fija:ptr_pendiente_pin:read`.
  * Filtros superiores de búsqueda: Proyecto macro (`cboProyecto`), Subproyecto con autocompletado reactivo en caliente (`cboSubproyecto`) y campo de texto libre para Itemplan unívoco (`txtItemplan`).
  * Barra de herramientas utilitarias: cuadro de búsqueda reactiva sobre registros en memoria (`txtBuscadorRapido`), selector de paginación configurable fijado por defecto en 15 registros (`cboPaginacion`), botones utilitarios de impresión, pantalla completa y descarga de reportes.
  * Grilla principal de 11 columnas de solo lectura (`tblPtrsPendientesPin`) con desglose explícito de campos: `ITEMPLAN` en texto plano, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.` (Fecha Prevista de Ejecución), `COSTO MAT`, `COSTO MO`, `TOTAL` y `ESTADO` (subestado numérico interno `1` de la PTR activa en obras `EN OBRA`).
* **Fuera del Alcance:**
  * La auditoría económica profunda de la composición de partidas, baremos y análisis de variaciones de cronograma (atendida en `HU-FIJ-250`).
  * El motor de exportación masiva asíncrona a Excel (.xlsx), CSV estructurado e impresión formateada (atendida en `HU-FIJ-251`).
  * Cualquier acción operativa de modificación, mutación de partidas o alteración transaccional de estados.

### 2.2 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA PTR INTERNA PENDIENTE                                                                                                                           [EECC / TDP] [X]|
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA:                                                                                                                                         |
| [TIPO PLANTA: (As-Is legado)]      PROYECTO:                       SUB PROYECTO:                                                   ITEMPLAN:                            |
| [ PLANTA INTERNA (Fijado)    |v]   [ Todos los Proyectos       |v] [ OBRAS B2B CAPEX C.T.                                      |v] [ 25-5476731912                    ] |
| (Deprecado/Omitido en To-Be)       (#cboProyecto)                  (#cboSubproyecto - con autocompletado en caliente)              (#txtItemplan)                       |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                                                  |
| [Q Buscar registros...                     ]                                                   [= 15 Registros |v]   [Imprimir]  [Pantalla Completa]  [Descargar XLS/CSV] |
| (#txtBuscadorRapido)                                                                           (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)     (#btnExportar)     |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE ÓRDENES EN EJECUCIÓN (tblPtrsPendientesPin - 11 Columnas de Solo Lectura):                                                                          |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | ITEMPLAN      | PTR            | SUBPROYECTO                | MDF/NODO            | ZONAL      | EECC     | FEC. EJEC. | COSTO MAT | COSTO MO  | TOTAL     | ESTADO | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| | 25-5476731912 | 2025-960600001 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-03 |  9,450.00 | 30,041.60 | 39,491.60 |      1 | |
| | 25-5843130906 | 2025-951300205 | OBRAS B2B CAPEX C.RI.      | CA-CALLAO           | LIMA OESTE | DOMINION | 2026-02-24 |  1,470.00 |  2,347.00 |  3,817.00 |      1 | |
| | 25-6493886972 | 2025-960600002 | OBRAS B2B CAPEX C.T.       | CUYA-YAURI          | CUZCO      | LARI     | 2025-11-14 |      0.00 | 20,090.32 | 20,090.32 |      1 | |
| | 25-7733413445 | 2025-1580100002| MICROONDAS CAPEX 2026      | ICPI-PISCO          | ICA        | DOMINION | 2026-01-27 |  5,976.00 | 13,941.18 | 19,917.18 |      1 | |
| | 25-9123310680 | 2025-961200004 | OBRAS MAYORISTA OPEX C.T.  | LOIQ-IQUITOS-IQUITOS| IQUITOS    | LARI     | 2025-12-28 |  1,061.32 | 15,705.85 | 16,767.17 |      1 | |
| | 25-9770851729 | 2025-1581500002| MICROONDAS CAPEX 2026      | PICH-CHULUCANAS     | PIURA      | DOMINION | 2026-01-27 |  5,706.00 | 13,377.90 | 19,083.90 |      1 | |
| | 26-1011215798 | 2026-1701300097| OBRAS SERVIDORES CACHE     | ARAR-AREQUIPA PRX   | AREQUIPA   | DOMINION | 2026-06-30 |  1,442.08 |  3,825.61 |  5,267.69 |      1 | |
| | 26-1030621542 | 2026-1691300051| OBRAS OPEX CT MAGDALENA ...| MAU2-SAN MIGUEL LIM | LIMA OESTE | DOMINION | 2026-05-17 |      0.00 |  1,408.20 |  1,408.20 |      1 | |
| +---------------+----------------+----------------------------+---------------------+------------+----------+------------+-----------+-----------+-----------+--------+ |
| Leyenda de diseño Poka-Yoke:                                                                                                                                            |
| [Columna 1: ITEMPLAN en texto plano sin enlace clickeable] | [Columna 4: Cabecera oficial MDF/NODO (central o nodo técnico)]                                            |
| [Columna 7: FEC. EJEC. = Fecha Prevista de Ejecución]      | [Columna 11: ESTADO = Subestado numérico PTR ('1', Itemplan EN OBRA)]                                      |
+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador Control (Estándar Java/.NET) | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `cboProyecto` | `PROYECTO` | Selector Desplegable | No | Filtra las órdenes por proyecto corporativo macro. Dispara `onChange`. | Carga asíncrona de proyectos autorizados de Red Fija. Actualiza reactivamente la grilla. |
| `cboSubproyecto` | `SUB PROYECTO` | Selector con Autocompletado | No | Selector de subproyecto PIN con caja de búsqueda integrada. Dispara `onChange`. | Permite autocompletar nombres largos de subproyectos (ej. `OBRAS B2B CAPEX C.T.`, `MICROONDAS CAPEX 2026`). |
| `txtItemplan` | `ITEMPLAN` | Cuadro de Texto | No | Campo de texto para filtrar por código unívoco de obra. Dispara `onInput` / `onBlur`. | Búsqueda alfanumérica exacta por código de Itemplan (ej. `25-5476731912`). |
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Filtrado reactivo en tiempo real sobre los registros cargados en memoria. Dispara `onInput` con debounce de 300ms. | Coincidencia parcial insensible a mayúsculas/minúsculas sobre cualquier columna visible. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Control del número de registros desplegados por vista. Dispara `onChange`. | Configurado por defecto en "15 Registros". Opciones configurables: 15, 30, 50, 100. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Lanza diálogo de impresión del navegador formateado para reporte tabular. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón de Acción | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Expande la grilla ocultando barras laterales para auditoría intensiva. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Exporta los registros a archivo `.xlsx`. Dispara `onClick`. | Descarga archivo Excel preservando formatos numéricos y financieros. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Exporta los datos a archivo `.csv` en codificación UTF-8. Dispara `onClick`. | Descarga masiva estructurada para procesamiento analítico. |
| `tblPtrsPendientesPin` | Grilla de Órdenes | Grilla DataTable | Sí | Contenedor tabular principal de 11 columnas operativas de solo lectura. | Renderiza el listado paginado (15 reg/página) de órdenes activas de Planta Interna. Permite ordenamiento y búsqueda reactiva. |
| `lblItemplanPlano` | `ITEMPLAN` | Etiqueta de Texto | Sí | Código de Itemplan renderizado en texto plano. | **Sin hipervínculos.** Formato inmutable para preservar la naturaleza de solo lectura (`RN-FIJ-017`). |
| `lblPtr` | `PTR` | Etiqueta de Texto | Sí | Código unívoco de la Petición de Trabajo (ej. `2025-960600001`). | Solo lectura en texto estándar. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Nombre descriptivo de la línea de inversión técnica (ej. `OBRAS B2B CAPEX C.T.`). | Solo lectura. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Código y denominación de la central técnica o sala MDF (ej. `CUYA-YAURI`, `CA-CALLAO`). | Solo lectura. Representa la ubicación física de la infraestructura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Demarcación territorial operativa (ej. `CUZCO`, `LIMA OESTE`). | Solo lectura. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Razón social de la Empresa Colaboradora asignada (ej. `LARI`, `DOMINION`). | Solo lectura. En usuario EECC coincide con su propia razón social. |
| `lblFecEjec` | `FEC. EJEC.` | Fecha (`YYYY-MM-DD`) | Sí | **Fecha Prevista de Ejecución:** Fecha programada para el desarrollo de los trabajos (ej. `2025-11-03`). | Solo lectura (`RN-FIJ-018`). No corresponde a la fecha de pase a obra. |
| `lblCostoMat` | `COSTO MAT` | Decimal Moneda (PEN) | Sí | Importe valorizado acumulado de materiales asignados a la PTR (ej. `9,450.00`). | Solo lectura con separador de miles y dos decimales. |
| `lblCostoMo` | `COSTO MO` | Decimal Moneda (PEN) | Sí | Importe valorizado de mano de obra según partidas y baremos (ej. `30,041.60`). | Solo lectura con separador de miles y dos decimales. |
| `lblTotal` | `TOTAL` | Decimal Moneda (PEN) | Sí | Importe consolidado de la orden: TOTAL = COSTO MAT + COSTO MO (ej. `39,491.60`). | Solo lectura matemática (`RN-FIJ-019`). |
| `lblEstado` | `ESTADO` | Numérico Entero | Sí | Identificador numérico interno del subestado de la PTR activa (ej. `1`) sobre obras en estado `EN OBRA`. | Solo lectura en texto plano. |
| `spnCargaPendientes` | Spinner de Progreso | Spinner UI | No | Indicador visual de espera durante la descarga de órdenes desde el microservicio. | Se activa mientras el backend resuelve la consulta de base de datos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC):** El acceso a la Bandeja de PTR Interna Pendiente exige contar con el **Permiso DB ID `65` (`Bandeja Pendiente PIN`)**, reservado estrictamente a los 5 perfiles autorizados (`DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106] y `TI_SOPORTE` [ID 149]). Los usuarios de EECC únicamente pueden consultar las órdenes asignadas a su empresa colaboradora (`custom:eecc_id`).
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta y visualización de órdenes en la bandeja preserva una estampa de auditoría en bitácora sin mutar ni alterar ningún registro en base de datos.
* **`RN-FIJ-001` (Validación de Itemplan y Existencia Operativa):** Las órdenes consultadas deben pertenecer a Itemplans válidos y registrados en el maestro de obras de Red Fija.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las PTRs listadas corresponden a actividades en centrales, salas técnicas y nodos cerrados sin intervención en vía pública ni licencias municipales.
* **`RN-FIJ-015` (Segmentación Estricta de Planta Interna y Deprecación de Filtro):** Todas las órdenes desplegadas pertenecen exclusivamente a tipología de Planta Interna (`idTipoPlanta = 2`). El selector legacy `"Combo select - TIPO PLANTA"` queda formalmente deprecado y eliminado de la interfaz To-Be, fijando dicho parámetro de manera inmutable en backend.
* **`RN-FIJ-017` (Carácter Estrictamente Informativo y Texto Plano):** La bandeja opera como un tablero de solo lectura para auditoría pasiva. Queda terminantemente prohibida la inclusión de hipervínculos navegables en el código de Itemplan o botones de mutación en fila.
* **`RN-FIJ-018` (Semántica de la Fecha Prevista de Ejecución):** La columna `FEC. EJEC.` refleja exclusivamente la **Fecha Prevista de Ejecución programada en cronograma**. No representa ni debe confundirse con la fecha de pase o transición al estado "EN OBRA".
* **`RN-FIJ-019` (Consistencia Matemática de Costos Totales):** El importe de la columna `TOTAL` debe satisfacer exactamente la igualdad:
  TOTAL = COSTO MAT + COSTO MO

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Notificación de seguridad bloqueante por perfil sin atribuciones).
* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Aviso de expiración del token JWT de sesión activa).
* `MSG-FIJ-691`: *"Su sesión ha expirado, ingrese nuevamente al sistema."* (Aviso de caducidad general de credenciales).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Mensaje informativo desplegado en grilla cuando los criterios no devuelven registros).
* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Confirmación de recuperación conforme de datos tabulares).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    subgraph Usuarios ["1. Usuarios Autorizados (Gestor TDP / EECC)"]
        A(["🟢 Inicio: Consulta y Monitoreo de PTRs PIN"])
        open_page["🖥️ Cargar Bandeja PTR Interna Pendiente (/bandPendientes)"]
        chk_auth{"¿Usuario cuenta con Permiso DB 65 y scope fija:ptr_pendiente_pin:read?"}
        set_filters["🎛️ Configurar Filtros: Proyecto, Subproyecto autocompletable o Itemplan"]
        quick_search["🔍 Opcional: Filtrado reactivo en barra 'Buscar registros...' (debounce 300ms)"]
        view_grid["📋 Visualizar Grilla Principal (11 Columnas de Solo Lectura | Paginación 15 Reg.)"]
        dec_util{"¿Requiere control utilitario de pantalla o reporte?"}
    end

    subgraph Utilitarios ["2. Herramientas Utilitarias y Auditoría Pasiva"]
        op_fullscreen["🖥️ Modo Pantalla Completa (Full Screen)"]
        op_print["🖨️ Imprimir Reporte Tabular"]
        op_export["📥 Descargar Reporte (Excel .xlsx / CSV texto)"]
        read_only_notice["👁️ Inspección Pasiva: Verificar Costo MAT, Costo MO, Total y Fec. Prevista"]
    end

    subgraph FinProceso ["3. Conclusión"]
        end_ok(["🔴 Fin: Monitoreo y Auditoría de Órdenes Concluida"])
        end_err(["⚠️ Fin con Error: Acceso Denegado por Seguridad (MSG-FIJ-742)"])
    end

    A --> open_page
    open_page --> chk_auth
    chk_auth -->|No Autorizado| end_err
    chk_auth -->|Autorizado| set_filters
    set_filters --> quick_search
    quick_search --> view_grid
    view_grid --> read_only_notice
    read_only_notice --> dec_util

    dec_util -->|Pantalla Completa| op_fullscreen
    dec_util -->|Imprimir| op_print
    dec_util -->|Exportar Excel/CSV| op_export
    dec_util -->|Solo Consulta| end_ok

    op_fullscreen --> end_ok
    op_print --> end_ok
    op_export --> end_ok
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Arquitectura Reactiva en Angular 18+ y Manejo de Estado
* **Manejo Reactivo mediante Angular Signals:** La interfaz gestiona el estado de consulta mediante un signal `ptrsPendientesSignal` enlazado reactivamente a un `FormGroup` que contiene los tres filtros superiores (`proyectoCtrl`, `subproyectoCtrl`, `itemplanCtrl`).
* **Búsqueda Autocompletable de Subproyectos:** El control `cboSubproyecto` implementa un observable `valueChanges` con operador `debounceTime(250)` para filtrar la lista de subproyectos conforme el usuario digita términos clave (ej. "CAPEX", "MICROONDAS").
* **Búsqueda Reactiva en Memoria (`txtBuscadorRapido`):** El cuadro de búsqueda en la cabecera de la grilla ejecuta un filtrado interactivo en el cliente sobre el set de registros cargados, evaluando coincidencias en minúsculas en cualquiera de las 11 columnas.
* **Paginador Fijo por Defecto:** El componente `MatPaginator` se inicializa con `pageSize = 15`, permitiendo alternar a 30, 50 o 100 registros según la preferencia del auditor.

### 5.2 Estricto Formato de Texto Plano en Itemplan (Poka-Yoke Anti-Drift)
A diferencia de otras bandejas operativas donde el Itemplan es un enlace clickeable que redirige a la consola unificada de control de obra (`detalle_obra.md`), en la Bandeja de PTR Interna Pendiente el código se renderiza estrictamente en texto plano (`lblItemplanPlano`). Esta medida protege al analista de navegación accidental fuera de su contexto de fiscalización durante revisiones masivas de carteras vivas.

### 5.3 Consistencia Matemática de Costos y Semántica Temporal
* **Relación Matemática:** Cada fila renderiza el cálculo verificado:
  TOTAL = COSTO MAT + COSTO MO
  Los montos se formatean con separador de miles y dos decimales en moneda Soles (PEN).
* **Semántica de `FEC. EJEC.`:** La etiqueta y tooltip explican formalmente que se trata de la **Fecha Prevista de Ejecución** (compromiso de cronograma en obra), desestimando cualquier interpretación errónea como fecha de pase a obra.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Filtrado por Subproyecto con Autocompletado y Cabecera MDF/NODO)
1. El Gestor de Integratel o contratista EECC accede a la ruta `/bandPendientes`.
2. El sistema valida el Permiso DB ID 65 y recupera los catálogos iniciales inyectando automáticamente `idTipoPlanta = 2`.
3. El usuario selecciona en `cboSubproyecto` la opción "OBRAS B2B CAPEX C.T.".
4. La grilla `tblPtrsPendientesPin` se actualiza desplegando las órdenes en ejecución activas con paginación de 15 registros.
5. El usuario verifica en la columna 4 la cabecera `MDF/NODO` con valores reales de centrales técnicas (ej. `CUYA-YAURI`, `CA-CALLAO`).
6. El código de Itemplan se presenta en texto plano inmutable sin enlaces clickeables.

### 6.2 Caso de Uso de Búsqueda Puntual (Localización Unívoca por Itemplan)
1. El operador necesita auditar una obra específica de Planta Interna.
2. Ingresa en `txtItemplan` el código "25-5843130906" y presiona Enter o dispara `onBlur`.
3. La grilla filtra instantáneamente la vista mostrando únicamente la orden "2025-951300205".
4. El operador corrobora que el MDF/NODO sea "CA-CALLAO", la Zonal "LIMA OESTE", la EECC "DOMINION", la fecha prevista "2026-02-24" y el estado numérico "1".

### 6.3 Caso de Uso de Búsqueda Rápida en Grilla
1. El usuario tiene cargadas 15 órdenes en la vista activa.
2. En `txtBuscadorRapido`, digita "MICROONDAS".
3. Con un retardo de 300ms, la grilla filtra en caliente las filas mostrando únicamente aquellas que contienen dicho término en el subproyecto.

### 6.4 Caso de Uso de Excepción (Búsqueda sin Coincidencias)
1. El usuario aplica una combinación de filtros de Proyecto y Subproyecto que no cuenta con órdenes activas en cartera.
2. El sistema responde con un set vacío.
3. La grilla oculta las filas y despliega en el cuerpo central el mensaje informativo `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."*

### 6.5 Caso de Uso de Seguridad (Bloqueo por Omisión de Permiso DB 65)
1. Un usuario no autenticado o cuyo perfil técnico no cuente con el Permiso DB ID 65 intenta acceder a `/bandPendientes`.
2. El enrutador intercepta la navegación y evalúa las atribuciones.
3. Se deniega el acceso con `HTTP 403 Forbidden` y se presenta la notificación de seguridad `MSG-FIJ-742`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-249 @smoke @happy_path
Escenario: Consulta y filtrado de PTRs por Subproyecto con cabecera MDF/NODO y texto plano
  Dado que el usuario autenticado con scope "fija:ptr_pendiente_pin:read" accede a "/bandPendientes"
  Cuando selecciona el Subproyecto "OBRAS B2B CAPEX C.T."
  Entonces el microservicio backend consulta las órdenes activas inyectando automáticamente idTipoPlanta = 2
  Y la interfaz no renderiza ningún selector para "TIPO PLANTA"
  Y despliega la tabla "tblPtrsPendientesPin" estructurada en 11 columnas con paginación de 15 registros por vista
  Y la columna 4 presenta la cabecera oficial "MDF/NODO" mostrando identificadores como "CUYA-YAURI"
  Y la columna ITEMPLAN presenta el código en texto plano inmutable sin enlaces clickeables.

@HU-FIJ-249 @functional @data_verification
Escenario: Verificación de datos de producción y consistencia de montos
  Dado que la grilla carga la orden "2025-960600001" vinculada al Itemplan "25-5476731912"
  Entonces verifica que el Subproyecto sea "OBRAS B2B CAPEX C.T."
  Y el MDF/NODO corresponda a "CUYA-YAURI", la Zonal sea "CUZCO" y la EECC sea "LARI"
  Y la columna "FEC. EJEC." muestre "2025-11-03" como fecha prevista de ejecución
  Y el COSTO MAT sea "9,450.00" y el COSTO MO sea "30,041.60"
  Y el TOTAL compute exactamente "39,491.60" cumpliendo la regla RN-FIJ-019
  Y el ESTADO muestre el código numérico "1".

@HU-FIJ-249 @negative @security
Escenario: Bloqueo de acceso por omisión de Permiso DB 65
  Dado que un usuario sin el permiso DB 65 ni scope "fija:ptr_pendiente_pin:read" intenta ingresar a "/bandPendientes"
  Cuando el sistema evalúa sus credenciales
  Entonces deniega el acceso con error HTTP 403 Forbidden
  Y presenta la notificación de seguridad "MSG-FIJ-742".

@HU-FIJ-249 @alternative @itemplan_search
Escenario: Búsqueda unívoca por código de Itemplan
  Dado que el operador requiere auditar una obra específica
  Cuando ingresa en "txtItemplan" el código "25-5843130906"
  Entonces la grilla se filtra instantáneamente mostrando únicamente la PTR "2025-951300205"
  Y visualiza en MDF/NODO el valor "CA-CALLAO" y Zonal "LIMA OESTE".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Carácter de la Evidencia | Descripción del Contenido y Componentes Validados |
| :--- | :---: | :--- |
| [`assets/Bandeja PTR Interna Pendiente.png`](assets/Bandeja%20PTR%20Interna%20Pendiente.png) | **Evidencia Real de Producción** | Captura oficial de la Bandeja PTR Interna Pendiente en producción (`/bandPendientes`). Valida la cabecera superior con los filtros de Proyecto, Subproyecto autocompletable e Itemplan; la presencia legacy del control "TIPO PLANTA" que queda formalmente deprecado; la barra utilitaria (buscador en grilla, selector de 15 registros por defecto, impresora, pantalla completa y descarga); y la grilla de 11 columnas operativas (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `ESTADO`) con identificadores reales de centrales técnicas (`CUYA-YAURI`, `CA-CALLAO`, `ICPI-PISCO`, `LOIQ-IQUITOS-IQUITOS`, `PICH-CHULUCANAS`, `ARAR-AREQUIPA PRX`, `MAU2-SAN MIGUEL LIM`). |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores del Módulo:**
  * [planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md): Flujo macro de ejecución física y certificación de Planta Interna.
  * [bandeja_aprobacion_interna_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md): Bandeja de aprobación técnica de cotización previa al pase a `EN OBRA`.
* **Historias Hijas Relacionadas (Desacoplamiento INVEST bajo Épica Madre HL-133):**
  * `HU-FIJ-250`: Auditoría económica profunda y control de fechas previstas en órdenes de Planta Interna.
  * `HU-FIJ-251`: Tablero de solo lectura y herramientas de exportación masiva a Excel/CSV e impresión formateada.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de roles RBAC y perfiles de seguridad ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Requerimiento estructurado a partir del input homologado `HU-FIJ-249-input.md` y flujo oficial `FL-FIJ-RT-BANDPENDIENTES`, catálogo de 11 columnas y cabecera `MDF/NODO` verificado con captura de producción, directiva de deprecación del control legacy "TIPO PLANTA" confirmada, reglas de negocio catalogadas (`RN-FIJ-015`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`) y delimitación estricta de alcance frente a historias hermanas.
* **DoD Funcional:** 4 escenarios BDD Gherkin especificados cubriendo happy path, verificación de datos reales de producción, seguridad RBAC y búsqueda unívoca por Itemplan; diagrama Mermaid con sintaxis Poka-Yoke; cero tags HTML; cero tabs; frontera funcional respetada sin mención de entidades de base de datos; y suite generada con estado `Generated`.
