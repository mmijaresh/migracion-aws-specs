---
flow_id: "FL-FIJ-RT-BANIMADREVALI"
name: "Flujo de Gestión y Validación de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-231"
    - "HU-FIJ-232"
    - "HU-FIJ-233"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banIMadreVali"
  permission_db_id: 299
  controller: "controllers/cf_itemplan_madre/C_bandeja_validacion.php"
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

# Flujo de Gestión y Validación de Itemplan Madre en Obras Públicas (`/banIMadreVali`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADREVALI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_itemplan_madre/C_bandeja_validacion.php`  
> **Permiso ID:** `299` | **Ruta:** `/banIMadreVali`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-231`, `HU-FIJ-232`, `HU-FIJ-233`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, auditoría de calidad y dictamen técnico de validación por frentes especializados (Diseño y Operaciones) sobre los expedientes de Obras Públicas bajo la jerarquía de **Itemplan Madre** e **Itemplan Hijos**.

* **Ruta de Acceso Web Legacy:** `banIMadreVali` (`cf_itemplan_madre/C_bandeja_validacion.php`).
* **Vista Principal Legacy:** `vf_itemaplan_madre/v_bandeja_validacion.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299` (Submódulo dependiente del menú `298 - O. Publicas`).
* **Objetivo de Negocio:** Permitir a los gestores de planta externa, supervisores de obras públicas y auditores de ingeniería evaluar la calidad técnica de cada Itemplan Hijo (`planobra`), registrar el dictamen de aprobación o rechazo en los frentes de Diseño (`estado_di`) y Operaciones (`estado_ope`), actualizar las Posiciones de Orden (PO) a estado Validado y, al completarse el 100% de hijos conformes, orquestar el cierre de la obra madre disparando las Solicitudes de Certificación y Edición de Orden de Compra ante SAP ERP.

### 1.1 Alcance y Participantes del Proceso
Aplica a los **Gestores de Obra**, **Gestores OO.PP.**, **Jefes de Territorio Ingeniería** y **Auditores de Calidad** autorizados en la plataforma HubLean con el Permiso DB 299.

### 1.2 Matriz RACI de Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones | Gobernanza RACI |
| :--- | :--- | :---: |
| **Gestor de Calidad / Auditor de Diseño (TDP)** | Evalúa la conformidad de la ingeniería de detalle, metrados y planos de los Itemplan Hijos, emitiendo el dictamen técnico en `estado_di`. | **A / R** |
| **Supervisor de Operaciones / Planta Externa (TDP)** | Evalúa la viabilidad constructiva, interferencias físicas y avance de campo de los Itemplan Hijos, dictaminando en `estado_ope`. | **A / R** |
| **Sistema PlanObra / Core Fija / SAP ERP** | Valida sesión RBAC con Permiso DB 299, actualiza las POs a estado Validado (5), detecta la culminación atómica del lote de obras hijas y gatilla `generarSolicitudOcCertiEdi` hacia SAP ERP. | **S** |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Expedientes Madre en Grilla Principal

Esta modalidad permite consultar el inventario de obras madre pendientes de validación, filtrar por código maestro y verificar si el expediente cuenta con obras ejecutadas.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `inputItemplanMadre` | Código Itemplan Madre | Input de Texto | Entrada del usuario | `onchange` / `keypress` | Código maestro alfanumérico único (`M-XX-XX-XXX`) de hasta 15 caracteres. |
| `btnConsultar` | CONSULTAR | Botón Primario | Acción manual | `onClick` | Invoca `busqItemplanMadre()` enviando petición a `/busqItemplaMadreConVali`. |
| `contTablaItems` | Grilla de Itemplans Madre | Tabla Interactiva | `getDataTablaItemMadre` | Paginación / Click | Muestra Itemplan Madre, Hijos, Nombre, Proyecto, Subproyecto, Monto, OC, Carta y Acciones. |
| `btnCheckAllHijos` | Ver Obras Hijas para Validar | Icono Fila (`zmdi-check-all`) | Obras con ejecución | `onClick` | Invoca `modalItemplanHijos(itemplanMadre)` y abre el modal `#modalItemplanHijos`. |
| `btnDescargarCarta` | Descargar Carta PDF | Icono Fila (`zmdi-download`) | `itemplan_madre.carta_pdf` | `onClick` | Descarga el documento oficial en PDF vinculado a la obra pública. |
| `btnRechazarMadre` | Rechazar Expediente Madre | Botón / Icono Fila | Fila seleccionada | `onClick` | Invoca `rechazarSolicitud(el)` enviando petición a `/Madre/Rechazo` tras confirmación SweetAlert. |

