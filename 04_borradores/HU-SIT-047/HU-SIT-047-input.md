---
id: HU-SIT-047
title: "Registro de Gestión de Búsqueda (Propuesta RF, Georreferenciación, Estructura de Torre y Estudio FVT/TSS)"
epic: HL-SIT-003
domain: sites_inventory
bounded_context: busqueda_y_saneamiento
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-046
applicable_business_rules:
  - RN-SIT-019
  - RN-SIT-020
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-034
  - RN-SIT-035
  - RN-SIT-036
  - RN-GLO-001
  - RN-GLO-002
  - RN-GLO-004
  - RN-GLO-005
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Fecha de Traspaso:** 2026-11-06  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-SIT-047`  
  *(✅ Dato Entregado — perteneciente a la Épica Madre `HL-SIT-003`: Módulo de Búsqueda y Saneamiento B&S End-to-End, catalogada en el proceso macro `HL-140`).*
- **Título de la Historia:** Registro de Gestión de Búsqueda (Propuesta RF, Georreferenciación, Estructura de Torre y Estudio FVT/TSS)  
  *(✅ Dato Entregado).*
- **Sistema Origen (Legacy):** Sites Inventory / Plan de Obras (Módulo: Búsqueda y Saneamiento)  
  *(✅ Identificado en el flujo oficial `FLUJO-SIT-BYS` y en las capturas de pantalla As-Is).*
- **Módulo Funcional:** `Búsqueda y Saneamiento` $\rightarrow$ Etapa 3: `Gestión de Búsqueda` $\rightarrow$ Sub-pestaña `REGISTRO` $\rightarrow$ Formulario Lateral (Drawer) `ATENDER`  
  *(✅ Módulo indicado y validado en el levantamiento).*
- **Rol de Usuario (Como):** Gestor de Campo / Especialista RF de la Empresa Colaboradora (`Torrero`, `Contratista`, `DESPLIEGUE_MOVIL_CONTRATAS`) y Administrador (`Administrador`) con permisos `Registrar RF` y `Editar RF`  
  *(✅ Roles y permisos confirmados en el catálogo de actores del dominio).*
- **Acción / Necesidad (Quiero):** Consultar en la bandeja de Gestión de Búsqueda los requerimientos asignados a mi empresa colaboradora, abrir el formulario lateral de atención (`ATENDER`) para registrar y georreferenciar la ubicación exacta del candidato mediante entrada manual por defecto o mediante un mapa interactivo con PIN arrastrable que capture automáticamente las coordenadas y sugiera el centro poblado más próximo, seleccionar la cascada de Ubigeo y altitud M.S.N.M., marcar manualmente el indicador de centro penitenciario, parametrizar las características físicas y estructurales de la infraestructura (Ubicación de torre Indoor/Outdoor, Clasificación Greenfield/Rooftop, Tipo de torre, Altura de torre, Altura de edificio y Mimetizado), cargar de forma obligatoria el expediente técnico de campo (**`FVT/TSS`**) almacenando exclusivamente la última versión activa, y finalizar el registro (o subsanar observaciones previas si el candidato fue devuelto), para someter la propuesta técnica a la evaluación de ingeniería de Integratel  
  *(✅ Dato Entregado).*
- **Valor / Beneficio (Para):** Formalizar técnicamente la propuesta de emplazamiento físico del nuevo sitio celular sobre el terreno, facilitar la geolocalización ágil y precisa combinando digitación manual con asistencia visual de mapa y PIN arrastrable, garantizar el cumplimiento estricto de alturas mínimas según la tipología de suelo, conmutar el estado del requerimiento de alta a `En Proceso B&S` con estado de validación `Pendiente Validación`, y habilitar las condiciones de ingeniería indispensables para el nacimiento del Código Único en el inventario general  
  *(✅ Dato Entregado).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Esta historia gobierna la **Fase 3.1: Registro Técnico de Gestión de Búsqueda** dentro del ciclo de vida de **Búsqueda y Saneamiento (`FLUJO-SIT-BYS`)**. Es la primera etapa de campo donde la Empresa Colaboradora (Torrero o Contratista) asignada plasma formalmente los resultados del estudio técnico de prospección en el sistema:
  1. **Acceso y Segregación de Bandeja por Empresa Asignada (`HU-SIT-046`):**
     - El usuario técnico de la empresa colaboradora accede al submódulo `GESTIÓN DE BÚSQUEDA` en la sub-pestaña `REGISTRO`.
     - El sistema filtra automáticamente la grilla aplicando segregación de visibilidad multi-inquilino (`visibleForUser`), mostrando únicamente los requerimientos cuyo Código de Seguimiento (`CSA-...` o `CSR-...`) fue designado formalmente a su razón social en la Etapa 2.
     - La bandeja muestra los registros en estado general `Asignado` con estado de etapa `Por atender EECC` (o pendientes de atención inicial), así como aquellos registros que se encuentren en estado `En Proceso B&S` cuyo estado de validación sea `Devuelto` (candidatos observados por Integratel que requieren corrección de datos o del archivo FVT/TSS).
  2. **Apertura del Drawer Lateral "ATENDER" y Consulta de Observaciones:**
     - El usuario pulsa el icono de menú de acción de fila (`⋮`) y se despliega el contenedor lateral (Drawer) con el título **`ATENDER`**.
     - En la cabecera superior se visualizan en modo solo lectura:
       - **`CODIGO SEGUIMIENTO`:** Código alfanumérico generado en la Etapa 2 (ej. `CSR-TOR-COLO-2026&09-706-2`).
       - **`NOMBRE DE ESTACIÓN`:** Denominación oficial de la estación planificada (ej. `MUELLE_PISCO_REEM`).
       - **`ESTADO VALIDACIÓN`:** Badge con el estado de la etapa (`Pendiente Validación`, `Devuelto`, `Validado`).
     - **Comportamiento ante Observaciones:** Si el candidato se encuentra en estado `Devuelto` (id 3), el formulario despliega automáticamente antes de los campos de captura el contenedor de **Observaciones**, mostrando el motivo de rechazo y comentarios técnicos ingresados por el Validador RF de Integratel para que la contrata ejecute la subsanación correspondiente.
  3. **Georreferenciación y Localización Territorial (`UBICACIÓN`):**
     - El formulario solicita obligatoriamente:
       - **`Dirección *`:** Dirección descriptiva o referencia física del predio propuesto.
       - **`Latitud *` y `Longitud *`:** Coordenadas geográficas decimales obtenidas en campo mediante GPS. Se mantiene por defecto la entrada manual directa de coordenadas numéricas. Adicionalmente, el sistema incorpora un componente de **Mapa Interactivo con PIN arrastrable**:
         - El usuario puede abrir el mapa interactivo y arrastrar el PIN visual hasta el punto exacto de emplazamiento.
         - Al soltar o desplazar el PIN, el mapa actualiza automáticamente y en tiempo real los valores de los campos de texto `Latitud *` y `Longitud *`.
         - Asimismo, el sistema analiza las coordenadas y sugiere automáticamente el `Centro Poblado` con menor distancia euclidiana respecto a la ubicación marcada.
         - En todo momento el usuario puede modificar o ingresar las coordenadas manualmente por teclado si así lo prefiere.
       - **Cascada Jerárquica de Ubigeo:**
         - `Departamento *`: Selector desplegable con búsqueda interactiva. *(Regla especial: Si el requerimiento proviene de un origen de Reubicación `HU-SIT-044`, el departamento se precarga de forma inmutable y permanece bloqueado en base a la ubicación del sitio anterior).*
         - `Provincia **`: Selector dependiente reactivo según el departamento seleccionado.
         - `Distrito **`: Selector dependiente reactivo según la provincia seleccionada.
         - `Centro Poblado **`: Selector dependiente reactivo que lista los centros poblados del distrito o sugiere automáticamente aquel con menor distancia euclidiana respecto a las coordenadas ingresadas/marcadas en el mapa.
       - **Campos Derivados en Solo Lectura:** Al seleccionarse el Centro Poblado, el sistema autocompleta automáticamente y en modo no editable los campos:
         - `Código Ubigeo **`: Código oficial de ubigeo INEI.
         - `Tipo de zona **`: Clasificación geográfica de la zona (`URBANO` / `RURAL`).
       - **`M.S.N.M *`:** Altitud topográfica del terreno expresada en metros sobre el nivel del mar (campo numérico mandatorio).
       - **`Alrededor centro penitenciario?`:** Interruptor interactivo tipo switch de captura estrictamente manual (confirmado por el funcional: se mantiene idéntico a legacy As-Is, sin geocercado automático). El técnico lo activa voluntariamente si el predio propuesto se sitúa en las proximidades de un penal para alertar sobre normativas de inhibición de señal.
  4. **Parametrización Estructural y Alturas (`TORRE`):**
     - El bloque estructural define la tipología y dimensiones de la infraestructura:
       - **`Ubicación de torre *`:** Selector desplegable con opciones **`INDOOR`** u **`OUTDOOR`**.
         - **Regla Reactiva Indoor:** Si se elige `INDOOR`, los campos `Clasificación de torre` y `Tipo de torre` no aplican y se deshabilitan inmediatamente, limpiando cualquier valor previo, y la `Altura de edificio` queda inhabilitada.
         - **Regla Reactiva Outdoor:** Si se elige `OUTDOOR`, los campos `Clasificación de torre` y `Tipo de torre` se habilitan y pasan a ser de selección obligatoria.
       - **`Clasificación de torre **`:** Selector dependiente con opciones **`GREENFIELD`**, **`ROOFTOP`** o **`MOVIL`**.
         - **Regla Greenfield:** Si es `GREENFIELD` (sitio en terreno natural), el campo `Altura de edificio(m)` se bloquea y limpia automáticamente (asumiendo 0 metros). El campo `Altura de torre(m)` es obligatorio y debe ser estrictamente mayor o igual a **1.00 metro**.
         - **Regla Rooftop / Movil:** Si es `ROOFTOP` (sitio sobre azotea o losa), el campo `Altura de edificio(m)` se habilita y adquiere carácter **estrictamente obligatorio**, debiendo ser mayor o igual a **2.00 metros**. El campo `Altura de torre(m)` es obligatorio.
       - **`Tipo de torre **`:** Selector dependiente que lista las tipologías constructivas vigentes (Autosoportada, Mástil, Arriostrada, Poste, Monopolo, Ventada, Biposte, Fast Site, Monoposte, Templeteada).
       - **`Mimetizado tipo *`:** Selector desplegable obligatorio con las categorías de mimetizado (`NO REQUIERE`, `2 A 5 METROS`, `5 A 10 METROS`, `MAS DE 10 METROS`, `PROVEEDOR DE INFRAESTRUCTURA PASIVA`).
       - **`Mimetizado *`:** Selector dependiente que lista las opciones específicas según el tipo seleccionado (ej. `NO APLICA`, tanques de agua, fachadas, paneles, etc.).
  5. **Carga del Expediente Técnico FVT/TSS y Almacenamiento de Última Versión Activa (`DATOS COMPLEMENTARIOS`):**
     - **`Subir archivo *`:** Control de carga de archivo único obligatorio.
     - Contiene el estudio de prospección técnica de radiofrecuencia y campo (**`FVT / TSS`**: *Ficha de Validación Técnica / Technical Site Survey*).
     - Restricciones mandatorias: Archivo obligatorio, tamaño máximo de **5 MB** (5,242,880 bytes), extensiones permitidas: `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.zip`, `.csv`.
     - **Política de Versionamiento (Confirmada):** En caso de subsanación post-observación (`Devuelto`), la nueva carga sustituye el archivo anterior. El sistema **almacena exclusivamente la última versión activa** del expediente FVT/TSS para la etapa actual, ofreciendo un botón para descargar el archivo vigente y reemplazarlo libremente.
  6. **Persistencia, Transiciones y Notificaciones al Presionar "FINALIZAR":**
     - Al presionar el botón primario **`FINALIZAR`**, el sistema valida la completitud de todos los campos obligatorios y restricciones numéricas.
     - En el backend se persisten los datos técnicos y se guarda el archivo en el repositorio de adjuntos con la nomenclatura técnica de RF.
     - **Transición de Estados:**
       - El Requerimiento de Alta conmuta de estado general `Asignado` a **`En Proceso B&S`**.
       - El movimiento de la etapa de Gestión de Búsqueda conmuta su estado de validación a **`Pendiente Validación`** (badge color ámbar).
     - **Notificaciones y Cierre:**
       - El sistema despliega una notificación flotante (`Toast`) de éxito: *"Los datos se han guardado correctamente."*.
       - Se registra una notificación interna en el módulo (campana de notificaciones) para los validadores: *"TSS/FVT pendiente de validacion - Se registro la informacion de {seguimiento_codigo}"*.
       - El drawer lateral se cierra automáticamente y la bandeja se recarga. El registro queda transferido a la sub-pestaña `VALIDACIÓN` para la evaluación del Especialista RF en `HU-SIT-048`.

- **Paso previo en la operación (✅ Entregado):**  
  El Gestor de Despliegue o Designador ejecuta la asignación del Requerimiento de Alta en `HU-SIT-046` (`RECEPCIÓN Y DESIGNACIÓN DE SITIO`), configurando el flujo de trabajo (`Torrero` o `Contratista`), la modalidad constructiva (`BTS` o `Coubicación`), la empresa colaboradora receptora y generando el Código de Seguimiento (`CSA-...` o `CSR-...`).

- **Paso posterior en la operación (✅ Entregado):**  
  Una vez persistida la propuesta y situado el estado en `Pendiente Validación`, el Especialista RF de Integratel accede a la sub-pestaña `VALIDACIÓN` en `HU-SIT-048` para revisar el expediente `FVT/TSS`, aprobar el candidato (lo que dispara automáticamente el nacimiento del Código Único en inventario y habilita el registro de Celdas y Sectores), devolverlo con observaciones para subsanación o rechazarlo/truncarlo definitivamente.

- **Premisa de Estado Operativo (✅ Entregado):**  
  - **Permisos Mandatorios:** Requiere que el usuario cuente con los permisos de operación de campo `Registrar RF` o `Editar RF` (asignados a roles `Torrero`, `Contratista`, `DESPLIEGUE_MOVIL_CONTRATAS` y `Administrador`).
  - **Elegibilidad de Registros:** Solo se permite registrar o editar la propuesta técnica si el candidato se encuentra en estado general `Asignado` (primer registro) o `En Proceso B&S` con estado de validación `Devuelto` (subsanación post-observación). Candidatos con validación `Validado` o en estado `Trunco` quedan en modo solo lectura para este formulario (cualquier modificación posterior requiere el módulo de rectificación `HU-SIT-062`).
  - **Referencia al Flujo Oficial:** Todo el circuito operativo y de interfaz se encuentra modelado en el flujo de proceso oficial `02_contexto/flujos/sites_inventory/gestion_busqueda.md` (`FLUJO-SIT-GES-BUS`) y articulado en el flujo macro `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`).

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Cabecera / Submenú Etapas** | Barra de pestañas horizontales | No | Muestra las 8 etapas operativas de B&S. La tercera pestaña `GESTIÓN DE BÚSQUEDA` se visualiza activa y resaltada con fondo color magenta/morado. | ✅ Dato Entregado. |
| **Sub-pestañas de Gestión de Búsqueda** | Pestañas tipo pastilla (Pills) | No | Dos sub-pestañas: `REGISTRO` (activa por defecto para la contrata) y `VALIDACIÓN` (reservada para Integratel). Al estar en `REGISTRO`, se destaca en fondo morado. | ✅ Dato Entregado. |
| **Filtro: Código Seguimiento** | Input de texto con búsqueda | No | Campo de texto para filtrar la grilla por coincidencia parcial en el código de seguimiento (ej. `CSR-TOR-COLO`). | ✅ Dato Entregado. |
| **Filtro: Nombre Estación** | Input de texto con búsqueda | No | Campo de texto para filtrar por el nombre planificado de la estación. | ✅ Dato Entregado. |
| **Filtro: Estado RF(TSS/FVT)** | Selector desplegable (Select) | No | Opciones: `PENDIENTE VALIDACIÓN` (id 1), `VALIDADO` (id 2), `DEVUELTO` (id 3), `RECHAZADO` (id 4), `POR ATENDER EECC` (id 5). | ✅ Dato Entregado. |
| **Botón FILTRAR** | Botón Secundario | No | Ubicado a la derecha de los filtros en tono púrpura. Ejecuta la consulta paginada al backend aplicando los criterios ingresados. | ✅ Dato Entregado. |
| **Grilla de Candidatos (Listado)** | Tabla interactiva paginada | No | Columnas: `Menú` (ícono `⋮`), `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable` y `Estado de req. alta`. Muestra paginación inferior (10 registros por página). | ✅ Dato Entregado. |
| **Acción de Fila: Menú (⋮)** | Botón de acción contextual | **Sí** | Despliega menú emergente con la acción para abrir el formulario lateral Drawer `ATENDER` del candidato seleccionado. | ✅ Dato Entregado. |
| **Título del Drawer: ATENDER** | Encabezado modal con botón cerrar `X` | No | Título superior `"ATENDER"` con botón de cierre `X` en la esquina superior derecha que cancela la acción y cierra el panel lateral. | ✅ Dato Entregado. |
| **Cabecera: CODIGO SEGUIMIENTO** | Contenedor con etiqueta y valor | No | Solo lectura. Muestra el código de seguimiento asignado (ej: `CSR-TOR-COLO-2026&09-706-2`). | ✅ Dato Entregado. |
| **Cabecera: NOMBRE DE ESTACIÓN** | Contenedor con etiqueta y valor | No | Solo lectura. Muestra el nombre de la estación planificada (ej: `MUELLE_PISCO_REEM`). | ✅ Dato Entregado. |
| **Cabecera: ESTADO VALIDACIÓN** | Contenedor con etiqueta y Badge | No | Solo lectura. Despliega el badge con el estado de validación actual (`Pendiente Validación` en ámbar, `Devuelto` en índigo, `Validado` en verde o vacío/por atender). | ✅ Dato Entregado. |
| **Contenedor de Observaciones** | Acordeón informativo de advertencia | No | Se despliega únicamente si el estado de validación previo es `Devuelto` (id 3). Muestra la lista cronológica de observaciones y motivos de rechazo emitidos por Integratel para guiar la subsanación. | ✅ Dato Entregado. |
| **Dirección \*** | Input de texto alfanumérico | **Sí** | Campo de texto libre para detallar la dirección, avenida, calle o referencia física del predio. Longitud máxima: 255 caracteres. | ✅ Dato Entregado. |
| **Latitud \*** | Input numérico decimal | **Sí** | Coordenada geográfica de latitud en formato decimal con signo (ej. `-12.056584`). Entrada manual directa por teclado por defecto, sincronizada bidireccionalmente con el PIN del mapa interactivo. | ✅ Dato Entregado. |
| **Longitud \*** | Input numérico decimal | **Sí** | Coordenada geográfica de longitud en formato decimal con signo (ej. `-80.6192281`). Entrada manual directa por teclado por defecto, sincronizada bidireccionalmente con el PIN del mapa interactivo. | ✅ Dato Entregado. |
| **Mapa Interactivo con PIN Arrastrable** | Componente visual interactivo (Modal / Colapsible) | No | Herramienta de asistencia geográfica opcional: renderiza el mapa satelital/callejero con un PIN marcador arrastrable. Al mover el PIN, actualiza en tiempo real los campos de `Latitud *` y `Longitud *`, y sugiere el `Centro Poblado **` más cercano. | ✅ Dato Entregado (Confirmado por Funcional). |
| **Departamento \*** | Selector desplegable con búsqueda (Searchable Select) | **Sí** | Lista los 25 departamentos del país. Al seleccionar un valor, limpia y recarga las provincias dependientes. Si el requerimiento proviene de Reubicación, se presenta precargado y deshabilitado. | ✅ Dato Entregado. |
| **Provincia \*\*** | Selector dependiente con búsqueda (Searchable Select) | **Sí** | Lista las provincias del departamento seleccionado. Al cambiar, limpia y recarga los distritos dependientes. | ✅ Dato Entregado. |
| **Distrito \*\*** | Selector dependiente con búsqueda (Searchable Select) | **Sí** | Lista los distritos de la provincia seleccionada. Al cambiar, limpia y recarga los centros poblados dependientes. | ✅ Dato Entregado. |
| **Centro Poblado \*\*** | Selector dependiente con búsqueda (Searchable Select) | **Sí** | Lista los centros poblados del distrito. Permite selección manual o autocalculado/sugerido por el PIN del mapa interactivo según menor distancia a lat/long. Al seleccionarse, autocompleta Código Ubigeo y Tipo de zona. | ✅ Dato Entregado. |
| **Código Ubigeo \*\*** | Input de texto en solo lectura (Disabled) | No | Campo bloqueado. Muestra automáticamente el código ubigeo de 6 dígitos asociado al Centro Poblado seleccionado. | ✅ Dato Entregado. |
| **Tipo de zona \*\*** | Input de texto en solo lectura (Disabled) | No | Campo bloqueado. Muestra automáticamente la tipología de zona territorial (`URBANO` / `RURAL`) del Centro Poblado. | ✅ Dato Entregado. |
| **M.S.N.M \*** | Input numérico entero / decimal | **Sí** | Metros sobre el nivel del mar del emplazamiento propuesto. Formato numérico. Obligatorio (por defecto `0` si no se ingresa). | ✅ Dato Entregado. |
| **Alrededor centro penitenciario?** | Interruptor deslizante (Switch basic) manual con Tooltip | No | Toggle interactivo manual idéntico a legacy (sin geofencing automático). Incluye ícono con tooltip: *"Actívalo si el sitio se encuentra cerca a un centro penitenciario (penal)"*. Por defecto desactivado (`false`). | ✅ Dato Entregado (Confirmado por Funcional). |
| **Ubicación de torre \*** | Selector desplegable (Select) | **Sí** | Opciones: `INDOOR` (ID 1) y `OUTDOOR` (ID 2). Si se selecciona `INDOOR`, oculta/deshabilita `Clasificación de torre` y `Tipo de torre`. Si es `OUTDOOR`, ambos campos son obligatorios. | ✅ Dato Entregado. |
| **Clasificación de torre \*\*** | Selector dependiente (Select) | **Sí** (si Outdoor) | Opciones: `GREENFIELD` (ID 1), `ROOFTOP` (ID 2) y `MOVIL` (ID 3). Si es `GREENFIELD`, deshabilita y limpia `Altura de edificio(m)`. Si es `ROOFTOP` o `MOVIL`, exige obligatoriamente `Altura de edificio(m)`. | ✅ Dato Entregado. |
| **Tipo de torre \*\*** | Selector dependiente (Select) | **Sí** (si Outdoor) | Opciones: Autosoportada, Mástil, Arriostrada, Poste, Monopolo, Ventada, Biposte, Fast Site, Monoposte, Templeteada (riendada). | ✅ Dato Entregado. |
| **Altura de torre(m)\*** | Input numérico decimal | **Sí** | Altura física de la estructura soportante expresada en metros. Obligatorio. Si la clasificación es `GREENFIELD`, la altura debe ser estrictamente mayor o igual a **1 metro**. | ✅ Dato Entregado. |
| **Altura de edificio(m)\*** | Input numérico decimal condicional | **Condicional** | Altura de la edificación base en metros. Deshabilitado y en blanco si la clasificación es `GREENFIELD` o si la ubicación es `INDOOR`. Estrictamente obligatorio si la clasificación es `ROOFTOP` o `MOVIL`, debiendo ser mayor o igual a **2 metros**. | ✅ Dato Entregado. |
| **Mimetizado tipo \*** | Selector desplegable (Select) | **Sí** | Opciones: `NO REQUIERE` (ID 1), `2 A 5 METROS` (ID 2), `5 A 10 METROS` (ID 3), `MAS DE 10 METROS` (ID 4), `PROVEEDOR DE INFRAESTRUCTURA PASIVA` (ID 5). Al cambiar, recarga el selector de Mimetizado. | ✅ Dato Entregado. |
| **Mimetizado \*** | Selector dependiente (Select) | **Sí** | Opciones dependientes del tipo seleccionado (ej. `NO APLICA`, tanques de agua, fachadas, estructuras prismáticas, radomos, etc.). | ✅ Dato Entregado. |
| **Subir archivo \*** | Componente Uploader de Archivo Único | **Sí** | Carga del expediente técnico `FVT/TSS`. Formatos admitidos: `.pdf, .doc, .docx, .xls, .xlsx, .zip, .csv`. Tamaño máximo permitido: **5 MB** (5,242,880 bytes). Almacena exclusivamente la última versión activa (reemplaza archivo previo en subsanaciones). | ✅ Dato Entregado (Confirmado por Funcional). |
| **Botón FINALIZAR** | Botón Primario (Submit con Spinner de carga) | **Sí** | Ubicado en la esquina inferior derecha en color púrpura corporativo. Ejecuta las validaciones de formulario, envía el payload al backend, activa el estado de carga (`Spinner`) bloqueando el botón contra doble envío y cierra el Drawer tras la respuesta exitosa. | ✅ Dato Entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - La evaluación técnica, aprobación, devolución con observaciones o rechazo del expediente técnico `FVT/TSS`, lo cual corresponde a la historia de validación por Integratel (`HU-SIT-048`).
> - La generación y alta formal del Código Único en el inventario maestro de sitios (`HU-SIT-048`).
> - La configuración y parametrización de sectores físicos y celdas de radiación (`HU-SIT-048`).
> - La carga de planos de arquitectura, fotomontaje, checklist de anteproyecto y pólizas de seguro de la Fase 4 de Gestión de Proyecto (`HU-SIT-049`).
> - La estructuración económica de rentas, preciarios y contratos de arrendamiento predial (`HU-SIT-052`).

---

## 4. Reglas de Negocio y Validaciones Aplicables

*(Mapeadas rigurosamente contra el catálogo oficial `01_glosario/reglas_negocio/sites_inventory.md` y directivas globales)*

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-SIT-019`** | **Trazabilidad por Código de Seguimiento** | Toda propuesta técnica de búsqueda debe vincularse de manera unívoca al Código de Seguimiento del candidato (`CSA-...` o `CSR-...`). La cabecera del formulario despliega de forma inmutable el código y el nombre de la estación asignada. | ✅ Validado. |
| **`RN-SIT-020`** | **Transición de Estado por Registro de Búsqueda** | Al completar el registro y presionar `FINALIZAR` satisfactoriamente:<br>1. Si el Requerimiento de Alta se encuentra en estado `Asignado`, conmuta automáticamente a **`En Proceso B&S`**.<br>2. Se crea o actualiza el registro de validación técnica de RF vinculando la Etapa 1 (`Gestión Búsqueda`) con el estado **`Pendiente Validación`** (badge en color ámbar).<br>3. El registro queda habilitado en la bandeja de validación para evaluación del especialista RF de Integratel. | ✅ Validado en backend y base de datos. |
| **`RN-SIT-025`** | **Comportamiento Reactivo según Ubicación de Torre (Indoor vs. Outdoor)** | El campo `Ubicación de torre` determina la habilitación y obligatoriedad de los atributos estructurales:<br>1. **Selección `INDOOR`:** Los campos `Clasificación de torre` y `Tipo de torre` dejan de ser requeridos, se deshabilitan y limpian automáticamente. El campo `Altura de edificio(m)` también queda deshabilitado y limpio.<br>2. **Selección `OUTDOOR`:** Se habilitan para edición tanto `Clasificación de torre` como `Tipo de torre`, adquiriendo carácter mandatorio/obligatorio. | ✅ Validado en frontend y backend. |
| **`RN-SIT-026`** | **Habilitación Condicional y Restricciones de Alturas de Torre y Edificio** | La captura de alturas estructurales se rige por la clasificación seleccionada:<br>1. **Para `GREENFIELD`:** La altura de edificación no aplica (se fuerza a 0 m y permanece bloqueada). La `Altura de torre(m)` es obligatoria y debe ser **mayor o igual a 1.00 metro**.<br>2. **Para `ROOFTOP` o `MOVIL`:** La `Altura de edificio(m)` es estrictamente **obligatoria** y debe ser **mayor o igual a 2.00 metros**. La `Altura de torre(m)` es obligatoria (formato decimal con punto). | ✅ Validado en esquema Yup y controlador. |
| **`RN-SIT-034`** | **Georreferenciación Híbrida y Resolución Jerárquica de Ubigeo** | El sistema soporta la entrada manual directa de coordenadas decimales por defecto y ofrece asistencia visual mediante un **Mapa Interactivo con PIN arrastrable**:<br>1. El movimiento del PIN actualiza en tiempo real los inputs de `Latitud *` y `Longitud *`.<br>2. El sistema sugiere de forma reactiva el `Centro Poblado` más cercano al PIN dentro del distrito seleccionado.<br>3. Al consolidarse el `Centro Poblado`, el sistema resuelve automáticamente y en solo lectura el `Código Ubigeo` oficial (6 dígitos) y el `Tipo de zona` (`URBANO` / `RURAL`). | ✅ Validado y confirmado por el funcional. |
| **`RN-SIT-035`** | **Inmutabilidad de Departamento para Requerimientos de Reubicación** | Si el requerimiento de alta proviene de un origen de Reubicación (`HU-SIT-044`), el campo `Departamento` se inicializa precargado con el departamento del sitio origen a sustituir y **se bloquea para edición**, impidiendo que un candidato reubicado sea trasladado administrativamente fuera de su jurisdicción territorial original. | ✅ Validado en frontend (`isUniquecodeCreateInit`). |
| **`RN-SIT-036`** | **Control Manual de Advertencia de Centro Penitenciario** | El indicador `Alrededor centro penitenciario?` se gestiona como un interruptor booleano de activación **estrictamente manual** por parte de la contrata (idéntico al comportamiento legacy As-Is, sin automatizaciones ni geofencing restrictivo). | ✅ Validado y confirmado por el funcional. |
| **`RN-GLO-001`** | **Auditoría Transaccional e Historial de Movimientos** | El guardado del formulario registra de forma inmutable el identificador del usuario técnico ejecutor, la marca temporal exacta de carga, la ruta del archivo FVT/TSS y el estado de la etapa. En caso de subsanación de una devolución previa, el sistema mantiene la trazabilidad en la bitácora registrando la acción de actualización. | ✅ Validado. |
| **`RN-GLO-002`** | **Control de Acceso Basado en Roles (RBAC)** | La funcionalidad de registro y edición en Gestión de Búsqueda está restringida a usuarios autenticados con los permisos `Registrar RF` o `Editar RF` (roles `Torrero`, `Contratista`, `DESPLIEGUE_MOVIL_CONTRATAS` y `Administrador`). Usuarios con solo permiso de lectura visualizan la información en modo protegido. | ✅ Validado en rutas API y frontend. |
| **`RN-GLO-004`** | **Validación de Expediente Técnico FVT/TSS y Almacenamiento Exclusivo de Última Versión** | El archivo adjunto `FVT/TSS` es estrictamente mandatorio para completar la etapa. Debe cumplir con las extensiones soportadas (`.pdf, .doc, .docx, .xls, .xlsx, .zip, .csv`) y no sobrepasar el límite de tamaño de **5 MB**. En caso de subsanaciones post-observación (`Devuelto`), la nueva carga sobreescribe el archivo anterior, almacenándose **exclusivamente la última versión activa** para la evaluación de Integratel. | ✅ Validado y confirmado por el funcional. |
| **`RN-GLO-005`** | **Segregación de Visibilidad por Empresa Colaboradora Asignada** | Los usuarios técnicos de una empresa colaboradora únicamente pueden listar, visualizar y gestionar los requerimientos asignados a su propia compañía. No se permite el acceso cruzado a expedientes de otras empresas colaboradoras competidoras. | ✅ Validado en políticas de visibilidad. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**
  - `MSG-SUC-047`: *"Los datos se han guardado correctamente."*  
    *(Notificación flotante tipo Toast en color verde emitida tras la persistencia exitosa de la propuesta técnica y el archivo adjunto).*
