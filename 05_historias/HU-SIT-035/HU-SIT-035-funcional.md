---
id: HU-SIT-035
title: "Especificación Funcional: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-035 -- Especificación Funcional: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-035
* **Título:** Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos
* **Épica:** Gestión y Consulta Individual de Celdas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-013 (Vista de Listado General de Celdas)
* **Prioridad:** Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado y catálogo oficial de reglas de negocio. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
El inventario de red celular de Sites Inventory centraliza y consolida más de 119,000 celdas activas a nivel nacional pertenecientes a diversas tecnologías móviles (1X, GSM, UMTS, LTE, CAMBIUM, NR). 

En el sistema legacy, los operadores de telecomunicaciones, planificadores de red e ingenieros de radiofrecuencia (RF) se enfrentaban a las siguientes dificultades operativas:
* **Saturación y Caída del Navegador por Volumetría Masiva:** Al intentar exportar el parque celular nacional, el servidor intentaba cargar todos los registros en memoria antes de transferirlos, provocando desbordamientos de memoria (*OutOfMemory*), tiempos de espera excesivos y bloqueos completos del navegador web.
* **Inconsistencia de Filtros entre Vista y Descarga:** Cuando un usuario aplicaba filtros avanzados en pantalla, en ocasiones el sistema no trasladaba dichos criterios al motor de exportación, entregando reportes desalineados con los datos visualizados en la grilla.
* **Falta de Retroalimentación Inmediata:** Al presionar los botones de descarga, el usuario no recibía confirmación visual inmediata, lo que inducía a pulsaciones repetidas que multiplicaban las peticiones concurrentes y degradaban el rendimiento general de la plataforma.
* **Riesgo de Incompatibilidad por Separadores:** El uso de comas o puntos y comas en archivos planos causaba continuas rupturas de formato al abrirse en herramientas analíticas debido a textos que contenían descripciones con comas o coordenadas geográficas con puntos.

