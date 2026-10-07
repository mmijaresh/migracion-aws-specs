---
id: HU-SIT-012
title: "Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)"
domain: sites_inventory
bounded_context: gestion_codigos_unicos
status: Validado_Funcional
last_updated: 2026-10-06
---

# HU-SIT-012 -- Especificación Funcional: Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-012
* **Título:** Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)
* **Épica:** Gestión y Consulta Individual de Códigos Únicos (HL-SIT-001)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_codigos_unicos`
* **Dependencias Compartidas:** `usuarios` (Autenticación y RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos)
* **Prioridad:** Alta
* **Estado:** Validado Funcional (Listo para Revisión Integratel)
* **Fecha de Emisión:** 2026-10-06  
* **Control de Cambios (Ajuste Post-Observación):** Se homologa la taxonomía de rol de usuario conforme a los roles operativos del sistema (Visualizador Repositorio Reportes CU, Operaciones, Planning, Administrador, Contratista EECC) con capacidades oficiales según matriz RBAC. Resto de secciones preservadas íntegramente.

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-10-02 | Carlos Alvarado (Analista Funcional) | Versión inicial oficial consolidada: exportación dual en libro Excel bi-hoja (Resumen de 45 columnas y Propietarios de 48 columnas) y paquete CSV comprimido (.zip) con dos archivos homólogos, respeto estricto de filtros activos de grilla, consistencia relacional 1:1, tooltips oficiales y generación asíncrona por streaming con feedback inmediato. |
| **1.0.1** | 2026-10-06 | Integratel / QA | Homologación de roles operativos RBAC (Visualizador Repositorio Reportes CU, Operaciones, Planning, Administrador, Contratista EECC) y alineación formal con permisos del catálogo. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la gestión corporativa de telecomunicaciones, los equipos de Operaciones, Planificación, Despliegue Móvil, Asuntos Regulatorios, Finanzas y Legal requieren extraer de manera periódica o bajo demanda el inventario maestro de sitios. El catálogo contiene más de 17,900 emplazamientos físicos y cerca de 90 variables por cada sitio, abarcando tanto datos técnicos de infraestructura (torres, alturas, coordenadas, mimetizado, equipamiento, tráfico y fechas operativas) como datos contractuales de tenencia (arrendamientos de terreno, cánones, plazos, subarriendos, servidumbres de paso y suministros de energía eléctrica).

En el sistema legacy, las descargas no optimizadas provocaban:
* Bloqueo y congelamiento de la interfaz web durante la preparación de archivos voluminosos.
* Caídas por agotamiento de memoria cuando múltiples analistas solicitaban la descarga simultánea del inventario completo.
* Inconsistencias entre la vista técnica del sitio y su contraparte legal de arrendamiento al generarse archivos desarticulados.
* Falta de una alternativa liviana y comprimida para usuarios en redes con ancho de banda restringido o que necesitan procesar datos en herramientas analíticas externas.

### 2.2 Solución Propuesta
Implementar un mecanismo unificado de exportación masiva accesible directamente desde la barra de herramientas de la grilla de Códigos Únicos (`/uniquecodes`), con dos modalidades de descarga de alta eficiencia:
1. **Modalidad Libro Excel (.xlsx):** Generación directa mediante el botón primario `EXCEL`. Construye un libro de cálculo estructurado en dos hojas relacionales sincronizadas:
   * **Hoja 1 ("Resumen"):** 45 atributos técnicos, estructurales, operacionales y geográficos.
   * **Hoja 2 ("Propietarios"):** 48 atributos de titularidad, contratos, rentas, servidumbres y suministros eléctricos.
   Ambas hojas mantienen una estricta relación uno a uno (1:1) fila por fila vinculadas por la clave `Codigo Unico` con ordenamiento idéntico.
2. **Modalidad Archivos CSV Comprimidos en ZIP (.zip):** Accesible a través del menú de opciones adicionales (`•••`), opción "Descargar CSV". Empaqueta en un archivo comprimido estándar `.zip` exactamente dos archivos CSV planos homólogos a las dos hojas del Excel:
   * `reporte-codigos-unicos-resumen.csv` (45 columnas).
   * `reporte-codigos-unicos-propietarios.csv` (48 columnas).
3. **Respeto Estricto de Filtros Dinámicos:** Si el usuario no aplicó filtros en la grilla, se exporta el universo completo de sitios autorizados (~17,920 registros). Si se aplicaron filtros (ej: Tipo de estación, Rango de fechas de tráfico, Estado, Operatividad, Flag de renta), el reporte delimita su contenido única y exclusivamente a los registros coincidentes.
4. **Resiliencia Operativa y Feedback:** Transmisión fluida por bloques para evitar saturación de memoria, acompañada de una notificación inmediata en pantalla que confirma al usuario el inicio de la generación sin bloquear su navegación.

### 2.3 Valor de Negocio y KPIs de Impacto
* **Cero Congelamiento de Pantalla:** Reducción del 100% de bloqueos en navegador durante descargas masivas gracias a la emisión en segundo plano.
* **Consistencia Relacional Garantizada:** 100% de correlación biunívoca entre la infraestructura física y los acuerdos contractuales de arrendamiento.
* **Ahorro de Ancho de Banda:** Reducción de hasta un 70% en el peso de transferencia mediante compresión ZIP para la modalidad CSV.
* **Agilidad en Toma de Decisiones:** Acceso instantáneo a reportes consolidados para auditorías del MTC, conciliación de pagos de renta y análisis de cobertura de red.

---

## 3. Actores y Permisos (RBAC)

| Actor / Rol de Negocio | Permisos Específicos Requeridos | Nivel de Acceso | Comportamiento en Interfaz |
| :--- | :--- | :--- | :--- |
| **Visualizador Repositorio Reportes CU / Operaciones / Planning / Administrador** | `Visualizar Codigo Unico` o `Exportar Codigo Unico` (`Visualizar Repositorio Reportes` — `RN-SIT-078`) | Exportación Completa | Visualiza los botones `EXCEL` y `•••`. Puede exportar el catálogo completo o filtrado de sitios a nivel nacional. |
| **Contratista (EECC)** | `Visualizar Codigo Unico` o `Exportar Codigo Unico` | Exportación Segregada | Visualiza los controles de exportación, pero el set de datos exportado queda restringido automáticamente a los sitios donde su empresa figura como titular de infraestructura (`RN-SIT-005`, `RN-REP-003`). |
| **Usuario sin permisos de exportación** | Ninguno | Sin Acceso a Exportación | Los botones `EXCEL` y el menú de descarga adicional no se muestran en pantalla, o muestran advertencia de acceso no autorizado (`MSG-SIT-ERR-009`). |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Necesidad de Exportar Inventario"]) --> step_access["1. Acceder al Módulo Códigos Únicos (/uniquecodes)"]
    step_access --> step_grid["2. Carga inicial de grilla con catálogo (~17,920 sitios)"]
    step_grid --> step_filter_dec{"¿Aplica filtros de búsqueda en grilla?"}
    
    step_filter_dec -- "Sí" --> step_apply_filters["3. Seleccionar criterios y pulsar 'FILTRAR'"]
    step_apply_filters --> step_filtered_grid["4. Grilla recalcula universo (ej: 3,492 sitios)"]
    step_filtered_grid --> step_export_choice{"¿Qué modalidad de exportación elige?"}
    
    step_filter_dec -- "No" --> step_export_choice
    
    step_export_choice -- "Opción A: Excel" --> step_click_excel["5A. Clic en botón primario 'EXCEL'"]
    step_export_choice -- "Opción B: CSV Comprimido" --> step_click_more["5B. Clic en menú '•••'"]
    
    step_click_more --> step_hover_csv["6. Posar cursor sobre 'Descargar CSV': Ver Tooltip MSG-SIT-INF-008"]
    step_hover_csv --> step_click_csv["7. Clic en opción 'Descargar CSV'"]
    
    step_click_excel --> val_rbac{"¿Cuenta con permiso de exportación? (RN-SIT-078)"}
    step_click_csv --> val_rbac
    
    val_rbac -- "No" --> err_auth["Bloqueo: No cuenta con permisos requeridos (MSG-SIT-ERR-009)"]
    val_rbac -- "Sí" --> val_segregation["Aplicar segregación institucional por empresa (RN-SIT-005)"]
    
    val_segregation --> val_count{"¿Universo de registros resultante > 0?"}
    val_count -- "0 Registros" --> err_empty["Notificación: No se encontraron sitios coincidentes (MSG-SIT-INF-001)"]
    val_count -- "> 0 Registros" --> step_toast["8. Notificación Toast inmediata: Generando archivo (MSG-SIT-INF-002)"]
    
    step_toast --> step_backend_proc["9. Procesamiento por streaming de bloques Resumen y Propietarios (RN-SIT-079)"]
    
    step_backend_proc --> step_branch_fmt{"¿Formato solicitado?"}
    
    step_branch_fmt -- "Excel" --> step_gen_xlsx["10A. Generar libro .xlsx con 2 hojas: Resumen (45 col) y Propietarios (48 col)"]
    step_branch_fmt -- "CSV" --> step_gen_zip["10B. Generar 2 archivos CSV y empaquetar en contenedor .zip (RN-SIT-081)"]
    
    step_gen_xlsx --> step_download["11. Descarga automática en navegador del usuario"]
    step_gen_zip --> step_download
    
    step_download --> step_audit["12. Registro de bitácora de auditoría"]
    step_audit --> end_node(["🔴 Fin: Archivo de Inventario Obtenido"])
```

