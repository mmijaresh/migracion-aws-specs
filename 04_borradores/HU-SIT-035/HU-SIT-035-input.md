---
id: HU-SIT-035
title: Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos
epic: Gestión y Consulta Individual de Celdas
domain: sites_inventory
bounded_context: gestion_celdas
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-013
applicable_business_rules:
  - RN-SIT-005
  - RN-SIT-086
  - RN-SIT-088
  - RN-SIT-174
  - RN-SIT-175
  - RN-SIT-176
  - RN-SIT-177
  - RN-SIT-178
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-10-12  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada en el requerimiento funcional o verificada en la evidencia visual As-Is.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, parámetros por homologar o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-035`  
  *(✅ Correlativo libre asignado dentro del dominio `sites_inventory` posterior a la trazabilidad y auditoría de celdas HU-SIT-034).*
- **Título de la Historia:** Descarga y Exportación en Streaming de Reportes de Celdas y Geo con Filtros Dinámicos.  
  *(✅ Título descriptivo oficial alineado al requerimiento funcional).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Web Legacy).  
  *(✅ Identificado en el contexto operativo y evidencias visuales As-Is).*
- **Módulo Funcional:** Cell Inventory / Grilla de Celdas / Exportación Masiva (Ruta funcional: `/uniquecodes/` o `/cell-inventory`).  
  *(✅ Módulo indicado en el borrador funcional).*
- **Rol de Usuario (Como):** Usuario autenticado que cuente con un rol o perfil que contenga el permiso/acceso oficial **`Visualizar celdas`** (tales como `Consultor`, `Creador Celdas`, `Editor Celdas`, `Gestor Implementacion`, `Visualizador Celdas` o `Administrador`), conforme a la matriz oficial de perfiles y permisos RBAC (`02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`).  
  *(✅ Confirmado por el analista funcional: de acuerdo a la matriz oficial de perfiles y permisos, cualquier usuario cuyo rol o perfil contenga el permiso/acceso `Visualizar celdas` está facultado para consultar y descargar reportes. Los roles de contratistas externos o torreras como `CONTRATISTA` o `TORRERO` carecen por defecto de dicho permiso y por ende no tienen acceso a la descarga de reportes celulares, rigiéndose el acceso estrictamente por RBAC y no por titularidad de servicio).*
- **Acción / Necesidad (Quiero):** Descargar de manera independiente dos reportes en formato CSV delimitado por plecas (`|`) —el "Reporte de Celdas" (41 columnas) y el "Reporte Geo" (58 columnas)— aplicando los filtros activos en la grilla de búsqueda o descargando la totalidad del inventario nacional si no existen filtros aplicados.  
  *(✅ Enunciado provisto por el analista funcional).*
- **Valor / Beneficio (Para):** Disponer de información técnica, operativa y de emplazamiento físico de celdas para optimización de radiofrecuencia (RF), cruces analíticos con herramientas GIS y soporte de auditorías regulatorias, mediante generación en streaming continuo HTTP para evitar sobrecargar la memoria RAM del servidor de aplicaciones y eliminar bloqueos o caídas en el navegador ante grandes volúmenes de datos (>119,000 registros).  
  *(✅ Beneficio de negocio confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  El inventario celular de Sites Inventory centraliza y administra más de 119,000 celdas activas a nivel nacional. Los operadores de red, controladores de despliegue móvil e ingenieros de radiofrecuencia requieren extraer subconjuntos específicos o la totalidad de los datos en archivos planos estandarizados para análisis offline, cálculos de balance de enlace, planificación de coberturas y auditorías técnicas. Debido a la alta volumetría, una exportación tradicional en memoria satura el heap del servidor y congela el cliente, haciendo indispensable una arquitectura de streaming continuo.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario inicia sesión en la plataforma Sites Inventory con credenciales corporativas válidas y rol asignado.
  2. En el menú de navegación lateral izquierdo (sidebar), selecciona la opción **"CELL INVENTORY"** (URL legacy `/uniquecodes/`), ingresando a la vista de listado general de celdas (`HU-SIT-013`).
  3. El usuario visualiza la grilla de celdas junto con los contadores de registros en la parte inferior (ej: `119879` total sin filtros).

- **Paso a paso del flujo funcional (✅ Entregado):**  
  - **Flujo A: Descarga General (Sin Filtros):**  
    1. Sin ingresar ningún criterio de búsqueda en la cabecera, el usuario hace clic sobre el botón `"REPORTE DE CELDAS"` o `"REPORTE GEO"`.
    2. El sistema despliega de forma inmediata una notificación flotante (Toast) no intrusiva con el mensaje oficial `"Se está descargando"` (`MSG-SIT-INF-014`).
    3. El backend inicia la transmisión en streaming continuo (Chunked Transfer) de la totalidad del inventario nacional (>119,000 registros).
    4. El navegador web recibe el flujo de datos y descarga el archivo plano `reporte-celdas-DD-MM-YYYY.csv` o `reporte-geo-DD-MM-YYYY.csv` según el botón seleccionado (`RN-SIT-177`).
  - **Flujo B: Descarga Filtrada Dinámica (Filtros Fijos y Filtros Avanzados `⋮ MÁS`):**  
    1. El usuario puede ingresar criterios de búsqueda en los filtros fijos de cabecera (`Celda` o `Código Único` ej: `PI00399`).
    2. Opcionalmente, el usuario pulsa el botón **`[⋮ MÁS]`** (Filtros Avanzados) y marca una o varias casillas en el menú popover desplegable (`Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)`, `Ordenar por`), agregando dinámicamente dichos campos al panel de búsqueda (`RN-SIT-086`).
    3. El usuario completa los parámetros deseados y presiona el botón secundario `"FILTRAR"`. La grilla actualiza las filas coincidentes y el contador refleja la cantidad acotada (ej: *"Total 12"*).
    4. Al hacer clic sobre `"REPORTE DE CELDAS"` o `"REPORTE GEO"`, el sistema muestra el Toast `"Se está descargando"` (`MSG-SIT-INF-014`) e inicia el streaming exportando exactamente el universo de celdas resultante de los filtros activos (`RN-SIT-175`).

- **Paso posterior en la operación (✅ Entregado):**  
  - El usuario procesa los archivos CSV descargados en herramientas analíticas locales (Excel, Python, R, QGIS, Google Earth).
  - A fin de mes, una copia congelada de estos reportes completos a nivel nacional se almacena automáticamente en el repositorio cloud del sistema (ver `HU-SIT-031B`).

- **Premisa de Estado Operativo y Seguridad (✅ Entregado):**  
  - La consulta y descarga de reportes requiere estrictamente que el usuario cuente con un rol o perfil que posea el permiso/acceso oficial **`Visualizar celdas`** en su token JWT (`RN-SIT-178` y matriz oficial `02_contexto/sites_inventory/permisos_perfiles/permisos_perfiles.md`).
  - Segregación por perfil y permisos (`RN-SIT-005`): los usuarios con permiso `Visualizar celdas` consultan y exportan el universo de celdas según los filtros activos. Roles de empresas colaboradoras o torreras (`CONTRATISTA`, `TORRERO`) no tienen asignado este permiso en la matriz oficial y por lo tanto no tienen acceso a la vista ni a la descarga de reportes celulares.
  - La descarga en streaming HTTP (Chunked Transfer) no bloquea la navegación ni la interactividad de la grilla de celdas (`RN-SIT-176`, `RN-SIT-177`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera y Grilla (Cell Inventory)

| Componente / Control | Tipo de Control | ¿Obligatorio? | Comportamiento Funcional As-Is | ⚠️ Estado / Qué falta definir (Auditoría) |
| :--- | :--- | :---: | :--- | :--- |
| **Input Filtro Celda** | Input de texto libre | No | Permite ingresar directamente el identificador alfanumérico de celda (ej: `C000193393`) para búsqueda exacta o coincidencia parcial. Permanece fijo en la barra superior de búsqueda. | ✅ [Dato Entregado]. Filtro base estándar. |
| **Input Filtro Código Único** | Input de texto libre con clear button ('X') | No | Permite ingresar códigos de sitio portante (ej: `PI00399`, `UC00024`). Cuenta con botón reactivo 'X' para borrado rápido. Permanece fijo en la barra superior. | ✅ [Dato Entregado]. Filtro base estándar. |
| **Botón `[⋮ MÁS]` (Filtros Avanzados)** | Botón con Popover (Menú flotante con casillas) | No | Despliega un menú emergente vertical con 8 casillas de verificación (checkboxes) que permite añadir o remover dinámicamente parámetros adicionales de búsqueda (`RN-SIT-086`):<br>1. `Nombre Estación`<br>2. `Nombre Nodo`<br>3. `Vendor Equipo`<br>4. `Tecnología`<br>5. `Banda Frecuencia`<br>6. `Propietario [Servicio]`<br>7. `Subtipo (EBC)`<br>8. `Ordenar por`<br>Al marcar una casilla, el input o selector correspondiente se acopla inmediatamente al panel de cabecera; al desmarcarla, se oculta y descarta el filtro. Su estado persiste durante la sesión activa. | ✅ [Dato Entregado y Confirmado por Funcional]. Idéntico al patrón de búsqueda avanzada de Códigos Únicos. |
| **Botón FILTRAR** | Botón de Acción Secundario (Azul) | No | Ejecuta la consulta contra la base de datos combinando los filtros fijos y los dinámicamente agregados, refrescando la grilla y actualizando el contador de registros coincidentes. | ✅ [Dato Entregado]. |
| **Botón LIMPIAR** | Botón Secundario (Outline blanco con borde azul) | No | Blanquea todos los campos de búsqueda (fijos y avanzados), desmarca las casillas añadidas y restablece la grilla al universo total nacional (`RN-SIT-091`). | ✅ [Dato Entregado]. |
| **Botón REPORTE DE CELDAS** | Botón de Acción Primario (Púrpura `#70147B`) | **Sí** | Inicia la generación en streaming y descarga del archivo CSV con los 41 campos técnicos de celdas (`RN-SIT-174`), delimitado por los filtros activos en pantalla o sobre el total nacional si no hay filtros (`RN-SIT-175`). | ✅ [Dato Entregado]. |
| **Botón REPORTE GEO** | Botón de Acción Primario (Fucsia/Magenta `#E024D9`) | **Sí** | Inicia la generación en streaming y descarga del archivo CSV con los 58 campos (celdas + variables geográficas y de torre) (`RN-SIT-174`), delimitado por los filtros activos en pantalla o sobre el total nacional si no hay filtros (`RN-SIT-175`). | ✅ [Dato Entregado]. |
| **Toast de Descarga** | Alerta Flotante (Toast informativo) | N/A | Muestra de forma inmediata el mensaje `"Se está descargando"` (`MSG-SIT-INF-014`) al presionar cualquiera de los dos botones de reporte, brindando feedback visual y previniendo clics redundantes. | ✅ [Dato Entregado]. Deshabilita temporalmente el botón durante 3 segundos. |
| **Contador de Registros** | Microtexto informativo | N/A | Informa la cantidad de registros evaluados (ej. `119879` total sin filtros, o `Total 12` tras filtrar). Ubicado en el pie/cabecera de grilla. | ✅ [Dato Entregado]. |
| **Grilla de Celdas** | Tabla interactiva paginada | N/A | Muestra las columnas operativas principales de celdas asociadas al sitio con scroll horizontal fluido y paginación en bloques de 20 registros (`RN-SIT-087`). | ✅ [Dato Entregado]. |

