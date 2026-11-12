---
id: HU-FIJ-243
title: "Especificación Funcional: Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-FIJ-011
  - RN-FIJ-017
  - RN-FIJ-020
status: Validado_Funcional
priority: High
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-243 — Consulta, Filtrado Reactivo y Visualización de Evidencias en Bandeja de Cotización PIN

## 1. Declaración de la Historia de Usuario

* **Como:** Operador de Empresa Colaboradora (EECC) o Gestor de Integratel (TDP) autorizado con Permiso DB ID 96 (`TERRITORIO_INGENIERIA_CONTRATAS`, `TERRITORIO_INGENIERIA_PIN_GESTOR`, `TERRITORIO_INGENIERIA_GESTOR`, `DESPLIEGUE_REDES_GESTOR`, `DESPLIEGUE_REDES_JEFE`, `TERRITORIO_INGENIERIA_JEFE`, `TERRITORIO_INGENIERIA_SOPORTE`, `DESPLIEGUE_SOPORTE`, `TI_SOPORTE`).
* **Quiero:** Acceder a la bandeja de cotización de Planta Interna (`/bandejaCotizacion`), delimitar los planes de obra asignados mediante 4 filtros selectivos superiores (Subproyecto, Zonal, Mes Previsto de Ejecución, Usuario) y un buscador reactivo en tiempo real con debounce de 300 ms, y visualizar la grilla paginada a 15 registros por vista que presenta la columna inicial de Evidencia (archivo preliminar de alta), las 11 columnas con cabecera técnica y la columna final VER LOG con ícono de lupa, permitiendo la descarga directa de archivos adjuntos y el aislamiento mandatorio por contrata para usuarios de EECC.
* **Para:** Identificar rápidamente las obras de Planta Interna pendientes de formulación económica, descargar oportunamente los archivos de sustento técnico preliminar cargados en el alta y disponer de un punto de acceso directo para la auditoría de trazabilidad y la carga de cotizaciones en la estación técnica PIN.

### 1.1 Actores y Matriz de Perfiles Autorizados (RBAC)

El acceso a la Bandeja de Cotización PIN está restringido a 9 perfiles técnicos acreditados bajo el Permiso DB ID 96:

* **Operador de Empresa Colaboradora (EECC):**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`, scope `fija:eecc:operador`): Consulta exclusivamente las obras asignadas a su propia empresa colaboradora (`RN-FIJ-017`). Descarga sustentos técnicos y navega al detalle de obra para cotizar partidas de la estación PIN.
* **Gestores y Supervisores de Integratel (TDP):**
  * `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`, scope `fija:pin:gestor`): Gestor titular de Planta Interna con visibilidad transversal nacional sobre la cartera en cotización.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial zonal TDP.
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor de redes fijas TDP.
  * `DESPLIEGUE_REDES_JEFE` (ID `119`) y `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`): Jefaturas TDP para fiscalización ejecutiva de plazos de formulación económica.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`, scope `fija:admin:soporte`): Soporte operativo y de sistemas para auditoría y contingencias.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

En el flujo de ejecución de proyectos de Red Fija orientados a Planta Interna, una vez completado el registro y alta individual del Itemplan (Hito 9.1), el expediente transiciona al Hito 9.2 (Cotización de la Obra). En esta etapa, las empresas colaboradoras contratadas deben revisar las especificaciones de diseño preliminar, inspeccionar la documentación técnica adjuntada y formular los presupuestos de Mano de Obra y Materiales correspondientes.

La Bandeja de Cotización PIN centraliza esta interacción operativa, ofreciendo herramientas de búsqueda rápida, paginación estandarizada y acceso inmediato a los archivos de evidencia preliminar, asegurando que cada contrata visualice única y estrictamente sus asignaciones y permitiendo a los gestores de Telefónica supervisar el avance de la cartera a nivel nacional.

### 2.1 Wireframe Conceptual de la Pantalla Principal (Formato ASCII)

