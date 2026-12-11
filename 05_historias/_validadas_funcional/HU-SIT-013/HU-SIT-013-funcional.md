---
id: HU-SIT-013
title: "Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV"
domain: sites_inventory
bounded_context: gestion_celdas
status: Validado_Funcional
last_updated: 2026-10-20
---

# HU-SIT-013 -- Especificación Funcional: Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-013
* **Título:** Vista de Listado General de Celdas, Consulta Multicriterio, Paginación y Exportación Dual CSV
* **Épica:** Gestión y Consulta Individual de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación y RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-20

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-20 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado y el catálogo oficial de reglas de negocio. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la infraestructura de red móvil nacional, los emplazamientos físicos (sitios y estaciones base) alojan múltiples celdas celulares en diversas tecnologías (GSM, UMTS, LTE, NR, CAMBIUM, 1X) y bandas de frecuencia (700 MHz a 3500 MHz). La gestión operativa, planificación de radiofrecuencia (RF), optimización de cobertura y cumplimiento regulatorio requieren la consulta continua y masiva de más de 40 parámetros técnicos por celda (azimut, inclinación mecánica y eléctrica, potencia de transmisión, aperturas de haz, modelos de antenas y equipos controladores).

En el sistema legacy, los operadores experimentaban los siguientes problemas:
* **Falta de Segregación Efectiva:** Ausencia de controles unificados para acotar la visibilidad de celdas a contratistas externos según la titularidad del sitio.
* **Sobrecarga por Consultas No Optimizadas:** Disparos automáticos y concurrentes de búsquedas en tiempo real que degradaban el rendimiento de la red y generaban bloqueos.
* **Defectos de Interfaz y Errores Disruptivos:** Usuarios con perfil de solo lectura podían pulsar la opción "Editar celda" y alterar valores en el formulario modal, pero al intentar guardar el sistema emitía el mensaje confuso: *"Algo salió mal, por favor intente nuevamente."*.
* **Carencia de Exportaciones Especializadas:** Imposibilidad de separar extracciones puramente técnicas de radiofrecuencia frente a reportes orientados a geolocalización y mapas de cobertura.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la consola unificada de *Cell Inventory* bajo arquitectura moderna en Angular 17+:
1. **Consulta Base Paginada y Rendimiento:** Presentación de grilla paginada en bloques de 20 registros con contador general y scroll horizontal fluido para las 42 columnas técnicas con congelamiento de cabeceras.
2. **Filtrado Multicriterio Bajo Demanda:** Filtros fijos en cabecera (`Celda` y `Código Único`) y menú dinámico desplegable **"+ MÁS"** que incorpora selectores avanzados (`Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario`, `Subtipo EBC`) y un criterio de ordenamiento homologado con 6 opciones cerradas.
3. **Mecanismo Preventivo Poka-Yoke de UI:** Ocultamiento dinámico de la opción "Editar celda" en la grilla para usuarios que no posean el permiso `Editar celdas` (o rol `Editor Celdas`), eliminando aperturas inválidas y mensajes de error disruptivos.
4. **Exportación Masiva Dual en CSV:** Descargas independientes para "REPORTE DE CELDAS" (42 columnas técnicas) y "REPORTE GEO" (coordenadas y ubicación), respetando los filtros activos en pantalla o descargando el universo completo si no hay filtros.
5. **Navegación Contextual e Historial de Auditoría:** Acceso directo a la bitácora cronológica "Ver Log" con filtros internos por `Usuario` y `Fecha`.

### 2.3 Valor de Negocio y Beneficios
* **Eficiencia Operativa:** Reducción de tiempos de localización de parámetros celulares y trazabilidad de cambios en menos de 3 clics.
* **Seguridad y Confidencialidad:** Segregación rigurosa por empresa colaboradora conforme a `RN-SIT-005`.
* **Calidad de UX y Cero Errores Falsos:** Prevención proactiva de errores mediante control granular de visibilidad en interfaz.

---

## 3. Actores y Permisos (RBAC y Segregación por Empresa)

Conforme a la matriz oficial de perfiles y capacidades del dominio Sites Inventory (`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`), el acceso y las acciones sobre el inventario de celdas se rigen por la siguiente estructura:

| Rol de Usuario | Permisos Requeridos | Nivel de Visibilidad | Capacidades en la Interfaz |
| :--- | :--- | :--- | :--- |
| **Ingeniero RF / Gestor de Red / Operaciones (TDP/Integratel)** | `Visualizar celdas` (`RN-SIT-084`) | Global (Todo el país) | Consulta, filtrado multicriterio, paginación, descarga de reportes CSV y consulta de auditoría histórica ("Ver Log"). |
| **Editor Celdas / Planificador Móvil** | `Visualizar celdas` y `Editar celdas` (`RN-SIT-084`, `RN-SIT-089`) | Global / Asignado | Todas las capacidades de consulta, más la visualización y apertura de la opción **"Editar celda"** en la grilla (`HU-SIT-033`). |
| **Contratista Externo / Empresa Colaboradora (EECC)** | `Visualizar celdas` (`RN-SIT-005`) | Segregada por Empresa | Visualiza y exporta únicamente las celdas asociadas a sitios físicos cuya titularidad de infraestructura pertenece a su empresa. |
| **Usuario sin permisos en Cell Inventory** | Ninguno | Sin Acceso | El ítem "Cell Inventory" en el sidebar no se renderiza. Intentos de acceso directo se deniegan con HTTP 403 (`MSG-SIT-ERR-069`). |

---

## 4. Matriz Exhaustiva de Campos y Comportamiento de Pantalla

### 4.1 Controles de Cabecera y Filtros de Búsqueda

| Control / Filtro | Tipo de Control | ¿Obligatorio? | Valores Posibles / Formato | Comportamiento Funcional |
| :--- | :--- | :---: | :--- | :--- |
| **Celda** | Input de texto libre | No | Alfanumérico (ej: `C000192827`) | Búsqueda por prefijo o código exacto de la celda móvil. Filtro fijo visible por defecto. |
| **Código Único** | Input de texto con botón clear ('X') | No | Alfanumérico (ej: `LI07185`, `AR00026`) | Búsqueda por el código del sitio físico. Dispone de botón interactivo 'X' para borrado rápido. Filtro fijo visible por defecto. |
| **Nombre Estación** | Input de texto | No | Texto libre (ej: `OCOÑA`, `ASGARD`) | Activable desde "+ MÁS". Filtra por nombre formal de la estación base. |
| **Nombre Nodo** | Input de texto | No | Alfanumérico (ej: `SRAR1_URA_OCONA`) | Activable desde "+ MÁS". Filtra por el identificador del nodo de red. |
| **Vendor Equipo** | Lista desplegable (Select) | No | Catálogo de fabricantes (`HUAWEI`, `ERICSSON`, `NOKIA`, `ZTE`) | Activable desde "+ MÁS". Filtra por fabricante del equipo celular. |
| **Tecnología** | Lista desplegable (Select) | No | `1X`, `GSM`, `UMTS`, `LTE`, `CAMBIUM`, `NR` | Activable desde "+ MÁS". Filtra por estándar de tecnología móvil celular. |
| **Banda Frecuencia** | Lista desplegable (Select) | No | `700`, `850`, `900`, `1900`, `2100`, `2600`, `3500`, etc. | Activable desde "+ MÁS". Filtra por rango de frecuencia de operación en MHz. |
| **Propietario [Servicio]** | Lista desplegable (Select) | No | Operadores autorizados (ej: `INTEGRATEL`, `TDP`) | Activable desde "+ MÁS". Filtra por operador titular del servicio celular. |
| **Subtipo (EBC)** | Lista desplegable (Select) | No | `MACRO-CELDA`, `SMALL-CELL`, `FEMTO-CELDA`, `LAMP-SITE`, `PICO-CELDA`, `MICRO-CELDA`, `NANO-CELDA` | Activable desde "+ MÁS". Filtra por clasificación estructural de la estación base. |
| **Ordenar por** | Lista desplegable (Select) | No | 6 opciones homologadas:<br>- `S. F. Ascendente`<br>- `S. F. Descendente`<br>- `S. L. Ascendente`<br>- `S. L. Descendente`<br>- `Azimuth Ascendente`<br>- `Azimuth Descendente` | Activable desde "+ MÁS". Aplica ordenamiento determinístico sobre Sector Físico, Sector Lógico o Azimuth. |

### 4.2 Botones de Acción Masiva en Cabecera

