---
id: HU-SIT-005
title: Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos
epic: Operaciones Masivas y Actualización en Lote de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-002
  - HU-SIT-004
applicable_business_rules:
  - RN-SIT-032
  - RN-SIT-033
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Plan de Obras)  
> **Fecha de Traspaso:** 2026-09-17  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su borrador o verificada en la evidencia técnica de pantalla.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, supuestos operativos o inconsistencias que el analista funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-005`  
  *(✅ Asignado correlativo consecutivo libre en el dominio `sites_inventory` tras `HU-SIT-001` a `HU-SIT-004`).*
- **Título de la Historia:** Motor de Importación y Actualización Masiva de Atributos de Códigos Únicos en 3 Pasos  
  *(✅ Título formal homologado según alcance operativo).*
- **Sistema Origen (Legacy):** Sites Inventory / GESOSIS (`plandeobras.com`).  
  *(✅ Identificado en la ruta funcional y evidencias).*
- **Módulo Funcional:** Códigos Únicos > Submódulo "IMPORTADOR MASIVO".  
  *(✅ Módulo verificado en árbol de navegación).*
- **Rol de Usuario (Como):** Usuario autenticado con rol `Administrador`, `Operaciones` o `Implementador` autorizado para la importación y actualización masiva de atributos de inventario en lote.  
  *(✅ Perfiles de `permisos_perfiles.md` autorizados para actualización en lote de datos maestros).*
- **Acción / Necesidad (Quiero):** Cargar un archivo estructurado en Excel (`.xlsx`) o CSV (`.csv`) con múltiples Códigos Únicos y sus atributos técnicos, validar su consistencia mediante un asistente guiado de 3 pasos (Wizard) y ejecutar la actualización en lote de los registros conformes.  
  *(✅ Enunciado operativo validado).*
- **Valor / Beneficio (Para):** Actualizar masivamente el inventario de sitios en minutos, evitar la edición manual registro a registro en los formularios individuales, mitigar el error humano y garantizar la consistencia estricta contra los catálogos oficiales descargables.  
  *(✅ Beneficio de eficiencia y calidad de datos confirmado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En la gestión de inventario de infraestructura móvil, las campañas de regularización técnica (ej: adecuación de estructuras de torres, cambio de titularidad de predios, sincronización de fechas de tráfico o actualización de tipos de inspección) demandan actualizar cientos de sitios en simultáneo. Realizar estas modificaciones de forma individual a través de la ficha de edición por Código Único genera cuellos de botella operativos y alta propensión a inconsistencias tipográficas. El motor de importación masiva resuelve esta problemática al estructurar un flujo guiado en 3 etapas que pre-valida el contenido del archivo contra los catálogos y la base de inventario antes de aplicar cualquier persistencia.

- **Paso previo en la operación (Ruta de Acceso) (✅ Entregado):**  
  1. El usuario autenticado ingresa a la plataforma Sites Inventory.
  2. En el menú lateral de navegación, despliega la opción principal **"CÓDIGO UNICOS"**.
  3. Selecciona el submenú **"IMPORTADOR MASIVO"**, accediendo a la vista *"Importador masivo - Actualizacion masiva de datos"*.
  4. La interfaz presenta un asistente secuencial de tres pestañas:
     - Paso 1: **"Importar archivo"** (icono de nube de subida).
     - Paso 2: **"Verificar y validar"** (icono de documento/lista).
     - Paso 3: **"Confirmar e iniciar importación"** (icono de confirmación).

- **Flujo Secuencial en Tres Pasos (Wizard) (✅ Entregado):**

  ### Paso 1: "Importar archivo"
  - El usuario debe seleccionar en el campo selector desplegable **"¿Qué vas a actualizar?"** la entidad o atributo objetivo entre 24 casuísticas oficiales:
    1. Fecha de baja de sitio
    2. Estado y operatividad global
    3. Código anterior y reubicado
    4. Última fecha de tráfico
    5. Leyenda de ubicación
    6. Leyenda de torre *(Caso testigo documentado)*
    7. Leyenda de estación
    8. Fecha de master plan
    9. RAN sharing
    10. Registro de actividades
    11. Propietario de servicio
    12. Medio TX
    13. Propietario de infraestructura con renta
    14. Propietario de infraestructura sin renta
    15. Propietario de piso con renta
    16. Propietario de piso sin renta
    17. Propietario de piso subarrendamiento con renta
    18. Propietario de piso subarrendamiento sin renta
    19. Propietario de servidumbre de paso
    20. Propietario de suministro eléctrico
    21. Propietario de espacio adicional con renta
    22. Propietario de espacio adicional sin renta
    23. Alrededor penitenciarios
    24. Nombre de estación
  - Controles disponibles:
    - Botón **"DESCARGAR CATALOGOS"**: Descarga un archivo Excel con las listas de valores válidos correspondientes a la opción seleccionada.
    - Botón **"DESCARGAR PLANTILLA BASE"**: Descarga la plantilla oficial en Excel (`.xlsx`) con las cabeceras predefinidas y formateadas para la opción elegida.
    - Control de carga **"Archivo (csv)"**: Permite seleccionar un archivo local con extensión `.xlsx` o `.csv`.
    - Botón de avance **"CONTINUAR"**: Valida la presencia del archivo y la entidad, procesa la estructura tabular preliminar y traslada la navegación al Paso 2.

  ### Paso 2: "Verificar y validar"
  - Al ingresar, el sistema emite una notificación toast: *"Archivo procesado."* (`MSG-SIT-INF-005`).
  - **Mapeo Dinámico de Columnas:** El sistema detecta las columnas presentes en el archivo y las expone en selectores independientes con opción de deselección rápida (`x`), permitiendo omitir columnas de forma voluntaria. Para el caso testigo **"Leyenda de torre"**, las columnas reconocidas son:
    1. Columna Codigo Único *(Obligatoria e ineludible)*
    2. Columna ubicación de torre
    3. Columna clasificacion de torre
    4. Columna tipo de torre
    5. Columna altura de torre
    6. Columna altura de edificio
    7. Columna mimetizado tipo
    8. Columna mimetizado
    9. Columna tipo inspección
    10. Columna fecha inspección
  - Acciones:
    - Botón primario **"VERIFICAR Y VALIDAR"**: Dispara la validación fila a fila contra el inventario y catálogos maestros.
    - Botón secundario **"EXPORTAR"**: Permite descargar en formato Excel la grilla de validación con sus observaciones detalladas.
  - Grilla de Resultados de Validación:
    - Indicador de resumen: *"Tabla de resultados: Cantidad de errores: [N]"* (`MSG-SIT-INF-006`), desplegado con badge rojo destacado.
    - Columnas de la tabla:
      1. `Codigo Unico` (ej: `LI07395`, `JU00859`, `LI07394`, `PI00901`).
      2. `Estado`: Badge semántico con valores `OK` (verde) o `ERROR` (rojo).
      3. `Observación`: Detalle explicativo de la inconsistencia en filas con `ERROR`; vacío en filas con `OK`.
    - Casuísticas de error validadas en pantalla:
      * *Discrepancia de catálogo:* `"Ubicación de torre - El valor no coincide con nuestro catalogo, por favor verifique: INDOR"` (`MSG-SIT-ERR-015`).
      * *Inexistencia o exclusión:* `"No se pudo procesar ya que no existe o pertenece a BYS"` (`MSG-SIT-ERR-014`).
      * *Campo requerido vacío:* `"Tipo inspección - Este campo es obligatorio"` (`MSG-SIT-ERR-016`).
    - Paginador integrado: *"Página X de Y - de un total de N"*.

  ### Paso 3: "Confirmar e iniciar importación"
  - Se activa al concluir la validación del Paso 2.
  - Botón primario: **"CONFIRMAR Y COMENZAR IMPORTACIÓN"**, el cual despliega modal de confirmación (`MSG-SIT-CNF-002`).
  - Botón secundario: **"EXPORTAR"** para descargar el informe final de ejecución.
  - **Regla de Procesamiento Parcial Seguro:** Únicamente se actualizan los registros cuyo estado en el Paso 2 haya sido `OK`. Las filas marcadas como `ERROR` se omiten automáticamente sin abortar las filas válidas (`RN-SIT-035`).
  - Grilla post-ejecución: Despliega el estado definitivo:
    * Registros válidos: Badge verde con texto `ACTUALIZADO CORRECTAMENTE`.
    * Registros con error: Badge rojo con texto `ERROR`, conservando la observación técnica.

- **Paso posterior en la operación y trazabilidad (✅ Entregado):**  
  1. El gestor navega a la búsqueda general de Códigos Únicos (`/uniquecodes`) y busca uno de los códigos actualizados (ej: `LI07395`).
  2. Ingresa a **"Editar Código"** > pestaña **"Torre"** y verifica que los atributos actualizados (ej: Ubicación = `OUTDOOR`, Clasificación = `GREENFIELD`, Tipo = `Autosoportada`, Altura = `12.00 m`) se reflejan de forma idéntica a lo importado.
  3. Ingresa a **"Ver Log de Código"** (`/uniquecodes/logdetails/{codigo}`) y audita el historial transaccional, constatando fecha, hora, usuario en sesión y el origen explícito etiquetado como `"IMPORTACIÓN MASIVA"` (`RN-SIT-036`).

- **Premisas de Estado Operativo (✅ Entregado):**  
  - Todo Código Único a actualizar debe preexistir en el inventario activo de Sites Inventory.
  - Los códigos pertenecientes a Búsqueda y Saneamiento (`BYS`) aún no formalizados en Códigos Únicos son excluidos de actualización masiva.
  - La importación masiva no permite dar de alta nuevos códigos únicos; su alcance es estrictamente de actualización en lote.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles de Cabecera y Navegación del Wizard

| Control en Pantalla | Tipo de Control | Comportamiento en el Flujo | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Título de Vista** | Texto estático H1 | Muestra *"Importador masivo - Actualizacion masiva de datos"*. | ✅ Dato entregado. |
| **Tab Paso 1: "Importar archivo"** | Pestaña con icono de nube | Activa por defecto al inicio. Permite seleccionar entidad y archivo. | ✅ Dato entregado. |
| **Tab Paso 2: "Verificar y validar"**| Pestaña con icono de documento| Se habilita tras presionar "CONTINUAR" en el Paso 1. | ✅ Dato entregado. |
| **Tab Paso 3: "Confirmar e iniciar importación"**| Pestaña con icono de check| Se habilita tras ejecutar la validación en el Paso 2. | ✅ Dato entregado. |

---

### 3.2 Paso 1: "Importar archivo"

| Campo / Control | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **¿Qué vas a actualizar?** | Selector desplegable (Select) | **Sí** | Despliega las 24 entidades oficiales. Al seleccionar una opción, condiciona los catálogos y plantilla descargables. | ✅ Confirmado (24 casuísticas). |
| **DESCARGAR CATALOGOS** | Botón secundario | No | Descarga archivo Excel con los valores válidos de la entidad seleccionada. | ✅ Dato entregado. |
| **DESCARGAR PLANTILLA BASE** | Botón secundario | No | Descarga la plantilla oficial en Excel (`.xlsx`) con las cabeceras predefinidas. | ✅ Dato entregado. |
| **Archivo (csv)** | Input de carga de archivos | **Sí** | Botón *"Seleccionar archivo"*. Admite archivos `.xlsx` y `.csv`. Muestra el nombre del archivo seleccionado. | ✅ [Dato Confirmado]: Tamaño máximo permitido de archivo: hasta 1,000 KB (1 MB) o hasta 15,000 filas. |
| **Botón CONTINUAR** | Botón primario de avance | **Sí** | Verifica que se haya seleccionado entidad y archivo válido. Realiza procesamiento preliminar y avanza a Paso 2. | ✅ Dato entregado. |

---

### 3.3 Paso 2: "Verificar y validar"

#### A. Sección Mapeo Dinámico de Columnas (Caso Testigo: Leyenda de Torre)

| Control de Columna | Tipo de Control | ¿Obligatorio? | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Columna Codigo Único** | Selector de columna mapeada | **Sí (Fijo)** | Mapea la columna del Código Único. No permite deselección (`x` no disponible). | ✅ Bloqueante e ineludible. |
| **Columna ubicación de torre** | Selector con botón `x` | No | Mapea la columna de ubicación (`INDOOR` / `OUTDOOR`). Permite desmarcar para omitir. | ✅ Dato entregado. |
| **Columna clasificacion de torre** | Selector con botón `x` | No | Mapea la clasificación (`GREENFIELD`, `ROOFTOP`, `MOVIL`). Permite omitir con `x`. | ✅ Dato entregado. |
| **Columna tipo de torre** | Selector con botón `x` | No | Mapea el tipo estructural (`Autosoportada`, `Monopolo`, `Venteada`, etc.). | ✅ Dato entregado. |
| **Columna altura de torre** | Selector con botón `x` | No | Mapea la altura de la estructura en metros. | ✅ Dato entregado. |
| **Columna altura de edificio** | Selector con botón `x` | No | Mapea la altura de la edificación base en metros. | ✅ Dato entregado. |
| **Columna mimetizado tipo** | Selector con botón `x` | No | Mapea la categoría de mimetización. | ✅ Dato entregado. |
| **Columna mimetizado** | Selector con botón `x` | No | Mapea la solución específica de mimetizado. | ✅ Dato entregado. |
| **Columna tipo inspección** | Selector con botón `x` | **Sí (en entidad)**| Mapea el tipo de inspección efectuada. | ✅ Campo mandatorio en plantilla. |
| **Columna fecha inspección**| Selector con botón `x` | No | Mapea la fecha en que se realizó la inspección. | ✅ Dato entregado. |

#### B. Acciones y Grilla de Resultados de Validación

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Notificación Toast** | Toast emergente | Muestra mensaje informativo *"Archivo procesado."* al acceder al Paso 2. | ✅ Dato entregado (`MSG-SIT-INF-005`). |
| **Botón VERIFICAR Y VALIDAR** | Botón primario | Dispara la validación masiva contra base de datos y catálogos maestros. | ✅ Dato entregado. |
| **Botón EXPORTAR** | Botón secundario | Descarga en Excel la grilla de validación con sus observaciones. | ✅ Dato entregado. |
| **Badge Cantidad de errores** | Badge de estado destacado | Muestra *"Tabla de resultados: Cantidad de errores: [N]"* en color rojo. | ✅ Dato entregado (`MSG-SIT-INF-006`). |
| **Columna 'Codigo Unico'** | Texto en grilla | Despliega el identificador del sitio (ej: `LI07395`, `JU00859`). | ✅ Dato entregado. |
| **Columna 'Estado'** | Badge semántico | Muestra `OK` (fondo verde) si superó validaciones; `ERROR` (fondo rojo) si falló. | ✅ Dato entregado. |
| **Columna 'Observación'** | Texto descriptivo | Vacío si el estado es `OK`. Detalla la causa exacta del rechazo si es `ERROR`. | ✅ Dato entregado. |
| **Paginador** | Control de paginación | Indica *"Página X de Y - de un total de N"*, permitiendo navegar entre bloques. | ✅ [Dato Confirmado]: Tamaño de página por defecto de 10 registros en tablas de resultados (tanto en validación Paso 2 como en resultado Paso 3). |

---

### 3.4 Paso 3: "Confirmar e iniciar importación"

| Control en Pantalla | Tipo de Control | Comportamiento en Pantalla | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Botón CONFIRMAR Y COMENZAR IMPORTACIÓN** | Botón primario de ejecución | Abre modal de confirmación (`MSG-SIT-CNF-002`) y ejecuta la persistencia de registros `OK`. | ✅ Dato entregado. |
| **Botón EXPORTAR** | Botón secundario | Permite descargar el reporte consolidado final en Excel. | ✅ Dato entregado. |
| **Grilla de Estado Final** | Tabla con badges actualizados | Registros procesados con éxito cambian a badge verde `ACTUALIZADO CORRECTAMENTE`. Registros erróneos permanecen en `ERROR`. | ✅ Dato entregado. |
| **Toast de Culminación** | Toast emergente | Emite mensaje de éxito confirmando el total de registros actualizados (`MSG-SIT-SUC-003`). | ✅ Homologado en catálogo. |

---

### 3.5 Verificación Posterior en Ficha de Código Único y Log de Auditoría

| Vista / Sección | Control o Pestaña | Comportamiento de Verificación | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :--- | :--- |
| **Búsqueda de Códigos Únicos** | Grilla | El gestor filtra por el código actualizado (ej: `LI07395`) para ubicar la fila. | ✅ Dato entregado. |
| **Ficha de Edición** | Opción "Editar Código" | Permite acceder al formulario reactivo del sitio. | ✅ Dato entregado. |
| **Pestaña 'Torre'** | Campos estructurales | Verifica que los nuevos valores (Ubicación: `OUTDOOR`, Clasificación: `GREENFIELD`, Tipo: `Autosoportada`, Altura: `12.00`) se reflejen con fidelidad. | ✅ Dato entregado. |
| **Visor de Log de Código** | Ruta `/uniquecodes/logdetails/{codigo}` | Despliega tabla histórica con fecha, hora, usuario responsable, atributos alterados y canal `"IMPORTACIÓN MASIVA"`. | ✅ Dato entregado (`RN-SIT-036`). |

> 🚫 **Fuera de Alcance para esta HU:**
> - Creación de nuevos Códigos Únicos de Sitio desde este importador (debe gestionarse mediante el formulario manual `HU-SIT-003` o el flujo de B&S).
> - Actualización masiva de expedientes o candidatos pertenecientes exclusivamente a Búsqueda y Saneamiento (`BYS`).
> - Eliminación o baja masiva definitiva de registros de inventario.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-032`**| **Existencia y Validación de Sitio** | Todo Código Único debe existir en Sites Inventory. Sitios inexistentes o de BYS se rechazan con `MSG-SIT-ERR-014`. | ✅ Validado. No se admiten sitios no regularizados. |
| **`RN-SIT-033`**| **Validación Estricta contra Catálogos** | Los valores de texto deben coincidir de forma exacta con los catálogos oficiales descargables (`MSG-SIT-ERR-015`). | ✅ Validado. No se permiten errores tipográficos (ej: `INDOR`). |
| **`RN-SIT-034`**| **Obligatoriedad de Campos Clave** | Código Único y campos obligatorios por entidad (ej: Tipo inspección) no pueden estar vacíos (`MSG-SIT-ERR-016`). | ✅ [Dato Confirmado]: Regla de obligatoriedad transversal:<br>1. Si la plantilla contiene `Tipo inspección` y `Fecha inspección`, ambos son estrictamente obligatorios junto a `Codigo Unico`.<br>2. Si no contiene columnas de inspección, `Codigo Unico` es el único valor obligatorio; los demás atributos son opcionales (actualización parcial permitida, ej: modificar solo distrito en Leyenda de ubicación informando únicamente Código Único, Distrito, Tipo y Fecha de inspección).<br>3. Formatos pequeños de 2 columnas (Código Único + Atributo único): se llenan por completo de forma obligatoria. |
| **`RN-SIT-035`**| **Procesamiento Parcial Seguro** | Filas con error no detienen las filas válidas. Solo se persisten registros con estado previo `OK`. | ✅ Validado. Transacciones aisladas tolerantes a fallos. |
| **`RN-SIT-036`**| **Auditoría Integral Obligatoria** | Todo cambio masivo debe registrar log histórico con identificador de usuario y origen `"IMPORTACIÓN MASIVA"`. | ✅ Validado. Si falla la auditoría, se cancela la persistencia (`MSG-SIT-ERR-013`). |
| **`RN-SIT-005`** | **Control de Acceso y Segregación** | Usuario debe contar con rol y permisos para actualización masiva en inventario. | ✅ [Dato Confirmado]: Definido en [`02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md`](../../02_contexto/flujos/sites_inventory/permisos_perfiles/permisos_perfiles.md). Módulo `/uniquecodes/import-masive` (`sites-import-masivo`). Acceso gobernado por roles gestores y permisos granulares de edición por entidad (`Edit Leyenda torre`, `Edit Leyenda ubicacion`, `Edit Nombre estacion`, `Edit Tipo estacion`, `Edit infra`, `Edit piso`, `Edit servi`, `Edit tipo de instalacion`, `Edit operatividad sitio`, `Enlazar Ran sharing`, `Edit fecha baja sitio`, `Edit Codigo anterior`, `Edit fecha trafico`). Roles: `ADMINISTRADOR`, `OPERACIONES`, `REGULATORIO`, `CONTRATOS`, `REUBICADOR`, `DESMONTADOR` y `DESPLIEGUE_MOVIL_GESTOR`, con segregación por empresa según titularidad. |
| **`RN-SIT-025`** | **Condicionalidad Torre Indoor/Outdoor** | Si ubicación es `INDOOR`, clasificación y tipo de torre se limpian y deshabilitan. | ✅ Heredada de reglas de dominio. |
| **`RN-SIT-026`** | **Formato Decimal de Alturas** | Alturas de torre y edificio exigen formato numérico decimal con punto (`.`). | ✅ Heredada de reglas de dominio. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SIT-SUC-003`  
  *Texto oficial:* *"Importación masiva completada exitosamente. Se actualizaron {total_actualizados} registros."*
- **Mensaje de Confirmación (Modal Paso 3):** `MSG-SIT-CNF-002`  
  *Texto oficial:* *"¿Está seguro de iniciar la importación masiva para los {total_validos} registros válidos? Esta acción actualizará los atributos en el inventario."*
- **Mensajes de Error y Validación:**
  - `MSG-SIT-ERR-014`: *"No se pudo procesar ya que no existe o pertenece a BYS."*  
    *(Falla de existencia o ámbito de inventario).*
  - `MSG-SIT-ERR-015`: *"{nombre_columna} - El valor no coincide con nuestro catalogo, por favor verifique: {valor_invalido}."*  
    *(Discrepancia contra catálogo maestro oficial, ej: `INDOR`).*
  - `MSG-SIT-ERR-016`: *"{nombre_columna} - Este campo es obligatorio."*  
    *(Celda vacía en columna obligatoria para la entidad).*
  - `MSG-SIT-ERR-017`: *"Formato de archivo no admitido. Seleccione un archivo Excel (.xlsx) o CSV (.csv)."*  
    *(Validación de extensión en Paso 1).*
  - `MSG-SIT-ERR-018`: *"El archivo cargado no contiene registros válidos para procesar o se encuentra vacío."*  
    *(Archivo sin datos en Paso 1 / Paso 2).*
  - `MSG-SIT-ERR-013`: *"No se pudo registrar la auditoría de los cambios. La operación de guardado ha sido cancelada para proteger la integridad del inventario."*  
    *(Falla en la bitácora transaccional).*
- **Mensajes Informativos y Badges:**
  - `MSG-SIT-INF-005`: *"Archivo procesado."*  
    *(Toast informativo al ingresar al Paso 2).*
  - `MSG-SIT-INF-006`: *"Tabla de resultados: Cantidad de errores: {total_errores}."*  
    *(Badge destacado en rojo con el resumen de fallas).*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Paso 1 - Formulario Inicial de Selección y Carga
* **Archivo local:** [`assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png`](assets/pantalla_inicial_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la vista inicial del importador con el selector desplegable "¿Qué vas a actualizar?", los botones "DESCARGAR CATALOGOS" y "DESCARGAR PLANTILLA BASE", el uploader de archivo (.xlsx/.csv) y el botón "CONTINUAR".
* **Comportamiento esperado en el nuevo sistema:** Reproducir el flujo de tres pasos en Angular 17+ con diseño reactivo y validación cliente antes de enviar el archivo.

### Referencia Visual 02: Plantilla Oficial Descargada en Excel para Leyenda de Torre
* **Archivo local:** [`assets/plantilla_ejemplo_actualizacion_leyenda_torre.png`](assets/plantilla_ejemplo_actualizacion_leyenda_torre.png)  
* **Tipo de Referencia:** `[Artefacto Operativo - Plantilla Base]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Cabeceras oficiales de la plantilla Excel para Leyenda de Torre: Codigo Único, ubicación de torre, clasificación de torre, tipo de torre, altura de torre, altura de edificio, mimetizado tipo, mimetizado, tipo inspección y fecha inspección.
* **Comportamiento esperado en el nuevo sistema:** Generar dinámicamente plantillas `.xlsx` con validación de datos en celdas (listas desplegables integradas en Excel) para prevenir errores de tipeo.