```text
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BANDEJA DE COTIZACIÓN PLANTA INTERNA (PIN)                                                                                                  [EECC / TDP] [X] |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| FILTROS SUPERIORES DE BÚSQUEDA:                                                                                                                              |
| SUB PROYECTO:                       ZONAL:                             MES PREVISTO EJECUCIÓN:            USUARIO:                                           |
| [ OBRAS CAPEX CT CERCADO REDES |v]  [ LIMA ESTE                    |v] [ NOVIEMBRE                     |v] [ Todos los Gestores               |v]            |
| (#cboSubproyecto)                   (#cboZonal)                        (#cboMesPrevisto)                  (#cboUsuario)                                      |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| BARRA DE HERRAMIENTAS:                                                                                                                                       |
| [Q Buscar registros...                      ]                         [= 15 Registros |v]   [Imprimir]  [Pantalla Completa]  [Descargar Excel/CSV]             |
| (#txtBuscadorRapido)                                                  (#cboPaginacion)      (#btnImpr)  (#btnFullscreen)     (#btnExportar)                  |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| GRILLA PRINCIPAL DE OBRAS (tblBandejaCotizacionPin):                                                                                                         |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| |    | ITEMPLAN     | PROYECTO      | SUBPROYECTO        | NOMBRE                  | MDF/NODO      | ZONAL    | EECC     | FEC.INICIO | FEC.PREV.  | ESTADO|AD|VER| |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| |[v] |26-9913427334 | APAGADOS 2026 | OBRAS CAPEX CT C...| VILLA EL SALVADOR - M...| VSU0-VILLA ...| LIMA ESTE| DOMINION | 17/08/2026 | 15/11/2026 |Pre Dis|NO|[Q]| |
| |    |26-9913427335 | APAGADOS 2026 | OBRAS CAPEX CT C...| SAN JUAN - SALA BANDA ..| SJU0-SAN JUAN | LIMA ESTE| DOMINION | 20/08/2026 | 30/11/2026 |Pre Dis|NO|[Q]| |
| +----+--------------+---------------+--------------------+-------------------------+---------------+----------+----------+------------+------------+-------+--+---+ |
| Leyenda de columnas:                                                                                                                                         |
| [Col 0: Evidencia (En blanco As-Is / To-Be: Evidencia) - Enlace/ícono de archivo si se cargó en registro inicial]                                            |
| [Col 1: ITEMPLAN (Enlace a /detalleIP)] | [Col 11: AD = ADELANTO FEC] | [Col 12: VER = VER LOG con ícono de lupa ([Q])]                                      |
+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```

### 2.2 Matriz de Componentes de Interfaz (Estándar Java/.NET)