---

### 3.2 Especificación Técnica Común de los Archivos Planos CSV

| Parámetro Técnico | Especificación Oficial | Descripción / Regla de Arquitectura | Estado de Auditoría |
| :--- | :--- | :--- | :--- |
| **Formato de Archivo** | Archivo plano delimitado (`.csv`) | Estándar universal de texto plano compatible con Excel, scripts y motores GIS. | ✅ [Dato Entregado]. |
| **Codificación de Caracteres** | `UTF-8` (sin BOM) | Preserva caracteres en español (tildes, eñes, diéresis) sin corromper la cabecera. | ✅ [Dato Entregado]. |
| **Delimitador de Columnas** | Pleca vertical (`\|`) | Carácter unívoco de separación que previene colisiones con comas y puntos y comas presentes en direcciones o descripciones (`RN-SIT-174`). | ✅ [Dato Entregado]. |
| **Delimitador de Cadenas (Quoting)** | Comillas dobles (`"..."`) | Los campos de texto que contengan espacios en blanco o caracteres especiales se encapsulan entre comillas dobles. Las comillas internas se escapan duplicándolas (`""`). | ✅ [Dato Entregado]. |
| **Patrón de Nomenclatura** | `reporte-celdas-DD-MM-YYYY.csv`<br>`reporte-geo-DD-MM-YYYY.csv` | Nombre determinístico basado en la fecha del sistema (`DD-MM-YYYY`, ej: `reporte-celdas-12-10-2026.csv`) (`RN-SIT-177`). | ✅ [Dato Entregado]. |
| **Mecanismo de Transferencia** | Streaming HTTP (`Chunked Transfer Encoding`) | Envío progresivo de chunks sin carga en memoria RAM (`heap`) del servidor (`RN-SIT-176`). | ✅ [Dato Entregado]. |
| **Formato de Fechas Internas** | `DD/MM/YYYY` | Formato estándar peruano (`DD/MM/YYYY`, ej: `08/10/2026`) para todos los campos de fecha contenidos en los reportes, optimizado para consumo directo de usuarios (`RN-SIT-174`). | ✅ [Dato Entregado y Confirmado por Funcional]. |
| **Compresión de Entrega** | Sin compresión adicional (`identity`) | Entrega directa del archivo plano delimitado sin compresión gzip adicional, manteniendo paridad estricta con el sistema actual As-Is (`RN-SIT-174`). | ✅ [Dato Entregado y Confirmado por Funcional]. |