### 2.2 Modalidad Inspección y Dictamen Técnico de Obras Hijas en `#modalItemplanHijos`

Esta modalidad permite auditar el listado de Itemplan Hijos, revisar costos acumulados de materiales y mano de obra, y emitir el dictamen por frente técnico en `#modalVali`.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalItemplanHijos` | Detalle de Obras Hijas | Contenedor Modal | Invocado por fila | Apertura modal | Carga el listado de hijos y estados técnicos mediante `/lstItemplanHijoVali`. |
| `data-table2` | Grilla de Itemplan Hijos | Tabla Interactiva | `hijosItemMadreDetalle` | Renderizado | Columnas: Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado, Validación Diseño, Validación Operación y Costos. |
| `btnValiDise` | Dictaminar Diseño | Icono Acción (`zmdi-edit`) | `estado_di` de la obra | `onClick` | Invoca `modalValiOpe(itemPlan, 1)` y abre `#modalVali` con título "VALIDACION DE DISEÑO". Check verde si Aprobado (2) o X roja si Rechazado (3). |
| `btnValiOpe` | Dictaminar Operaciones | Icono Acción (`zmdi-edit`) | `estado_ope` de la obra | `onClick` | Invoca `modalValiOpe(itemPlan, 2)` y abre `#modalVali` con título "VALIDACION DE OPERACION". Check verde si Aprobado (2) o X roja si Rechazado (3). |
| `btnDetalleEconomico` | Ver Análisis Económico | Icono Detalle (`zmdi-money`) | Fila de hijo | `onClick` | Abre en nueva pestaña `/getAnalisisEconomico?itemplan=[itemplan]` para auditar partidas. |
| `modalVali` | Ventana de Dictamen Técnico | Contenedor Modal | Invocado por botón | Apertura modal | Formulario de dictamen para el Itemplan Hijo en el frente seleccionado. |
| `selectEstado` | Acción / Dictamen | Desplegable (Select2) | Catálogo de dictamen | `onchange` | Opciones: `2: APROBAR`, `3: RECHAZAR`. Obligatorio. |
| `textComentario` | Sustento de Dictamen | Área de Texto (`textarea`) | Entrada del usuario | Entrada de texto | Justificación técnica obligatoria del dictamen emitido (`itValidar`). |
| `boton_multiuso` | Guardar Dictamen | Botón Primario | Formulario modal | `onClick` | Invoca `validarOpex(itemPlan, colum)` enviando petición a `/itValidar`. |

### 2.3 Modalidad Rechazo Transaccional del Expediente Madre en `#modalRechazo`

Esta modalidad permite al auditor rechazar el expediente madre completo cuando se detectan desviaciones críticas no subsanables, cancelando las POs de diseño y devolviendo la obra a fase de ingeniería.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `cbxValida` | Conforme / No Conforme | Checkbox | Entrada del usuario | `onchange` | Marca que la obra no ha sido ejecutada conforme (`checkValida: 3 o 4`). |
| `comentarioText` | Justificación de Rechazo | Área de Texto (`textarea`) | Entrada del usuario | Entrada de texto | Sustento técnico obligatorio con mínimo 5 caracteres de longitud. |
| `btnConfirmarRechazo` | Guardar Datos | Botón Primario SweetAlert | Acción manual | `onClick` | Envía petición POST a `/Madre/Rechazo` ejecutando transacción atómica de rollback. |

---

## 3. Diagrama del Flujo de Proceso

El siguiente diagrama detalla la orquestación integral del proceso de consulta, inspección por frentes de diseño/operaciones y dictamen del Itemplan Madre:

```mermaid
flowchart TD
    Start(["Inicio: Usuario accede a /banIMadreVali"]) --> AuthCheck{"¿Usuario posee Permiso 299?"}
    
    AuthCheck -- No --> DenyAccess["Redireccionar a Login con Error de Acceso"]
    DenyAccess --> EndDenied(["Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadView["Cargar Vista v_bandeja_validacion.php y Filtros"]
    LoadView --> UserFilter["Usuario ingresa código de Itemplan Madre y presiona 'CONSULTAR'"]
    UserFilter --> ExecSearch["Enviar Petición AJAX a /busqItemplaMadreConVali"]
    
    ExecSearch --> QueryMadre["Consultar itemplan_madre y verificar obras ejecutadas en m_utils"]
    QueryMadre --> RenderGrid["Renderizar Grilla Principal de Obras Madre (#data-table)"]
    
    RenderGrid --> ActionChoice{"¿Qué gestión desea realizar el usuario?"}
    
    ActionChoice -- "Auditar Obras Hijas" --> ClickHijos["Click en 'Ver Itemplan Hijos' (#modalItemplanHijos)"]
    ClickHijos --> FetchHijos["Enviar Petición AJAX a /lstItemplanHijoVali"]
    FetchHijos --> OpenModalHijos["Desplegar Modal #modalItemplanHijos con Grilla #data-table2"]
    
    OpenModalHijos --> SelectFront{"¿Qué frente técnico se evalúa en el Itemplan Hijo?"}
    SelectFront -- "Frente Diseño" --> OpenValiDis["Abrir Modal #modalVali: VALIDACION DE DISEÑO (estado_di)"]
    SelectFront -- "Frente Operaciones" --> OpenValiOpe["Abrir Modal #modalVali: VALIDACION DE OPERACION (estado_ope)"]
    
    OpenValiDis --> FillDictamen["Seleccionar Acción (Aprobar/Rechazar) e ingresar sustento"]
    OpenValiOpe --> FillDictamen
    
    FillDictamen --> SubmitVali["Enviar Petición POST a /itValidar"]
    SubmitVali --> UpdatePO["Actualizar estado_di o estado_ope y cambiar PO a estado 5 (PO_VALIDADO)"]
    UpdatePO --> CheckAllChildren{"¿Están el 100% de Itemplan Hijos Validados en ambos frentes?"}
    
    CheckAllChildren -- No --> CloseVali["Mantener Itemplan Madre en Validación y notificar éxito"]
    CheckAllChildren -- Sí --> CloseMadre["Transicionar Itemplan Madre a Estado TERMINADO"]
    CloseMadre --> GenOCSAP["Disparar generarSolicitudOcCertiEdi para emitir Solicitudes OC en SAP ERP"]
    
    ActionChoice -- "Rechazar Expediente Madre" --> ClickReject["Click en Rechazar Expediente Madre"]
    ClickReject --> OpenPromptReject["Abrir Ventana SweetAlert para ingresar motivo (mínimo 5 caracteres)"]
    OpenPromptReject --> SubmitReject["Enviar Petición POST a /Madre/Rechazo"]
    SubmitReject --> RollbackMadre["Iniciar Transacción: Cancelar POs de diseño, insertar log_po y retornar madre a diseño"]
    
    CloseVali --> RefreshGrid["Recargar Grilla de Obras Madre"]
    GenOCSAP --> RefreshGrid
    RollbackMadre --> RefreshGrid
    RefreshGrid --> EndFlow(["Fin del Flujo Operativo"])
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

La interacción entre el navegador web, el controlador CodeIgniter, la base de datos MySQL y la integración con SAP ERP se ilustra en el siguiente diagrama:

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Auditor de Calidad / Gestor OO.PP.
    participant UI as Navegador Web (v_bandeja_validacion)
    participant Ctrl as Controlador (C_bandeja_validacion)
    participant Model as Modelo (m_bandeja_validacion)
    participant Utils as Utilidades (m_utils)
    participant DB as Base de Datos MySQL
    participant SAP as SAP ERP (Módulo Órdenes de Compra)

    Auditor->>UI: Accede a ruta /banIMadreVali
    UI->>Ctrl: GET /banIMadreVali
    Ctrl->>Ctrl: Validar sesión y Permiso ID 299
    Ctrl->>Model: getDataTablaItemMadre()
    Model->>DB: SELECT en itemplan_madre, subproyecto y detalle_obras_publicas
    DB-->>Model: Dataset de expedientes madre
    Ctrl-->>UI: Renderizar vista con grilla inicial #data-table
    
    Auditor->>UI: Ingresa Itemplan Madre y presiona "CONSULTAR"
    UI->>Ctrl: POST /busqItemplaMadreConVali (itemplanMadre)
    Ctrl->>Model: getDataTablaItemMadre(itemplanMadre)
    Model->>DB: SELECT filtrado por código madre
    DB-->>Model: Registros coincidentes
    Ctrl-->>UI: JSON { tablaItemMadre: html_grilla }
    UI-->>Auditor: Grilla actualizada con botón de obras hijas

    Auditor->>UI: Presiona icono "Ver Itemplan Hijos"
    UI->>Ctrl: POST /lstItemplanHijoVali (itemplanMadre)
    Ctrl->>Model: hijosItemMadreDetalle(itemplanMadre)
    Model->>DB: SELECT en planobra JOIN subproyecto, empresacolab, estadoplan
    DB-->>Model: Obras hijas con estados de validación
    Ctrl-->>UI: JSON { tablaItemHijos: html_modal, error: 0 }
    UI-->>Auditor: Despliega modal #modalItemplanHijos con tabla #data-table2

    Auditor->>UI: Presiona icono de validación en Diseño u Operaciones
    UI->>UI: Abre modal #modalVali con título respectivo
    Auditor->>UI: Selecciona Acción (Aprobar/Rechazar), ingresa comentario y guarda
    UI->>Ctrl: POST /itValidar (itemPlan, itemPlanPE, selectEstado, colum, textComentario)
    Ctrl->>Ctrl: Validar formatos de Itemplan con Cobra::validarFormatoIP
    Ctrl->>Model: UpdatevalidarItemplan(itemPlan, colum, selectEstado, textComentario)
    Model->>DB: UPDATE itemplan_vali_madre
    Ctrl->>Utils: updatePObyItemplan(itemPlan, 5)
    Utils->>DB: UPDATE planobra_po SET estado_po = 5 WHERE itemplan = ?
    Ctrl->>Model: getCantidaItemplanHijosValidados(itemPlanPE)
    Model->>DB: SELECT COUNT(*) hijos validados vs total
    DB-->>Model: Resultado de validación del lote
    alt 100% de Hijos Validados
        Ctrl->>DB: UPDATE itemplan_madre SET idEstado = 4 (TERMINADO)
        Ctrl->>SAP: Invocar generarSolicitudOcCertiEdi (Solicitudes OC de Certificación y Edición)
        SAP-->>Ctrl: Confirmación de recepción en SAP ERP
    end
    Ctrl-->>UI: JSON { error: 0, msj: "Se valido correctamente" }
    UI-->>Auditor: Notificación SweetAlert de éxito y recarga reactiva de grilla

    opt Rechazo del Expediente Madre
        Auditor->>UI: Presiona icono "Rechazar Expediente Madre"
        UI->>UI: Abre diálogo SweetAlert con checkbox y justificación obligatoria
        Auditor->>UI: Confirma rechazo con sustento mayor a 5 caracteres
        UI->>Ctrl: POST /Madre/Rechazo (itemplan, codigo_solicitud, comentario, checkValida)
        Ctrl->>Ctrl: Iniciar transacción BD (TransactionBegin)
        Ctrl->>Model: cancelarPoByIpAndCod(itemplan)
        Model->>DB: Anular POs de diseño e insertar en log_po
        Ctrl->>Model: returnItemplanMadreToDesingExecuted(itemplan)
        Model->>DB: UPDATE itemplan_madre SET idDiseEje = 2 (DISEÑO EJECUTADO)
        Ctrl->>Model: insertLogIpMadre(itemplan, comentario, ...)
        Model->>DB: INSERT INTO log_itemplan_madre
        Ctrl->>Ctrl: Confirmar transacción (TransactionCommit)
        Ctrl-->>UI: JSON { error: 0, msj: "Se rechazo la Solicitud!" }
        UI-->>Auditor: Notificación SweetAlert de rechazo y retorno a diseño
    end
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida las validaciones, códigos de excepción y mensajes del catálogo SSOT aplicables a la validación de Itemplan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Fallo en la recuperación del desglose de obras hijas en `/lstItemplanHijoVali`. | Reintentar la operación o comprobar la conectividad con la base de datos. |
| `MSG-FIJ-682` | Advertencia | *"Ingrese comentario"* | Intento de enviar el dictamen técnico en `#modalVali` dejando el campo de comentario vacío. | Ingresar la justificación técnica obligatoria del dictamen. |
| `MSG-FIJ-683` | Advertencia | *"Selecione accion"* | Intento de guardar la validación sin seleccionar si la obra queda Aprobada (2) o Rechazada (3). | Seleccionar una opción válida en el desplegable de acción. |
| `MSG-FIJ-684` | Éxito | *"Se valido correctamente"* | Dictamen técnico registrado con éxito en `itemplan_vali_madre` y PO actualizada a Validada. | Continuar con la evaluación de los demás hijos o cerrar la modal. |
| `MSG-FIJ-685` | Advertencia | *"Debe Ingresar un comentario con al menos 5 caracteres para rechazar el expediente."* | Longitud insuficiente en la justificación de rechazo del expediente madre en `/Madre/Rechazo`. | Completar el sustento formal explicando la no conformidad detectada. |
| `MSG-FIJ-686` | Éxito | *"Se rechazo la Solicitud! Asegurese de validar la informacion!"* | Ejecución exitosa de la transacción de rechazo del expediente madre y anulación de POs. | Verificar el expediente en el módulo de seguimiento de diseño. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/banIMadreVali` y a sus operaciones transaccionales exige que el usuario posea el permiso `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299` en su perfil activo.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda emisión de dictamen técnico en Diseño u Operaciones y todo rechazo de expediente madre debe registrar obligatoriamente el usuario, la estampa de tiempo y la justificación escrita en las bitácoras de auditoría.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** El expediente del Itemplan Madre solo alcanzará el estado `TERMINADO` (Estado 4) y gatillará la emisión de Solicitudes OC en SAP ERP cuando el 100% de sus obras hijas se encuentren validadas y aprobadas en ambos frentes.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** Los frentes de Diseño (`estado_di`) y Operaciones (`estado_ope`) son autónomos y pueden validarse en tiempos diferenciados, pero ambos deben registrar estado `2: APROBADO` para declarar la conformidad técnica del Itemplan Hijo.
* **RN-FIJ-017 (Integridad de Documentos PDF de Obras Públicas):** Toda validación técnica debe contrastarse obligatoriamente contra los planos, metrados y la carta oficial de obra pública disponible en el expediente documental.
* **RN-FIJ-018 (Consistencia de Estados del Plan de Obra):** La aprobación técnica de un Itemplan Hijo actualiza de forma obligatoria la Posición de Orden de compra asociada a estado `5: PO_VALIDADO` en `planobra_po`.
* **RN-FIJ-019 (Bloqueo de Modificación tras Liberación):** El rechazo de un expediente madre mediante `/Madre/Rechazo` requiere una transacción atómica que anula las POs asociadas, registra la bitácora en `log_po` y revierte el estado de la obra madre a `DISEÑO EJECUTADO`.
* **RN-FIJ-020 (Correlación de Código de Obra Pública):** Los códigos de Itemplan Madre e Itemplan Hijo evaluados deben cumplir con la estructura canónica y mantener correspondencia unívoca en la jerarquía de proyectos.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Búsqueda de Expedientes Madre para Validación [HU-FIJ-231]
* **Propósito Operativo:** Proveer una grilla reactiva y controles de búsqueda para auditar los expedientes madre de obras públicas que requieren validación técnica previa a su certificación.
* **Criterios de Entrada:** Usuario autenticado con rol de Auditor de Calidad / Gestor OO.PP. y Permiso DB 299. Código opcional de Itemplan Madre en `#inputItemplanMadre`.
* **Lógica de Decisión:** Consulta `itemplan_madre` relacionando subproyecto, EECC y detalle de obras públicas. Evalúa si posee obras ejecutadas para habilitar el icono de acceso al detalle de hijas.
* **Resultado y Efecto:** Despliegue de la tabla interactiva `#data-table` con indicadores de estado y botones de acción contextual.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_validacion/consultaTablaItemplanMadre`, `getTbItemsMadre` y la vista inicial `v_bandeja_validacion.php`.

#### Capacidad 2: Evaluación Técnica y Dictamen de Validación por Frente [HU-FIJ-232]
* **Propósito Operativo:** Proveer una modal interactiva para evaluar individualmente los Itemplan Hijos en los frentes de Diseño y Operaciones, registrando el dictamen técnico de aprobación o rechazo con sustento obligatorio.
* **Criterios de Entrada:** Selección del icono de obras hijas, selección del frente técnico a dictaminar (Diseño u Operaciones) y captura de justificación obligatoria.
* **Lógica de Decisión:** Valida formatos alfanuméricos. Actualiza `estado_di` o `estado_ope` en `itemplan_vali_madre` y actualiza la PO a estado Validado (5). Verifica si el 100% de hijos están aprobados para cerrar la obra madre y disparar Solicitudes OC de Certificación y Edición en SAP ERP.
* **Resultado y Efecto:** Actualización de estados técnicos, persistencia en bitácora y emisión automática de solicitudes de certificación en SAP cuando se alcanza la conformidad total.
* 📌 *Traza Legacy:* Reemplaza `hijosItemMadre`, `hijosItemMadreDetalle`, `validarItemplan`, `generarSolicitudOcCertiEdi` y los modales `#modalItemplanHijos` y `#modalVali`.

