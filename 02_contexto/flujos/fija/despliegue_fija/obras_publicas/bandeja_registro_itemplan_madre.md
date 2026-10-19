---
flow_id: "FL-FIJ-RT-BANIMADRE"
name: "Flujo de Gestión, Alta y Bandeja de Registro de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-225"
    - "HU-FIJ-226"
    - "HU-FIJ-227"
  antecessor_stories: []
  successor_stories:
    - "HU-FIJ-237"
    - "HU-FIJ-238"
legacy_trace:
  route: "/banIMadre"
  related_routes:
    - "/getItemplanMadre"
    - "/getItemplanMadre?zona=true"
  permission_db_id: 285
  permission_name: "Bandeja de registro IP Madre"
  controller: "controllers/cf_itemplan_madre/C_bandeja_registro.php"
rbac:
  authorized_profiles:
    - id: 130
      name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
    - id: 145
      name: "TERRITORIO_INGENIERIA_GESTOR"
    - id: 132
      name: "TERRITORIO_INGENIERIA_JEFE"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
    - id: 126
      name: "TERRITORIO_INGENIERIA_SOPORTE"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
    - id: 149
      name: "TI_SOPORTE"
  forbidden_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
  deprecated_profiles:
    - "ADMINISTRADOR (4)"
    - "DISENO (9)"
    - "GESTOR VIP (10)"
    - "GESTOR OO.PP (100)"
    - "SOPORTE (101)"
    - "GESTOR DE OBRA (92)"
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

