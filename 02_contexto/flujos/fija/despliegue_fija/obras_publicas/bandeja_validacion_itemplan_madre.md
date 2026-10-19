---
flow_id: "FL-FIJ-RT-BANIMADREVALI"
name: "Flujo de Gestión y Validación de ItemPlan Madre en Obras Públicas"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "2.0.0"
status: "APROBADO"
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
  related_routes:
    - "/banIMadreObs"
    - "/getAnalisisEconomico"
    - "/lstItemplanHijoVali"
    - "/itValidar"
  permission_db_id: 299
  permission_name: "Bandeja Validacion de IP madre"
  controller: "controllers/cf_itemplan_madre/C_bandeja_validacion.php"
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

# Flujo de Gestión y Validación de ItemPlan Madre en Obras Públicas (`/banIMadreVali`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADREVALI`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Legacy:** `controllers/cf_itemplan_madre/C_bandeja_validacion.php`  
> **Permiso ID:** `299` | **Rutas Relacionadas:** `/banIMadreVali`, `/banIMadreObs`, `/getAnalisisEconomico`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-231`, `HU-FIJ-232`, `HU-FIJ-233`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `APROBADO (Homologado con Pruebas Reales y Especificación Funcional v2.0)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la administración, consulta técnica y dictamen evaluativo obligatorio por frentes especializados (**Diseño** y **Operación**) sobre los **ItemPlan Madre** del subproyecto `OBRAS PUBLICAS` y sus correspondientes **ItemPlan Hijos**.

* **Ruta de Acceso Web Principal:** `/banIMadreVali` (`cf_itemplan_madre/C_bandeja_validacion.php`).
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`.
* **Objetivo de Negocio:** Validar técnicamente la fase de diseño de los ItemPlan Madre mediante la inspección exhaustiva de cada uno de sus Itemplan hijos, emitiendo dictámenes independientes de Aprobación o Rechazo en Diseño y Operación, gestionando el circuito de observaciones técnicas y gatillando automáticamente la emisión dual de Solicitudes de Orden de Compra ante SAP ERP cuando se alcanza la conformidad técnica plena.

### 1.1 Actores, Perfiles Técnicos y Permisos RBAC (`SSOT`)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el acceso a la bandeja de validación (`/banIMadreVali`, Permiso DB `299`: *Bandeja Validacion de IP madre*) se reserva estrictamente a los roles evaluadores de Telefónica / Integratel bajo la siguiente matriz:

| Actor Funcional (Swimlane) | Perfil Técnico Oficial | ID Perfil | Scope JWT Requerido | Atribuciones de Evaluación Técnica |
| :--- | :--- | :---: | :---: | :--- |
| **Gestor de Integratel (TDP)** | `TERRITORIO_INGENIERIA_PUBLICAS_GESTOR` | `130` | `fija:op:gestor` | **Validador Titular Exclusivo:** Realiza la evaluación técnica obligatoria (Aprobación / Rechazo) en Diseño y Operación de cada Itemplan hijo, registra observaciones y gatilla el pase a `Validado`. |
| **Gestor de Ingeniería** | `TERRITORIO_INGENIERIA_GESTOR` | `145` | `fija:op:gestor` | **Validador Zonal:** Dictamen técnico en proyectos zonales de red fija e ingeniería pública. |
| **Jefe de Ingeniería TDP** | `TERRITORIO_INGENIERIA_JEFE` | `132` | `fija:jefe:aprobador` | **Supervisión y Dirimencia:** Validación de discrepancias complejas, auditoría de rechazos y aprobación de expedientes de alto impacto. |
| **Operaciones PEX / HFC** | `TERRITORIO_PEX_HFC_OPERACIONES` | `151` | `fija:op:gestor` | **Validador Operativo:** Dictamen especializado en viabilidad técnica del frente de Operación. |
| **Soporte TI / Despliegue** | `TI_SOPORTE` / `DESPLIEGUE_SOPORTE` | `149` / `106` | `fija:admin:soporte` | **Soporte de Validación:** Monitoreo de colas de validación, reactivación de obras trabadas y auditoría de tramas. |
| **Empresa Colaboradora (EECC)** | `TERRITORIO_INGENIERIA_CONTRATAS` | `127` | `fija:eecc:operador` | 🚫 **ACCESO PROHIBIDO (SoD):** La contrata evaluada tiene estrictamente denegado el acceso a `/banIMadreVali`. Su participación ante rechazos se realiza exclusivamente a través de la consulta y subsanación en `banIMadreObs` (`300`). |

> [!NOTE]
> **Trazabilidad de Deprecación:** Los perfiles antiguos `ADMINISTRADOR` (4), `DISENO` (9), `GESTOR VIP` (10), `GESTOR OO.PP` (100) y `GESTOR DE OBRA` (92) se encuentran formalmente en estado `INACTIVO`.

### 1.2 Objetivo del Módulo y Condición de Ingreso

* **Propósito Central:** Evaluar y certificar la calidad técnica de la ingeniería y viabilidad constructiva de los ItemPlan Madre antes de comprometer fondos presupuestales de ejecución.
* **Condición Estricta de Ingreso a la Bandeja:** La bandeja lista automáticamente todos aquellos **ItemPlan Madre** que se encuentran en fase de diseño y cuyos Itemplans hijos asociados se encuentran en estado **Diseño Ejecutado**.

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Bandeja Principal de Registros (`/banIMadreVali`)

La bandeja centraliza la supervisión de las obras macro que requieren dictamen técnico previo a la emisión de compromisos contractuales de obra.

#### A. Cabecera y Filtros de Búsqueda
* **Campo de texto `ITEMPLAN MADRE` (`#txtItemplanMadre`):** Permite ingresar un código específico de ItemPlan Madre (`M-AA-MM-XXX`) para búsqueda focalizada.
* **Botón `CONSULTAR` (`#btnConsultar`):** Dispara la búsqueda aplicando el filtro de texto ingresado.
* **Comportamiento Inicial:** Al cargar la vista, la grilla principal **lista automáticamente todos los ItemPlan Madre pendientes de validación técnica** que cumplen con la condición de ingreso, sin requerir acciones previas del operador.