#### Capacidad 3: Rechazo Transaccional de Expediente Madre [HU-FIJ-233]
* **Propósito Operativo:** Permitir al auditor rechazar el expediente macro completo cuando se identifican incumplimientos insubsanables, ejecutando el rollback de POs y devolviendo la obra a diseño.
* **Criterios de Entrada:** Selección de la opción de rechazo de expediente madre, confirmación de no conformidad y comentario de sustento con longitud mínima de 5 caracteres.
* **Lógica de Decisión:** Inicia transacción BD. Cancela las POs de diseño vinculadas, registra las trazas de anulación en `log_po`, revierte el estado de la obra madre a `DISEÑO EJECUTADO` y registra la bitácora en `log_itemplan_madre`.
* **Resultado y Efecto:** Expediente madre retornado a fase de diseño, POs canceladas y notificación de éxito transaccional al operador.
* 📌 *Traza Legacy:* Reemplaza `rechazoItemplanMadre` y el diálogo de confirmación SweetAlert.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Órdenes de Compra (SAP ERP):** Recibe las Solicitudes OC de Certificación y Edición disparadas automáticamente al validar el 100% de obras hijas.
2. **Consola de Seguimiento de Diseño:** Recibe los expedientes madre rechazados para su replanteo y corrección de planos y partidas.
3. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Refleja la conformidad de las POs validadas en las tarjetas de avance técnico.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Consulta Exitosa de Expedientes Madre Pendientes de Validación (Happy Path)**
  * **Dado que** el Auditor de Calidad accede con Permiso DB 299 a la consola `/banIMadreVali`,
  * **Cuando** ingresa el código maestro de la obra y pulsa "CONSULTAR",
  * **Entonces** el sistema consulta `itemplan_madre` y renderiza la grilla `#data-table` con el botón Check All habilitado si existen obras con avance ejecutado.