---

## 5. Especificación Detallada del Proceso y Comportamiento de Interfaz

### 5.1 Grilla Principal de Códigos Únicos (`/uniquecodes`)
La barra de herramientas superior de la tabla de Códigos Únicos organiza los controles operativos de búsqueda, filtrado y exportación:
1. **Buscador Rápido:** Permite búsqueda predictiva por texto libre sobre Código Único o Nombre de Estación.
2. **Selector de Filtros Dinámicos (Botón `⋮ MÁS`):** Abre el panel superior con filtros avanzados:
   * Tipo de Estación (ej: `EBC`, `HBTS`, `CATV`).
   * Estado Global del Sitio (`Activo`, `Inactivo`).
   * Operatividad Global (`Operativo`, `Inoperativo`).
   * Flag de Renta (`Con renta`, `Sin renta`).
   * Rango de Fechas de Tráfico Registrado (Desde / Hasta).
3. **Botón FILTRAR:** Aplica los criterios seleccionados a la grilla, recalculando el universo visible y fijando el alcance para las exportaciones posteriores.
4. **Botón EXCEL:** Botón de acción destacado ubicado a la derecha del botón "NUEVO". Al hacer clic, dispara la generación y descarga directa del libro de cálculo `.xlsx`.
5. **Botón de Opciones Adicionales (`•••`):** Botón con icono de tres puntos horizontales ubicado inmediatamente a la derecha del botón EXCEL. Al pulsarlo, despliega un menú contextual con opciones complementarias de exportación.
6. **Opción "Descargar CSV" del Menú Contextual:**
   * Al situar el cursor (hover) sobre la opción, el sistema despliega el tooltip informativo oficial: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (`MSG-SIT-INF-008`).
   * Al hacer clic, ejecuta la descarga del paquete comprimido `.zip` con los dos archivos CSV.
