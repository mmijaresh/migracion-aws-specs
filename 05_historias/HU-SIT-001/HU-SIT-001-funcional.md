---
id: HU-SIT-001
title: "Especificación Funcional: Consulta y Listado de Códigos Únicos en Inventario de Sitios"
domain: sites_inventory
bounded_context: sites_inventory
applicable_business_rules:
  - RN-SIT-002
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-007
  - RN-SIT-008
  - RN-GLO-002
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-001 -- Especificación Funcional: Consulta y Listado de Códigos Únicos en Inventario de Sitios

> **Audiencia:** Product Owners, Analistas Funcionales, Diseñadores UX/UI y Analistas QA.  
> **Dominio de Negocio:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Módulo:** Códigos Únicos (`Inicio / Códigos Únicos`)  
> **Estado:** Validado Funcional (Listo para Revisión Integratel)  
> **Última Actualización:** 2026-10-06  
> **Control de Cambios (Ajuste Post-Observación):** Se sincroniza y homologa formalmente la taxonomía del rol de usuario en la declaración funcional acorde a los roles operativos del sistema (`Operaciones`, `Administrador`, `Implementador`, `Contratista (EECC)`) y la capacidad habilitante `"Visualizar Codigo Unico"` según `RN-SIT-005`. Resto de secciones preservadas íntegramente.

---

## Índice del Documento

