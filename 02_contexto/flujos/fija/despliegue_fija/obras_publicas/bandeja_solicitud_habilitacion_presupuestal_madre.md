---
flow_id: "FL-FIJ-RT-BANSOLHABPRE"
name: "Flujo de Gestión y Habilitación Presupuestal de Itemplan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-228"
    - "HU-FIJ-229"
    - "HU-FIJ-230"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banSolHabPre"
  permission_db_id: 406
  controller: "controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php"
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

# Flujo de Gestión y Habilitación Presupuestal de Itemplan Madre en Obras Públicas (`/banSolHabPre`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANSOLHABPRE`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php`  
> **Permiso ID:** `406` | **Ruta:** `/banSolHabPre`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-228`, `HU-FIJ-229`, `HU-FIJ-230`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta, registro de sustento técnico y asignación de la Posición de Estructura de Proyecto (**PEP1 de 20 caracteres**) para expedientes macro de Obras Públicas bajo la figura de **Itemplan Madre**.

* **Ruta de Acceso Web Legacy:** `banSolHabPre` (`cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre.php`).
* **Vista Principal Legacy:** `vf_itemaplan_madre/v_bandeja_solicitud_habilitacion_presupuestal_madre.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406` (Submódulo dependiente del menú `298 - O. Publicas`).
* **Objetivo de Negocio:** Permitir a los gestores de control estratégico, finanzas y presupuestos auditar las solicitudes de habilitación presupuestal emitidas para Itemplan Madre, fundamentar técnicamente el paso a estado gestionado y liquidar la solicitud asignando el código PEP1 correspondiente, lo cual desencadena la generación automática de la Solicitud de Orden de Compra ante SAP ERP.

### 1.1 Alcance y Participantes del Proceso
Aplica a los **Gestores GETEC**, **Controladores de Planificación Estratégica**, **Jefes de Territorio Ingeniería de Obras Públicas** y **Gestores de Certificación** autorizados en la plataforma HubLean con el Permiso DB 406.

### 1.2 Matriz RACI de Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones | Gobernanza RACI |
| :--- | :--- | :---: |
| **Gestor de Control Presupuestal / GETEC** | Audita las solicitudes en bandeja, evalúa la pertinencia del gasto, registra el sustento de gestión en estado `PENDIENTE` y valida el cupo presupuestal. | **A / R** |
| **Gestor de Finanzas y Asignación PEP** | Asigna la PEP1 de 20 caracteres en estado `GESTIONADO`, confirma la liquidación presupuestal y gatilla la emisión de Solicitud de OC. | **A / R** |
| **Sistema PlanObra / Core Fija / SAP ERP** | Valida sesión RBAC con Permiso DB 406, orquesta la máquina de estados de la solicitud (`1: PENDIENTE` -> `3: GESTIONADO` -> `2: ATENDIDO`) y ejecuta `fn_create_solicitud_oc_item_madre` en base de datos. | **S** |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Solicitudes Presupuestales en Grilla Principal

Esta modalidad inicial permite al gestor auditar las solicitudes de habilitación registradas en el sistema, filtrando por estado o códigos clave.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `selectEstado` | Estado de Solicitud | Desplegable (Select2) | Catálogo de estados | `onchange` | Opciones: `TODOS`, `1: PENDIENTE`, `3: GESTIONADO`, `2: ATENDIDO`. |
| `txtSolicitud` | Código Solicitud | Input de Texto | Entrada del usuario | `onchange` / `keypress` | Código unívoco de solicitud (`SHP-XXXX-XX-XXXXX`) de hasta 17 caracteres. |
| `txtItemplan` | Código Itemplan Madre | Input de Texto | Entrada del usuario | `onchange` / `keypress` | Código maestro alfanumérico del Itemplan Madre de hasta 16 caracteres. |
| `btnConsultar` | CONSULTAR | Botón Primario | Acción manual | `onClick` | Invoca `filtrarTablaHG()` enviando petición a `/filtrarTablaSolHabPresuMadre`. |
| `data-table` | Grilla de Solicitudes | Tabla Interactiva | `getTablaSolicitud` | Paginación / Click | Muestra Solicitud, Transacción, PEP1, IP Madre, CUI, Estado, OC, Fechas y Acciones. |
| `btnDescargarPdf` | Descargar Carta PDF | Icono Fila (`zmdi-collection-pdf`) | `itemplan_madre.carta_pdf` | `onClick` | Descarga la carta pedido oficial vinculada al expediente de obra pública. |
| `btnGestionar` | Gestionar Solicitud | Icono Fila (`zmdi-check`) | Fila en estado 1 | `onClick` | Invoca `abrirModalGestion(this)` y despliega el modal `#modalGestion`. |
| `btnLiquidar` | Liquidar Solicitud | Icono Fila (`zmdi-check-all`) | Fila en estado 3 | `onClick` | Invoca `abrirModalLiquidacion(this)` y despliega el modal `#modalLiquidacion`. |
| `btnVerComentario` | Ver Comentario | Icono Fila (`zmdi-comment-text`) | `shp.comentario_gestionado` | `onClick` | Invoca `abrirModalComentario(this)` y despliega el modal de solo lectura `#modalComentario`. |

