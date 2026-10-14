---
flow_id: "FL-FIJ-RT-BANIMADRE"
name: "Flujo de Gestión y Bandeja de Registro de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-225"
    - "HU-FIJ-226"
    - "HU-FIJ-227"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banIMadre"
  permission_db_id: 285
  controller: "controllers/cf_itemplan_madre/C_bandeja_registro.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo de Gestión y Bandeja de Registro de Itemplan Madre en Obras Públicas (`/banIMadre`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_itemplan_madre/C_bandeja_registro.php`  
> **Permiso ID:** `285` | **Ruta:** `/banIMadre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-225`, `HU-FIJ-226`, `HU-FIJ-227`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, auditoría de vinculaciones hijas y actualización de cartas, metadatos y prioridades presupuestales para proyectos de Obras Públicas agrupados bajo la jerarquía de **Itemplan Madre** e **Itemplan Hijos**.

* **Ruta de Acceso Web Legacy:** `banIMadre` (`cf_itemplan_madre/C_bandeja_registro.php`).
* **Vista Principal Legacy:** `vf_itemaplan_madre/v_bandeja_registro.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285` (Submódulo dependiente del menú `298 - O. Publicas`).
* **Objetivo de Negocio:** Proveer a los gestores de infraestructura y coordinadores de obras públicas una consola centralizada para auditar los expedientes de Itemplan Madre registrados, inspeccionar la relación y costos de obras hijas vinculadas (`planobra`), verificar la asignación presupuestal PEP y actualizar cartas de solicitud estatal en formato PDF junto con el Código Único de Inversión (CUI).

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Obras Públicas (TDP)** | Consulta y audita expedientes macro de obras públicas, actualiza datos de cliente estatal, número de carta, CUI y asigna prioridad presupuestal. |
| **Coordinador / Supervisor de Contratista (EECC)** | Revisa la relación de obras hijas asignadas, verifica los acumulados de costos de materiales y mano de obra, y coordina avances en campo. |
| **Sistema PlanObra / Core Fija** | Valida sesión RBAC con Permiso DB 285, procesa la carga documental en almacenamiento local o S3, y sincroniza la asignación de Elementos PEP en SAP ERP. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Expedientes Madre en Grilla Principal

Esta modalidad inicial permite al gestor inspeccionar la bandeja de expedientes macro registrados, buscar por código exacto y revisar indicadores generales.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `inputItemplanMadre` | Código Itemplan Madre | Input de Texto | Entrada del usuario | `onchange` / `keypress` | Código maestro alfanumérico único (`M-XX-XX-XXX`) de hasta 15 caracteres. |
| `btnConsultar` | CONSULTAR | Botón Primario | Acción manual | `onClick` | Invoca `busqItemplanMadre()` enviando petición AJAX a `/busqItemplaMadre`. |
| `btnNuevoItemMadre` | Nuevo Itemplan Madre | Enlace / Botón | Enrutamiento | `onClick` | Redirige en nueva pestaña a `getItemplanMadre` para registrar un nuevo expediente. |
| `data-table` | Grilla de Itemplans Madre | Tabla Interactiva | `getDataTablaItemMadre` | Paginación / Click | Muestra Itemplan Madre, CUI, Hijos, Nombre, PEP, Proyecto, Subproyecto, Prioridad, Monto, OC, Carta y Estado. |
| `btnVerHijos` | Ver Itemplan Hijos | Icono Fila (`zmdi-eye`) | Fila seleccionada | `onClick` | Invoca `modalItemplanHijos(itemplan_m)` y abre el modal `#modalItemplanHijos`. |
| `btnEditPrioridad` | Editar Prioridad / Carta | Icono Fila (`zmdi-edit`) | Fila seleccionada | `onClick` | Abre el modal `#modalEditarConPrioridad` mediante `modalConPrioridad` o `modalSinPrioridad`. |
| `btnDescargarCarta` | Descargar Carta PDF | Icono Fila (`zmdi-download`) | `itemplan_madre.carta_pdf` | `onClick` | Descarga el archivo PDF oficial asociado al expediente de obra pública. |

### 2.2 Modalidad Inspección de Obras Hijas y Análisis de Costos en `#modalItemplanHijos`