---

### 3.3 Matriz de Campos: Reporte de Celdas (41 Columnas)

El "Reporte de Celdas" exporta exactamente 41 columnas técnicas, de red y de equipamiento en el siguiente orden posicional estricto:

| # | Nombre de Columna en CSV | Tipo de Dato | Ejemplo de Valor | Descripción / Regla Técnica | ⚠️ Estado de Auditoría |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `Cód. Celda` | Alfanumérico | `C000193381` | Identificador único alfanumérico de la celda. | ✅ [Dato Entregado]. |
| 2 | `Propietario [servicio]` | Texto | `INTEGRATEL` / `TDP` | Titular del servicio móvil de telecomunicaciones. | ✅ [Dato Entregado]. |
| 3 | `Cód. Único` | Alfanumérico | `PI00399` | Código Único del sitio físico portante de la celda. | ✅ [Dato Entregado]. |
| 4 | `Nombre Estación` | Texto | `MISKIMAYO` | Nombre de la estación base de telecomunicaciones. | ✅ [Dato Entregado]. |
| 5 | `Lat.` | Decimal WGS84 | `-6.013761` | Coordenada geográfica de latitud del sitio. | ✅ [Dato Entregado]. |
| 6 | `Long.` | Decimal WGS84 | `-80.832769` | Coordenada geográfica de longitud del sitio. | ✅ [Dato Entregado]. |
| 7 | `Cód. Cruce` | Alfanumérico | `CRU-0912` / `""` | Código de cruce o correlación externa (máx. 31 car.). | ✅ [Dato Entregado]. |
| 8 | `Subtipo (EBC)` | Catálogo / Texto | `MICRO-CELDA` | Clasificación tipológica de estación base celular. | ✅ [Dato Entregado]. |
| 9 | `Nombre Nodo` | Texto | `PI00399_MISKIMAYO` | Nombre identificador técnico del nodo en la red. | ✅ [Dato Entregado]. |
| 10 | `S. F.` | Entero | `1` | Sector Físico de radiación de la celda. | ✅ [Dato Entregado]. |
| 11 | `S. L.` | Entero | `1` | Sector Lógico configurado en la unidad base. | ✅ [Dato Entregado]. |
| 12 | `N Port.` | Entero / Texto | `1` / `""` | Número de Portadora asignada a la celda. | ✅ [Dato Entregado]. |
| 13 | `Tecn.` | Catálogo / Texto | `LTE` / `GSM` / `UMTS` | Tecnología de acceso radio móvil. | ✅ [Dato Entregado]. |
| 14 | `B. F.` | Catálogo / Texto | `700` / `850` / `1900` | Banda de Frecuencia operativa (MHz). | ✅ [Dato Entregado]. |
| 15 | `Controlador` | Catálogo / Texto | `BSC01HTR` / `""` | Controlador de red asignado (RNC, BSC, etc.). | ✅ [Dato Entregado]. |
| 16 | `Lac Tac` | Entero | `7308` | Local Area Code / Tracking Area Code. | ✅ [Dato Entregado]. |
| 17 | `Enode B` | Entero | `736399` | Identificador de estación base eNodeB (LTE). | ✅ [Dato Entregado]. |
| 18 | `Eutran` | Entero / Bigint | `188518153` | Identificador E-UTRAN Cell Identifier. | ✅ [Dato Entregado]. |
| 19 | `Cell ID` | Entero | `14506` | Identificador numérico de la celda en la red. | ✅ [Dato Entregado]. |
| 20 | `Azimuth` | Entero / Decimal | `220` | Ángulo de orientación horizontal `[0 a 360]`. | ✅ [Dato Entregado]. |
| 21 | `Tilt M.` | Decimal | `0.00` | Inclinación mecánica del soporte de la antena. | ✅ [Dato Entregado]. |
| 22 | `Tilt E.` | Decimal | `6.70` | Inclinación eléctrica del haz de radiación. | ✅ [Dato Entregado]. |
| 23 | `A. Beam` | Decimal | `63.00` | Amplitud del haz horizontal (Beamwidth). | ✅ [Dato Entregado]. |
| 24 | `G. Ant.` | Decimal | `15.80` | Ganancia nominal de la antena en dBi. | ✅ [Dato Entregado]. |
| 25 | `Pire` | Decimal | `55.70` | Potencia Isótropa Radiada Equivalente calculada. | ✅ [Dato Entregado]. |
| 26 | `Potencia` | Decimal | `40.00` | Potencia de transmisión en Watts/dBm. | ✅ [Dato Entregado]. |
| 27 | `H. Ant.` | Decimal | `45.00` | Altura de la antena sobre el nivel del suelo (m). | ✅ [Dato Entregado]. |
| 28 | `ARFCN` | Alfanumérico | `9360` / `""` | Absolute Radio Frequency Channel Number. | ✅ [Dato Entregado]. |
| 29 | `Fecha Crea.` | Fecha (`DD/MM/YYYY`) | `08/10/2026` | Fecha de creación o puesta en servicio de la celda. Formateada estrictamente como `DD/MM/YYYY` para consumo directo de usuarios finales (`RN-SIT-174`). | ✅ [Dato Entregado y Confirmado por Funcional]. |
| 30 | `T. Con` | Catálogo / Texto | `Cable coaxial superflex 1/2" - 50 ohm` | Tipo y calibre del cable conector coaxial. | ✅ [Dato Entregado]. |
| 31 | `P. Con` | Decimal | `0.10` | Pérdida de inserción del conector en dB. | ✅ [Dato Entregado]. |
| 32 | `Modelo Jumper` | Catálogo / Texto | `FSJ4-50B` | Modelo técnico homologado del cable jumper. | ✅ [Dato Entregado]. |
| 33 | `L. J.` | Entero | `3` | Longitud física del jumper en metros. | ✅ [Dato Entregado]. |
| 34 | `Estado` | Catálogo / Texto | `En servicio` | Estado operativo de la celda en inventario. | ✅ [Dato Entregado]. |
| 35 | `Departamento` | Texto | `PIURA` | Departamento político donde se emplaza el sitio. | ✅ [Dato Entregado]. |
| 36 | `Provincia` | Texto | `SECHURA` | Provincia política donde se emplaza el sitio. | ✅ [Dato Entregado]. |
| 37 | `Distrito` | Texto | `SECHURA` | Distrito político donde se emplaza el sitio. | ✅ [Dato Entregado]. |
| 38 | `Modelo Antena` | Catálogo / Texto | `ESBANT2R4Y65M` | Modelo de antena homologada de transmisión. | ✅ [Dato Entregado]. |
| 39 | `V. Antena` | Texto | `ESB` | Vendor / Fabricante de la antena. | ✅ [Dato Entregado]. |
| 40 | `Modelo Equipo` | Catálogo / Texto | `BBU5900` | Modelo del equipo transmisor base (BBU/RRU). | ✅ [Dato Entregado]. |
| 41 | `V. Equipo` | Texto | `HUAWEI` | Vendor / Fabricante del equipo base. | ✅ [Dato Entregado]. |

