---
id: HU-SIT-061
title: Motor de Importación Masiva de B&S en 3 Pasos (Alta Masiva de Requerimientos EBC/HBTS por Plan, Edición Masiva y Preciarios)
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-043
  - HU-SIT-044
  - HU-SIT-063
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-004
  - RN-GLO-005
  - RN-SIT-005
  - RN-SIT-006
  - RN-SIT-019
  - RN-SIT-021
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-09  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-061`  
  *(✅ Dato Entregado — correspondiente al Motor de Carga y Operaciones Masivas de la Épica Madre `HL-SIT-003`: Gestión E2E de Búsqueda y Saneamiento de Sitios, catalogada en el macro-proceso `HL-140` como el canal batch transversal en 3 pasos para la incorporación masiva de requerimientos de alta, edición de proyectos y actualización de matrices tarifarias de contratos marco).*
- **Título de la Historia:** Motor de Importación Masiva de B&S en 3 Pasos (Alta Masiva de Requerimientos EBC/HBTS por Plan, Edición Masiva y Preciarios)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-IMPORTACION-MASIVA-BYS`, en las capturas de pantalla del asistente en 3 pasos de importación masiva y en los componentes frontend y endpoints del servicio de B&S).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Submódulo: `IMPORTADOR MASIVO` (`/searchsanitation/massive-import`) $\rightarrow$ Wizard interactivo de 3 pasos:  
  1. **Paso 1: Importar archivo:** Carga de archivo estructurado en formato `.csv` delimitado por comas (máximo 10 MB), selector desplegable de tipología operativa (8 casuísticas masivas), diálogo modal para descarga de 7 catálogos maestros de referencia y generador dinámico de plantillas base oficiales en Excel.  
  2. **Paso 2: Verificar y validar:** Interfaz de mapeo dinámico de columnas entre el archivo cargado y los atributos de negocio requeridos, motor de validación fila por fila contra catálogos y reglas de negocio, tabla de resultados preliminares con badges de estado (`OK` / `ERROR`), detalle de observaciones y botón de exportación a Excel.  
  3. **Paso 3: Confirmar e importar:** Resumen general de validación con badge de conteo de inconsistencias (`Cantidad de errores: N`), botón de confirmación de persistencia con tolerancia a fallos (procesamiento parcial exclusivo de filas sin error), conmutación de estado a inicial (`Por asignar`), generación de códigos correlativos de requerimiento de alta y exportador consolidado de resultados finales.  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):**  
  - Como **Planificador de Red / Gestor de Planificación**: Con rol habilitado en el sistema (`isRolePlanificador`), para cargar lotes masivos de requerimientos de alta estándar (Plan de Obras, Regulatorio y Reubicaciones tanto para variantes EBC como HBTS) y editar masivamente el proyecto asociado a requerimientos previamente creados.  
  - Como **Administrador de Sites Inventory / Gestor de Contratos y Renta**: Con permisos específicos de administración económica (`hasPermissionCrearValorRenta` o `hasPermissionEditarValorRenta`), para cargar o actualizar de forma masiva las tarifas y matrices de preciarios vinculadas a los Contratos Marco de torreras (`store-values-renta-contract-marco-bys`).  
  - Como **Auditor / Gestor de Calidad**: Para descargar reportes estructurados en Excel con la auditoría completa de consistencia, errores detectados y confirmación de filas procesadas.  
  *(✅ Roles y permisos verificados en el catálogo RBAC y en las reglas de segregación multi-tenant).*