* **Escenario 2: Aprobación Técnica de Obra Hija y Cierre Automático del Madre**
  * **Dado que** el operador inspecciona los Itemplan Hijos en `#modalItemplanHijos` y selecciona el último hijo pendiente de validar,
  * **Cuando** abre `#modalVali`, selecciona "APROBAR", ingresa el comentario de sustento y confirma el dictamen,
  * **Entonces** el sistema actualiza la bandera técnica, transiciona la PO a estado 5, detecta que se alcanzó el 100% de validación, transiciona el Itemplan Madre a `TERMINADO` y dispara las Solicitudes OC de Certificación y Edición ante SAP ERP.

* **Escenario 3: Bloqueo de Dictamen por Falta de Comentario Obligatorio (Excepción)**
  * **Dado que** el auditor intenta dictaminar una obra en `#modalVali`,
  * **Cuando** selecciona la acción sin haber ingresado texto en el campo `#textComentario`,
  * **Entonces** el sistema interrumpe el envío emitiendo la alerta `MSG-FIJ-682`: *"Ingrese comentario"* y enfocando el control correspondiente.

---

## 8. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica a 8 secciones según SKILL.md: eliminación de secciones de exportación falsas, catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-681` a `686`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-231`, `HU-FIJ-232`, `HU-FIJ-233`). |


