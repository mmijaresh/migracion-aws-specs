---
id: HU-SIT-013
title: Vista de Listado General de Celdas, Consulta Multicriterio
epic: Gestión y Consulta Individual de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-084
  - RN-SIT-085
  - RN-SIT-086
  - RN-SIT-087
  - RN-SIT-088
  - RN-SIT-089
  - RN-SIT-090
  - RN-SIT-091
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-01  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el borrador funcional o verificada en la evidencia visual As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-013`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory`).*
- **Título de la Historia:** Vista de Listado General de Celdas, Consulta Multicriterio.  
  *(✅ Identificado en el requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory (Hublean / Plan de Obras).  
  *(✅ Identificado en la evidencia y en la arquitectura del sistema).*
- **Módulo Funcional:** Cell Inventory / Vista de Listado General de Celdas (`Sites Inventory / Cell Inventory`).  
  *(✅ Módulo indicado en el borrador).*
- **Rol de Usuario (Como):** Usuario con rol operativo o técnico de radiofrecuencia (RF) que posea el permiso explícito `"Visualizador de celdas"` (o scope `Visualizar celdas`).  
  *(✅ Rol y segregación confirmados: conforme a `02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md` y `RN-SIT-005`, los roles contratistas externos y empresas colaboradoras [EECC] tienen vista restringida y segregada exclusivamente a los sitios bajo su titularidad de infraestructura, mientras que los perfiles internos de Telefónica/Integratel cuentan con acceso global irrestricto).*
- **Acción / Necesidad (Quiero):** Permitir la visualización masiva, consulta multicriterio y exportación de datos técnicos, geográficos y de configuración de radiofrecuencia (RF) de las celdas móviles (GSM, UMTS, LTE, NR) asociadas a los sitios y estaciones de la red.  
  *(✅ Enunciado provisto por el analista).*
- **Valor / Beneficio (Para):** Proveer visibilidad centralizada para auditoría técnica de infraestructura, seguimiento de parámetros de red móvil, exportación de inventario para áreas de planificación/RF y acceso rápido a la gestión individual de cada celda y su historial de modificaciones.  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El módulo *Cell Inventory* centraliza los parámetros de radiodifusión celular y equipamiento de las celdas móviles desplegadas a nivel nacional sobre los sitios físicos (estaciones base) gestionados en *Sites Inventory*. Este módulo permite a los ingenieros de RF, gestores de operaciones e implementadores consultar de manera unificada más de 40 atributos técnicos (azimut, tilts, potencia, bandas, portadoras, modelos de antenas y equipos) y generar reportes tanto para propósitos técnicos como de geolocalización(La generacion de los reportes y mapeo de campos se veran en otra historia).
- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma con credenciales válidas y rol asignado.
  2. En el menú de navegación lateral izquierdo (sidebar), ubica y hace clic sobre la opción **"Cell Inventory"**.
  3. El sistema valida los permisos RBAC (`RN-SIT-084`) y carga la vista principal en modo consulta base.
- **Paso posterior en la operación (✅ Entregado):**  
  1. Desde la grilla de resultados, el usuario puede desplegar el menú de acciones (`⋮`) para abrir el formulario modal de edición técnica (`Editar celda`) o consultar la bitácora de auditoría de modificaciones (`Ver Log`).
  2. Asimismo, el usuario puede exportar los resultados a archivos CSV especializados para análisis fuera de línea en herramientas de ingeniería de RF o GIS.
- **Flujo Operativo Paso a Paso (✅ Entregado):**  
  1. **Acceso:** El usuario ingresa a *Cell Inventory* desde el sidebar.
  2. **Carga Inicial:** Se presenta la vista dividida en dos secciones: panel de cabecera (con filtros rápidos y botones de acción) y la grilla inferior paginada a 20 registros con contador general de registros (`RN-SIT-087`).
  3. **Uso de Filtros Iniciales:** El usuario visualiza por defecto dos campos de búsqueda rápida: `Celda` y `Código Único` (provisto con icono interactivo 'X' para borrado rápido).
  4. **Despliegue de Filtros Avanzados:** Al hacer clic en **"+ MÁS"**, se abre un menú desplegable con casillas de verificación (checkboxes) que permite activar campos adicionales según la necesidad de búsqueda (`RN-SIT-086`).
  5. **Ejecución y Reseteo:**
     - Al presionar **"FILTRAR"**, se ejecuta la consulta contra el backend aplicando los criterios configurados (`RN-SIT-085`).
     - Al presionar **"LIMPIAR"**, se blanquean todos los campos y se restablece la grilla a la carga general inicial (`RN-SIT-091`).
  6. **Descarga de Reportes:**
     - Botón **"REPORTE DE CELDAS"**: Genera la descarga en formato CSV con los atributos técnicos completos (`RN-SIT-088`).
     - Botón **"REPORTE GEO"**: Genera la descarga en formato CSV enfocado en coordenadas y geolocalización (`RN-SIT-088`).
  7. **Navegación en la Tabla:** El usuario se desplaza entre páginas numéricas y utiliza el scroll horizontal para revisar las 42 columnas.
   8. **Acciones Contextuales por Fila:** Al pulsar el botón de tres puntos verticales (Acción), se despliegan las opciones:
      - **"Editar celda"** (ícono de lápiz): Conduce al formulario modal de edición técnica (RN-SIT-089, detallado en HU-SIT-033). **Control de Visibilidad RBAC (Poka-Yoke):** Esta opción es visible únicamente si el usuario cuenta con el permiso explícito "Editar celdas" (o rol "Editor Celdas"). Si no posee dicho permiso, la opción no se renderiza en la grilla.
      - **"Ver Log"** (ícono de reloj): Consulta el historial de cambios técnicos y auditoría (RN-SIT-090, detallado en HU-SIT-034).
- **Premisa de Estado Operativo y Seguridad (✅ Entregado):**  
  La visualización del inventario de celdas está condicionada al perfil RBAC del usuario y a la segregación de datos por empresa colaboradora (`RN-SIT-005` y `RN-SIT-084`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera y Filtros de Búsqueda

| Control / Filtro | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Celda** | Input de texto libre | No | Permite buscar por código específico de celda (ej: `C000192827`). Filtro visible por defecto. | ✅ [Dato Entregado]. Búsqueda exacta o parcial por prefijo. |
| **Código Único** | Input de texto con botón clear ('X') | No | Permite buscar por código de estación o sitio físico (ej: `AR00026`, `LI07185`). Dispone de botón 'X' para borrado rápido. Filtro visible por defecto. | ✅ [Dato Entregado]. |
| **Nombre Estación** | Input de texto alfanumérico | No | Filtro avanzado activable desde "+ MÁS". Permite buscar por el nombre formal de la estación (ej: `OCOÑA`, `ASGARD`, `EM_SCELL_ALCANFORES_491`). | ✅ [Dato Entregado]. |
| **Nombre Nodo** | Input de texto alfanumérico | No | Filtro avanzado activable desde "+ MÁS". Permite buscar por el nodo técnico de red (ej: `SRAR1_URA_OCONA`, `LI07185_ASGARD`). | ✅ [Dato Entregado]. |
| **Vendor Equipo** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Conectado al catálogo maestro de fabricantes (ej: `HUAWEI`, `ERICSSON`, `NOKIA`, `ZTE`). | ✅ [Dato Entregado]. Mapeado a catálogo oficial. |
| **Tecnología** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Conectado al catálogo de tecnologías: `1X`, `GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR`. | ✅ [Dato Entregado]. 6 valores oficiales. |
| **Banda Frecuencia** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Conectado al catálogo de frecuencias en MHz: `700`, `850`, `900`, `1900`, `2100`, `2600`, `3500`, etc. | ✅ [Dato Entregado]. 12 valores oficiales. |
| **Propietario [Servicio]** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Operador titular del servicio (ej: `INTEGRATEL`, `TDP`). | ✅ [Dato Entregado]. |
| **Subtipo (EBC)** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Clasificación de estación base: `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA`. | ✅ [Dato Entregado]. 7 valores oficiales. |
| **Ordenar por** | Lista desplegable (Select) | No | Filtro avanzado activable desde "+ MÁS". Define el criterio y columna de ordenamiento de la consulta. Contiene exactamente 6 opciones homologadas: `S. F. Ascendente`, `S. F. Descendente`, `S. L. Ascendente`, `S. L. Descendente`, `Azimuth Ascendente`, `Azimuth Descendente`. | ✅ [Dato Entregado]. Homologada la lista exhaustiva de 6 criterios de ordenamiento oficiales correspondientes a Sector Físico, Sector Lógico y Azimuth (dirección ASC y DESC). |

---

### 3.2 Botones de Acción Masiva en Cabecera

| Botón | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **`+ MÁS`** | Botón desplegable (Dropdown con checkboxes) | No | Al hacer clic, abre un menú desplegable con casillas de verificación para marcar/desmarcar los filtros adicionales (`RN-SIT-086`). | ✅ [Dato Entregado]. Conserva selección en memoria. |
| **`FILTRAR`** | Botón de acción primaria (Submit de búsqueda) | No | Dispara la consulta al backend con los criterios de filtrado seleccionados y recarga la tabla desde la página 1 (`RN-SIT-085`). | ✅ [Dato Entregado]. No ejecuta búsquedas en tiempo real en los inputs. |
| **`LIMPIAR`** | Botón de acción secundaria (Reset) | No | Restablece todos los campos a blanco, reinicia selectores y recarga la tabla con el listado general (`RN-SIT-091`). | ✅ [Dato Entregado]. |
| **`REPORTE DE CELDAS`** | Botón de acción masiva (Exportación) | No | Genera la descarga asíncrona de un archivo CSV de las celdas coincidentes o del total general (`RN-SIT-088`). | ✅ [Dato Entregado]. Dispara notificación toast `MSG-SIT-INF-010`. |
| **`REPORTE GEO`** | Botón de acción masiva (Exportación) | No | Genera la descarga asíncrona de un archivo CSV especializado en geolocalización y coordenadas de celdas coincidentes o del total (`RN-SIT-088`). | ✅ [Dato Entregado]. Dispara notificación toast `MSG-SIT-INF-011`. |

---

### 3.3 Matriz Exhaustiva de Columnas de la Grilla de Celdas (42 Columnas)

La grilla cuenta con paginación de 20 registros por página, scroll horizontal para visualización de columnas amplias y presenta las siguientes 42 columnas conforme a la evidencia As-Is:

| # | Cabecera UI | Nombre del Atributo | Tipo de Dato | Fuente / Catálogo | Descripción y Ejemplo Visual | ⚠️ Estado / Definición |
|:---:|:--- |:--- |:---: |:--- |:--- |:--- |
| 1 | **Acción** | `accion` | Menú contextual | Sistema | Botón de 3 puntos verticales (`⋮`) con opciones flotantes: `Editar celda` y `Ver Log`. | ✅ [Dato Entregado]. |
| 2 | **Cód. Celda** | `codigo_celda` | Alfanumérico | Maestro Celdas | Identificador unívoco de la celda móvil (ej: `C000192827`). | ✅ [Dato Entregado]. |
| 3 | **Propietario [servicio]** | `propietario_servicio` | Texto / Select | Catálogo Propietarios | Empresa u operador titular del servicio (ej: `INTEGRATEL`, `TDP`). | ✅ [Dato Entregado]. |
| 4 | **Cód. Único** | `codigo_unico` | Alfanumérico | Maestro Sitios | Código único del sitio físico o estación portante (ej: `AR00026`, `LI07185`). | ✅ [Dato Entregado]. |
| 5 | **Nombre Estación** | `nombre_estacion` | Texto | Maestro Sitios | Nombre formal de la estación base (ej: `OCOÑA`, `ASGARD`). | ✅ [Dato Entregado]. |
| 6 | **Lat.** | `latitud` | Numérico decimal | Maestro Sitios / Celda | Coordenada de latitud en grados decimales con signo negativo (ej: `-16.43158`). | ✅ [Dato Entregado]. Formato WGS84 decimal. |
| 7 | **Long.** | `longitud` | Numérico decimal | Maestro Sitios / Celda | Coordenada de longitud en grados decimales con signo negativo (ej: `-73.10412`). | ✅ [Dato Entregado]. Formato WGS84 decimal. |
| 8 | **Cód. Cruce** | `codigo_cruce` | Alfanumérico | Maestro Sitios | Código de cruce asociado al sitio (si aplica en la infraestructura). | ✅ [Dato Entregado]. Puede ser nulo/vacío. |
| 9 | **Nombre Nodo** | `nombre_nodo` | Texto | Maestro Red | Identificador técnico del nodo de red (ej: `SRAR1_URA_OCONA`). | ✅ [Dato Entregado]. |
| 10 | **S. F.** | `sector_fisico` | Numérico entero | Configuración RF | Sector físico de instalación en la torre (ej: `1`, `2`, `3`). | ✅ [Dato Entregado]. |
| 11 | **S. L.** | `sector_logico` | Numérico entero | Configuración RF | Sector lógico configurado en la BBU/controlador (ej: `1`, `7`, `24`). | ✅ [Dato Entregado]. |
| 12 | **N Port.** | `numero_portadora` | Alfanumérico | Catálogo Portadoras | Código de designación de portadora (ej: `L1`, `L2`, `C1`, `C2`, `N1`). | ✅ [Dato Entregado]. 16 valores en catálogo. |
| 13 | **Tecn.** | `tecnologia` | Alfanumérico | Catálogo Tecnología | Estándar de tecnología móvil (`GSM`, `UMTS`, `LTE`, `NR`, `1X`, `CAMBIUM`). | ✅ [Dato Entregado]. 6 valores en catálogo. |
| 14 | **B. F.** | `banda_frecuencia` | Alfanumérico | Catálogo Bandas | Rango de frecuencia en MHz (`700`, `850`, `1900`, `2100`, etc.). | ✅ [Dato Entregado]. 12 valores en catálogo. |
| 15 | **Controlador** | `controlador` | Alfanumérico | Catálogo Controladores | Identificador del equipo controlador BSC / RNC (ej: `BSC05HLV`). | ✅ [Dato Entregado]. 181 valores en catálogo. |
| 16 | **Lac Tac** | `lac_tac` | Numérico entero | Red Móvil | Código de área de localización (LAC) o de seguimiento (TAC) (ej: `2300`). | ✅ [Dato Entregado]. |
| 17 | **Enode B** | `enode_b` | Alfanumérico | Red Móvil LTE | Identificador de la radiobase en red LTE (ej: `107185`). Nulo para GSM/UMTS. | ✅ [Dato Entregado]. |
| 18 | **Eutran** | `eutran_cell_id` | Alfanumérico | Red Móvil LTE | E-UTRAN Cell Identifier global (ej: `27439369`). | ✅ [Dato Entregado]. |
| 19 | **Cell ID** | `cell_id` | Numérico entero | Red Móvil | Identificador local de la celda en la estación (ej: `45251`). | ✅ [Dato Entregado]. |
| 20 | **Azimuth** | `azimuth` | Numérico decimal | Configuración Antena | Dirección horizontal de radiación de la antena en grados (0° a 360°, ej: `90`, `210`). | ✅ [Dato Entregado]. |
| 21 | **Tilt M.** | `tilt_mecanico` | Numérico decimal | Configuración Antena | Inclinación mecánica del soporte en grados (ej: `0.00`). | ✅ [Dato Entregado]. Admite negativos. |
| 22 | **Tilt E.** | `tilt_electrico` | Numérico decimal | Configuración Antena | Inclinación eléctrica del diagrama de radiación en grados (ej: `6.60`, `10.10`). | ✅ [Dato Entregado]. |
| 23 | **A. Beam** | `amplitud_beam` | Numérico decimal | Configuración Antena | Ancho del haz horizontal a -3dB / Beamwidth en grados (ej: `63.00`, `65.00`). | ✅ [Dato Entregado]. |
| 24 | **G. Ant.** | `ganancia_antena` | Numérico decimal | Configuración Antena | Ganancia de la antena en dBi (ej: `15.80`, `17.80`). | ✅ [Dato Entregado]. |
| 25 | **Pire** | `pire` | Numérico decimal | Potencia RF | Potencia Isótropa Radiada Equivalente (ej: `57.70`, `63.70`). | ✅ [Dato Entregado]. |
| 26 | **Potencia** | `potencia` | Numérico decimal | Potencia Transmisor | Potencia de salida del transmisor de la celda (ej: `40.00`, `44.80`, `46.00`). | ✅ [Dato Entregado]. |
| 27 | **H. Ant.** | `altura_antena` | Numérico decimal | Estructura Torre | Altura del centro de radiación de la antena sobre el suelo en metros (ej: `22.50`). | ✅ [Dato Entregado]. |
| 28 | **ARFCN** | `arfcn` | Numérico entero | Canalización RF | Absolute Radio Frequency Channel Number asignado a la celda. | ✅ [Dato Entregado]. |
| 29 | **Fecha Crea.** | `fecha_creacion` | Fecha (`DD/MM/YYYY`) | Auditoría | Fecha de registro inicial de la celda en el inventario. | ✅ [Dato Entregado]. |
| 30 | **T. Con.** | `tipo_conector` | Texto | Cableado RF | Tipo y calibre del cable y conector coaxial (ej: `Cable coaxial superflex 1/2" - 50 ohm`). | ✅ [Dato Entregado]. |
| 31 | **P. Con.** | `perdida_conector` | Numérico decimal | Pérdidas RF | Pérdida de inserción del conector en dB (ej: `0.10`). | ✅ [Dato Entregado]. |
| 32 | **Modelo Jumper** | `modelo_jumper` | Alfanumérico | Catálogo Jumpers | Código de modelo de jumper (ej: `FSJ4-50B`, `SCF12-50J`). | ✅ [Dato Entregado]. 18 modelos oficiales. |
| 33 | **L. J.** | `longitud_jumper` | Numérico decimal | Cableado RF | Longitud física del jumper en metros (ej: `3.00`). | ✅ [Dato Entregado]. |
| 34 | **Estado** | `estado` | Texto | Operatividad | Estado operativo/administrativo de la celda (ej: `En servicio`, `Apagada`). | ✅ [Dato Entregado]. |
| 35 | **Departamento** | `departamento` | Texto | Ubigeo Perú | Departamento geográfico donde opera la celda (ej: `LIMA`, `AREQUIPA`). | ✅ [Dato Entregado]. |
| 36 | **Provincia** | `provincia` | Texto | Ubigeo Perú | Provincia geográfica de la celda (ej: `LIMA`, `CAMANÁ`). | ✅ [Dato Entregado]. |
| 37 | **Distrito** | `distrito` | Texto | Ubigeo Perú | Distrito político de la celda (ej: `SAN MIGUEL`, `OCOÑA`). | ✅ [Dato Entregado]. |
| 38 | **Modelo Antena** | `modelo_antena` | Alfanumérico | Catálogo Antenas | Modelo de la antena de radiodifusión (ej: `ESBANT2R4Y65M`, `ATR451714`). | ✅ [Dato Entregado]. 133 modelos oficiales. |
| 39 | **V. Antena** | `vendor_antena` | Texto | Catálogo Marcas | Fabricante de la antena (ej: `ESB`, `HUAWEI`, `KATHREIN`, `COMMSCOPE`). | ✅ [Dato Entregado]. |
| 40 | **Modelo Equipo** | `modelo_equipo` | Alfanumérico | Catálogo Equipos | Modelo de la unidad base BBU/BTS/NodeB (ej: `BBU5900`, `DBS3900`). | ✅ [Dato Entregado]. 36 modelos oficiales. |
| 41 | **V. Equipo** | `vendor_equipo` | Texto | Catálogo Marcas | Fabricante de los equipos celulares (ej: `HUAWEI`, `ERICSSON`, `NOKIA`). | ✅ [Dato Entregado]. |
| 42 | **Subtipo (EBC)** | `subtipo_ebc` | Texto / Select | Catálogo Subtipos EBC | Clasificación de estación celular (ej: `MACRO-CELDA`, `SMALL-CELL`). | ✅ [Dato Entregado]. 7 subtipos oficiales. |

---

### 3.4 Controles de Paginación y Contador

| Componente | Tipo de Control | Comportamiento | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Contador Total** | Microtexto informativo | Presenta la cantidad total de celdas coincidentes con el filtro activo (ej: *"Total registros: 1,842"*). | ✅ [Dato Entregado]. |
| **Selector de Páginas** | Paginador numérico | Permite saltar entre páginas (1, 2, 3...) y botones anterior (`<`) y siguiente (`>`). Paginación fija en 20 registros. | ✅ [Dato Entregado]. |
| **Scroll Horizontal** | Barra de desplazamiento | Permite navegar fluidamente a través de las 42 columnas técnicas manteniendo visible la información. | ✅ [Dato Entregado]. |

---

### 3.5 Acciones Contextuales y Ficha de Detalle / Modales

Al hacer clic en el botón de tres puntos verticales (`⋮`) de la columna `Acción`, se despliega un popover contextual con dos opciones:

#### A. Opción "Editar celda" (ícono de lápiz)
- **Comportamiento As-Is vs To-Be y Control de Visibilidad (`RN-SIT-089`):**
  - **Defecto As-Is (Legacy):** Cualquier usuario con permiso `"Visualizador de celdas"` visualiza la opción "Editar celda" en la grilla y puede abrir el formulario y alterar valores; sin embargo, al presionar guardar, la operación es rechazada por el backend mostrando en pantalla el toast de error genérico: *"Algo salió mal, por favor intente nuevamente."*.
  - **Comportamiento To-Be (Poka-Yoke):** Si el usuario NO posee el permiso explícito `"Editar celdas"` (o rol `"Editor Celdas"`), la opción **"Editar celda" NO se visualiza ni se renderiza en la grilla** (menú contextual de la columna `Acción`). Esto previene aperturas innecesarias y elimina el mensaje de error confuso del sistema legacy. A nivel de backend, todo intento de mutación no autorizado se bloquea con `HTTP 403 Forbidden` (`RN-SIT-084`).
- **Comportamiento al Abrir el Modal (`HU-SIT-033`):** Al hacer clic, abre un modal con el formulario de edición técnica de la celda seleccionada, precargando los parámetros de RF, equipamiento y cableado asociados al `Cód. Celda` (`RN-SIT-089`).
- **Atributos y Modos de Edición (✅ Confirmado):**
  - **Todos los valores del formulario modal son editables** para los usuarios que cuentan con el permiso `"Editar celdas"` (o rol `"Editor Celdas"`). No existen atributos bloqueados en modo solo lectura dentro del formulario (el identificador unívoco de la celda se expone en la cabecera `EDITAR CELDA {codigo_celda}`).
  - Campos editables en el modal: `Estado de servicio` (switch "En Servicio"), `Código unico`, `Nombre Nodo`, `Código Cruce *`, `Sector Físico`, `Sector Lógico`, `Banda Frecuencia`, `Tecnología`, `Número Portadora *`, `Eutran *`, `Cell ID *`, `Lac Tac *`, `Enode B *`, `Tilt Mecánico`, `Tilt Eléctrico`, `Azimuth`, `Altura Antena`, `Pérdida Conector`, `Potencia`, `Modelo Jumper`, `Longitud Jumper`, `Modelo Antena`, `Controlador *`, `Fecha Creación`, `Subtipo (EBC)`, `Modelo Equipo` y `ARFCN *`. *(La lógica de persistencia, validaciones de obligatoriedad y guardado integral se especifican en la HU hija `HU-SIT-033`)*.

#### B. Opción "Ver Log" (ícono de reloj)
- **Comportamiento As-Is y To-Be (`RN-SIT-090` / `HU-SIT-034`):** Al pulsar la opción, despliega la vista/modal `LOG CELDA: {codigo_celda}` que consulta la bitácora de auditoría histórica de la celda seleccionada.
- **Filtros Internos del Historial (✅ Confirmado):**
  - El historial cuenta en su barra superior con filtros internos de consulta para acotar los eventos de auditoría:
    - Campo `Usuario`: Input de texto para filtrar por nombre o identificador del usuario responsable del cambio.
    - Campo `Fecha`: Selector de fecha / rango de fechas para acotar el período de los eventos.
    - Botón `FILTRAR`: Botón de acción para ejecutar la búsqueda sobre los registros de log.
- **Estructura de las Tarjetas de Auditoría (✅ Confirmado):**
  - Cada tarjeta cronológica detalla: fecha y hora de la acción (`DD/MM/YYYY HH:mm:ss`), tipo de acción (ej: `actualizacion`) y usuario que ejecutó la acción (ej: `ivan araujo araujo`).
  - Bloque comparativo de cambios técnicos:
    - `Valores antiguos:` lista de parámetros modificados con sus valores previos (ej: `codigo_cruce`, `sector_logico`, `eutran`, `arfcn`, `controlador`).
    - `Valores nuevos:` lista de parámetros modificados con sus nuevos valores actualizados.
  - Si la celda no registra eventos con los filtros seleccionados o carece de modificaciones previas, presenta el mensaje `MSG-SIT-INF-012` o `MSG-SIT-INF-013`.

---

### 3.6 Fuera de Alcance para esta HU

> 🚫 **Fuera de Alcance:**
> 1. Creación o alta manual de nuevas celdas (se gestionará mediante historia de importación masiva o formulario de alta).
> 2. Eliminación física (Hard Delete) de registros de celdas desde la grilla.
> 3. Lógica de persistencia y guardado del formulario modal de edición (esta HU cubre la invocación y apertura contextual; la persistencia integral de edición se especificará en su HU técnica correspondiente).
> 4. Edición masiva de celdas en bloque desde la grilla.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente en el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Segregación por Empresa** | Usuarios de empresas colaboradoras (EECC) o contratistas únicamente pueden visualizar celdas de sitios bajo su titularidad de infraestructura. Gestores globales (TDP/Integratel) tienen acceso irrestricto. | ✅ Validado. Regla transversal de seguridad. |
| **`RN-SIT-084`** | **Permisos RBAC para Cell Inventory** | El acceso al módulo requiere el permiso explícito `Visualizar Celdas`. Si no cuenta con el permiso, el ítem en el sidebar no se muestra y el backend deniega con `HTTP 403` y `MSG-SIT-ERR-069`. | ✅ Validado. |
| **`RN-SIT-085`** | **Filtrado Bajo Demanda** | La consulta a base de datos solo se ejecuta tras presionar el botón **"FILTRAR"** o presionar `Enter` en los inputs. Los cambios en los filtros no recargan la tabla en tiempo real. Si no hay resultados, muestra `MSG-SIT-INF-009`. | ✅ Validado. Optimización de rendimiento ante volumetrías altas. |
| **`RN-SIT-086`** | **Dinamismo y Persistencia de Filtros (+ MÁS)** | Los filtros avanzados incorporados mediante el menú "+ MÁS" permanecen visibles y retienen sus valores en pantalla durante toda la sesión de consulta hasta que se desmarquen o se pulse "LIMPIAR". | ✅ Validado. |
| **`RN-SIT-087`** | **Paginación Estándar y Conteo General** | Paginación en bloques fijos de 20 registros con contador total de registros y navegación numérica anterior/siguiente. | ✅ Validado. |
| **`RN-SIT-088`** | **Exportación Dual en Formato CSV** | Permite generar dos reportes CSV independientes: "REPORTE DE CELDAS" (42 columnas técnicas completas) y "REPORTE GEO" (coordenadas y ubicación). Si hay filtros activos, acota al subconjunto; si no hay filtros, descarga el universo completo. Si está vacío, no descarga y emite `MSG-SIT-INF-009`. | ✅ Validado. Emite notificaciones `MSG-SIT-INF-010` y `MSG-SIT-INF-011`. |
| **`RN-SIT-089`** | **Navegación Contextual hacia Edición y Control de Visibilidad** | La opción "Editar celda" captura el `Cód. Celda` y abre el modal de edición técnica (`HU-SIT-033`). **Control de Visibilidad RBAC (Poka-Yoke):** Si el usuario no posee el permiso explícito `"Editar celdas"` (o rol `"Editor Celdas"`), la opción "Editar celda" **no se visualiza en el menú contextual (`⋮`) de la grilla**. En el sistema legacy, un usuario con solo visualización podía abrir el modal y al intentar guardar recibía el error genérico *"Algo salió mal, por favor intente nuevamente."*; en el sistema To-Be se corrige ocultando preventivamente la opción en frontend y denegando con `HTTP 403` a nivel de API REST. | ✅ Validado. Regla de seguridad y ocultamiento dinámico en menú contextual. |
| **`RN-SIT-090`** | **Trazabilidad y Consulta de Auditoría (Ver Log)** | La opción "Ver Log" recupera y presenta la bitácora cronológica de modificaciones de la celda (fecha, usuario, parámetro, valor anterior, nuevo valor). Si no hay cambios, emite `MSG-SIT-INF-012`. | ✅ Validado. |
| **`RN-SIT-091`** | **Restablecimiento Completo de Filtros (Reset)** | Al presionar "LIMPIAR", se blanquean todos los campos y selectores, manteniendo los filtros avanzados desplegados y recargando la tabla con la totalidad de registros. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeados formalmente en `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-006`: *"La descarga del reporte de celdas se ha generado exitosamente."*  
    *(✅ Confirmación tras completar la exportación masiva técnica en CSV - `RN-SIT-088`).*
  - `MSG-SIT-SUC-007`: *"La descarga del reporte geográfico se ha generado exitosamente."*  
    *(✅ Confirmación tras completar la exportación del reporte Geo en CSV - `RN-SIT-088`).*
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para modificar este campo o sección del sitio."*  
    *(✅ Control de acceso RBAC granular en edición).*
  - `MSG-SIT-ERR-069`: *"No cuenta con permisos suficientes para acceder al inventario de celdas."*  
    *(✅ Control de acceso denegado HTTP 403 al intentar acceder al módulo o APIs de Cell Inventory - `RN-SIT-084`).*
  - `MSG-SIT-ERR-070`: *"La celda con código {codigo_celda} no existe o no se encuentra disponible."*  
    *(✅ Validación al intentar consultar o editar una celda inexistente - `RN-SIT-089`, `RN-SIT-090`).*
  - `MSG-SIT-ERR-071`: *"Ocurrió un error al generar la exportación del reporte de celdas. Por favor, intente nuevamente."*  
    *(✅ Falla en procesamiento o streaming durante la exportación técnica - `RN-SIT-088`).*
  - `MSG-SIT-ERR-072`: *"Ocurrió un error al generar el reporte geográfico de celdas. Por favor, intente nuevamente."*  
    *(✅ Falla en procesamiento o streaming durante la exportación geográfica - `RN-SIT-088`).*
- **Mensajes Informativos:**
  - `MSG-SIT-INF-009`: *"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."*  
    *(✅ Visualizado cuando la consulta o exportación no arroja registros coincidentes - `RN-SIT-085`, `RN-SIT-088`).*
  - `MSG-SIT-INF-010`: *"Se ha iniciado la generación del reporte de celdas en formato CSV. La descarga comenzará en breve."*  
    *(✅ Toast informativo inmediato al pulsar botón REPORTE DE CELDAS - `RN-SIT-088`).*
  - `MSG-SIT-INF-011`: *"Se ha iniciado la generación del reporte geográfico en formato CSV. La descarga comenzará en breve."*  
    *(✅ Toast informativo inmediato al pulsar botón REPORTE GEO - `RN-SIT-088`).*
  - `MSG-SIT-INF-012`: *"No se registran eventos de auditoría para la celda seleccionada."*  
    *(✅ Visualizado en modal Ver Log cuando no existen cambios previos registrados - `RN-SIT-090`).*
- **Mensajes de Confirmación:**
  - *No aplica para la búsqueda, paginación ni descarga de reportes (acciones de solo lectura).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Pantalla Inicial de Cell Inventory
* **Archivo local:** [`assets/vista_listado_celdas_pantalla_inicial.png`](assets/vista_listado_celdas_pantalla_inicial.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el estado predeterminado de la vista al ingresar desde el sidebar:
  - Filtros fijos en cabecera: `Celda` y `Código Único`.
  - Botones de acción masiva: `+ MÁS`, `FILTRAR`, `LIMPIAR`, `REPORTE DE CELDAS`, `REPORTE GEO`.
  - Grilla de datos paginada con 20 filas por página y contador general de registros en la esquina inferior.
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma UX ágil y limpia en Angular 17+ con componentes accesibles y diseño responsivo.

---

### Referencia Visual 02: Despliegue de Filtros Avanzados (+ MÁS)
* **Archivo local:** [`assets/vista_listado_celdas_filtros_expandidos.png`](assets/vista_listado_celdas_filtros_expandidos.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el panel de búsqueda tras activar los filtros adicionales desde el menú desplegable del botón `+ MÁS`:
  - Se incorporan los selectores y campos: `Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)` y `Ordenar por`.
  - Los campos conservan sus valores ingresados permitiendo consultas multicriterio complejas.
* **Comportamiento esperado en el nuevo sistema:** Selector tipo dropdown con checkboxes y persistencia reactiva de filtros activos.

---

### Referencia Visual 03: Filtrado por Código Único con Limpieza Rápida
* **Archivo local:** [`assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png`](assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consulta acotada al digitar un código de sitio (ej: `LI07185`):
  - El campo cuenta con un icono de borrado rápido ('X') que limpia inmediatamente el texto ingresado.
  - La grilla actualiza las celdas asociadas al sitio físico y el contador refleja únicamente las celdas del código único consultado.
* **Comportamiento esperado en el nuevo sistema:** Mantener el clear button nativo en inputs de búsqueda rápida.

---

### Referencia Visual 04: Menú Flotante de Acciones por Fila
* **Archivo local:** [`assets/vista_listado_celdas_menu_acciones.png`](assets/vista_listado_celdas_menu_acciones.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Detalle del menú flotante (popover) que se abre al pulsar el botón de tres puntos verticales (`Acción`) en cualquier fila:
  - Opción **"Editar celda"** (icono de lápiz): conduce al formulario de edición de la celda.
  - Opción **"Ver Log"** (icono de reloj): permite consultar la bitácora de auditoría histórica.
* **Comportamiento esperado en el nuevo sistema:** Popover contextual no invasivo con soporte de navegación por teclado.

---

### Referencia Visual 05: Desplazamiento Horizontal de Columnas (Tramo RF)
* **Archivo local:** [`assets/vista_listado_celdas_vista_amplia_columnas_1.png`](assets/vista_listado_celdas_vista_amplia_columnas_1.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la sección intermedia de la grilla alcanzada mediante scroll horizontal:
  - Expone parámetros de ingeniería de RF: `Azimuth`, `Tilt M.`, `Tilt E.`, `A. Beam`, `G. Ant.`, `Pire`, `Potencia`, `H. Ant.`, `ARFCN` y `Fecha Crea.`.
* **Comportamiento esperado en el nuevo sistema:** Tabla virtualizada o paginada optimizada para desplazamiento horizontal fluido con cabeceras fijas congeladas (sticky header) y primera columna fija.

---

### Referencia Visual 06: Desplazamiento Horizontal de Columnas (Tramo Cableado y Equipos)
* **Archivo local:** [`assets/vista_listado_celdas_vista_amplia_columnas_2.png`](assets/vista_listado_celdas_vista_amplia_columnas_2.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra las columnas finales de la grilla:
  - Datos de conectividad: `T. Con.`, `P. Con.`, `Modelo Jumper`, `L. J.`.
  - Estado operativo y ubicación geográfica: `Estado`, `Departamento`, `Provincia`, `Distrito`.
  - Equipamiento y antenas: `Modelo Antena`, `V. Antena`, `Modelo Equipo`, `V. Equipo`, `Subtipo (EBC)`.
* **Comportamiento esperado en el nuevo sistema:** Visualización clara con tooltips informativos sobre abreviaturas en cabeceras.

---

### Referencia Visual 07: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de Figma cuando se complete la fase de diseño UI/UX del Design System corporativo.

---

### Referencia Visual 08: Modal de Edición Individual de Celda (HU-SIT-033)
* **Archivo local:** [`assets/modal_editar_celda_individualmente.png`](assets/modal_editar_celda_individualmente.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el formulario modal invocado desde la grilla (`EDITAR CELDA C000193380`). Todos los campos desplegados son editables para usuarios con permiso `"Editar celdas"` (o rol `"Editor Celdas"`). Si el usuario carece de este permiso, la opción no debe renderizarse en la tabla (`RN-SIT-089`).

---

### Referencia Visual 09: Detalle del Log de Auditoría de Celda (HU-SIT-034)
* **Archivo local:** [`assets/log_auditoria_celda.png`](assets/log_auditoria_celda.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la consola de auditoría (`LOG CELDA: C000193381`) invocada desde la grilla. Dispone de filtros de búsqueda por `Usuario`, `Fecha` y botón `FILTRAR`, con tarjetas de eventos cronológicos que exponen la comparativa de valores antiguos versus valores nuevos.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/cell-inventory` *(Path del front del sistema legacy)*
- **Jira / Ticket Origen:** *(⚠️ Pendiente de definir)*.
- **Figma / UX:** *(⚠️ Pendiente de homologación por equipo de Diseño UX)*.
- **HU Hijas Relacionadas:**
  - [`HU-SIT-033`: Edición Individual de Celda](../HU-SIT-033/HU-SIT-033-input.md)
  - [`HU-SIT-034`: Log de Auditoría e Historial de Cambios de Celda](../HU-SIT-034/HU-SIT-034-input.md)
- **Catálogo Oficial de Perfiles y Permisos:** [`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md)
- **Catálogo Oficial de Campos y Valores:** [`02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md)
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md)