### 2.2 Modalidad Registro de Sustento y Gestión Presupuestal en `#modalGestion`

Esta modalidad permite al gestor registrar el descargo o comentario de justificación para que una solicitud en estado `PENDIENTE` pase formalmente a estado `GESTIONADO`.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalGestion` | GESTIONAR SOLICITUD | Contenedor Modal | Invocado por fila | Apertura modal | Habilita el formulario de ingreso de sustento presupuestal. |
| `txtCodigoSolicitudGestion` | Código de Solicitud | Texto Informativo | Fila seleccionada | Visualización | Identificador de la solicitud bajo evaluación de sustento. |
| `comentario` | Comentario de Gestión | Área de Texto (`textarea`) | Entrada del usuario | Entrada de texto | Justificación técnica obligatoria de la habilitación presupuestal (`gestionarSolicitud`). |
| `btnGuardarGestion` | Confirmar Gestión | Botón Primario | Formulario modal | `onClick` | Envía petición POST a `/gestionarSolHabPresuMadre` transicionando la solicitud a estado 3. |

### 2.3 Modalidad Asignación PEP1 y Liquidación Presupuestal en `#modalLiquidacion`

Esta modalidad permite a los gestores financieros liquidar la solicitud en estado `GESTIONADO` ingresando la PEP1 oficial de 20 caracteres, lo cual dispara la generación de la Solicitud OC en SAP ERP.

| ID Elemento UI | Etiqueta / Nombre | Tipo Control | Origen de Datos | Evento / Acción | Regla / Validación de Negocio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `modalLiquidacion` | LIQUIDAR SOLICITUD | Contenedor Modal | Invocado por fila | Apertura modal | Habilita el formulario para la asignación de Elemento PEP1. |
| `txtCodigoSolicitudLiqui` | Código de Solicitud | Texto Informativo | Fila seleccionada | Visualización | Identificador de la solicitud a ser liquidada presupuestalmente. |
| `pep1` | Elemento PEP1 | Input Mask (20 caracteres) | Entrada del usuario | Entrada de texto | Código PEP oficial de SAP ERP con longitud exacta de 20 caracteres alfanuméricos. |
| `btnGuardarLiquidacion` | Confirmar Liquidación | Botón Primario | Formulario modal | `onClick` | Envía petición POST a `/liquiSolHabPresuMadre` transicionando la solicitud a estado 2. |
| `modalComentario` | Ver Comentario de Sustento | Contenedor Modal | Invocado por fila | Solo lectura | Muestra en `#comentario2` el texto de sustento registrado en la fase de gestión. |

---

## 3. Diagrama del Flujo de Proceso

El siguiente diagrama detalla la orquestación integral del proceso de filtrado, registro de sustento de gestión y liquidación con asignación de PEP1:

```mermaid
flowchart TD
    Start(["Inicio: Usuario accede a /banSolHabPre"]) --> AuthCheck{"¿Usuario posee Permiso 406?"}
    
    AuthCheck -- No --> DenyAccess["Redireccionar a Login con Error de Acceso"]
    DenyAccess --> EndDenied(["Fin: Acceso Denegado"])
    
    AuthCheck -- Sí --> LoadView["Cargar Vista v_bandeja_solicitud_habilitacion_presupuestal_madre.php"]
    LoadView --> UserFilter["Usuario define criterios: Estado, Código Solicitud o Itemplan Madre"]
    UserFilter --> ExecFilter["Enviar Petición AJAX a /filtrarTablaSolHabPresuMadre"]
    
    ExecFilter --> QueryBandeja["Consultar solicitud_habilitacion_presupuestal JOIN itemplan_madre"]
    QueryBandeja --> RenderGrid["Renderizar Grilla de Solicitudes (#data-table)"]
    
    RenderGrid --> ActionChoice{"¿Qué estado tiene la fila seleccionada?"}
    
    ActionChoice -- "Estado 1: PENDIENTE" --> ClickGestion["Click en 'Gestionar' (abrirModalGestion)"]
    ClickGestion --> OpenModalGestion["Abrir Modal #modalGestion"]
    OpenModalGestion --> InputComment["Ingresar comentario obligatorio de sustento"]
    InputComment --> SubmitGestion["Enviar Petición POST a /gestionarSolHabPresuMadre"]
    
    SubmitGestion --> ValComment{"¿Comentario válido y solicitud pendiente?"}
    ValComment -- No --> ErrComment["Mostrar Alerta: Comentario Requerido"]
    ValComment -- Sí --> UpdateGestion["Actualizar estado = 3 (GESTIONADO), fecha y usuario"]
    UpdateGestion --> CommitGestion["Confirmar Transacción y Recargar Grilla"]
    
    ActionChoice -- "Estado 3: GESTIONADO" --> ClickLiqui["Click en 'Liquidar' (abrirModalLiquidacion)"]
    ClickLiqui --> OpenModalLiqui["Abrir Modal #modalLiquidacion"]
    OpenModalLiqui --> InputPEP["Ingresar código PEP1 (exactamente 20 caracteres)"]
    InputPEP --> SubmitLiqui["Enviar Petición POST a /liquiSolHabPresuMadre"]
    
    SubmitLiqui --> ValPEP{"¿PEP1 válida (20 caracteres) y sin Solicitud OC previa?"}
    ValPEP -- No --> ErrPEP["Mostrar Error: Formato PEP1 errado o Solicitud OC existente"]
    ValPEP -- Sí --> GenOC["Ejecutar fn_create_solicitud_oc_item_madre(itemplan_m, pep1)"]
    GenOC --> UpdateLiqui["Actualizar estado = 2 (ATENDIDO), pep1, fecha y usuario atención"]
    UpdateLiqui --> CommitLiqui["Confirmar Transacción y Recargar Grilla"]
    
    ActionChoice -- "Ver Comentario" --> ClickComment["Click en 'Ver Comentario'"]
    ClickComment --> OpenModalComment["Abrir Modal #modalComentario en modo solo lectura"]
    OpenModalComment --> CloseComment["Cerrar Modal"]
    
    CommitGestion --> RefreshGrid["Actualizar Grilla Principal"]
    CommitLiqui --> RefreshGrid
    CloseComment --> RefreshGrid
    ErrComment --> OpenModalGestion
    ErrPEP --> OpenModalLiqui
    RefreshGrid --> EndFlow(["Fin del Flujo Operativo"])
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

La interacción entre el navegador web, el controlador CodeIgniter, la base de datos MySQL y la integración con SAP ERP se ilustra en el siguiente diagrama:

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Presupuestal / Finanzas
    participant UI as Navegador Web (v_bandeja_solicitud_habilitacion)
    participant Ctrl as Controlador (C_bandeja_solicitud_habilitacion)
    participant Model as Modelo (m_bandeja_sol_habilitacion_presupuestal)
    participant Utils as Utilidades (m_utils)
    participant DB as Base de Datos MySQL
    participant SAP as SAP ERP (Módulo Órdenes de Compra)

    Gestor->>UI: Accede a ruta /banSolHabPre
    UI->>Ctrl: GET /banSolHabPre
    Ctrl->>Ctrl: Validar sesión y Permiso ID 406
    Ctrl->>Model: getBandejaSolicitud('', '', '')
    Model->>DB: SELECT en solicitud_habilitacion_presupuestal, itemplan_madre, subproyecto
    DB-->>Model: Retornar solicitudes registradas
    Model-->>Ctrl: Array de solicitudes
    Ctrl-->>UI: Renderizar vista con grilla inicial #data-table
    
    opt Filtrado de Solicitudes
        Gestor->>UI: Selecciona Estado o ingresa Código y presiona "CONSULTAR"
        UI->>Ctrl: POST /filtrarTablaSolHabPresuMadre (soli, itemplan_m, estado)
        Ctrl->>Model: getBandejaSolicitud(itemplan_m, soli, estado)
        Model->>DB: Consulta con filtros aplicados
        DB-->>Model: Dataset filtrado
        Model-->>Ctrl: Retornar lista
        Ctrl-->>UI: JSON { tablaBandeja: html_grilla, error: 0 }
        UI-->>Gestor: Grilla actualizada
    end

    opt Transición a GESTIONADO (Estado 1 -> 3)
        Gestor->>UI: Presiona icono "Gestionar" en fila PENDIENTE
        UI->>UI: Abre modal #modalGestion
        Gestor->>UI: Ingresa comentario y presiona "Confirmar Gestión"
        UI->>Ctrl: POST /gestionarSolHabPresuMadre (solicitud, comentario)
        Ctrl->>Ctrl: Iniciar transacción BD (trans_begin)
        Ctrl->>Model: getInfoSolicitudHabPresu(codigo_solicitud)
        Model->>DB: SELECT * WHERE codigo_solicitud = ? AND estado = 1
        DB-->>Model: Registro de solicitud pendiente
        Ctrl->>Model: updateSolicitud(array('estado' => 3, 'comentario_gestionado' => ...))
        Model->>DB: UPDATE solicitud_habilitacion_presupuestal
        Ctrl->>Ctrl: Confirmar transacción (trans_commit)
        Ctrl-->>UI: JSON { tablaBandeja: html_refrescado, error: 0 }
        UI-->>Gestor: Notificación de éxito y actualización de estado a GESTIONADO
    end

    opt Liquidación Presupuestal y Emisión OC (Estado 3 -> 2)
        Gestor->>UI: Presiona icono "Liquidar" en fila GESTIONADO
        UI->>UI: Abre modal #modalLiquidacion
        Gestor->>UI: Ingresa código PEP1 (20 caracteres) y confirma
        UI->>Ctrl: POST /liquiSolHabPresuMadre (solicitud, pep1)
        Ctrl->>Ctrl: Iniciar transacción BD (trans_begin)
        Ctrl->>Model: getInfoSolicitudHabPresu(codigo_solicitud)
        Model->>DB: SELECT * WHERE codigo_solicitud = ? AND estado = 3
        DB-->>Model: Registro de solicitud gestionada
        Ctrl->>Utils: generarSolicitudCreaItemPlanMadre(itemplan_m, pep1)
        Utils->>DB: SELECT fn_create_solicitud_oc_item_madre(itemplan_m, pep1)
        DB->>SAP: Registrar Solicitud de Orden de Compra con PEP1
        SAP-->>DB: Confirmación de solicitud creada
        DB-->>Utils: flgValida = 1
        Ctrl->>Model: updateSolicitud(array('estado' => 2, 'pep1' => pep1, ...))
        Model->>DB: UPDATE solicitud_habilitacion_presupuestal SET estado = 2
        Ctrl->>Ctrl: Confirmar transacción (trans_commit)
        Ctrl-->>UI: JSON { tablaBandeja: html_refrescado, error: 0 }
        UI-->>Gestor: Notificación toast de éxito y estado actualizado a ATENDIDO
    end
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida las validaciones, códigos de excepción y mensajes del catálogo SSOT aplicables a la habilitación presupuestal de Itemplan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-671` | Error | *"Debe ingresar un comentario para gestionar la solicitud."* | Intento de enviar el formulario `#modalGestion` con el campo `#comentario` vacío. | Completar la justificación técnica de habilitación presupuestal. |
| `MSG-FIJ-672` | Bloqueante | *"Solo puede pasar a gestionado la solicitud si esta en estado pendiente."* | Intento de gestionar una solicitud que no se encuentra en estado `1: PENDIENTE`. | Verificar el estado actual de la solicitud en la grilla principal. |
| `MSG-FIJ-673` | Error | *"Debe ingresar una PEP1 para liquidar la solicitud presupuestal."* | Intento de confirmar el modal `#modalLiquidacion` sin ingresar el código PEP1. | Ingresar el código oficial del Elemento PEP emitido por SAP ERP. |
| `MSG-FIJ-674` | Error | *"El formato de la PEP1 esta errado. Debe contener exactamente 20 caracteres alfanuméricos."* | Longitud o estructura inválida en el campo `#pep1` evaluado por el backend. | Corregir la cadena ingresada asegurando la longitud estipulada de 20 caracteres. |
| `MSG-FIJ-675` | Bloqueante | *"No puede liquidar, el Itemplan Madre ya cuenta con una solicitud de OC previa."* | Inconsistencia de control: la obra madre ya posee una Solicitud de Orden de Compra activa. | Auditar el expediente en el módulo de Órdenes de Compra de Obras Públicas. |
| `MSG-FIJ-676` | Éxito | *"Se liquidó con éxito la solicitud y se generó la Solicitud de OC en SAP ERP."* | Ejecución exitosa de `liquiSolHabPresuMadre` y persistencia de la transición a estado `ATENDIDO`. | Continuar con el seguimiento en la bandeja de gestión de OC. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/banSolHabPre` y a las transacciones de gestión presupuestal exige que el usuario posea el permiso `ID_PERMISO_HIJO_BANDEJA_HABILITACION_PRESUPUESTAL = 406` en su perfil activo.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda transición de estado presupuestal (`PENDIENTE` -> `GESTIONADO` -> `ATENDIDO`) debe registrar obligatoriamente el identificador del usuario responsable, la estampa de tiempo (`fecha_gestionado`, `fecha_atencion`) y el comentario de sustento.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** La habilitación presupuestal de la obra madre es un prerrequisito mandatorio para autorizar la asignación de recursos y apertura de frentes en los Itemplan Hijos asociados.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** Si existen observaciones en las obras hijas, la solicitud presupuestal puede ser gestionada pero su liquidación final queda supeditada a la no existencia de bloqueos críticos en el expediente.
* **RN-FIJ-017 (Integridad de Documentos PDF de Obras Públicas):** Toda solicitud de habilitación presupuestal debe mantener el enlace íntegro a la carta oficial de pedido en formato PDF registrada durante el alta del Itemplan Madre.
* **RN-FIJ-018 (Consistencia de Estados del Plan de Obra):** La asignación de la Posición de Estructura de Proyecto (PEP1) exige de forma no negociable una longitud exacta de 20 caracteres alfanuméricos alineados al estándar SAP ERP de Planta Externa.
* **RN-FIJ-019 (Bloqueo de Modificación tras Liberación):** Queda estrictamente prohibida la liquidación de una solicitud si el Itemplan Madre ya posee una Solicitud de Orden de Compra activa registrada en `itemplan_madre_solicitud_orden_compra`.
* **RN-FIJ-020 (Correlación de Código de Obra Pública):** Los códigos de solicitud presupuestal deben respetar la estructura canónica `SHP-XXXX-XX-XXXXX` y mantener correlación unívoca con el Itemplan Madre correspondiente.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Solicitudes Presupuestales [HU-FIJ-228]
* **Propósito Operativo:** Proveer una grilla reactiva y filtros avanzados para consultar, auditar y dar seguimiento a las solicitudes de habilitación presupuestal de Itemplan Madre de obras públicas.
* **Criterios de Entrada:** Usuario autenticado con rol de Control Presupuestal / GETEC y Permiso DB 406. Filtros opcionales de Estado, Código de Solicitud y Código de Itemplan Madre.
* **Lógica de Decisión:** Consulta `solicitud_habilitacion_presupuestal` combinando datos de `itemplan_madre`, `subproyecto` y `estadoplan`. Renderiza los botones de acción dinámicamente según el estado de la solicitud (gestionar en estado 1, liquidar en estado 3 y ver comentario).
* **Resultado y Efecto:** Despliegue de la tabla interactiva `#data-table` con paginación en servidor y acceso a la descarga de la carta PDF.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_solicitud_habilitacion_presupuestal_madre/filtrarSolicitudHabPresu`, `getTablaSolicitud` y la vista inicial `v_bandeja_solicitud_habilitacion_presupuestal_madre.php`.