- **Mensaje de Confirmación (Modal):**
  - *(No aplica. La acción opera de forma directa con feedback inmediato mediante Toast de éxito y cierre del Drawer lateral, idéntico al comportamiento legacy As-Is).*
- **Notificación Interna en el Sistema:**
  - `MSG-NOT-047`: *"TSS/FVT pendiente de validacion - Se registro la informacion de {seguimiento_codigo}"*  
    *(Notificación registrada en la campana del sistema para alertar al equipo de Radiofrecuencia de Integratel sobre la disponibilidad del expediente para revisión).*
- **Mensajes de Error y Bloqueo de Formulario:**
  - `MSG-ERR-047A`: *"La dirección es obligatoria"*  
    *(Validación emitida si el campo de dirección se encuentra vacío).*
  - `MSG-ERR-047B`: *"La latitud es obligatoria"* / *"Ingrese un valor numérico válido"*  
    *(Validación emitida si el campo latitud está vacío o no contiene un formato decimal válido).*
  - `MSG-ERR-047C`: *"La longitud es obligatoria"* / *"Ingrese un valor numérico válido"*  
    *(Validación emitida si el campo longitud está vacío o no contiene un formato decimal válido).*
  - `MSG-ERR-047D`: *"El departamento es obligatorio"*  
    *(Validación emitida si no se ha seleccionado un departamento).*
  - `MSG-ERR-047E`: *"La pronvica es obligatoria"*  
    *(Validación emitida si no se ha seleccionado una provincia).*
  - `MSG-ERR-047F`: *"El distrito es obligatorio"*  
    *(Validación emitida si no se ha seleccionado un distrito).*
  - `MSG-ERR-047G`: *"El centro poblado es obligatorio"*  
    *(Validación emitida si no se ha seleccionado un centro poblado).*
  - `MSG-ERR-047H`: *"El M.S.N.M es obligatorio"* / *"Ingrese un valor numérico válido"*  
    *(Validación emitida si la altitud sobre el nivel del mar no se ha especificado).*
  - `MSG-ERR-047I`: *"La ubicación de torre es obligatoria"*  
    *(Validación emitida si no se ha definido si el emplazamiento es Indoor u Outdoor).*
  - `MSG-ERR-047J`: *"La clasificación de torre es obligatoria"*  
    *(Validación condicional emitida si la ubicación es Outdoor y la clasificación no se ha seleccionado).*
  - `MSG-ERR-047K`: *"El tipo de torre es obligatorio"*  
    *(Validación condicional emitida si la ubicación es Outdoor y el tipo de torre no se ha seleccionado).*
  - `MSG-ERR-047L`: *"La altura de torre es obligatoria"* / *"La altura de torre debe ser mayor a 1."*  
    *(Validación emitida si la altura de torre está vacía o es menor a 1 metro para sitios Greenfield).*
  - `MSG-ERR-047M`: *"La altura de edificio es obligatoria"* / *"La altura de edificio debe ser mayor a 2."*  
    *(Validación condicional emitida si la clasificación es Rooftop y la altura de edificio está vacía o es menor a 2 metros).*
  - `MSG-ERR-047N`: *"El mimetizado  es obligatorio"*  
    *(Validación emitida si no se ha seleccionado la opción de mimetizado).*
  - `MSG-ERR-047O`: *"El tipo de mimetizado es obligatorio"*  
    *(Validación emitida si no se ha seleccionado la categoría de tipo de mimetizado).*
  - `MSG-ERR-047P`: *"Porfavor cargue/suba su archivo"*  
    *(Validación bloqueante emitida si el usuario intenta finalizar sin haber adjuntado el archivo FVT/TSS).*
  - `MSG-ERR-047Q`: *"Formato no soportado"*  
    *(Validación emitida si el archivo adjunto no corresponde a las extensiones .pdf, .doc, .docx, .xls, .xlsx, .zip, .csv).*
  - `MSG-ERR-047R`: *"El archivo excede el limite de tamaño, por favor cargue otro archivo."* / *"El archivo es muy grande"*  
    *(Bloqueo por sobrepasar el límite de tamaño de 5 MB).*
  - `MSG-ERR-047S`: *"No puede realizar esta acción."*  
    *(Bloqueo emitido si el usuario carece de permisos o intenta enviar una acción fuera del ciclo de vida válido).*
  - `MSG-ERR-047T`: *"Algo salió mal, por favor intente nuevamente."* / *"Ocurrio un error inesperado, porfavor intente de nuevo. Si el problema persiste, contacte a soporte"*  
    *(Mensaje de excepción general ante fallas de infraestructura o comunicación de red).*
