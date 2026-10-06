---
id: HU-SIT-012
title: Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
applicable_business_rules:
  - RN-GLO-002
  - RN-REP-003
  - RN-REP-004
  - RN-SIT-005
  - RN-SIT-078
  - RN-SIT-079
  - RN-SIT-080
  - RN-SIT-081
  - RN-SIT-082
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-25  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información confirmada y validada en las especificaciones funcionales y operativas consolidadas.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o puntos que el analista funcional de negocio debe precisar con los usuarios finales.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-012`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras las historias `HU-SIT-001` a `HU-SIT-011`).*
- **Título de la Historia:** Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)  
  *(✅ Título formal alineado con la especificación de negocio y las capacidades de extracción masiva del inventario).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (GESOSIS / HubLean — `siteinventory.plandeobras.com`).  
  *(✅ Identificado en el ecosistema operativo de inventario y gestión de sitios).*
- **Épica:** Gestión y Consulta Individual de Códigos Únicos  
  *(✅ Épica madre oficial del bounded context `gestion_codigos_unicos`).*
- **Dominio:** `sites_inventory`  
  *(✅ Bounded Context delimitado a inventario físico, estructural y contractual).*
- **Bounded Context:** `gestion_codigos_unicos`  
  *(✅ Subdominio rector del catálogo maestro de sitios).*
- **Módulo Funcional:** Códigos Únicos — Exportación y Reportes de Inventario (`/uniquecodes/`).  
  *(✅ Módulo y ruta web identificados en la grilla principal).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Visualizador Repositorio Reportes CU`, `Operaciones`, `Planning`, `Administrador` o `Contratista (EECC)` que cuente con la capacidad oficial `Visualizar Codigo Unico` o `Visualizar Repositorio Reportes` (`RN-SIT-078`, con segregación de alcance según `RN-SIT-005`).  
  *(✅ Roles y capacidades oficiales catalogados en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md)).*
- **Acción / Necesidad (Quiero):** Poder descargar en un solo clic el inventario completo o filtrado de códigos únicos en formato libro Excel (`.xlsx`) estructurado en dos hojas relacionales ("Resumen" y "Propietarios"), o en formato plano CSV liviano empaquetado en un archivo comprimido (`.zip`) con dos archivos homólogos.  
  *(✅ Enunciado de usuario y necesidad operativa consolidada).*
- **Valor / Beneficio (Para):** Realizar análisis posterior offline, conciliar inventario físico y contractual, elaborar reportes ejecutivos o regulatorios, y compartir información masiva sin saturar la red ni experimentar caídas de memoria o congelamiento en el navegador.  
  *(✅ Beneficio de negocio, alta disponibilidad y resiliencia operativa ante grandes volúmenes de datos).*

---

## 2. Contexto Operativo y Flujo del Proceso

### 2.1 Contexto Actual de Negocio
Los usuarios de operaciones, despliegue, legal, finanzas y control de gestión requieren extraer de manera recurrente la "foto" técnica y legal de los sitios de telecomunicaciones registrados en el inventario maestro. Dado que el catálogo supera los 17,900 registros con cerca de 90 atributos distribuidos entre datos técnicos de estación/torre y datos contractuales de arrendamiento inmobiliario y suministros, el sistema debe proveer dos modalidades diferenciadas de descarga:
1. **Modalidad Libro Excel (.xlsx):** Orientada a usuarios analistas y coordinadores que precisan navegación rápida en hojas tabulares, filtros nativos de hoja de cálculo y formato amigable para toma de decisiones ejecutivas.
2. **Modalidad CSV Comprimido en ZIP (.zip):** Orientada a descargas rápidas, interoperabilidad con motores de base de datos o herramientas ETL externas, y optimización de ancho de banda ante redes corporativas restringidas.

### 2.2 Flujo Paso a Paso en el Sistema Legacy (As-Is)
1. **Acceso al Módulo:** El usuario autenticado inicia sesión y se dirige al menú lateral principal, seleccionando **CÓDIGO UNICOS** (ruta `/uniquecodes/`).
2. **Visualización Inicial de la Grilla:** La vista carga la grilla general con la totalidad de registros existentes (aproximadamente 17,920 sitios registrados). En la cabecera superior se ubican la barra de búsqueda rápida (por Código Único y Nombre de Estación), los botones de acción (`FILTRAR`, `NUEVO`, `EXCEL`) y el botón de opciones adicionales (`•••`).
3. **Aplicación Opcional de Filtros Dinámicos:**
   - El usuario puede consultar de forma directa o desplegar filtros dinámicos avanzados ubicados en la cabecera superior mediante el botón `⋮ MÁS` (Tipo de estación, Estado Global, Operatividad Global, Flag Renta, Rango de fechas de tráfico, etc.).
   - Al pulsar el botón azul **FILTRAR**, la grilla recalcula los resultados reduciendo el universo a los registros que coinciden con los criterios (por ejemplo, delimitando de 17,920 a 3,492 registros).