Esta modalidad permite auditar el desglose de los Itemplan Hijos asociados a la obra madre, calculando acumulados de materiales y mano de obra.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalItemplanHijos` | Detalle Itemplan Hijos | Contenedor Modal | Invocado por fila | Apertura modal | Carga el listado de hijos y costos acumulados mediante `/lstItemplanHijo`. |
| `data-table2` | Tabla Detalle de Obras Hijas | Tabla Interactiva | `hijosItemMadreDetalle` | Renderizado | Columnas: Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado, Costo Materiales y Costo MO. |
| `btnAnalisisEconomico` | Ver Análisis Económico | Icono Detalle (`zmdi-money`) | Fila de hijo | `onClick` | Abre en nueva pestaña `/getAnalisisEconomico?itemplan=[itemplan]` para desglose de partidas. |
| `lblTotalMateriales` | Total Costo Materiales | Pie de Tabla (`tfoot`) | `montoToltalMA` | Cálculo automático | Suma total acumulada de materiales de todos los hijos vinculados. |
| `lblTotalManoObra` | Total Mano de Obra | Pie de Tabla (`tfoot`) | `montoToltalMO` | Cálculo automático | Suma total acumulada de mano de obra de todos los hijos vinculados. |

### 2.3 Modalidad Edición de Metadatos, CUI y Carta PDF en `#modalEditarConPrioridad`