- ⚠️ **Mensajes sugeridos:**
  - `MSG-ERR-047U`: *"No se pudo conectar con el servicio de mapas interactivos. Puede continuar ingresando las coordenadas manualmente."* (Notificación no bloqueante en caso de indisponibilidad del proveedor de mapas).

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario As-Is de Registro de Gestión de Búsqueda (Drawer "ATENDER")
* **Archivo local:** [`assets/gestion_busqueda_formulario_registro_busqueda_saneamiento.png`](assets/gestion_busqueda_formulario_registro_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra el formulario lateral desplegable (Drawer) abierto sobre la bandeja de Gestión de Búsqueda:
  - En la parte superior derecha se titula **`ATENDER`** con el control de cierre (`X`).
  - La primera fila de cabecera despliega en tres tarjetas de solo lectura:
    - **`CODIGO SEGUIMIENTO`** con el valor asignado (ej. `CSR-TOR-COLO-2026&09-706-2`).
    - **`NOMBRE DE ESTACIÓN`** con la denominación planificada (ej. `MUELLE_PISCO_REEM`).
    - **`ESTADO VALIDACIÓN`** con el badge del estado actual.
  - El primer bloque **`UBICACIÓN`** agrupa:
    - Primera fila: `Dirección *`, `Latitud *` y `Longitud *` (con botón de asistencia para despliegue de mapa con PIN arrastrable).
    - Segunda fila: Selectores de `Departamento *`, `Provincia **` y `Distrito **`.
    - Tercera fila: `Centro Poblado **` (con tooltip informativo), `Código Ubigeo **` (deshabilitado), `Tipo de zona **` (deshabilitado) y `M.S.N.M *`.
    - Cuarta fila: Switch interactivo manual `Alrededor centro penitenciario?` con icono de información.
  - El segundo bloque **`TORRE`** agrupa:
    - Primera fila: `Ubicación de torre *`, `Clasificación de torre **` y `Tipo de torre **`.
    - Segunda fila: `Altura de torre(m)*`, `Altura de edificio(m)*`, `Mimetizado tipo *` y `Mimetizado *`.
  - El tercer bloque **`DATOS COMPLEMENTARIOS`** agrupa:
    - Control de carga `Subir archivo *` con botón de selección y texto indicador `(.xlsx,.xls,.pdf,.doc,docx,.csv,.zip) (5MB máx)`.
  - En la esquina inferior derecha se sitúa el botón primario de acción **`FINALIZAR`** en tono púrpura corporativo.
* **Comportamiento esperado en el nuevo sistema:** Replicar la distribución de campos optimizando la experiencia con Angular 17+ (Material Design / Tailwind), integrando el mapa interactivo con PIN arrastrable que sincroniza coordenadas y sugiere el centro poblado conservando la entrada manual directa por teclado, manteniendo el switch penitenciario manual y almacenando únicamente la última versión activa de FVT/TSS.

### Referencia Visual 02: Bandeja de Gestión de Búsqueda (Sub-pestaña REGISTRO)
* **Archivo local:** [`assets/gestion_busqueda_listado_registro_busqueda_saneamiento.png`](assets/gestion_busqueda_listado_registro_busqueda_saneamiento.png)  
* **Tipo de Referencia:** `[Sistema Actual - As-Is / Bandeja Operativa]`  
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Muestra la bandeja principal de la Etapa 3 (`GESTIÓN DE BÚSQUEDA`) en el sistema legacy:
  - En la barra superior de 8 etapas se visualiza activa en tono magenta la pestaña `GESTIÓN DE BÚSQUEDA`.
  - Debajo se presentan las dos sub-pestañas operativas: `REGISTRO` (activa en morado) y `VALIDACIÓN`.
  - En la barra de filtros se disponen: inputs para `Codigo Seguimiento`, `Nombre Estación`, selector de `Estado RF(TSS/FVT)` y el botón púrpura `FILTRAR`.
  - Debajo figura la leyenda explicativa con los badges de estado: `PENDIENTE VALIDACIÓN` (ámbar), `VALIDADO` (verde azulado), `DEVUELTO` (azul índigo), `RECHAZADO` (rojo) y `POR ATENDER EECC` (gris).
  - La tabla paginada lista los candidatos asignados con las columnas `Menú` (ícono `⋮` que abre el Drawer de atención), `Cod. Seguimiento`, `Código Req. Alta`, `Nombre de Estación`, `Tipo de estación`, `Empresa responsable` y `Estado de req. alta`.
* **Comportamiento esperado en el nuevo sistema:** Mantener la agilidad de búsqueda en grilla con ordenamiento por columnas, filtros persistentes en URL y diseño responsive adaptado a pantallas móviles para técnicos de campo.

---

## 7. Referencias Documentales y Trazabilidad

- **Flujo Oficial de Proceso Digitalizado:**  
  - Flujo específico de la etapa: `02_contexto/flujos/sites_inventory/gestion_busqueda.md` (`FLUJO-SIT-GES-BUS`).  
  - Flujo macro E2E de Búsqueda y Saneamiento: `02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md` (`FLUJO-SIT-BYS`).
- **Glosario y Lenguaje Ubicuo (DDD):**  
  - Términos del Dominio Sites Inventory: `01_glosario/dominios/sites_inventory.md` (`Código de Seguimiento`, `FVT / TSS`, `Greenfield`, `Rooftop`, `Torrero`, `Contratista`, `Candidato`).  
  - Catálogo de Actores y Permisos RBAC: `01_glosario/dominios/usuarios.md` (Roles: `Torrero`, `Contratista`, `DESPLIEGUE_MOVIL_CONTRATAS`, `Administrador`; Permisos: `Registrar RF`, `Editar RF`).
- **Catálogo Oficial de Reglas de Negocio:**  
  - Reglas del Dominio Sites Inventory: `01_glosario/reglas_negocio/sites_inventory.md` (`RN-SIT-019`, `RN-SIT-020`, `RN-SIT-025`, `RN-SIT-026`, `RN-SIT-034`, `RN-SIT-035`, `RN-SIT-036`).  
  - Reglas Transversales: `01_glosario/reglas_negocio/globales.md` (`RN-GLO-001`, `RN-GLO-002`, `RN-GLO-004`, `RN-GLO-005`).
- **Épica Madre y Matriz Operacional:**  
  - Épica Madre: `HL-SIT-003` (Gestión E2E de Búsqueda y Saneamiento de Sitios).  
  - Macro-proceso SSOT: `HL-140` en `02_contexto/matriz_procesos_operaciones.csv`.  
  - Matriz del Dominio: Fila 47 (`HU-SIT-047`) en `02_contexto/matrices/matriz_sites_inventory.csv`.
- **Dependencias Funcionales Directas:**  
  - Pre-requisito: `HU-SIT-046` (Recepción, Designación de Sitio y Generación de Código de Seguimiento).  
  - Continuación Operativa: `HU-SIT-048` (Validación de Gestión de Búsqueda, Generación Automática de Código Único y Registro de Celdas/Sectores Físicos).  
  - Hito Posterior: `HU-SIT-049` (Gestión de Proyecto - Anteproyecto para Flujo Torrero) o `HU-SIT-051` (Gestión Administrativa - Licencias para Flujo Contratista).
- **Entorno Web Legacy Origen:**  
  - PATH Base: `/search-sanitation/` (Módulo: `BÚSQUEDA & SANEAMIENTO` $\rightarrow$ Pestaña 3: `GESTIÓN DE BÚSQUEDA` $\rightarrow$ Sub-pestaña: `REGISTRO` $\rightarrow$ Drawer: `ATENDER`).