| Botón | Tipo de Control | Acción y Comportamiento | Mensajería Asociada |
| :--- | :--- | :--- | :--- |
| **`+ MÁS`** | Botón desplegable con checkboxes | Abre menú emergente para seleccionar los filtros avanzados. Los campos seleccionados se renderizan dinámicamente y persisten en pantalla (`RN-SIT-086`). | - |
| **`FILTRAR`** | Botón primario de consulta | Ejecuta la consulta al servidor con todos los filtros activos y recarga la tabla desde la página 1 (`RN-SIT-085`). | Si no hay registros: `MSG-SIT-INF-009` |
| **`LIMPIAR`** | Botón secundario de reset | Blanquea todos los campos de entrada y selectores, conservando visibles los filtros de "+ MÁS" y recargando el catálogo base (`RN-SIT-091`). | - |
| **`REPORTE DE CELDAS`**| Botón masivo de exportación | Genera la descarga en formato CSV con las 42 columnas técnicas completas respetando los filtros activos (`RN-SIT-088`). | Inicio: `MSG-SIT-INF-010`<br>Éxito: `MSG-SIT-SUC-006` |
| **`REPORTE GEO`** | Botón masivo de exportación | Genera la descarga en formato CSV enfocado en coordenadas y ubicación geográfica respetando los filtros activos (`RN-SIT-088`). | Inicio: `MSG-SIT-INF-011`<br>Éxito: `MSG-SIT-SUC-007` |

### 4.3 Matriz Exhaustiva de Columnas de la Grilla (42 Columnas)