#### B. Controles de Tabla
* **Buscador rápido en grilla:** Input `Buscar registros...` para filtrado reactivo del lado cliente sobre las filas cargadas.
* **Selector de paginación:** Paginación fija de 15 registros por vista (`15 Filas` por defecto).
* **Botones utilitarios:** Botones para Imprimir reporte, Visualizar en pantalla completa y Descargar datos.

#### C. Columnas de la Grilla Principal (14 Columnas Oficiales)

| N° | Columna | Tipo de Control / Dato | Descripción Operativa y Regla de Negocio |
| :---: | :--- | :--- | :--- |
| **1** | **Columna de Acciones** | Ícono de Organigrama | Ícono interactivo `Ver ItemPlan Hijos`. Al hacer clic, abre el modal especializado `#modalItemplanHijos` cargando el detalle de las obras hijas asociadas. |
| **2** | **`ITEMPLAN MADRE`** | Alfanumérico | Código maestro del ItemPlan Madre bajo nomenclatura canónica `M-AA-MM-XXX`. |
| **3** | **`ITEMPLAN HIJOS`** | Numérico Entero | Cantidad total de Itemplan hijos vinculados al ItemPlan Madre. |
| **4** | **`NOMBRE`** | Texto | Denominación formal descriptiva de la obra pública. |
| **5** | **`PROYECTO`** | Texto | Proyecto corporativo de asignación (`OBRAS PUBLICAS`). |
| **6** | **`SUB PROYECTO`** | Texto | Tipología o subproyecto específico dentro de Obras Públicas. |
| **7** | **`PRIORIDAD`** | Badge (`SI` / `NO`) | Indicador de criticidad o prioridad institucional de la obra pública. |
| **8** | **`MONTO`** | Moneda (S/) | Presupuesto total estimado o asignado a la obra macro. |
| **9** | **`SOLICITUD`** | Alfanumérico | Código de solicitud de habilitación presupuestal vinculado. |
| **10** | **`ORDEN DE COMPRA`** | Alfanumérico | Número formal de la Orden de Compra registrada (si aplica). |
| **11** | **`EECC`** | Texto | Empresa Colaboradora asignada para la ejecución de la obra. |
| **12** | **`ENCARGADO`** | Texto | Supervisor o gestor técnico de TDP asignado a la obra pública. |
| **13** | **`NÚMERO DE CARTA`** | Texto | Número del oficio o documento remitido por la entidad requirente. |
| **14** | **`FECHA DE RECEPCIÓN`** | Fecha (`DD/MM/YYYY`) | Fecha formal en que se recepcionó la solicitud de obra pública. |

---