4. **Opción A — Descarga en Formato Excel (.xlsx):**
   - El usuario hace clic directo en el botón primario **EXCEL** ubicado en la cabecera de la grilla.
   - El sistema valida permisos (`RN-SIT-078`) y procesa la descarga inmediata de un archivo `.xlsx`.
   - El archivo Excel descargado se compone de dos hojas relacionales perfectamente sincronizadas:
     - **Hoja 1 ("Resumen"):** Contiene 45 atributos técnicos, estructurales, geográficos y de estado del sitio.
     - **Hoja 2 ("Propietarios"):** Contiene 48 atributos con el desglose exhaustivo de arrendamientos, tipos de adquisición, contratos y suministros eléctricos.
     - Ambas hojas mantienen una relación biunívoca uno a uno (1:1) fila por fila, vinculadas a través de la columna clave `Codigo Unico` (`RN-SIT-079`).
   - **Regla de Filtrado:** Si el usuario aplicó filtros previamente, el Excel contiene únicamente los sitios filtrados; si no se estableció ningún filtro, exporta la totalidad de sitios del inventario autorizados (`RN-SIT-080`).
5. **Opción B — Descarga en Formato CSV Ligero (.zip):**
   - Para descargas masivas de alta velocidad o procesamiento automatizado, el usuario hace clic en el botón de opciones adicionales (`•••`) situado junto al botón Excel.
   - Se despliega un menú contextual con la opción **Descargar CSV**. Al situar el cursor (hover), se activa el tooltip oficial: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (`MSG-SIT-INF-008`).
   - Al pulsar la opción, el sistema genera y descarga un archivo comprimido `.zip` que contiene exactamente dos archivos CSV descomprimibles (`RN-SIT-081`):
     - `reporte-codigos-unicos-resumen.csv` (45 columnas homólogas a la Hoja 1).
     - `reporte-codigos-unicos-propietarios.csv` (48 columnas homólogas a la Hoja 2).
   - Los campos y registros de estos archivos CSV corresponden exactamente a las dos hojas del reporte Excel, respetando de igual forma los filtros activos en pantalla.