| # | Cabecera UI | Campo Funcional | Tipo de Dato | Catálogo / Origen | Descripción y Ejemplo |
|:---:|:--- |:--- |:---: |:--- |:--- |
| 1 | **Acción** | Menú Contextual | Menú emergente | Sistema | Botón `⋮` con opciones: `Editar celda` (condicionado a permiso) y `Ver Log`. |
| 2 | **Cód. Celda** | Código Celda | Alfanumérico | Maestro Celdas | Identificador unívoco de la celda (ej: `C000192827`). |
| 3 | **Propietario [servicio]** | Propietario Servicio | Texto / Select | Catálogo Propietarios | Titular del servicio (ej: `INTEGRATEL`, `TDP`). |
| 4 | **Cód. Único** | Código Único | Alfanumérico | Maestro Sitios | Código del sitio físico portante (ej: `LI07185`). |
| 5 | **Nombre Estación** | Nombre Estación | Texto | Maestro Sitios | Nombre formal de la estación base (ej: `OCOÑA`, `ASGARD`). |
| 6 | **Lat.** | Latitud | Numérico decimal | WGS84 | Coordenada de latitud en grados decimales con signo negativo (ej: `-16.43158`). |
| 7 | **Long.** | Longitud | Numérico decimal | WGS84 | Coordenada de longitud en grados decimales con signo negativo (ej: `-73.10412`). |
| 8 | **Cód. Cruce** | Código Cruce | Alfanumérico | Maestro Sitios | Código de cruce asociado al sitio (si aplica en la infraestructura). |
| 9 | **Nombre Nodo** | Nombre Nodo | Texto | Maestro Red | Identificador del nodo técnico de red (ej: `SRAR1_URA_OCONA`). |
| 10 | **S. F.** | Sector Físico | Numérico entero | Configuración RF | Sector físico de instalación en la torre (ej: `1`, `2`, `3`). |
| 11 | **S. L.** | Sector Lógico | Numérico entero | Configuración RF | Sector lógico configurado en el controlador/BBU (ej: `1`, `7`, `24`). |
| 12 | **N Port.** | Número Portadora | Alfanumérico | Catálogo Portadoras | Código de portadora asignada (ej: `L1`, `L2`, `C1`, `C2`, `N1`). |
| 13 | **Tecn.** | Tecnología | Alfanumérico | Catálogo Tecnología | Estándar celular (`GSM`, `UMTS`, `LTE`, `NR`, `1X`, `CAMBIUM`). |
| 14 | **B. F.** | Banda Frecuencia | Alfanumérico | Catálogo Bandas | Frecuencia en MHz (`700`, `850`, `900`, `1900`, `2100`, etc.). |
| 15 | **Controlador** | Controlador | Alfanumérico | Catálogo Controladores | Identificador del controlador BSC / RNC (ej: `BSC05HLV`). |
| 16 | **Lac Tac** | LAC / TAC | Numérico entero | Red Móvil | Código de área de localización (LAC) o de seguimiento (TAC) (ej: `2300`). |
| 17 | **Enode B** | eNodeB | Alfanumérico | Red Móvil LTE | Identificador de radiobase LTE (ej: `107185`). |
| 18 | **Eutran** | E-UTRAN Cell ID | Alfanumérico | Red Móvil LTE | Identificador global E-UTRAN de la celda (ej: `27439369`). |
| 19 | **Cell ID** | Cell ID | Numérico entero | Red Móvil | Identificador local de la celda en la estación (ej: `45251`). |
| 20 | **Azimuth** | Azimuth | Numérico decimal | Antena RF | Dirección de radiación horizontal en grados (0° a 360°, ej: `125.00`). |
| 21 | **Tilt M.** | Tilt Mecánico | Numérico decimal | Soporte Antena | Inclinación mecánica del soporte en grados (ej: `0.00`). |
| 22 | **Tilt E.** | Tilt Eléctrico | Numérico decimal | Antena RF | Inclinación eléctrica del haz en grados (ej: `6.90`). |
| 23 | **A. Beam** | Amplitud Beam | Numérico decimal | Antena RF | Ancho del haz horizontal a -3dB / Beamwidth en grados (ej: `65.00`). |
| 24 | **G. Ant.** | Ganancia Antena | Numérico decimal | Antena RF | Ganancia de la antena en dBi (ej: `17.50`). |
| 25 | **Pire** | PIRE | Numérico decimal | Transmisor RF | Potencia Isótropa Radiada Equivalente en dBm (ej: `60.00`). |
| 26 | **Potencia** | Potencia Transmisor | Numérico decimal | Transmisor RF | Potencia de salida del transmisor de la celda en Watts (ej: `40.00`). |
| 27 | **H. Ant.** | Altura Antena | Numérico decimal | Estructura Torre | Altura de la antena sobre el nivel del suelo en metros (ej: `45.00`). |
| 28 | **ARFCN** | ARFCN | Numérico entero | Canalización RF | Número de canal de radiofrecuencia asignado. |
| 29 | **Fecha Crea.** | Fecha Creación | Fecha (`DD/MM/YYYY`) | Auditoría | Fecha de registro inicial de la celda en el inventario. |
| 30 | **T. Con.** | Tipo Conector | Texto | Cableado RF | Tipo y calibre de cable y conector coaxial (ej: `Superflex 1/2"`). |
| 31 | **P. Con.** | Pérdida Conector | Numérico decimal | Pérdidas RF | Pérdida de inserción del conector en dB (ej: `0.10`). |
| 32 | **Modelo Jumper** | Modelo Jumper | Alfanumérico | Catálogo Jumpers | Código de modelo del cable jumper (ej: `FSJ4-50B`). |
| 33 | **L. J.** | Longitud Jumper | Numérico decimal | Cableado RF | Longitud física del jumper en metros (ej: `3.00`). |
| 34 | **Estado** | Estado Operativo | Texto | Operatividad | Estado administrativo de la celda (`En servicio`, `Apagada`, etc.). |
| 35 | **Departamento** | Departamento | Texto | Ubigeo Perú | Departamento geográfico del sitio (ej: `PIURA`, `LIMA`). |
| 36 | **Provincia** | Provincia | Texto | Ubigeo Perú | Provincia geográfica del sitio (ej: `SECHURA`, `LIMA`). |
| 37 | **Distrito** | Distrito | Texto | Ubigeo Perú | Distrito político del sitio (ej: `VICE`, `SAN MIGUEL`). |
| 38 | **Modelo Antena** | Modelo Antena | Alfanumérico | Catálogo Antenas | Modelo de la antena de radiación (ej: `ESBANT2R4Y65M`). |
| 39 | **V. Antena** | Fabricante Antena | Texto | Catálogo Marcas | Proveedor o fabricante de la antena (ej: `HUAWEI`, `ESB`). |
| 40 | **Modelo Equipo** | Modelo Equipo | Alfanumérico | Catálogo Equipos | Modelo de unidad base BBU/BTS (ej: `BBU5900`). |
| 41 | **V. Equipo** | Fabricante Equipo | Texto | Catálogo Marcas | Proveedor de los equipos celulares (ej: `HUAWEI`, `ERICSSON`). |
| 42 | **Subtipo (EBC)** | Subtipo EBC | Texto / Select | Catálogo Subtipos | Clasificación de estación celular (ej: `MACRO-CELDA`). |

---

## 5. Reglas de Negocio Oficiales y Mensajería

### 5.1 Reglas de Negocio Vinculadas