### 2.2 Modal `ITEMPLAN HIJOS DEL ITEMPLAN MADRE` (`#modalItemplanHijos`)

Se despliega al presionar el ícono de organigrama `Ver ItemPlan Hijos` en la grilla principal, permitiendo la evaluación granular por frentes técnicos de cada hijo vinculado.

#### A. Estructura y Columnas del Modal
* **Invariante de Estado del Hijo:** En esta vista, el estado de los Itemplan hijos es siempre **"Diseño Ejecutado"**.
* **Columnas de la Grilla de Hijos:**
  1. **`DISEÑO`:** Control de dictamen para la ingeniería de detalle. Muestra inicialmente un ícono de lápiz; tras dictaminar, renderiza un check verde (Aprobado) o un aspa roja X (Rechazado).
  2. **`OPERACIÓN`:** Control de dictamen para la viabilidad y factibilidad operativa. Muestra inicialmente un ícono de lápiz; tras dictaminar, renderiza un check verde (Aprobado) o un aspa roja X (Rechazado).
  3. **`$` (Análisis Económico):** Botón de acceso directo a la auditoría económica. Requiere que el usuario cuente con el permiso *"Analisis Economico"*. Al pulsarlo, redirige a `/getAnalisisEconomico?itemplan=[codigo]` para auditar el desglose de partidas MO/MAT y estaciones técnicas.
  4. **`ITEMPLAN`:** Código único del Itemplan hijo.
  5. **`PROYECTO`:** Proyecto al que pertenece el hijo (`OBRAS PUBLICAS`).
  6. **`SUBPROYECTO`:** Subproyecto técnico asociado.
  7. **`EECC`:** Contrata asignada al Itemplan hijo.
  8. **`ESTADO`:** Estado técnico de la obra hija, fijado en **"Diseño Ejecutado"**.
  9. **`COSTO MATERIALES`:** Importe acumulado de materiales (MAT) en soles.
  10. **`COSTO MANO DE OBRA`:** Importe acumulado de mano de obra (MO) en soles.
* **Fila de Totales:** Ubicada al pie de la grilla, totaliza de manera acumulada los montos de `COSTO MATERIALES` y `COSTO MANO DE OBRA` de la totalidad de hijos.

#### B. Controles de Evaluación y Estados Visuales
* **Estado Inicial:** Cada fila de Itemplan hijo presenta un ícono de **lápiz interactivo** en la columna `DISEÑO` y en la columna `OPERACIÓN`.
* **Apertura de Ventanas de Dictamen:**
  * Al presionar el lápiz de `DISEÑO`, se despliega la ventana modal **`VALIDACIÓN DE DISEÑO`**.
  * Al presionar el lápiz de `OPERACIÓN`, se despliega la ventana modal **`VALIDACIÓN DE OPERACIÓN`**.
* **Controles Internos del Modal de Dictamen (`#modalVali`):**
  * **`Acción` (Selector Desplegable):** Obligatorio. Permite seleccionar exclusivamente entre `APROBAR` y `RECHAZAR`.
  * **`Comentario` (Área de Texto):** Campo obligatorio de justificación técnica. Si se intenta guardar sin texto, el sistema bloquea la transacción con la advertencia `MSG-FIJ-682`.
* **Renderizado de Indicadores de Resultado:**
  * **Dictamen `APROBAR`:** El ícono de lápiz es reemplazado por un **check de color verde** en la columna correspondiente.
  * **Dictamen `RECHAZAR`:** El ícono de lápiz es reemplazado por una **marca de aspa roja (X)** en la columna correspondiente.

---

### 2.3 Reglas de Negocio Operativas y Transición de Estados

#### A. Regla ante el Rechazo (Derivación a Observación y Reactivación)
Si el Gestor de Integratel (TDP) dictamina como `RECHAZAR` en `DISEÑO`, en `OPERACIÓN`, o en ambos frentes:
1. **Marca Visual:** El modal de hijos actualiza la columna evaluada mostrando el **aspa roja (X)**.
2. **Permanencia en Bandeja:** El ItemPlan Madre **NO desaparece de `banIMadreVali`**; permanece listado y visible en la grilla principal para su monitoreo continuo.
3. **Derivación a Observaciones:** En paralelo y de forma automática, el ItemPlan Madre es derivado a la **`Bandeja Observacion de IP madre` (`banIMadreObs`)**, donde se consolida el detalle de la no conformidad y el comentario técnico registrado por el Gestor TDP.
4. **Circuito de Subsanación y Reactivación:** La EECC debe ingresar a `banIMadreObs`, revisar las observaciones técnicas y subsanarlas documentalmente. Una vez que la EECC registra la subsanación conforme, en la bandeja de validación (`banIMadreVali`) **se vuelve a habilitar automáticamente el ícono de lápiz** en el frente observado para que el Gestor TDP proceda con una nueva reevaluación técnica (Aprobar / Rechazar).