### 2.3 Post-condiciones y Comportamiento del Sistema (To-Be)
- **Generación en Streaming:** Ante la volumetría (>17,000 filas y 93 columnas en total), el backend implementa generación optimizada por streaming asíncrono (`RN-SIT-082`), evitando sobrecargar la memoria RAM del servidor y eliminando caídas en el navegador.
- **Feedback Inmediato:** El frontend emite una notificación Toast informativa `MSG-SIT-INF-002` (*"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*) al momento del clic, manteniendo la interactividad de la grilla.
- **Trazabilidad y Auditoría:** Se genera un registro inmutable en los logs de auditoría capturando ID de usuario, timestamp, filtros aplicados, formato seleccionado y total de registros emitidos.
- **Segregación Institucional:** Si el usuario pertenece a una Empresa Colaboradora (EECC / Contratista), el reporte se filtra automáticamente por su empresa (`RN-SIT-005` / `RN-REP-003`).

---

## 3. Comportamiento de Pantalla y Matriz de Controles

### 3.1 Controles de la Interfaz de Usuario en Grilla Principal

| Elemento / Control | Tipo de Control | Ubicación | Comportamiento / Acción | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- | :--- |
| **Buscador Rápido** | Input text con debounce | Cabecera superior izquierda | Permite filtrar por Código Único o Nombre de Estación en tiempo real. | ✅ [Dato Entregado]. |
| **Barra de Filtros y Botón `⋮ MÁS`** | Selectores dinámicos y acordeón | Cabecera superior | Despliega criterios adicionales (Tipo estación, Estado Global, Operatividad, Flag Renta, Rango fechas de tráfico). | ✅ [Dato Entregado]. |
| **Botón FILTRAR** | Botón de Acción (Azul) | Cabecera superior | Aplica los filtros a la grilla y delimita el set de datos de las exportaciones posteriores. | ✅ [Dato Entregado]. |
| **Botón EXCEL** | Botón Primario de Exportación | Cabecera superior, a la derecha de NUEVO | Dispara la generación y descarga directa del archivo `.xlsx` con dos hojas ("Resumen" y "Propietarios"). Respeta filtros activos (`RN-SIT-080`). | ✅ [Dato Entregado]. |
| **Botón de Opciones Adicionales (`•••`)** | Botón Menú Desplegable (Icono 3 puntos horizontales) | Cabecera superior, junto al botón Excel | Abre el menú emergente de opciones avanzadas de descarga. | ✅ [Dato Entregado]. |
| **Opción "Descargar CSV"** | Item de Menú Contextual con Tooltip | Desplegable del botón `•••` | Despliega tooltip oficial `MSG-SIT-INF-008` al hover. Al hacer clic, genera y descarga el archivo `.zip` con los 2 CSVs homólogos (`RN-SIT-081`). | ✅ [Dato Entregado]. |
| **Notificación Toast** | Componente flotante de feedback | Margen superior derecho | Muestra `MSG-SIT-INF-002` indicando que el archivo se está generando sin bloquear la UI. | ✅ [Dato Entregado]. |

---

### 3.2 Matriz de Datos del Reporte (Data Contract)

El reporte contiene dos bloques de información perfectamente relacionados mediante el campo común `Codigo Unico` (`RN-SIT-079`), totalizando 93 atributos.

#### 3.2.1 Bloque 1 — Hoja 1 Excel / Archivo 1 CSV: "Resumen" (45 Columnas)
Contiene la identificación del sitio, ubicación geográfica, características estructurales de torre y datos operacionales:

| N° | Nombre de Columna Oficial | Tipo de Dato | Descripción Funcional | Ejemplo de Valor |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `Codigo Unico` | Alfanumérico (Clave) | Identificador unívoco oficial del sitio en el inventario. Clave de unión relacional. | `LI00012` |
| 2 | `Codigos Unicos Similares` | Texto | Lista separada por comas de códigos homónimos o similares vinculados. | `LI00013, LI00014` |
| 3 | `Codigo Unico Principal` | Alfanumérico | Código rector que concentra el estado activo del grupo de similares. | `LI00012` |
| 4 | `Codigo Unico Anterior` | Alfanumérico | Código del sitio físico original sustituido por reubicación. | `UC00253` |
| 5 | `Codigo Unico Reubicado` | Alfanumérico | Código del nuevo sitio receptor donde fue trasladada la infraestructura. | `UC00254` |
| 6 | `Tipo estacion` | Catálogo | Tipología técnica de la estación. | `EBC`, `HBTS`, `CATV` |
| 7 | `Nombre Estacion` | Texto | Denominación toponímica y corporativa oficial de la estación. | `SAN_ISIDRO_CENTRO` |
| 8 | `Estado de Requerimiento de Alta (Estacion Movil)` | Catálogo | Estado de avance en el flujo de implementación móvil. | `Finalizado Implementación`, `Por asignar` |
| 9 | `Estado Global Sitio` | Catálogo | Condición administrativa del emplazamiento. | `Activo`, `Inactivo` |
| 10 | `Operatividad Global Sitio` | Catálogo | Disponibilidad técnica del servicio de telecomunicaciones. | `Operativo`, `Inoperativo` |
| 11 | `Direccion` | Texto | Ubicación predial, calle, número o referencia catastral del sitio. | `AV. JAVIER PRADO ESTE 4200` |
| 12 | `Latitud` | Numérico Decimal | Coordenada geográfica WGS84 con signo negativo y punto decimal. | `-12.087452` |
| 13 | `Longitud` | Numérico Decimal | Coordenada geográfica WGS84 con signo negativo y punto decimal. | `-77.012548` |
| 14 | `Departamento` | Catálogo | División política regional (25 departamentos del Perú). | `LIMA` |
| 15 | `Provincia` | Catálogo | Provincia correspondiente al departamento seleccionado. | `LIMA` |
| 16 | `Distrito` | Catálogo | Distrito municipal oficial de ubicación. | `SAN BORJA` |
| 17 | `Centro Poblado` | Catálogo | Asentamiento humano o centro poblado del UBIGEO. | `SAN BORJA` |
| 18 | `Codigo Ubigeo` | Numérico (10 dígitos)| Identificador estándar territorial según cartografía oficial. | `1501300001` |
| 19 | `Tipo de zona` | Catálogo | Clasificación urbana o rural derivada del UBIGEO. | `URBANA`, `RURAL` |
| 20 | `M.S.N.M` | Numérico Entero | Metros sobre el nivel del mar calculados o relevados. | `145` |
| 21 | `Ubicacion de torre` | Catálogo | Entorno físico de instalación de la estructura soportante. | `OUTDOOR`, `INDOOR` |
| 22 | `Clasificacion de torre` | Catálogo | Naturaleza del soporte físico estructural. | `GREENFIELD`, `ROOFTOP`, `MOVIL` |
| 23 | `Tipo de torre` | Catálogo | Tipología constructiva de la torre o mástil. | `Autosoportada`, `Poste`, `Mástil` |
| 24 | `Altura de torre (m)` | Numérico Decimal | Altura en metros de la estructura metálica. | `30.00` |
| 25 | `Altura de edificio (m)` | Numérico Decimal | Altura en metros de la edificación soporte (para Rooftop). | `15.50` |
| 26 | `Tipo de Mimetizado` | Catálogo | Categoría de integración visual ambiental exigida. | `2 A 5 METROS`, `NO REQUIERE` |
| 27 | `Mimetizado` | Catálogo | Detalle de la solución de mimetización aplicada. | `Radomo`, `NO APLICA` |
| 28 | `Indicativo Trafico` | Booleano / Flag | Indicador de si el sitio registra tráfico de telecomunicaciones. | `SI`, `NO` |
| 29 | `Ultima Fecha de Tráfico registrado` | Fecha (`DD/MM/YYYY`) | Marca temporal de la última sesión de tráfico detectada. | `15/09/2026` |
| 30 | `Primera Fecha Puesta en Servicio` | Fecha (`DD/MM/YYYY`) | Fecha hito oficial P.E.S. de encendido del sitio. | `12/03/2021` |
| 31 | `Fecha de Baja de Site (Global)` | Fecha (`DD/MM/YYYY`) | Fecha en que el sitio fue desactivado formalmente. | `null`, `20/01/2025` |
| 32 | `Fecha Trunco` | Fecha (`DD/MM/YYYY`) | Fecha en que el proyecto de sitio fue truncado o cancelado. | `null` |
| 33 | `Ran sharing` | Catálogo | Indicador de coubicación de red de acceso radio. | `SI`, `NO`, `ENTEL` |
| 34 | `Propietario Resumen` | Texto | Resumen consolidado de titularidad estructural y predial. | `Infra: Propio \| Piso: Tercero` |
| 35 | `Propietario [infra]` | Catálogo | Razón social del titular de la torre o estructura metálica. | `TELEFONICA DEL PERU S.A.A.` |
| 36 | `Propietario [piso]` | Catálogo | Razón social o titular del terreno o azotea arrendada. | `INMOBILIARIA DEL SUR S.A.C.` |
| 37 | `Flag renta` | Catálogo | Indicador de obligatoriedad de pago de arrendamiento. | `Con renta`, `Sin renta` |
| 38 | `Propietario [Servicio]` | Catálogo | Operador responsable de la prestación de servicio. | `TDP`, `INTEGRATEL` |
| 39 | `Subtipo (EBC)` | Catálogo | Subcategoría técnica de Estación Base Celular. | `BTS MACRO`, `SMALL CELL` |
| 40 | `Medio Tx` | Catálogo | Medio de transmisión de transporte de datos. | `FIBRA ÓPTICA`, `MICROONDAS` |
| 41 | `Vendor Equipo` | Catálogo | Fabricante de los equipos de telecomunicaciones. | `HUAWEI`, `NOKIA`, `ERICSSON` |
| 42 | `Tipo Gerencia` | Catálogo | Gerencia operativa responsable del mantenimiento del sitio. | `GERENCIA OPERACIONES LIMA` |
| 43 | `Redirec. Trafico` | Booleano / Flag | Indicador de desvío temporal de tráfico hacia sitio adyacente. | `NO` |
| 44 | `Codigo MTC` | Alfanumérico | Código de registro de estación ante el Ministerio de Transportes. | `MTC-LIM-0894` |
| 45 | `Alrededor de Penitenciario?` | Booleano / Flag | Indicador regulatorio si el sitio se ubica en radio de penal. | `NO`, `SI` |

---

#### 3.2.2 Bloque 2 — Hoja 2 Excel / Archivo 2 CSV: "Propietarios" (48 Columnas)
Detalla el régimen legal, contractual, montos de arrendamiento, plazos de vigencia y suministros eléctricos asociados:

| N° | Nombre de Columna Oficial | Tipo de Dato | Descripción Funcional | Ejemplo de Valor |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `Codigo Unico` | Alfanumérico (Clave) | Identificador clave de vinculación relacional con Hoja Resumen. | `LI00012` |
| 2 | `Indicativo Renta [infra]` | Catálogo | Define si la infraestructura de torre genera pago de canon. | `Con renta`, `Sin renta` |
| 3 | `Tipo de Adquisicion [infra]` | Catálogo | Modalidad de posesión de la infraestructura. | `Propio`, `Tercero`, `Coubicado` |
| 4 | `Propietario [infra]` | Catálogo | Nombre de la entidad titular de la torre. | `ATP TOWERS`, `TDP` |
| 5 | `Tipo plazo [infra]` | Catálogo | Régimen de renovación de contrato de infraestructura. | `Forzoso`, `Voluntario`, `Indefinido` |
| 6 | `Plazo Contrato [infra]` | Numérico Entero | Duración pactada en meses del contrato de torre. | `60` |
| 7 | `Tipo Moneda [infra]` | Catálogo | Moneda contractual del canon de infraestructura. | `USD`, `PEN` |
| 8 | `Monto [infra]` | Numérico Decimal | Canon periódico acordado para la torre. | `1200.00` |
| 9 | `Fecha inicio [infra]` | Fecha (`DD/MM/YYYY`) | Fecha de inicio de vigencia contractual de infraestructura. | `01/01/2022` |
| 10 | `Fecha fin [infra]` | Fecha (`DD/MM/YYYY`) | Fecha de término o vencimiento del contrato de torre. | `31/12/2026` |
| 11 | `Limite dias [infra]` | Numérico Entero | Días de anticipación para notificación de no renovación. | `90` |
| 12 | `Tipo instalacion` | Catálogo | Entorno y modalidad técnica de montaje. | `Piso Natural`, `Losa Edificio` |
| 13 | `Indicativo Renta [piso]` | Catálogo | Define si el predio o terreno genera pago de canon de renta. | `Con renta`, `Sin renta` |
| 14 | `Tipo de Adquisicion [piso]` | Catálogo | Régimen de tenencia predial del suelo o azotea. | `Arrendamiento`, `Comodato` |
| 15 | `Propietario [piso]` | Catálogo | Titular o propietario registral del terreno. | `JUAN PEREZ SANDOVAL` |
| 16 | `Tipo plazo [piso]` | Catálogo | Condición de prórroga del contrato de predio. | `Forzoso`, `Renovación Automática` |
| 17 | `Plazo Contrato [piso]` | Numérico Entero | Plazo total del contrato de piso expresado en meses. | `120` |
| 18 | `Tipo Moneda [piso]` | Catálogo | Divisa pactada para el canon de arrendamiento del suelo. | `USD`, `PEN` |
| 19 | `Monto [piso]` | Numérico Decimal | Monto de la merced conductiva mensual del predio. | `850.00` |
| 20 | `Fecha inicio [piso]` | Fecha (`DD/MM/YYYY`) | Inicio formal del período de arrendamiento de piso. | `15/06/2020` |
| 21 | `Fecha fin [piso]` | Fecha (`DD/MM/YYYY`) | Término del contrato de arrendamiento predial. | `14/06/2030` |
| 22 | `Limite dias [piso]` | Numérico Entero | Plazo límite contractual en días para preavisos. | `60` |
| 23 | `Indicativo Renta [S.A-piso]` | Catálogo | Indicador de subarrendamiento sobre el piso. | `Sin renta`, `Con renta` |
| 24 | `Tipo de Adquisicion [S.A-piso]` | Catálogo | Modalidad jurídica de subarrendamiento de suelo. | `Tercero`, `No Aplica` |
| 25 | `Propietario [S.A-piso]` | Catálogo | Razón social del subarrendador si aplica. | `NO APLICA` |
| 26 | `Tipo plazo [S.A-piso]` | Catálogo | Régimen de vigencia del subarriendo. | `No Aplica`, `Forzoso` |
| 27 | `Plazo Contrato [S.A-piso]` | Numérico Entero | Meses de duración del subarriendo. | `0` |
| 28 | `Tipo Moneda [S.A-piso]` | Catálogo | Moneda del subarriendo. | `PEN` |
| 29 | `Monto [S.A-piso]` | Numérico Decimal | Monto pactado por subarriendo. | `0.00` |
| 30 | `Fecha inicio [S.A-piso]` | Fecha (`DD/MM/YYYY`) | Fecha de inicio del subarriendo. | `null` |
| 31 | `Fecha fin [S.A-piso]` | Fecha (`DD/MM/YYYY`) | Fecha de término del subarriendo. | `null` |
| 32 | `Limite dias [S.A-piso]` | Numérico Entero | Días de notificación de subarrendamiento. | `0` |
| 33 | `Tipo de Adquisicion [Serv.Paso]` | Catálogo | Modalidad legal de acceso al predio (Servidumbre). | `Constituida`, `Directa`, `No Requiere` |
| 34 | `Propietario [Serv.Paso]` | Catálogo | Titular del predio sirviente de la servidumbre. | `COMUNIDAD CAMPESINA HUARAL` |
| 35 | `Tipo de Adquisicion [Sum.Elec]` | Catálogo | Tipo de acometida eléctrica para la estación. | `Directo Concesionaria`, `Compartido` |
| 36 | `Propietario [Sum.Elec]` | Catálogo | Titular del contrato de suministro eléctrico. | `TELEFONICA DEL PERU S.A.A.` |
| 37 | `Empresa [Sum.Elec]` | Catálogo | Empresa distribuidora de energía eléctrica. | `ENEL DISTRIBUCION`, `LUZ DEL SUR` |
| 38 | `Tarifa [Sum.Elec]` | Catálogo | Opción tarifaria contratada con la distribuidora. | `BT5B`, `MT2` |
| 39 | `N° de Suministro [Sum.Elec]` | Alfanumérico | Código de cliente o número de medidor eléctrico. | `2048591` |
| 40 | `Tarifa [Sum.Elec]` (2) | Catálogo | Segunda clasificación tarifaria histórica legacy. | `BT5B` |
| 41 | `Local S.E. [Sum.Elec]` | Texto | Identificador de subestación eléctrica de distribución. | `SE-0491` |
| 42 | `Potencia Contratada [Sum.Elec]` | Numérico Decimal | Potencia eléctrica autorizada en kW. | `15.00` |
| 43 | `Indicativo Renta [E.A.]` | Catálogo | Indicativo de renta para espacio adicional. | `Sin renta`, `Con renta` |
| 44 | `Tipo Moneda [E.A.]` | Catálogo | Moneda pactada para canon de espacio adicional. | `USD` |
| 45 | `Monto [E.A.]` | Numérico Decimal | Canon mensual de espacio adicional. | `250.00` |
| 46 | `Fecha Inicio Contrato [E.A.]` | Fecha (`DD/MM/YYYY`) | Inicio contractual de espacio adicional. | `01/06/2021` |
| 47 | `Fecha Fin Contrato [E.A.]` | Fecha (`DD/MM/YYYY`) | Vencimiento de espacio adicional. | `31/05/2026` |
| 48 | `Tipo Plazo [E.A.]` | Catálogo | Tipo de plazo para el contrato de espacio adicional. | `Forzoso` |

---

### 3.3 Fuera de Alcance para esta Historia de Usuario (Límites Funcionales)

> 🚫 **Fuera de Alcance para esta HU:**
> 1. Modificación, edición o guardado de atributos técnicos o contractuales desde el archivo exportado (la exportación es estrictamente de solo lectura; la edición se gobierna en `HU-SIT-004`).
> 2. Procesamiento de importación masiva de modificaciones hacia el sistema (cubierto por el motor de importación masiva en `HU-SIT-005` a `HU-SIT-009`).
> 3. Creación o registro de nuevos códigos únicos (cubierto en `HU-SIT-003`).
> 4. Generación de fichas técnicas individuales en PDF para el MTC (cubierto en el módulo de Cell Inventory / Fichas Técnicas MTC).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Reglas catalogadas en `01_glosario/reglas_negocio/sites_inventory.md` y `globales.md`)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo** | Toda invocación al servicio de exportación exige token JWT válido y rol con permisos en Sites Inventory. | ✅ [Dato Entregado]. |
| **`RN-REP-003`** | **Seguridad y Restricción de Visibilidad por Perfil** | Contratistas y empresas externas solo pueden exportar sitios vinculados a su asignación o propiedad. | ✅ [Dato Entregado]. |
| **`RN-REP-004`** | **Optimización de Consultas Analíticas (Read-Models)** | La extracción masiva debe consumir modelos de lectura o vistas materializadas optimizadas, prohibiendo queries con bloqueos a tablas transaccionales. | ✅ [Dato Entregado]. |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación por Empresa** | El inventario visible y exportable está segregado por la empresa del usuario autenticado. | ✅ [Dato Entregado]. |
| **`RN-SIT-078`** | **Permisos de Acceso y Autorización para Exportación de Códigos Únicos** | Requiere el permiso específico `Visualizar Codigo Unico` o `Exportar Codigo Unico`. Si el usuario no cuenta con el permiso, los botones de exportación no se renderizan o rechazan la petición con HTTP 403 (`MSG-SIT-ERR-009`). | ✅ [Dato Entregado]. |
| **`RN-SIT-079`** | **Consistencia e Integridad Relacional 1 a 1 entre Resumen y Propietarios** | Cada fila en "Resumen" debe tener su correspondencia exacta fila por fila en "Propietarios" con el mismo `Codigo Unico`, manteniendo ordenación determinística idéntica en ambos bloques. | ✅ [Dato Entregado]. |
| **`RN-SIT-080`** | **Respeto Estricto de Criterios y Filtros Dinámicos en la Exportación** | Si no hay filtros aplicados, exporta la totalidad del inventario (~17,920 registros). Si hay filtros aplicados, exporta única y exclusivamente el subconjunto coincidente. Si el set es vacío, notifica con `MSG-SIT-INF-001`. | ✅ [Dato Entregado]. |
| **`RN-SIT-081`** | **Empaquetamiento Comprimido (ZIP) y Dualidad de Archivos CSV** | La opción "Descargar CSV" empaqueta obligatoriamente en un contenedor `.zip` exactamente dos archivos CSV: `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`. | ✅ [Dato Entregado]. |
| **`RN-SIT-082`** | **Generación Streaming Asíncrona y Rendimiento ante Volúmenes Masivos** | Para evitar caídas por `OutOfMemoryError` en servidor y congelamiento del cliente, la extracción opera mediante streaming con cursores y buffer temporal. El frontend emite feedback inmediato (`MSG-SIT-INF-002`). | ✅ [Dato Entregado]. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

