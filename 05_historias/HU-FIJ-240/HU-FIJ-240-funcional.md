---
id: HU-FIJ-240
title: "Especificación Funcional: Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación"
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
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-240 — Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) autorizado (`TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `MAYORISTA_GESTOR`, `TERRITORIO_INGENIERIA_JEFE`, `DESPLIEGUE_REDES_JEFE`, `CALIDAD_JEFE`, `CALIDAD_BUCLE_GESTOR`, `CALIDAD_BUCLE_GESTOR_APROBADOR`, `CALIDAD_SBEFLM_GESTOR`, `CALIDAD_SBEFLM_GESTOR_APROBADOR`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE` o `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de aprobación de Planta Interna (`/aprobInterna`), delimitar las obras pendientes mediante 6 filtros relacionales y un buscador dinámico en tiempo real, visualizar una grilla paginada de 13 columnas operativas con normalización del subestado de cotización/PTR a insignia descriptiva To-Be (`Pendiente de Validación` sobre Itemplans en `DISEÑO`), e inspeccionar el desglose financiero de partidas en el modal interactivo "COTIZACIÓN" con cálculo algorítmico verificado de Mano de Obra y Materiales.
* **Para:** Fiscalizar exhaustivamente los costos, baremos y metrados de las propuestas económicas formuladas por las empresas colaboradoras antes de emitir cualquier dictamen resolutivo, asegurando la consistencia tarifaria y previniendo sobrecostos presupuestales.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el ciclo de vida de Planta Interna ([planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md)), tras la formulación técnica de la cotización por parte de la contratista en la Bandeja de Cotización ([bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md)), el expediente avanza al **Hito 9.3: Validación de Cotización**. Esta instancia constituye la compuerta de gobernanza financiera previa al compromiso presupuestal y la emisión de órdenes de compra (OC).

El módulo de Bandeja de Aprobación PIN (`/aprobInterna`) proporciona a los gestores de Integratel una consola centralizada de fiscalización pasiva que consolida la cartera viva de expedientes cotizados, permite el filtrado multicriterio y habilita la apertura de una vista modal analítica para auditar el cálculo de cada partida técnica.

### 2.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE APROBACION INTERNA                                                                                           [TDP Gestor] [X] |
+------------------------------------------------------------------------------------------------------------------------------------------+
| PANEL SUPERIOR DE FILTROS MULTICRITERIO (2 Filas x 3 Columnas):                                                                          |
|                                                                                                                                          |
| SUB PROYECTO:                           EECC:                                   ZONAL:                                                   |
| [ Seleccionar Subproyecto           |v] [ Seleccionar EECC                  |v] [ Seleccionar Zonal                      |v]             |
| (#cboSubproyecto)                       (#cboEmpresaColaboradora)               (#cboZonal)                                              |
|                                                                                                                                          |
| MES PREVISTO EJECUCION:                 AREA:                                   USUARIO:                                                 |
| [ Seleccionar Mes Previsto          |v] [ Seleccionar Área (MO_PIN/...)     |v] [ Seleccionar Gestor Asignado            |v]             |
| (#cboMesPrevisto)                       (#cboArea)                              (#cboUsuario)                                            |
|                                                                                                                                          |
+------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS DE TABLA:                                                                                                          |
| [Q Buscar registros...                     ]                           [= 15 Registros |v]   [Imprimir]  [Pantalla Comp.]  [Descargar]   |
| (#txtBuscadorRapido)                                                   (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)  (#btnExport)  |
+------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE COTIZACIONES PENDIENTES (tblCotizacionesPin - 13 Columnas Operativas):                                               |
| +--------+---------------+---------------+--------------------+---------------+----------+-------+---------+------------+----------+ |
| | ACCIÓN | PTR           | ITEM PLAN     | PROYECTO           | SUB PROY      | ZONAL    | EECC  | DES.AREA| FEC.PREV.  | VALOR MAT| |
| +--------+---------------+---------------+--------------------+---------------+----------+-------+---------+------------+----------+ |
| | [V][$] | 2019-25060013 | 19-2520600013 | PIN INDOOR/OUTDOOR | ADECUACIONES..| ICA      | LARI  | MO_PIN  | 2020-01-01 |     0.00 | |
| | [V][$] | 2019-26110103 | 19-2611100110 | PIN CREC.Y DESARR. | VIDEO DIGITAL | LIMA OEST| COBRA | MO_PIN  | 2019-12-28 | 4,168.50 | |
| | [V][$] | 2019-26110104 | 19-2611100113 | PIN CREC.Y DESARR. | VIDEO DIGITAL | LIMA OEST| COBRA | MO_PIN  | 2019-12-28 | 4,367.00 | |
| | [V][$] | 2019-26110105 | 19-2611100112 | PIN CREC.Y DESARR. | VIDEO DIGITAL | LIMA OEST| COBRA | MO_PIN  | 2019-12-28 | 4,565.50 | |
| | [V][$] | 2019-26110106 | 19-2611100114 | PIN CREC.Y DESARR. | VIDEO DIGITAL | LIMA OEST| COBRA | MO_PIN  | 2019-12-28 | 4,764.00 | |
| | [V][$] | 2019-26110107 | 19-2611100115 | PIN CREC.Y DESARR. | VIDEO DIGITAL | LIMA OEST| COBRA | MO_PIN  | 2019-12-28 |   794.00 | |
| +--------+---------------+---------------+--------------------+---------------+----------+-------+---------+------------+----------+ |
| (Columnas de Cierre Financiero por Fila: VALOR MO: S/ 129.57 | TOTAL: S/ 129.57 | ESTADO: [ Pendiente de Validación ])                  |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Disposición Visual del Modal Emergente "COTIZACIÓN" (Wireframe Conceptual Markdown)

```text
+------------------------------------------------------------------------------------------------------------------------------------------+
| [VENTANA MODAL: COTIZACIÓN] (mdlDetalleCotizacion)                                                                                       |
+------------------------------------------------------------------------------------------------------------------------------------------+
| CABECERA DEL MODAL (Banner Azul Corporativo): COTIZACIÓN                                                                                 |
|                                                                                                                                          |
| TABLA ANALÍTICA DE PARTIDAS (tblPartidasCotizacion - 8 Columnas Técnicas):                                                               |
| +------------------------------------+--------+--------+----------+----------+------------+-----------+----------+                       |
| | ACTIVIDAD                          | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL    |                       |
| +------------------------------------+--------+--------+----------+----------+------------+-----------+----------+                       |
| | TECHNICAL SITE SURVEY RESIDENCIAL  |  43.19 |      3 |        1 |   129.57 |          0 |      0.00 |   129.57 |                       |
| +------------------------------------+--------+--------+----------+----------+------------+-----------+----------+                       |
|                                                                                                                                          |
| FÓRMULAS ALGORÍTMICAS DE LIQUIDACIÓN DE LA PARTIDA:                                                                                      |
| • Costo Mano de Obra: COSTO MO  = PRECIO (43.19) * BAREMO (3) * CANTIDAD (1) = 129.57                                                     |
| • Costo Materiales:   COSTO MAT = PRECIO KIT (0) * CANTIDAD (1)              = 0.00                                                      |
| • Monto Total:        TOTAL     = COSTO MO (129.57) + COSTO MAT (0.00)       = 129.57                                                    |
|                                                                                                                                          |
| ACCIONES DE CIERRE DEL MODAL:                                                                                                            |
|                                                                                                                        [ Cerrar ]        |
|                                                                                                                (#btnCerrarModalDetalle)  |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.3 Matriz de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

#### Zona A: Panel Superior de Filtros Multicriterio (Tarjeta 2x3)

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Selector Desplegable | No | Filtra por subproyecto técnico activo. Dispara `onChange`. | Carga asíncrona de subproyectos de Planta Interna. Actualiza reactivamente la grilla. |
| `cboEmpresaColaboradora` | `EECC` | Selector Desplegable | No | Filtra por la Empresa Colaboradora asignada. Dispara `onChange`. | Lista contratas homologadas (`LARI`, `COBRA`, `DOMINION`, etc.). |
| `cboZonal` | `ZONAL` | Selector Desplegable | No | Filtra por demarcación zonal operativa. Dispara `onChange`. | Zonas territoriales (`ICA`, `LIMA OESTE`, `AREQUIPA`, etc.). |
| `cboMesPrevisto` | `MES PREVISTO EJECUCION` | Selector Desplegable | No | Filtra por mes programado de ejecución. Dispara `onChange`. | 12 meses cronológicos de calendario. |
| `cboArea` | `AREA` | Selector Desplegable | No | Filtra por área presupuestal (`MO_PIN`, `MAT_PIN`, `TODOS`). Dispara `onChange`. | Permite aislar mano de obra o materiales. |
| `cboUsuario` | `USUARIO` | Selector Desplegable | No | Filtra por gestor técnico asignado. Dispara `onChange`. | Lista gestores con Permiso DB ID 59. |

#### Zona B: Barra de Herramientas de la Grilla (Toolbar)

| Identificador Control | Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|---|:---:|---|---|
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Búsqueda reactiva instantánea sobre columnas visibles. Dispara `onInput` con debounce de 300 ms. | Coincidencia parcial insensible a mayúsculas/minúsculas en Itemplan, PTR, Proyecto o Contrata. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Control del tamaño de página visible. Dispara `onChange`. | Opciones: 15, 30, 50, 100 registros. Por defecto 15. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara `onClick`. | Abre diálogo de impresión del navegador optimizado para reporte tabular. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón Toggle | No | Maximiza la grilla a pantalla completa. Dispara `onClick`. | Oculta menús para auditoría intensiva de expedientes. |
| `btnExportarExcelCsv` | Ícono Descarga | Botón Menú | No | Menú de descarga en formatos analíticos. Dispara `onClick`. | Exporta los registros a `.xlsx` o `.csv` en codificación UTF-8. |

#### Zona C: Grilla Principal de Cotizaciones (`tblCotizacionesPin` - 13 Columnas Operativas)

| N° Col. | Cabecera Oficial | Identificador Control | Tipo de Control | Función Operativa y Validación |
|:---:|---|---|---|---|
| **1** | `ACCIÓN` | `btnValidacion` / `btnDetalleCotizacion` | Botones de Ícono | `btnValidacion`: Botón con check `[✔]`, formalizado en el diseño To-Be como **"Validación"** (As-Is legado: 'Aprobación', abre modal de dictamen resolutivo en `HU-FIJ-241`/`HU-FIJ-242`). `btnDetalleCotizacion`: Rectángulo verde con dólar `[$]` (abre `mdlDetalleCotizacion`). |
| **2** | `PTR` | `lblColPtr` | Etiqueta de Texto | Código unívoco de la Petición de Trabajo (ej. `2019-25060013`). |
| **3** | `ITEM PLAN` | `lblColItemplan` | Etiqueta de Texto | Código unívoco de 10 dígitos del Plan de Obra (ej. `19-2520600013`). |
| **4** | `PROYECTO` | `lblColProyecto` | Etiqueta de Texto | Denominación del proyecto corporativo de red fija (ej. `PIN INDOOR/OUTDOOR`). |
| **5** | `SUB PROY` | `lblColSubproyecto` | Etiqueta de Texto | Nombre del subproyecto técnico (ej. `ADECUACIONES INDOOR/OUTDOOR`). |
| **6** | `ZONAL` | `lblColZonal` | Etiqueta de Texto | Demarcación territorial de la central o sala técnica (ej. `ICA`). |
| **7** | `EECC` | `lblColEecc` | Etiqueta de Texto | Razón social de la Empresa Colaboradora asignada (ej. `LARI`, `COBRA`). |
| **8** | `DES. AREA` | `lblColDesArea` | Etiqueta de Texto | Área presupuestal de ejecución (ej. `MO_PIN`). |
| **9** | `FEC. PREVISTA` | `lblColFecPrevista` | Etiqueta Fecha | Fecha programada de ejecución en formato `YYYY-MM-DD` (ej. `2020-01-01`). |
| **10** | `VALOR MAT` | `lblColValorMat` | Decimal Moneda (PEN) | Costo acumulado de materiales cotizados (ej. `0.00`). Formato `S/ #,##0.00`. |
| **11** | `VALOR MO` | `lblColValorMo` | Decimal Moneda (PEN) | Costo acumulado de mano de obra según baremos (ej. `129.57`). Formato `S/ #,##0.00`. |
| **12** | `TOTAL` | `lblColTotal` | Decimal Moneda (PEN) | Costo consolidado de la orden: $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$ (ej. `129.57`). |
| **13** | `ESTADO` | `bdgEstadoCotizacion` | Insignia / Badge | Normalización visual To-Be: Traduce el código numérico legacy `01` de la cotización/PTR (Itemplan en estado canónico `DISEÑO` [`ID 2`]) a insignia `Pendiente de Validación`. |

#### Zona D: Modal Emergente de Auditoría "COTIZACIÓN" (`mdlDetalleCotizacion`)

| N° Col. | Cabecera en Modal | Identificador Control | Tipo de Control | Comportamiento y Validación Algorítmica |
|:---:|---|---|---|---|
| **1** | `ACTIVIDAD` | `lblColActividad` | Etiqueta de Texto | Descripción normalizada de la partida técnica (ej. `TECHNICAL SITE SURVEY RESIDENCIAL`). |
| **2** | `PRECIO` | `lblColPrecio` | Decimal Moneda (PEN) | Tarifa unitaria base contractual pactada con la contrata (ej. `43.19`). |
| **3** | `BAREMO` | `lblColBaremo` | Numérico Factor | Factor multiplicador técnico de baremo (ej. `3`). |
| **4** | `CANTIDAD` | `lblColCantidad` | Numérico Entero | Volumen o metrado solicitado por la contrata (ej. `1`). |
| **5** | `COSTO MO` | `lblColCostoMo` | Decimal Moneda (PEN) | Mano de obra calculada: $\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$ (ej. `129.57`). |
| **6** | `PRECIO KIT` | `lblColPrecioKit` | Decimal Moneda (PEN) | Precio unitario del kit estándar de materiales (ej. `0.00`). |
| **7** | `COSTO MAT` | `lblColCostoMat` | Decimal Moneda (PEN) | Materiales calculados: $\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$ (ej. `0.00`). |
| **8** | `TOTAL` | `lblColTotalPartida` | Decimal Moneda (PEN) | Total de partida: $\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$ (ej. `129.57`). |
| **Pie** | `Cerrar` | `btnCerrarModalDetalle` | Botón Secundario | Cierra el diálogo modal sin alterar ningún dato y retorna el control a la grilla. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y SoD):** Acceso restringido exclusivamente al universo de 14 perfiles técnicos TDP con Permiso DB ID 59. Prohibición expresa y absoluta a perfiles de contratas colaboradoras EECC (`TERRITORIO_INGENIERIA_CONTRATAS` [127] y `DESPLIEGUE_REDES_CONTRATAS` [107]). Quien formula la cotización técnica no puede auditar ni emitir dictámenes sobre sus propias propuestas económicas.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda apertura de la bandeja, aplicación de filtros, consulta analítica de partidas y exportación de archivos se registra en los logs de auditoría pasiva, preservando la inmutabilidad de los expedientes.
* **`RN-FIJ-001` (Validación de Itemplan y Existencia Operativa):** Las órdenes consultadas pertenecen a Itemplans válidos registrados en el maestro general de obras de Red Fija y se encuentran en fase de cotización pendiente de dictamen.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las intervenciones se desarrollan en centrales telefónicas, salas técnicas y MDFs cerrados sin requerimiento de gestión de licencias municipales en esta etapa.
* **`RN-FIJ-015` (Segmentación Estricta de Planta Interna):** Todas las órdenes listadas pertenecen exclusivamente a Planta Interna (`idTipoPlanta = 2`).
* **`RN-FIJ-017` (Carácter Estrictamente Informativo):** La bandeja y el modal operan como herramientas de solo lectura. Queda prohibida la edición de partidas, precios o cantidades en esta vista.

### 3.2 Mensajería Oficial del Sistema

* `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Alerta de seguridad ante intentos de acceso no autorizados o perfiles SoD).
* `MSG-GLO-004`: `"No se encontraron cotizaciones pendientes con los criterios de búsqueda seleccionados."` (Mensaje informativo cuando la consulta no retorna registros).
* `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Notificación de caducidad de token JWT).
* `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Notificación de falta de scope).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor TDP accede a /aprobInterna"]) --> CheckAuth{"¿Cuenta con Permiso DB 59 y Scope fija:aprobacion_pin:read?"}
    
    CheckAuth -->|No| DenyAccess["🔴 Acceso Denegado: MSG-FIJ-711 - Bloqueo de vista por SoD"]
    DenyAccess --> EndErr(["🔴 Fin: Bloqueo de Seguridad"])
    
    CheckAuth -->|Sí| LoadFilters["Cargar catálogos de filtros: Subproyecto, EECC, Zonal, Mes, Área, Usuario"]
    LoadFilters --> FetchGrid["Consultar cotizaciones de Planta Interna (Itemplan en DISEÑO - subestado Pendiente de Validación)"]
    
    FetchGrid --> RenderGrid["Renderizar grilla tblCotizacionesPin con 13 columnas operativas y paginador de 15 reg"]
    
    RenderGrid --> UserAction{"¿Qué acción ejecuta el Gestor?"}
    
    UserAction -->|Filtrar / Buscar| ApplyFilter["Aplica selectores superiores o txtBuscadorRapido"]
    ApplyFilter --> FetchGrid
    
    UserAction -->|Exportar| ExportData["Presiona btnExportarExcelCsv para generar archivo .xlsx o .csv"]
    ExportData --> RenderGrid
    
    UserAction -->|Auditar Partidas| ClickDollar["Clic en botón verde '$' (btnDetalleCotizacion)"]
    ClickDollar --> OpenModal["Abrir modal mdlDetalleCotizacion: Título COTIZACIÓN con tabla de 8 columnas"]
    
    OpenModal --> AuditFormulas["Verificar fórmulas: COSTO MO = PRECIO * BAREMO * CANTIDAD, TOTAL = MO + MAT"]
    AuditFormulas --> CloseModal["Clic en botón 'Cerrar' (btnCerrarModalDetalle)"]
    CloseModal --> RenderGrid
    
    UserAction -->|Resolver Dictamen| NextStep["Clic en botón 'Validación' [✔] (btnValidacion)"]
    NextStep --> ResolveProcess(["🟢 Derivación: Resolver en HU-FIJ-241 (Aprobar) o HU-FIJ-242 (Rechazar)"])
```