#### B. Regla de Aprobación Definitiva y Disparo de Solicitudes OC
Únicamente cuando **AMBOS frentes (`DISEÑO` y `OPERACIÓN`) son evaluados como `APROBAR` (ambos con check verde) en el 100% de los Itemplan hijos** vinculados al ItemPlan Madre:
1. **Desaparición de Grilla:** El ItemPlan Madre cumple su ciclo de evaluación y **desaparece automáticamente de `banIMadreVali`**.
2. **Promoción de Estado de Hijos:** El diseño de todos los Itemplan hijos pasa formalmente a estado **`Validado`** en la plataforma Core de PlanObra.
3. **Generación Dual de Solicitudes OC ante SAP ERP:** El sistema orquesta de manera atómica para el ItemPlan Madre la creación de dos solicitudes de Órdenes de Compra vinculadas:
   * **Solicitud de `EDICION OC`** generada en estado **`PENDIENTE`**.
   * **Solicitud de `CERTIFICACION OC`** generada en estado **`EN ESPERA ACTA`**.

---

## 3. Diagrama del Flujo de Proceso (Mermaid Nativo)

```mermaid
flowchart TD
    Start(["🟢 Inicio: Gestor de Integratel accede a /banIMadreVali"]) --> AuthCheck{"¿Usuario posee Permiso DB 299?"}
    
    AuthCheck -- No --> DenyAccess["🔴 Error 403: Acceso Denegado"]
    DenyAccess --> EndDenied(["Fin: Proceso Cancelado"])
    
    AuthCheck -- Sí --> AutoLoad["Cargar Bandeja: Lista automáticamente los ItemPlan Madre pendientes (Hijos en 'Diseño Ejecutado')"]
    AutoLoad --> FilterAction{"¿Desea filtrar por código específico?"}
    
    FilterAction -- Sí --> InputFilter["Ingresar código en 'ITEMPLAN MADRE' y presionar 'CONSULTAR'"]
    InputFilter --> RenderGrid["Renderizar Grilla Principal (14 columnas oficiales)"]
    FilterAction -- No --> RenderGrid
    
    RenderGrid --> ClickAction["Gestor presiona ícono de organigrama 'Ver ItemPlan Hijos'"]
    ClickAction --> OpenModalHijos["Abrir Modal: 'ITEMPLAN HIJOS DEL ITEMPLAN MADRE' (Estado de hijos: 'Diseño Ejecutado')"]
    
    OpenModalHijos --> ModalActionChoice{"¿Qué acción ejecuta el Gestor TDP?"}
    
    ModalActionChoice -- "Auditar Costos ($)" --> CheckEcoPerm{"¿Posee permiso 'Analisis Economico'?"}
    CheckEcoPerm -- Sí --> RedirectEco["Redirigir a /getAnalisisEconomico?itemplan=[codigo]"]
    CheckEcoPerm -- No --> AlertNoPerm["Mostrar advertencia: Permiso requerido"]
    
    ModalActionChoice -- "Evaluar Frente" --> SelectFront{"¿Qué frente evalúa?"}
    SelectFront -- "Diseño" --> OpenValiDis["Clic en lápiz de DISEÑO: Abre 'VALIDACIÓN DE DISEÑO'"]
    SelectFront -- "Operación" --> OpenValiOpe["Clic en lápiz de OPERACIÓN: Abre 'VALIDACIÓN DE OPERACIÓN'"]
    
    OpenValiDis --> FillEvaluation["Ingresar Comentario Obligatorio y seleccionar Acción ('APROBAR' o 'RECHAZAR')"]
    OpenValiOpe --> FillEvaluation
    
    FillEvaluation --> CheckComment{"¿Comentario completado?"}
    CheckComment -- No --> AlertComment["Alerta MSG-FIJ-682: 'Ingrese comentario'"]
    AlertComment --> FillEvaluation
    
    CheckComment -- Sí --> CheckDecision{"¿Cuál fue el dictamen emitido?"}
    
    CheckDecision -- "RECHAZAR" --> ProcessReject["1. Renderizar aspa roja (X) en la columna<br>2. Mantener ItemPlan Madre VISIBLE en banIMadreVali<br>3. Derivar automáticamente a banIMadreObs"]
    ProcessReject --> WaitSubsanation["EECC subsana observación en banIMadreObs"]
    WaitSubsanation --> ReactivatePencil["Reactivar ícono de lápiz en banIMadreVali para reevaluación"]
    ReactivatePencil --> OpenModalHijos
    
    CheckDecision -- "APROBAR" --> ProcessApprove["Renderizar check verde en la columna evaluada"]
    ProcessApprove --> CheckFullApproval{"¿Están el 100% de hijos con check verde en DISEÑO y en OPERACIÓN?"}
    
    CheckFullApproval -- No --> KeepInGrid["Mantener ItemPlan Madre en evaluación en la bandeja"]
    KeepInGrid --> OpenModalHijos
    
    CheckFullApproval -- Sí --> FinalizeMadre["1. ItemPlan Madre desaparece de banIMadreVali<br>2. Diseño de todos los hijos pasa a estado 'Validado'<br>3. Disparar generación dual de Solicitudes OC"]
    
    FinalizeMadre --> GenOCEdi["Generar Solicitud de EDICION OC en estado PENDIENTE"]
    FinalizeMadre --> GenOCCerti["Generar Solicitud de CERTIFICACION OC en estado EN ESPERA ACTA"]
    
    GenOCEdi --> EndFlow(["🟢 Fin: ItemPlan Madre Validado y Solicitudes OC Emitidas"])
    GenOCCerti --> EndFlow
```