- **Acción / Necesidad (Quiero):**  
  1. Acceder a la sección `IMPORTADOR MASIVO` desde el menú lateral de Búsqueda y Saneamiento y visualizar el asistente guiado de 3 pestañas correlativas (*Importar archivo*, *Verificar y validar*, *Confirmar e importar*).  
  2. En el **Paso 1 (Importar archivo)**:  
     - Seleccionar el archivo local en formato `.csv` delimitado por comas mediante el componente uploader con validación de tamaño (hasta 10 MB).  
     - Seleccionar la tipología en el selector `Tipo de importación` entre las 8 opciones permitidas: *Plan de Obra EBC*, *Plan de Obra HBTS*, *Reubicación EBC*, *Reubicación HBTS*, *Regulatorio EBC*, *Regulatorio HBTS*, *Valores renta (contrato marco)* y *Editar requerimiento de alta*.  
     - Pulsar el botón **`DESCARGAR CATÁLOGOS`** para desplegar el modal interactivo y descargar selectivamente cualquiera de los 7 catálogos maestros necesarios para preparar el archivo (*Motivo Reubicación*, *Frecuencias [Tecnología-Frecuencia]*, *Sub tipos EBC*, *Proveedor [Vendor] RF*, *Tipos Torre*, *Clasificación Torre*, *Proyectos*).  
     - Pulsar el botón **`DESCARGAR PLANTILLA BASE`** para obtener un libro Excel preconfigurado con las columnas y cabeceras exactas correspondientes a la tipología seleccionada.  
     - Pulsar el botón **`CONTINUAR`** para ejecutar el parseo y validación estructural del archivo, visualizando una notificación Toast de éxito (*"Procesado correctamente"*) y desbloqueando el avance al Paso 2.  
  3. En el **Paso 2 (Verificar y validar)**:  
     - Visualizar la grilla de selectores desplegables que mapean de forma automática (o editable manualmente) cada encabezado del CSV a los campos requeridos del modelo de datos de negocio.  
     - Pulsar el botón **`VALIDAR`** para que el backend evalúe fila a fila el cumplimiento de todas las reglas de negocio (subtipos válidos, unicidad de nombre de estación, coordenadas probables obligatorias, proveedores activos, tecnologías-frecuencias válidas sin duplicados, estados de sitios banda base y sitios a reubicar).  
     - Revisar la grilla de resultados con el estado de cada fila (`OK` en verde o `ERROR` en rojo) y la observación textual detallando los motivos de rechazo.  
     - Pulsar opcionalmente el botón **`EXPORTAR`** para descargar el libro Excel de control con el estado de la validación.  
  4. En el **Paso 3 (Confirmar e importar)**:  
     - Visualizar el resumen general de validación con el contador visual `Cantidad de errores: N` y la grilla paginada de resultados.  
     - Pulsar el botón **`CONFIRMAR E IMPORTAR`** para procesar la transacción de persistencia masiva tolerante a fallos, donde el sistema almacena exclusivamente las filas que superaron la validación (`has_errors == false`), asignando el estado inicial `Por asignar`, generando el código correlativo de requerimiento de alta (`REQ-ALTA-...`) y creando el registro de seguimiento inicial en B&S.  
     - Visualizar la notificación Toast (*"Archivo procesado con éxito."*) y pulsar el botón **`EXPORTAR`** para descargar el balance final de la ejecución masiva.  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Reemplazar la digitación manual unitaria de cientos de solicitudes de alta por un canal batch ágil, asistido y robusto, garantizando que los datos ingresados cumplan estrictamente los catálogos maestros de red y las normas de unicidad de nombres desde su concepción, asegurando la continuidad del despliegue masivo mediante el procesamiento parcial tolerante a fallos y facilitando la retroalimentación inmediata de errores a través de reportes Excel descargables.  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia representa el **Canal de Ingesta y Operación Masiva (Batch Processing)** del subdominio de Búsqueda y Saneamiento dentro de la Épica **`HL-SIT-003`**, complementando los formularios de registro individual (`HU-SIT-043` y `HU-SIT-044`) y el catálogo maestro de preciarios (`HU-SIT-063`):  
  1. **Asistente Guiado en 3 Pasos (Wizard UX):**  
     Para garantizar la integridad transaccional y evitar que datos erróneos ingresen al sistema, la importación masiva no se ejecuta en un solo paso ciego, sino a través de un ciclo estructurado de tres fases claramente delimitadas: **1) Carga y descarga de plantillas/catálogos**, **2) Mapeo dinámico y validación de reglas de negocio en servidor**, y **3) Confirmación, persistencia parcial y exportación de auditoría**.  
  2. **Las 8 Casuísticas Operativas Homologadas:**  
     El importador centraliza en un único punto de entrada las siguientes variantes de negocio:  
     - *Plan de Obra EBC:* Alta de estaciones base celulares macro tradicionales con subtipo de estación y vendor RF.  
     - *Plan de Obra HBTS:* Alta de micro-celdas o hotzones con asociación condicional a un Código Único Banda Base activo.  
     - *Reubicación EBC:* Solicitud de traslado de estación macro originada por una Baja R, exigiendo Código Único Anterior activo, motivo y argumento de reubicación.  
     - *Reubicación HBTS:* Solicitud de traslado de micro-celda, requiriendo Código Anterior activo, Código Banda Base y justificación de traslado.  
     - *Regulatorio EBC:* Solicitudes derivadas de mandatos u obligaciones normativas del MTC / OSIPTEL para macro-sitios.  
     - *Regulatorio HBTS:* Solicitudes regulatorias para micro-sitios o hotzones.  
     - *Valores renta (contrato marco):* Carga masiva o actualización de matrices de precios de renta predial por empresa torrera, tipo y altura de torre.  
     - *Editar requerimiento de alta:* Actualización masiva del nombre de proyecto sobre solicitudes de requerimiento de alta preexistentes en B&S.  
  3. **Tolerancia a Fallos y Procesamiento Parcial Aislado (`RN-SIT-035`):**  
     A diferencia de los procesos transaccionales que descartan todo el lote ante un solo error (rollback total), este motor aplica el principio de tolerancia a fallos: las filas con estado `OK` son persistidas exitosamente en la base de datos, mientras que las filas marcadas con estado `ERROR` se omiten y se consolidan en el reporte exportable para su subsanación por el usuario.  
  4. **Vinculación con el Flujo de Procesos Oficial:**  
     El procedimiento operativo y técnico de este asistente está modelado en el diagrama de proceso oficial [`02_contexto/flujos/sites_inventory/importacion_masiva_busqueda_saneamiento.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_busqueda_saneamiento.md) (`FLUJO-SIT-IMPORTACION-MASIVA-BYS`) y articulado con el macro-flujo [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`).