---

### 3.4 Matriz de Campos: Reporte Geo (58 Columnas)

El "Reporte Geo" hereda los 41 campos del Reporte de Celdas y adiciona 17 campos de infraestructura física, emplazamiento y torre:
- **Campos 1 al 34:** Idénticos al Reporte de Celdas (`Cód. Celda` hasta `Estado`).
- **Campo 35:** `Ran sharing` (condición de compartición de infraestructura radio).
- **Campos 36 al 42:** Reposicionados: `Departamento`, `Provincia`, `Distrito`, `Modelo Antena`, `V. Antena`, `Modelo Equipo`, `V. Equipo`.
- **Campos 43 al 58:** 16 variables geográficas, de entorno territorial y de estructura soportante:

| # | Nombre de Columna en CSV | Tipo de Dato | Ejemplo de Valor | Descripción / Regla Técnica | ⚠️ Estado de Auditoría |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1..34 | *(Campos 1 al 34 del Reporte de Celdas)* | Mixto | *(Ver sección 3.3)* | Idénticos al Reporte de Celdas (`Cód. Celda` a `Estado`). | ✅ [Dato Entregado]. |
| 35 | `Ran sharing` | Catálogo / Texto | `NO` / `SI` | Indica si la celda opera bajo compartición de red radio. | ✅ [Dato Entregado]. |
| 36 | `Departamento` | Texto | `PIURA` | Departamento político del sitio. | ✅ [Dato Entregado]. |
| 37 | `Provincia` | Texto | `SECHURA` | Provincia política del sitio. | ✅ [Dato Entregado]. |
| 38 | `Distrito` | Texto | `SECHURA` | Distrito político del sitio. | ✅ [Dato Entregado]. |
| 39 | `Modelo Antena` | Catálogo / Texto | `ESBANT2R4Y65M` | Modelo de antena homologada. | ✅ [Dato Entregado]. |
| 40 | `V. Antena` | Texto | `ESB` | Fabricante de la antena. | ✅ [Dato Entregado]. |
| 41 | `Modelo Equipo` | Catálogo / Texto | `BBU5900` | Modelo de la unidad base. | ✅ [Dato Entregado]. |
| 42 | `V. Equipo` | Texto | `HUAWEI` | Fabricante de la unidad base. | ✅ [Dato Entregado]. |
| 43 | `M.S.N.M` | Numérico / Decimal | `32` | Metros sobre el nivel del mar del terreno del sitio. | ✅ [Dato Entregado]. |
| 44 | `Direccion` | Texto | `MINA MISKI MAYO` | Dirección física o referencia del predio. | ✅ [Dato Entregado]. |
| 45 | `Tipo de zona` | Catálogo / Texto | `RURAL` / `URBANA` | Clasificación territorial del emplazamiento. | ✅ [Dato Entregado]. |
| 46 | `Código Ubigeo` | Numérico / Texto | `2008010037` | Código INE/Ubigeo oficial de 10 dígitos. | ✅ [Dato Entregado]. |
| 47 | `Centro poblado` | Texto | `ILLESCAS` | Nombre del centro poblado asignado (`RN-SIT-044`). | ✅ [Dato Entregado]. |
| 48 | `Ubicación de torre` | Catálogo / Texto | `OUTDOOR` / `INDOOR` | Tipo de ambiente donde se ubica la estructura. | ✅ [Dato Entregado]. |
| 49 | `Clasificación de torre` | Catálogo / Texto | `GREENFIELD` / `ROOFTOP` | Terreno natural vs azotea/edificación. | ✅ [Dato Entregado]. |
| 50 | `Tipo de torre` | Catálogo / Texto | `Autosoportada` / `Ventada` / `Monopolo` | Tipología estructural de la torre. | ✅ [Dato Entregado]. |
| 51 | `Altura de torre (m)` | Numérico / Decimal | `72` | Altura física de la torre en metros. | ✅ [Dato Entregado]. |
| 52 | `Altura de edificio (m)` | Numérico / Decimal | `0` / `15` | Altura de la edificación soporte (Rooftop). | ✅ [Dato Entregado]. |
| 53 | `Tipo de Mimetizado` | Catálogo / Texto | `NO REQUIERE` / `Palmera` | Solución estética o mimetización ambiental. | ✅ [Dato Entregado]. |
| 54 | `Mimetizado` | Catálogo / Texto | `NO APLICA` / `SI` | Estado de aplicación de mimetización. | ✅ [Dato Entregado]. |
| 55 | `Propietario [infra]` | Texto | `Persona Juridica (MISKIMAYO)` | Titular de la torre o estructura portante. | ✅ [Dato Entregado]. |
| 56 | `Propietario [piso]` | Texto | `Persona Juridica (MISKIMAYO)` | Titular o arrendador del terreno/predio físico. | ✅ [Dato Entregado]. |
| 57 | `Medio Tx` | Catálogo / Texto | `FIBRA ÓPTICA` / `MICROONDAS` | Medio de transmisión de transporte de datos. | ✅ [Dato Entregado]. |
| 58 | `Tipo Estación` | Catálogo / Texto | `EBC` / `HBTS` | Tipo de estación de telecomunicaciones. | ✅ [Dato Entregado]. |