7. **Notificación Toast de Inicio:** Al momento de hacer clic en cualquiera de las opciones de exportación, la interfaz muestra de inmediato una notificación flotante en la esquina superior derecha: *"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."* (`MSG-SIT-INF-002`). La pantalla no se congela y el usuario puede continuar operando la grilla.

---

### 5.2 Estructura y Contrato de Datos del Reporte Exportado

El reporte exportado se descompone en dos bloques de datos fuertemente correlacionados mediante el campo clave `Codigo Unico` (`RN-SIT-079`), totalizando 93 atributos.

#### 5.2.1 Bloque 1: Hoja "Resumen" (Excel) / Archivo `reporte-codigos-unicos-resumen.csv` (45 Atributos)
Reúne la identificación general, ubicación geográfica, especificaciones estructurales de la torre y estado operacional del sitio:

| N° | Nombre de Columna Oficial | Tipo de Dato | Descripción Funcional | Ejemplo de Valor |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `Codigo Unico` | Alfanumérico (Clave) | Identificador unívoco del sitio. Clave de enlace con el bloque Propietarios. | `LI07401` |
| 2 | `Codigos Unicos Similares` | Texto | Lista de códigos homónimos o similares asociados separados por comas. | `LI07399, LI07400` |
| 3 | `Codigo Unico Principal` | Alfanumérico | Código rector que concentra el estado activo del cluster de similares. | `LI07401` |
| 4 | `Codigo Unico Anterior` | Alfanumérico | Código del sitio físico original sustituido por reubicación. | `UC00253` |
| 5 | `Codigo Unico Reubicado` | Alfanumérico | Código del nuevo sitio receptor donde se trasladó la infraestructura. | `UC00254` |
| 6 | `Tipo estacion` | Catálogo | Tipología técnica de la estación celular o fija. | `EBC`, `HBTS`, `CATV` |
| 7 | `Nombre Estacion` | Texto | Denominación toponímica oficial de la estación. | `EM_COLEGIO_TACNA_BARRANCO` |
| 8 | `Estado de Requerimiento de Alta (Estacion Movil)` | Catálogo | Estado de avance en el ciclo de implementación. | `Finalizado Implementación` |
| 9 | `Estado Global Sitio` | Catálogo | Condición administrativa del emplazamiento. | `Activo`, `Inactivo` |
| 10 | `Operatividad Global Sitio` | Catálogo | Disponibilidad técnica del servicio de telecomunicaciones. | `Operativo`, `Inoperativo` |
| 11 | `Direccion` | Texto | Ubicación predial, avenida, calle, número o referencia catastral. | `AV. GRAU 450 - BARRANCO` |
| 12 | `Latitud` | Numérico Decimal | Coordenada geográfica WGS84 con signo negativo. | `-12.144300` |
| 13 | `Longitud` | Numérico Decimal | Coordenada geográfica WGS84 con signo negativo. | `-77.018148` |
| 14 | `Departamento` | Catálogo | Región política (25 departamentos del Perú). | `LIMA` |
| 15 | `Provincia` | Catálogo | Provincia política de ubicación. | `LIMA` |
| 16 | `Distrito` | Catálogo | Distrito municipal oficial de ubicación. | `BARRANCO` |
| 17 | `Centro Poblado` | Catálogo | Asentamiento o centro poblado según cartografía. | `BARRANCO` |
| 18 | `Codigo Ubigeo` | Numérico (10 dígitos)| Identificador oficial estándar territorial. | `1501040001` |
| 19 | `Tipo de zona` | Catálogo | Clasificación del entorno territorial. | `URBANA`, `RURAL` |
| 20 | `M.S.N.M` | Numérico Entero | Altitud en metros sobre el nivel del mar. | `50` |
| 21 | `Ubicacion de torre` | Catálogo | Entorno de instalación de la estructura soportante. | `OUTDOOR`, `INDOOR` |
| 22 | `Clasificacion de torre` | Catálogo | Tipo de soporte físico de la infraestructura. | `GREENFIELD`, `ROOFTOP`, `MOVIL` |
| 23 | `Tipo de torre` | Catálogo | Tipología constructiva del elemento de soporte. | `Poste`, `Autosoportada`, `Mástil` |
| 24 | `Altura de torre (m)` | Numérico Decimal | Altura en metros de la estructura metálica. | `15.00` |
| 25 | `Altura de edificio (m)` | Numérico Decimal | Altura de la edificación soporte en caso de Rooftop. | `12.50` |
| 26 | `Tipo de Mimetizado` | Catálogo | Categoría de integración visual y ambiental. | `2 A 5 METROS`, `NO REQUIERE` |
| 27 | `Mimetizado` | Catálogo | Solución técnica de mimetización aplicada. | `Radomo`, `NO APLICA` |
| 28 | `Indicativo Trafico` | Texto / Flag | Indicador de tráfico cursado en la estación. | `SI`, `NO`, `Sin registros` |
| 29 | `Ultima Fecha de Tráfico registrado` | Fecha (`DD/MM/YYYY`) | Fecha en que se registró tráfico por última vez. | `15/09/2026` |
| 30 | `Primera Fecha Puesta en Servicio` | Fecha (`DD/MM/YYYY`) | Fecha hito oficial P.E.S. de encendido del sitio. | `28/12/2026` |
| 31 | `Fecha de Baja de Site (Global)` | Fecha (`DD/MM/YYYY`) | Fecha en que se formalizó la baja del sitio. | `null`, `14/05/2025` |
| 32 | `Fecha Trunco` | Fecha (`DD/MM/YYYY`) | Fecha en que la obra o sitio fue cancelada. | `null` |
| 33 | `Ran sharing` | Catálogo | Modalidad de compartición de red de acceso radio. | `SI`, `NO`, `ENTEL` |
| 34 | `Propietario Resumen` | Texto | Glosa resumen consolidada de titularidad. | `Infra: Propio \| Piso: Propio` |
| 35 | `Propietario [infra]` | Catálogo | Titular de la torre o estructura portante. | `INTEGRATEL`, `TDP`, `ATP TOWERS` |
| 36 | `Propietario [piso]` | Catálogo | Titular o propietario registral del suelo/azotea. | `INTEGRATEL`, `TERCERO` |
| 37 | `Flag renta` | Catálogo | Condición de pago de arrendamiento. | `Con renta`, `Sin renta` |
| 38 | `Propietario [Servicio]` | Catálogo | Operador responsable de la prestación de servicio. | `INTEGRATEL`, `TDP` |
| 39 | `Subtipo (EBC)` | Catálogo | Subcategoría de la Estación Base Celular. | `BTS MACRO`, `SMALL CELL` |
| 40 | `Medio Tx` | Catálogo | Medio de transmisión de transporte. | `FIBRA ÓPTICA`, `MICROONDAS` |
| 41 | `Vendor Equipo` | Catálogo | Fabricante del equipamiento principal. | `HUAWEI`, `NOKIA`, `ERICSSON` |
| 42 | `Tipo Gerencia` | Catálogo | Área interna responsable del mantenimiento. | `OPERACIONES LIMA SUR` |
| 43 | `Redirec. Trafico` | Texto / Flag | Indicador de desvío temporal de tráfico. | `NO`, `SI` |
| 44 | `Codigo MTC` | Alfanumérico | Identificador oficial de registro ante el MTC. | `MTC-LIM-04821` |
| 45 | `Alrededor de Penitenciario?` | Texto / Flag | Indicador regulatorio si se ubica cerca a un penal. | `NO`, `SI` |

