---
id: "HU-FIJ-240"
title: "Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación"
epic: "HL-133"
domain: "fija"
bounded_context: "planta_interna"
parent_flow: "FL-FIJ-RT-APROBINTERNA"
flow_origin_path: "02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_aprobacion_interna_pin.md"
parent_epic: "HL-133"
prerequisites: []
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-011"
legacy_reference:
  route: "/aprobInterna"
  permission_db_id: 59
  endpoint: "controllers/cf_plantaInterna/C_aprobacion_interna.php::index"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
status: "Validado_Funcional"
priority: "High"
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Historia de Usuario

> **Identificador:** `HU-FIJ-240`  
> **Flujo Origen:** `FL-FIJ-RT-APROBINTERNA`  
> **Estado:** Borrador Funcional Nuclear  
> **Leyenda de Auditoría:** ✅ **[Dato Entregado]** | ⚠️ **[FALTA AGREGAR / POR DEFINIR]**

---

## 1. Identificación del Requerimiento

* **Código / ID de Historia:** `HU-FIJ-240` (✅ Entregado)
* **Título de la Historia:** Consulta, Filtrado y Auditoría Financiera de Cotizaciones PIN en Bandeja de Aprobación (✅ Entregado)
* **Sistema Origen:** Plan Obra 2.0 / HubLean (✅ Entregado)
* **Módulo Funcional:** Planta Interna / Bandeja de Aprobación PIN (`/aprobInterna`) (✅ Entregado)
* **Rol de Usuario (Como):** Gestor de Integratel (TDP) (Perfiles técnicos oficiales autorizados con Permiso DB ID 59: `TERRITORIO_INGENIERIA_PIN_GESTOR` [144], `TERRITORIO_INGENIERIA_GESTOR` [145], `DESPLIEGUE_REDES_GESTOR` [110], `MAYORISTA_GESTOR` [113], `TERRITORIO_INGENIERIA_JEFE` [132], `DESPLIEGUE_REDES_JEFE` [119], `CALIDAD_JEFE` [158], `CALIDAD_BUCLE_GESTOR` [154], `CALIDAD_BUCLE_GESTOR_APROBADOR` [156], `CALIDAD_SBEFLM_GESTOR` [155], `CALIDAD_SBEFLM_GESTOR_APROBADOR` [157], `TERRITORIO_INGENIERIA_SOPORTE` [126], `DESPLIEGUE_SOPORTE` [106], `TI_SOPORTE` [149]) (✅ Entregado)
* **Acción / Necesidad (Quiero):** Acceder a la bandeja de aprobación de Planta Interna, delimitar las obras pendientes mediante 6 filtros relacionales y un buscador dinámico en tiempo real, visualizar una grilla paginada de 13 columnas operativas con visualización normalizada del estado a insignias descriptivas, e inspeccionar el desglose financiero de partidas en el modal interactivo "COTIZACIÓN" con cálculo algorítmico verificado de Mano de Obra y Materiales, (✅ Entregado)
* **Valor / Beneficio (Para):** Fiscalizar integralmente los costos y metrados de las propuestas económicas formuladas por las empresas colaboradoras antes de emitir cualquier dictamen resolutivo, garantizando la consistencia tarifaria y previniendo sobrecostos presupuestales. (✅ Entregado)

### 1.1 Perfilamiento, Seguridad y Permisos Requeridos (OAuth2 / ABAC)

* **Roles RBAC Autorizados (SSOT):**
  * `TERRITORIO_INGENIERIA_PIN_GESTOR` (ID `144`, scope `fija:pin:gestor`): Gestor titular de Planta Interna.
  * `TERRITORIO_INGENIERIA_GESTOR` (ID `145`, scope `fija:pin:gestor`): Gestor territorial zonal.
  * `DESPLIEGUE_REDES_GESTOR` (ID `110`, scope `fija:redes:gestor`): Gestor de redes de acceso y transporte.
  * `MAYORISTA_GESTOR` (ID `113`, scope `fija:mayorista:gestor`): Gestor de proyectos mayoristas y coubicación.
  * `TERRITORIO_INGENIERIA_JEFE` (ID `132`, scope `fija:jefe:aprobador`) y `DESPLIEGUE_REDES_JEFE` (ID `119`, scope `fija:jefe:aprobador`): Jefaturas de ingeniería y despliegue.
  * `CALIDAD_JEFE` (ID `158`), `CALIDAD_BUCLE_GESTOR` (ID `154`), `CALIDAD_BUCLE_GESTOR_APROBADOR` (ID `156`), `CALIDAD_SBEFLM_GESTOR` (ID `155`), `CALIDAD_SBEFLM_GESTOR_APROBADOR` (ID `157`): Equipo de aseguramiento de calidad y baremos.
  * `TERRITORIO_INGENIERIA_SOPORTE` (ID `126`), `DESPLIEGUE_SOPORTE` (ID `106`), `TI_SOPORTE` (ID `149`): Soporte operativo y TI.