#### Capacidad 2: Registro de Sustento y Transición a Gestionado [HU-FIJ-229]
* **Propósito Operativo:** Permitir al gestor registrar el comentario de justificación técnica y financiera sobre una solicitud en estado `PENDIENTE` para transicionarla a `GESTIONADO`.
* **Criterios de Entrada:** Selección del icono de gestión en una fila en estado 1 y texto de sustento técnico obligatorio.
* **Lógica de Decisión:** Inicia transacción BD. Valida que el estado actual sea `1: PENDIENTE` y que el texto no esté vacío. Actualiza `solicitud_habilitacion_presupuestal` con `estado = 3`, `comentario_gestionado`, usuario y fecha actual.
* **Resultado y Efecto:** Transición de estado a `GESTIONADO`, registro en bitácora de auditoría y recarga reactiva de la grilla de solicitudes.
* 📌 *Traza Legacy:* Reemplaza `gestionarSolicitud` y el formulario modal `#modalGestion`.

#### Capacidad 3: Liquidación Presupuestal y Generación de Solicitud OC en SAP [HU-FIJ-230]
* **Propósito Operativo:** Permitir la asignación del código PEP1 de 20 caracteres a una solicitud en estado `GESTIONADO`, liquidando el requerimiento presupuestal y disparando la Solicitud de Orden de Compra en SAP ERP.
* **Criterios de Entrada:** Selección del icono de liquidación en una fila en estado 3, código PEP1 válido de 20 caracteres y ausencia de Solicitud OC previa.
* **Lógica de Decisión:** Valida estado actual igual a 3. Comprueba no existencia de Solicitud OC previa para el Itemplan Madre. Ejecuta `fn_create_solicitud_oc_item_madre` para integrar con SAP. Actualiza `estado = 2: ATENDIDO`, `pep1`, fecha y usuario de atención.
* **Resultado y Efecto:** Solicitud liquidada, Orden de Compra solicitada ante SAP ERP, actualización de indicadores presupuestales y notificación de éxito al usuario.
* 📌 *Traza Legacy:* Reemplaza `liquidarSolicitud`, `m_utils::generarSolicitudCreaItemPlanMadre` y el modal `#modalLiquidacion`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Órdenes de Compra (SAP ERP):** Recibe la Solicitud de Creación de OC para tramitar la certificación del gasto.
2. **Bandeja de Registro de Itemplan Madre (`/banIMadre`):** Refleja la asignación de la PEP1 y el número de Solicitud OC en el expediente madre.
3. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Muestra el estado presupuestal habilitado para la ejecución de obras hijas.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Exitoso de Solicitudes Presupuestales por Estado (Happy Path)**
  * **Dado que** el Gestor Presupuestal accede con Permiso DB 406 a la bandeja `/banSolHabPre`,
  * **Cuando** selecciona el estado "PENDIENTE" en el filtro `#selectEstado` y pulsa "CONSULTAR",
  * **Entonces** el sistema consulta `solicitud_habilitacion_presupuestal` y renderiza la grilla `#data-table` mostrando las solicitudes pendientes con el icono azul de gestión habilitado.