- [1. Declaración de la Historia](#1-declaración-de-la-historia)
- [2. Descripción del Requerimiento](#2-descripción-del-requerimiento)
  - [2.1 Detalle de la necesidad de negocio](#21-detalle-de-la-necesidad-de-negocio)
  - [2.2 Solución funcional y matriz de controles de pantalla](#22-solución-funcional-y-matriz-de-controles-de-pantalla)
  - [2.3 Delimitación estricta de alcance](#23-delimitación-estricta-de-alcance)
- [3. Matriz de Reglas de Negocio y Validaciones](#3-matriz-de-reglas-de-negocio-y-validaciones)
- [4. Flujo Operativo y Proceso End-to-End](#4-flujo-operativo-y-proceso-end-to-end)
- [5. Prototipos y Estados Visuales (To-Be)](#5-prototipos-y-estados-visuales-to-be)
- [6. Posibles Escenarios Operativos](#6-posibles-escenarios-operativos)
- [7. Criterios de Aceptación (Gherkin BDD para QA)](#7-criterios-de-aceptación-gherkin-bdd-para-qa)
- [8. Evidencias Visuales y Referencias As-Is](#8-evidencias-visuales-y-referencias-as-is)
- [9. Dependencias Funcionales](#9-dependencias-funcionales)
- [10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)](#10-quality-gates-y-criterios-de-listo-dor--dod-funcional)

---

## 1. Declaración de la Historia

**Como** Usuario autenticado con rol `Operaciones`, `Administrador`, `Implementador` o `Contratista (EECC)` que cuente con la capacidad oficial `"Visualizar Codigo Unico"` (con segregación de visibilidad por titularidad según `RN-SIT-005`)  
**Quiero** Consultar, filtrar dinámicamente y listar los sitios del inventario de infraestructura mediante criterios operativos y administrativos, visualizando sus estados de operatividad y exportando los resultados  
**Para** Conocer la situación física y técnica de los sitios, verificar su operatividad y disponer de la información requerida para la planificación de obras e intervenciones con datos segregados por empresa.

---

## 2. Descripción del Requerimiento

### 2.1 Detalle de la necesidad de negocio
En la gestión de infraestructura de telecomunicaciones (*Sites Inventory / Plan de Obras*), el inventario centraliza el universo de estaciones base, torres, antenas y predios de red a nivel nacional. La pantalla de **Códigos Únicos** constituye la puerta de entrada operativa a dicho inventario.

Para permitir una operación eficiente, segura y oportuna:
1. El usuario autenticado accede al módulo `Códigos Únicos` desde el menú principal de Sites Inventory.
2. El sistema recupera y presenta inicialmente una vista compacta de filtros junto con la grilla de resultados paginada (10 registros por página).
3. La información devuelta se segrega automáticamente según la pertenencia corporativa del usuario: los gestores corporativos con perfil global acceden al universo total de estaciones, mientras que los usuarios pertenecientes a empresas colaboradoras (EECC), contratistas o proveedores externos únicamente visualizan aquellos sitios donde su empresa figure como propietaria de infraestructura.
4. El operador puede alternar entre una vista de filtros rápida y una vista completa con criterios avanzados (fechas operativas, condiciones de renta, disolución contractual y banderas de nulos).
5. Se permite la exportación completa de los registros coincidentes hacia formatos de hoja de cálculo (Excel) y texto delimitado (CSV).

---

### 2.2 Solución funcional y matriz de controles de pantalla

La interfaz se organiza en dos bloques funcionales: **Panel de Filtros** y **Grilla de Resultados**.

#### 2.2.1 Panel de Filtros

El panel dispone de dos modalidades mediante el botón **`: MÁS`**:
* **Vista Compacta (Inicial):** Presenta los filtros rápidos `Códigos únicos`, `Nombre estación` y las acciones principales de cabecera.
* **Vista Completa:** Expande los selectores detallados para acotar la búsqueda por condiciones técnicas y contractuales.

| Control / Filtro | Tipo de Control | Obligatorio | Comportamiento Funcional | Estado / Definición |
| :--- | :--- | :---: | :--- | :--- |
| **Códigos únicos** | Campo con lista desplegable multi-select | No | Permite buscar y seleccionar uno o múltiples códigos de sitio (ej: `PI00900`, `AR00864`). Cuenta con icono informativo de ayuda. | Admite selección múltiple de códigos. |
| **Nombre estación** | Campo de texto libre | No | Permite buscar por coincidencia parcial en la denominación asignada a la estación (ej: `LA_TORRE_REEM`). | Búsqueda por coincidencia de texto. Longitud mínima sugerida de una palabra antes del primer guion bajo (`_`). |
| **Tipo de estación** | Selector desplegable | No | Permite acotar por la tipología constructiva o de servicio de la estación. | Catálogo cerrado: `EBC`, `HBTS`, `CATV`, `CAV`, `ERMO`, `URA`, `LOCAL`, `PASIVO`, `RFO`. |
| **Fecha Tráfico** | Selector de fecha | No | Permite filtrar por la fecha exacta en la cual el sitio comenzó a cursar tráfico de red. | Calendario estándar. Se bloquea y limpia si se marca `Fecha Tráfico (Nulos)`. |
| **Fecha Tráfico (Nulos)** | Casilla de verificación (Checkbox) | No | Al marcarse, busca sitios que no tengan fecha de tráfico registrada y deshabilita el selector de fecha específica. | Casilla booleana mutuamente excluyente con el selector de fecha. |
| **Renta** | Selector desplegable | No | Permite filtrar por la modalidad contractual y económica de arrendamiento del predio. | Catálogo: `Con renta[infra]`, `Con renta[piso]`, `Sin renta[infra]`, `Sin renta[piso]`. |
| **Estado Sitio** | Selector desplegable | No | Filtro por la condición administrativa del registro en inventario. | Opciones: `ACTIVO`, `INACTIVO`. |
| **Operatividad Sitio** | Selector desplegable | No | Filtro por la condición técnica de emisión y disponibilidad de servicio del nodo. | Opciones: `OPERATIVO`, `INOPERATIVO`. |
| **Disolución contractual** | Selector desplegable | No | Permite filtrar por la causal legal de disolución o penalidad contractual asociada al predio. | Catálogo: `Plazo forzoso`, `Plazo no forzoso`, `Plazo forzoso (con penalidad)`, `Plazo no forzoso (con penalidad)`. |
| **Propietario servicio** | Selector desplegable | No | Filtra por la entidad titular del servicio prestado. | Opciones: `TDP`, Terceros. |
| **Fecha P.E.S** | Selector de fecha | No | Permite acotar por la fecha hito de Puesta En Servicio. | Calendario estándar. Se bloquea y limpia si se marca `Fecha P.E.S (Nulos)`. |
| **Fecha P.E.S (Nulos)** | Casilla de verificación (Checkbox) | No | Al marcarse, busca sitios que no tengan fecha de P.E.S. registrada y deshabilita el selector de fecha específica. | Casilla booleana mutuamente excluyente con el selector de fecha P.E.S. |

#### 2.2.2 Acciones de Cabecera

| Botón / Acción | Tipo | Comportamiento Funcional |
| :--- | :--- | :--- |
| **`: MÁS`** | Botón de alternancia | Alterna la visualización entre la vista compacta y la vista completa de filtros detallados. |
| **`FILTRAR`** | Botón de acción primario | Ejecuta la consulta aplicando los criterios seleccionados y refresca la grilla posicionándose en la página 1. |
| **`NUEVO`** | Botón de acción secundario | Acceso al formulario de alta de nuevo código único (*Fuera de alcance de esta historia; gobernado por permisos de creación*). |
| **`EXCEL`** | Botón de exportación | Inicia la generación y descarga inmediata de la planilla Excel (`.xlsx`) con los registros resultantes del filtro actual. Emite notificación Toast informativa. |
| **`•••` (Más opciones)** | Menú desplegable | Despliega la opción para descargar la data completa resultante en formato `CSV` (`.csv`). |

#### 2.2.3 Grilla de Resultados

| Columna | Tipo de Dato | Ejemplo Visual | Comportamiento y Reglas de Visualización |
| :--- | :--- | :--- | :--- |
| **Acción** | Menú contextual (`⋮`) | Icono vertical | Menú desplegable por fila con opciones específicas: *Ver Detalle*, *Ver Celdas*, *Ver Fichas Técnicas*, *Editar Código*, *Ver Log de Código*. Las opciones desplegadas están condicionadas por los permisos RBAC del usuario. |
| **Código Único** | Texto alfanumérico | `PI00900`, `AR00863` | Código identificador oficial y único de la estación en el inventario nacional. Incluye icono informativo contextual. |
| **Tipo de estación** | Texto corto | `EBC`, `HBTS` | Tipología estructural o de red asociada a la estación. |
| **Nombre de Estación** | Texto alfanumérico | `LA_TORRE_REEM`, `OCONA_REEM` | Denominación toponímica u operativa oficial del sitio. |
| **Estado global** | Indicador semántico (Badge) | `ACTIVO` (Verde) / `INACTIVO` (Rojo) | Condición administrativa del registro en inventario. |
| **Operatividad global** | Indicador semántico (Badge) | `OPERATIVO` (Verde) / `INOPERATIVO` (Rojo) | Condición técnica y disponibilidad de servicio del nodo. Independiente del Estado Global. |
| **Estado Req. Alta** | Etiqueta de estado | `en-proceso-bs`, `por-asignar`, `finalizado-implementacion` | Estado del requerimiento de incorporación del sitio en el flujo de Búsqueda y Saneamiento (B&S). |

#### 2.2.4 Paginación y Comportamiento de Lista
* **Volumetría por vista:** La grilla presenta bloques de 10 registros por página por defecto.
* **Control de navegación:** Dispone de botones para avanzar (`→`), retroceder (`←`), salto a primera/última página e indicador numérico consolidado del universo encontrado (ej: *17,898 registros / 1,790 páginas*).
* **Persistencia de filtros:** Al navegar entre páginas, se mantienen intactos los criterios de búsqueda seleccionados en el panel de filtros.

---

### 2.3 Delimitación estricta de alcance

#### Alcance Incluido (Scope In)
1. Visualización inicial de pantalla en modo compacto y alternancia al modo extendido mediante botón `: MÁS`.
2. Ejecución de consultas combinadas con uno o múltiples filtros activos.
3. Deshabilitación y limpieza automática de selectores de fecha al marcar las casillas de fechas nulas (`Fecha Tráfico (Nulos)`, `Fecha P.E.S (Nulos)`).
4. Paginación de resultados con indicador de totales y navegación entre páginas.
5. Aplicación estricta de la regla de confidencialidad y segregación por empresa (`RN-SIT-005`).
6. Exportación de resultados a formatos Excel (`.xlsx`) y CSV (`.csv`).
7. Manejo de estados de grilla vacía y mensajes informativos.

#### Alcance Excluido (Scope Out)
1. El formulario y proceso de registro o creación de nuevas estaciones (botón `NUEVO`), el cual corresponde a la historia de alta de sitios.
2. La edición o modificación directa de atributos de las estaciones desde la grilla.
3. La ejecución o derivación de los trámites específicos contenidos en el menú `Acción (⋮)` de cada fila (*Ver Detalle*, *Ver Celdas*, *Fichas Técnicas*, *Editar Código*, *Log de Código*).
4. Procesos de baja, desmantelamiento o reubicación de sitios.

---

## 3. Matriz de Reglas de Negocio y Validaciones

| Código RN | Tipo de Regla | Descripción de la Regla de Negocio | Impacto Operativo |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-002`** | Validación | **Situación de un código único:** Un sitio posee un `Estado Global` (`Activo`/`Inactivo`) y una `Operatividad Global` (`Operativo`/`Inoperativo`). Pueden presentarse válidamente en combinaciones independientes: `Activo/Operativo` (sitio existente con servicio activo), `Activo/Inoperativo` (sitio constituido físicamente pero temporalmente inoperativo por mantenimiento o suspensión) e `Inactivo/Inoperativo` (sitio retirado o desmantelado). | La grilla y los filtros permiten combinar ambos atributos sin bloquear búsquedas. |
| **`RN-SIT-005`** | Bloqueante / Seguridad | **Segregación y confidencialidad por empresa:** Los gestores internos de Integratel con rol global consultan la totalidad del inventario nacional. Las empresas colaboradoras (EECC), contratistas y proveedores externos únicamente pueden visualizar aquellas estaciones donde su empresa esté registrada como titular/propietario de la infraestructura. | Los resultados devueltos se filtran automáticamente en el servidor según la identidad corporativa del usuario. |
| **`RN-SIT-006`** | Validación | **Identificación unívoca de Código Único y Nombre:** Cada estación del inventario está asociada a un código único irrepetible bajo la nomenclatura nacional y a un nombre de estación normalizado. | No pueden existir dos filas con el mismo código único en la grilla. |
| **`RN-SIT-007`** | Validación | **Independencia entre Estado Administrativo y Operatividad:** La condición legal y contractual del predio (`Estado Global`) no condiciona mecánicamente su disponibilidad técnica (`Operatividad Global`). Un sitio formalmente activo puede encontrarse inoperativo. | Se visualizan etiquetas independientes para ambos conceptos en la grilla. |
| **`RN-SIT-008`** | Validación | **Hitos operativos de Puesta en Servicio y Tráfico:** Una estación en etapas de búsqueda, saneamiento o construcción puede figurar en el inventario antes de cursar tráfico o de contar con fecha de Puesta en Servicio (P.E.S.). | El sistema admite y permite filtrar explícitamente sitios con fechas nulas en dichos hitos. |
| **`RN-GLO-002`** | Seguridad | **Prerrequisito de Autenticación y Rol Activo:** Toda operación de consulta o descarga requiere token de sesión JWT válido y roles con permisos sobre el inventario. | Si la sesión caduca o el rol no cuenta con permisos, se restringe el acceso al módulo. |

### Catálogo de Mensajería del Sistema

| Código MSG | Tipo de Mensaje | Texto Oficial del Mensaje | Momento de Presentación |
| :--- | :--- | :--- | :--- |
| **`MSG-SIT-INF-001`** | Informativo | *No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados.* | Cuando la búsqueda no arroja registros que satisfagan los filtros aplicados. |
| **`MSG-SIT-INF-002`** | Informativo | *Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve.* | Al presionar el botón `EXCEL` o la opción de exportar a `CSV`. |
| **`MSG-SIT-ERR-002`** | Error de Sistema | *No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente.* | Ante fallas de comunicación, timeout o indisponibilidad del servicio de consulta. |
| **`MSG-ERR-012`** | Validación | *Los criterios de búsqueda ingresados contienen caracteres o formatos no válidos.* | Al ingresar formatos de fecha inconsistentes o caracteres incompatibles. |

---

## 4. Flujo Operativo y Proceso End-to-End

El siguiente diagrama modela el flujo de interacción del operador con el módulo de consulta y listado de códigos únicos:

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Usuario Autenticado"]) --> Acceso["Navegar a Sites Inventory > Códigos Únicos"]
    Acceso --> CargaInicial["Carga inicial: Consulta automática de primeros 10 registros"]
    
    CargaInicial --> Segregacion{"¿Rol del usuario?"}
    Segregacion -- "Gestor Integratel Global" --> UniversoGlobal["Carga inventario completo"]
    Segregacion -- "Contratista / EECC" --> UniversoEmpresa["Filtra por empresa asociada al usuario (RN-SIT-005)"]
    
    UniversoGlobal --> PresentaGrilla["Presenta grilla en vista compacta con 10 registros y paginador"]
    UniversoEmpresa --> PresentaGrilla
    
    PresentaGrilla --> AccionUsuario{"Acción del usuario"}
    
    AccionUsuario -- "Alternar vista de filtros" --> ToggleFiltros["Presiona botón : MÁS"]
    ToggleFiltros --> DespliegaAvanzados["Expande panel con filtros detallados"]
    DespliegaAvanzados --> AccionUsuario
    
    AccionUsuario -- "Marcar Fecha Nula" --> CheckNulo["Marca casilla Fecha Tráfico o PES Nulos"]
    CheckNulo --> DeshabilitaSelector["Deshabilita selector de fecha correspondiente (RN-SIT-008)"]
    DeshabilitaSelector --> AccionUsuario
    
    AccionUsuario -- "Aplicar Filtros" --> ClickFiltrar["Presiona botón FILTRAR"]
    ClickFiltrar --> ValidarCriterios{"¿Criterios válidos?"}
    ValidarCriterios -- "No" --> MuestraErrorVal["Presenta alerta MSG-ERR-012"]
    MuestraErrorVal --> AccionUsuario
    
    ValidarCriterios -- "Sí" --> EjecutarConsulta["Ejecuta consulta filtrada en backend"]
    EjecutarConsulta --> EvaluarResultados{"¿Existen coincidencias?"}
    
    EvaluarResultados -- "No" --> MuestraVacio["Muestra grilla vacía con mensaje MSG-SIT-INF-001"]
    MuestraVacio --> AccionUsuario
    
    EvaluarResultados -- "Sí" --> ActualizaGrilla["Actualiza grilla con resultados paginados en página 1"]
    ActualizaGrilla --> AccionUsuario
    
    AccionUsuario -- "Navegar páginas" --> Paginacion["Clic en siguiente, anterior o número de página"]
    Paginacion --> ConsultaPagina["Recupera bloque correspondiente de 10 registros"]
    ConsultaPagina --> AccionUsuario
    
    AccionUsuario -- "Exportar a Excel" --> ClickExcel["Presiona botón EXCEL"]
    ClickExcel --> NotificaExcel["Emite Toast MSG-SIT-INF-002 y descarga .xlsx"]
    NotificaExcel --> AccionUsuario
    
    AccionUsuario -- "Exportar a CSV" --> ClickCSV["Presiona ••• > Descargar CSV"]
    ClickCSV --> NotificaCSV["Emite Toast MSG-SIT-INF-002 y descarga .csv"]
    NotificaCSV --> AccionUsuario
    
    AccionUsuario -- "Salir del módulo" --> Fin(["🔴 Fin: Cierre de Sesión o Navegación"])
```

---

## 5. Prototipos y Estados Visuales (To-Be)

### Estado 1: Vista Compacta de Filtros y Grilla Inicial
* Encabezado con título *"Códigos Únicos"* y controles rápidos: campo multi-select de Códigos Únicos, campo de Nombre de Estación y botones `: MÁS`, `FILTRAR`, `NUEVO`, `EXCEL` y `•••`.
* Grilla con 10 filas visibles. Badges semánticos para `Estado global` (*ACTIVO* en verde, *INACTIVO* en rojo) y `Operatividad global` (*OPERATIVO* en verde, *INOPERATIVO* en rojo).
* Pie de tabla con selector de página y leyenda resumen: *"Mostrando 1-10 de 17,898 registros (1,790 páginas)"*.

### Estado 2: Vista Expandida con Filtros Avanzados
* Al pulsar `: MÁS`, el formulario se amplía desplegando dos filas adicionales de controles: Tipo de Estación, selectores y casillas de Fecha Tráfico y P.E.S., Renta, Estado Sitio, Operatividad Sitio, Disolución Contractual y Propietario Servicio.
* Los selectores de fecha se muestran atenuados/deshabilitados cuando la casilla de nulos respectiva se encuentra seleccionada.

### Estado 3: Grilla sin Resultados
* Cuando una búsqueda no arroja coincidencias, la cabecera de la tabla permanece visible y el cuerpo despliega un panel centrado con icono informativo, el texto oficial `MSG-SIT-INF-001` y el contador de registros en cero: *"Mostrando 0 de 0 registros"*.

---

## 6. Posibles Escenarios Operativos

### Escenario 1: Consulta básica por código único específico
* **Contexto:** El usuario ingresa uno o más códigos en el selector rápido (ej: `PI00900`, `AR00864`) y presiona `FILTRAR`.
* **Resultado:** La grilla retorna exactamente las filas correspondientes a dichos códigos, con sus datos de estado y operatividad actualizados.

### Escenario 2: Búsqueda avanzada de estaciones sin fecha de tráfico registrada
* **Contexto:** El gestor necesita identificar estaciones que aún no hayan cursado tráfico. Despliega `: MÁS`, selecciona el tipo de estación `HBTS`, marca la casilla `Fecha Tráfico (Nulos)` y presiona `FILTRAR`.
* **Resultado:** El selector de fecha puntual queda bloqueado y el sistema lista únicamente estaciones `HBTS` cuya fecha de tráfico sea nula.

### Escenario 3: Acceso restringido para empresa colaboradora (Contratista)
* **Contexto:** Un usuario con rol de contratista externo ingresa a la consulta general sin especificar filtros.
* **Resultado:** El sistema aplica en el servidor la regla `RN-SIT-005` y restringe la lista exclusivamente a los sitios donde la empresa del usuario es titular, protegiendo la confidencialidad de la red.

### Escenario 4: Búsqueda combinada sin coincidencias
* **Contexto:** El usuario aplica un filtro de código único con texto que no existe en inventario (ej: `ZZ99999`).
* **Resultado:** Se muestra la grilla vacía acompañada del mensaje informativo `MSG-SIT-INF-001` y se deshabilitan las opciones de exportación por carecer de registros.

---

## 7. Criterios de Aceptación (Gherkin BDD para QA)

```gherkin
@HU-SIT-001 @smoke @happy_path
Scenario: Consulta y listado general de sitios con vista de filtros inicial
  Given el usuario con rol "ROLE_SITE_INVENTORY_VIEWER" y perfil corporativo está autenticado
  When accede al módulo "Códigos Únicos" y envía la solicitud de consulta con paginación por defecto de 10 registros
  Then el sistema retorna el código de respuesta HTTP 200 OK
  And devuelve el listado ordenado de sitios con los campos "Código Único", "Tipo de estación", "Nombre de Estación", "Estado global", "Operatividad global" y "Estado Req. Alta"
  And la respuesta incluye los metadatos de paginación con total de registros y número total de páginas

@HU-SIT-001 @smoke @happy_path
Scenario: Búsqueda combinada con bandera de fecha de tráfico no registrada
  Given el usuario se encuentra en la pantalla de Códigos Únicos con los filtros expandidos
  When selecciona el tipo de estación "HBTS" y marca la casilla "Fecha Tráfico (Nulos)"
  And presiona la acción de filtrar
  Then el sistema ejecuta la consulta aplicando la condición de fecha de tráfico no registrada
  And retorna únicamente estaciones del tipo "HBTS" cuya fecha de tráfico sea nula
  And deshabilita el selector de fecha específica en el formulario

@HU-SIT-001 @security @happy_path
Scenario: Segregación de inventario por empresa para contratista externo
  Given un usuario perteneciente a la empresa contratista "EECC_NORTE" con rol "ROLE_CONTRATISTA" está autenticado
  When realiza una consulta de sitios sin ingresar filtros adicionales
  Then el backend intercepta el identificador de empresa del token de seguridad
  And restringe el resultado exclusivamente a las estaciones donde el propietario de infraestructura coincide con su empresa
  And no visualiza estaciones pertenecientes a otras contratistas u operadores no autorizados

@HU-SIT-001 @validation @negative
Scenario: Búsqueda sin coincidencias en el inventario
  Given el usuario ingresa en el filtro de búsqueda el código único "XX99999" inexistente
  When presiona la acción de filtrar
  Then el backend retorna HTTP 200 OK con una lista de elementos vacía
  And la interfaz despliega el mensaje informativo "MSG-SIT-INF-001"
  And la tabla muestra el indicador de cero registros encontrados

@HU-SIT-001 @export @happy_path
Scenario: Exportación exitosa de resultados a formato Excel
  Given el usuario tiene resultados visibles en la grilla tras aplicar un filtro operativo
  When hace clic en la acción de exportar a Excel
  Then el sistema notifica con el mensaje informativo "MSG-SIT-INF-002"
  And genera y descarga el archivo con formato ".xlsx" conteniendo la totalidad de los registros que cumplen el criterio
```

---

## 8. Evidencias Visuales y Referencias As-Is

### Referencia Visual 01: Pantalla Principal con Filtros Expandidos
* **Archivo local:** `assets/consulta_codigos_unicos_expandido.png`
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Panel de filtros extendido mediante `: MÁS`, visualización de grilla paginada con 10 registros y estados semánticos en verde y rojo.

### Referencia Visual 02: Pantalla Principal con Filtros Colapsados
* **Archivo local:** `assets/consulta_codigos_unicos_colapsado.png`
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Vista inicial simplificada que contiene únicamente los filtros prioritarios de código y nombre de estación.

### Referencia Visual 03: Menú Contextual de Acciones por Fila
* **Archivo local:** `assets/consulta_codigos_unicos_acciones_por_sitio.png`
* **Tipo:** Sistema Actual (As-Is)
* **Descripción:** Menú desplegado al pulsar `⋮` en una fila, mostrando las opciones de detalle, celdas, fichas técnicas y bitácora.

---

## 9. Dependencias Funcionales

* **Módulo de Usuarios y Seguridad (`ms-usuarios-iam`):** Provisión de identidad corporativa, roles RBAC y claim `companyId` en el token JWT para la segregación de datos (`RN-SIT-005`).
* **Catálogos Maestros de Red:** Provisión de listas cerradas de tipos de estación, rentas y disolución contractual.
* **Componente de Exportación:** Servicio de generación de planillas de cálculo y archivos de texto plano.

---

## 10. Quality Gates y Criterios de Listo (DoR / DoD Funcional)

### Definition of Ready (DoR) Funcional
- [x] Reglas de negocio catalogadas y vinculadas formalmente al SSOT (`RN-SIT-002`, `RN-SIT-005`, `RN-SIT-006`, `RN-SIT-007`, `RN-SIT-008`).
- [x] Mensajería oficial alineada a códigos del dominio (`MSG-SIT-INF-001`, `MSG-SIT-INF-002`, `MSG-SIT-ERR-002`, `MSG-ERR-012`).
- [x] Controles y filtros de pantalla detallados con comportamiento funcional y catálogos.
- [x] Criterios de aceptación en formato Gherkin cubriendo casos happy path, validación, seguridad y exportación.
- [x] Evidencias visuales As-Is inventariadas y descritas.

### Definition of Done (DoD) Funcional
- [ ] Validación de la interfaz en Angular contra los criterios de aceptación Gherkin.
- [ ] Pruebas de regresión de seguridad confirmando la segregación de sitios por empresa contratista.
- [ ] Verificación de descarga y contenido íntegro de los reportes en formato Excel y CSV.
- [ ] Aprobación de la especificación funcional por el Product Owner y QA Lead.