---

## 5. Prototipos y Estados To-Be de la Interfaz

### 5.1 Normalización del Estado Operativo (Hallazgo As-Is vs Directiva To-Be)

* **Comportamiento As-Is Legado:** En el sistema actual, la columna `ESTADO` despliega el identificador numérico interno crudo de la base de datos (por ejemplo, valor numérico `01`).
* **Directiva To-Be Homologada:** En la interfaz Angular 18+, el valor `01` se traduce a una insignia visual (*badge*) descriptiva con bordes redondeados y tipografía legible:
  * ID `01` (cotización/PTR sobre Itemplan en `DISEÑO` [`ID 2`]) $\longrightarrow$ Badge: `Pendiente de Validación` (fondo ámbar claro, texto ámbar oscuro).
  * La presentación en pantalla preserva los 7 estados oficiales de Itemplan en [planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md) (evitando crear estados ficticios como `"COTIZADO"`), mientras el payload de servicio envía `idEstadoPlan: 2` (`"DISEÑO"`), el código crudo `01` de la cotización/PTR y `descripcionEstado: "Pendiente de Validación"`.

### 5.2 Comportamiento de Fórmulas y Conciliación Financiera en Modal

El modal `COTIZACIÓN` comprueba y garantiza la coherencia financiera entre el detalle de partidas y la fila resumen de la grilla:
1. **Costo Mano de Obra por Partida:** $\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$ ($43.19 \times 3 \times 1 = 129.57$).
2. **Costo Materiales por Partida:** $\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$ ($0.00 \times 1 = 0.00$).
3. **Total Partida:** $\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$ ($129.57 + 0.00 = 129.57$).
4. **Conciliación Bidireccional:** La sumatoria de `COSTO MO` de las partidas del modal coincide exactamente con `VALOR MO` de la grilla; la sumatoria de `COSTO MAT` coincide con `VALOR MAT`; y la sumatoria de `TOTAL` coincide con la columna `TOTAL` de la fila.