* **Perfiles Excluidos por Política SoD:**
  * `TERRITORIO_INGENIERIA_CONTRATAS` (ID `127`) y `DESPLIEGUE_REDES_CONTRATAS` (ID `107`): Acceso estrictamente prohibido bajo la regla de Segregación de Funciones (`RN-GLO-001`). Las contratas formulan cotizaciones pero no pueden auditar ni auto-aprobarse propuestas económicas.
* **Contrato de Seguridad OAuth2:**
  * **Scope Requerido:** `fija:aprobacion_pin:read` (homologado con Permiso DB ID `59`).
  * **Claims / Atributos Evaluados (ABAC):** `custom:segmento == "FIJA"`, `custom:modulo == "PLANTA_INTERNA"`, `custom:tipo_usuario == "INTERNO_TDP"`.
* **Comportamiento en Frontend (Angular 18+):** Acceso condicionado por la directiva estructural `*hasPermission="'fija:aprobacion_pin:read'"`. Si el usuario carece del scope, se bloquea la vista y se notifica el mensaje `MSG-FIJ-711`.
* **Comportamiento en Backend (Spring Boot 3):** Endpoints `GET /api/v1/fija/planta-interna/cotizaciones-pendientes` y `GET /api/v1/fija/planta-interna/cotizaciones/{itemplan}/detalle` protegidos mediante `@PreAuthorize("hasAuthority('fija:aprobacion_pin:read')")`. Responde con `HTTP 403 Forbidden` ante solicitudes no autorizadas.

---

## 2. Contexto Operativo y Alcance

* **Contexto de Negocio:** En el flujo macro de Planta Interna (`planta_interna.md`), tras el registro de la obra y la formulación técnica de la cotización por parte de la contratista en `bandeja_cotizacion_pin.md`, el expediente ingresa al Hito 9.3 (Validación de Cotización). Esta historia proporciona la consola de consulta, filtrado y auditoría analítica de partidas para los gestores técnicos de TDP.
* **Paso previo en la operación:** La EECC culmina el registro de partidas y envía la cotización desde la Bandeja de Cotización Planta Interna (`bandeja_cotizacion_pin.md`).
* **Paso posterior en la operación:** Con la información auditada, el Gestor de Integratel resuelve el dictamen mediante la aprobación (`HU-FIJ-241`) o el rechazo (`HU-FIJ-242`).
* **Premisas de Estado:** La grilla lista expedientes cuyo Itemplan se encuentra en estado canónico `DISEÑO` (`ID 2`) con cotización/PTR pendiente de dictamen (código numérico legacy de cotización/PTR `01`, normalizado To-Be como insignia de etapa `Pendiente de Validación` o `Cotización Pendiente`).
* 🚫 **Fuera de Alcance:** La persistencia de dictámenes de aprobación o rechazo (atendidos en `HU-FIJ-241` y `HU-FIJ-242`), la edición o adición de partidas por la contrata, y la gestión de compras ante SAP ERP / ROBOTOC.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

> **Estándar de Nomenclatura UI:** Todos los controles implementan obligatoriamente la convención de prefijos Java/.NET (`cbo`, `txt`, `btn`, `tbl`, `mdl`, `lbl`, `bdg`, `spn`).  
> **Alineación con Evidencias Reales:** Estructura modelada directamente a partir de las capturas del sistema en producción (`assets/Filtros y tabla principal.png` y `assets/Detalle Cotización.png`).

