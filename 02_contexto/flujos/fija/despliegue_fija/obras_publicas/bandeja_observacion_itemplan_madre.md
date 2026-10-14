---
flow_id: "FL-FIJ-RT-BANIMADREOBS"
name: "Flujo de Gestión y Subsanación de Observaciones de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-222"
    - "HU-FIJ-223"
    - "HU-FIJ-224"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banIMadreObs"
  permission_db_id: 300
  controller: "controllers/cf_itemplan_madre/C_bandeja_observacion.php"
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

# Flujo de Gestión y Subsanación de Observaciones de Itemplan Madre en Obras Públicas (`/banIMadreObs`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADREOBS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_itemplan_madre/C_bandeja_observacion.php`  
> **Permiso ID:** `300` | **Ruta:** `/banIMadreObs`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-222`, `HU-FIJ-223`, `HU-FIJ-224`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, subsanación y levantamiento de observaciones en obras públicas agrupadas bajo la jerarquía de **Itemplan Madre** e **Itemplan Hijos**.

* **Ruta de Acceso Web Legacy:** `banIMadreObs` (`cf_itemplan_madre/C_bandeja_observacion.php`).
* **Vista Principal Legacy:** `vf_itemaplan_madre/v_bandeja_observacion.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300` (Submódulo dependiente del menú `298 - O. Publicas`).
* **Objetivo de Negocio:** Permitir a los gestores de planta externa y coordinadores de obras públicas auditar los Itemplan Madre cuyos proyectos hijos presentan bloqueos por observaciones de Diseño (`estado_di IN (2, 3)`) u Operaciones (`estado_ope IN (2, 3)`), gestionando la subsanación atómica de cada hijo y la actualización de metadatos/evidencias documentales (cartas de obra pública en formato PDF) para reanudar el ciclo de despliegue.

### 1.1 Alcance y Participantes del Proceso
Aplica a los **Gestores de Obras Públicas**, **Coordinadores de Planta Externa**, **Supervisores de Contratista (EECC)** y **Auditores de Calidad** autorizados en la plataforma HubLean con el Permiso DB 300.

### 1.2 Matriz RACI de Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones | Gobernanza RACI |
| :--- | :--- | :---: |
| **Gestor de Obras Públicas (TDP)** | Consulta la bandeja general, filtra por Itemplan Madre, subproyecto o rango de fechas, evalúa las observaciones levantadas y actualiza metadatos de prioridad y documentación de soporte. | **A / R** |
| **Coordinador / Supervisor de Contratista (EECC)** | Revisa el detalle de observaciones asignadas a cada Itemplan Hijo en los frentes de diseño y campo, subsana los impedimentos técnicos y registra el descargo con evidencia para validación. | **R** |
| **Sistema PlanObra / Core Fija** | Evalúa la integridad de estados de los Itemplan Hijos (`itemplan_vali_madre`), ejecuta transiciones automáticas al resolver observaciones y valida la existencia de partidas y presupuestos asociados. | **S** |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Itemplan Madre Observados

Esta modalidad inicial permite al gestor consultar el inventario de proyectos madre que contienen incidencias técnicas en sus subproyectos hijos.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `txtItemPlanMadre` | Itemplan Madre | Input de Texto | Entrada del usuario | `onchange` / `keypress` | Búsqueda por código alfanumérico exacto de 13 dígitos (`itemplan_madre`). |
| `txtNombrePlanMadre` | Nombre del Proyecto | Input de Texto | Entrada del usuario | `onchange` | Búsqueda por coincidencia parcial de texto en denominación de obra pública. |
| `cmbSubProyecto` | Subproyecto | Desplegable (Select) | `subproyecto` filtrado | `onchange` | Selección opcional de tipología de obra pública o cliente mandante. |
| `txtFecInic` | Fecha Inicio | Selector de Fecha | Entrada del usuario | `onchange` | Rango inicial de creación de la obra. |
| `txtFecFin` | Fecha Fin | Selector de Fecha | Entrada del usuario | `onchange` | Rango final de búsqueda. Debe ser mayor o igual a `txtFecInic`. |
| `btnBuscar` | Filtrar Proyectos | Botón Primario | Acción manual | `onClick` | Invoca endpoint `busqItemplaMadreConObs` para recargar tabla dinámica `#tablaItemplanMadre`. |
| `btnLimpiar` | Limpiar Filtros | Botón Secundario | Acción manual | `onClick` | Blanquea campos de búsqueda y restablece la grilla al estado por defecto. |
| `tablaItemplanMadre` | Grilla de Itemplan Madre | Tabla Interactiva | `consultaTablaItemplanMadre` | Paginación / Click | Muestra Itemplan Madre, Nombre, Subproyecto, Cantidad de Hijos Observados y Acciones. |
| `btnVerHijos` | Ver Hijos Observados | Botón Acción Fila | Icono en grilla | `onClick` | Extrae `itemplanMadre` y abre modal `#modalItemplanHijos` mediante `lstItemplanHijoObs`. |
| `btnEditarPrioridad` | Editar Metadatos / Prioridad | Botón Acción Fila | Icono en grilla | `onClick` | Abre modal `#modalEditarConPrioridad` o `#modalEditarSinPrioridad` según tipología. |