---

## 6. Escenarios Operativos y Casos de Uso

### 6.1 Caso de Uso Principal (Happy Path: Auditoría de Cotización)
1. El gestor TDP accede a la Bandeja de Aprobación PIN (`/aprobInterna`).
2. El sistema valida el scope `fija:aprobacion_pin:read` y carga las cotizaciones pendientes.
3. El usuario aplica filtros combinados (ej. Subproyecto: `ADECUACIONES INDOOR/OUTDOOR`, Zonal: `ICA`).
4. La grilla actualiza las 13 columnas operativas mostrando la insignia `Pendiente de Validación`.
5. El gestor localiza el Itemplan `19-2520600013` (PTR `2019-25060013`) y pulsa el botón "$".
6. El sistema abre el modal `mdlDetalleCotizacion` y despliega la partida `TECHNICAL SITE SURVEY RESIDENCIAL` con tarifa `43.19`, baremo `3`, cantidad `1` y total `129.57`.
7. El gestor audita la consistencia financiera y pulsa "Cerrar" para retornar a la grilla.

### 6.2 Caso de Uso Alternativo (Búsqueda Rápida y Paginación)
1. El gestor ingresa el texto `2019-26110103` en `txtBuscadorRapido`.
2. Con debounce de 300 ms, la grilla filtra en tiempo real la orden de la contrata `COBRA` en Zonal `LIMA OESTE`.
3. El gestor ajusta la paginación a `50 Registros` para ampliar la vista sin recargar la página.