### 3.1 Disposición Visual de la Pantalla Principal (Wireframe Conceptual Markdown)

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
| (Columnas de Cierre Financiero por Fila: VALOR MO: S/ 129.57 | TOTAL: S/ 129.57 | ESTADO: [ 01 / PENDIENTE DE VALIDACIÓN ])               |
+------------------------------------------------------------------------------------------------------------------------------------------+
```

### 3.2 Disposición Visual del Modal Emergente "COTIZACIÓN" (Wireframe Conceptual Markdown)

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

### 3.3 Matriz Exhaustiva de Campos y Catálogo de Componentes UI

A continuación se detalla la matriz integral de controles clasificada por zonas operativas según la evidencia real:

#### Zona A: Panel Superior de Filtros Multicriterio (Tarjeta de Filtros 2x3)

| Identificador UI | Etiqueta en Pantalla | Tipo de Control | ¿Oblig.? | Opciones / Valores Esperados | Evento y Comportamiento Reactivo (Angular 18+) |
|---|---|---|:---:|---|---|
| `cboSubproyecto` | `SUB PROYECTO` | Desplegable (`cbo`) | No | Catálogo de subproyectos activos de Planta Interna (`ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`, etc.). | Dispara `onChange`. Filtra la grilla de cotizaciones por la tipología seleccionada. |
| `cboEmpresaColaboradora` | `EECC` | Desplegable (`cbo`) | No | Empresas colaboradoras asignadas (`LARI`, `COBRA`, `DOMINION`, `COMFICA`, etc.). | Dispara `onChange`. Acota la grilla por la contrata responsable. |
| `cboZonal` | `ZONAL` | Desplegable (`cbo`) | No | Regiones geográficas y zonales de Planta Interna (`ICA`, `LIMA OESTE`, `AREQUIPA`, etc.). | Dispara `onChange`. Filtra por la demarcación geográfica de la central. |
| `cboMesPrevisto` | `MES PREVISTO EJECUCION` | Desplegable (`cbo`) | No | Lista cronológica de meses calendario (`Enero` a `Diciembre`). | Dispara `onChange`. Filtra las obras según su fecha programada. |
| `cboArea` | `AREA` | Desplegable (`cbo`) | No | Áreas técnicas presupuestales (`MO_PIN`, `MAT_PIN`, `TODOS`). | Dispara `onChange`. Filtra por la especialidad operativa. |
| `cboUsuario` | `USUARIO` | Desplegable (`cbo`) | No | Gestores técnicos TDP registrados en el módulo con Permiso 59. | Dispara `onChange`. Permite auditar expedientes asignados a un gestor específico. |

#### Zona B: Barra de Herramientas de la Grilla (Toolbar)

| Identificador UI | Control / Icono | Tipo de Control | ¿Oblig.? | Valor por Defecto / Formato | Comportamiento y Función Operativa |
|---|---|---|:---:|---|---|
| `txtBuscadorRapido` | Placeholder: `Buscar registros...` | Entrada de Texto (`txt`) con lupa | No | Cadena alfanumérica libre | Búsqueda reactiva instantánea (`debounceTime(300ms)`) sobre ItemPlan, PTR, Proyecto, Subproyecto o EECC. |
| `cboPaginacion` | `15 Registros` | Desplegable (`cbo`) con ícono de lista | Sí | `15 Registros` (configurable: 15, 30, 50, 100) | Define el tamaño de página visible en la grilla sin recargar la vista. |
| `btnImprimir` | Ícono Impresora | Botón de Acción (`btn`) | No | Ícono vectorial de impresión | Abre la ventana de impresión del navegador con estilos optimizados para reporte tabular. |
| `btnPantallaCompleta` | Ícono Expandir (4 esquinas) | Botón Toggle (`btn`) | No | Alternancia fullscreen | Maximiza el contenedor de la grilla ocultando menús superiores y laterales. |
| `btnExportarExcelCsv` | Ícono Descarga (Bandeja con flecha) | Botón Menú (`btn`) | No | Opciones `.xlsx` / `.csv` | Exporta la relación visible o filtrada a formato Excel o CSV con codificación UTF-8. |

#### Zona C: Grilla Principal de Cotizaciones (`tblCotizacionesPin` - 13 Columnas Operativas)

| N° Col. | Cabecera Oficial | Identificador UI | Tipo de Dato / Control | Alineación | Regla y Comportamiento en Celda |
|:---:|---|---|---|:---:|---|
| **1** | `ACCIÓN` | `btnValidacion` / `btnDetalleCotizacion` | Botones de Icono (`btn`) | Centro | Contiene dos botones: 1. `btnValidacion`: Botón con check `[✔]`, formalizado en el diseño To-Be con el nombre **"Validación"** (As-Is legado: 'Aprobación', dispara el modal `SELECCIONAR UNA OPCIÓN` en `HU-FIJ-241`/`HU-FIJ-242`). 2. `btnDetalleCotizacion`: Rectángulo verde con dólar blanco `[$]` (abre el modal `mdlDetalleCotizacion`). |
| **2** | `PTR` | `lblColPtr` | Alfanumérico (ej. `2019-25060013`) | Centro | Código unívoco de la petición de trabajo (PTR) generada en cotización. |
| **3** | `ITEM PLAN` | `lblColItemplan` | Alfanumérico (ej. `19-2520600013`) | Centro | Código identificador de 10 dígitos del Plan de Obra de Planta Interna. |
| **4** | `PROYECTO` | `lblColProyecto` | Texto (ej. `PIN INDOOR/OUTDOOR`) | Izquierda | Denominación del proyecto maestro de red fija. |
| **5** | `SUB PROY` | `lblColSubproyecto` | Texto (ej. `ADECUACIONES INDOOR/OUTDOOR`) | Izquierda | Subproyecto técnico dependiente. |
| **6** | `ZONAL` | `lblColZonal` | Texto (ej. `ICA`, `LIMA OESTE`) | Centro | Zonal territorial de la central o sala técnica. |
| **7** | `EECC` | `lblColEecc` | Texto (ej. `LARI`, `COBRA`) | Izquierda | Razón social de la Empresa Colaboradora adjudicada. |
| **8** | `DES. AREA` | `lblColDesArea` | Texto (ej. `MO_PIN`) | Centro | Descripción del área de ejecución presupuestal. |
| **9** | `FEC. PREVISTA` | `lblColFecPrevista` | Fecha ISO (`YYYY-MM-DD`, ej. `2020-01-01`) | Centro | Fecha comprometida para el término de los trabajos de instalación. |
| **10** | `VALOR MAT` | `lblColValorMat` | Moneda decimal (ej. `0.00`, `4,168.50`) | Derecha | Costo acumulado de materiales solicitados en la cotización. Formato `S/ #,##0.00`. |
| **11** | `VALOR MO` | `lblColValorMo` | Moneda decimal (ej. `129.57`, `453.50`) | Derecha | Costo acumulado de Mano de Obra derivado de baremos. Formato `S/ #,##0.00`. |
| **12** | `TOTAL` | `lblColTotal` | Moneda decimal (ej. `129.57`, `4,622.00`) | Derecha | Importe consolidado: $\text{VALOR MAT} + \text{VALOR MO}$. Formato `S/ #,##0.00`. |
| **13** | `ESTADO` | `bdgEstadoCotizacion` | Insignia / Badge (`bdg`) | Centro | Código legacy `01` de la cotización/PTR (sobre Itemplan en estado canónico `DISEÑO` [`ID 2`]) normalizado a badge descriptivo To-Be: `Pendiente de Validación` (o `Cotización Pendiente`). |