| Código | Nombre Oficial | Clasificación | Definición Funcional y Comportamiento |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Segregación por Empresa** | Seguridad / Visibilidad | Las contratistas externas y EECC únicamente visualizan celdas ubicadas en sitios bajo su titularidad de infraestructura. Personal interno de Telefónica/Integratel posee vista global. |
| **`RN-SIT-084`** | **Control de Acceso RBAC para Cell Inventory** | Seguridad / Bloqueante | El acceso al módulo exige el permiso `Visualizar celdas`. Si no lo posee, no se renderiza la opción en el sidebar y todo acceso directo se rechaza con `MSG-SIT-ERR-069`. |
| **`RN-SIT-085`** | **Filtrado Bajo Demanda** | Rendimiento / Operación | Las consultas no se disparan en tiempo real mientras el usuario escribe. Requieren presionar el botón "FILTRAR" o tecla `Enter`. Si no hay resultados, muestra `MSG-SIT-INF-009`. |
| **`RN-SIT-086`** | **Dinamismo y Persistencia de Filtros (+ MÁS)** | Comportamiento UI | Los filtros avanzados seleccionados permanecen visibles y retienen sus valores en pantalla durante la sesión activa hasta ser desmarcados o pulsar "LIMPIAR". |
| **`RN-SIT-087`** | **Paginación Estándar y Conteo General** | Presentación de Datos | Paginación en bloques de 20 registros por página, contador total numérico y scroll horizontal de 42 columnas técnicas. |
| **`RN-SIT-088`** | **Exportación Dual en Formato CSV** | Operación / Descarga | Permite descargar "REPORTE DE CELDAS" (42 columnas técnicas) y "REPORTE GEO" (coordenadas y ubicación). Si hay filtros activos, acota la exportación a los coincidentes; si no hay filtros, descarga el total. |
| **`RN-SIT-089`** | **Navegación Contextual hacia Edición (Poka-Yoke)** | Seguridad / Navegación | La opción "Editar celda" captura el `Cód. Celda` y abre el formulario modal (`HU-SIT-033`). Si el usuario no cuenta con el permiso `Editar celdas` (o rol `Editor Celdas`), la opción **no se renderiza en la grilla**, evitando el error legacy *"Algo salió mal, por favor intente nuevamente."*. |
| **`RN-SIT-090`** | **Trazabilidad y Consulta de Auditoría (Ver Log)** | Auditoría / Consulta | La opción "Ver Log" despliega la consola de historial (`HU-SIT-034`) filtrable por `Usuario` y `Fecha`. Muestra valores antiguos versus valores nuevos. |
| **`RN-SIT-091`** | **Restablecimiento Completo de Filtros (Reset)** | Comportamiento UI | Al pulsar "LIMPIAR", se blanquean todos los campos y selectores, conservando visibles los filtros avanzados de "+ MÁS" y recargando desde la página 1 con la totalidad de registros autorizados. |

### 5.2 Catálogo de Mensajería Asociada

* `MSG-SIT-SUC-006`: *"La descarga del reporte de celdas se ha generado exitosamente."*
* `MSG-SIT-SUC-007`: *"La descarga del reporte geográfico se ha generado exitosamente."*
* `MSG-SIT-INF-009`: *"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."*
* `MSG-SIT-INF-010`: *"Se ha iniciado la generación del reporte de celdas en formato CSV. La descarga comenzará en breve."*
* `MSG-SIT-INF-011`: *"Se ha iniciado la generación del reporte geográfico en formato CSV. La descarga comenzará en breve."*
* `MSG-SIT-INF-012`: *"No se registran eventos de auditoría para la celda seleccionada."*
* `MSG-SIT-ERR-069`: *"No cuenta con permisos suficientes para acceder al inventario de celdas."*
* `MSG-SIT-ERR-070`: *"La celda con código {codigo_celda} no existe o no se encuentra disponible."*
* `MSG-SIT-ERR-071`: *"Ocurrió un error al generar la exportación del reporte de celdas. Por favor, intente nuevamente."*
* `MSG-SIT-ERR-072`: *"Ocurrió un error al generar el reporte geográfico de celdas. Por favor, intente nuevamente."*

---

