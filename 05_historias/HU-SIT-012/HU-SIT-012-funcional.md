---
id: HU-SIT-012-funcional
title: Especificación Funcional -- Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)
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
status: Ready_for_Development
priority: High
---

# HU-SIT-012 -- Especificación Funcional
## Exportación y Descarga de Reportes de Códigos Únicos en formatos Excel y CSV Comprimido (ZIP)

---

## 1. Identificación y Descripción del Requerimiento

* **Código:** `HU-SIT-012`
* **Módulo:** CÓDIGOS ÚNICOS > EXPORTACIÓN DE INVENTARIO (`/uniquecodes/`)
* **Roles Autorizados:** Gestor de Despliegue Móvil, Controlador de Planificación Estratégica, Administrador (`ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANESTRATEGICA_CONTROLADOR`, `ROLE_ADMIN`) con permiso `Visualizar Codigo Unico` o `Exportar Codigo Unico`.
* **Propósito:** Proveer un mecanismo ágil, confiable y de alta disponibilidad para descargar la totalidad o un subconjunto filtrado de códigos únicos del inventario de sitios en formato libro Excel (`.xlsx`) estructurado en dos hojas relacionales ("Resumen" y "Propietarios") o en dos archivos CSV planos contenidos dentro de un archivo comprimido (`.zip`), garantizando integridad de datos fila por fila (93 atributos en total) y retroalimentación inmediata sin congelar la pantalla.

---

## 2. Flujo Operativo y Proceso de Negocio

```mermaid
flowchart TD
    Inicio(["🟢 Ingreso al Módulo Códigos Únicos (/uniquecodes)"]) --> CargaGrilla["Grilla presenta universo de sitios (~17,920 registros)"]
    CargaGrilla --> AplicaFiltro{"¿El usuario aplica filtros en la cabecera?"}
    
    AplicaFiltro -- "Sí" --> FiltrarData["Selecciona criterios dinámicos y pulsa 'FILTRAR'"]
    FiltrarData --> GrillaFiltrada["Grilla actualiza con subconjunto coincidente (ej: 3,492 sitios)"]
    GrillaFiltrada --> SeleccionaModalidad{"¿Qué formato de exportación elige?"}
    
    AplicaFiltro -- "No" --> SeleccionaModalidad
    
    SeleccionaModalidad -- "Excel (.xlsx)" --> ClicExcel["Clic en botón primario 'EXCEL'"]
    SeleccionaModalidad -- "CSV (.zip)" --> MenuMas["Clic en botón de opciones '•••'"]
    MenuMas --> HoverCSV["Hover sobre 'Descargar CSV': Ver Tooltip MSG-SIT-INF-008"]
    HoverCSV --> ClicCSV["Clic en opción 'Descargar CSV'"]
    
    ClicExcel --> ValidaRegistros{"¿Total de registros > 0?"}
    ClicCSV --> ValidaRegistros
    
    ValidaRegistros -- "No" --> AlertaVacio["Alerta MSG-SIT-INF-001: No se encontraron registros"]
    AlertaVacio --> FinError(["🔴 Fin sin descarga"])
    
    ValidaRegistros -- "Sí" --> ToastInicio["Notificación Toast MSG-SIT-INF-002: Generación iniciada"]
    ToastInicio --> ProcesaArchivo["Procesamiento por streaming con relación 1:1 Resumen / Propietarios"]
    ProcesaArchivo --> DescargaNavegador["Descarga automática de archivo en navegador"]
    DescargaNavegador --> FinExitoso(["🔴 Fin: Archivo disponible para análisis offline"])
```

---

## 3. Dinámica de Pantalla y Controles de Interfaz

### 3.1 Barra Superior de Herramientas de la Grilla (`/uniquecodes/`)
1. **Buscador Rápido:**
   * Campo de texto con retardo de entrada (*debounce*) que permite buscar de forma instantánea por Código Único o Nombre de Estación.
2. **Barra de Filtros Dinámicos y Botón de Opciones Avanzadas:**
   * Permite desplegar criterios de selección: Tipo de Estación, Estado Global, Operatividad Global, Flag Renta y Rango de Fechas de Tráfico.
3. **Botón de Acción "FILTRAR":**
   * Botón que evalúa los criterios ingresados, refresca los datos de la grilla y delimita el conjunto de registros para las exportaciones posteriores (`RN-SIT-080`).
4. **Botón Primario "EXCEL":**
   * Botón ubicado en la cabecera a la derecha del botón de nuevo registro. Al pulsarlo:
     * Si no hay filtros aplicados, exporta los ~17,920 sitios registrados.
     * Si hay filtros activos, exporta exclusivamente los sitios filtrados (por ejemplo, 3,492 registros).
     * Dispara inmediatamente la notificación Toast `MSG-SIT-INF-002` y realiza la descarga directa de un archivo con extensión `.xlsx`.
5. **Botón de Menú Adicional (`•••`):**
   * Despliega un menú emergente con acciones complementarias de exportación.