### 6.3 Caso de Uso Alternativo (Exportación Analítica)
1. El gestor pulsa el botón utilitario `btnExportarExcelCsv`.
2. Selecciona la opción Excel; el sistema descarga un archivo estructurado `.xlsx` con las 13 columnas y valores numéricos preservados.

### 6.4 Caso de Uso de Excepción (Intento de Acceso por Contratista SoD)
1. Un usuario autenticado con perfil de contrata (`TERRITORIO_INGENIERIA_CONTRATAS`) intenta ingresar a la ruta `/aprobInterna`.
2. El sistema identifica la violación de política SoD (`RN-GLO-001`), bloquea el acceso con HTTP 403 y emite el mensaje `MSG-FIJ-711`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-FIJ-240 @smoke @happy_path
Escenario: Carga exitosa, aplicación de filtros combinados y visualización de cotizaciones
  Dado que el usuario con rol "TERRITORIO_INGENIERIA_PIN_GESTOR" y scope "fija:aprobacion_pin:read" está autenticado
  Y existen cotizaciones de Planta Interna pendientes de evaluación registradas para Itemplans en estado "DISEÑO"
  Cuando accede a la ruta "/aprobInterna" y selecciona el Subproyecto "ADECUACIONES INDOOR/OUTDOOR" y Zonal "ICA"
  Entonces el sistema consulta las cotizaciones que cumplen ambos criterios
  Y renderiza la grilla "tblCotizacionesPin" mostrando las 13 columnas operativas
  Y la columna Estado muestra la insignia visual "Pendiente de Validación" en lugar del ID numérico "01"
  Y los montos de "VALOR MAT", "VALOR MO" y "TOTAL" se presentan formateados en moneda nacional.