## 6. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    subgraph sub_usuario ["Actor: Ingeniero RF / Gestor de Red / Contratista"]
        start_node(["🟢 Inicio: Consulta Cell Inventory"])
        act_nav["📋 Navegación: Sidebar > Cell Inventory"]
        act_view_grid["📋 Visualizar Grilla de Celdas (20 reg/pág)<br>Filtros Fijos: Celda y Código Único"]
        decision_accion{"¿Qué acción<br>desea ejecutar?"}
        
        %% Acción 1: Filtrar
        act_mas_filtros["📋 Desplegar '+ MÁS' y seleccionar campos:<br>Estación, Nodo, Vendor, Banda, etc."]
        act_enter_filter["📋 Presionar 'FILTRAR' o tecla Enter"]
        
        %% Acción 2: Limpiar
        act_click_limpiar["📋 Clic en botón 'LIMPIAR'"]
        
        %% Acción 3: Exportar
        act_click_exp_celdas["📋 Clic en 'REPORTE DE CELDAS'"]
        act_click_exp_geo["📋 Clic en 'REPORTE GEO'"]
        
        %% Acción 4: Fila Contextual
        act_click_row_menu["📋 Clic en botón Acción (⋮) de fila"]
        decision_row_opcion{"¿Opción<br>seleccionada?"}
        act_select_edit["📋 Seleccionar: Editar celda"]
        act_select_log["📋 Seleccionar: Ver Log"]
    end

    subgraph sub_frontend ["Microfrontend Angular 17+"]
        ui_check_rbac{"¿Tiene permiso<br>Visualizar celdas?"}
        ui_hide_sidebar["🔴 Ocultar ítem en sidebar"]
        ui_render_grid["📋 Renderizar tabla 42 columnas,<br>paginador y contador general"]
        ui_show_edit_option{"¿Posee permiso<br>Editar celdas? (Poka-Yoke)"}
        ui_render_edit["📋 Renderizar opción 'Editar celda'"]
        ui_hide_edit["🚫 Ocultar opción 'Editar celda'<br>(Evita error al guardar)"]
        ui_open_modal_edit["📋 Abrir Modal Editar Celda (HU-SIT-033)"]
        ui_open_modal_log["📋 Abrir Vista/Modal Log Celda (HU-SIT-034)"]
        ui_send_filter_req["📋 Despachar petición de consulta con filtros"]
        ui_reset_inputs["📋 Blanquear campos de entrada y selectores"]
        ui_notify_export["📋 Emitir Toast Informativo<br>(MSG-SIT-INF-010 / MSG-SIT-INF-011)"]
    end

    subgraph sub_sistema ["Servicios de Backend / Seguridad"]
        be_eval_empresa["🔒 Aplicar filtro por titularidad<br>de empresa (RN-SIT-005)"]
        be_query_celdas["📋 Recuperar celdas paginadas y ordenadas"]
        be_count_total["📋 Calcular Total de Registros Coincidentes"]
        be_stream_csv["📋 Generar descarga streaming CSV<br>(Respetando filtros activos)"]
    end

    start_node --> act_nav
    act_nav --> ui_check_rbac
    ui_check_rbac -->|"No"| ui_hide_sidebar
    ui_check_rbac -->|"Sí"| be_eval_empresa
    be_eval_empresa --> be_query_celdas
    be_query_celdas --> be_count_total
    be_count_total --> ui_render_grid
    ui_render_grid --> act_view_grid
    act_view_grid --> decision_accion

    %% Flujo Filtro
    decision_accion -->|"Configurar filtros"| act_mas_filtros
    act_mas_filtros --> act_enter_filter
    decision_accion -->|"Filtrar directo"| act_enter_filter
    act_enter_filter --> ui_send_filter_req
    ui_send_filter_req --> be_query_celdas

    %% Flujo Limpiar
    decision_accion -->|"Restablecer"| act_click_limpiar
    act_click_limpiar --> ui_reset_inputs
    ui_reset_inputs --> be_query_celdas

    %% Flujo Exportación
    decision_accion -->|"Descargar Reporte Celdas"| act_click_exp_celdas
    act_click_exp_celdas --> ui_notify_export
    ui_notify_export --> be_stream_csv

    decision_accion -->|"Descargar Reporte Geo"| act_click_exp_geo
    act_click_exp_geo --> ui_notify_export

    %% Flujo Acciones de Fila
    decision_accion -->|"Acción por Celda"| act_click_row_menu
    act_click_row_menu --> ui_show_edit_option
    ui_show_edit_option -->|"Sí"| ui_render_edit
    ui_show_edit_option -->|"No"| ui_hide_edit
    ui_render_edit --> decision_row_opcion
    decision_row_opcion -->|"Editar celda"| act_select_edit
    decision_row_opcion -->|"Ver Log"| act_select_log
    act_select_edit --> ui_open_modal_edit
    act_select_log --> ui_open_modal_log