### 2.2 Modalidad Revisión y Subsanación de Itemplan Hijos en Modal `#modalItemplanHijos`

Esta modalidad permite inspeccionar los Itemplan Hijos vinculados al Itemplan Madre seleccionado, verificando si la observación proviene del frente de Diseño o del frente de Operaciones y registrando el descargo técnico.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalItemplanHijos` | Detalle de Obras Hijas | Contenedor Modal | Invocado por fila | Apertura modal | Carga el listado de hijos asociados mediante `lstItemplanHijoObs`. |
| `lblItemMadreModal` | Código Itemplan Madre | Texto Informativo | Fila seleccionada | Visualización | Identificador padre del lote de obras públicas bajo evaluación. |
| `tblHijosObservados` | Listado de Itemplan Hijos | Tabla Detalle | `hijosItemMadre` | Renderizado | Columnas: Itemplan Hijo, Nombre, Estado Plan, Obs Diseño, Obs Operaciones, Acciones. |
| `badgeObsDiseno` | Estado Obs Diseño | Etiqueta de Estado | `itemplan_vali_madre.estado_di` | Visualización | `0`: Sin Obs, `1`: Aprobado, `2`: Observado, `3`: En Subsanación. |
| `badgeObsOperaciones` | Estado Obs Operaciones | Etiqueta de Estado | `itemplan_vali_madre.estado_ope` | Visualización | `0`: Sin Obs, `1`: Aprobado, `2`: Observado, `3`: En Subsanación. |
| `btnValidarHijo` | Subsanar / Validar Obra | Botón Acción Detalle | Fila de hijo | `onClick` | Abre modal `#modalVali` para registrar el dictamen de levantamiento de observación. |
| `modalVali` | Validación de Itemplan Hijo | Contenedor Modal | Invocado por hijo | Apertura modal | Formulario de dictamen técnico para el Itemplan Hijo individual. |
| `txtObsDescargo` | Detalle de Subsanación | Área de Texto | Entrada del usuario | Entrada de texto | Justificación técnica obligatoria del levantamiento de la observación (`itObs`). |
| `cmbAccionObs` | Dictamen de Validación | Desplegable (Select) | Catálogo de dictamen | `onchange` | Opciones: `Aprobar Subsanación` o `Reiterar Observación`. |
| `btnGuardarValidacion` | Guardar Dictamen | Botón Primario | Formulario modal | `onClick` | Envía petición a endpoint `itObs` para actualizar `itemplan_vali_madre`. |

### 2.3 Modalidad Actualización y Carga de Evidencia PDF `#modalEditarConPrioridad`