| Identificador Control | Cabecera / Elemento UI | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Selector Desplegable | No | Filtra por subproyecto técnico PIN. Dispara evento `onChange`. | Despliega catálogo de subproyectos autorizados. Aplica filtrado aditivo combinado sobre la grilla. |
| `cboZonal` | `ZONAL` | Selector Desplegable | No | Filtra por demarcación zonal operativa. Dispara evento `onChange`. | Lista zonales activas (ej. Lima Este, Lima Oeste, Arequipa). Actualiza reactivamente los resultados. |
| `cboMesPrevisto` | `MES PREVISTO EJECUCIÓN` | Selector Desplegable | No | Filtra por mes calendario programado para el inicio físico de obra. Dispara evento `onChange`. | 12 meses cronológicos (Enero a Diciembre). Permite seleccionar un mes específico o Todos. |
| `cboUsuario` | `USUARIO` | Selector Desplegable | No | Filtra por gestor creador o responsable asignado. Dispara evento `onChange`. | Solo visible/activo en modo supervisión TDP para auditar carteras asignadas por usuario. |
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Cuadro de Texto | No | Búsqueda dinámica en tiempo real sobre la grilla. Dispara evento `onInput` con debounce de 300 ms. | Coincidencia parcial insensible a mayúsculas/minúsculas en todas las columnas de texto. |
| `cboPaginacion` | `15 Registros` | Selector Desplegable | Sí | Selector de densidad de visualización por página. Dispara evento `onChange`. | Valor por defecto: 15 registros por página. Opciones configurables: 15, 30, 50, 100. |
| `btnImprimir` | Ícono Impresora | Botón de Acción | No | Genera vista de impresión de la tabla filtrada. Dispara evento `onClick`. | Aplica estilos CSS `@media print` para generar reporte limpio sin controles de navegación. |
| `btnPantallaCompleta` | Ícono Pantalla Completa | Botón de Acción | No | Maximiza la vista de grilla ocupando toda la pantalla. Dispara evento `onClick`. | Oculta cabeceras superiores del sistema para facilitar auditorías intensivas de cartera. |
| `btnExportarExcel` | Botón Exportar Excel | Botón de Acción | No | Exporta la totalidad de registros filtrados a formato `.xlsx`. Dispara evento `onClick`. | Descarga archivo estructurado preservando tipos de datos de fecha, alfanumérico y texto. |
| `btnExportarCsv` | Botón Exportar CSV | Botón de Acción | No | Exporta los datos tabulares a formato `.csv` delimitado por comas. Dispara evento `onClick`. | Genera archivo codificado en UTF-8 con cabeceras estándar. |
| `tblBandejaCotizacionPin` | Grilla de Obras | Grilla Interactiva | Sí | Tabla principal que expone los expedientes de obra de Planta Interna. Soporta ordenamiento por cabecera. | Presenta columna inicial de Evidencia, 11 columnas técnicas con cabecera y columna final VER LOG. |
| `lnkDescargaEvidencia` | Columna inicial `[Evidencia]` | Enlace / Ícono Documento | No | Permite la descarga del archivo de sustento técnico preliminar cargado en el alta. Dispara evento `onClick`. | Si el Itemplan cuenta con archivo cargado, renderiza el ícono de descarga directa; si no cuenta con archivo, se muestra en blanco. |
| `lnkItemplan` | `ITEMPLAN` | Enlace de Texto | Sí | Código de Itemplan (ej. `26-9913427334`). Dispara evento `onClick`. | Redirige al Detalle de Obra (`/detalleIP?item=[CÓDIGO]`) para registrar partidas de la estación PIN (`HU-FIJ-245`). |
| `lblProyecto` | `PROYECTO` | Etiqueta de Texto | Sí | Macro-proyecto de inversión técnica (ej. `APAGADOS 2026`). | Solo lectura. |
| `lblSubproyecto` | `SUBPROYECTO` | Etiqueta de Texto | Sí | Subproyecto técnico (ej. `OBRAS CAPEX CT CERCADO REDES IP`). | Solo lectura. |
| `lblNombrePlan` | `NOMBRE` | Etiqueta de Texto | Sí | Denominación del plan generada por concatenación de Central + Lugar. | Solo lectura. Ej. `VILLA EL SALVADOR - MIRAFLORES - VSU0-VILLA EL SALVADOR`. |
| `lblMdfNodo` | `MDF/NODO` | Etiqueta de Texto | Sí | Central telefónica o nodo técnico (ej. `VSU0-VILLA EL SALVADOR`). | Solo lectura. |
| `lblZonal` | `ZONAL` | Etiqueta de Texto | Sí | Demarcación territorial operativa (ej. `LIMA ESTE`). | Solo lectura. |
| `lblEecc` | `EECC` | Etiqueta de Texto | Sí | Empresa colaboradora asignada (ej. `DOMINION`). | Solo lectura. Para usuarios de EECC coincide obligatoriamente con su propia razón social. |
| `lblFecInicio` | `FEC. INICIO` | Fecha (`DD/MM/YYYY`) | Sí | Fecha formal programada para el inicio de trabajos. | Solo lectura. |
| `lblFecPrevEjecucion` | `FEC. PREV. EJECUCION` | Fecha (`DD/MM/YYYY`) | Sí | Fecha comprometida para culminación física y liquidación. | Solo lectura. |
| `bdgEstadoObra` | `ESTADO` | Insignia / Badge UI | Sí | Estado operativo del expediente (ej. `PRE-DISEÑO` [Pre Diseño], o `DISEÑO` cuando retorna con cotización rechazada). | Solo lectura. Presenta estilos visuales diferenciados por estado. |
| `lblAdelantoFec` | `ADELANTO FEC` | Etiqueta de Texto | Sí | Señalización de solicitud registrada de adelanto de fecha (`NO` / `SI`). | Solo lectura. |
| `btnVerLog` | `VER LOG` | Botón de Ícono | Sí | Botón interactivo con **ícono de lupa**. Dispara evento `onClick`. | Abre el diálogo modal de auditoría y trazabilidad histórica estructurado en 2 pestañas ("DETALLE IP" y "PLAN DE OBRA") (`HU-FIJ-244`). |
| `spnCargaBandeja` | Indicador de Carga | Spinner UI | No | Notifica la ejecución de consultas asíncronas hacia el backend. | Activo durante la carga inicial y aplicación de filtros selectivos. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo de Reglas de Negocio (SSOT)