---

#### 5.2.2 Bloque 2: Hoja "Propietarios" (Excel) / Archivo `reporte-codigos-unicos-propietarios.csv` (48 Atributos)
Desglosa el régimen jurídico y económico de la infraestructura, arrendamiento de suelo, subarriendos, servidumbres y suministro eléctrico:

| N° | Nombre de Columna Oficial | Tipo de Dato | Descripción Funcional | Ejemplo de Valor |
| :-: | :--- | :---: | :--- | :--- |
| 1 | `Codigo Unico` | Alfanumérico (Clave) | Identificador clave de unión relacional 1:1 con Hoja Resumen. | `LI07401` |
| 2 | `Indicativo Renta [infra]` | Catálogo | Define si la torre genera obligación de pago de canon. | `Sin renta`, `Con renta` |
| 3 | `Tipo de Adquisicion [infra]` | Catálogo | Modalidad legal de tenencia de la estructura. | `Propio`, `Tercero`, `Arrendamiento` |
| 4 | `Propietario [infra]` | Catálogo | Razón social de la empresa propietaria de la torre. | `INTEGRATEL` |
| 5 | `Tipo plazo [infra]` | Catálogo | Régimen de vigencia del contrato de torre. | `Forzoso`, `Indefinido` |
| 6 | `Plazo Contrato [infra]` | Numérico Entero | Duración pactada en meses. | `60` |
| 7 | `Tipo Moneda [infra]` | Catálogo | Moneda pactada para el canon de torre. | `USD`, `PEN` |
| 8 | `Monto [infra]` | Numérico Decimal | Importe económico periódico de la torre. | `1200.00` |
| 9 | `Fecha inicio [infra]` | Fecha (`DD/MM/YYYY`) | Inicio de vigencia contractual de infraestructura. | `01/01/2022` |
| 10 | `Fecha fin [infra]` | Fecha (`DD/MM/YYYY`) | Vencimiento del contrato de infraestructura. | `31/12/2026` |
| 11 | `Limite dias [infra]` | Numérico Entero | Días de anticipación para notificación de término. | `90` |
| 12 | `Tipo instalacion` | Catálogo | Entorno técnico de montaje de la estación. | `Piso Natural`, `Losa Edificio` |
| 13 | `Indicativo Renta [piso]` | Catálogo | Define si el terreno o azotea genera pago de renta. | `Sin renta`, `Con renta` |
| 14 | `Tipo de Adquisicion [piso]` | Catálogo | Modalidad jurídica de posesión del suelo. | `Propio`, `Arrendamiento` |
| 15 | `Propietario [piso]` | Catálogo | Titular o propietario registral del terreno. | `INTEGRATEL` |
| 16 | `Tipo plazo [piso]` | Catálogo | Régimen de renovación de contrato de predio. | `Forzoso`, `Renovación Automática` |
| 17 | `Plazo Contrato [piso]` | Numérico Entero | Meses de duración del contrato de suelo. | `120` |
| 18 | `Tipo Moneda [piso]` | Catálogo | Divisa del canon de arrendamiento del suelo. | `USD`, `PEN` |
| 19 | `Monto [piso]` | Numérico Decimal | Importe de la merced conductiva mensual del predio. | `850.00` |
| 20 | `Fecha inicio [piso]` | Fecha (`DD/MM/YYYY`) | Inicio del contrato de arrendamiento de piso. | `15/06/2020` |
| 21 | `Fecha fin [piso]` | Fecha (`DD/MM/YYYY`) | Término del contrato de arrendamiento predial. | `14/06/2030` |
| 22 | `Limite dias [piso]` | Numérico Entero | Días para preaviso de no renovación de predio. | `60` |
| 23 | `Indicativo Renta [S.A-piso]` | Catálogo | Indicador de subarrendamiento sobre el suelo. | `Sin renta`, `Con renta` |
| 24 | `Tipo de Adquisicion [S.A-piso]` | Catálogo | Modalidad jurídica de subarrendamiento. | `Tercero`, `No Aplica` |
| 25 | `Propietario [S.A-piso]` | Catálogo | Razón social del subarrendador. | `NO APLICA` |
| 26 | `Tipo plazo [S.A-piso]` | Catálogo | Condición de vigencia del subarriendo. | `No Aplica` |
| 27 | `Plazo Contrato [S.A-piso]` | Numérico Entero | Meses del subarriendo. | `0` |
| 28 | `Tipo Moneda [S.A-piso]` | Catálogo | Moneda del subarriendo. | `PEN` |
| 29 | `Monto [S.A-piso]` | Numérico Decimal | Canon del subarriendo. | `0.00` |
| 30 | `Fecha inicio [S.A-piso]` | Fecha (`DD/MM/YYYY`) | Fecha de inicio del subarriendo. | `null` |
| 31 | `Fecha fin [S.A-piso]` | Fecha (`DD/MM/YYYY`) | Fecha de fin del subarriendo. | `null` |
| 32 | `Limite dias [S.A-piso]` | Numérico Entero | Días límite de preaviso de subarriendo. | `0` |
| 33 | `Tipo de Adquisicion [Serv.Paso]` | Catálogo | Modalidad de acceso físico al predio (Servidumbre). | `Constituida`, `No Requiere` |
| 34 | `Propietario [Serv.Paso]` | Catálogo | Titular del predio sirviente de la servidumbre. | `COMUNIDAD BARRANCO` |
| 35 | `Tipo de Adquisicion [Sum.Elec]` | Catálogo | Modalidad de conexión eléctrica de la estación. | `Directo Concesionaria`, `Compartido` |
| 36 | `Propietario [Sum.Elec]` | Catálogo | Titular registrado del contrato de suministro eléctrico. | `INTEGRATEL` |
| 37 | `Empresa [Sum.Elec]` | Catálogo | Distribuidora eléctrica de la zona. | `LUZ DEL SUR`, `ENEL` |
| 38 | `Tarifa [Sum.Elec]` | Catálogo | Opción tarifaria contratada con la distribuidora. | `BT5B` |
| 39 | `N° de Suministro [Sum.Elec]` | Alfanumérico | Código de cliente o identificador del medidor de luz. | `2048591` |
| 40 | `Tarifa [Sum.Elec]` (2) | Catálogo | Segunda clasificación tarifaria histórica. | `BT5B` |
| 41 | `Local S.E. [Sum.Elec]` | Texto | Identificador de la subestación eléctrica de origen. | `SE-0491` |
| 42 | `Potencia Contratada [Sum.Elec]` | Numérico Decimal | Potencia eléctrica autorizada en kW. | `15.00` |
| 43 | `Indicativo Renta [E.A.]` | Catálogo | Indicativo de canon por espacio adicional ocupado. | `Sin renta`, `Con renta` |
| 44 | `Tipo Moneda [E.A.]` | Catálogo | Moneda pactada para espacio adicional. | `USD` |
| 45 | `Monto [E.A.]` | Numérico Decimal | Importe periódico por espacio adicional. | `250.00` |
| 46 | `Fecha Inicio Contrato [E.A.]` | Fecha (`DD/MM/YYYY`) | Inicio contractual de espacio adicional. | `01/06/2021` |
| 47 | `Fecha Fin Contrato [E.A.]` | Fecha (`DD/MM/YYYY`) | Término contractual de espacio adicional. | `31/05/2026` |
| 48 | `Tipo Plazo [E.A.]` | Catálogo | Régimen de renovación de espacio adicional. | `Forzoso` |

