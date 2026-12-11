---
flow_id: "FL-FIJ-RT-BANIMADREOBS"
name: "Flujo de Gestión y Subsanación de Observaciones de ItemPlan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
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
  related_routes:
    - "/banIMadreVali"
    - "/getAnalisisEconomico"
    - "/lstItemplanHijoObs"
    - "/itObs"
  permission_db_id: 300
  permission_name: "Bandeja Observacion de IP madre"
  controller: "controllers/cf_itemplan_madre/C_bandeja_observacion.php"
rbac:
  authorized_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
    - id: 151
      name: "TERRITORIO_PEX_HFC_OPERACIONES"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
    - id: 149
      name: "TI_SOPORTE"
  interactor_profiles:
    - id: 130
      name: "TERRITORIO_INGENIERIA_PUBLICAS_GESTOR"
  deprecated_profiles:
    - "ADMINISTRADOR (4)"
    - "DISENO (9)"
    - "GESTOR VIP (10)"
    - "EECC DISENO (19)"
    - "GESTOR DE OBRA (92)"
    - "SOPORTE (101)"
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

# Flujo de Gestión y Subsanación de Observaciones de ItemPlan Madre en Obras Públicas (`/banIMadreObs`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADREOBS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `controllers/cf_itemplan_madre/C_bandeja_observacion.php`  
> **Permiso ID:** `300` | **Rutas Relacionadas:** `/banIMadreObs`, `/banIMadreVali`, `/getAnalisisEconomico`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-222`, `HU-FIJ-223`, `HU-FIJ-224`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `APROBADO (Homologado con Pruebas Reales y Especificación Funcional v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta técnica, registro detallado de sustentos de no conformidad y gestión de observaciones sobre los **ItemPlan Madre** y sus correspondientes **ItemPlan Hijos** del subproyecto `OBRAS PUBLICAS` que han sido rechazados durante la fase de validación técnica.

* **Ruta de Acceso Web Principal:** `/banIMadreObs` (`cf_itemplan_madre/C_bandeja_observacion.php`).
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`.
* **Objetivo de Negocio:** Centralizar, tramitar y documentar las observaciones técnicas de los ItemPlan Madre cuyos hijos hayan sido evaluados con dictamen de rechazo en Diseño, en Operación o en ambos frentes desde la bandeja de validación (`/banIMadreVali`), formalizando las instrucciones correctivas para la Empresa Colaboradora (EECC) y coordinando la reactivación automática de la obra una vez subsanada.

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el circuito de gestión y subsanación de observaciones (`/banIMadreObs`, Permiso DB `300`: *Bandeja Observacion de IP madre*) se gobierna mediante la siguiente interacción de roles:

| Actor Funcional (Swimlane) | Perfil Técnico Oficial | ID Perfil | Scope JWT Requerido | Rol en el Circuito de Observaciones |
| :--- | :--- | :---: | :---: | :--- |
| **Empresa Colaboradora (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `127` | `fija:eecc:operador` | **Receptor y Subsanador Principal:** Acceso autorizado a `/banIMadreObs` (`300`) para consultar el listado de obras madre observadas donde está adjudicada, revisar el sustento de la no conformidad y preparar el reingreso de los expedientes corregidos. |
| **Gestor de Integratel (TDP)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `130` | `fija:op:gestor` | **Emisor de la Observación:** Dictamina `RECHAZAR` y registra los motivos y sustentos técnicos obligatorios en `banIMadreVali` (`299`). Dicha acción alimenta en tiempo real la bandeja de observaciones (`300`). |
| **Operaciones PEX / HFC** | `TERRITORIO_PEX_HFC_OPERACIONES` | `151` | `fija:op:gestor` | **Auditoría Técnica:** Seguimiento de observaciones en tramos críticos de planta externa y redes coaxiales/ópticas. |
| **Soporte TI / Despliegue** | `TI_SOPORTE` / `DESPLIEGUE_SOPORTE` | `149` / `106` | `fija:admin:soporte` | **Soporte y Trazabilidad:** Asistencia técnica a contratistas y gestores, trazabilidad de logs de rechazo y reencolamiento de expedientes. |

> [!NOTE]
> **Dinámica SoD de Validación vs Observación:**
> - El Gestor TDP opera la compuerta de rechazo desde la **Bandeja de Validación** (`banIMadreVali`, Permiso `299`).
> - La Contrata EECC ingresa a la **Bandeja de Observación** (`banIMadreObs`, Permiso `300`) para visualizar los detalles y subsanar las observaciones documentadas.

### 1.2 Objetivo del Módulo y Condición de Ingreso

* **Propósito Central:** Servir de enlace formal y repositorio de sustentos técnicos entre el dictamen de rechazo emitido en validación y las acciones correctivas requeridas en ingeniería y campo.
* **Condición Estricta de Ingreso a la Bandeja:** Lista exclusivamente aquellos **ItemPlan Madre** que poseen al menos un Itemplan hijo evaluado con dictamen `RECHAZAR` en `DISEÑO`, en `OPERACIÓN` o en ambos frentes desde la `Bandeja de Validación de ItemPlan Madre` (`/banIMadreVali`).

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Bandeja Principal de Observados (`/banIMadreObs`)

La consola principal centraliza el inventario de obras públicas que registran impedimentos técnicos por resolver.

#### A. Cabecera y Filtros de Búsqueda
* **Campo de texto `ITEMPLAN MADRE` (`#txtItemplanMadre`):** Permite ingresar un código de ItemPlan Madre (`M-AA-MM-XXX`) para búsqueda puntual.
* **Botón `CONSULTAR` (`#btnConsultar`):** Ejecuta la consulta filtrada en la base de datos.
* **Comportamiento Inicial:** Al cargar la vista, la grilla lista los registros de ItemPlan Madre observados disponibles en el sistema.

#### B. Controles de Grilla
* **Buscador rápido en grilla:** Input `Buscar registros...` para filtrado reactivo del lado cliente.
* **Selector de visualización:** Paginación fija de 15 registros por vista (`15 Filas` por defecto).
* **Botones utilitarios:** Herramientas para impresión, vista en pantalla completa y descarga de reportes.

#### C. Columnas de la Grilla Principal (14 Columnas Oficiales)

| N° | Columna | Tipo de Control / Dato | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **Columna de Acciones** | Ícono de Flecha Circular | Muestra **EXCLUSIVAMENTE** el ícono de retorno con flecha circular `Ver hijo de Itemplan Madre`. **No muestra ícono de lápiz en la tabla principal**. Al pulsarlo, despliega el modal `#modalItemplanHijos`. |
| **2** | **`ITEMPLAN MADRE`** | Alfanumérico | Código canónico del ItemPlan Madre (`M-AA-MM-XXX`). |
| **3** | **`ITEMPLAN HIJOS`** | Numérico Entero | Cantidad total de Itemplan hijos vinculados a la obra macro. |
| **4** | **`NOMBRE`** | Texto | Denominación descriptiva de la obra pública. |
| **5** | **`PROYECTO`** | Texto | Proyecto institucional (`OBRAS PUBLICAS`). |
| **6** | **`SUB PROYECTO`** | Texto | Subproyecto específico de la obra. |
| **7** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Nivel de prioridad asignado a la obra pública. |
| **8** | **`MONTO`** | Moneda (S/) | Presupuesto total asignado a la obra pública. |
| **9** | **`SOLICITUD`** | Alfanumérico | Código de la solicitud presupuestal asociada. |
| **10** | **`ORDEN DE COMPRA`** | Alfanumérico | Número de la Orden de Compra formal emitida (si aplica). |
| **11** | **`EECC`** | Texto | Empresa Colaboradora responsable de la ejecución. |
| **12** | **`ENCARGADO`** | Texto | Gestor o supervisor técnico de TDP asignado. |
| **13** | **`NÚMERO DE CARTA`** | Texto | Número del oficio o carta remitida por la entidad mandante. |
| **14** | **`FECHA DE RECEPCIÓN`** | Fecha (`DD/MM/YYYY`) | Fecha formal de recepción del requerimiento de obra. |

---

### 2.2 Modal `ITEMPLAN HIJOS DEL ITEMPLAN MADRE` (Gestión de Observaciones)

Se despliega al hacer clic en el ícono de flecha circular `Ver hijo de Itemplan Madre` de la grilla principal, permitiendo la gestión individualizada de las observaciones técnicas.

#### A. Estructura y Columnas del Modal
* **Invariante de Estado del Hijo:** Los Itemplan hijos se listan en estado **"Diseño Ejecutado"**.
* **Columnas de la Grilla de Hijos:**
  1. **`DISEÑO`:** Columna de estado y edición técnica para el frente de diseño.
  2. **`OPERACIÓN`:** Columna de estado y edición técnica para el frente operativo.
  3. **`$` (Análisis Económico):** Botón para auditar costos y partidas. Requiere permiso *"Analisis Economico"* y redirige a `/getAnalisisEconomico?itemplan=[codigo]`.
  4. **`ITEMPLAN`:** Código único del Itemplan hijo.
  5. **`PROYECTO`:** Proyecto asignado (`OBRAS PUBLICAS`).
  6. **`SUBPROYECTO`:** Subproyecto técnico asociado.
  7. **`EECC`:** Contrata asignada al hijo.
  8. **`ESTADO`:** Estado técnico, fijado en **"Diseño Ejecutado"**.
  9. **`COSTO MATERIALES`:** Importe acumulado de materiales (MAT) en soles.
  10. **`COSTO MANO DE OBRA`:** Importe acumulado de mano de obra (MO) en soles.
* **Fila de Totales:** Ubicada al pie del modal, totaliza acumulativamente los importes de materiales y mano de obra de la totalidad de hijos.

#### B. Regla Crítica de Habilitación Condicional del Lápiz de Edición
El ícono de **lápiz interactivo** aparece **ÚNICAMENTE** dentro de este modal y **EXCLUSIVAMENTE** sobre la(s) columna(s) que hayan sido rechazadas previamente en la `Bandeja de Validación de ItemPlan Madre` (`/banIMadreVali`):

* **Caso 1: Rechazo exclusivo en DISEÑO:**
  * La columna `DISEÑO` muestra el ícono de lápiz para editar y detallar la observación.
  * La columna `OPERACIÓN` no muestra lápiz de edición (permanece en modo solo lectura).
* **Caso 2: Rechazo exclusivo en OPERACIÓN:**
  * La columna `OPERACIÓN` muestra el ícono de lápiz para editar y detallar la observación.
  * La columna `DISEÑO` no muestra lápiz de edición (permanece en modo solo lectura).
* **Caso 3: Rechazo en AMBOS frentes (DISEÑO y OPERACIÓN):**
  * Tanto la columna `DISEÑO` como la columna `OPERACIÓN` muestran el ícono de lápiz de manera independiente, permitiendo registrar observaciones diferenciadas por frente técnico.

---

### 2.3 Modales Secundarios de Sustento y Registro de Observaciones

Al hacer clic sobre el ícono de lápiz habilitado en la grilla del modal de hijos, se abre la ventana especializada correspondiente:

* **Frente Diseño:** Abre el modal **`OBSERVACIÓN DE DISEÑO`**.
* **Frente Operación:** Abre el modal **`OBSERVACIÓN DE OPERACIÓN`**.

#### Controles del Formulario de Observación:
* **`Comentario` (Área de Texto Obligatoria):** El Gestor TDP redacta el sustento detallado de la no conformidad técnica, indicando explícitamente los errores en metrados, interferencias, planos o partidas que la Empresa Colaboradora (EECC) debe corregir o rehacer en el diseño ejecutado. Si se intenta guardar sin texto, el sistema emite la advertencia `MSG-FIJ-657`.
* **Botón `Aceptar`:** Guarda la observación en la base de datos e inserta la traza en la bitácora de auditoría.
* **Respuesta del Sistema:** Al confirmar satisfactoriamente, el sistema despliega el mensaje de éxito:  
  **`MSG-FIJ-684`: *"Se validó correctamente"***.

---

### 2.4 Ciclo de Subsanación y Articulación con la Bandeja de Validación

El ciclo operativo entre la observación y la revalidación se gobierna mediante la siguiente secuencia:

1. **Notificación Técnica a la EECC:** Al confirmarse la observación en `banIMadreObs`, la notificación técnica queda formalizada en la plataforma con el comentario registrado por el Gestor TDP.
2. **Subsanación por la Contrata:** La EECC revisa el requerimiento, realiza las correcciones técnicas en planos, partidas o interferencias del diseño ejecutado y carga los nuevos sustentos.
3. **Reactivación Automática sin Doble Ingreso:** El proceso **no exige ningún reingreso manual de pantallas ni confirmaciones adicionales** en `banIMadreObs`.
4. **Habilitación en Validación (`/banIMadreVali`):** Una vez que la EECC registra la subsanación, en la `Bandeja de Validación de ItemPlan Madre` (`banIMadreVali`) **se vuelve a habilitar automáticamente el ícono de lápiz** en el frente observado (Diseño u Operación), permitiendo que el Gestor TDP ejecute una nueva evaluación hasta alcanzar la aprobación definitiva.

---

## 3. Diagrama del Flujo de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /banIMadreObs"]) --> AuthCheck{"¿Usuario posee Permiso DB 300?"}
    
    AuthCheck -- No --> DenyAccess["🔴 Error 403: Acceso Denegado"]
    DenyAccess --> EndDenied(["Fin: Proceso Cancelado"])
    
    AuthCheck -- Sí --> LoadGrid["Cargar Bandeja: Lista los ItemPlan Madre derivados por rechazo en banIMadreVali"]
    LoadGrid --> FilterAction{"¿Desea filtrar por código específico?"}
    
    FilterAction -- Sí --> InputFilter["Ingresar código en 'ITEMPLAN MADRE' y presionar 'CONSULTAR'"]
    InputFilter --> RenderGrid["Renderizar Grilla Principal (14 columnas oficiales)"]
    FilterAction -- No --> RenderGrid
    
    RenderGrid --> CheckAction["Gestor presiona ícono de flecha circular 'Ver hijo de Itemplan Madre'"]
    CheckAction --> OpenModalHijos["Abrir Modal: 'ITEMPLAN HIJOS DEL ITEMPLAN MADRE' (10 columnas + fila de totales)"]
    
    OpenModalHijos --> ModalChoices{"¿Qué acción ejecuta el Gestor TDP?"}
    
    ModalChoices -- "Auditar Costos ($)" --> CheckEcoPerm{"¿Posee permiso 'Analisis Economico'?"}
    CheckEcoPerm -- Sí --> RedirectEco["Redirigir a /getAnalisisEconomico?itemplan=[codigo]"]
    CheckEcoPerm -- No --> AlertNoPerm["Mostrar advertencia: Permiso requerido"]
    
    ModalChoices -- "Gestionar Observación" --> EvaluateRejection{"¿Cuál fue el frente técnico rechazado en Validación?"}
    
    EvaluateRejection -- "Solo Diseño" --> ShowPencilDis["Mostrar lápiz ÚNICAMENTE en columna DISEÑO (Operación bloqueada)"]
    EvaluateRejection -- "Solo Operación" --> ShowPencilOpe["Mostrar lápiz ÚNICAMENTE en columna OPERACIÓN (Diseño bloqueado)"]
    EvaluateRejection -- "Ambos Frentes" --> ShowPencilBoth["Mostrar lápiz en AMBAS columnas de forma independiente"]
    
    ShowPencilDis --> ClickPencil["Clic en lápiz habilitado"]
    ShowPencilOpe --> ClickPencil
    ShowPencilBoth --> ClickPencil
    
    ClickPencil --> OpenObsModal{"¿Frente seleccionado?"}
    OpenObsModal -- "Diseño" --> ModalObsDis["Abrir Modal: 'OBSERVACIÓN DE DISEÑO'"]
    OpenObsModal -- "Operación" --> ModalObsOpe["Abrir Modal: 'OBSERVACIÓN DE OPERACIÓN'"]
    
    ModalObsDis --> FillComment["Ingresar Comentario Técnico Obligatorio detallando correcciones para la EECC"]
    ModalObsOpe --> FillComment
    
    FillComment --> CheckText{"¿Comentario completado?"}
    CheckText -- No --> AlertEmpty["Alerta MSG-FIJ-657: 'Ingrese comentario'"]
    AlertEmpty --> FillComment
    
    CheckText -- Sí --> ClickAccept["Clic en botón 'Aceptar'"]
    ClickAccept --> SaveObs["Persistir observación técnica en BD y registrar bitácora de auditoría"]
    SaveObs --> ShowSuccess["Mensaje MSG-FIJ-684: 'Se validó correctamente'"]
    
    ShowSuccess --> FormalizeNotice["Formalizar notificación técnica para subsanación de la EECC"]
    FormalizeNotice --> EECCSubsana["EECC realiza correcciones en diseño ejecutado y carga subsanación"]
    
    EECCSubsana --> AutoReactivate["Core PlanObra reactiva AUTOMÁTICAMENTE el ícono de lápiz en banIMadreVali"]
    AutoReactivate --> EndFlow(["🟢 Fin: Obra lista para reevaluación en banIMadreVali"])
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Navegador Web (banIMadreObs)
    participant ModalHijos as Modal Hijos (#modalItemplanHijos)
    participant ModalObs as Modal Observación (#modalObs)
    participant Backend as Core Fija / API HubLean
    participant DB as Base de Datos MySQL
    participant EECC as Empresa Colaboradora (EECC)
    participant ValiUI as Bandeja Validación (banIMadreVali)

    Gestor->>UI: Accede a /banIMadreObs
    UI->>Backend: GET /banIMadreObs (Valida Permiso DB 300)
    Backend->>DB: Consultar ItemPlan Madre con rechazos en validación (itemplan_vali_madre)
    DB-->>Backend: Dataset de obras públicas observadas
    Backend-->>UI: Carga grilla con 14 columnas oficiales y flecha circular

    opt Búsqueda por Código
        Gestor->>UI: Ingresa código en "ITEMPLAN MADRE" y hace clic en "CONSULTAR"
        UI->>Backend: POST /busqItemplaMadreConObs (itemplanMadre)
        Backend->>DB: Consulta filtrada
        DB-->>Backend: Registros coincidentes
        Backend-->>UI: Actualiza grilla principal
    end

    Gestor->>UI: Clic en ícono de retorno con flecha circular "Ver hijo de Itemplan Madre"
    UI->>Backend: POST /lstItemplanHijoObs (itemplanMadre)
    Backend->>DB: Consultar hijos, frentes rechazados (estado_di, estado_ope) y costos MO/MAT
    DB-->>Backend: Detalle de hijos y marcas de rechazo
    Backend-->>UI: Renderiza #modalItemplanHijos
    Note over UI,ModalHijos: El lápiz se habilita ÚNICAMENTE sobre columnas rechazadas (Diseño u Operación)

    opt Auditoría Económica
        Gestor->>ModalHijos: Clic en botón "$" (Análisis Económico)
        ModalHijos->>UI: Valida permiso y redirige a /getAnalisisEconomico
    end

    Gestor->>ModalHijos: Clic en ícono de lápiz de la columna rechazada
    ModalHijos->>ModalObs: Abre modal respectivo ("OBSERVACIÓN DE DISEÑO" u "OBSERVACIÓN DE OPERACIÓN")
    Gestor->>ModalObs: Redacta detalle técnico en "Comentario" y pulsa "Aceptar"
    ModalObs->>Backend: POST /itObs (itemplan, frente, comentario)
    Backend->>DB: UPDATE itemplan_vali_madre / INSERT bitácora de observación
    DB-->>Backend: Confirmación de persistencia
    Backend-->>ModalObs: JSON { error: 0, msj: "Se validó correctamente" }
    ModalObs-->>Gestor: Despliega MSG-FIJ-684 ("Se validó correctamente")

    Backend-->>EECC: Formaliza notificación de observaciones pendientes en diseño ejecutado
    Note over EECC: EECC realiza correcciones técnicas y carga levantamiento de observaciones
    EECC->>Backend: POST registrarSubsanacionEECC(itemplan)
    Backend->>DB: Actualizar estado de subsanación técnica
    Backend-->>ValiUI: Reactivación automática del ícono de lápiz en banIMadreVali para reevaluación
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida los códigos oficiales del catálogo SSOT aplicables a la bandeja de observaciones de ItemPlan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-651` | Advertencia | *"Debe ingresar un código de ItemPlan Madre válido para consultar."* | El usuario pulsa 'CONSULTAR' con caracteres inválidos o formato no conforme. | Ingresar la estructura canónica `M-AA-MM-XXX`. |
| `MSG-FIJ-653` | Informativo | *"No se encontraron ItemPlan Madre con observaciones para los criterios seleccionados."* | No existen obras públicas derivadas por rechazo para el filtro aplicado. | Verificar el código ingresado o comprobar el estado en la bandeja de validación. |
| `MSG-FIJ-657` | Advertencia | *"Ingrese comentario"* | Intento de presionar 'Aceptar' en el modal de observación dejando el campo de comentario vacío. | Redactar el sustento técnico obligatorio de la no conformidad. |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Fallo en la comunicación o consulta de obras hijas en `/lstItemplanHijoObs`. | Reintentar la operación o contactar al soporte técnico. |
| `MSG-FIJ-684` | Éxito | *"Se validó correctamente"* | Registro exitoso del sustento y confirmación de la observación técnica en el modal. | Continuar con la revisión de los demás hijos o frentes observados. |
| `MSG-FIJ-689` | Información | *"Observación técnica registrada. Notificación generada para subsanación por parte de la EECC"* | Formalización del requerimiento correctivo tras guardar el dictamen en `banIMadreObs`. | Esperar la carga de correcciones por parte de la EECC para su revalidación. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/banIMadreObs` y al registro de observaciones técnicas exige de forma estricta que el usuario cuente con el rol de Gestor de Integratel (TDP) y el permiso `ID_PERMISO_HIJO_BANDEJA_OBSERVACION_IP_MADRE = 300`. La EECC se encuentra excluida de operar este módulo.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda observación registrada debe almacenar de manera inmutable la estampa de tiempo, el usuario del Gestor TDP firmante, el frente evaluado (Diseño u Operación) y el texto íntegro del comentario técnico de rechazo.
* **RN-FIJ-015 (Condición de Ingreso por Derivación desde Validación):** Un ItemPlan Madre ingresa a `/banIMadreObs` exclusivamente si al menos uno de sus hijos ha sido calificado con dictamen `RECHAZAR` en `DISEÑO`, en `OPERACIÓN` o en ambos desde `/banIMadreVali`.
* **RN-FIJ-016 (Navegación Exclusiva por Flecha Circular en Grilla Principal):** La primera columna de la grilla principal muestra de manera exclusiva el ícono de retorno con flecha circular `Ver hijo de Itemplan Madre`. Queda prohibido renderizar íconos de edición directa en la grilla macro.
* **RN-FIJ-017 (Habilitación Condicional del Lápiz por Frente Rechazado):** Dentro del modal `#modalItemplanHijos`, el ícono de lápiz se muestra única y exclusivamente sobre la columna que registró rechazo en validación:
  * Si solo se rechazó `DISEÑO`: Únicamente `DISEÑO` muestra lápiz.
  * Si solo se rechazó `OPERACIÓN`: Únicamente `OPERACIÓN` muestra lápiz.
  * Si se rechazaron ambos: Ambas columnas muestran lápiz de forma independiente.
* **RN-FIJ-018 (Obligatoriedad del Sustento Técnico):** El registro de la observación exige detallar en el campo `Comentario` las discrepancias técnicas identificadas en planos, metrados, partidas o interferencias que la EECC debe subsanar obligatoriamente.
* **RN-FIJ-019 (Reactivación Automática en Validación tras Subsanación):** Una vez que la EECC realiza y carga las correcciones técnicas en el diseño ejecutado, el sistema no exige reingresos manuales en `banIMadreObs`; automáticamente en `banIMadreVali` se vuelve a habilitar el ícono de lápiz para que el Gestor TDP ejecute la reevaluación.
* **RN-FIJ-020 (Acceso Restringido al Análisis Económico):** El botón `$` en el modal de hijos requiere la posesión del permiso `"Analisis Economico"` para redirigir a `/getAnalisisEconomico?itemplan=[codigo]`.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para su desarrollo y despliegue modular en Angular 18+ y Spring Boot 3, el flujo se descompone en tres microhistorias de usuario según el principio INVEST:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta y Filtrado de ItemPlan Madre Observados [HU-FIJ-222]
* **Propósito Operativo:** Proveer la bandeja principal `/banIMadreObs` con filtro por código de ItemPlan Madre, buscador rápido, paginación de 15 filas, controles de tabla y las 14 columnas oficiales, exponiendo exclusivamente el ícono de flecha circular en la primera columna.
* **Criterios de Entrada:** Gestor de Integratel autenticado con Permiso DB 300.
* **Lógica de Decisión:** Consulta que extrae ItemPlan Madre con hijos que presentan rechazos en `itemplan_vali_madre`. Renderiza la grilla sin exponer botones de edición en la tabla macro.
* **Resultado y Efecto:** Visualización clara de obras observadas y acceso directo al modal de hijos mediante la flecha circular.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_observacion/consultaTablaItemplanMadre` y la vista `v_bandeja_observacion.php`.

#### Capacidad 2: Inspección de Hijos y Habilitación Condicional de Edición [HU-FIJ-223]
* **Propósito Operativo:** Desplegar el modal `#modalItemplanHijos` mostrando el desglose de 10 columnas, fila de totales y estado "Diseño Ejecutado", evaluando la condición de rechazo para mostrar el lápiz de edición exclusivamente sobre las columnas rechazadas (`DISEÑO`, `OPERACIÓN` o ambas) y permitiendo el acceso económico vía botón `$`.
* **Criterios de Entrada:** Clic en ícono de retorno con flecha circular de la grilla principal.
* **Lógica de Decisión:** Evalúa las banderas de rechazo de cada hijo; renderiza el lápiz únicamente en el frente no conforme y bloquea la edición de frentes conformes.
* **Resultado y Efecto:** Interfaz de auditoría precisa que restringe la gestión a los componentes efectivamente observados.
* 📌 *Traza Legacy:* Reemplaza `hijosItemMadre`, `lstItemplanHijoObs` y el modal `#modalItemplanHijos`.

#### Capacidad 3: Registro de Sustento Técnico y Circuito de Notificación para Subsanación [HU-FIJ-224]
* **Propósito Operativo:** Proveer los modales `OBSERVACIÓN DE DISEÑO` y `OBSERVACIÓN DE OPERACIÓN` para capturar el comentario técnico obligatorio del Gestor TDP, guardar la observación con mensaje de éxito `MSG-FIJ-684`, notificar a la EECC y coordinar la reactivación automática del lápiz de validación en `banIMadreVali` al completarse la subsanación.
* **Criterios de Entrada:** Clic en lápiz habilitado de Diseño u Operación, ingreso obligatorio de comentario técnico y confirmación con botón "Aceptar".
* **Lógica de Decisión:** Valida la presencia de texto en el comentario, persiste el registro en bitácora, emite notificación técnica a la EECC y establece el enlace de reactivación automática con `/banIMadreVali`.
* **Resultado y Efecto:** Sustento de no conformidad formalizado, bitácora de auditoría actualizada y flujo preparado para la reevaluación técnica.
* 📌 *Traza Legacy:* Reemplaza `validarItemplan`, endpoint `/itObs` y modal `#modalVali`.

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Navegación Exclusiva por Flecha Circular en Grilla (Happy Path - HU-FIJ-222)**
  * **Dado que** el Gestor de Integratel accede con Permiso DB 300 a `/banIMadreObs`,
  * **Cuando** se visualiza la grilla principal de 14 columnas,
  * **Entonces** la primera columna muestra exclusivamente el ícono de retorno con flecha circular `Ver hijo de Itemplan Madre` sin exponer íconos de lápiz en la tabla macro.

* **Escenario 2: Habilitación Condicional del Lápiz según Frente Rechazado (Regla de Control - HU-FIJ-223)**
  * **Dado que** el Gestor TDP abre el modal de hijos de un ItemPlan Madre que solo fue rechazado en el frente de `DISEÑO`,
  * **Cuando** se renderizan las 10 columnas del modal `#modalItemplanHijos`,
  * **Entonces** el sistema muestra el ícono de lápiz únicamente en la columna `DISEÑO`, mientras que la columna `OPERACIÓN` permanece sin lápiz y en modo lectura.

* **Escenario 3: Registro de Comentario Obligatorio y Confirmación (Flujo Operativo - HU-FIJ-224)**
  * **Dado que** el Gestor TDP hace clic en el lápiz habilitado de un frente observado,
  * **Cuando** redacta la justificación técnica en el campo `Comentario` y presiona el botón "Aceptar",
  * **Entonces** el sistema persiste la observación, muestra el mensaje `MSG-FIJ-684`: *"Se validó correctamente"*, formaliza la notificación a la EECC y, tras la subsanación de la contrata, reactiva automáticamente el lápiz en `banIMadreVali`.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-222` | Consulta y Filtrado de ItemPlan Madre Observados | `Draft` | [HU-FIJ-222-input.md](../../../../04_borradores/HU-FIJ-222/HU-FIJ-222-input.md) |
| `HU-FIJ-223` | Inspección de Hijos y Habilitación Condicional de Edición | `Draft` | [HU-FIJ-223-input.md](../../../../04_borradores/HU-FIJ-223/HU-FIJ-223-input.md) |
| `HU-FIJ-224` | Registro de Sustento Técnico y Circuito de Notificación para Subsanación | `Draft` | [HU-FIJ-224-input.md](../../../../04_borradores/HU-FIJ-224/HU-FIJ-224-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `2.0.0` | 2026-10-16 | Antigravity AI / Validador CoE | Homologación integral con especificación funcional extraída de pruebas reales: asignación del rol exclusivo al Gestor de Integratel (TDP), exclusión de la EECC en la gestión de la bandeja, grilla principal con 14 columnas oficiales y navegación exclusiva por ícono de flecha circular (sin lápiz en tabla principal), modal de hijos con 10 columnas, fila de totales y estado inmutable "Diseño Ejecutado", regla crítica de habilitación condicional del lápiz exclusivamente para columnas rechazadas (Diseño, Operación o ambas), modales de sustento con comentario obligatorio y mensaje de éxito "Se validó correctamente", y circuito de notificación técnica con reactivación automática del lápiz en `banIMadreVali` tras subsanación de la EECC. |
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Versión base inicial estructurada según arquetipo y legado PHP. |