* **`RN-GLO-001` (Control de Acceso RBAC y Segregación de Roles):** El acceso a la Bandeja de Cotización PIN exige contar con el Permiso DB ID 96 (`Bandeja Cotización PIN`) y el scope OAuth2 `fija:cotizacion_pin:read`. La interacción está autorizada para la empresa colaboradora asignada (`TERRITORIO_INGENIERIA_CONTRATAS` [127]) y para perfiles de ingeniería y supervisión de Telefónica / Integratel TDP ([144, 145, 110, 119, 132, 126, 106, 149]). Los usuarios sin este permiso son interceptados emitiendo `MSG-FIJ-722`.
* **`RN-GLO-002` (Integridad y Trazabilidad Transaccional):** Toda consulta de obras, aplicación de filtros y descarga de archivos de sustento técnico preliminar queda registrada en bitácoras de auditoría de seguridad sin alterar el estado operativo del Itemplan.
* **`RN-FIJ-001` (Validación de Itemplan y Estado Operativo):** La bandeja despliega exclusivamente aquellos expedientes de obra de Planta Interna aptos para formulación o re-cotización de presupuesto: estado `PRE-DISEÑO` (`ID 1`), o estado `DISEÑO` (`ID 2`) con cotización/PTR rechazada desde la Bandeja de Aprobación PIN.
* **`RN-FIJ-011` (Flujo Directo de Planta Interna PIN):** Las obras de infraestructura de Planta Interna no requieren permisos municipales de interferencia de vía pública; una vez cotizadas por la contrata y validadas por el Gestor TDP, avanzan directamente a la solicitud de pedido de Orden de Compra (OC).
* **`RN-FIJ-017` (Aislamiento Territorial y Seguridad por Contrata):** Si el usuario autenticado pertenece a una Empresa Colaboradora (`TERRITORIO_INGENIERIA_CONTRATAS`), la vista y los servicios backend aplican un aislamiento estricto, presentando únicamente las obras asignadas a la contrata vinculada en su sesión. Si el token no cuenta con contrata asociada, se deniega la consulta emitiendo `MSG-FIJ-721`.
* **`RN-FIJ-020` (Enlace Bidireccional con Detalle de Obra):** El código alfanumérico del Itemplan en la grilla funciona como hipervínculo clickeable que redirige hacia `/detalleIP?item=[CÓDIGO_ITEMPLAN]`, preservando el identificador para la carga de partidas en la estación técnica PIN (`HU-FIJ-245`).

### 3.2 Mensajería Oficial del Sistema

* `MSG-FIJ-721`: "Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada." (Severidad: Seguridad. Disparado cuando un usuario con rol de contrata carece de asociación de empresa en sus atributos de autenticación).
* `MSG-FIJ-722`: "Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN." (Severidad: Seguridad. Disparado cuando el perfil de usuario no cuenta con el Permiso DB ID 96).
* `MSG-FIJ-691`: "Su sesión ha expirado, ingrese nuevamente al sistema." (Severidad: Seguridad. Disparado por vencimiento del token JWT de autenticación).
* `MSG-FIJ-692`: "Acceso denegado: No cuenta con el permiso requerido para esta acción." (Severidad: Seguridad. Disparado ante ausencia de scopes válidos).
* `MSG-FIJ-723`: "No se encontraron obras de Planta Interna que coincidan con los filtros aplicados." (Severidad: Información. Disparado cuando la consulta combinada no devuelve registros coincidentes).
* `MSG-FIJ-725`: "El archivo de evidencia técnica no se encuentra disponible para descarga." (Severidad: Advertencia. Disparado ante fallos en la resolución del archivo físico o expiración del enlace de descarga).

---

## 4. Flujo Operativo en Diagramas Mermaid Nativo

### 4.1 Diagrama de Navegación y Acciones Operativas en la Bandeja