6. **Opción "Descargar CSV":**
   * Elemento del menú contextual. Al pasar el cursor por encima (*hover*), muestra el tooltip de ayuda: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (`MSG-SIT-INF-008`).
   * Al hacer clic, genera y descarga un archivo `.zip` que contiene exactamente los dos archivos CSV homologados (`RN-SIT-081`).
7. **Notificación Toast Informativa:**
   * Notificación flotante con el texto de `MSG-SIT-INF-002` (*"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."*), permitiendo que el usuario continúe interactuando con la interfaz sin interrupciones.

---

## 4. Estructura y Data Contract de los Archivos de Reporte

El reporte organiza la información técnica y legal del sitio mediante una relación biunívoca fila por fila vinculada por el campo común `Codigo Unico` (`RN-SIT-079`), totalizando 93 columnas.

### 4.1 Bloque 1 — Hoja 1 Excel / Archivo CSV: "Resumen" (45 Atributos)
Reúne la identificación física, estructural y de operatividad del sitio:
* `Codigo Unico` (Identificador maestro y clave de vinculación relacional)
* `Codigos Unicos Similares` (Lista de códigos asociados)
* `Codigo Unico Principal` (Código rector del grupo)
* `Codigo Unico Anterior` (Código de origen en caso de reubicación)
* `Codigo Unico Reubicado` (Código de destino de la infraestructura)
* `Tipo estacion` (EBC, HBTS, CATV, etc.)
* `Nombre Estacion` (Denominación toponímica)
* `Estado de Requerimiento de Alta (Estacion Movil)`
* `Estado Global Sitio` (Activo, Inactivo)
* `Operatividad Global Sitio` (Operativo, Inoperativo)
* `Direccion` (Referencia predial y catastral)
* `Latitud` y `Longitud` (Coordenadas geográficas decimales WGS84)
* `Departamento`, `Provincia`, `Distrito` y `Centro Poblado`
* `Codigo Ubigeo` (Código territorial de 10 dígitos)
* `Tipo de zona` (Urbana, Rural)
* `M.S.N.M` (Metros sobre el nivel del mar)
* `Ubicacion de torre` (Outdoor, Indoor)
* `Clasificacion de torre` (Greenfield, Rooftop, Móvil)
* `Tipo de torre` (Autosoportada, Poste, Mástil, etc.)
* `Altura de torre (m)` y `Altura de edificio (m)`
* `Tipo de Mimetizado` y `Mimetizado`
* `Indicativo Trafico` (SI, NO)
* `Ultima Fecha de Tráfico registrado` (Formato DD/MM/YYYY)
* `Primera Fecha Puesta en Servicio` (Fecha PES)
* `Fecha de Baja de Site (Global)` y `Fecha Trunco`
* `Ran sharing` (Indicador de compartición de radiofrecuencia)
* `Propietario Resumen`, `Propietario [infra]` y `Propietario [piso]`
* `Flag renta` (Con renta, Sin renta)
* `Propietario [Servicio]`
* `Subtipo (EBC)`, `Medio Tx`, `Vendor Equipo`, `Tipo Gerencia`
* `Redirec. Trafico`
* `Codigo MTC` y `Alrededor de Penitenciario?`

### 4.2 Bloque 2 — Hoja 2 Excel / Archivo CSV: "Propietarios" (48 Atributos)
Detalla el régimen legal, contractual y de suministros energéticos del sitio:
* `Codigo Unico` (Clave de correlación relacional 1:1 con Bloque 1)
* `Indicativo Renta [infra]`, `Tipo de Adquisicion [infra]` y `Propietario [infra]`
* `Tipo plazo [infra]`, `Plazo Contrato [infra]`, `Tipo Moneda [infra]` y `Monto [infra]`
* `Fecha inicio [infra]`, `Fecha fin [infra]` y `Limite dias [infra]`
* `Tipo instalacion` (Piso Natural, Losa Edificio, etc.)
* `Indicativo Renta [piso]`, `Tipo de Adquisicion [piso]` y `Propietario [piso]`
* `Tipo plazo [piso]`, `Plazo Contrato [piso]`, `Tipo Moneda [piso]` y `Monto [piso]`
* `Fecha inicio [piso]`, `Fecha fin [piso]` y `Limite dias [piso]`
* Bloque de Subarrendamiento de Piso: Indicativo Renta, Tipo Adquisición, Propietario, Tipo Plazo, Plazo, Moneda, Monto, Fechas y Límite de días
* Bloque de Servidumbre de Paso: Tipo de Adquisición y Propietario
* Bloque de Suministro Eléctrico: Tipo Adquisición, Propietario, Empresa Distribuidora, Tarifa, N° Suministro/Medidor, Local Subestación, Potencia Contratada (kW)
* Bloque de Espacio Adicional: Indicativo Renta, Tipo Moneda, Monto, Fechas Inicio/Fin y Tipo de Plazo

---

## 5. Reglas de Negocio Funcionales