@HU-FIJ-240 @happy_path @modal_cotizacion
Escenario: Inspección analítica de partidas y verificación de fórmulas en modal "$"
  Dado que el gestor visualiza en la grilla el Itemplan "19-2520600013" con PTR "2019-25060013", VALOR MAT "0.00" y VALOR MO "129.57"
  Cuando hace clic en el botón "$" de la columna Acción
  Entonces el sistema abre el modal interactivo "mdlDetalleCotizacion" con el título "COTIZACIÓN"
  Y lista las partidas técnicas en la tabla "tblPartidasCotizacion" detallando:
    | ACTIVIDAD                         | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL  |
    | TECHNICAL SITE SURVEY RESIDENCIAL | 43.19  | 3      | 1        | 129.57   | 0          | 0.00      | 129.57 |
  Y al hacer clic en "btnCerrarModalDetalle" el modal se cierra preservando la vista de la grilla.

@HU-FIJ-240 @negative @security
Escenario: Bloqueo de acceso por perfil no autorizado o contratista EECC (SoD)
  Dado que un usuario autenticado con perfil de contrata "TERRITORIO_INGENIERIA_CONTRATAS" intenta acceder a "/aprobInterna"
  Cuando el sistema evalúa sus permisos y scopes
  Entonces bloquea el acceso en frontend y backend por política de segregación de funciones (SoD)
  Y muestra la notificación de seguridad "MSG-FIJ-711" impidiendo la visualización de datos de cotización.