```mermaid
flowchart TD
    subgraph Actores ["1. Actores: Empresa Colaboradora (EECC) y Gestor TDP"]
        A(["🟢 Inicio: Acceso a /bandejaCotizacion"])
        check_auth{"¿Cuenta con Permiso DB ID 96?"}
        block_403["🔴 Bloquear acceso y mostrar MSG-FIJ-722"]
        eval_profile{"¿Tipo de Usuario Autenticado?"}
        apply_eecc_filter["🔒 Aplicar aislamiento mandatorio por EECC (RN-FIJ-017)"]
        apply_tdp_filter["🌐 Habilitar consulta transversal multizonal"]
    end

    subgraph Vista_Bandeja ["2. Interfaz y Filtrado Reactivo"]
        render_table["📋 Renderizar Grilla tblBandejaCotizacionPin (15 Reg./Página)"]
        user_interaction{"¿Qué acción realiza el usuario?"}
        filter_change["🎛️ Cambiar cboSubproyecto, cboZonal, cboMes o cboUsuario"]
        quick_search["🔍 Digitar en txtBuscadorRapido (Debounce 300 ms)"]
        change_page["📄 Cambiar página o selector cboPaginacion"]
    end

    subgraph Acciones_Grilla ["3. Acciones Específicas sobre la Grilla"]
        click_evidencia["📎 Clic en ícono de archivo (Columna Evidencia)"]
        download_doc["💾 Descarga directa de sustento técnico preliminar"]
        click_lupa["🔍 Clic en ícono de lupa (Columna VER LOG)"]
        open_modal["🪟 Abrir modal de auditoría en 2 pestañas (HU-FIJ-244)"]
        click_itemplan["🔗 Clic en hipervínculo de código ITEMPLAN"]
        nav_detalle["🚀 Redirección a Detalle de Obra /detalleIP (HU-FIJ-245)"]
    end

    A --> check_auth
    check_auth -->|No| block_403
    check_auth -->|Sí| eval_profile
    eval_profile -->|EECC| apply_eecc_filter
    eval_profile -->|Gestor TDP| apply_tdp_filter
    apply_eecc_filter --> render_table
    apply_tdp_filter --> render_table

    render_table --> user_interaction
    user_interaction -->|Filtros Superiores| filter_change
    user_interaction -->|Búsqueda Rápida| quick_search
    user_interaction -->|Paginación| change_page

    filter_change --> render_table
    quick_search --> render_table
    change_page --> render_table

    user_interaction -->|Descargar Sustento| click_evidencia
    click_evidencia --> download_doc

    user_interaction -->|Auditar Trazabilidad| click_lupa
    click_lupa --> open_modal

    user_interaction -->|Cotizar Partidas PIN| click_itemplan
    click_itemplan --> nav_detalle
```

---

## 5. Prototipos de Pantalla y Comportamiento To-Be

### 5.1 Estructura Visual de la Bandeja de Cotización PIN

La interfaz de usuario implementa un diseño modular y responsivo desarrollado sobre Angular 18+, compuesto por tres bloques principales:

1. **Bloque de Filtros Superiores de Selección:**
   * Cuatro selectores desplegables alineados horizontalmente: `cboSubproyecto`, `cboZonal`, `cboMesPrevisto` y `cboUsuario`.
   * Al modificar cualquiera de los selectores, se activa un estado de carga local con `spnCargaBandeja` y se refresca la consulta de la grilla de forma combinada.
   * En perfiles de EECC, el selector `cboUsuario` se deshabilita automáticamente, ya que la visibilidad está restringida a la contrata titular.

2. **Barra de Herramientas Utilitarias:**
   * Campo `txtBuscadorRapido` con lupa y placeholder "Buscar registros...", que filtra sobre el set de datos con debounce reactivo de 300 ms.
   * Selector `cboPaginacion` establecido por defecto en "15 Registros", con opciones para alternar a 30, 50 o 100 registros.
   * Botones utilitarios: `btnImprimir` (diálogo de impresión optimizado), `btnPantallaCompleta` (modo de vista extendida) y botones de exportación a formatos Excel (`btnExportarExcel`) y CSV (`btnExportarCsv`).

3. **Grilla Principal de Obras (`tblBandejaCotizacionPin`):**
   * **Columna Inicial "Evidencia":** Primera columna de la tabla. Si la obra cuenta con archivo de sustento técnico preliminar adjuntado durante el alta (`registro_individual_planta_interna.md`), muestra el ícono interactivo `lnkDescargaEvidencia` para su descarga inmediata; en obras sin archivo, la celda se renderiza vacía sin ícono.
   * **Columna 1 "ITEMPLAN":** Muestra el código único del plan de obra como hipervínculo azul. Al hacer clic, navega a `/detalleIP?item=[CÓDIGO_ITEMPLAN]` para acceder al registro de partidas de cotización en la estación PIN (`HU-FIJ-245`).
   * **Columnas 2 a 10 (Datos Técnicos de Obra):** Despliega Proyecto, Subproyecto, Nombre del Plan (concatenación Central + Lugar), MDF/Nodo, Zonal, EECC, Fecha de Inicio programada, Fecha Prevista de Ejecución y Estado operativo con badge estilizado.
   * **Columna 11 "ADELANTO FEC":** Indica mediante texto plano si la obra cuenta con solicitud de adelanto de cronograma (`NO` / `SI`).
   * **Columna 12 "VER LOG":** Contiene exclusivamente el botón interactivo con **ícono de lupa** (`btnVerLog`), el cual dispara la apertura del modal de auditoría histórica estructurado en dos pestañas ("DETALLE IP" y "PLAN DE OBRA") conforme a `HU-FIJ-244`.

---

## 6. Escenarios Operativos de Usuario