- **Paso previo en la operación (✅ Entregado):**  
  El Planificador de Red ingresa a la plataforma tras definir el plan de expansión o contingencia de red, descarga los catálogos maestros actualizados y la plantilla base correspondiente desde el Paso 1, y confecciona el archivo `.csv` con los candidatos a importar respetando los formatos delimitados por comas.

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez finalizada la importación exitosa:  
  - Los requerimientos de alta generados quedan registrados en la bandeja general de Requerimientos de Alta (`HU-SIT-045`) en estado inicial **`Por asignar`**, listos para que el Gestor de Despliegue proceda con la **Recepción y Designación** (`HU-SIT-046`), asigne la Empresa Colaboradora (Torrero/Contratista) y genere el Código de Seguimiento.  
  - En el caso de Preciarios de Contrato Marco, las tarifas quedan persistidas y disponibles inmediatamente para el cálculo automatizado de alquileres en la fase de Gestión Administrativa / Renta (`HU-SIT-052`).

- **Premisa de Estado Operativo:**  
  - Todo nuevo requerimiento de alta creado mediante este motor nace estrictamente en estado **`Por asignar`** (`id_estado_reqalta = 1`), con fecha/hora de creación automática y asociado al identificador del usuario autenticado que ejecutó la carga (`RN-GLO-004`).  
  - En tipologías de **Reubicación**, el Código Único Anterior referenciado debe encontrarse obligatoriamente en estado **`Activo`** (`estado_sitio = 1`) en el inventario general; si se encuentra inactivo, la fila se rechaza con error bloqueante.  
  - En tipologías **HBTS**, si se suministra un Código Único Banda Base, este debe encontrarse en estado **`Activo`** (`estado_sitio = 1`) en el inventario; si se encuentra inactivo, la fila se rechaza.  
  - El nombre de estación propuesto debe ser rigurosamente unívoco a nivel nacional: no debe existir previamente en solicitudes de B&S ni en el inventario activo de Códigos Únicos (`RN-SIT-006`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera de Navegación (Tabs Wizard)** | Pestañas de navegación guiada (`Tabs`) | **Sí** | Despliega los 3 pasos: *1. Importar archivo*, *2. Verificar y validar*, *3. Confirmar e importar*. Los pasos 2 y 3 permanecen deshabilitados (bloqueados con icono de candado) hasta procesar exitosamente un archivo en el Paso 1. | ✅ Dato entregado. |
| **Archivo (.csv)** | Input selector de archivo (`Uploader`) con tooltip informativo | **Sí** | Permite seleccionar el archivo estructurado. Valida extensión `.csv` y tamaño máximo de hasta 10 MB (10,048 KB). Incluye tooltip explicativo: *"El formato debe ser .csv delimitado por comas."* | ✅ Dato entregado. |
| **Tipo de importación** | Selector desplegable (`Select`) | **Sí** | Muestra las 8 casuísticas homologadas: *Plan de Obra EBC*, *Plan de Obra HBTS*, *Reubicación EBC*, *Reubicación HBTS*, *Regulatorio EBC*, *Regulatorio HBTS*, *Valores renta (contrato marco)* y *Editar requerimiento de alta*. Aplica filtrado reactivo según roles/permisos del usuario autenticado (`RN-SIT-005`). | ✅ Dato entregado. |
| **Botón DESCARGAR CATÁLOGOS** | Botón Secundario de Acción | No | Despliega la ventana modal interactiva con la grilla de los 7 catálogos oficiales del sistema para su descarga en formato Excel. | ✅ Dato entregado. |
| **Modal Catálogos: Motivo Reubicación** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial con los motivos vigentes para reubicación de sitios. | ✅ Dato entregado. |
| **Modal Catálogos: Frecuencias** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de combinaciones válidas de Tecnología - Frecuencia (ej: `4G - 700MHz`, `3G - 850MHz`). | ✅ Dato entregado. |
| **Modal Catálogos: Sub tipos EBC** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de subtipos de estación celular (ej: `EBC GREENFIELD`, `EBC ROOFTOP`). | ✅ Dato entregado. |
| **Modal Catálogos: Proveedor RF** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de razones sociales de empresas homologadas como Vendors de equipamiento de radiofrecuencia (tipo 2). | ✅ Dato entregado. |
| **Modal Catálogos: Tipos Torre** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de tipos estructurales de torre (ej: `Autosoportada`, `Monopolo`, `Venteada`). | ✅ Dato entregado. |
| **Modal Catálogos: Clasificación Torre** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de clasificaciones de torre (`GREENFIELD`, `ROOFTOP`). | ✅ Dato entregado. |
| **Modal Catálogos: Proyectos** | Fila en tabla modal con botón de descarga | No | Descarga catálogo oficial de nombres de proyectos vigentes de B&S. | ✅ Dato entregado. |
| **Botón DESCARGAR PLANTILLA BASE** | Botón Secundario de Acción | No | Genera y descarga dinámicamente un libro Excel con la estructura exacta de cabeceras requeridas según la opción seleccionada en `Tipo de importación`. Si no hay tipo seleccionado, emite Toast de advertencia. | ✅ Dato entregado. |
| **Botón CONTINUAR (Paso 1)** | Botón Primario (`Submit`) | **Sí** | Envía el archivo y la tipología seleccionada al servicio de parseo y verificación preliminar. Si es válido, emite Toast de éxito (*"Procesado correctamente"*), almacena las filas en memoria y transiciona la vista al Paso 2. | ✅ Dato entregado. |
| **Mapeo: Columna Sub Tipo** | Selector desplegable dinámico (`Select`) | **Condicional** | Mapea la columna del archivo que contiene el subtipo de estación. Obligatorio para variantes `EBC`. Se auto-asigna por defecto con la primera columna de la plantilla. | ✅ Dato entregado. |
| **Mapeo: Columna Nombre de estación** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con el nombre propuesto de la estación. Obligatorio en todas las variantes de alta masiva. | ✅ Dato entregado. |
| **Mapeo: Columna Latitud probable** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con la coordenada decimal de latitud. Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Longitud probable** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con la coordenada decimal de longitud. Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Altura ideal** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con la altura ideal estimada de la torre (en metros). Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Radio** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con el radio de búsqueda de cobertura (en metros). Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Proveedor RF** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con la razón social del proveedor de equipamiento RF. Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Frecuencias** | Selector desplegable dinámico (`Select`) | **Sí** | Mapea la columna con la lista separada por comas de tuplas Tecnología-Frecuencia. Obligatorio en altas masivas. | ✅ Dato entregado. |
| **Mapeo: Columna Cód. Banda Base** | Selector desplegable dinámico (`Select`) | **Condicional** | Mapea la columna con el Código Único de la estación base donante. Presente y condicional en variantes `HBTS`. | ✅ Dato entregado. |
| **Mapeo: Columna Cód. Anterior** | Selector desplegable dinámico (`Select`) | **Condicional** | Mapea la columna con el Código Único del sitio origen a reubicar. Obligatorio en variantes de `Reubicación`. | ✅ Dato entregado. |
| **Mapeo: Columna Motivo Reubicación** | Selector desplegable dinámico (`Select`) | **Condicional** | Mapea la columna con el motivo del traslado (debe coincidir con catálogo). Obligatorio en variantes de `Reubicación`. | ✅ Dato entregado. |
| **Mapeo: Columna Argumento Reubicación**| Selector desplegable dinámico (`Select`) | **Condicional** | Mapea la columna con el texto de justificación técnica y operativa de la reubicación. Obligatorio en `Reubicación`. | ✅ Dato entregado. |
| **Mapeo: Columnas Preciarios Contrato** | Conjunto de 8 selectores desplegables | **Condicional** | Mapea: `Id`, `Id Contrato Marco`, `Clasificación Torre`, `Tipo Torre`, `Descripción`, `Altura Máxima`, `Altura Mínima` y `Monto Total`. Obligatorio en tipología de Valores de Renta. | ✅ Dato entregado. |
| **Mapeo: Columnas Edición Req. Alta** | Conjunto de 2 selectores desplegables | **Condicional** | Mapea: `Código Req. Alta` y `Nombre Proyecto`. Obligatorio en tipología de edición masiva de requerimientos. | ✅ Dato entregado. |
| **Botón VALIDAR (Paso 2)** | Botón de Acción Primario | **Sí** | Invoca al servicio backend de validación fila por fila. Procesa todas las reglas de negocio y carga los resultados en la grilla. | ✅ Dato entregado. |
| **Botón EXPORTAR (Paso 2)** | Botón Secundario de Acción | No | Descarga en formato Excel el reporte preliminar de la validación conteniendo el estado de cada fila y sus observaciones. | ✅ Dato entregado. |
| **Badge Resumen de Inconsistencias** | Chip informativo destacado | **Sí** | Muestra en color rojo destacado la etiqueta `Cantidad de errores: N` con la sumatoria de filas con inconsistencias detectadas. Si no hay errores, se muestra en color neutro/verde. | ✅ Dato entregado. |
| **Grilla: Columna Estado** | Columna en tabla de resultados | **Sí** | Renderiza un Chip/Badge centrado con el valor `OK` (color verde si la fila superó todas las reglas) o `ERROR` (color rojo si presenta al menos una inconsistencia). | ✅ Dato entregado. |
| **Grilla: Columna Observación** | Columna en tabla de resultados | **Sí** | Despliega la cadena de texto con el consolidado de observaciones o errores detectados por campo en esa fila específica, separados por comas. | ✅ Dato entregado. |
| **Paginación de Resultados** | Barra interactiva de paginación | **Sí** | Permite navegar los resultados por bloques de 10 registros por página, con botones de avance/retroceso y texto descriptivo `Página X de Y (Total: N)`. | ✅ Dato entregado. |
| **Botón CONFIRMAR E IMPORTAR (Paso 3)**| Botón Primario de Persistencia | **Sí** | Dispara la transacción en backend para persistir de forma tolerante a fallos únicamente las filas válidas (`has_errors == false`), creando los requerimientos en estado `Por asignar` o aplicando las actualizaciones. | ✅ Dato entregado. |
| **Botón EXPORTAR (Paso 3)** | Botón Secundario de Acción | No | Descarga el libro Excel final con la auditoría de ejecución masiva y el estado final resultante de cada fila procesada. | ⚠️ El funcional debe confirmar si este archivo final debe incluir los códigos correlativos generados para las filas exitosas. |

> 🚫 **Fuera de Alcance para esta HU:**  
> - No comprende la creación individual asistida de Requerimientos de Alta mediante formulario manual (cubierta en `HU-SIT-043` y `HU-SIT-044`).  
> - No incluye la recepción y designación del requerimiento a Torrero/Contratista ni la generación del Código de Seguimiento (cubierta en `HU-SIT-046`).  
> - No comprende la importación masiva de inventario de celdas y frecuencias operativas de red móvil (cubierta en `HU-SIT-014`).  
> - No comprende la importación masiva de atributos sobre Códigos Únicos preexistentes del inventario general (cubierta en `FLUJO-SIT-IMPORTACION-MASIVA`).  
> - No incluye la subida física de documentos adjuntos pesados (presentaciones `.pptx` o estudios `.pdf`) por lote en este importador; dichos archivos se gestionan de forma complementaria en las etapas correspondientes del expediente.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-005`** | **Permisos de Acceso y Segregación RBAC** | El acceso a la vista de importación masiva está reservado a usuarios con rol `Planificador` o `Administrador` (`isRolePlanificador`). El selector de tipo de importación oculta dinámicamente opciones no autorizadas (ej. *Valores renta* solo si posee permisos de renta). | ✅ Validado en código y catálogo RBAC. |
| **`RN-SIT-006`** | **Unicidad Absoluta de Nombre de Estación** | El nombre de estación ingresado en el archivo no debe coincidir con ningún requerimiento de alta existente en B&S (como nombre planning o nombre de estación) ni con ningún Código Único registrado en el inventario general. Si coincide, la fila se marca con `ERROR`: *"Nombre de estacion: El nombre estación ya se encuentra registrado."* | ✅ Validado. |
| **`RN-SIT-019`** | **Nomenclatura y Estado Inicial de Requerimiento** | Toda fila válida de alta genera automáticamente un código de requerimiento correlativo con la estructura `REQ-ALTA-[PLAN\|REUB\|REG]-YYYY&MM-ID` y se inicializa estrictamente en estado **`Por asignar`** (`id_estado_reqalta = 1`) en el detalle de seguimiento. | ✅ Validado. |
| **`RN-SIT-021`** | **Validación de Preciarios de Contrato Marco** | Para la tipología de Valores de Renta, el ID de Contrato Marco debe existir en el catálogo, la clasificación y tipo de torre deben coincidir con catálogos oficiales, las alturas mínima y máxima deben ser numéricas coherentes ($h_{min} \le h_{max}$) y el monto total debe ser mayor a cero. | ✅ Validado. |
| **`RN-SIT-032`** | **Validación de Códigos Únicos y Estados Activos** | En tipologías de **Reubicación**, el Código Único Anterior debe existir y mantener `estado_sitio = 1 (Activo)`. Si está inactivo, emite: *"No se puede crear Req.Alta a partir de un sitio inactivo."* En tipologías **HBTS**, si se envía Código Banda Base, debe existir y mantener `estado_sitio = 1 (Activo)`; si está inactivo, emite: *"No se puede crear Req.Alta con un Codigo de Banda Base inactivo."* | ✅ Validado. |
| **`RN-SIT-033`** | **Validación Estricta contra Catálogos Maestros** | Los valores de texto del archivo deben coincidir exactamente con los catálogos oficiales: subtipo de estación (`SubTipo de estacion: Valor no permitido`), proveedor RF (`Proveedor: Valor no permitido [no es un proveedor]`), motivo de reubicación (`Motivo de reubicacion: Valor no permitido`) y proyecto B&S. | ✅ Validado. |
| **`RN-SIT-034`** | **Validación de Formato y Duplicidad de Frecuencias** | La columna frecuencias debe contener una lista separada por comas de tuplas válidas `Tecnología-Frecuencia`. Cada tecnología y frecuencia debe existir en sus respectivos catálogos y combinaciones maestras. Si una misma combinación se repite en la misma fila, se rechaza con: *"Frecuencia duplicada: {tecnologia}-{frecuencia}"*. | ✅ Validado. |
| **`RN-SIT-035`** | **Tolerancia a Fallos y Procesamiento Parcial** | En el Paso 3, al presionar `CONFIRMAR E IMPORTAR`, el sistema procesa transaccionalmente únicamente las filas con `has_errors == false`. Las filas con inconsistencias se omiten sin interrumpir la persistencia del lote y se reflejan en el reporte exportable. | ✅ Validado. |
| **`RN-SIT-036`** | **Auditoría Transaccional e Histórica de Carga** | Cada registro creado por el motor asocia de forma atómica el identificador del usuario autenticado que ejecutó la carga, fecha/hora de persistencia y vincula las frecuencias asociadas y el primer registro de seguimiento. | ✅ Validado. |
| **`RN-GLO-001`** | **Restricciones de Archivo de Importación** | El archivo debe poseer extensión `.csv` delimitado por comas, codificación UTF-8 y un peso máximo de 10 MB (10,048 KB). Si supera el tamaño o no tiene extensión válida, el sistema bloquea el procesamiento en el Paso 1. | ✅ Validado. |
| **`RN-GLO-004`** | **Trazabilidad y No Repudio** | El microservicio captura el ID del usuario desde el token JWT de sesión para el campo de creación de requerimiento y seguimiento. | ✅ Validado. |
| **`RN-GLO-005`** | **Procesamiento de Cargas Masivas** | La interfaz gestiona estados de carga asíncrona mediante spinners e indicadores en botones para prevenir dobles envíos durante el parseo, la validación y la persistencia en base de datos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes de Éxito:**
  - `MSG-SIT-SUC-011`: *"Archivo procesado con éxito."*  
    *Contexto:* Toast verde desplegado al concluir la validación en Paso 2 y al finalizar la persistencia masiva en Paso 3.
  - `MSG-SIT-SUC-003`: *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*  
    *Contexto:* Notificación de confirmación de balance final de registros importados en el lote.
  - Toast informativo Paso 1: *"Procesado correctamente"*  
    *Contexto:* Notificación tras enviar el archivo CSV en el Paso 1 y superar la verificación preliminar de estructura.
- **Mensaje de Confirmación (Modal / Acción):**
  - `MSG-SIT-CNF-002`: *"¿Está seguro de que desea iniciar la importación masiva? Se procesarán únicamente los registros sin errores."*  
    *Contexto:* Diálogo de confirmación previo a la persistencia definitiva de las filas válidas en el Paso 3.
- **Mensajes de Error y Bloqueo:**
  - `MSG-SIT-ERR-007`: *"El nombre de estación o código único ya se encuentra registrado en el inventario."*  
    *Contexto:* Error en grilla si el nombre propuesto ya existe en requerimientos B&S o Códigos Únicos.
  - `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catálogo, por favor verifique: {valor_invalido}."*  
    *Contexto:* Discrepancia contra catálogos maestros de subtipos, proveedores, motivos o proyectos.
  - `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*  
    *Contexto:* Fila con celdas vacías en campos mandatorios (nombre de estación, latitud, longitud, radio, altura).
  - `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo CSV (.csv)."*  
    *Contexto:* Intento de subir un archivo con formato distinto a `.csv`.
  - `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*  
    *Contexto:* Archivo CSV sin filas de datos o cabeceras corruptas.
  - Errores específicos observados en grilla:
    - *"SubTipo de estacion: Valor no permitido (vacio)"* o *"SubTipo de estacion: Valor no permitido: {valor}"*
    - *"Nombre de estacion: Valor no permitido (vacio)"*
    - *"Latitud: Valor no permitido (vacio)"*
    - *"Longitud: Valor no permitido (vacio)"*
    - *"Altura: Valor no permitido (vacio)"*
    - *"Radio: Valor no permitido (vacio)"*
    - *"Proveedor: Valor no permitido (vacio)"* o *"Proveedor: Valor no permitido (no es un proveedor)"*
    - *"Frecuencia: Valor no permitido (vacio)"* o *"Frecuencia duplicada: {tecnologia}-{frecuencia}"*
    - *"Combinación de tecnología y frecuencia no válida"*
    - *"No se puede crear Req.Alta con un Codigo de Banda Base inactivo."*
    - *"No se puede crear Req.Alta a partir de un sitio inactivo."*
    - *"Código único (Anterior): Valor no permitido (vacio)"*
    - *"Motivo de reubicacion: Valor no permitido"* o *(vacio)*
    - *"Argumento de reubicacion: Valor no permitido (vacio)"*
- ⚠️ **Mensajes sugeridos faltantes:**
  - `MSG-SIT-ERR-045`: *"Debe seleccionar el tipo de importación antes de descargar la plantilla base."*  
    *Contexto:* Alerta cuando el usuario hace clic en "Descargar plantilla base" sin haber seleccionado una opción en el dropdown.
  - `MSG-SIT-ERR-046`: *"Usted no tiene permisos para ver esta sección."*  
    *Contexto:* Pantalla de acceso denegado si el usuario autenticado no cuenta con el rol de Planificador o Administrador de B&S.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Paso 1 - Importar Archivo
* **Archivo local:** [`assets/vista_paso_1_importacion_masiva_busqueda_saneamiento.PNG`](assets/vista_paso_1_importacion_masiva_busqueda_saneamiento.PNG)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la pantalla inicial del asistente de importación masiva (`Importador masivo - Actualización masiva`) con la cabecera de pestañas (`Importar archivo`, `Verificar y validar [bloqueada]`, `Confirmar e importar [bloqueada]`). Contiene el selector de archivo con tooltip explicativo (`Archivo (.csv)`), el selector desplegable `Tipo de importación` y los tres botones de pie: **`DESCARGAR CATÁLOGOS`**, **`DESCARGAR PLANTILLA BASE`** y **`CONTINUAR`** (botón de submit primario).  
* **Comportamiento esperado en el nuevo sistema:** Mantener la misma interfaz limpia y reactiva con Material Tailwind / Angular 17+, implementando feedback inmediato de carga y bloqueo contextual de pestañas posteriores hasta validar el archivo.

### Referencia Visual 02: Paso 2 - Verificar y Validar (Mapeo de Columnas)
* **Archivo local:** [`assets/vista_paso_2_importacion_masiva_busqueda_saneamiento.PNG`](assets/vista_paso_2_importacion_masiva_busqueda_saneamiento.PNG)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la interfaz de verificación y mapeo dinámico de columnas tras haber cargado un archivo CSV para la tipología `Plan de Obra EBC`. Despliega los controles desplegables para asociar las columnas del archivo a los atributos de negocio: `Columna Estación Tipo Subtipo` (mapeada a *Sub Tipo*), `Columna Estación Nombre` (mapeada a *Nombre de estación*), `Columna latitud` (*Latitud probable*), `Columna longitud` (*Longitud probable*), `Columna altura` (*Altura ideal*), `Columna radio` (*Radio*), `Columna proveedor` (*Proveedor [Vendor] de Equipamiento RF*) y `Columna frecuencias` (*Frecuencias*). Cuenta con los botones de acción inferior **`VALIDAR`** (botón morado primario) y **`EXPORTAR`** (botón secundario de descarga Excel).  
* **Comportamiento esperado en el nuevo sistema:** Pre-seleccionar automáticamente las columnas que coincidan con la plantilla base oficial y permitir al usuario reasignar o corregir las columnas antes de lanzar la validación.

### Referencia Visual 03: Paso 3 - Confirmar e Importar (Tabla de Resultados y Errores)
* **Archivo local:** [`assets/vista_paso_3_importacion_masiva_busqueda_saneamiento.PNG`](assets/vista_paso_3_importacion_masiva_busqueda_saneamiento.PNG)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el resultado tras la ejecución de la validación: en la parte superior se ubica el botón primario **`CONFIRMAR E IMPORTAR`** y el botón secundario **`EXPORTAR`**. Debajo se despliega el resumen de errores con el badge `Cantidad de errores: 1` y la tabla paginada de resultados compuesta por dos columnas: `Estado` (con Chip rojo `ERROR`) y `Observación` (conteniendo la cadena detallada: *"SubTipo de estacion: Valor no permitido (vacio), Nombre de estacion: El nombre estación ya se encuentra registrado., Latitud: Valor no permitido (vacio), Longitud: Valor no perm..."*), acompañada del control de paginación (*Página 1 de 1 de un total de 1*).  
* **Comportamiento esperado en el nuevo sistema:** Permitir la persistencia parcial de los registros válidos al pulsar `CONFIRMAR E IMPORTAR` (omitiendo las filas con error) o permitir al usuario exportar el balance en Excel para corregir los datos y reintentar.

---

## 7. Referencias Documentales y Trazabilidad

- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_busqueda_saneamiento.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_busqueda_saneamiento.md) (`FLUJO-SIT-IMPORTACION-MASIVA-BYS`)  
- **Macro-flujo Oficial del Dominio:** [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)  
- **Ficha Maestra de Descomposición de Épica:** Ficha oficial de descomposición de la Épica Madre `HL-SIT-003` (Búsqueda y Saneamiento) en 21 Historias Hijas (`HU-SIT-043` a `HU-SIT-063`).  
- **Matriz de Procesos y Operaciones por Dominio:** `02_contexto/matrices/matriz_sites_inventory.csv` (Fila 61: `HU-SIT-061`, prioridad Alta, complejidad Media).  
- **Catálogo Oficial de Reglas de Negocio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-005`, `RN-SIT-006`, `RN-SIT-019`, `RN-SIT-021`, `RN-SIT-032` a `RN-SIT-036`) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md) (`RN-GLO-001`, `RN-GLO-002`, `RN-GLO-004`, `RN-GLO-005`).  
- **Glosario Oficial del Dominio:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (Términos de B&S, Códigos Únicos, Contratos Marco y Catálogo Oficial de Mensajes).  
- **Historias de Usuario Vinculadas / Requisitos Previos:**  
  - `HU-SIT-043`: Creación Individual de Req. Alta Estándar (Plan Obras, Regulatorio y Easy Macros).  
  - `HU-SIT-044`: Creación Individual de Req. Alta por Reubicación con Vinculación de Sitio Anterior.  
  - `HU-SIT-045`: Bandeja de Gestión de Requerimientos de Alta (destino donde se listan los requerimientos generados masivamente).  
  - `HU-SIT-063`: Mantenimiento de Catálogos Maestros de B&S (Proyectos B&S, Contratos Marco y Preciarios).  