# Flujo de Gestión, Alta y Bandeja de Registro de Itemplan Madre en Obras Públicas (`/banIMadre`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `controllers/cf_itemplan_madre/C_bandeja_registro.php`  
> **Permiso ID:** `285` | **Rutas del Módulo:** `/banIMadre`, `/getItemplanMadre`, `/getItemplanMadre?zona=true`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-225`, `HU-FIJ-226`, `HU-FIJ-227`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `APROBADO (Homologado con Especificación Funcional v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, auditoría jerárquica de obras hijas, edición de cartas oficiales con metadatos y el alta de nuevos expedientes de **Itemplan Madre** correspondientes al proyecto de **Obras Públicas** (`OBRAS PUBLICAS`).

* **Rutas Técnicas del Módulo:**
  * **Bandeja Principal de Registros:** `banIMadre` (`/banIMadre`)
  * **Formulario de Alta Estándar (con Restricción de Zona):** `getItemplanMadre` (`/getItemplanMadre`)
  * **Formulario de Alta Sin Restricción de Zona:** `getItemplanMadre?zona=true` (`/getItemplanMadre?zona=true`)
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`.
* **Objetivo de Negocio:** Proveer al Gestor de Integratel una consola centralizada para auditar expedientes macro de obras públicas, consultar y descargar cartas de solicitud oficial en formato PDF, inspeccionar la relación jerárquica con sus Itemplans Hijos vinculados para el pago de POs de Mano de Obra (MO) y Materiales (a excepción del diseño), editar metadatos administrativos y dar de alta nuevos expedientes de Itemplan Madre mediante georreferenciación cartográfica en mapa interactivo con asignación automatizada o manual de Empresa Colaboradora (EECC).

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro de seguridad [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso al módulo `banIMadre` (Permiso DB `285`: *Bandeja de registro IP Madre*) está estrictamente gobernado por los siguientes roles autorizados y directivas de control de acceso:

| Actor Funcional (Swimlane) | Perfil Técnico Oficial | ID Perfil | Scope JWT Requerido | Modalidad / Restricción Territorial | Atribuciones y Responsabilidad Operativa |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Gestor de Integratel (TDP)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `130` | `fija:op:gestor` | **Con Restricción de Zona** (Filtro por jefatura del token JWT) | **Responsable titular del 100% de la operativa.** Búsqueda, descarga de cartas PDF, auditoría jerárquica de hijos vinculados, edición de cartas/metadatos y alta estándar vía `/getItemplanMadre`. |
| **Gestor General de Ingeniería** | `TERRITORIO_INGENIERIA_GESTOR` | `145` | `fija:op:gestor` | **Con Restricción de Zona** | Consultas, auditoría de macroproyectos de ingeniería y alta de madres zonales. |
| **Jefe de Ingeniería TDP** | `TERRITORIO_INGENIERIA_JEFE` | `132` | `fija:jefe:aprobador` | **Sin Restricción de Zona** (Alcance territorial amplio) | Supervisión ejecutiva, alta sin restricción vía `/getItemplanMadre?zona=true` y control de prioridades. |
| **Operaciones PEX / HFC** | `TERRITORIO_PEX_HFC_OPERACIONES` | `151` | `fija:op:gestor` | **Sin Restricción de Zona** | Gestión de expedientes de interferencias mixtas y contingencias de red. |
| **Soporte de Ingeniería** | `TERRITORIO_INGENIERIA_SOPORTE` | `126` | `fija:admin:soporte` | **Nacional** | Soporte funcional de segundo nivel y resolución de incidencias en registros madre. |
| **Soporte Despliegue / TI** | `DESPLIEGUE_SOPORTE` / `TI_SOPORTE` | `106` / `149` | `fija:admin:soporte` | **Nacional** (Acceso a `?zona=true`) | Soporte transversal, alta de expedientes extraordinarios sin filtro de zona y administración de datos. |
| **Empresa Colaboradora (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `127` | `fija:eecc:operador` | 🚫 **ACCESO PROHIBIDO** | **Excluida por política SoD.** Las contratas carecen de autorización para acceder a `/banIMadre`, formularios de alta o edición de cartas madre. |

> [!NOTE]
> **Trazabilidad de Deprecación:** Los roles legados `ADMINISTRADOR` (4), `DISENO` (9), `GESTOR VIP` (10), `GESTOR OO.PP` (100), `SOPORTE` (101) y `GESTOR DE OBRA` (92) se encuentran en estado `INACTIVO` y no deben ser invocados ni aceptados por los nuevos microservicios de Spring Boot 3.

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Bandeja Principal de Registros (`/banIMadre`)

La consola principal centraliza la búsqueda y visualización de expedientes macro registrados en el sistema, permitiendo el acceso directo a los flujos de alta, inspección jerárquica y edición.

#### A. Cabecera y Filtros de Búsqueda
* **Campo de texto `ITEMPLAN MADRE` (`#inputItemplanMadre`):** Input alfanumérico para ingresar un código específico de Itemplan Madre (`M-AA-MM-XXX`).
* **Botón `CONSULTAR` (`#btnConsultar`):** Dispara la búsqueda en base de datos aplicando el filtro de texto ingresado.
* **Botón `Nuevo ItemPlan Madre` (`#btnNuevoItemMadre`):** Redirige al formulario estándar `getItemplanMadre` (donde la EECC se autocompleta por georreferenciación en mapa).
* **Botón `Nuevo ItemPlan Madre (Sin Rest. Zona)` (`#btnNuevoItemMadreSinZona`):** Redirige al formulario sin restricción de zona `getItemplanMadre?zona=true` (mismo formulario base, pero con el campo de Empresa Colaboradora habilitado como menú desplegable para selección manual libre).

#### B. Controles de Tabla y Grilla
* **Buscador rápido en grilla:** Input `Buscar registros...` para filtrado reactivo en el cliente.
* **Selector de visualización:** Paginador interactivo configurado en `15 Filas` por defecto.
* **Botones de utilidades:** Imprimir, Pantalla completa y Descargar reporte.

#### C. Columnas de la Grilla Principal (17 Columnas Oficiales)

| N° | Columna | Tipo de Dato / Control | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **Acciones** | Íconos Operativos | Contiene tres acciones directas por fila:<br>1. **Ícono de descarga:** Descarga el archivo PDF de la carta cargada en el registro del IP Madre.<br>2. **Ícono de lápiz:** Abre el modal interactivo `Editar carta de ItemPlan Madre`.<br>3. **Ícono de organigrama/jerarquía (`Ver ItemPlan Hijo`):** Despliega los Itemplans hijos asociados generados para el pago de POs de MO y Materiales, a excepción del diseño (`RN-FIJ-018`). |
| **2** | **`ITEMPLAN MADRE`** | Alfanumérico | Código identificador canónico único del expediente madre (ej: `M-26-10-016`). |
| **3** | **`CUI`** | Alfanumérico | Código Único de Inversión registrado ante el Estado Peruano. |
| **4** | **`ITEMPLAN HIJOS`** | Numérico / Badge | Cantidad total de obras hijas (`planobra`) vinculadas al expediente macro. |
| **5** | **`NOMBRE PLAN`** | Texto | Denominación o nombre descriptivo de la obra pública (ej: `PRUEBAS 01`). |
| **6** | **`PEP`** | Alfanumérico | Código del Elemento PEP financiero imputado en SAP ERP. |
| **7** | **`PROYECTO`** | Texto | Proyecto corporativo; fijado estrictamente en `OBRAS PUBLICAS`. |
| **8** | **`SUB PROYECTO`** | Texto | Subproyecto específico (ej: `MUNICIPALIDADES`, `GOBIERNOS REGIONALES`, `INTERFERENCIAS`). |
| **9** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Indicador de prioridad presupuestal asignada para imputación y gestión de OC. |
| **10** | **`MONTO`** | Moneda (S/) | Monto económico referencial o estimado para la generación de la Orden de Compra. |
| **11** | **`SOLICITUD`** | Alfanumérico | Identificador de la solicitud de Orden de Compra tramitada ante GETEC / SAP. |
| **12** | **`ORDEN DE COMPRA`** | Alfanumérico | Número de Orden de Compra oficial confirmada y emitida por SAP ERP. |
| **13** | **`EECC`** | Texto | Empresa Colaboradora asignada para la coordinación técnica del expediente. |
| **14** | **`ENCARGADO`** | Texto | Nombre o usuario del Gestor de Integratel responsable del expediente. |
| **15** | **`NÚMERO DE CARTA`** | Texto / Alfanumérico | Número oficial de carta u oficio de la entidad pública solicitante. |
| **16** | **`FECHA DE RECEPCIÓN`** | Fecha (`YYYY-MM-DD`) | Fecha formal de ingreso del requerimiento o recepción de la carta. |
| **17** | **`ESTADO`** | Badge de Estado | Estado del Itemplan Madre (ej: `Pre Registro`, `En Aprobación`, `Ejecución`, etc.). |

---

### 2.2 Modalidad Inspección de Jerarquía de Obras Hijas (`Ver ItemPlan Hijo`)

Al pulsar el ícono de organigrama/jerarquía en la columna de acciones de una fila, se despliega la ventana modal `#modalItemplanHijos` para auditar los Itemplan Hijos asociados:

* **Propósito y Regla de Desacoplamiento (`RN-FIJ-018`):** Los Itemplan Hijos asociados al Itemplan Madre se generan para el pago y liquidación de las Órdenes de Compra (POs) de **Mano de Obra (MO)** y **Materiales (MAT)**, a excepción de las partidas de diseño de alta ingeniería (expediente técnico, estudio de suelos y permisos especiales) que son tramitadas directamente en el Itemplan Madre.
* **Componentes de la Grilla de Hijos (`#data-table2`):**
  * *Columnas:* Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado de Plan, Costo Materiales (S/) y Costo Mano de Obra (S/).
  * *Acción Detalle:* Enlace a `/getAnalisisEconomico?itemplan=[itemplan]` para revisar el desglose de partidas.
  * *Totalizadores en Pie de Grilla:* Total acumulado de materiales (`lblTotalMateriales`) y total acumulado de mano de obra (`lblTotalManoObra`).

---

### 2.3 Modalidad Edición de Metadatos y Carta: Modal `Editar carta de ItemPlan Madre`

Al presionar el ícono de lápiz en la fila de un expediente madre, el sistema abre la ventana modal interactiva `#modalEditarCartaMadre` con los siguientes campos y comportamientos:

| Selector / Campo UI | Etiqueta / Nombre | Tipo Control | Comportamiento y Validación de Negocio |
| :--- | :--- | :--- | :--- |
| `#txtFecRecepcionEdit` | `FEC. RECEPCION` | Input Fecha | **Bloqueado para edición (solo lectura).** Muestra la fecha original de recepción registrada en el alta. |
| `#txtNombreClienteEdit` | `NOMBRE CLIENTE` | Input Texto | Editable. Nombre de la entidad requirente (Municipalidad, GORE, Ministerio, etc.). |
| `#txtNumeroCartaEdit` | `NUMERO DE CARTA` | Input Texto | Editable. Número de oficio o expediente oficial del requerimiento. |
| `#txtNombreMadreEdit` | `NOMBRE DE ITAMPLAN MADRE` | Input Texto | Editable. Denominación del proyecto de obra pública. |
| `#txtCuiEdit` | `CUI` | Input Texto | Editable. Código Único de Inversión del Estado Peruano (`MSG-FIJ-665`). |
| `#fileActualizarCarta` | `Actualizar Carta (PDF)` | Input File | Control para reemplazar el archivo de carta oficial. Permite exclusivamente archivos `.pdf` con un **tamaño máximo de 40 MB** (`RN-FIJ-019`). |
| `#txtMontoEdit` | `MONTO` | Input Numérico | Editable. Presupuesto referencial base de la obra pública. |
| `#cmbPrioridadEdit` | `PRIORIDAD` | Desplegable (Select) | Opciones: `SI` / `NO`. Define si el expediente cuenta con prioridad presupuestal para reserva PEP. |
| `#btnActualizarCarta` | `Actualizar` | Botón Primario | Valida campos requeridos, actualiza el archivo PDF en almacenamiento documental si fue adjuntado, y persiste los cambios en BD. |
| `#btnCancelarCarta` | `Cancelar` | Botón Secundario | Cierra la ventana modal sin aplicar ninguna modificación. |

---

### 2.4 Modalidad Formularios de Alta: `REGISTRO ITEMPLAN MADRE`

Permite dar de alta un nuevo expediente macro de Itemplan Madre bajo dos rutas técnicas diferenciadas por la regla de asignación de Empresa Colaboradora:

#### A. Rutas Técnicas de Registro
1. **Ruta Estándar:** `getItemplanMadre` (acceso desde el botón `Nuevo ItemPlan Madre`). Opera con restricción de zona.
2. **Ruta Sin Restricción de Zona:** `getItemplanMadre?zona=true` (acceso directo desde el botón `Nuevo ItemPlan Madre (Sin Rest. Zona)`).

#### B. Comportamiento y Campos del Formulario (Compartidos por Ambas Rutas)

| Campo Formulario | Etiqueta / Control | Comportamiento, Validación y Regla de Negocio |
| :--- | :--- | :--- |
| `PROYECTO` | Input Bloqueado | **Bloqueado con el valor por defecto `OBRAS PUBLICAS`.** Todos los Itemplan Madre pertenecen obligatoriamente a este proyecto (`RN-FIJ-020`). |
| `SUBPROYECTO` | Combo Desplegable | Desplegable dependiente con subproyectos habilitados (ej: `MUNICIPALIDADES`, `GOBIERNOS REGIONALES`, `INTERFERENCIAS`, etc.). |
| `NOMBRE` | Input Alfanumérico | Identificador o denominación del proyecto/obra pública (ej: `PRUEBAS 01`). |
| `MONTO` | Input Numérico | Valor numérico base para la posterior generación de la Orden de Compra de diseño/expediente. |
| `PRIORIDAD` | Combo Desplegable | Opciones: `SI` / `NO`. |
| `Subir Carta (PDF)` | Input File | **Control de carga obligatorio.** Permite exclusivamente archivos `.pdf` con un **tamaño máximo de 40 MB** (`RN-FIJ-019`, `MSG-FIJ-664`). |
| `UBICACIÓN DE LAS COORDENADAS X Y` | Componente Google Maps | **Regla de Georreferenciación (`RN-FIJ-016`):** **No permite tipeo manual de coordenadas.** El Gestor de Integratel hace clic directamente sobre el mapa interactivo, autocompletando automáticamente los campos: `COORDENADAS X`, `COORDENADAS Y`, `DEPARTAMENTO`, `PROVINCIA` y `DISTRITO`. |
| `EMPRESA COLABORADORA` | Combo / Input (Diferenciador por URL) | **Régimen de Asignación de EECC (`RN-FIJ-017`):**<br>• **En `getItemplanMadre` (estándar):** Campo **bloqueado y autocompletado automáticamente** según el MDF/nodo que cubre el punto georreferenciado en el mapa (ej: `TECHTRONIC`), configurado en el maestro de centrales.<br>• **En `getItemplanMadre?zona=true` (sin restricción):** Campo **habilitado como menú desplegable interactivo**, permitiendo al Gestor TDP elegir manualmente la contrata (EECC) sin importar las coordenadas marcadas en el mapa. |
| `FEC. RECEPCION` | Selector Fecha | Selector de fecha interactivo mediante componente de calendario. |
| `NOMBRE CLIENTE` | Input Texto | Denominación de la entidad pública solicitante. |
| `NUMERO DE CARTA` | Input Texto | Código o número formal del oficio remitido. |
| `FASE` | Input Bloqueado | **Bloqueado y fijado en el año en curso** (ej: `2026`). |
| `CUI` | Input Alfanumérico | Código Único de Inversión del proyecto estatal (`RN-FIJ-018`). |

#### C. Confirmación de Registro
Al presionar el botón `Registrar`, el sistema valida la presencia obligatoria de la carta PDF, la georreferenciación en mapa y los campos requeridos. Tras procesar la transacción atómica en backend:
* Despliega un pop-up modal interactivo con check verde:  
  **`"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"`** (ej: `M-26-10-016`).
* Dispone de un botón `OK` que redirecciona automáticamente a la bandeja principal `/banIMadre` para visualizar el nuevo registro en la grilla.

---

## 3. Diagrama del Flujo de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /banIMadre"]) --> AuthCheck{"¿Gestor posee Permiso 285?"}
    
    AuthCheck -- No --> DenyAccess["🔴 Mostrar Error 403 y Redireccionar a Login"]
    DenyAccess --> EndDenied(["🔴 Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadBanView["Cargar Bandeja Principal /banIMadre y Controles"]
    LoadBanView --> UserDecision{"¿Qué acción ejecuta el Gestor de Integratel?"}
    
    %% Flujo 1: Consulta y Búsqueda
    UserDecision -- "Filtrar por Itemplan Madre" --> InputSearch["Ingresar código en #inputItemplanMadre y presionar 'CONSULTAR'"]
    InputSearch --> ExecQuery["Consultar itemplan_madre con filtros"]
    ExecQuery --> RenderTable["Renderizar Grilla de 17 Columnas con Badges y Acciones"]
    
    %% Flujo 2: Acciones en Fila de la Grilla
    RenderTable --> RowAction{"¿Qué acción se selecciona en la fila?"}
    
    RowAction -- "Descargar Carta PDF" --> CheckPdfExists{"¿Existe carta PDF cargada?"}
    CheckPdfExists -- No --> WarnNoPdf["Mostrar Notificación: 'SIN PDF PARA DESCARGAR' (MSG-FIJ-663)"]
    CheckPdfExists -- Sí --> DownloadPdf["Descargar archivo PDF oficial del expediente"]
    
    RowAction -- "Ver ItemPlan Hijo" --> QueryHijos["Consultar Itemplans Hijos para pago de POs de MO y Materiales"]
    QueryHijos --> OpenModalHijos["Desplegar Modal #modalItemplanHijos con Costos Acumulados"]
    OpenModalHijos --> CloseHijos["Cerrar Modal de Hijos"]
    
    RowAction -- "Editar Carta (Lápiz)" --> OpenModalEdit["Abrir Modal 'Editar carta de ItemPlan Madre'"]
    OpenModalEdit --> CheckFecRec["Mostrar FEC. RECEPCION bloqueada (Solo Lectura)"]
    CheckFecRec --> FillEditFields["Editar Cliente, Número Carta, Nombre Madre, CUI, Monto y Prioridad"]
    FillEditFields --> NewPdfAttached{"¿Adjunta nuevo archivo PDF para actualizar?"}
    NewPdfAttached -- Sí --> ValidatePdfSize{"¿Archivo PDF válido y <= 40 MB?"}
    ValidatePdfSize -- No --> ErrorPdfSize["Emitir Error: Archivo excede 40 MB o no es PDF (MSG-FIJ-664)"]
    ValidatePdfSize -- Sí --> PersistEditPdf["Reemplazar PDF en almacenamiento documental"]
    NewPdfAttached -- No --> PersistEditData["Actualizar metadatos en itemplan_madre y detalle_obras_publicas"]
    PersistEditPdf --> PersistEditData
    PersistEditData --> SuccessEditNotify["Notificar Actualización Exitosa (MSG-FIJ-666)"]
    SuccessEditNotify --> RefreshGrid["Recargar Grilla Principal"]
    
    %% Flujo 3: Altas de Itemplan Madre
    UserDecision -- "Nuevo ItemPlan Madre (Estándar)" --> OpenAltaStd["Abrir Formulario Estándar /getItemplanMadre"]
    UserDecision -- "Nuevo ItemPlan Madre (Sin Rest. Zona)" --> OpenAltaSinZona["Abrir Formulario /getItemplanMadre?zona=true"]
    
    OpenAltaStd --> InitAltaForm["Inicializar Formulario: PROYECTO = 'OBRAS PUBLICAS' y FASE = '2026' (Bloqueados)"]
    OpenAltaSinZona --> InitAltaForm
    
    InitAltaForm --> FillBaseAlta["Ingresar Subproyecto, Nombre, Monto, Prioridad, Cliente, Carta, CUI y Fecha Recepción"]
    FillBaseAlta --> UploadPdfAlta["Adjuntar Carta Oficial en PDF (Obligatorio, Máx. 40 MB)"]
    UploadPdfAlta --> ClickMap["Gestor hace Clic en Google Maps (Sin Tipeo Manual de Coordenadas)"]
    ClickMap --> ResolveGeo["Google Maps autocompleta: Coordenadas X/Y, Departamento, Provincia y Distrito"]
    
    ResolveGeo --> CheckUrlZone{"¿Ruta incluye parámetro ?zona=true?"}
    
    CheckUrlZone -- "No (Ruta Estándar)" --> AutoEeccMdf["Resolver y bloquear EECC automáticamente según MDF de la central"]
    CheckUrlZone -- "Sí (Sin Restricción)" --> ManualEeccSelect["Habilitar menú desplegable de EECC para selección manual libre por el Gestor"]
    
    AutoEeccMdf --> SubmitAlta["Gestor presiona botón 'Registrar'"]
    ManualEeccSelect --> SubmitAlta
    
    SubmitAlta --> ValidateAltaForm{"¿Campos requeridos, PDF <= 40 MB y punto en mapa válidos?"}
    ValidateAltaForm -- No --> ShowAltaError["Notificar campos obligatorios faltantes o error de archivo"]
    ValidateAltaForm -- Sí --> CreateMadreRecord["Generar correlativo canónico M-AA-MM-XXX y guardar en BD y S3"]
    CreateMadreRecord --> ShowSuccessPopup["Desplegar Pop-up Modal con Check Verde:<br>'Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]'"]
    ShowSuccessPopup --> ClickOkPopup["Gestor presiona 'OK'"]
    ClickOkPopup --> RedirectBan["Redireccionar a Bandeja Principal /banIMadre"]
    
    RedirectBan --> RefreshGrid
    RefreshGrid --> EndFlow(["🟢 Fin del Flujo Operativo"])
    WarnNoPdf --> EndFlow
    CloseHijos --> EndFlow
    ErrorPdfSize --> FillEditFields
    ShowAltaError --> FillBaseAlta
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

El siguiente diagrama detalla la orquestación técnica de las operaciones del módulo: consulta en bandeja, alta con georreferenciación satelital y edición de carta.

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Frontend Angular (HubLean)
    participant Maps as Google Maps API (Cartografía)
    participant Backend as Backend Spring Boot (Genesis)
    participant DB as Base de Datos (PostgreSQL / Aurora)
    participant S3 as Storage S3 (Documentos PDF)

    %% Escenario 1: Consulta y Búsqueda en Bandeja
    Note over Gestor,S3: ESCENARIO 1: Consulta y Filtrado en Bandeja Principal (/banIMadre)
    Gestor->>UI: Accede a /banIMadre e ingresa código en #inputItemplanMadre
    Gestor->>UI: Clic en botón "CONSULTAR"
    UI->>Backend: GET /api/v1/obras-publicas/itemplan-madre?codigo={itemplanMadre}&page=0&size=15
    Backend->>Backend: Validar sesión y Permiso RBAC 285
    Backend->>DB: SELECT en itemplan_madre JOIN detalle_obras_publicas LEFT JOIN planobra (conteo hijos)
    DB-->>Backend: Dataset de 17 columnas de expedientes madre
    Backend-->>UI: 200 OK { content: [ expedientes ], totalElements: N }
    UI-->>Gestor: Renderiza grilla con 17 columnas, badges de prioridad y botones de acción

    %% Escenario 2: Alta de Itemplan Madre (Estándar vs Sin Restricción)
    Note over Gestor,S3: ESCENARIO 2: Alta de Itemplan Madre (/getItemplanMadre y ?zona=true)
    alt Clic en "Nuevo ItemPlan Madre" (Estándar)
        Gestor->>UI: Clic en "Nuevo ItemPlan Madre"
        UI->>UI: Carga vista /getItemplanMadre (zona = false)
    else Clic en "Nuevo ItemPlan Madre (Sin Rest. Zona)"
        Gestor->>UI: Clic en "Nuevo ItemPlan Madre (Sin Rest. Zona)"
        UI->>UI: Carga vista /getItemplanMadre?zona=true (zona = true)
    end
    UI-->>Gestor: Muestra formulario con PROYECTO="OBRAS PUBLICAS" y FASE="2026" bloqueados
    Gestor->>UI: Selecciona Subproyecto, completa metadatos y adjunta Carta PDF (máx. 40 MB)
    Gestor->>UI: Hace clic sobre el mapa interactivo
    UI->>Maps: Evento Clic en mapa (lat, lng)
    Maps-->>UI: Retorna Coordenadas X/Y y Geocodificación (Dpto, Prov, Dist)
    UI->>UI: Autocompleta X, Y, Departamento, Provincia y Distrito (sin tipeo manual)
    
    alt Modo Estándar (zona = false)
        UI->>Backend: GET /api/v1/georreferenciacion/central-mdf?lat={y}&lng={x}
        Backend->>DB: Consultar polígono central y EECC asignada al nodo
        DB-->>Backend: Retorna Central telefónica y EECC ("TECHTRONIC")
        Backend-->>UI: 200 OK { central: "CENTRAL_01", eecc: "TECHTRONIC" }
        UI->>UI: Asigna y bloquea campo EECC con la contrata del MDF
    else Modo Sin Restricción (zona = true)
        UI->>Backend: GET /api/v1/catalogos/empresas-colaboradoras
        Backend->>DB: SELECT * FROM empresacolab WHERE estado = 'ACTIVO'
        DB-->>Backend: Catálogo de EECCs activas
        Backend-->>UI: 200 OK [ listaEECC ]
        UI->>UI: Habilita campo EECC como desplegable para selección libre
        Gestor->>UI: Selecciona manualmente la contrata deseada
    end

    Gestor->>UI: Clic en botón "Registrar"
    UI->>Backend: POST /api/v1/obras-publicas/itemplan-madre (Multipart FormData: datos + archivo PDF)
    Backend->>Backend: Validar tamaño PDF (<= 40 MB) y campos obligatorios
    Backend->>S3: PutObject: Guardar archivo PDF en /cartas/madre/{hash}.pdf
    S3-->>Backend: Confirmación S3 URI
    Backend->>DB: INSERT INTO itemplan_madre, itemplan_madre_detalle_obras_publicas
    DB-->>Backend: Registro confirmado (Código generado: M-26-10-016)
    Backend-->>UI: 201 Created { codigoMadre: "M-26-10-016", mensaje: "Éxito" }
    UI-->>Gestor: Pop-up modal con check verde: "Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016"
    Gestor->>UI: Clic en botón "OK"
    UI->>UI: Redirecciona a bandeja /banIMadre y recarga grilla

    %% Escenario 3: Edición de Carta y Metadatos
    Note over Gestor,S3: ESCENARIO 3: Modal "Editar carta de ItemPlan Madre"
    Gestor->>UI: Clic en ícono de lápiz de una fila
    UI->>Backend: GET /api/v1/obras-publicas/itemplan-madre/{codigoMadre}
    Backend->>DB: SELECT datos completos del expediente madre
    DB-->>Backend: Registro de la obra madre
    Backend-->>UI: 200 OK { datosExpediente }
    UI-->>Gestor: Abre modal #modalEditarCartaMadre con FEC. RECEPCION bloqueada
    Gestor->>UI: Modifica metadatos, adjunta nuevo PDF opcional (máx. 40 MB) y pulsa "Actualizar"
    UI->>Backend: PUT /api/v1/obras-publicas/itemplan-madre/{codigoMadre} (Multipart FormData)
    alt Nuevo PDF Adjunto
        Backend->>Backend: Validar tipo .pdf y tamaño <= 40 MB
        Backend->>S3: PutObject: Actualizar archivo en S3
        S3-->>Backend: Confirmación de guardado
    end
    Backend->>DB: UPDATE itemplan_madre, itemplan_madre_detalle_obras_publicas
    DB-->>Backend: Confirmación de actualización
    Backend-->>UI: 200 OK { mensaje: "Actualización exitosa" }
    UI-->>Gestor: Notificación de éxito, cierra modal y refresca grilla
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida los códigos de mensaje formal SSOT, descripciones y comportamientos de interfaz aplicables al módulo:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Gestor TDP |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-661` | Advertencia | *"El formato del Itemplan Madre no es válido. Debe cumplir con la estructura canónica M-AA-MM-XXX."* | Error de sintaxis en el código de obra madre ingresado en el filtro de búsqueda. | Corregir el código ingresado asegurando la estructura alfanumérica normada. |
| `MSG-FIJ-662` | Informativo | *"No se encontraron expedientes de Itemplan Madre para el código consultado."* | La búsqueda en `itemplan_madre` no retornó registros coincidentes. | Verificar el código consultado o proceder al alta de un nuevo Itemplan Madre. |
| `MSG-FIJ-663` | Advertencia | *"SIN PDF PARA DESCARGAR"* | El Gestor presiona el ícono de descarga pero el expediente no cuenta con carta PDF adjunta. | Abrir el modal de edición mediante el ícono de lápiz y cargar la carta oficial en PDF. |
| `MSG-FIJ-664` | Error | *"El archivo adjunto no es válido. Solo se permiten cartas en formato PDF con un tamaño máximo de 40 MB."* | Intento de subir un archivo con extensión distinta a `.pdf` o con tamaño superior a 40 MB. | Seleccionar un archivo en formato PDF válido y optimizado menor o igual a 40 MB. |
| `MSG-FIJ-665` | Bloqueante | *"El Código Único de Inversión (CUI) es requerido para registrar o actualizar obras públicas."* | Intento de guardar el formulario de alta o edición dejando el campo `CUI` vacío. | Ingresar el código CUI oficial emitido por el Estado Peruano. |
| `MSG-FIJ-666` | Éxito | *"El expediente de Itemplan Madre y su documentación han sido actualizados satisfactoriamente."* | Confirmación exitosa de la mutación de metadatos o reemplazo de carta PDF en base de datos y S3. | Continuar con la gestión de expedientes en la bandeja principal. |
| `MSG-FIJ-667` | Éxito (Pop-up) | *"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"* | Finalización exitosa del alta de un nuevo Itemplan Madre en cualquiera de las dos rutas de registro. | Presionar el botón `OK` para retornar a la bandeja `/banIMadre`. |
| `MSG-FIJ-668` | Bloqueante | *"Debe ubicar el proyecto en el mapa interactivo para derivar sus coordenadas y demarcación territorial."* | Intento de presionar `Registrar` sin haber hecho clic en el mapa de Google Maps. | Marcar la posición geográfica de la obra directamente sobre el mapa interactivo. |
| `MSG-FIJ-669` | Bloqueante | *"La carga de la Carta Oficial en formato PDF es obligatoria para dar de alta el Itemplan Madre."* | Intento de dar de alta un Itemplan Madre sin adjuntar el archivo PDF de la carta. | Adjuntar el archivo digital de la carta oficial de solicitud. |
| `MSG-FIJ-670` | Bloqueante | *"El Subproyecto, Nombre de Obra y Monto son campos requeridos para el registro."* | Omisión de datos obligatorios en el formulario de alta de Itemplan Madre. | Completar todos los campos obligatorios del formulario antes de registrar. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC y Rol Exclusivo Gestor Integratel):** El acceso a la bandeja `/banIMadre`, formularios de alta y modales de edición exige que el usuario posea el permiso `ID_PERMISO_HIJO_BANDEJA_REGISTRO = 285`. La totalidad de las operaciones son ejecutadas por el Gestor de Integratel (TDP); la EECC no interviene en este submódulo.
* **RN-FIJ-002 (Trazabilidad y Auditoría Transaccional):** Toda alta de Itemplan Madre, reemplazo de archivo PDF y modificación de metadatos o prioridad registra en bitácora inmutable el identificador del gestor (`usu_upd`), marca de tiempo oficial (`fecha_upd`) y los valores previos y nuevos de los campos alterados.
* **RN-FIJ-015 (Inspección Jerárquica de Obras Hijas para Pagos de MO y Materiales):** La acción `Ver ItemPlan Hijo` despliega exclusivamente los Itemplan Hijos generados para la emisión, pago y liquidación de Órdenes de Compra (POs) de Mano de Obra y Materiales, calculando acumulados independientes a partir de las partidas ejecutadas en `planobra_po`.
* **RN-FIJ-016 (Georreferenciación Cartográfica Obligatoria sin Tipeo Manual):** En el formulario de alta de Itemplan Madre, el sistema no permite el ingreso ni tipeo manual de coordenadas. El Gestor de Integratel debe hacer clic directamente sobre el mapa de Google Maps, derivando automáticamente las coordenadas X/Y y la subdivisión política (Departamento, Provincia y Distrito).
* **RN-FIJ-017 (Régimen de Asignación de EECC por Parámetro de Zona):**
  * En la ruta estándar `getItemplanMadre`, la Empresa Colaboradora queda bloqueada y se autocompleta según el MDF o central telefónica que cubre el punto georreferenciado en el mapa.
  * En la ruta sin restricción `getItemplanMadre?zona=true`, el sistema habilita el campo como lista desplegable interactiva, permitiendo al Gestor TDP elegir manualmente la contrata sin importar la ubicación geográfica marcada en el mapa.
* **RN-FIJ-018 (Desacoplamiento de Diseño y Obra en Obra Pública):** En megaproyectos de Obra Pública, el Itemplan Madre financia y gestiona exclusivamente las partidas de diseño de alta ingeniería (expediente técnico, estudios de suelo y permisos especiales MTC). Los Itemplan Hijos se generan por cada tramo físico para ejecutar y liquidar las partidas de obra civil y materiales.
* **RN-FIJ-019 (Integridad y Restricciones Documentales de Cartas PDF):** Toda carta cargada en el registro de alta o actualizada en el modal de edición debe ser un archivo binario válido en formato `.pdf` con un tamaño máximo permitido de **40 MB**, almacenado de forma segura en el repositorio documental (S3).
* **RN-FIJ-020 (Parámetros Fijos y Nomenclatura Canónica):** En los formularios de alta, el campo `PROYECTO` está fijado e inmutable en `OBRAS PUBLICAS` y la `FASE` se bloquea en el año fiscal en curso (`2026`). El código de Itemplan Madre generado responde estrictamente a la estructura canónica `M-AA-MM-XXX`.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 historias de usuario atómicas e independientes bajo el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Búsqueda en Bandeja Principal de Registros [HU-FIJ-225]
* **Propósito Operativo:** Proveer la consola reactiva `/banIMadre` con filtros por código de Itemplan Madre, paginación a 15 filas, controles de grilla (búsqueda rápida, imprimir, pantalla completa, descargar) y renderizado de las 17 columnas oficiales, incluyendo la descarga del PDF de la carta oficial.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Integratel y Permiso DB 285. Código opcional de Itemplan Madre en `#inputItemplanMadre`.
* **Lógica de Decisión:** Valida sesión activa. Consulta `itemplan_madre` relacionando subproyecto, EECC, estado y conteo de obras hijas. Renderiza las 17 columnas con formato monetario, fechas y badges de estado y prioridad.
* **Resultado y Efecto:** Despliegue de la grilla principal interactiva y descarga directa del archivo PDF de la carta al presionar el ícono correspondiente.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_registro/consultaTablaItemplanMadre`, `getTbItemsMadre` y `v_bandeja_registro.php`.

#### Capacidad 2: Registro y Alta de Itemplan Madre con / sin Restricción de Zona [HU-FIJ-226]
* **Propósito Operativo:** Proveer las interfaces de alta `getItemplanMadre` (estándar) y `getItemplanMadre?zona=true` (sin restricción de zona) para capturar proyectos de Obras Públicas, obligar a la georreferenciación en Google Maps sin tipeo manual, resolver la asignación de EECC según el modo de zona, exigir carta PDF de hasta 40 MB y desplegar el pop-up modal de confirmación con check verde.
* **Criterios de Entrada:** Clic en botón `Nuevo ItemPlan Madre` o `Nuevo ItemPlan Madre (Sin Rest. Zona)`. Formulario con Proyecto fijo (`OBRAS PUBLICAS`), Fase fija (`2026`), Subproyecto, Nombre, Monto, Prioridad, Carta PDF (máx. 40 MB), punto marcado en mapa y metadatos del cliente.
* **Lógica de Decisión:** Si la ruta es estándar, resuelve la EECC según la central del punto en el mapa y bloquea el campo. Si la ruta incluye `?zona=true`, habilita el menú de selección libre de EECC. Valida que el archivo sea PDF y no exceda 40 MB. Al persistir, genera el código `M-AA-MM-XXX`.
* **Resultado y Efecto:** Creación de registro en base de datos y almacenamiento de PDF en S3. Despliegue de pop-up modal: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"` con botón `OK` para retornar a `/banIMadre`.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_registro/getItemplanMadre`, `validaRegistroItemplanMadre` y vistas asociadas.

#### Capacidad 3: Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos [HU-FIJ-227]
* **Propósito Operativo:** Proveer el modal `Editar carta de ItemPlan Madre` para actualizar metadatos con `FEC. RECEPCION` bloqueada y reemplazo de carta PDF (máx. 40 MB), así como la acción `Ver ItemPlan Hijo` para desplegar la grilla modal de Itemplans Hijos generados para el pago de POs de MO y Materiales (a excepción del diseño).
* **Criterios de Entrada:** Selección del ícono de lápiz (edición de carta) o ícono de organigrama/jerarquía (inspección de hijos) en la grilla principal.
* **Lógica de Decisión:**
  * En edición: Muestra fecha de recepción en modo solo lectura; permite editar cliente, número de carta, nombre madre, CUI, monto, prioridad y reemplazar PDF (máx. 40 MB). Persiste en BD y S3.
  * En inspección de hijos: Consulta obras hijas asociadas al Itemplan Madre y totaliza costos acumulados de materiales y mano de obra para partidas de obra física.
* **Resultado y Efecto:** Actualización inmediata de metadatos/carta en la grilla principal o visualización del desglose financiero en el modal `#modalItemplanHijos`.
* 📌 *Traza Legacy:* Reemplaza `getEditItemplanMadre`, `updateConPrioridad`, `updateSinPrioridad`, `modalItemplanHijos` y `lstItemplanHijo`.

---

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST / BDD Gherkin)

#### Escenario 1: Consulta Exitosa en Bandeja con Filtro por Código (Happy Path - HU-FIJ-225)
* **Dado que** el Gestor de Integratel cuenta con sesión activa y Permiso DB 285 en la bandeja `/banIMadre`,
* **Cuando** ingresa el código `M-26-10-016` en `#inputItemplanMadre` y presiona el botón `CONSULTAR`,
* **Entonces** el sistema valida el formato, realiza la búsqueda y renderiza la grilla de 17 columnas mostrando `ITEMPLAN MADRE`, `CUI`, `ITEMPLAN HIJOS`, `NOMBRE PLAN`, `PEP`, `PROYECTO` (`OBRAS PUBLICAS`), `SUB PROYECTO`, `PRIORIDAD`, `MONTO`, `SOLICITUD`, `ORDEN DE COMPRA`, `EECC`, `ENCARGADO`, `NÚMERO DE CARTA`, `FECHA DE RECEPCIÓN`, `ESTADO` y los íconos de acciones correspondientes.

#### Escenario 2: Alta de Itemplan Madre con Restricción de Zona y Autocompletado de EECC (HU-FIJ-226)
* **Dado que** el Gestor de Integratel pulsa el botón `Nuevo ItemPlan Madre` accediendo a `getItemplanMadre`,
* **Cuando** completa el formulario seleccionando el subproyecto, nombre, monto, adjunta la carta en PDF de 15 MB y hace clic en el mapa de Google Maps sobre un punto geográfico de Lima,
* **Entonces** el sistema autocompleta automáticamente las Coordenadas X/Y, Departamento, Provincia y Distrito, bloquea el campo `EMPRESA COLABORADORA` asignando la contrata de la central técnica (ej: `TECHTRONIC`), y al presionar `Registrar`, genera el código `M-26-10-016` y despliega el pop-up modal con check verde: *"Se ha creado con éxito el ITEMPLAN MADRE: M-26-10-016"*.

#### Escenario 3: Alta de Itemplan Madre Sin Restricción de Zona con Selección Manual de EECC (HU-FIJ-226)
* **Dado que** el Gestor de Integratel pulsa el botón `Nuevo ItemPlan Madre (Sin Rest. Zona)` accediendo a `getItemplanMadre?zona=true`,
* **Cuando** marca el punto en el mapa de Google Maps,
* **Entonces** el sistema autocompleta las coordenadas y ubigeo pero mantiene habilitado el campo `EMPRESA COLABORADORA` como un menú desplegable interactivo, permitiendo al Gestor seleccionar libremente cualquier contrata contratada sin importar la central del mapa.

#### Escenario 4: Bloqueo de Fecha de Recepción y Actualización de Carta PDF en Modal de Edición (HU-FIJ-227)
* **Dado que** el Gestor de Integratel pulsa el ícono de lápiz en la fila de una obra madre abriendo el modal `Editar carta de ItemPlan Madre`,
* **Cuando** visualiza el campo `FEC. RECEPCION`,
* **Entonces** constata que se encuentra bloqueado para edición (solo lectura), permitiéndole modificar el nombre de cliente, número de carta, CUI, monto, prioridad y reemplazar la carta PDF siempre que el archivo no supere los 40 MB, persistiendo los cambios al presionar `Actualizar`.

#### Escenario 5: Inspección de Itemplans Hijos para Pago de POs de Mano de Obra y Materiales (HU-FIJ-227)
* **Dado que** el Gestor de Integratel visualiza un expediente en la grilla principal con obras hijas asociadas,
* **Cuando** presiona el ícono de organigrama/jerarquía (`Ver ItemPlan Hijo`),
* **Entonces** el sistema despliega el modal `#modalItemplanHijos` listando los Itemplan Hijos generados para el pago de POs de Mano de Obra (MO) y Materiales (excluyendo diseño), con el desglose por tramo y los totalizadores de costos acumulados en el pie de tabla.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-225` | Consulta y Filtrado en Bandeja Principal de Registros | `Draft` | [HU-FIJ-225-input.md](../../../../04_borradores/HU-FIJ-225/HU-FIJ-225-input.md) |
| `HU-FIJ-226` | Registro y Alta de Itemplan Madre con y sin Restricción de Zona | `Draft` | [HU-FIJ-226-input.md](../../../../04_borradores/HU-FIJ-226/HU-FIJ-226-input.md) |
| `HU-FIJ-227` | Edición de Carta de Itemplan Madre e Inspección de Jerarquía de Hijos | `Draft` | [HU-FIJ-227-input.md](../../../../04_borradores/HU-FIJ-227/HU-FIJ-227-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :---: | :---: | :--- | :--- |
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Versión base inicial homologada a 8 secciones según SKILL.md. |
| `2.0.0` | 2026-10-16 | Antigravity AI / Gestor Integratel TDP | **Reestructuración, formalización funcional y aprobación oficial:**<br>1. Estado del flujo actualizado a **`APROBADO`**.<br>2. Estandarización de la nomenclatura canónica de Itemplan Madre exclusivamente como **`M-AA-MM-XXX`** (ej: `M-26-10-016`) en todo el documento, diagramas, mensajes y criterios de aceptación.<br>3. Establecimiento del **Gestor de Integratel (TDP)** como responsable exclusivo al 100% del módulo y desvinculación formal de la EECC (no interviene en el submódulo).<br>4. Integración de la matriz completa de **17 columnas de la grilla principal** en `/banIMadre` y controles de tabla (`15 Filas`, búsqueda rápida y utilidades).<br>5. Especificación detallada de las dos rutas de alta: estándar (`getItemplanMadre`) y sin restricción de zona (`getItemplanMadre?zona=true`), con la regla de selección libre de EECC por parámetro de URL.<br>6. Formalización de la regla de **georreferenciación 100% por mapa Google Maps** (sin tipeo manual de coordenadas) para derivación territorial.<br>7. Integración del modal **`Editar carta de ItemPlan Madre`** con campo `FEC. RECEPCION` bloqueado (solo lectura), campos editables y límite de carta PDF a **40 MB**.<br>8. Especificación del pop-up modal con check verde de confirmación de alta: `"Se ha creado con éxito el ITEMPLAN MADRE: [CÓDIGO]"` y botón `OK`.<br>9. Actualización integral de diagramas Mermaid (Flowchart y Secuencia) conforme a las reglas de Poka-Yoke sintáctico y alineación INVEST a 3 historias de usuario (`HU-FIJ-225`, `HU-FIJ-226`, `HU-FIJ-227`). |