### Escenario 1: Consulta Ordinaria de Cartera por Operador de EECC (Aislamiento y Paginación)
1. El operador de la empresa colaboradora `DOMINION` accede a la ruta `/bandejaCotizacion`.
2. El sistema valida el Permiso DB ID 96 y el atributo de contrata en la sesión del usuario.
3. El frontend inicializa la grilla mostrando las obras en estado `PRE-DISEÑO` (`ID 1`) —o en `DISEÑO` (`ID 2`) con cotización rechazada— asignadas exclusivamente a `DOMINION`.
4. La tabla presenta exactamente 15 registros en la primera página, con la leyenda "Mostrando 1 a 15 de N registros".
5. En la columna inicial "Evidencia", las obras con archivo adjunto presentan el ícono de descarga, y la columna final "VER LOG" exhibe el botón con ícono de lupa.

### Escenario 2: Descarga de Archivo de Sustento Técnico Preliminar
1. El operador identifica en la grilla una obra que presenta el ícono de documento en la columna "Evidencia".
2. Hace clic sobre el ícono `lnkDescargaEvidencia`.
3. El sistema gestiona la solicitud de descarga segura de manera transparente en segundo plano.
4. El navegador descarga el archivo técnico preliminar (formato PDF o comprimido) en la máquina del usuario.
5. La vista de la tabla y los filtros seleccionados se mantienen inalterados.

### Escenario 3: Supervisión Multizonal por Gestor de Planta Interna TDP
1. El gestor titular de Planta Interna (`TERRITORIO_INGENIERIA_PIN_GESTOR`) ingresa a la bandeja.
2. Al carecer de restricción territorial forzada, la grilla despliega obras de múltiples empresas colaboradoras a nivel nacional.
3. El gestor selecciona en `cboSubproyecto` la opción "OBRAS CAPEX CT CERCADO REDES IP" y en `cboZonal` la opción "LIMA ESTE".
4. La grilla se refresca automáticamente presentando las obras correspondientes al subproyecto y zona seleccionados, permitiendo fiscalizar el cumplimiento de plazos de cotización.

### Escenario 4: Filtrado Dinámico y Manejo de Búsqueda sin Coincidencias
1. El usuario digita en `txtBuscadorRapido` el término `INEXISTENTE99`.
2. Tras la pausa de 300 ms del operador de debounce, la grilla evalúa las coincidencias.
3. Al no hallarse registros coincidentes, la grilla oculta las filas de datos y despliega en el cuerpo de la tabla el mensaje informativo `MSG-FIJ-723`: "No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."
4. Al borrar el texto de búsqueda, la tabla restaura instantáneamente la lista de obras previas.

### Escenario 5: Bloqueo de Acceso por Ausencia de Permiso DB ID 96
1. Un usuario autenticado con un perfil administrativo no autorizado intenta navegar a `/bandejaCotizacion`.
2. El sistema verifica que el token no contiene el Permiso DB ID 96 ni el scope `fija:cotizacion_pin:read`.
3. La interfaz intercepta la navegación, impide la renderización de la pantalla y emite la alerta modal de seguridad `MSG-FIJ-722`.

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivo)