```

---

## 7. Prototipos de Pantalla y Estados To-Be de Interfaz

### 7.1 Estado Base (Carga Inicial)
* **Cabecera de Filtros:** Presenta fijos únicamente dos campos: `Celda` y `Código Único` (con botón 'X' de borrado rápido).
* **Barra de Acciones Masivas:** Botones `+ MÁS`, `FILTRAR`, `LIMPIAR`, `REPORTE DE CELDAS` y `REPORTE GEO`.
* **Grilla Principal:** Renderiza las primeras 20 celdas del inventario con contador numérico general visible en la parte inferior (ej: *"Total registros: 1,842"*). Cabecera estática (sticky header) y primera columna congelada con el botón de menú `Acción` (`⋮`).

### 7.2 Estado de Filtros Avanzados Expandidos (+ MÁS)
* Al pulsar `+ MÁS`, se despliega un popover con checkboxes que permite activar: `Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)` y `Ordenar por`.
* El selector `Ordenar por` ofrece estrictamente las 6 opciones homologadas:
  1. `S. F. Ascendente`
  2. `S. F. Descendente`
  3. `S. L. Ascendente`
  4. `S. L. Descendente`
  5. `Azimuth Ascendente`
  6. `Azimuth Descendente`

### 7.3 Comportamiento Poka-Yoke en Menú de Acciones por Fila
* **Para usuarios con permiso "Editar celdas":** Al hacer clic en el botón `⋮` de una celda, el popover expone:
  - `Editar celda` (ícono de lápiz)
  - `Ver Log` (ícono de reloj)
* **Para usuarios con solo "Visualizador de celdas":** El popover renderiza únicamente:
  - `Ver Log` (ícono de reloj)
  La opción "Editar celda" queda completamente oculta en la interfaz.

---

## 8. Escenarios Operativos y Casos de Uso

### Caso de Uso 1: Consulta Técnica de Celdas por Sitio Específico
Un ingeniero de optimización requiere analizar las celdas montadas sobre la estación base `LI07185`:
1. El usuario digita `LI07185` en el campo `Código Único`.
2. Presiona `Enter` o hace clic en `FILTRAR`.
3. La grilla actualiza los resultados mostrando únicamente las 6 celdas asociadas a ese sitio.
4. Mediante el scroll horizontal, revisa Azimuth, Tilts y Potencia.
5. Pulsa el botón `REPORTE DE CELDAS` para descargar la ficha en CSV y cargarla en su software de propagación de RF.

### Caso de Uso 2: Auditoría de Cambios Técnicos en una Celda Observada
Un supervisor técnico detecta una degradación de cobertura en la celda `C000193381`:
1. El usuario ubica la celda en la grilla y pulsa el botón contextual `⋮`.
2. Selecciona la opción `Ver Log`.
3. Se abre la consola de auditoría `LOG CELDA: C000193381`.
4. El usuario acota por fecha reciente y localiza el evento de actualización donde el usuario `ivan araujo araujo` modificó el `sector_logico` y el `controlador`, contrastando los valores antiguos vs nuevos.

---

## 9. Criterios de Aceptación BDD (Gherkin Oficial)

```gherkin
@HU-SIT-013 @smoke @happy_path @listado_base
Scenario: Consulta y carga inicial paginada del inventario de celdas
  Given el usuario autenticado con rol "OPERACIONES_RF" y permiso "Visualizar celdas" accede a la plataforma
  When navega hacia el módulo "Cell Inventory" desde el sidebar
  Then el sistema valida la autorización RBAC con status HTTP 200
  And presenta la grilla de celdas con paginación fija de 20 registros por página
  And muestra el contador total general de registros autorizados en el pie de página
  And expone visibles en cabecera los filtros fijos "Celda" y "Código Único"
  And la grilla cuenta con scroll horizontal para visualizar las 42 columnas técnicas

@HU-SIT-013 @happy_path @filtros_ordenamiento
Scenario: Filtrado multicriterio avanzado con ordenamiento homologado
  Given el usuario se encuentra en la vista de Cell Inventory
  When hace clic en el botón "+ MÁS" y marca los filtros "Tecnología", "Banda Frecuencia" y "Ordenar por"
  And selecciona Tecnología "LTE", Banda Frecuencia "700" y Ordenar por "Azimuth Ascendente"
  And hace clic en el botón primario "FILTRAR"
  Then el backend procesa la consulta aplicando los criterios seleccionados
  And la tabla recarga los resultados posicionándose en la página 1
  And las celdas listadas corresponden a tecnología LTE en banda 700 ordenadas de menor a mayor Azimuth