---

## 6. Reglas de Negocio Oficiales Aplicables

* **`RN-GLO-002` [Prerrequisito de Autenticación y Auditoría]:** Todo acceso al módulo y acción de descarga requiere sesión activa con token JWT válido. Se genera una entrada inmutable de auditoría registrando usuario, fecha/hora, filtros utilizados, formato seleccionado y total de registros exportados.
* **`RN-REP-003` [Seguridad y Visibilidad Segregada por Perfil]:** Los usuarios pertenecientes a Contratistas o Empresas Colaboradoras (EECC) solo pueden exportar los registros de sitios cuya propiedad o titularidad corresponda a su empresa asignada.
* **`RN-REP-004` [Optimización Analítica sin Bloqueos]:** La consulta de exportación debe ejecutarse sobre modelos de lectura optimizados para lectura sin aplicar bloqueos exclusivos a la base de datos operativa.
* **`RN-SIT-005` [Segregación Institucional]:** El universo de sitios disponibles para consulta y descarga está gobernado por la empresa de origen del usuario autenticado.
* **`RN-SIT-078` [Permisos RBAC para Exportación de Códigos Únicos]:** La exportación está restringida a perfiles con el permiso operativo explícito `Visualizar Codigo Unico` o `Exportar Codigo Unico`. Si el usuario carece de él, los botones se ocultan o rechazan la petición con `MSG-SIT-ERR-009`.
* **`RN-SIT-079` [Consistencia e Integridad Relacional 1 a 1]:** Tanto en el archivo Excel como en el ZIP con archivos CSV, cada fila del bloque "Resumen" debe tener su correspondencia exacta 1:1 en el bloque "Propietarios" con el mismo `Codigo Unico`, manteniendo ordenación determinística idéntica en ambos bloques.
* **`RN-SIT-080` [Respeto Estricto de Filtros Dinámicos]:** Si no hay filtros aplicados, se exporta el universo completo de sitios autorizados (~17,920 registros). Si existen filtros activos (tipo estación, fechas de tráfico, renta, estado, operatividad), el reporte contendrá única y exclusivamente los registros coincidentes. Si el resultado es cero registros, se cancela la exportación y se notifica con `MSG-SIT-INF-001`.
* **`RN-SIT-081` [Empaquetamiento ZIP y Dualidad CSV]:** La opción "Descargar CSV" genera un único archivo comprimido `.zip` conteniendo exactamente los dos archivos: `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`. Al situar el cursor se muestra el tooltip informativo oficial `MSG-SIT-INF-008`.
* **`RN-SIT-082` [Generación en Streaming y Rendimiento]:** La extracción opera mediante lectura continua por bloques para garantizar bajo consumo de memoria del servidor y evitar la saturación del navegador. El frontend notifica de inmediato con el Toast `MSG-SIT-INF-002`.