#### Zona D: Modal Emergente de Auditoría "COTIZACIÓN" (`mdlDetalleCotizacion`)

| N° Col. | Cabecera en Modal | Identificador UI | Tipo de Control / Dato | Alineación | Regla y Comportamiento en Modal |
|:---:|---|---|---|:---:|---|
| **1** | `ACTIVIDAD` | `lblColActividad` | Texto descriptivo | Izquierda | Nombre oficial de la partida según baremo (ej. `TECHNICAL SITE SURVEY RESIDENCIAL`). |
| **2** | `PRECIO` | `lblColPrecio` | Numérico decimal (ej. `43.19`) | Derecha | Tarifa unitaria base pactada en el contrato de la EECC. |
| **3** | `BAREMO` | `lblColBaremo` | Numérico entero (ej. `3`) | Centro | Multiplicador de complejidad o factor baremo de la actividad. |
| **4** | `CANTIDAD` | `lblColCantidad` | Numérico entero (ej. `1`) | Centro | Metrado o unidades físicas cotizadas por la contrata. |
| **5** | `COSTO MO` | `lblColCostoMo` | Moneda decimal (ej. `129.57`) | Derecha | Monto calculado de Mano de Obra: $\text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$. |
| **6** | `PRECIO KIT` | `lblColPrecioKit` | Numérico decimal (ej. `0` o `0.00`) | Derecha | Precio unitario del kit estándar de materiales asociado a la partida. |
| **7** | `COSTO MAT` | `lblColCostoMat` | Moneda decimal (ej. `0.00`) | Derecha | Monto calculado de Materiales: $\text{PRECIO KIT} \times \text{CANTIDAD}$. |
| **8** | `TOTAL` | `lblColTotalPartida` | Moneda decimal (ej. `129.57`) | Derecha | Costo total de la partida: $\text{COSTO MO} + \text{COSTO MAT}$. |
| **Footer** | `Cerrar` | `btnCerrarModalDetalle` | Botón Secundario (`btn`) | Derecha | Cierra la ventana modal sin alterar ningún registro y retorna el foco a la grilla. |