@HU-SIT-013 @happy_path @exportacion_dual
Scenario: Exportación exitosa de celdas coincidentes a archivo CSV
  Given el usuario mantiene activo un filtro por Código Único "LI07185" con 6 celdas coincidentes
  When hace clic en el botón masivo "REPORTE DE CELDAS"
  Then el frontend emite de inmediato el toast informativo "MSG-SIT-INF-010"
  And el navegador descarga asíncronamente el archivo CSV conteniendo las 42 columnas técnicas de las 6 celdas
  And el sistema registra el evento de telemetría de exportación en Kafka

@HU-SIT-013 @security @poka_yoke_edicion
Scenario: Ocultamiento de la opción Editar Celda para usuarios sin permiso de mutación
  Given un usuario autenticado cuenta únicamente con el permiso "Visualizar celdas" y carece de "Editar celdas"
  When visualiza la grilla de celdas y pulsa el botón de opciones "Acción" (⋮) de una fila
  Then el menú contextual únicamente renderiza la opción "Ver Log"
  And la opción "Editar celda" no se muestra en el menú desplegable
  And si el usuario intenta invocar la API de edición directamente el backend deniega con HTTP 403 Forbidden

@HU-SIT-013 @validation @reset_filtros
Scenario: Limpieza completa de criterios mediante botón LIMPIAR
  Given el usuario tiene digitado el texto "C00019" en Celda y filtros avanzados activos
  When pulsa el botón secundario "LIMPIAR"
  Then todos los campos de texto y selectores se restablecen a su estado vacío
  And los filtros avanzados de "+ MÁS" permanecen visibles en cabecera en estado blanco
  And la tabla recarga automáticamente desde la página 1 con la totalidad de registros autorizados
```

---

## 10. Evidencias Visuales As-Is, Dependencias y Quality Gates

### 10.1 Evidencias Visuales As-Is
* **Referencia Visual 01:** Pantalla Inicial de Cell Inventory ([`assets/vista_listado_celdas_pantalla_inicial.png`](assets/vista_listado_celdas_pantalla_inicial.png)).
* **Referencia Visual 02:** Despliegue de filtros avanzados (+ MÁS) ([`assets/vista_listado_celdas_filtros_expandidos.png`](assets/vista_listado_celdas_filtros_expandidos.png)).
* **Referencia Visual 03:** Búsqueda rápida por Código Único con botón 'X' ([`assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png`](assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png)).
* **Referencia Visual 04:** Menú contextual flotante de acciones por fila ([`assets/vista_listado_celdas_menu_acciones.png`](assets/vista_listado_celdas_menu_acciones.png)).
* **Referencia Visual 05:** Desplazamiento horizontal parámetros de radiofrecuencia ([`assets/vista_listado_celdas_vista_amplia_columnas_1.png`](assets/vista_listado_celdas_vista_amplia_columnas_1.png)).
* **Referencia Visual 06:** Desplazamiento horizontal cableado, equipamiento y ubicación ([`assets/vista_listado_celdas_vista_amplia_columnas_2.png`](assets/vista_listado_celdas_vista_amplia_columnas_2.png)).
* **Referencia Visual 08:** Modal de edición individual de celdas (`HU-SIT-033`) ([`assets/modal_editar_celda_individualmente.png`](assets/modal_editar_celda_individualmente.png)).
* **Referencia Visual 09:** Consola de auditoría de celda (`HU-SIT-034`) ([`assets/log_auditoria_celda.png`](assets/log_auditoria_celda.png)).

### 10.2 Dependencias e Interacciones Cross-Domain
* **Dominio `usuarios`:** Validación de tokens JWT, scopes RBAC (`sites:cells:read`, `sites:cells:write`) y pertenencia institucional de empresa para segregación de datos (`RN-SIT-005`).
* **HU Hija `HU-SIT-033`:** Especificación integral de edición de parámetros celulares y persistencia transaccional.
* **HU Hija `HU-SIT-034`:** Especificación de la vista detallada de auditoría y log histórico.

### 10.3 Quality Gates Funcionales (Definition of Ready / Done)
* **DoR (Definition of Ready):**
  - [x] Borrador funcional homologado y auditado sin parámetros ambiguos.
  - [x] 6 criterios de ordenamiento homologados por el equipo funcional.
  - [x] Regla Poka-Yoke de visibilidad de edición definida formalmente.
  - [x] Reglas de negocio catalogadas en `01_glosario/reglas_negocio/sites_inventory.md`.
* **DoD (Definition of Done):**
  - [x] 100% de escenarios BDD Gherkin cubiertos y verificados.
  - [x] Evidencias visuales As-Is vinculadas con rutas relativas a `assets/`.
  - [x] Visor interactivo HTML generado y validado con renderizado Mermaid nativo.