* **Escenario 2: Registro Exitoso de Sustento de Gestión**
  * **Dado que** el operador visualiza una solicitud en estado `PENDIENTE`,
  * **Cuando** abre el modal `#modalGestion`, ingresa el comentario de sustento técnico y confirma el envío,
  * **Entonces** el sistema actualiza la solicitud a estado `GESTIONADO`, registra la fecha y usuario, emite el mensaje `MSG-FIJ-676` y cambia el icono de acción al check doble verde de liquidación.

* **Escenario 3: Bloqueo de Liquidación por Formato Inválido de PEP1 (Excepción)**
  * **Dado que** el gestor intenta liquidar una solicitud gestionada en `#modalLiquidacion`,
  * **Cuando** ingresa una cadena PEP1 con longitud diferente a 20 caracteres,
  * **Entonces** el sistema interrumpe la operación emitiendo el mensaje `MSG-FIJ-674`: *"El formato de la PEP1 esta errado. Debe contener exactamente 20 caracteres alfanuméricos."* bloqueando el envío a SAP ERP.

---

## 8. Control de Cambios y Versiones
| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica a 8 secciones según SKILL.md: eliminación de secciones de exportación falsas, catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-671` a `676`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-228`, `HU-FIJ-229`, `HU-FIJ-230`). |