### 2.2 Solución Propuesta
Digitalizar y estandarizar la funcionalidad de **Descarga y Exportación en Streaming de Reportes de Celdas y Geo** integrada en la cabecera del módulo *Cell Inventory* (`HU-SIT-013`) bajo arquitectura web moderna en Angular 17+:
1. **Doble Botón de Exportación Especializada:** Disposición de dos botones de acción primarios e independientes en la barra superior de Cell Inventory: `"REPORTE DE CELDAS"` (41 columnas técnicas) y `"REPORTE GEO"` (58 columnas con atributos geográficos y de infraestructura soportante).
2. **Sensibilidad Total a Filtros Dinámicos:** Si el usuario aplica filtros fijos (`Celda`, `Código Único`) o activa campos dinámicos mediante el menú popover `[⋮ MÁS]` (`Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, etc.) y pulsa "FILTRAR", el archivo descargado contiene exactamente el subconjunto acotado de celdas. Si no hay filtros, descarga el inventario nacional completo.
3. **Mecanismo de Streaming Continuo:** Implementación de transferencia progresiva de datos por streaming HTTP (*Chunked Transfer*) directo desde el motor de datos, iniciando la descarga en el cliente de manera instantánea sin sobrecargar la memoria del servidor.
4. **Feedback Visual Inmediato (Toast):** Despliegue automático de una alerta no intrusiva con el mensaje *"Se está descargando"* (`MSG-SIT-INF-014`) al hacer clic en cualquiera de los botones, deshabilitando temporalmente el botón presionado durante 3 segundos para evitar ejecuciones duplicadas.
5. **Estándar Robusto con Pleca (`|`):** Generación de archivos planos delimitados por pleca vertical (`|`), codificación UTF-8 sin BOM, comillas dobles protectoras y fechas formateadas estrictamente en estándar `DD/MM/YYYY`.

### 2.3 Valor de Negocio y Beneficios
* **Alta Disponibilidad y Resiliencia:** Capacidad de extraer más de 119,000 registros sin tiempos de espera frustrantes ni bloqueos de interfaz.
* **Consistencia Operativa y Analítica:** Alineación milimétrica entre lo que el ingeniero observa en su grilla filtrada y el archivo CSV que descarga.
* **Interoperabilidad Inmediata:** Integración directa con herramientas de radiofrecuencia, sistemas de información geográfica (GIS como QGIS, Google Earth) y modelos de datos corporativos.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en la Exportación |
| :--- | :--- | :--- |
| **Ingeniero RF / Planificador de Red** | Personal Interno Telefónica / Integratel | Exporta reportes acotados por vendor, tecnología o banda para optimización de cobertura y capacidad. |
| **Auditor de Inventario Celular** | Personal Interno Telefónica / Integratel | Descarga el parque celular completo para auditorías periódicas y control de configuración. |
| **Gestor de Despliegue Móvil** | Personal Interno Telefónica / Integratel | Extrae reportes geográficos para verificar avance de obras y compartición de infraestructura. |
| **Contratista / Torrero (EECC)** | Empresa Colaboradora Externa | **Acceso Denegado de forma absoluta.** No posee el permiso `Visualizar celdas` en la matriz oficial y tiene denegada la descarga. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Asignado | ¿Visualiza Botones de Reporte? | ¿Autorizado a Descargar? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Visualizar celdas` | **Sí** | **Sí** | Acceso irrestricto a la descarga de ambos reportes. |
| **Ingeniero RF / Planificador** | `Visualizar celdas` | **Sí** | **Sí** | Acceso irrestricto a la descarga de ambos reportes. |
| **Gestor de Despliegue** | `Visualizar celdas` | **Sí** | **Sí** | Acceso irrestricto a la descarga de ambos reportes. |
| **Usuario sin permiso celdas** | Ninguno en celdas | **No** | **No** | Botones no disponibles; intento por endpoint retorna `HTTP 403 Forbidden` (`MSG-SIT-ERR-123`). |
| **Contratista / Torrero (EECC)** | Ninguno en celdas | **No** | **No** | Exclusión absoluta en frontend y backend conforme a `RN-SIT-005`. |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Barra de Acciones y Controles de Cabecera (Cell Inventory)

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Input "Celda"** | Campo de texto libre | Cabecera (Fijo) | Permite ingresar directamente el código de la celda (ej: `C000193381`). |
| **Input "Código Único"** | Campo de texto con 'X' | Cabecera (Fijo) | Permite ingresar el código de sitio físico portante (ej: `PI00399`) con botón de limpieza rápida. |
| **Botón `[⋮ MÁS]`** | Botón con Popover | Cabecera | Despliega verticalmente un menú emergente con 8 casillas de verificación para activar filtros avanzados (`RN-SIT-086`). |
| **Botón "FILTRAR"** | Botón de acción secundario | Cabecera | Ejecuta la consulta acotando la grilla de celdas al criterio seleccionado. |
| **Botón "LIMPIAR"** | Botón secundario outline | Cabecera | Limpia todos los filtros (fijos y avanzados), desmarca casillas y restablece el universo total nacional (`RN-SIT-091`). |
| **Botón "REPORTE DE CELDAS"** | Botón primario (Púrpura `#70147B`) | Extremo derecho | Inicia el streaming del archivo CSV con los 41 campos técnicos (`reporte-celdas-DD-MM-YYYY.csv`). |
| **Botón "REPORTE GEO"** | Botón primario (Fucsia `#E024D9`) | Extremo derecho | Inicia el streaming del archivo CSV con los 58 campos geo y de torre (`reporte-geo-DD-MM-YYYY.csv`). |
| **Toast Informativo** | Notificación flotante | Superior derecha | Despliega *"Se está descargando"* (`MSG-SIT-INF-014`) y deshabilita el botón presionado por 3 segundos. |
| **Contador de Registros** | Etiqueta informativa | Pie/Cabecera de grilla | Informa el volumen total de celdas evaluadas (ej: *"119879"* o *"Total 12"*). |

### 4.2 Menú Popover de Filtros Avanzados (`[⋮ MÁS]`) (`RN-SIT-086`)
Al hacer clic sobre el botón `[⋮ MÁS]`, se despliega un panel flotante con 8 casillas de verificación. Al marcar una casilla, el campo correspondiente se inserta dinámicamente en la cabecera:
1. `Nombre Estación` (Texto libre)
2. `Nombre Nodo` (Texto libre)
3. `Vendor Equipo` (Lista desplegable: Huawei, Ericsson, Nokia, ZTE)
4. `Tecnología` (Lista desplegable: 1X, GSM, UMTS, LTE, CAMBIUM, NR)
5. `Banda Frecuencia` (Lista desplegable: 700, 850, 1900, AWS, 3500)
6. `Propietario [Servicio]` (Lista desplegable: TDP, Integratel)
7. `Subtipo (EBC)` (Lista desplegable: Macro-Celda, Micro-Celda, Small-Cell)
8. `Ordenar por` (Lista de criterios de ordenamiento)

### 4.3 Especificación Común de los Archivos Planos CSV (`RN-SIT-174`)
* **Extensión y Formato:** Archivo plano `.csv`.
* **Codificación:** `UTF-8` sin BOM (preserva tildes, eñes y caracteres especiales).
* **Separador de Campos:** Pleca vertical (`|`). Prohibido el uso de comas o puntos y comas.
* **Protección de Cadenas (Quoting):** Cadenas con espacios o caracteres especiales encapsuladas entre comillas dobles (`"..."`), escapando comillas internas (`""`).
* **Formato de Fechas Internas:** `DD/MM/YYYY` en todas las columnas de fecha (ej: `08/10/2026`).
* **Compresión:** Entrega directa sin compresión gzip adicional (paridad estricta As-Is).
* **Nomenclatura Temporal (`RN-SIT-177`):**
  - Reporte de Celdas: `reporte-celdas-DD-MM-YYYY.csv`
  - Reporte Geo: `reporte-geo-DD-MM-YYYY.csv`

### 4.4 Matriz de Campos: Reporte de Celdas (41 Columnas)

| # | Nombre de Columna en CSV | Bloque Funcional | Tipo de Dato | Ejemplo de Valor | Descripción Funcional |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `Cód. Celda` | Identificación | Alfanumérico | `C000193381` | Código unívoco asignado a la celda. |
| 2 | `Propietario [servicio]` | Operatividad | Texto | `INTEGRATEL` / `TDP` | Titular del servicio móvil de telecomunicaciones. |
| 3 | `Cód. Único` | Sitio | Alfanumérico | `PI00399` | Código Único del sitio físico portante. |
| 4 | `Nombre Estación` | Sitio | Texto | `MISKIMAYO` | Nombre de la estación base de telecomunicaciones. |
| 5 | `Lat.` | Ubicación | Decimal WGS84 | `-6.013761` | Coordenada geográfica de latitud del sitio. |
| 6 | `Long.` | Ubicación | Decimal WGS84 | `-80.832769` | Coordenada geográfica de longitud del sitio. |
| 7 | `Cód. Cruce` | Identificación | Alfanumérico | `CRU-0912` | Código de cruce técnico. |
| 8 | `Subtipo (EBC)` | Clasificación | Catálogo | `MICRO-CELDA` | Subtipo de estación base celular. |
| 9 | `Nombre Nodo` | Identificación | Texto | `PI00399_MISKIMAYO` | Nombre identificador técnico del nodo de red. |
| 10 | `S. F.` | Sectorización | Entero | `1` | Sector físico en la estructura soportante. |
| 11 | `S. L.` | Sectorización | Entero | `1` | Sector lógico en la unidad base BBU. |
| 12 | `N Port.` | Red | Alfanumérico | `1` | Número de portadora radio asignada. |
| 13 | `Tecn.` | Red | Catálogo | `LTE` / `GSM` | Estándar de tecnología celular de acceso. |
| 14 | `B. F.` | Red | Catálogo | `700` / `850` | Banda operativa de frecuencia (MHz). |
| 15 | `Controlador` | Red | Catálogo | `BSC01HTR` | Controlador de red asignado (BSC/RNC). |
| 16 | `Lac Tac` | Identificadores | Entero | `7308` | Local Area Code / Tracking Area Code. |
| 17 | `Enode B` | Identificadores | Entero | `736399` | Identificador de estación eNodeB (LTE). |
| 18 | `Eutran` | Identificadores | Bigint | `188518153` | E-UTRAN Cell Identifier. |
| 19 | `Cell ID` | Identificadores | Entero | `14506` | Identificador local de celda. |
| 20 | `Azimuth` | Antena / RF | Entero / Decimal | `220` | Orientación angular geográfica respecto al norte (0°-360°). |
| 21 | `Tilt M.` | Antena / RF | Decimal | `0.00` | Inclinación mecánica del soporte de la antena (°). |
| 22 | `Tilt E.` | Antena / RF | Decimal | `6.70` | Inclinación eléctrica del haz de radiación (°). |
| 23 | `A. Beam` | Ingeniería RF | Decimal | `63.00` | Ancho del haz horizontal (Beamwidth) (°). |
| 24 | `G. Ant.` | Ingeniería RF | Decimal | `15.80` | Ganancia nominal de la antena en dBi. |
| 25 | `Pire` | Ingeniería RF | Decimal | `55.70` | Potencia Isótropa Radiada Equivalente calculada. |
| 26 | `Potencia` | Antena / RF | Decimal | `40.00` | Potencia de transmisión en Watts/dBm. |
| 27 | `H. Ant.` | Antena / Infra | Decimal | `45.00` | Altura de la antena sobre el terreno (m). |
| 28 | `ARFCN` | Red | Alfanumérico | `9360` | Canalización de frecuencia absoluta. |
| 29 | `Fecha Crea.` | Hito Temporal | Fecha | `08/10/2026` | Fecha de creación/alta formateada estrictamente como `DD/MM/YYYY`. |
| 30 | `T. Con` | Conectividad | Catálogo | `Cable coaxial 1/2"` | Tipo y calibre del cable conector coaxial. |
| 31 | `P. Con` | Conectividad | Decimal | `0.10` | Pérdida de inserción del conector en dB. |
| 32 | `Modelo Jumper` | Conectividad | Catálogo | `FSJ4-50B` | Modelo técnico homologado del cable jumper. |
| 33 | `L. J.` | Conectividad | Entero | `3` | Longitud física del cable jumper en metros. |
| 34 | `Estado` | Operatividad | Catálogo | `En servicio` | Estado operativo en el inventario. |
| 35 | `Departamento` | Territorial | Texto | `PIURA` | Departamento político donde se ubica el sitio. |
| 36 | `Provincia` | Territorial | Texto | `SECHURA` | Provincia política donde se ubica el sitio. |
| 37 | `Distrito` | Territorial | Texto | `SECHURA` | Distrito político donde se ubica el sitio. |
| 38 | `Modelo Antena` | Hardware | Catálogo | `ESBANT2R4Y65M` | Modelo de antena homologada instalada. |
| 39 | `V. Antena` | Hardware | Texto | `ESB` | Fabricante / Vendor de la antena. |
| 40 | `Modelo Equipo` | Hardware | Catálogo | `BBU5900` | Modelo de la unidad base de procesamiento. |
| 41 | `V. Equipo` | Hardware | Texto | `HUAWEI` | Fabricante / Vendor de la unidad base. |

### 4.5 Matriz de Campos: Reporte Geo (58 Columnas)
El "Reporte Geo" hereda la totalidad de los 41 campos del Reporte de Celdas y adiciona 17 campos específicos de emplazamiento físico, entorno territorial e infraestructura de torre:
* **Campos 1 al 34:** Idénticos al Reporte de Celdas (`Cód. Celda` hasta `Estado`).
* **Campo 35:** `Ran sharing` (Condición de compartición de infraestructura radio: `SI` / `NO`).
* **Campos 36 al 42:** Campos territoriales y de modelos (`Departamento`, `Provincia`, `Distrito`, `Modelo Antena`, `V. Antena`, `Modelo Equipo`, `V. Equipo`).
* **Campos 43 al 58 (16 variables de infraestructura y torre):**
  - 43: `M.S.N.M` (Metros sobre el nivel del mar del terreno).
  - 44: `Direccion` (Dirección física o referencia del predio).
  - 45: `Tipo de zona` (Clasificación territorial: Rural / Urbana).
  - 46: `Código Ubigeo` (Código INE/Ubigeo oficial de 10 dígitos).
  - 47: `Centro poblado` (Nombre del centro poblado asignado).
  - 48: `Ubicación de torre` (Tipo de ambiente: Outdoor / Indoor).
  - 49: `Clasificación de torre` (Greenfield / Rooftop).
  - 50: `Tipo de torre` (Autosoportada / Ventada / Monopolo).
  - 51: `Altura de torre (m)` (Altura física de la torre en metros).
  - 52: `Altura de edificio (m)` (Altura de la edificación soporte en azoteas).
  - 53: `Tipo de Mimetizado` (Solución estética o mimetización ambiental).
  - 54: `Mimetizado` (Estado de mimetización: Aplica / No Aplica).
  - 55: `Propietario [infra]` (Titular de la torre o estructura portante).
  - 56: `Propietario [piso]` (Titular o arrendador del terreno físico).
  - 57: `Medio Tx` (Medio de transporte: Fibra Óptica / Microondas / Satelital).
  - 58: `Tipo Estación` (Tipo de estación: EBC / HBTS).

---

## 5. Reglas de Negocio Aplicables

* **`RN-SIT-005` [Seguridad y Segregación por Empresa - Bloqueante]:**
  - Personal interno corporativo de Telefónica e Integratel tiene acceso irrestricto a la descarga masiva a nivel nacional.
  - Los contratistas, proveedores y empresas colaboradoras externas (`TORRERO`, `CONTRATISTA`) carecen del permiso `Visualizar celdas` y tienen denegada la exportación de reportes.
* **`RN-SIT-086` [Dinamismo y Persistencia de Filtros Avanzados (`⋮ MÁS`)]:**
  - Controla la presentación de los 8 filtros avanzados mediante casillas de verificación en popover. Al activarse se acoplan al panel de búsqueda y persisten sus valores durante la sesión activa hasta desmarcarlas o presionar "LIMPIAR".
* **`RN-SIT-088` [Exportación Dual en Formato CSV (Celdas y Geo)]:**
  - Dispone dos botones de exportación masiva independientes. La extracción se delimita por los filtros activos en pantalla; si no hay filtros, descarga el universo total. Si no hay coincidencias emite `MSG-SIT-INF-009`.
* **`RN-SIT-174` [Estándar de Formato, Delimitador y Codificación CSV]:**
  - Archivo plano `.csv` codificado en UTF-8 sin BOM. Separador obligatorio por pleca vertical (`|`). Comillas dobles para textos especiales. Fechas en formato `DD/MM/YYYY`. Salida directa sin compresión gzip adicional.
* **`RN-SIT-175` [Sensibilidad a Filtros Dinámicos y Alcance de Datos]:**
  - Si existen filtros activos tras pulsar "FILTRAR", el archivo CSV descargará exactamente las celdas coincidentes con dicho filtro (ej: 12 filas). Si no hay filtros, descarga el inventario nacional completo (>119,000 registros). Si no hay coincidencias, emite `MSG-SIT-INF-009`.
* **`RN-SIT-176` [Generación y Descarga Continua en Streaming HTTP (Chunked Transfer)]:**
  - La transmisión se realiza mediante streaming continuo directo desde base de datos vía Chunked Transfer Encoding sin cargar el dataset completo en memoria RAM del servidor. Previene bloqueos en navegador y errores de OutOfMemory. Si se interrumpe emite `MSG-SIT-ERR-122`.
* **`RN-SIT-177` [Segregación, Independencia y Nomenclatura Temporal de Reportes]:**
  - Los botones operan de forma independiente y asíncrona. Al pulsarlos, se muestra el Toast inmediato `MSG-SIT-INF-014` (*"Se está descargando"*) y se deshabilita el botón por 3 segundos para prevenir clics dobles. Nombres determinísticos: `reporte-celdas-DD-MM-YYYY.csv` y `reporte-geo-DD-MM-YYYY.csv`.
* **`RN-SIT-178` [Control de Acceso y Autorización RBAC para Descarga de Reportes Celulares]:**
  - Requiere el permiso oficial `Visualizar celdas`. De carecer de él, el backend deniega con `HTTP 403 Forbidden` y el mensaje `MSG-SIT-ERR-123`.

---

## 6. Catálogo Oficial de Mensajería

| Código Oficial | Tipo | Texto del Mensaje | Disparador / Causa Funcional |
| :--- | :---: | :--- | :--- |
| **`MSG-SIT-INF-014`** | Informativo | *"Se está descargando"* | Toast flotante inmediato desplegado al hacer clic en REPORTE DE CELDAS o REPORTE GEO (`RN-SIT-177`). |
| **`MSG-SIT-INF-009`** | Informativo | *"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."* | Desplegado cuando se pulsa un botón de descarga pero los filtros aplicados arrojan cero coincidencias (`RN-SIT-175`). |
| **`MSG-SIT-INF-010`** | Informativo | *"Se ha iniciado la generación del reporte de celdas en formato CSV. La descarga comenzará en breve."* | Notificación informativa detallada para logs de aplicación y canales de soporte. |
| **`MSG-SIT-INF-011`** | Informativo | *"Se ha iniciado la generación del reporte geográfico en formato CSV. La descarga comenzará en breve."* | Notificación informativa detallada para logs de aplicación y canales de soporte. |
| **`MSG-SIT-ERR-122`** | Error | *"No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos."* | Alerta desplegada si la conexión de streaming HTTP se interrumpe prematuramente (`RN-SIT-176`). |
| **`MSG-SIT-ERR-123`** | Error / Seguridad | *"No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory."* | Denegación de acceso cuando un usuario sin el permiso asignado intenta descargar reportes (`RN-SIT-178`). |

---

## 7. Flujo Operativo y Diagrama de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    subgraph G1 ["1. Acceso y Configuración de Filtros (Cell Inventory)"]
        A(["🟢 Inicio: Usuario en Cell Inventory"]) --> B{"¿Tiene permiso<br>Visualizar celdas?<br>(RN-SIT-178)"}
        B -- "No" --> C["🚫 Deniega acceso a botones y emite MSG-SIT-ERR-123"]
        B -- "Sí" --> D["Visualiza grilla de celdas y barra de acciones"]
        D --> E{"¿Desea aplicar<br>filtros de búsqueda?"}
        
        E -- "Sin Filtros / Universo Total" --> F["Mantiene grilla base (>119,000 celdas)"]
        
        E -- "Aplicar Filtros" --> G["Diligencia filtros fijos: Celda o Código Único"]
        G --> H{"¿Desea filtros<br>adicionales?"}
        H -- "Sí" --> I["Presiona botón [⋮ MÁS] y marca casillas (RN-SIT-086)"]
        I --> J["Diligencia campos avanzados (Vendor, Tecnología, Banda, etc.)"]
        H -- "No" --> K["Presiona botón 'FILTRAR'"]
        J --> K
        K --> L["Grilla se acota y contador actualiza (ej: Total 12)"]
    end

    subgraph G2 ["2. Selección de Reporte y Feedback Inmediato"]
        F --> M{"¿Qué reporte<br>desea descargar?"}
        L --> M
        
        M -- "Reporte de Celdas" --> N1["Clic en 'REPORTE DE CELDAS'"]
        M -- "Reporte Geo" --> N2["Clic en 'REPORTE GEO'"]
        
        N1 --> O["Despliega Toast flotante 'Se está descargando' (MSG-SIT-INF-014)<br>y deshabilita botón por 3 segundos (RN-SIT-177)"]
        N2 --> O
    end

    subgraph G3 ["3. Validación y Streaming Continuo HTTP"]
        O --> P{"¿Existen celdas<br>coincidentes?<br>(RN-SIT-175)"}
        P -- "No (0 resultados)" --> Q["ℹ️ Muestra: MSG-SIT-INF-009 y aborta descarga"]
        P -- "Sí" --> R["Inicia streaming HTTP (Chunked Transfer) desde base de datos (RN-SIT-176)"]
        
        R --> S{"¿Falla durante<br>la transmisión?"}
        S -- "Sí" --> T["🔴 Cierra conexión y emite MSG-SIT-ERR-122"]
        S -- "No" --> U["Navegador completa descarga de archivo CSV delimitado por pleca '|' (RN-SIT-174)"]
    end

    U --> END(["🔴 Fin de la Operación"])
    Q --> END
    T --> END
```

---

## 8. Escenarios de Aceptación BDD (Gherkin)

```gherkin
Feature: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos (HU-SIT-035)
  Como Usuario Operativo, Planificador de Red o Ingeniero RF
  Quiero descargar de forma independiente los reportes de Celdas y Geo por streaming continuo HTTP
  Para analizar información técnica y geográfica masiva sin bloqueos de servidor ni congelamiento de interfaz

  Background:
    Given el usuario se encuentra autenticado en Sites Inventory con el permiso "Visualizar celdas"
    And se encuentra en la vista principal de Cell Inventory (HU-SIT-013)

  @smoke @happy_path @celdas
  Scenario: Descarga exitosa del Reporte de Celdas completo sin filtros activos
    Given la grilla de celdas no tiene ningún filtro aplicado y el contador refleja 119879 registros
    When el usuario hace clic sobre el botón "REPORTE DE CELDAS"
    Then el sistema despliega de inmediato la notificación Toast "Se está descargando" (MSG-SIT-INF-014)
    And el botón "REPORTE DE CELDAS" se deshabilita temporalmente por 3 segundos para evitar clics dobles
    And el navegador inicia la recepción en streaming del archivo "reporte-celdas-DD-MM-YYYY.csv"
    And la primera fila contiene exactamente los 41 encabezados oficiales separados por pleca "|"
    And el total de líneas de datos transferidas corresponde exactamente al inventario nacional completo

  @smoke @happy_path @geo
  Scenario: Descarga exitosa del Reporte Geo completo sin filtros activos
    Given la grilla de celdas no tiene ningún filtro aplicado
    When el usuario hace clic sobre el botón "REPORTE GEO"
    Then el sistema despliega la notificación Toast "Se está descargando" (MSG-SIT-INF-014)
    And el navegador inicia la recepción en streaming del archivo "reporte-geo-DD-MM-YYYY.csv"
    And la primera fila contiene exactamente los 58 encabezados oficiales separados por pleca "|"
    And los campos del 43 al 58 incluyen las variables de infraestructura y torre (M.S.N.M, Tipo de torre, Altura)

  @filters @streaming @acotado
  Scenario: Descarga de reporte acotado por filtros dinámicos activos
    Given el usuario ingresa el Código Único "PI00399" en la cabecera
    And presiona el botón "FILTRAR"
    And la grilla de celdas se actualiza mostrando "Total 12" celdas coincidentes
    When el usuario hace clic sobre el botón "REPORTE DE CELDAS"
    Then el sistema despliega el Toast "Se está descargando" (MSG-SIT-INF-014)
    And descarga el archivo "reporte-celdas-DD-MM-YYYY.csv" conteniendo exactamente 12 filas de datos más la cabecera
    And todas las filas corresponden al Código Único "PI00399"

  @filters @avanzados
  Scenario: Descarga aplicando filtros avanzados mediante el botón [⋮ MÁS]
    Given el usuario hace clic en el botón "[⋮ MÁS]" y marca la casilla "Tecnología"
    And selecciona "LTE" en el campo dinámico acoplado
    And presiona el botón "FILTRAR"
    When hace clic sobre el botón "REPORTE GEO"
    Then el archivo descargado contiene únicamente celdas cuya tecnología sea "LTE"
    And respeta el estándar de delimitación por pleca "|" y fechas en formato "DD/MM/YYYY"

  @negative @empty_state
  Scenario: Intento de descarga con filtros que arrojan cero resultados coincidentes
    Given el usuario aplica un filtro de celda inexistente "C999999999" y pulsa "FILTRAR"
    And el contador de la grilla refleja "Total 0"
    When hace clic sobre el botón "REPORTE DE CELDAS" o "REPORTE GEO"
    Then el sistema no inicia ninguna descarga de archivo
    And presenta el mensaje informativo "No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-009)

  @security @rbac @forbidden
  Scenario: Bloqueo de descarga para usuario sin permiso o contratista externo EECC
    Given un usuario perteneciente a empresa colaboradora (EECC) o con rol "TORRERO" o "CONTRATISTA"
    When intenta invocar directamente el endpoint de streaming de reportes de celdas
    Then el sistema bloquea inmediatamente la petición con código de estado HTTP 403 Forbidden
    And presenta el mensaje de error "No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory." (MSG-SIT-ERR-123)
```

---

## 9. Evidencias Visuales y Trazabilidad As-Is / To-Be

### 9.1 Referencias Visuales As-Is

#### Referencia Visual 01: Botones de Exportación Masiva en Cabecera de Cell Inventory
* **Archivo local:** `assets/vista_listado_celdas_botones_descarga_reportes.png`
* **Descripción:** Pantalla principal de Cell Inventory con la grilla de celdas, los botones primarios `"REPORTE DE CELDAS"` y `"REPORTE GEO"` en la barra superior derecha y el contador masivo de celdas (>119,000 registros).
* **Comportamiento To-Be:** Preservar la disposición de botones de acción rápida, añadiendo retroalimentación visual reactiva (Toast *"Se está descargando"*) y deshabilitación temporal de 3 segundos para evitar clics dobles.

#### Referencia Visual 02: Búsqueda y Filtrado Dinámico previo a Exportación
* **Archivo local:** `assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png`
* **Descripción:** Grilla acotada por búsqueda de Código Único (`PI00399`) con contador dinámico *"Total 12"*.
* **Comportamiento To-Be:** Consistencia estricta: los mismos parámetros de filtro aplicados en la grilla se propagan al motor de streaming HTTP, generando archivos que coinciden exactamente con la vista del usuario.

#### Referencia Visual 03: Menú Popover de Filtros Avanzados (Botón ⋮ MÁS)
* **Archivo local:** `assets/vista_listado_celdas_boton_mas_filtros_avanzados.png`
* **Descripción:** Menú emergente popover desplegado desde el botón `[⋮ MÁS]` con 8 casillas de verificación configurables.
* **Comportamiento To-Be:** Acople dinámico de inputs y selectores en cabecera sin recargar la pantalla (`RN-SIT-086`), asegurando persistencia de filtros durante la sesión.

---

## 10. Quality Gates Funcionales (DoR / DoD)

### 10.1 Definition of Ready (DoR)
* [x] Borrador funcional inspeccionado y validado (`04_borradores/HU-SIT-035/HU-SIT-035-input.md`).
* [x] Criterios técnicos de formato cerrados (pleca vertical `|`, UTF-8 sin BOM, comillas dobles, fechas `DD/MM/YYYY`, sin gzip).
* [x] Reglas de negocio catalogadas y vinculadas formalmente en `01_glosario/reglas_negocio/sites_inventory.md` (`RN-SIT-005`, `RN-SIT-086`, `RN-SIT-088`, `RN-SIT-174` a `RN-SIT-178`).
* [x] Catálogo de mensajería oficial verificado (`MSG-SIT-INF-014`, `MSG-SIT-INF-009`, `MSG-SIT-ERR-122`, `MSG-SIT-ERR-123`).
* [x] Evidencias visuales As-Is copiadas a la carpeta local de la historia (`assets/`).

### 10.2 Definition of Done (DoD)
* [x] Especificación funcional 100% aislada de código SQL o tablas de base de datos.
* [x] Diagrama de proceso modelado en Mermaid nativo validado sintácticamente.
* [x] Escenarios de prueba BDD Gherkin completos (Happy path Celdas y Geo, filtros dinámicos, resultado vacío y control de seguridad RBAC).
* [x] Visor interactivo HTML funcional generado con controles de zoom/pan y badge de estado `Generado`.