---

## 7. Catálogo de Mensajes e Interacciones

### 7.1 Mensajes Informativos y Notificaciones Toast
* **`MSG-SIT-INF-002`:**
  * *Texto:* "Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."
  * *Contexto de Uso:* Notificación Toast inmediata en esquina superior derecha al pulsar `EXCEL` o `Descargar CSV` (`RN-SIT-082`).
* **`MSG-SIT-INF-001`:**
  * *Texto:* "No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."
  * *Contexto de Uso:* Notificación informativa emitida cuando el usuario intenta exportar con filtros activos que arrojan 0 registros (`RN-SIT-080`).
* **`MSG-SIT-INF-008`:**
  * *Texto:* "Descarga toda la data de codigos unicos en formato CSV en un archivo zip"
  * *Contexto de Uso:* Tooltip informativo oficial desplegado al posar el cursor sobre la opción "Descargar CSV" del menú contextual (`RN-SIT-081`).

### 7.2 Mensajes de Error y Excepción
* **`MSG-SIT-ERR-009`:**
  * *Texto:* "No cuenta con los permisos requeridos para ejecutar esta acción."
  * *Contexto de Uso:* Mensaje de acceso denegado (HTTP 403) si el usuario intenta invocar la exportación sin los privilegios requeridos (`RN-SIT-078`).