Esta modalidad permite modificar los metadatos de programación de la obra madre (prioridades, fechas comprometidas y carga de la carta PDF oficial de la entidad requirente).

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalEditarConPrioridad` | Edición de Itemplan Madre | Contenedor Modal | Fila seleccionada | Apertura modal | Carga datos de `itemplan_madre_detalle_obras_publicas`. |
| `txtNumeroCarta` | Número de Carta Entidad | Input de Texto | Registro madre | Entrada de texto | Identificador oficial del documento remitido por la entidad pública mandante. |
| `fileCartaPdf` | Carta Oficial (PDF) | Selector de Archivo | Almacenamiento local | `onchange` | Archivo obligatorio en formato `.pdf` con tamaño máximo de 10 MB. |
| `txtFechaEmision` | Fecha Emisión Carta | Selector de Fecha | Entrada del usuario | `onchange` | Fecha en la que la entidad emite el requerimiento de obra pública. |
| `cmbPrioridadObra` | Nivel de Prioridad | Desplegable (Select) | Catálogo prioridades | `onchange` | Clasificación operativa: `ALTA`, `MEDIA`, `BAJA`. |
| `btnActualizarPrioridad` | Guardar Cambios | Botón Primario | Formulario modal | `onClick` | Invoca endpoint `updateCprio` o `updateSprio` mediante multipart/form-data. |

---

## 3. Diagrama del Flujo de Proceso

El siguiente diagrama detalla la orquestación integral del proceso de visualización, filtrado, levantamiento de observaciones a nivel de Itemplan Hijo y actualización documental del Itemplan Madre:

```mermaid
flowchart TD
    Start(["Inicio: Usuario accede a /banIMadreObs"]) --> AuthCheck{"¿Usuario posee Permiso 300?"}
    
    AuthCheck -- No --> DenyAccess["Redireccionar a Bandeja Principal con Error de Acceso"]
    DenyAccess --> EndDenied(["Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadView["Cargar Vista v_bandeja_observacion.php y Filtros"]
    LoadView --> UserFilter["Usuario define criterios: Itemplan Madre, Subproyecto o Fechas"]
    UserFilter --> ExecSearch["Enviar Petición AJAX a /busqItemplaMadreConObs"]
    
    ExecSearch --> QueryMadre["Consultar itemplan_madre con Hijos Observados en itemplan_vali_madre"]
    QueryMadre --> ShowGrid["Renderizar Grilla de Proyectos Madre con Conteo de Hijos Observados"]
    
    ShowGrid --> UserChoice{"¿Qué gestión operativa desea realizar?"}
    
    UserChoice -- "Revisar / Subsanar Hijos" --> ClickHijos["Click en 'Ver Hijos' (lstItemplanHijoObs)"]
    ClickHijos --> FetchHijos["Consultar itemplan_vali_madre y planobra para el Itemplan Madre"]
    FetchHijos --> OpenModalHijos["Abrir Modal #modalItemplanHijos con Detalle de Hijos"]
    
    OpenModalHijos --> InspectChild["Usuario selecciona Itemplan Hijo y abre Modal #modalVali"]
    InspectChild --> InputDescargo["Ingresar justificación técnica y seleccionar dictamen"]
    InputDescargo --> SubmitVali["Enviar Petición AJAX a /itObs"]
    
    SubmitVali --> UpdateVali["Actualizar estado_di / estado_ope en itemplan_vali_madre"]
    UpdateVali --> CheckAllSolved{"¿Se subsanaron todos los Hijos Observados del Madre?"}
    
    CheckAllSolved -- No --> KeepInObs["Itemplan Madre permanece en Bandeja de Observación"]
    CheckAllSolved -- Sí --> TransitionMadre["Itemplan Madre avanza a Fase de Asignación / Aprobación"]
    
    UserChoice -- "Actualizar Carta / Prioridad" --> ClickEdit["Click en 'Editar Prioridad / Carta'"]
    ClickEdit --> OpenModalEdit["Abrir Modal #modalEditarConPrioridad"]
    OpenModalEdit --> UploadFile["Adjuntar Carta PDF y actualizar metadatos de obra"]
    UploadFile --> SubmitUpdate["Enviar Formulario a /updateCprio o /updateSprio"]
    SubmitUpdate --> SaveDocument["Almacenar PDF en repositorio y registrar bitácora"]
    
    TransitionMadre --> RefreshGrid["Recargar Grilla de Proyectos Madre"]
    KeepInObs --> RefreshGrid
    SaveDocument --> RefreshGrid
    RefreshGrid --> EndFlow(["Fin del Flujo Operativo"])
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

La interacción entre el navegador web, el controlador CodeIgniter, la base de datos MySQL y el gestor documental se ilustra en el siguiente diagrama:

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Obras Públicas
    participant UI as Navegador Web (v_bandeja_observacion)
    participant Ctrl as Controlador (C_bandeja_observacion)
    participant Model as Modelo (m_itemplan_madre)
    participant BD as Base de Datos MySQL
    participant Storage as Repositorio de Documentos PDF

    Operador->>UI: Accede a ruta /banIMadreObs
    UI->>Ctrl: GET /banIMadreObs
    Ctrl->>Ctrl: Validar sesión y Permiso ID 300
    Ctrl->>UI: Renderizar v_bandeja_observacion.php
    
    Operador->>UI: Ingresa criterios y presiona "Filtrar"
    UI->>Ctrl: POST /busqItemplaMadreConObs (txtItemPlanMadre, subproyecto, fechas)
    Ctrl->>Model: consultaTablaItemplanMadre(filtros)
    Model->>BD: SELECT en itemplan_madre JOIN itemplan_vali_madre WHERE estado_di/ope IN (2,3)
    BD-->>Model: Retornar lista de Itemplan Madre con observaciones
    Model-->>Ctrl: Array de proyectos con recuento de incidencias
    Ctrl-->>UI: JSON { tabla: html_grilla, status: "OK" }
    UI-->>Operador: Visualiza proyectos en #tablaItemplanMadre

    Operador->>UI: Presiona botón "Ver Hijos"
    UI->>Ctrl: POST /lstItemplanHijoObs (itemplanMadre)
    Ctrl->>Model: hijosItemMadre(itemplanMadre)
    Model->>BD: SELECT * FROM itemplan_vali_madre WHERE itemplan_madre = ?
    BD-->>Model: Retornar registros de obras hijas y motivos de observación
    Model-->>Ctrl: Lista de hijos con estados de diseño y operaciones
    Ctrl-->>UI: JSON con filas del modal #modalItemplanHijos
    UI-->>Operador: Despliega modal con detalle técnico de cada hijo

    Operador->>UI: Registra descargo técnico y aprueba subsanación en #modalVali
    UI->>Ctrl: POST /itObs (itemplan, accion, comentarioDescargo)
    Ctrl->>Model: validarItemplan(itemplan, nuevoEstado)
    Model->>BD: UPDATE itemplan_vali_madre SET estado_di/ope = 1, fecha_val = NOW()
    BD-->>Model: Filas afectadas = 1
    Model-->>Ctrl: Confirmación de actualización
    Ctrl-->>UI: JSON { error: 0, mensaje: "Subsanación registrada con éxito" }
    UI-->>Operador: Notificación toast de éxito y actualización de badge

    opt Actualización de Prioridad y Carta PDF
        Operador->>UI: Adjunta carta PDF y actualiza metadatos en #modalEditarConPrioridad
        UI->>Ctrl: POST /updateCprio (multipart: file, idMadre, numeroCarta)
        Ctrl->>Storage: Guardar archivo PDF en /uploads/obras_publicas/cartas/
        Storage-->>Ctrl: Ruta relativa del archivo guardado
        Ctrl->>Model: updateConPrioridad(idMadre, rutaPdf, numeroCarta)
        Model->>BD: UPDATE itemplan_madre_detalle_obras_publicas SET ruta_carta = ?, carta_pdf = ?
        BD-->>Model: Actualización exitosa
        Model-->>Ctrl: OK
        Ctrl-->>UI: JSON { error: 0, mensaje: "Carta y prioridad actualizadas correctamente" }
        UI-->>Operador: Refresco de grilla madre confirmando carga documental
    end
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente tabla consolida los códigos de respuesta, mensajes y excepciones del catálogo SSOT aplicables a la bandeja de observaciones de Itemplan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-651` | Advertencia | *"Debe ingresar al menos un criterio de búsqueda para consultar la bandeja."* | El usuario pulsa 'Filtrar' dejando todos los filtros en blanco y superando el límite general. | Completar el código de Itemplan Madre, seleccionar un subproyecto o ingresar fechas. |
| `MSG-FIJ-652` | Error | *"La fecha final no puede ser menor a la fecha inicial de búsqueda."* | Inconsistencia lógica en el rango temporal ingresado en `txtFecFin` vs `txtFecInic`. | Corregir los selectores temporales manteniendo coherencia cronológica. |
| `MSG-FIJ-653` | Informativo | *"No se encontraron proyectos madre con observaciones para los criterios seleccionados."* | La consulta en `itemplan_vali_madre` no arrojó registros observados para los filtros dados. | Verificar los criterios ingresados o corroborar el estado en la bandeja general. |
| `MSG-FIJ-654` | Error | *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF de hasta 10 MB."* | Extensión no permitida (ej. `.docx`, `.png`) o archivo supera los límites de tamaño en `updateCprio`. | Seleccionar un archivo `.pdf` optimizado que cumpla con los lineamientos técnicos. |
| `MSG-FIJ-655` | Éxito | *"La observación del Itemplan Hijo ha sido subsanada y actualizada satisfactoriamente."* | Ejecución correcta de la mutación en `itemplan_vali_madre` vía endpoint `itObs`. | Continuar con la revisión de los demás hijos o cerrar el modal de gestión. |
| `MSG-FIJ-656` | Advertencia | *"No puede cerrar la obra madre. Aún existen Itemplan Hijos con observaciones pendientes."* | Intento de certificar o aprobar el Itemplan Madre cuando aún existen registros en estado observado. | Subsanar la totalidad de obras hijas observadas antes de solicitar la liberación del madre. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la ruta `banIMadreObs` y a los métodos transaccionales del controlador está restringido a usuarios con permiso activo `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300` asignado a su perfil.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda modificación en el dictamen de validación de un Itemplan Hijo (`itObs`) y toda alteración de prioridad en la obra madre debe registrar obligatoriamente el usuario, la estampa de tiempo (`NOW()`) y la justificación técnica en las bitácoras del sistema.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Un Itemplan Madre se considera en estado "Observado" mientras exista al menos un Itemplan Hijo con bandera `estado_di IN (2, 3)` o `estado_ope IN (2, 3)`. La liberación de la obra madre no se habilitará hasta la aprobación total de todos sus componentes.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** Las observaciones correspondientes al frente de Diseño (`estado_di`) y al frente de Operaciones (`estado_ope`) pueden ser evaluadas y subsanadas de forma independiente, pero ambas deben encontrarse aprobadas (`estado = 1`) para levantar la observación general del hijo.
* **RN-FIJ-017 (Integridad de Documentos PDF de Obras Públicas):** Toda carta o resolución de entidad requirente cargada mediante `updateCprio` o `updateSprio` debe ser un archivo binario `.pdf` válido, no editable y almacenarse en el volumen documental asegurando su descarga íntegra mediante hash de validación.
* **RN-FIJ-018 (Consistencia de Estados del Plan de Obra):** Si un Itemplan Hijo es cancelado o paralizado por orden de la entidad pública mientras se encuentra observado, se debe registrar el estado final en `planobra` (`idEstadoPlan IN (6, 10)`) y desvincular la obligatoriedad de su subsanación para no bloquear la liquidación de los demás frentes.
* **RN-FIJ-019 (Bloqueo de Modificación tras Liberación):** Una vez que un Itemplan Hijo ha sido aprobado y el Itemplan Madre ha sido liberado de la bandeja de observaciones, queda prohibida la edición de descargos sin una reapertura formal autorizada por la jefatura de Obras Públicas.
* **RN-FIJ-020 (Correlación de Código de Obra Pública):** Los códigos de Itemplan Madre deben cumplir con la estructura canónica de nomenclatura corporativa y mantener correspondencia unívoca con el expediente de interferencia vial o proyecto de infraestructura pública registrado.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Itemplan Madre con Observaciones [HU-FIJ-222]
* **Propósito Operativo:** Proveer una grilla reactiva y filtros avanzados para consultar y auditar los proyectos Itemplan Madre de obras públicas que presentan incidencias técnicas bloqueantes en sus subproyectos.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obras Públicas y permiso RBAC `300`. Parámetros opcionales de Itemplan Madre, Subproyecto y Rango de Fechas.
* **Lógica de Decisión:** El sistema valida que si se ingresan fechas, `fechaFin >= fechaInicio`. Realiza join indexado entre `itemplan_madre` y los registros de `itemplan_vali_madre` filtrando únicamente aquellos con conteo de observaciones activas mayor a cero.
* **Resultado y Efecto:** Despliegue de la tabla interactiva con paginación en servidor, badges informativos de recuento de hijos observados y botones de acción contextual.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_observacion/consultaTablaItemplanMadre` y la vista inicial `v_bandeja_observacion.php`.

#### Capacidad 2: Gestión y Subsanación de Observaciones de Itemplan Hijos [HU-FIJ-223]
* **Propósito Operativo:** Proveer un modal interactivo para inspeccionar individualmente los Itemplan Hijos observados, auditar los motivos de diseño u operaciones y emitir el descargo técnico para levantar la observación.
* **Criterios de Entrada:** Selección de un Itemplan Madre desde la grilla principal y apertura del modal de detalle de hijos.
* **Lógica de Decisión:** El sistema recupera los registros de `itemplan_vali_madre` y `planobra`. Permite al analista registrar un texto de descargo obligatorio y dictaminar si la observación queda subsanada (`estado = 1`) o si se ratifica (`estado = 2`). Al resolver el último hijo observado, actualiza automáticamente la bandera de bloqueo de la obra madre.
* **Resultado y Efecto:** Actualización de `itemplan_vali_madre`, registro en bitácora de auditoría y recálculo del estado global de la obra madre.
* 📌 *Traza Legacy:* Reemplaza los métodos legacy `hijosItemMadre`, `validarItemplan` y los modales `#modalItemplanHijos` y `#modalVali`.

#### Capacidad 3: Actualización de Metadatos de Obra y Carga de Carta PDF [HU-FIJ-224]
* **Propósito Operativo:** Permitir la actualización de metadatos de prioridad y la carga oficial del documento PDF de la carta emitida por la entidad requirente para dar sustento al expediente de obra pública.
* **Criterios de Entrada:** Selección de la opción de edición en el Itemplan Madre, archivo PDF válido no superior a 10 MB y número oficial de carta.
* **Lógica de Decisión:** Validación estricta del tipo MIME del archivo (`application/pdf`) y longitud máxima. Persistencia en repositorio de objetos (S3) y registro de metadatos en tabla de detalle de obras públicas.
* **Resultado y Efecto:** Persistencia documental en la base de datos, actualización de indicadores de prioridad y vinculación del enlace para descarga segura.
* 📌 *Traza Legacy:* Reemplaza `updateConPrioridad`, `updateSinPrioridad` y el formulario modal `#modalEditarConPrioridad`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Asignación y Certificación de Obras Públicas:** Recibe las obras madre liberadas una vez que todos los hijos han levantado observaciones.
2. **Gestión Documental y Repositorio de Cartas:** Almacena y cataloga las cartas de interferencia emitidas por municipios y ministerios.
3. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Refleja la reactivación de estados en el seguimiento integral del Itemplan.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Exitoso de Proyectos Madre con Obras Hijas Observadas (Happy Path)**
  * **Dado que** el Gestor de Obras Públicas accede con Permiso DB 300 a la bandeja `/banIMadreObs`,
  * **Cuando** ingresa un subproyecto o rango de fechas válido y presiona el botón "Filtrar Proyectos",
  * **Entonces** el sistema consulta `itemplan_madre` con hijos observados en `itemplan_vali_madre` y renderiza la grilla `#tablaItemplanMadre` con el detalle de proyectos y número de incidencias.

* **Escenario 2: Subsanación y Levantamiento de Observación en Itemplan Hijo**
  * **Dado que** el operador visualiza los hijos observados de una obra madre en el modal `#modalItemplanHijos`,
  * **Cuando** selecciona un hijo observado, ingresa el descargo técnico en `#modalVali` y confirma la aprobación de la subsanación,
  * **Entonces** el sistema actualiza el estado en `itemplan_vali_madre`, emite el mensaje `MSG-FIJ-655` y, si era el último hijo con incidencias, libera automáticamente el Itemplan Madre.

* **Escenario 3: Bloqueo de Carga de Carta por Formato No Permitido (Excepción)**
  * **Dado que** el analista intenta adjuntar un archivo de sustento en `#modalEditarConPrioridad`,
  * **Cuando** selecciona un documento con extensión distinta a `.pdf` o con tamaño superior a 10 MB,
  * **Entonces** el sistema interrumpe la carga emitiendo el mensaje `MSG-FIJ-654`: *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF de hasta 10 MB."* bloqueando el envío del formulario.

---

## 8. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica a 8 secciones según SKILL.md: eliminación de secciones de exportación falsas, catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-651` a `656`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-222`, `HU-FIJ-223`, `HU-FIJ-224`). |