Esta modalidad permite actualizar la información administrativa del expediente madre, subir la carta oficial en PDF y definir la prioridad presupuestal.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalEditarConPrioridad` | Editar Carta de Itemplan Madre | Contenedor Modal | Invocado por fila | Apertura modal | Carga metadatos mediante `/getIP` (`getEditItemplanMadre`). |
| `textNombreMadre` | Nombre del Proyecto Madre | Input de Texto | `itemplan_madre.nombre` | Entrada de texto | Denominación oficial del proyecto de obra pública. |
| `inputCUI` | Código Único de Inversión (CUI) | Input de Texto | `itemplan_madre.cui` | Entrada de texto | Identificador obligatorio del proyecto registrado ante el Estado. |
| `inputNomCli` | Nombre del Cliente / Entidad | Input de Texto | `de.nombre_cliente` | Entrada de texto | Entidad pública requirente (Municipalidad, Gobierno Regional, MTC, etc.). |
| `inputNumCar` | Número de Carta Oficial | Input de Texto | `de.numero_carta` | Entrada de texto | Número de oficio o expediente oficial del requerimiento de interferencia. |
| `fecRecepcion` | Fecha de Recepción | Selector de Fecha | `de.fecha_recepcion` | `onchange` | Fecha formal de recepción física o digital del oficio. |
| `fileuploadOP` | Adjuntar Carta Oficial (PDF) | Selector de Archivo | Almacenamiento local | `onchange` | Documento digital en formato PDF con tamaño máximo de 10 MB. |
| `selectPrioridad` | Prioridad Presupuestal | Desplegable (Select) | Catálogo prioridades | `onchange` | `1`: Con Prioridad (asigna PEP SAP), `2`: Sin Prioridad. |
| `textMonto` | Monto Estimado de Obra | Input Numérico | `itemplan_madre.costoEstimado` | Entrada de texto | Presupuesto referencial de la obra pública. |
| `btnUpdateCP` | Actualizar Expediente | Botón Primario | Formulario modal | `onClick` | Envía petición a `/updateCprio` o `/updateSprio` mediante multipart/form-data. |

---

## 3. Diagrama del Flujo de Proceso

El siguiente diagrama detalla la orquestación integral del proceso de consulta, inspección de obras hijas y actualización de cartas y metadatos del Itemplan Madre:

```mermaid
flowchart TD
    Start(["Inicio: Usuario accede a /banIMadre"]) --> AuthCheck{"¿Usuario posee Permiso 285?"}
    
    AuthCheck -- No --> DenyAccess["Redireccionar a Pantalla de Login con Error de Acceso"]
    DenyAccess --> EndDenied(["Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadView["Cargar Vista v_bandeja_registro.php y Controles"]
    LoadView --> UserAction{"¿Qué gestión desea realizar el usuario?"}
    
    UserAction -- "Consultar / Filtrar" --> InputCode["Ingresar Código de Itemplan Madre en #inputItemplanMadre"]
    InputCode --> ClickSearch["Presionar Botón 'CONSULTAR'"]
    ClickSearch --> ExecSearch["Enviar Petición AJAX a /busqItemplaMadre"]
    ExecSearch --> QueryMadre["Consultar itemplan_madre JOIN detalle_obras_publicas"]
    QueryMadre --> RenderGrid["Renderizar Grilla Principal de Obras Madre (#data-table)"]
    
    RenderGrid --> RowAction{"¿Qué acción se ejecuta en la fila?"}
    
    RowAction -- "Ver Hijos" --> ClickHijos["Click en 'Ver Itemplan Hijos'"]
    ClickHijos --> FetchHijos["Enviar Petición AJAX a /lstItemplanHijo"]
    FetchHijos --> QueryChildren["Consultar planobra, subproyecto y calcular costos en planobra_po"]
    QueryChildren --> OpenModalHijos["Desplegar Modal #modalItemplanHijos con Grilla #data-table2"]
    OpenModalHijos --> ViewEconomic{"¿Desea ver Análisis Económico?"}
    ViewEconomic -- Sí --> OpenEco["Abrir /getAnalisisEconomico en Nueva Pestaña"]
    ViewEconomic -- No --> CloseHijos["Cerrar Modal de Hijos"]
    
    RowAction -- "Descargar Carta" --> CheckCarta{"¿Existe archivo PDF registrado?"}
    CheckCarta -- No --> AlertNoPdf["Mostrar Alerta: 'SIN PDF PARA DESCARGAR'"]
    CheckCarta -- Sí --> DownloadPdf["Descargar archivo oficial PDF de la obra"]
    
    RowAction -- "Editar Expediente" --> ClickEdit["Click en 'Editar Prioridad / Carta'"]
    ClickEdit --> FetchIP["Enviar Petición AJAX a /getIP"]
    FetchIP --> OpenModalEdit["Cargar Datos en Modal #modalEditarConPrioridad"]
    OpenModalEdit --> FillForm["Actualizar CUI, Cliente, Número de Carta y adjuntar PDF"]
    FillForm --> SubmitEdit["Enviar Formulario a /updateCprio o /updateSprio"]
    SubmitEdit --> ValidateDoc{"¿Archivo PDF válido y CUI presente?"}
    
    ValidateDoc -- No --> ShowValError["Notificar Error de Validación en Pantalla"]
    ValidateDoc -- Sí --> PersistData["Guardar archivo en disco y actualizar itemplan_madre en BD"]
    PersistData --> CheckPEP{"¿Se seleccionó Con Prioridad (idPrioridad=1)?"}
    CheckPEP -- Sí --> BindPEP["Vincular PEP SAP mediante createOCByItemplanMadre"]
    CheckPEP -- No --> NotifySuccess["Notificar Actualización Exitosa"]
    BindPEP --> NotifySuccess
    
    NotifySuccess --> RefreshGrid["Recargar Grilla de Obras Madre"]
    CloseHijos --> RefreshGrid
    AlertNoPdf --> RefreshGrid
    ShowValError --> OpenModalEdit
    RefreshGrid --> EndFlow(["Fin del Flujo Operativo"])
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

La interacción entre el navegador web, el controlador CodeIgniter, la base de datos MySQL y el almacenamiento documental se ilustra en el siguiente diagrama:

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Obras Públicas
    participant UI as Navegador Web (v_bandeja_registro)
    participant Ctrl as Controlador (C_bandeja_registro)
    participant Model as Modelo (m_bandeja_registro)
    participant DB as Base de Datos MySQL
    participant Storage as Almacenamiento Local / S3

    Operador->>UI: Accede a ruta /banIMadre
    UI->>Ctrl: GET /banIMadre
    Ctrl->>Ctrl: Validar sesión y Permiso ID 285
    Ctrl->>Model: updateCuiField()
    Ctrl->>UI: Renderizar vista v_bandeja_registro.php con grilla inicial
    
    Operador->>UI: Ingresa Itemplan Madre y presiona "CONSULTAR"
    UI->>Ctrl: POST /busqItemplaMadre (itemplanMadre)
    Ctrl->>Model: getDataTablaItemMadre(itemplanMadre)
    Model->>DB: SELECT en itemplan_madre, subproyecto, empresacolab y detalle_obras_publicas
    DB-->>Model: Retornar expediente de obras madre
    Model-->>Ctrl: Dataset de expedientes madre
    Ctrl->>Model: cantidadItemplanHijos(itemplan_m)
    Model->>DB: SELECT COUNT(*) FROM planobra WHERE itemPlanPE = ?
    DB-->>Model: Conteo de obras hijas
    Ctrl-->>UI: JSON { tablaItemMadre: html_grilla, error: 0 }
    UI-->>Operador: Visualiza proyectos en grilla #data-table

    Operador->>UI: Presiona botón "Ver Itemplan Hijos"
    UI->>Ctrl: POST /lstItemplanHijo (itemplanMadre)
    Ctrl->>Ctrl: Validar formato con Cobra::validarFormatoIPMadre
    Ctrl->>Model: hijosItemMadreDetalle(itemplanMadre)
    Model->>DB: SELECT en planobra, subproyecto, empresacolab y estadoplan
    DB-->>Model: Lista de obras hijas
    Ctrl->>Model: montoToltal(itemPlan)
    Model->>DB: SELECT SUM de materiales y mano de obra en planobra_po y web_unificada
    DB-->>Model: Subtotales de costos por hijo
    Ctrl-->>UI: JSON { tablaItemHijos: html_modal, error: 0 }
    UI-->>Operador: Despliega modal #modalItemplanHijos con costos acumulados

    Operador->>UI: Presiona botón "Editar Prioridad / Carta"
    UI->>Ctrl: POST /getIP (itemplanMadre)
    Ctrl->>Model: getEditItemplanMadre(itemplanMadre)
    Model->>DB: SELECT datos de cabecera y detalle de la obra madre
    DB-->>Model: Registro de la obra madre
    Ctrl-->>UI: JSON { datos: objData, error: 0 }
    UI-->>Operador: Abre modal #modalEditarConPrioridad con datos cargados

    Operador->>UI: Actualiza CUI, Cliente, Carta PDF y presiona "Actualizar"
    UI->>Ctrl: POST /updateCprio o /updateSprio (multipart/form-data)
    Ctrl->>Storage: Guardar archivo PDF en /uploads/obra_publica/[itemplanM]/
    Storage-->>Ctrl: Confirmación de archivo guardado
    Ctrl->>Model: countItemplanMadre(itemplanM)
    Model->>DB: SELECT COUNT(*) FROM itemplan_madre_detalle_obras_publicas
    DB-->>Model: Retornar conteo (0 o 1)
    alt Detalle No Existe
        Ctrl->>Model: saveDetalleObraPublica(objRegDetalle)
        Model->>DB: INSERT INTO itemplan_madre_detalle_obras_publicas
    else Detalle Existe
        Ctrl->>Model: updateConPrioridadDetalle(objRegDetalle, itemplanM)
        Model->>DB: UPDATE itemplan_madre_detalle_obras_publicas
    end
    Ctrl->>Model: updateConPrioridad(objReg, itemplanM)
    Model->>DB: UPDATE itemplan_madre SET nombre, cui, carta_pdf, fecha_upd
    DB-->>Model: Confirmación de actualización
    Ctrl-->>UI: JSON { error: 0, msj: "Actualización exitosa" }
    UI-->>Operador: Notificación SweetAlert de éxito y recarga de grilla
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida las validaciones, códigos de excepción y mensajes del catálogo SSOT aplicables a la bandeja de registro de Itemplan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-661` | Advertencia | *"El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-XX-XX-XXX."* | Error de sintaxis en el código de obra madre evaluado por `Cobra::validarFormatoIPMadre`. | Corregir el código ingresado asegurando el formato alfanumérico normado. |
| `MSG-FIJ-662` | Informativo | *"No se encontraron expedientes de Itemplan Madre para el código consultado."* | La búsqueda en `itemplan_madre` no retornó registros para el criterio ingresado. | Verificar el código de obra madre o registrar un nuevo expediente. |
| `MSG-FIJ-663` | Advertencia | *"SIN PDF PARA DESCARGAR"* | El usuario pulsa el icono de descarga de carta pero la obra no cuenta con archivo PDF adjunto. | Editar el expediente madre y adjuntar la carta oficial en formato PDF. |
| `MSG-FIJ-664` | Error | *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF de hasta 10 MB."* | Extensión no permitida o tamaño excesivo detectado por la librería de carga documental. | Seleccionar un archivo `.pdf` optimizado que cumpla con los límites de tamaño. |
| `MSG-FIJ-665` | Bloqueante | *"El Código Único de Inversión (CUI) es requerido para actualizar obras públicas."* | Intento de guardar la edición del expediente madre dejando el campo `#inputCUI` vacío. | Ingresar el código CUI oficial emitido por el Estado Peruano. |
| `MSG-FIJ-666` | Éxito | *"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."* | Ejecución exitosa de la mutación en `itemplan_madre` y `detalle_obras_publicas`. | Cerrar la ventana modal y continuar con la gestión del expediente. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola `/banIMadre` y a sus operaciones transaccionales exige que el usuario posea el permiso `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285` en su perfil de sesión.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda actualización de metadatos, carga de archivos PDF y reajuste de prioridad debe registrar el identificador del usuario (`usu_upd`), la estampa temporal (`fecha_upd`) y la justificación del cambio en la bitácora del sistema.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Los acumulados económicos de materiales y mano de obra del expediente madre se calculan a partir de la sumatoria de las partidas ejecutadas en cada Itemplan Hijo vinculado en `planobra_po`.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La consulta de obras hijas en `#modalItemplanHijos` debe reflejar de forma independiente los costos de materiales y mano de obra para permitir auditorías técnicas diferenciadas.
* **RN-FIJ-017 (Integridad de Documentos PDF de Obras Públicas):** Toda carta o resolución de entidad pública cargada mediante `updateConPrioridad` o `updateSinPrioridad` debe ser un archivo binario `.pdf` válido almacenado en el repositorio oficial de obras públicas.
* **RN-FIJ-018 (Consistencia de Estados del Plan de Obra):** Toda obra pública administrada en la bandeja debe contar obligatoriamente con el registro de su Código Único de Inversión (CUI), número de carta de solicitud y entidad cliente estatal para ser elegible de asignación presupuestal PEP.
* **RN-FIJ-019 (Bloqueo de Modificación tras Liberación):** Una vez que un expediente madre cuenta con Orden de Compra generada y aprobada en SAP ERP, las modificaciones de prioridad y CUI quedan restringidas y requieren autorización de la jefatura de Obras Públicas.
* **RN-FIJ-020 (Correlación de Código de Obra Pública):** Los códigos de Itemplan Madre deben cumplir estrictamente con la estructura canónica `M-XX-XX-XXX`, manteniendo correspondencia unívoca con el expediente administrativo del proyecto.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Búsqueda de Expedientes de Itemplan Madre [HU-FIJ-225]
* **Propósito Operativo:** Proveer una consola reactiva y grilla interactiva para auditar los expedientes madre de obras públicas, consultar por código de obra y revisar indicadores de estado, PEP y Órdenes de Compra.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obras Públicas y Permiso DB 285. Código opcional de Itemplan Madre en `#inputItemplanMadre`.
* **Lógica de Decisión:** Valida sesión activa. Consulta `itemplan_madre` relacionando subproyecto, proyecto, EECC, estado de plan y detalle de obras públicas. Por cada registro, consulta la cantidad de obras hijas asociadas mediante `cantidadItemplanHijos`.
* **Resultado y Efecto:** Despliegue de la tabla `#data-table` con paginación en servidor, badges de prioridad y botones de acción para ver hijos, descargar carta o editar expediente.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_registro/consultaTablaItemplanMadre`, `getTbItemsMadre` y la vista inicial `v_bandeja_registro.php`.

#### Capacidad 2: Inspección y Desglose Financiero de Obras Hijas [HU-FIJ-226]
* **Propósito Operativo:** Proveer un modal interactivo para inspeccionar individualmente los Itemplan Hijos vinculados al expediente madre, evaluando los costos acumulados de materiales y mano de obra.
* **Criterios de Entrada:** Selección del icono "Ver Itemplan Hijos" en una fila de la grilla principal.
* **Lógica de Decisión:** Valida el formato del código con `Cobra::validarFormatoIPMadre`. Consulta `planobra` para obtener las obras hijas y totaliza los costos de materiales (`montoToltalMA`) y mano de obra (`montoToltalMO`) desde `planobra_po` y `web_unificada`.
* **Resultado y Efecto:** Despliegue del modal `#modalItemplanHijos` con la tabla `#data-table2`, desglose por hijo y totalizadores financieros formateados en moneda nacional.
* 📌 *Traza Legacy:* Reemplaza `hijosItemMadre`, `hijosItemMadreDetalle`, `montoToltalMA`, `montoToltalMO` y el modal `#modalItemplanHijos`.

#### Capacidad 3: Edición de Metadatos, CUI y Carga de Carta PDF [HU-FIJ-227]
* **Propósito Operativo:** Permitir la actualización de la información administrativa del expediente madre (CUI, cliente, oficio), la carga oficial de la carta PDF y la asignación de prioridad presupuestal con vinculación de Elementos PEP.
* **Criterios de Entrada:** Selección del icono de edición en la grilla principal, código CUI obligatorio, cliente, número de oficio y archivo PDF válido de hasta 10 MB.
* **Lógica de Decisión:** Recupera datos mediante `getEditItemplanMadre`. Valida que el archivo adjunto sea de tipo `application/pdf`. Si no existe registro en `itemplan_madre_detalle_obras_publicas`, ejecuta inserción; si existe, actualiza. Si se define prioridad presupuestal con indicador 1, invoca `createOCByItemplanMadre` para vincular la PEP SAP.
* **Resultado y Efecto:** Persistencia en base de datos, almacenamiento del archivo PDF en el servidor y actualización reactiva de la grilla de obras madre.
* 📌 *Traza Legacy:* Reemplaza `getEditItemplanMadre`, `updateConPrioridad`, `updateSinPrioridad` y el formulario modal `#modalEditarConPrioridad`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Asignación y Certificación de Obras Públicas:** Consume los expedientes madre actualizados con CUI y carta oficial para proceder a la emisión de Órdenes de Compra.
2. **Sistema SAP ERP / Finanzas:** Registra los compromisos presupuestales en los Elementos PEP asignados a los expedientes con prioridad.
3. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Refleja la pertenencia jerárquica de cada Itemplan Hijo respecto a su Itemplan Madre.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Búsqueda Exitosa de Expediente Madre por Código Exacto (Happy Path)**
  * **Dado que** el Gestor de Obras Públicas accede con Permiso DB 285 a la bandeja `/banIMadre`,
  * **Cuando** ingresa el código `M-01-24-001` en `#inputItemplanMadre` y pulsa "CONSULTAR",
  * **Entonces** el sistema valida el formato, consulta el expediente en `itemplan_madre` y renderiza la grilla `#data-table` con el CUI, cantidad de hijos vinculados, PEP1 y estado de la obra.

* **Escenario 2: Inspección de Detalle y Costos Acumulados de Obras Hijas**
  * **Dado que** el operador visualiza un expediente madre en la grilla principal,
  * **Cuando** presiona el icono "Ver Itemplan Hijos",
  * **Entonces** el sistema abre el modal `#modalItemplanHijos` desplegando la lista de obras hijas en `#data-table2` con sus estados, costos individuales y los totalizadores de materiales y mano de obra en el pie de tabla.

* **Escenario 3: Bloqueo de Actualización por Falta de CUI Obligatorio (Excepción)**
  * **Dado que** el analista edita los metadatos de una obra pública en `#modalEditarConPrioridad`,
  * **Cuando** intenta guardar los cambios dejando el campo `#inputCUI` vacío,
  * **Entonces** el sistema interrumpe el procesamiento emitiendo la alerta `MSG-FIJ-665`: *"El Código Único de Inversión (CUI) es requerido para actualizar obras públicas."* bloqueando la persistencia en la base de datos.

---

## 8. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica a 8 secciones según SKILL.md: eliminación de secciones de exportación falsas, catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-661` a `666`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-225`, `HU-FIJ-226`, `HU-FIJ-227`). |