@HU-FIJ-240 @alternative @export
Escenario: Exportación de datos de la grilla a formato Excel y CSV
  Dado que el gestor cuenta con 45 cotizaciones filtradas en la grilla "tblCotizacionesPin"
  Cuando presiona el botón "btnExportarExcelCsv" y selecciona Excel
  Entonces el sistema genera y descarga un archivo ".xlsx" con las 13 columnas y los valores financieros íntegros
  Y cuando selecciona exportar CSV descarga el archivo ".csv" con codificación UTF-8 sin truncamiento de información.
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Descripción del Contenido | Componentes Validados |
| :--- | :--- | :--- |
| [`assets/Filtros y tabla principal.png`](assets/Filtros%20y%20tabla%20principal.png) | Captura de pantalla real de la Bandeja de Aprobación PIN en producción (`/aprobInterna`). | Valida el título institucional `BANDEJA DE APROBACION INTERNA`, los 6 filtros superiores (2x3), la toolbar utilitaria (buscador, paginador de 15 registros, descarga) y la grilla de 13 columnas operativas (`ACCIÓN` con `[✔]` y `[$]`, `PTR`, `ITEM PLAN`, `PROYECTO`, `SUB PROY`, `ZONAL`, `EECC`, `DES. AREA`, `FEC. PREVISTA`, `VALOR MAT`, `VALOR MO`, `TOTAL` y `ESTADO`). |
| [`assets/Detalle Cotización.png`](assets/Detalle%20Cotizaci%C3%B3n.png) | Captura de pantalla real del modal `COTIZACIÓN` desplegado al presionar el botón `[$]`. | Valida la cabecera azul `COTIZACIÓN`, la grilla de 8 columnas analíticas (`ACTIVIDAD`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL`), la formulación algorítmica de la partida `TECHNICAL SITE SURVEY RESIDENCIAL` (`43.19 * 3 * 1 = 129.57`) y el botón `Cerrar`. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores:**
  * [bandeja_cotizacion_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_cotizacion_pin.md) (Hito 9.2: Cotización de Obra por la EECC).
* **Flujos Sucesores e Historias Hijas:**
  * `HU-FIJ-241`: Dictamen Aprobatorio de Cotización PIN y Disparo Automático de Solicitud de Creación OC (Hito 9.4).
  * `HU-FIJ-242`: Dictamen de Rechazo de Cotización PIN y Retorno Automático a Bandeja de EECC.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo de actores, roles RBAC y scopes OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)).

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional:** Insumo técnico completo y validado en producción, 6 filtros definidos, grilla de 13 columnas y modal de 8 columnas mapeados con evidencias reales, fórmulas matemáticas de liquidación conciliadas.
* **DoD Funcional:** 4 escenarios BDD Gherkin especificados, validación de políticas SoD incorporada, wireframes ASCII contrastados con las capturas de producción, suite de archivos generada en `05_historias/HU-FIJ-240/` con status `Generated`.