---

## 4. Diagrama de Secuencia e Interacción de Componentes

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Navegador Web (banIMadreVali)
    participant ModalHijos as Modal Hijos (#modalItemplanHijos)
    participant ModalVali as Modal Dictamen (#modalVali)
    participant Backend as Core Fija / API HubLean
    participant DB as Base de Datos MySQL
    participant Obs as Bandeja Obs (banIMadreObs)
    participant SAP as SAP ERP (Órdenes de Compra)

    Gestor->>UI: Accede a /banIMadreVali
    UI->>Backend: GET /banIMadreVali (Valida Permiso DB 299)
    Backend->>DB: Consultar ItemPlan Madre en fase de diseño con hijos en "Diseño Ejecutado"
    DB-->>Backend: Registros coincidentes
    Backend-->>UI: Carga inicial automática de grilla (14 columnas oficiales)

    opt Filtrado por Código
        Gestor->>UI: Ingresa código en "ITEMPLAN MADRE" y hace clic en "CONSULTAR"
        UI->>Backend: POST /busqItemplaMadreConVali (itemplanMadre)
        Backend->>DB: Consulta filtrada
        DB-->>Backend: Resultado
        Backend-->>UI: Actualiza filas de la grilla principal
    end

    Gestor->>UI: Clic en ícono de organigrama "Ver ItemPlan Hijos"
    UI->>Backend: POST /lstItemplanHijoVali (itemplanMadre)
    Backend->>DB: Consultar hijos, estados de validación, partidas y costos MO/MAT
    DB-->>Backend: Dataset de hijos en estado "Diseño Ejecutado"
    Backend-->>UI: Despliega #modalItemplanHijos con lápices en DISEÑO y OPERACIÓN

    opt Auditoría Económica
        Gestor->>ModalHijos: Clic en botón "$" (Análisis Económico)
        ModalHijos->>UI: Evalúa permiso "Analisis Economico" y redirige a /getAnalisisEconomico
    end

    Gestor->>ModalHijos: Clic en lápiz de DISEÑO u OPERACIÓN
    ModalHijos->>ModalVali: Abre modal respectivo (#modalVali)
    Gestor->>ModalVali: Ingresa Comentario obligatorio y selecciona Acción (APROBAR / RECHAZAR)
    ModalVali->>Backend: POST /itValidar (itemPlan, frente, accion, comentario)

    alt Caso: Dictamen RECHAZAR
        Backend->>DB: Registrar dictamen de rechazo y comentario técnico
        Backend->>Obs: Derivar ItemPlan Madre a banIMadreObs con detalle de observación
        Backend-->>UI: Retorna estado de rechazo registrado
        UI->>ModalHijos: Renderiza aspa roja (X) en el frente evaluado
        Note over UI,Gestor: El ItemPlan Madre PERMANECE visible en banIMadreVali
        Note over Obs: EECC subsana la observación en banIMadreObs
        Obs-->>Backend: Notifica subsanación conforme
        Backend-->>UI: Reactiva el ícono de lápiz en banIMadreVali para reevaluación
    else Caso: Dictamen APROBAR
        Backend->>DB: Registrar dictamen de aprobación técnica
        Backend-->>UI: Retorna aprobación registrada
        UI->>ModalHijos: Renderiza check verde en el frente evaluado
        Backend->>DB: Validar si el 100% de hijos tienen check verde en DISEÑO y OPERACIÓN
        alt Validación Total Concluida (100% Aprobado)
            Backend->>DB: Actualizar diseño de hijos a estado "Validado"
            Backend->>DB: Generar Solicitud EDICION OC (Estado: PENDIENTE)
            Backend->>DB: Generar Solicitud CERTIFICACION OC (Estado: EN ESPERA ACTA)
            Backend->>SAP: Orquestar colas de emisión de OC
            Backend-->>UI: Notifica éxito total y retira ItemPlan Madre de banIMadreVali
            UI-->>Gestor: Mensaje MSG-FIJ-688 y recarga de grilla
        else Aprobación Parcial
            Backend-->>UI: Mantiene ItemPlan Madre en banIMadreVali a la espera de restantes dictámenes
        end
    end
```

---

## 5. Mensajes de Interfaz y Excepciones de Negocio

La siguiente matriz consolida los códigos oficiales del catálogo SSOT aplicables a la validación de ItemPlan Madre:

| Código Formal SSOT | Tipo Mensaje | Texto del Mensaje en Pantalla | Causa de Negocio / Condición Disparadora | Acción Requerida del Usuario |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-681` | Error | *"Hubo problemas al mostrar datos solicitados"* | Fallo en la comunicación o consulta de obras hijas en `/lstItemplanHijoVali`. | Reintentar la operación o contactar al administrador del sistema. |
| `MSG-FIJ-682` | Advertencia | *"Ingrese comentario"* | Intento de guardar la evaluación en `#modalVali` dejando el campo de comentario en blanco. | Ingresar la justificación técnica obligatoria del dictamen. |
| `MSG-FIJ-683` | Advertencia | *"Selecione accion"* | Intento de enviar el formulario sin seleccionar entre `APROBAR` y `RECHAZAR`. | Seleccionar una opción válida en el desplegable de acción. |
| `MSG-FIJ-684` | Éxito | *"Se valido correctamente"* | Registro exitoso del dictamen técnico para el Itemplan hijo en el frente evaluado. | Continuar con la evaluación de los demás hijos o frentes técnicos. |
| `MSG-FIJ-687` | Información | *"ItemPlan derivado a Bandeja de Observación por rechazo técnico"* | Notificación emitida cuando el Gestor TDP dictamina el rechazo en Diseño u Operación. | Monitorear la subsanación por parte de la EECC en `banIMadreObs`. |
| `MSG-FIJ-688` | Éxito | *"Validación técnica completada. Se generaron las solicitudes de Edición OC (Pendiente) y Certificación OC (En Espera Acta)"* | Conclusión satisfactoria del 100% de hijos aprobados en ambos frentes. | Proceder con el seguimiento de las órdenes de compra en el módulo correspondiente. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/banIMadreVali` y la ejecución de dictámenes evaluativos exige estrictamente que el usuario cuente con el rol de Gestor de Integratel (TDP) y el permiso `ID_PERMISO_HIJO_BANDEJA_VALIDACION_MADRE = 299`. La EECC se encuentra totalmente excluida de esta bandeja.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Todo dictamen emitido (Aprobar o Rechazar) debe registrar de forma inmutable el usuario evaluador, estampa de tiempo, frente evaluado y la justificación técnica ingresada en las bitácoras del sistema.
* **RN-FIJ-015 (Validación Atómica y Bipartita por Frente Técnico):** Todo Itemplan hijo debe ser evaluado y aprobado de forma independiente en dos frentes obligatorios: **Diseño** y **Operación**. Ambos deben lucir el check verde para considerar apto al hijo.
* **RN-FIJ-016 (Persistencia en Bandeja ante Rechazos y Derivación a Observación):** El dictamen de rechazo en Diseño, en Operación o en ambos no retira el ItemPlan Madre de `/banIMadreVali`. Marca el aspa roja (X) en el modal y deriva automáticamente el caso a la `Bandeja Observacion de IP madre` (`banIMadreObs`).
* **RN-FIJ-017 (Reactivación de Lápiz tras Subsanación de la EECC):** Cuando la EECC registra la subsanación de las observaciones en `banIMadreObs`, el sistema rehabilita automáticamente el ícono de lápiz en `/banIMadreVali` para que el Gestor TDP ejecute la reevaluación técnica.
* **RN-FIJ-018 (Condición de Cierre de Validación y Desaparición de Grilla):** El ItemPlan Madre desaparecerá de `/banIMadreVali` únicamente cuando el 100% de sus Itemplan hijos cuenten con dictamen favorable (`APROBAR` con check verde) tanto en Diseño como en Operación. En ese instante, los hijos pasan a estado `Validado`.
* **RN-FIJ-019 (Disparo Automático Dual de Solicitudes OC ante SAP ERP):** Al completarse la validación total del ItemPlan Madre, el sistema genera de forma atómica y obligatoria dos solicitudes de Órdenes de Compra:
  * Solicitud de `EDICION OC` en estado `PENDIENTE`.
  * Solicitud de `CERTIFICACION OC` en estado `EN ESPERA ACTA`.
* **RN-FIJ-020 (Acceso Restringido a la Auditoría Económica):** La funcionalidad del botón `$` en el modal de hijos está condicionada a la posesión del permiso `"Analisis Economico"`, permitiendo auditar partidas MO/MAT por estación en `/getAnalisisEconomico`.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para su desarrollo y despliegue desacoplado en Angular 18+ y Spring Boot 3, el flujo se descompone en tres microhistorias de usuario según el principio INVEST:

### 7.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Carga Automática y Consulta de ItemPlan Madre para Validación [HU-FIJ-231]
* **Propósito Operativo:** Proveer la bandeja principal `/banIMadreVali` que lista automáticamente los ItemPlan Madre en fase de diseño con hijos en "Diseño Ejecutado", con filtro por código maestro, controles de tabla y las 14 columnas oficiales.
* **Criterios de Entrada:** Gestor de Integratel autenticado con Permiso DB 299.
* **Lógica de Decisión:** Consulta reactiva que extrae registros cumpliendo la condición de entrada. Habilita el ícono de organigrama para apertura del detalle.
* **Resultado y Efecto:** Grilla de 14 columnas con visualización inmediata de expedientes listos para evaluación.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_validacion/getTbItemsMadre` y la vista base `v_bandeja_validacion.php`.

#### Capacidad 2: Evaluación Técnica por Frentes y Circuito de Observaciones [HU-FIJ-232]
* **Propósito Operativo:** Permitir la inspección del modal `#modalItemplanHijos` (hijos en "Diseño Ejecutado"), acceso al análisis económico `$`, y evaluación en Diseño y Operación mediante modales con comentario y acción obligatoria, renderizando check verde o aspa roja, derivando a `banIMadreObs` ante rechazos y reactivando el lápiz tras la subsanación.
* **Criterios de Entrada:** Clic en ícono de organigrama `Ver ItemPlan Hijos`, selección de frente (Diseño u Operación), captura obligatoria de comentario y acción (`APROBAR` / `RECHAZAR`).
* **Lógica de Decisión:** Si se aprueba, marca check verde. Si se rechaza, marca aspa roja, mantiene visible el ItemPlan Madre en la bandeja y lo deriva a `banIMadreObs`. Tras la subsanación por la EECC, rehabilita el lápiz para reevaluar.
* **Resultado y Efecto:** Actualización visual reactiva de la matriz de evaluación y sincronización bidireccional con el flujo de observaciones.
* 📌 *Traza Legacy:* Reemplaza `lstItemplanHijoVali`, `modalValiOpe`, `validarItemplan`, `/itValidar` y modales `#modalItemplanHijos` y `#modalVali`.

#### Capacidad 3: Cierre de Validación y Generación Automática Dual de Solicitudes OC [HU-FIJ-233]
* **Propósito Operativo:** Detectar el cumplimiento del 100% de aprobación bipartita (check verde en Diseño y Operación para todos los hijos), retirar el ItemPlan Madre de `/banIMadreVali`, promover los hijos a estado `Validado` y gatillar la generación dual de solicitudes OC ante SAP ERP.
* **Criterios de Entrada:** Registro del último dictamen de aprobación que completa la totalidad de hijos y frentes en estado Aprobado.
* **Lógica de Decisión:** Transacción atómica que valida el 100% de conformidad, transiciona los hijos a `Validado`, retira la obra de la bandeja y crea la Solicitud de `EDICION OC` en `PENDIENTE` y la Solicitud de `CERTIFICACION OC` en `EN ESPERA ACTA`.
* **Resultado y Efecto:** Cierre técnico de validación del ItemPlan Madre y despacho automático de requerimientos contractuales al subsistema de compras.
* 📌 *Traza Legacy:* Reemplaza `generarSolicitudOcCertiEdi` y la lógica de cierre automático en `validarItemplan`.

### 7.2 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Carga Automática y Consulta de Registros (Happy Path - HU-FIJ-231)**
  * **Dado que** el Gestor de Integratel accede con Permiso DB 299 a `/banIMadreVali`,
  * **Cuando** se inicializa la pantalla,
  * **Entonces** el sistema lista automáticamente todos los ItemPlan Madre pendientes de validación con sus 14 columnas oficiales y el ícono de organigrama habilitado.

* **Escenario 2: Rechazo Técnico y Derivación a Observaciones (Flujo de Excepción - HU-FIJ-232)**
  * **Dado que** el Gestor TDP evalúa el frente de Diseño de un Itemplan hijo en `#modalItemplanHijos`,
  * **Cuando** selecciona `RECHAZAR`, ingresa el comentario de sustento técnico y confirma el guardado,
  * **Entonces** el sistema renderiza un aspa roja (X) en la columna de Diseño, mantiene el ItemPlan Madre visible en `/banIMadreVali` y lo deriva automáticamente a `banIMadreObs`. Posteriormente, al subsanar la EECC, el sistema vuelve a mostrar el ícono de lápiz en la fila.

* **Escenario 3: Aprobación Plena y Disparo Dual de Solicitudes OC (Flujo de Cierre - HU-FIJ-233)**
  * **Dado que** todos los hijos de un ItemPlan Madre cuentan con check verde salvo el último frente pendiente,
  * **Cuando** el Gestor TDP emite el dictamen de `APROBAR` con su comentario de sustento,
  * **Entonces** el sistema renderiza el check verde final, retira automáticamente el ItemPlan Madre de `/banIMadreVali`, promueve el diseño de los hijos a estado `Validado`, y genera la Solicitud de `EDICION OC` en estado `PENDIENTE` y la Solicitud de `CERTIFICACION OC` en estado `EN ESPERA ACTA`.

### 7.3 Trazabilidad de Historias de Usuario Derivadas

| Código Historia | Capacidad Operativa | Estado | Archivo Borrador |
| :---: | :--- | :---: | :--- |
| `HU-FIJ-231` | Carga Automática y Consulta de ItemPlan Madre para Validación Técnica | `Draft` | [HU-FIJ-231-input.md](../../../../04_borradores/HU-FIJ-231/HU-FIJ-231-input.md) |
| `HU-FIJ-232` | Evaluación Técnica Bipartita por Frentes y Circuito de Observaciones | `Draft` | [HU-FIJ-232-input.md](../../../../04_borradores/HU-FIJ-232/HU-FIJ-232-input.md) |
| `HU-FIJ-233` | Cierre de Validación Técnica y Generación Automática Dual de Solicitudes OC | `Draft` | [HU-FIJ-233-input.md](../../../../04_borradores/HU-FIJ-233/HU-FIJ-233-input.md) |

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
|---|---|---|---|
| `2.0.0` | 2026-10-16 | Antigravity AI / Validador CoE | Homologación integral con especificación funcional extraída de pruebas reales: asignación del rol exclusivo al Gestor de Integratel (TDP), exclusión de la EECC, grilla principal con 14 columnas oficiales y carga automática inicial, modal de hijos con 10 columnas, fila de totales y estado inmutable "Diseño Ejecutado", controles interactivos de dictamen (lápiz inicial, check verde para APROBAR, aspa roja X para RECHAZAR), botón `$`, regla de permanencia del registro ante rechazos con derivación a `banIMadreObs`, reactivación del lápiz tras subsanación de la EECC, y generación automática dual de solicitudes OC (Edición OC en Pendiente y Certificación OC en En Espera Acta) al completarse el 100% de aprobación. |
| `1.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Versión base inicial estructurada según arquetipo y legado PHP. |