* **`MSG-SIT-ERR-068`:**
  * *Texto:* "Ocurrió un error al generar el archivo de reporte. Por favor, intente nuevamente o refine sus filtros de búsqueda."
  * *Contexto de Uso:* Notificación de fallo ante caídas de red, tiempo de espera agotado o interrupciones en la transmisión de datos.
* **`MSG-SIT-ERR-002`:**
  * *Texto:* "No fue posible recuperar la información del inventario de sitios. Por favor, intente nuevamente."
  * *Contexto de Uso:* Falla general de conectividad con los servicios de inventario.

---

## 8. Criterios de Aceptación (Escenarios BDD Gherkin)

```gherkin
@HU-SIT-012 @smoke @happy_path @excel
Scenario: Exportación exitosa de inventario completo en formato Excel (.xlsx) con dos hojas relacionales
  Given el usuario "calvarado" con rol "GESTOR_OPERACIONES_SITES" y permiso "Exportar Codigo Unico" ha iniciado sesión
  And se encuentra en la grilla principal del módulo de Códigos Únicos en "/uniquecodes"
  And la grilla visualiza 17,920 sitios registrados sin ningún filtro aplicado
  When el usuario hace clic en el botón primario "EXCEL"
  Then el frontend despliega de inmediato la notificación Toast informativa "MSG-SIT-INF-002"
  And la grilla permanece interactiva y accesible sin bloquear la pantalla
  And el navegador inicia la descarga del archivo "reporte-codigos-unicos-{timestamp}.xlsx"
  And el archivo descargado contiene exactamente dos hojas: "Resumen" y "Propietarios"
  And la hoja "Resumen" contiene exactamente 45 columnas y 17,920 registros
  And la hoja "Propietarios" contiene exactamente 48 columnas y 17,920 registros
  And cada fila de ambas hojas coincide unívocamente en la columna "Codigo Unico" y mantiene orden determinístico idéntico

@HU-SIT-012 @smoke @happy_path @csv_zip
Scenario: Exportación exitosa de inventario filtrado en formato CSV comprimido (.zip)
  Given el usuario "calvarado" se encuentra en la grilla de Códigos Únicos
  When despliega el panel de filtros y selecciona Tipo de Estación "EBC" y Estado Global "Activo"
  And pulsa el botón azul "FILTRAR"
  Then la grilla actualiza los resultados mostrando un universo delimitado de 3,492 registros coincidentes
  When el usuario hace clic en el botón de opciones adicionales ("•••")
  Then el sistema despliega el menú contextual con la opción "Descargar CSV"
  When el usuario sitúa el cursor sobre "Descargar CSV"
  Then se despliega el tooltip informativo oficial "MSG-SIT-INF-008"
  When el usuario hace clic en la opción "Descargar CSV"
  Then el frontend emite de inmediato la notificación Toast "MSG-SIT-INF-002"
  And el navegador inicia la descarga del archivo comprimido "reporte-codigos-unicos-csv-{timestamp}.zip"
  And al descomprimir el archivo se obtienen exactamente dos archivos: "reporte-codigos-unicos-resumen.csv" y "reporte-codigos-unicos-propietarios.csv"
  And ambos archivos contienen exactamente los 3,492 registros correspondientes a los criterios de filtrado aplicados

@HU-SIT-012 @validation @empty_results
Scenario: Intento de exportación con filtros que devuelven cero registros
  Given el usuario aplica un filtro de búsqueda por rango de fechas de tráfico que no arroja coincidencias
  And la grilla muestra 0 registros encontrados
  When el usuario hace clic en el botón "EXCEL" o en la opción "Descargar CSV"
  Then el sistema no inicia ninguna descarga de archivo
  And despliega la notificación informativa "No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados." (MSG-SIT-INF-001)

@HU-SIT-012 @security @segregacion_contratista
Scenario: Exportación de inventario por un usuario de Empresa Colaboradora externa
  Given un usuario perteneciente a la contrata externa "COMSA" con permiso de exportación inicia sesión
  And accede al módulo de Códigos Únicos
  When pulsa el botón "EXCEL" para descargar el reporte
  Then el reporte generado contiene únicamente los sitios donde "COMSA" figura como titular de infraestructura
  And no se incluyen sitios confidenciales pertenecientes a otros contratistas o a la operadora troncal

@HU-SIT-012 @security @rbac_denied
Scenario: Intento de exportación sin permisos operativos requeridos
  Given un usuario autenticado que no cuenta con el permiso "Visualizar Codigo Unico" ni "Exportar Codigo Unico"
  When accede a la ruta "/uniquecodes"
  Then los botones "EXCEL" y el menú "•••" permanecen ocultos en la barra de herramientas
  And si el usuario intenta invocar directamente los enlaces de descarga
  Then el sistema rechaza la solicitud con código HTTP 403 Forbidden y el mensaje "MSG-SIT-ERR-009"
```