---

### 3.4 Lógica de Fórmulas Matemáticas y Conciliación Financiera

La auditoría analítica del modal `COTIZACIÓN` comprueba y garantiza la consistencia financiera entre el detalle de partidas y la fila resumen en la grilla principal:

1. **Cálculo de Mano de Obra por Partida:**
   $$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$
   *Ejemplo evidenciado en captura:* $43.19 \times 3 \times 1 = 129.57$

2. **Cálculo de Materiales por Partida:**
   $$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$
   *Ejemplo evidenciado en captura:* $0.00 \times 1 = 0.00$

3. **Total de la Partida:**
   $$\text{TOTAL PARTIDA} = \text{COSTO MO} + \text{COSTO MAT}$$
   *Ejemplo evidenciado en captura:* $129.57 + 0.00 = 129.57$

4. **Conciliación Bidireccional Grilla vs Modal:**
   * La sumatoria de las columnas `COSTO MAT` de todas las partidas del modal debe ser idéntica al valor desplegado en la columna `VALOR MAT` de la grilla principal.
   * La sumatoria de las columnas `COSTO MO` debe ser idéntica al valor desplegado en la columna `VALOR MO` de la grilla principal.
   * La sumatoria de las columnas `TOTAL` debe ser idéntica al valor desplegado en la columna `TOTAL` de la grilla principal.

---

## 4. Reglas de Negocio Aplicables (SSOT)

| Código Regla | Nombre de la Regla | Condición Lógica / Validación Algorítmica | Tipo de Control |
|---|---|---|:---:|
| `RN-GLO-001` | Control de Acceso RBAC y Segregación de Funciones | Acceso restringido al universo de 14 perfiles técnicos TDP con Permiso DB ID 59. Prohibición expresa a contratas EECC (IDs 127 y 107). | Seguridad / Bloqueante |
| `RN-GLO-002` | Integridad y Trazabilidad Transaccional | Las consultas de auditoría y exportaciones de datos deben preservar la integridad y estampa de auditoría. | Trazabilidad |
| `RN-FIJ-001` | Validación de Itemplan y Estado Operativo | La grilla lista cotizaciones en estado pendiente de evaluación técnica. | Integridad de Datos |
| `RN-FIJ-011` | Flujo Directo de Planta Interna PIN | Las obras corresponden a recintos internos (centrales, salas técnicas, MDFs) sin requerimiento de licencias municipales en esta fase. | Dominio Operativo |

---

## 5. Mensajería Oficial del Sistema (SSOT Desduplicada)

* **Mensajes de Validación y Bloqueo:**
  * `MSG-FIJ-711`: `"Acceso denegado: este módulo está reservado exclusivamente al Gestor de Integratel."` (Intento de acceso por perfil de contrata o sin permiso DB 59).
  * `MSG-FIJ-691`: `"Su sesión ha expirado, ingrese nuevamente al sistema."` (Token JWT expirado o inválido).
  * `MSG-FIJ-692`: `"Acceso denegado: No cuenta con el permiso requerido para esta acción."` (Ausencia de scope en token).
* **Mensaje Informativo de Grilla:**
  * `MSG-GLO-004`: `"No se encontraron cotizaciones pendientes con los criterios de búsqueda seleccionados."` (Resultado de búsqueda vacío en grilla).

---

## 6. Descripción Detallada de Componentes de Interfaz y Comportamiento UI (To-Be)

### 6.1 Desglose Funcional de Controles y Acciones UI (Estándar Java/.NET)