---

### 3.5 Fuera de Alcance para esta Historia

> 🚫 **Fuera de Alcance Funcional:**  
> 1. **Edición Individual o en Lote de Celdas:** Las modificaciones de parámetros de celdas no se ejecutan desde esta función; corresponden a `HU-SIT-033` (edición modal individual) y a las historias de carga masiva (`HU-SIT-014` a `HU-SIT-032`).  
> 2. **Consulta del Log de Auditoría:** La bitácora histórica de cambios por celda corresponde a `HU-SIT-034`.  
> 3. **Generación de Archivos en Excel (.xlsx) o Comprimidos (.zip):** Esta historia se acota estrictamente a archivos planos CSV delimitados por pleca mediante streaming continuo. La exportación Excel de sitios pertenece a `HU-SIT-012`.  
> 4. **Repositorio de Respaldos Mensuales Congelados:** El almacenamiento programado a fin de mes de copias maestras en almacenamiento cloud (S3) se gestiona de forma desacoplada en `HU-SIT-031B`.

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas formalmente en el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md`)*

| Código Oficial | Nombre de la Regla | Condición Funcional | Homologación Input | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El usuario debe contar con un rol habilitado con el permiso oficial `Visualizar celdas` (tales como `Consultor`, `Creador Celdas`, `Editor Celdas`, `Gestor Implementacion`, `Visualizador Celdas` o `Administrador`). Contratistas y torreras no poseen este permiso en la matriz oficial y por tanto no acceden a la vista ni descarga. | Regla macro RBAC | ✅ Validado. Rige por presencia del permiso/acceso en matriz RBAC oficial. |
| **`RN-SIT-086`** | **Dinamismo y Persistencia de Filtros Avanzados (⋮ MÁS)** | Controla el despliegue dinámico y la persistencia del panel de búsqueda multicriterio: 1. Por defecto, en la carga inicial solo se presentan visibles los filtros fijos: `Celda` y `Código Único` (este último con 'X' para borrado rápido). 2. Al presionar el botón `[⋮ MÁS]`, se despliega un popover con 8 casillas de verificación: `Nombre Estación`, `Nombre Nodo`, `Vendor Equipo`, `Tecnología`, `Banda Frecuencia`, `Propietario [Servicio]`, `Subtipo (EBC)` y `Ordenar por`. 3. Los controles activados se acoplan al panel de cabecera y conservan sus valores durante la sesión hasta desmarcar la casilla o presionar "LIMPIAR". | Regla base de UI/UX | ✅ Validado. Homologado según evidencia visual As-Is y comportamiento de Códigos Únicos. |
| **`RN-SIT-088`** | **Exportación Dual en Formato CSV (Reporte de Celdas y Reporte GEO)** | Dos botones de exportación masiva independientes. La extracción se delimita por los filtros activos en pantalla; si no hay filtros, descarga el universo total. Si no hay coincidencias emite `MSG-SIT-INF-009`. | Regla base de exportación | ✅ Validado. Comportamiento dual consolidado. |
| **`RN-SIT-174`** | **Delimitador, Codificación y Formato de Salida para Reportes CSV de Cell Inventory** | Salida estricta en archivo plano `.csv` codificado en UTF-8 sin BOM. Separador obligatorio por pleca vertical (`\|`). Prohibido comas o punto y coma. Textos con espacios van entre comillas dobles (`"..."`). Formato interno de campos tipo fecha obligatorio en `DD/MM/YYYY` para consumo de usuarios. Salida directa sin compresión gzip adicional (conforme a sistema As-Is). Encabezados exactos en fila 1. | `RN-CELL-001` | ✅ Validado. Estándar de formato homologado por funcional. |
| **`RN-SIT-175`** | **Sensibilidad a Filtros Dinámicos y Alcance de Datos Exportados** | Si existen filtros activos en la grilla tras presionar "FILTRAR", el reporte exporta exclusivamente las celdas coincidentes (ej: 12 filas). Si no hay filtros, exporta el inventario completo (>119,000 celdas). Si el resultado es vacío, no genera archivo y notifica con `MSG-SIT-INF-009`. | `RN-CELL-002` | ✅ Validado. Reactividad dinámica frente a grilla. |
| **`RN-SIT-176`** | **Generación y Descarga Continua en Streaming HTTP (Chunked Transfer)** | Requerimiento No Funcional: La transmisión se ejecuta mediante streaming continuo directo desde base de datos vía Chunked Transfer Encoding sin cargar todo el dataset en memoria RAM del servidor ni congelar el navegador. Si ocurre falla de streaming emite `MSG-SIT-ERR-122`. | `RN-CELL-003` | ✅ Validado. Requerimiento crítico de desempeño. |
| **`RN-SIT-177`** | **Segregación, Independencia y Nomenclatura Temporal de Reportes** | Cada botón genera su propio archivo de forma independiente sin bloquear la pantalla. Muestra Toast inmediato `MSG-SIT-INF-014` (*"Se está descargando"*). Nombres: `reporte-celdas-DD-MM-YYYY.csv` y `reporte-geo-DD-MM-YYYY.csv`. | `RN-CELL-004` | ✅ Validado. UX y nomenclatura determinística. |
| **`RN-SIT-178`** | **Control de Acceso y Autorización RBAC para Descarga de Reportes Celulares** | Requiere que el usuario posea en su token JWT un rol o perfil que contenga el permiso/acceso específico `Visualizar celdas` según la matriz oficial de perfiles y permisos RBAC (`permisos_perfiles.md`). Si un usuario carece del permiso, se deniega la descarga con `HTTP 403 Forbidden` y mensaje `MSG-SIT-ERR-123`. | `RN-CELL-005` | ✅ Validado. Control de acceso granular RBAC. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mapeados formalmente en `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes Informativos y Notificaciones Toast:**
  - `MSG-SIT-INF-014` *(Homologa `MSG-INF-001`)*: *"Se está descargando"*  
    *(✅ Toast informativo inmediato y no intrusivo desplegado al hacer clic en REPORTE DE CELDAS o REPORTE GEO - `RN-SIT-177`).*
  - `MSG-SIT-INF-009`: *"No se encontraron celdas que coincidan con los criterios de búsqueda seleccionados."*  
    *(✅ Desplegado cuando se presiona un botón de descarga pero los filtros aplicados arrojan cero resultados coincidentes - `RN-SIT-175`).*
  - `MSG-SIT-INF-010`: *"Se ha iniciado la generación del reporte de celdas en formato CSV. La descarga comenzará en breve."*  
    *(✅ Notificación alternativa/detallada para canales de soporte o logs de frontend).*
  - `MSG-SIT-INF-011`: *"Se ha iniciado la generación del reporte geográfico en formato CSV. La descarga comenzará en breve."*  
    *(✅ Notificación alternativa/detallada para canales de soporte o logs de frontend).*

- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-122` *(Homologa `MSG-ERR-001`)*: *"No fue posible generar el archivo por streaming. Intente nuevamente en unos minutos."*  
    *(✅ Alerta de error desplegada si la conexión HTTP de streaming se interrumpe prematuramente o la base de datos aborta la consulta - `RN-SIT-176`).*
  - `MSG-SIT-ERR-123`: *"No cuenta con los permisos necesarios para descargar los reportes de Cell Inventory."*  
    *(✅ Denegación de acceso cuando un usuario sin el permiso asignado intenta accionar el botón o invocar el endpoint - `RN-SIT-178`).*

- **Puntos de Auditoría Homologados por el Analista Funcional:**
  - ✅ **Formato de Fechas Internas:** Siempre en formato estándar peruano `DD/MM/YYYY` (ej: `08/10/2026`), ya que son reportes consumibles directamente por usuarios finales y analistas de gestión.
  - ✅ **Compresión de Entrega:** Por el momento tal como está en el sistema actual As-Is, entregando el archivo plano `.csv` directo por streaming HTTP sin compresión gzip adicional.
  - ✅ **Timeout de Streaming:** Punto de API Gateway descartado por el analista funcional.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Botones de Exportación Masiva en Cabecera de Cell Inventory
* **Archivo local:** [`assets/vista_listado_celdas_botones_descarga_reportes.png`](assets/vista_listado_celdas_botones_descarga_reportes.png)  
  *(Ubicación de referencia As-Is: Cabecera superior de la grilla de celdas en el sistema legacy).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla principal de Cell Inventory con la grilla de celdas y los dos botones primarios de descarga ubicados en el extremo derecho de la barra de acciones:
  - Botón `"REPORTE DE CELDAS"`: Descarga técnica de 41 campos.
  - Botón `"REPORTE GEO"`: Descarga geográfica de 58 campos.
  - Contador general inferior indicando el universo de celdas evaluadas (más de 119,000 celdas).
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la disposición de botones de acción en la barra de herramientas superior, con feedback visual reactivo (Toast `"Se está descargando"`) y sin bloquear la navegación del usuario durante la descarga en streaming.

---

### Referencia Visual 02: Búsqueda y Filtrado Dinámico previo a Exportación
* **Archivo local:** [`assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png`](assets/vista_listado_celdas_filtro_ejemplo_codigo_unico.png)  
  *(Ubicación de referencia As-Is: Vista acotada por búsqueda de Código Único).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el comportamiento de la grilla al aplicar un filtro específico (ej: Código Único `PI00399` o `LI07185`) y pulsar el botón `"FILTRAR"`:
  - La grilla acota las celdas visibles a las pertenecientes a ese nodo.
  - El contador de registros se actualiza dinámicamente (ej: *"Total 12"*).
  - Al pulsar cualquiera de los botones de reporte en este estado, el sistema genera el CSV con exactamente el subconjunto de celdas filtradas (`RN-SIT-175`).
* **Comportamiento esperado en el nuevo sistema:**  
  Consistencia de filtrado 1 a 1: la misma query y predicados que renderizan la tabla son transmitidos como parámetros de consulta al endpoint de streaming.

---

### Referencia Visual 03: Menú Popover de Filtros Avanzados (Botón ⋮ MÁS)
* **Archivo local:** [`assets/vista_listado_celdas_boton_mas_filtros_avanzados.png`](assets/vista_listado_celdas_boton_mas_filtros_avanzados.png)  
  *(Ubicación de referencia As-Is: Menú emergente desplegado desde el botón "⋮ MÁS" en la cabecera de Cell Inventory).*
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la barra superior de búsqueda de Cell Inventory con el menú flotante popover desplegado al hacer clic sobre el botón `[⋮ MÁS]`:
  - Controles fijos visibles en cabecera: Input `Celda` e Input `Código Único`.
  - Popover vertical con las 8 opciones de filtro configurables mediante casillas de verificación (checkboxes):
    1. `Nombre Estación`
    2. `Nombre Nodo`
    3. `Vendor Equipo`
    4. `Tecnología`
    5. `Banda Frecuencia`
    6. `Propietario [Servicio]`
    7. `Subtipo (EBC)`
    8. `Ordenar por`
  - Botones contiguos en la barra: `"FILTRAR"`, `"LIMPIAR"`, `"REPORTE DE CELDAS"` y `"REPORTE GEO"`.
* **Comportamiento esperado en el nuevo sistema:**  
  Implementar el componente reactivo popover para permitir la adición y remoción dinámica de filtros en cabecera sin recarga de pantalla (`RN-SIT-086`), propagando transparentemente los parámetros activos tanto a la grilla como a la petición de streaming de reportes (`RN-SIT-175`).

---

### Referencia Visual 04: Mockup To-Be Propuesto
* ⚠️ **[FALTA AGREGAR POR EL FUNCIONAL]:** Adjuntar mockups To-Be de Figma cuando se consolide la librería de componentes del Design System corporativo.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/cell-inventory/`
- **Jira / Ticket Origen:** *(⚠️ Pendiente de homologación formal en Jira).*
- **Figma / UX:** *(⚠️ Pendiente de vinculación por el equipo de Producto / UX).*
- **Historias Relacionadas y Dependencias:**
  - `HU-SIT-013`: Módulo y Grilla General de Cell Inventory (prerrequisito funcional de visualización).
  - `HU-SIT-036`: Repositorio Cloud de Respaldos Mensuales Congelados (funcionalidad complementaria).
  - `HU-SIT-033`: Edición Individual de Parámetros de Celda.
  - `HU-SIT-034`: Consulta y Visualización del Log de Auditoría e Historial de Cambios de Celda.
- **Catálogo Oficial de Campos y Valores:** [`02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md`](../../02_contexto/sites_inventory/cell_inventory/catalogo_campos_cell_inventory.md)
- **Glosario de Términos del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md)
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md)