### Referencia Visual 03: Paso 2 - Mapeo Dinámico de Columnas y Grilla de Validación
* **Archivo local:** [`assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png`](assets/segunda_pantalla_paso_dos_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 2 mostrando los selectores de columnas con opción de deselección ('x'), el botón "VERIFICAR Y VALIDAR", el botón "EXPORTAR", el badge rojo "Tabla de resultados: Cantidad de errores: [N]" y la grilla con estados `OK` y `ERROR` con sus observaciones descriptivas (ej: "Ubicación de torre - El valor no coincide con nuestro catalogo...").
* **Comportamiento esperado en el nuevo sistema:** Implementar paginación reactiva (10 registros por defecto) y/o virtual scrolling en Angular 17+ para soportar lotes de hasta 15,000 filas (máx. 1,000 KB) con filtros reactivos por estado (Todos, Solo OK, Solo Error).

### Referencia Visual 04: Paso 3 - Confirmación, Ejecución y Resultado
* **Archivo local:** [`assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png`](assets/tercera_ultima_pantalla_paso_3_actualizacion_masiva_datos_codigo_unico.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista del Paso 3 tras presionar "CONFIRMAR Y COMENZAR IMPORTACIÓN", evidenciando la persistencia de registros válidos con badge verde `ACTUALIZADO CORRECTAMENTE` y la omisión segura de las filas en `ERROR`, junto con la disponibilidad de exportación final.
* **Comportamiento esperado en el nuevo sistema:** Procesamiento asíncrono con barra de progreso reactiva si el lote supera los 500 registros y emisión de evento Kafka para sincronización con microservicios satélites.

---

## 7. Referencias Documentales y Trazabilidad

- **URL Sistema Actual (Legacy):** `/uniquecodes`  
- **Flujo de Proceso Oficial:** [`02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md`](../../02_contexto/flujos/sites_inventory/importacion_masiva_codigos_unicos.md) (`FLUJO-SIT-IMPORTACION-MASIVA`).
- **Catálogo de Reglas del Dominio:** [`01_glosario/reglas_negocio/sites_inventory.md`](../../01_glosario/reglas_negocio/sites_inventory.md) (`RN-SIT-032` a `RN-SIT-036`).
- **Catálogo Oficial de Mensajes:** [`01_glosario/dominios/sites_inventory.md`](../../01_glosario/dominios/sites_inventory.md) (`MSG-SIT-SUC-003`, `MSG-SIT-ERR-014..018`, `MSG-SIT-CNF-002`, `MSG-SIT-INF-005..006`).
- **Bounded Context / Microservicio:** `sites_inventory / sites_inventory_bulk_operations` (`ms-sites-inventory`).
- **Jira / Requerimiento Origen:** `JIRA-SITES-1105` *(⚠️ Código provisional asignado, pendiente de confirmación formal por el Product Owner).*
- **Figma / Wireframes To-Be:** *(⚠️ [FALTA AGREGAR POR EL FUNCIONAL]: Diseños de alta fidelidad To-Be pendientes de aprobación por el equipo UX).*