* **`cboSubproyecto`, `cboEmpresaColaboradora`, `cboZonal`, `cboMesPrevisto`, `cboArea`, `cboUsuario` (Selectores de Cabecera):**
  * *Función Operativa:* Permitir al gestor acotar la cola de trabajo por tipología técnica, contrata, región geográfica, programación mensual, tipo de recurso o gestor asignado.
  * *Evento / Acción Disparadora:* Evento `onChange` al seleccionar cualquier valor.
  * *Validación y Reglas Asociadas:* Selección no excluyente; los filtros operan de forma aditiva en la consulta backend.
  * *Feedback Visual al Usuario:* Al cambiar cualquier filtro, la grilla se bloquea temporalmente mostrando `spnCargaCotizaciones` y refresca los resultados de inmediato.

* **`txtBuscadorRapido` (Buscador Dinámico en Tiempo Real):**
  * *Función Operativa:* Búsqueda rápida interactiva por texto libre sobre los registros cargados en memoria o en paginación reactiva.
  * *Evento / Acción Disparadora:* Evento `onInput` con operador de desaceleración `debounceTime(300ms)`.
  * *Validación y Reglas Asociadas:* Coincidencia parcial insensible a mayúsculas/minúsculas en columnas clave (Itemplan, PTR, Proyecto, Subproyecto, EECC).
  * *Feedback Visual al Usuario:* Filtrado inmediato de filas en la tabla; si no hay coincidencias, renderiza la fila vacía con `MSG-GLO-004`.

* **`tblCotizacionesPin` y `bdgEstadoCotizacion` (Grilla de 13 Columnas con Normalización To-Be):**
  * *Función Operativa:* Presentar el inventario ordenado de cotizaciones con montos financieros de MO y Materiales.
  * *Evento / Acción Disparadora:* Carga inicial de vista o eventos de paginación / ordenamiento.
  * *Validación y Reglas Asociadas:* Normalización del estado numérico legacy: el código de cotización/PTR `01` (Itemplan en estado canónico `DISEÑO` [`ID 2`]) se visualiza como badge descriptivo To-Be `Pendiente de Validación` (o `Cotización Pendiente`).
  * *Feedback Visual al Usuario:* Filas alternadas con efecto hover; montos monetarios alineados a la derecha y formateados en moneda nacional (`S/ #,##0.00`).

* **`btnDetalleCotizacion` y `mdlDetalleCotizacion` (Modal de Desglose Financiero "$"):**
  * *Función Operativa:* Permitir la auditoría granular de actividades, precios unitarios de contrato, factores de baremo y paquetes de kits de materiales.
  * *Evento / Acción Disparadora:* Evento `onClick` sobre el ícono "$" de la fila seleccionada.
  * *Validación y Reglas Asociadas:* Ejecuta las fórmulas canónicas de liquidación comprobadas en las evidencias reales:
    * $\text{Costo MO Total} = \text{Precio} \times \text{Baremo} \times \text{Cantidad}$
    * $\text{Costo Material} = \text{Precio Kit} \times \text{Cantidad}$
    * $\text{Total Partida} = \text{Costo MO Total} + \text{Costo Material}$
  * *Feedback Visual al Usuario:* Despliega modal `mdlDetalleCotizacion` con tabla interna de 8 columnas y botón `Cerrar`.

### 6.2 Experiencia de Usuario y Navegación To-Be (Angular 18+)

* **Estructura y Layout:** Cabecera con barra de herramientas de filtros en tarjeta superior (`pnlFiltros`), grilla principal con paginación reactiva y modal analítico modal flotante (`mat-dialog`).
* **Manejo de Estado Reactivo:** Formulario reactivo `FormGroup` para los filtros con observables combinados mediante `combineLatest` y `debounceTime`. Las filas de la grilla se gestionan mediante una Angular Signal `cotizacionesSignal` que alimenta el `MatTableDataSource`.
* **Flujo de Interacción:**
  1. El Gestor TDP autenticado accede a la ruta `/aprobInterna`.
  2. El sistema valida el scope `fija:aprobacion_pin:read` y carga las cotizaciones pendientes.
  3. El usuario aplica filtros (ej. Zonal: `LIMA OESTE`, Subproyecto: `VIDEO DIGITAL`).
  4. La tabla se actualiza mostrando las 13 columnas operativas con sus montos y badges normalizados.
  5. El usuario pulsa el botón "$" de una fila; el modal `mdlDetalleCotizacion` se abre instantáneamente mostrando el detalle de partidas con sus fórmulas algorítmicas calculadas.
  6. El usuario audita la información y cierra el modal mediante `btnCerrarModalDetalle` para retornar a la grilla principal.