1. **`RN-GLO-002` (Autenticación y Sesión):** Solo usuarios con sesión corporativa activa y credenciales vigentes pueden solicitar la exportación de reportes.
2. **`RN-REP-003` y `RN-SIT-005` (Segregación por Perfil y Empresa):** Si el usuario pertenece a una contratista o empresa colaboradora, los reportes se restringen automáticamente a los sitios que le correspondan por asignación.
3. **`RN-SIT-078` (Permisos RBAC para Exportación):** El usuario debe contar con el permiso `Visualizar Codigo Unico` o `Exportar Codigo Unico`. De lo contrario, los botones de exportación no se despliegan en la pantalla.
4. **`RN-SIT-079` (Integridad y Correlación 1 a 1):** La Hoja 1 ("Resumen") y la Hoja 2 ("Propietarios") en Excel, así como los dos archivos CSV correspondientes, deben contener exactamente el mismo número de registros y en el mismo orden correlativo estricto, vinculados por `Codigo Unico`.
5. **`RN-SIT-080` (Alineación con Filtros en Pantalla):** El set de datos del reporte replica con absoluta fidelidad los filtros dinámicos activos en la grilla al momento de pulsar el botón de descarga.
6. **`RN-SIT-081` (Empaquetamiento Dual en Formato ZIP):** La opción de exportación CSV siempre debe empaquetar un archivo `.zip` que contiene exactamente los dos archivos homologados (`reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv`).
7. **`RN-SIT-082` (Continuidad y Rendimiento Operativo):** La generación de reportes no debe bloquear el navegador ni interrumpir la interacción del usuario.

---

## 6. Catálogo de Mensajes al Usuario

* `MSG-SIT-INF-001`: *"No se encontraron sitios que coincidan con los criterios de búsqueda seleccionados."* (Se muestra si se solicita exportar un conjunto vacío).
* `MSG-SIT-INF-002`: *"Se ha iniciado la generación del archivo solicitado. La descarga comenzará en breve."* (Toast informativo tras ordenar la exportación).
* `MSG-SIT-INF-008`: *"Descarga toda la data de codigos unicos en formato CSV en un archivo zip"* (Tooltip interactivo de la opción de descarga CSV).
* `MSG-SIT-ERR-009`: *"No cuenta con los permisos requeridos para ejecutar esta acción."* (Alerta ante intento de descarga no autorizada).
* `MSG-SIT-ERR-068`: *"Ocurrió un error al generar el archivo de reporte. Por favor, intente nuevamente o refine sus filtros de búsqueda."* (Alerta ante falla en el procesamiento de exportación).

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD)

### Escenario Funcional 1: Descarga de reporte Excel con filtros dinámicos
* **Dado que** el gestor aplica los filtros Tipo de Estación = "EBC" y Estado Global = "Activo", delimitando la grilla a 3,492 registros
* **Cuando** hace clic en el botón "EXCEL"
* **Entonces** el sistema despliega el Toast informativo `MSG-SIT-INF-002`
* **Y** descarga un archivo `.xlsx` estructurado en las hojas "Resumen" y "Propietarios", conteniendo exactamente los 3,492 sitios filtrados en orden determinístico y con correspondencia biunívoca fila por fila.

### Escenario Funcional 2: Descarga masiva de catálogo completo en CSV Comprimido (ZIP)
* **Dado que** el analista se encuentra en la grilla sin filtros aplicados (~17,920 sitios disponibles)
* **Cuando** abre el menú de opciones adicionales (`•••`), visualiza el tooltip `MSG-SIT-INF-008` y hace clic en "Descargar CSV"
* **Entonces** el sistema inicia la descarga del archivo `.zip`
* **Y** al descomprimirlo, contiene exactamente `reporte-codigos-unicos-resumen.csv` y `reporte-codigos-unicos-propietarios.csv` con los ~17,920 registros completos.

### Escenario Funcional 3: Intento de descarga sobre grilla sin resultados
* **Dado que** los filtros aplicados no devuelven ningún registro (0 resultados)
* **Cuando** el usuario presiona "EXCEL" o selecciona "Descargar CSV"
* **Entonces** el sistema no inicia descarga alguna y presenta el mensaje informativo `MSG-SIT-INF-001`.

---

## 8. Evidencias Visuales y Referencias

* **Grilla Principal con Botón EXCEL:** [`assets/descarga_reportes_codigos_unicos_1.png`](assets/descarga_reportes_codigos_unicos_1.png)
* **Menú Contextual con Tooltip de Descarga CSV:** [`assets/descarga_reportes_codigos_unicos_2.png`](assets/descarga_reportes_codigos_unicos_2.png)
* **Grilla Filtrada con Delimitación de Registros:** [`assets/descarga_reportes_codigos_unicos_3.png`](assets/descarga_reportes_codigos_unicos_3.png)
* **Libro Excel de Referencia:** [`assets/reporte-codigos-unicos-ejemplo.xlsx`](assets/reporte-codigos-unicos-ejemplo.xlsx)
* **Archivos CSV de Referencia:** [`assets/reporte-codigos-unicos-csv/`](assets/reporte-codigos-unicos-csv/)