---

## 9. Evidencias Visuales y Trazabilidad

### Referencia Visual 01: Grilla Principal con Botón Primario EXCEL y Menú de Opciones
* **Archivo local:** `assets/descarga_reportes_codigos_unicos_1.png`
* **Descripción Funcional:** Vista de la cabecera superior de la grilla de Códigos Únicos exhibiendo la barra de búsqueda rápida, los botones de acción `FILTRAR`, `NUEVO`, el botón primario `EXCEL` y el botón de opciones adicionales (`•••`). Muestra el universo inicial completo de 17,920 sitios registrados en inventario.

### Referencia Visual 02: Despliegue de Menú Contextual y Tooltip de Descarga CSV
* **Archivo local:** `assets/descarga_reportes_codigos_unicos_2.png`
* **Descripción Funcional:** Acercamiento al presionar el botón de tres puntos horizontales (`•••`). Muestra el menú contextual con la opción "Descargar CSV" y la activación del tooltip informativo oficial: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (`MSG-SIT-INF-008`).

### Referencia Visual 03: Grilla Filtrada con Universo Delimitado para Exportación
* **Archivo local:** `assets/descarga_reportes_codigos_unicos_3.png`
* **Descripción Funcional:** Vista de la pantalla tras aplicar criterios dinámicos de filtrado (Tipo estación = `EBC`, Rango de fechas de tráfico, Renta = `Con renta`, Estado = `Activo`, Operatividad = `Operativo`), delimitando el universo a exportar a 3,492 registros coincidentes.

### Archivos de Respaldo de Datos y Plantillas de Referencia
* **Libro Excel de Referencia:** `assets/reporte-codigos-unicos-ejemplo.xlsx` (estructura real bi-hoja con cabeceras y formatos del sistema legacy).
* **Carpeta de Archivos CSV Homólogos:** `assets/reporte-codigos-unicos-csv/` (contiene `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`).

---

## 10. Glosario Funcional de Términos del Caso de Uso

* **Modalidad Libro Excel (.xlsx):** Formato enriquecido de hoja de cálculo compuesto por dos pestañas relacionales interconectadas ("Resumen" y "Propietarios") para consumo ejecutivo y analítico offline.
* **Modalidad CSV Comprimido (.zip):** Contenedor comprimido estándar que agrupa dos archivos planos delimitados por comas, diseñado para transferencias de alta velocidad, bajo peso y compatibilidad con sistemas externos.
* **Consistencia Relacional 1 a 1:** Regla de integridad que asegura que cada registro físico de un sitio cuente con exactamente una fila homóloga con sus datos contractuales en el mismo orden determinístico.
* **Exportación Dinámica Filtrada:** Capacidad del sistema de adaptar el alcance de la extracción a los filtros activos en la grilla sin requerir pasos intermedios de configuración.
* **Transmisión por Streaming:** Procesamiento continuo de datos en segundo plano que permite transferir grandes volúmenes de registros sin saturar la memoria ni bloquear el navegador del usuario.
* **Tooltip Contextual:** Mensaje flotante de ayuda breve que se activa automáticamente al posar el puntero del mouse sobre un elemento interactivo.