---

## 7. Criterios de Aceptación (BDD Gherkin Exhaustivos)

```gherkin
@HU-FIJ-240 @smoke @happy_path
Escenario: Carga exitosa, aplicación de filtros combinados y visualización de cotizaciones
  Dado que el usuario con rol "TERRITORIO_INGENIERIA_PIN_GESTOR" y scope "fija:aprobacion_pin:read" está autenticado
  Y existen cotizaciones de Planta Interna registradas para Itemplans en estado "DISEÑO" pendientes de evaluación
  Cuando accede a la ruta "/aprobInterna" y selecciona el Subproyecto "ADECUACIONES INDOOR/OUTDOOR" y Zonal "ICA"
  Entonces el sistema consulta las cotizaciones que cumplen ambos criterios
  Y renderiza la grilla "tblCotizacionesPin" mostrando las 13 columnas operativas
  Y la columna Estado muestra la insignia visual "Pendiente de Validación" en lugar del ID numérico "01"
  Y los montos de "VALOR MAT", "VALOR MO" y "TOTAL" se presentan formateados en moneda nacional.

@HU-FIJ-240 @happy_path @modal
Escenario: Inspección analítica de partidas y verificación de fórmulas en modal "$"
  Dado que el gestor visualiza en la grilla el Itemplan "19-2520600013" con PTR "2019-25060013", VALOR MAT "0.00" y VALOR MO "129.57"
  Cuando hace clic en el botón "$" de la columna Acción
  Entonces el sistema abre el modal interactivo "mdlDetalleCotizacion" con el título "COTIZACIÓN"
  Y lista las partidas técnicas en la tabla "tblPartidasCotizacion" detallando:
    | ACTIVIDAD                           | PRECIO | BAREMO | CANTIDAD | COSTO MO | PRECIO KIT | COSTO MAT | TOTAL  |
    | TECHNICAL SITE SURVEY RESIDENCIAL   | 43.19  | 3      | 1        | 129.57   | 0          | 0.00      | 129.57 |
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

## 8. Evidencias Visuales y Referencias de Capturas As-Is

A continuación se registran formalmente las capturas de pantalla del sistema en producción almacenadas localmente en el repositorio:

### Referencia Visual 01: Pantalla Principal de la Bandeja de Aprobación
* **Archivo local:** [`assets/Filtros y tabla principal.png`](assets/Filtros y tabla principal.png)
* **Tipo de Evidencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional:** Presenta la interfaz completa del módulo `/aprobInterna`:
  1. Título superior central: `BANDEJA DE APROBACION INTERNA`.
  2. Panel de filtros superiores de 2 filas x 3 campos: `SUB PROYECTO`, `EECC`, `ZONAL`, `MES PREVISTO EJECUCION`, `AREA`, `USUARIO`.
  3. Toolbar de tabla con buscador dinámico (`Buscar registros...`), selector de página (`15 Registros`) y botones utilitarios (impresión, pantalla completa y descarga).
  4. Grilla de datos con encabezados azul oscuro y 13 columnas operativas: `ACCIÓN` (botones `[✔]` y `[$]`), `PTR`, `ITEM PLAN`, `PROYECTO`, `SUB PROY`, `ZONAL`, `EECC`, `DES. AREA`, `FEC. PREVISTA`, `VALOR MAT`, `VALOR MO`, `TOTAL` y `ESTADO`.

### Referencia Visual 02: Modal Emergente de Detalle de Cotización
* **Archivo local:** [`assets/Detalle Cotización.png`](assets/Detalle Cotización.png)
* **Tipo de Evidencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional:** Muestra el modal emergente titulado `COTIZACIÓN` desplegado tras pulsar el botón `[$]` de la primera fila (`PTR: 2019-25060013`):
  1. Cabecera con banner azul corporativo: `COTIZACIÓN`.
  2. Tabla analítica de 8 columnas: `ACTIVIDAD`, `PRECIO`, `BAREMO`, `CANTIDAD`, `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL`.
  3. Contenido real de la partida: actividad `TECHNICAL SITE SURVEY RESIDENCIAL`, precio `43.19`, baremo `3`, cantidad `1`, costo MO `129.57`, precio kit `0`, costo mat `0.00` y total `129.57`.
  4. Botón de cierre en el pie: `Cerrar`.