```gherkin
@HU-FIJ-243 @smoke @happy_path
Escenario: Carga inicial de la bandeja y despliegue de columnas con aislamiento de contrata
  Dado que el operador de la EECC "DOMINION" autenticado con Permiso DB ID 96 accede a "/bandejaCotizacion"
  Cuando el sistema resuelve la sesión del usuario autenticado
  Entonces consulta únicamente las obras de Planta Interna asignadas a la empresa "DOMINION"
  Y renderiza la grilla "tblBandejaCotizacionPin" mostrando la columna inicial "Evidencia" y las columnas técnicas:
    | ITEMPLAN | PROYECTO | SUBPROYECTO | NOMBRE | MDF/NODO | ZONAL | EECC | FEC. INICIO | FEC. PREV. EJECUCION | ESTADO | ADELANTO FEC |
  Y la columna "VER LOG" presenta un botón interactivo con ícono de lupa
  Y la paginación se establece por defecto en 15 registros por vista.

@HU-FIJ-243 @happy_path @download
Escenario: Descarga conforme de archivo de evidencia técnica preliminar desde la primera columna
  Dado que el operador visualiza el Itemplan "26-9913427334" que cuenta con archivo de sustento técnico preliminar
  Cuando hace clic sobre el ícono de archivo en la columna "Evidencia"
  Entonces el sistema solicita la URL de descarga segura al servicio de almacenamiento
  Y dispara la descarga del documento en el navegador sin alterar la vista ni los filtros de la grilla.

@HU-FIJ-243 @happy_path @navigation
Escenario: Transición desde la grilla hacia la consola de Detalle de Obra
  Dado que el usuario visualiza la obra "26-9913427334" en la tabla principal
  Cuando hace clic sobre el hipervínculo del código de Itemplan
  Entonces el sistema redirige al usuario hacia la ruta "/detalleIP?item=26-9913427334"
  Y preserva el contexto de la obra para permitir el registro de cotización en la estación PIN.

@HU-FIJ-243 @validation @filters
Escenario: Filtrado combinado aditivo de obras de Planta Interna
  Dado que el gestor TDP se encuentra en la Bandeja de Cotización PIN
  Cuando selecciona el Subproyecto "APAGADOS 2026" en "cboSubproyecto"
  Y selecciona la Zonal "LIMA ESTE" en "cboZonal"
  Entonces la grilla actualiza su contenido mostrando exclusivamente las obras que satisfacen ambos criterios
  Y actualiza el contador de registros totales desplegado en el pie de tabla.

@HU-FIJ-243 @negative @empty_state
Escenario: Despliegue de mensaje ante búsqueda reactiva sin coincidencias
  Dado que el usuario aplica un criterio de búsqueda en "txtBuscadorRapido" que no coincide con ningún expediente
  Cuando transcurre el tiempo de espera de 300 ms del debounce
  Entonces la tabla oculta las filas de datos
  Y presenta la notificación informativa "MSG-FIJ-723": "No se encontraron obras de Planta Interna que coincidan con los filtros aplicados."

@HU-FIJ-243 @negative @security
Escenario: Bloqueo de acceso a usuario sin Permiso DB ID 96
  Dado que un usuario sin Permiso DB ID 96 intenta acceder a la ruta "/bandejaCotizacion"
  Cuando el sistema valida los privilegios del token de sesión
  Entonces bloquea el acceso a la vista
  Y despliega la notificación de seguridad "MSG-FIJ-722": "Acceso denegado: Se requiere Permiso DB 96 para consultar la bandeja de cotización PIN."

@HU-FIJ-243 @negative @eecc_session
Escenario: Bloqueo de consulta para usuario con rol de contrata sin empresa asignada
  Dado que un usuario autenticado con perfil "TERRITORIO_INGENIERIA_CONTRATAS" carece de identificador de contrata en su token
  Cuando intenta consultar la lista de obras en la bandeja
  Entonces el sistema interrumpe la carga de la grilla
  Y despliega la alerta de seguridad "MSG-FIJ-721": "Su sesión ha caducado o no cuenta con Empresa Colaboradora asignada."
```

---

## 8. Evidencias Visuales y Referencias As-Is

### 8.1 Referencias del Sistema Legado