*(Mensajes formalizados en `01_glosario/dominios/sites_inventory.md`)*

- **Mensajes Informativos y Notificaciones Toast:**
  - `MSG-SIT-INF-001`: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."*  
    *Contexto de Uso:* Emitido si el usuario pulsa exportar habiendo filtros que arrojan 0 resultados (`RN-SIT-080`).
  - `MSG-SIT-INF-002`: *"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*  
    *Contexto de Uso:* Notificación Toast inmediata tras hacer clic en el botón `EXCEL` o en la opción `Descargar CSV` (`RN-SIT-082`).
  - `MSG-SIT-INF-008`: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"*  
    *Contexto de Uso:* Tooltip informativo oficial desplegado al posar el cursor sobre la opción "Descargar CSV" del menú contextual (`RN-SIT-081`).

- **Mensajes de Error y Excepción Controlada:**
  - `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."*  
    *Contexto de Uso:* Respuesta HTTP 403 Forbidden cuando el token JWT carece del permiso de exportación (`RN-SIT-078`).
  - `MSG-SIT-ERR-068`: *"Ocurrió un error al generar el archivo de reporte. Por favor, intente nuevamente o refine sus filtros de búsqueda."*  
    *Contexto de Uso:* Alerta de error emitida si ocurre una interrupción del stream, timeout o falla de compresión en el backend.
  - `MSG-SIT-ERR-002`: *"No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente."*  
    *Contexto de Uso:* Error genérico de indisponibilidad de la base de datos o microservicio `ms-sites-inventory`.

- ⚠️ **Definiciones Pendientes para el Analista Funcional:**
  - Precisar si para exportaciones no filtradas de gran volumen (>17,000 registros) se debe habilitar opcionalmente el envío del enlace de descarga por correo electrónico en background, o si la descarga directa en navegador vía streaming satisface todos los escenarios operativos.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Grilla Principal con Botón Primario EXCEL y Menú de Opciones
- **Archivo local:** [`assets/descarga_reportes_codigos_unicos_1.png`](assets/descarga_reportes_codigos_unicos_1.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Vista de la cabecera superior de la grilla de Códigos Únicos. Muestra la barra de herramientas principal con la barra de búsqueda rápida, los botones de acción `FILTRAR`, `NUEVO`, el botón primario `EXCEL` y el botón de opciones adicionales (`•••`). Se visualiza el universo completo inicial de sitios (~17,920 registros cargados en el inventario activo).
- **Comportamiento esperado en el nuevo sistema:** Mantener la disposición visual de los botones de exportación integrados armoniosamente en la barra de herramientas de la tabla de Angular.

### Referencia Visual 02: Despliegue de Menú Contextual y Tooltip de Descarga CSV
- **Archivo local:** [`assets/descarga_reportes_codigos_unicos_2.png`](assets/descarga_reportes_codigos_unicos_2.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Acercamiento al presionar el botón de tres puntos horizontales (`•••`). Muestra el menú contextual desplegado con la opción **Descargar CSV**, destacando la activación del tooltip interactivo: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (`MSG-SIT-INF-008`).
- **Comportamiento esperado en el nuevo sistema:** Implementar componente de menú desplegable con soporte de accesibilidad (ARIA) y tooltip nativo con retardo de 200 ms.

### Referencia Visual 03: Grilla Filtrada con Universo Delimitado para Exportación
- **Archivo local:** [`assets/descarga_reportes_codigos_unicos_3.png`](assets/descarga_reportes_codigos_unicos_3.png)  
- **Tipo de Referencia:** `[Sistema Actual - As-Is]`
- **Descripción Funcional (✅ Entregado):** Vista de la pantalla tras aplicar criterios dinámicos de filtrado (Tipo de estación = `EBC`, Rango de fechas de tráfico, Renta = `Con renta`, Estado = `Activo`, Operatividad = `Operativo`). Se ilustra la reducción del universo de datos a exportar exactamente a 3,492 registros coincidentes.
- **Comportamiento esperado en el nuevo sistema:** Garantizar que tanto el botón `EXCEL` como la opción `Descargar CSV` capturen los parámetros de filtrado reactivos vigentes sin pérdida de estado.

### Archivos de Respaldo de Datos y Plantillas de Referencia
- **Libro Excel de Referencia:** [`assets/reporte-codigos-unicos-ejemplo.xlsx`](assets/reporte-codigos-unicos-ejemplo.xlsx) — Contiene la estructura real de dos hojas ("Resumen" y "Propietarios") con fórmulas, cabeceras y formatos numéricos del sistema legacy.
- **Carpeta de Archivos CSV Homólogos:** [`assets/reporte-codigos-unicos-csv/`](assets/reporte-codigos-unicos-csv/) — Contiene los dos archivos descomprimidos de prueba:
  - `reporte-codigos-unicos-resumen.csv`
  - `reporte-codigos-unicos-propietarios.csv`

---

## 7. Referencias Documentales y Trazabilidad

- **PATH / Ruta del Sistema Legacy:** `/uniquecodes/` (Módulo Códigos Únicos).  
- **Jira / Requerimiento Origen:** `REQ-SIT-REPORTES-001` (Gestión y Exportación de Inventario Sites).  
- **Flujo Oficial de Proceso:** [`02_contexto/flujos/sites_inventory/exportacion_reportes_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/exportacion_reportes_codigos_unicos.md) (`FLUJO-SIT-EXPORTACION-REPORTES`).  
- **Historias Relacionadas en Sites Inventory:**
  - [`HU-SIT-001`](../HU-SIT-001/HU-SIT-001-input.md): Consulta y Listado de Códigos Únicos (Grilla principal, buscador rápido y filtros dinámicos).
  - [`HU-SIT-002`](../HU-SIT-002/HU-SIT-002-input.md): Consultar Detalle de Sitio (Ficha técnica del sitio consultado y pestañas informativas).
  - [`HU-SIT-004`](../HU-SIT-004/HU-SIT-004-input.md): Edición y Actualización de Atributos de Código Único (Mantenimiento de los 93 atributos exportados).
  - [`HU-SIT-005`](../HU-SIT-005/HU-SIT-005-input.md): Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos (Operación inversa de carga masiva).
- **Figma / Diseño UX To-Be:** *(⚠️ Pendiente de validación final por el equipo de diseño de interfaces / Design System)*.