* **Ruta de Acceso As-Is:** `/bandejaCotizacion`
* **Permiso DB ID Asociado:** `96` — Denominación oficial: **Bandeja Cotización PIN**.
* **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_cotizacion.php` (métodos `index`, `filtrarTablaCotizacion`, `makeHTLMTablaConsulta`).
* **Vista Legacy:** `application/views/vf_plantaInterna/V_bandeja_cotizacion.php`.

### 8.2 Capturas de Pruebas Funcionales Reales de Producción

* **Evidencia 1: Filtros Superiores y Tabla Principal de Bandeja de Cotización PIN:**  
  La captura oficial obtenida en pruebas de producción ilustra los 4 filtros de cabecera (`SUB PROYECTO`, `ZONAL`, `MES PREVISTO EJECUCIÓN`, `USUARIO`), el buscador de registros, el paginador de 15 registros por vista y la estructura completa de la tabla de obras:  
  ![Filtros y tabla principal de Bandeja Cotización PIN](assets/Filtros%20y%20tabla%20principal.png)

* **Evidencia 2: Estructura de Columnas y Botón de Log en Producción:**  
  Detalle ampliado de la grilla tabular evidenciando la primera columna en blanco correspondiente al sustento técnico de alta, las columnas técnicas intermedias y la columna final VER LOG con botón de lupa:  
  ![Tabla Bandeja Cotizacion PIN](assets/Tabla%20Bandeja%20Cotizacion%20PIN.png)

### 8.3 Comparación de Evolución Tecnológica (As-Is vs. To-Be)

| Característica / Criterio | Arquitectura Legacy (As-Is) | Arquitectura Cloud Target (To-Be) |
|---|---|---|
| **Tecnología Frontend** | PHP CodeIgniter 3 con renderizado del servidor de cadenas HTML monolíticas (`makeHTLMTablaConsulta`). | Angular 18+ con componentes desacoplados, Reactive Forms y detección de cambios `OnPush`. |
| **Columna Inicial de Sustento** | Columna en blanco sin cabecera que incrustaba enlaces directos al servidor web PHP. | Columna formalizada con cabecera `Evidencia` y descarga segura mediante URLs prefirmadas de Amazon S3. |
| **Columna de Auditoría** | Generaba ventanas emergentes síncronas mezcladas con código JavaScript embebido. | Columna formal `VER LOG` con ícono de lupa estandarizado que abre diálogo modal reactivo en 2 pestañas (`HU-FIJ-244`). |
| **Aislamiento de Contratas** | Filtrado condicional en controladores PHP basado en variables de sesión `$this->session->userdata`. | Aislamiento mandatorio a nivel de API Gateway y capa de seguridad ABAC Spring Security mediante claims JWT. |
| **Paginación y Rendimiento** | Recarga completa de tabla en cliente o paginador jQuery DataTables monolítico. | Paginación reactiva optimizada a 15 registros por vista con consultas SQL indexadas de alto rendimiento. |

---

## 9. Matriz de Dependencias e Impacto

* **Macro-Proceso:** `FL-FIJ-RT-BANDEJACOTIZACION` (Bandeja de Cotización de Planta Interna).
* **Flujo Macro Maestro:** [planta_interna.md](../../02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md) (Hito 9.2: Cotización de la Obra).
* **Historias Antecesoras / Requisitos Previos:**
  * Hito 9.1 (`registro_individual_planta_interna.md`): Alta individual del Itemplan en Planta Interna que posiciona la obra en estado `PRE-DISEÑO` (`ID 1`) y permite la carga del archivo de sustento técnico preliminar.
  * `HU-FIJ-242`: Bandeja de Aprobación PIN (en caso de rechazo de cotización por el Gestor TDP, el Itemplan conserva el estado `DISEÑO` [`ID 2`] y su cotización/PTR retorna habilitada a esta bandeja para re-cotización).
* **Historias Sucesoras Directas:**
  * `HU-FIJ-244` (Capacidad 2): Auditoría y Trazabilidad de Itemplan en Modal de 2 Pestañas ("DETALLE IP" y "PLAN DE OBRA"), disparado desde el botón con ícono de lupa en la columna VER LOG.
  * `HU-FIJ-245` (Capacidad 3): Creación de PTR de Planta Interna y Cotización por Estación y Área, accesible mediante el enlace del código de Itemplan hacia `/detalleIP`.
* **Dependencias de Catálogo Transversal:**
  * Bounded Context `usuarios`: Validación de los 9 perfiles autorizados y verificación del Permiso DB ID 96.
  * Repositorio Documental Amazon S3: Almacenamiento seguro de archivos de sustento preliminar.

---

## 10. Quality Gates y Criterios de Aceptación Funcional

* **DoR Funcional (Definition of Ready):**
  - [x] Controles y eventos de interfaz estandarizados bajo nomenclatura Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `lnk`, `bdg`, `spn`).
  - [x] Reglas de negocio oficiales `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`, `RN-FIJ-017` y `RN-FIJ-020` integradas.
  - [x] Diagrama Mermaid nativo validado con sintaxis estricta (nodos de inicio/fin en cápsula, sin caracteres que invaliden el lexer).
  - [x] Criterios BDD Gherkin estructurados en escenarios operativos de aceptación (happy path, descargas, filtros y excepciones de seguridad).
  - [x] Evidencias visuales de producción referenciadas localmente en la subcarpeta `assets/`.

* **DoD Funcional (Definition of Done):**
  - [ ] Interfaz de bandeja desplegada en Angular 18+ con 4 filtros de selección, buscador con debounce y paginador configurado a 15 registros.
  - [ ] Aislamiento mandatorio verificado: los usuarios de EECC visualizan estrictamente sus propias obras asignadas.
  - [ ] Descarga de archivo de evidencia preliminar probada con éxito desde la primera columna.
  - [ ] Hipervínculo de Itemplan validado redirigiendo correctamente a `/detalleIP?item=[CÓDIGO]`.
  - [ ] Botón de lupa en columna VER LOG probado disparando la apertura del modal de 2 pestañas (`HU-FIJ-244`).
  - [ ] Alertas de seguridad `MSG-FIJ-721` y `MSG-FIJ-722` validadas en pruebas funcionales ante accesos no autorizados.
