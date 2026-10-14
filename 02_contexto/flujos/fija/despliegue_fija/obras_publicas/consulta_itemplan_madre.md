---
flow_id: "FL-FIJ-RT-BANIMADRECON"
name: "Flujo Oficial de Consulta y Trazabilidad de Itemplan Madre (Obras Públicas)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-234"
    - "HU-FIJ-235"
    - "HU-FIJ-236"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/banIMadreCon"
  permission_db_id: 292
  controller: "controllers/cf_itemplan_madre/C_bandeja_consulta.php"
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

# Flujo Oficial de Consulta y Trazabilidad de Itemplan Madre (Obras Públicas) (`/banIMadreCon`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANIMADRECON`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_itemplan_madre/C_bandeja_consulta.php`  
> **Permiso ID:** `292` | **Ruta:** `/banIMadreCon`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-234`, `HU-FIJ-235`, `HU-FIJ-236`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta integral, auditoría histórica 360°, inspección de obras hijas, seguimiento de solicitudes de Orden de Compra (OC), control de quiebres operativos y cancelación controlada para los expedientes macro de Obras Públicas gestionados bajo la jerarquía de **Itemplan Madre** e **Itemplan Hijos**.

* **Ruta de Acceso Web Legacy:** `banIMadreCon` (`cf_itemplan_madre/C_bandeja_consulta.php`).
* **Vista Principal Legacy:** `vf_itemaplan_madre/v_bandeja_consulta.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_CONSULTA_MADRE = 292` (Submódulo dependiente del menú `298 - O. Publicas`).
* **Objetivo de Negocio:** Permitir a los gestores de planta externa, coordinadores de obras públicas y auditores financieros consultar el inventario completo de expedientes de Itemplan Madre, inspeccionar el desglose de costos y estados de las obras hijas asociadas (`planobra`), verificar la bitácora de firmas digitales y solicitudes OC ante SAP ERP, descargar consolidados valorizados por estación, actualizar metadatos de cartas contractuales y ejecutar la cancelación controlada de la obra madre con anulación automática de posiciones OC.

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Obras Públicas / Red Fija (TDP)** | Realiza búsquedas y filtrados de expedientes madre, audita costos consolidados de materiales y mano de obra, gestiona cartas contractuales y solicita la cancelación de expedientes. |
| **Supervisor / Coordinador de Contratista (EECC)** | Consulta la trazabilidad de sus proyectos asignados, audita obras hijas vinculadas y descarga reportes valorizados por estación técnica. |
| **Auditor Financiero / Analista de Control Presupuestal** | Inspecciona el historial de solicitudes OC, verifica órdenes de compra emitidas en SAP ERP, analiza eventos de quiebre y valida estados de convenios y facturación. |
| **Sistema PlanObra / Core Fija / SAP ERP** | Valida sesión RBAC con Permiso DB 292, orquesta la consulta de tablas de expediente, genera reportes consolidados y procesa transacciones de cancelación y solicitud de anulación de OC. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Expedientes Madre en Grilla Principal

Esta modalidad permite consultar el inventario completo de obras madre, aplicar filtros reactivos por código único o lista separada por comas, estado de plan y proyectos, renderizando la grilla interactiva `#data-table`.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#inputItemplanMadre` | Campo de Texto | `ITEMPLAN MADRE` | Captura uno o múltiples códigos de Itemplan Madre (separados por coma) para búsqueda directa. |
| `#estadosplanMadre` | Combo Select2 | `Estados` | Filtra los expedientes madre por su estado de ejecución (`REGISTRADO`, `EN DISEÑO`, `EN OBRA`, `TERMINADO`, `CANCELADO`). |
| `btnConsultar` | Botón Primario | `CONSULTAR` | Dispara la petición POST `/busqItemplaMadreCon` registrando log de tracking de usuario en `m_utils`. |
| `#contTablaItems` / `#data-table` | Grilla DataTable | `TABLA ITEMPLAN MADRE` | Despliega columnas: Acciones, Itemplan Madre, CUI, Cantidad Hijos, Orden Compra, Estado OC, Nombre, PEP1, Proyecto, Subproyecto, Prioridad, Costo Estimado, Solicitud OC, EECC, Cliente, Carta, Fecha Registro y Estado Plan. |
| `.descargarReporte` | Botón Icono | `Descargar Reporte` | Genera y descarga el archivo Excel consolidado de partidas valorizadas por estación (`/getExcelReporteIPM`). |

### 2.2 Modalidad Auditoría Detallada de Obras Hijas y Logs de Trazabilidad

Permite inspeccionar en profundidad la composición técnica y económica de las obras hijas, el historial de cambios de estado, el circuito de firmas digitales y la trazabilidad de solicitudes OC y eventos de quiebre.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#modalItemplanHijos` | Ventana Modal Grilla | `Detalle Itemplan Hijos` | Presenta la tabla `#data-table2` con Itemplan Hijo, Proyecto, Subproyecto, EECC, Estado Plan, Costo Materiales, Costo Mano de Obra y Totales acumulados. Enlace directo a Análisis Económico. |
| `#modalLogOc` | Ventana Modal Grilla | `LOG SOLICITUD OC` | Despliega la tabla `#tbLogOc` con histórico de solicitudes de Creación, Edición, Certificación y Anulación de OC, PEPs imputadas, estados y alertas de quiebre asociadas. |
| `#modalLog` | Ventana Modal Pestañas | `LOG OP / LOG FIRMAS` | Muestra el histórico de cambios de estado de la obra pública (`#tbLog`) y la matriz de firmas digitales autorizadas (`#tbLogFirma`). |
| `#modalLogQuiebres` | Ventana Modal Grilla | `LOG QUIEBRES` | Despliega causales, tiempos de retención y bitácora de quiebres presupuestales y operativos. |
| `#modalCargaReporteIpMadre` | Ventana Modal | `Reporte IP Madre` | Gestiona el repositorio de reportes asociados a la obra madre, permitiendo subida y descarga de archivos. |

### 2.3 Modalidad Gestión de Carta Contractual y Cancelación Controlada de Expediente

Permite a los gestores actualizar la carta contractual sustentatoria en PDF junto con la prioridad presupuestal, o bien tramitar la cancelación del Itemplan Madre liberando y anulando solicitudes OC en SAP ERP.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#modalEditarConPrioridad` | Ventana Modal Formulario | `Editar carta de Itemplan Madre` | Permite actualizar la carta PDF, fecha de recepción, cliente, número de carta, monto estimado y asignación de prioridad PEP. |
| `#modalCancelarIPM` | Ventana Modal Formulario | `Cancelar Itemplan Madre` | Permite seleccionar el motivo de cancelación (`#selectMotivoCance`) e ingresar el comentario de sustento. |
| `#btnCancelarIPM` | Botón Peligro | `Confirmar Cancelación` | Invoca POST `/cancelarIPM`. Valida que no existan solicitudes OC pendientes y que todas las obras hijas estén canceladas. Si tiene OC aprobada, genera automáticamente Solicitud de Anulación Tipo 4. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de Consulta y Gestión (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso a Consola y Búsqueda"]
        A(["🟢 Inicio: Búsqueda y Monitoreo de Itemplan Madre"])
        load_page["🖥️ Cargar Consola de Consulta Itemplan Madre (/banIMadreCon)"]
        chk_rbac{"¿Usuario cuenta con Permiso DB 292?"}
        view_grid["📊 Desplegar Grilla Principal de Itemplans Madre"]
        filter_action["🔍 Ingresar Filtro de Itemplan Madre o Estado de Plan"]
        exec_search["⚡ Ejecutar Petición de Búsqueda de Expedientes"]
    end

    subgraph sub_operaciones ["2. Acciones y Consultas Especializadas"]
        dec_op{"¿Qué acción requiere ejecutar el usuario?"}
        
        op_hijas["📋 Consultar Obras Hijas Vinculadas"]
        show_hijas["📊 Desplegar Modal con Grilla de Obras Hijas y Totales MO/MA"]
        
        op_log_oc["📄 Consultar Historial de Solicitudes OC"]
        show_log_oc["👁️ Desplegar Modal con Trazabilidad de Solicitudes OC"]
        
        op_log_op["📜 Consultar Bitácora Histórica y Firmas Digitales"]
        show_log_op["👁️ Desplegar Modal con Pestañas de Log de Cambios y Firmas"]
        
        op_quiebre["⚠️ Consultar Log de Quiebres y Detenciones"]
        show_quiebre["👁️ Desplegar Modal con Causales y Duración de Quiebres"]
        
        op_reporte_ip["📁 Gestionar Reportes Excel de Itemplan Madre"]
        show_reporte_ip["📥 Desplegar Modal para Descarga o Subida de Reportes Excel"]
        
        op_edit["✏️ Editar Carta Contractual y Prioridad Presupuestal"]
        show_edit["📝 Desplegar Modal de Edición de Carta y Verificación PEP"]
        
        op_cancel["🔴 Solicitar Cancelación de Itemplan Madre"]
        val_cancel{"¿Existen Solicitudes OC Pendientes u Obras Hijas Activas?"}
        exec_cancel["🚫 Registrar Cancelación de Obra Madre y Anulación de OC"]
        
        op_excel["📊 Descargar Consolidado Valorizado de Obra"]
        gen_excel["💾 Exportar Consolidado Valorizado por Estación en Excel"]
    end

    subgraph sub_fin ["3. Finalización"]
        end_ok(["🔴 Fin: Consulta de Itemplan Madre Concluida"])
    end

    A --> load_page
    load_page --> chk_rbac
    chk_rbac -->|No| end_ok
    chk_rbac -->|Sí| view_grid
    
    view_grid --> filter_action
    filter_action --> exec_search
    exec_search --> view_grid
    
    view_grid --> dec_op
    
    dec_op -->|Ver Hijas| op_hijas
    op_hijas --> show_hijas
    show_hijas --> end_ok
    
    dec_op -->|Log OC| op_log_oc
    op_log_oc --> show_log_oc
    show_log_oc --> end_ok
    
    dec_op -->|Bitácora y Firmas| op_log_op
    op_log_op --> show_log_op
    show_log_op --> end_ok
    
    dec_op -->|Log Quiebres| op_quiebre
    op_quiebre --> show_quiebre
    show_quiebre --> end_ok
    
    dec_op -->|Archivos Reporte| op_reporte_ip
    op_reporte_ip --> show_reporte_ip
    show_reporte_ip --> end_ok
    
    dec_op -->|Editar Carta/Prioridad| op_edit
    op_edit --> show_edit
    show_edit --> end_ok
    
    dec_op -->|Cancelar Obra Madre| op_cancel
    op_cancel --> val_cancel
    val_cancel -->|Sí| end_ok
    val_cancel -->|No| exec_cancel
    exec_cancel --> end_ok
    
    dec_op -->|Exportar Excel| op_excel
    op_excel --> gen_excel
    gen_excel --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra Pública
    participant UI as Consola Web (/banIMadreCon)
    participant C as Servidor Backend HubLean
    participant M as Modelos de Consulta y Auditoría
    participant DB as Base de Datos PostgreSQL / MySQL

    U->>UI: Accede a la Consola de Consulta Itemplan Madre
    UI->>C: Cargar página principal (index)
    C->>C: Validar Permiso DB 292 (Obras Públicas | Consulta Itemplan Madre)
    C->>M: Obtener expedientes registrados (getDataTablaItemMadre)
    M->>DB: Consultar catálogo de Itemplans Madre y estados
    DB-->>M: Devuelve registros de obras madre
    M-->>C: Devuelve arreglo de datos
    C-->>UI: Renderiza grilla principal (#data-table)

    alt Búsqueda por Filtro
        U->>UI: Ingresa Itemplan Madre o selecciona Estado de Plan y presiona Consultar
        UI->>C: Solicitar búsqueda (consultaTablaItemplanMadre)
        C->>M: Registrar log de auditoría de consulta (insertarLogTracking)
        C->>M: Filtrar registros de obra madre
        M->>DB: Ejecutar consulta filtrada
        DB-->>M: Devuelve expedientes filtrados
        M-->>C: Devuelve grilla HTML compilada
        C-->>UI: Actualiza contenido de tabla (#contTablaItems)
    else Ver Obras Hijas
        U->>UI: Clic en ícono Ver Itemplan Hijos
        UI->>C: Solicitar detalle de obras hijas (hijosItemMadre)
        C->>M: Consultar obras hijas asociadas y totales MO/MA
        M->>DB: Consultar planobra e itemplan_madre
        DB-->>M: Devuelve listado de obras hijas y costos
        M-->>C: Devuelve grilla HTML compilada
        C-->>UI: Abre modal de detalle (#modalItemplanHijos)
    else Cancelación de Itemplan Madre
        U->>UI: Clic en Cancelar Itemplan Madre, selecciona motivo e ingresa comentario
        UI->>C: Solicitar cancelación de obra madre (cancelarItemPlanMadre)
        C->>M: Validar si existen solicitudes OC pendientes (getCountSolPdtCreaEdi)
        alt Existen solicitudes OC pendientes
            C-->>UI: Rechazar operación con mensaje informativo
        else Sin solicitudes pendientes
            C->>M: Evaluar estado del expediente y verificar anulación de OC
            C->>M: Registrar solicitud de anulación de OC y actualizar estado a CANCELADO (6)
            M->>DB: Ejecutar transacción SQL de actualización
            DB-->>M: Confirmar transacción exitosa
            C-->>UI: Notificar éxito y actualizar grilla principal
        end
    end
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_bandeja_consulta.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/banIMadreCon` | Carga e inicializa la consola de consulta validando permisos y renderizando la grilla inicial. | **In:** Sesión activa<br>**Out:** HTML `v_bandeja_consulta` con combos y grilla principal. |
| `consultaTablaItemplanMadre()` | POST `/busqItemplaMadreCon` | Realiza la búsqueda de expedientes madre por filtros de código o estado. | **In:** `itemplanMadre`, `itemplanMadres`, `estadoplan`<br>**Out:** JSON `{ error, tablaItemMadre }` |
| `hijosItemMadre()` | POST `/lstItemplanHijo` | Obtiene la relación de obras hijas vinculadas a un Itemplan Madre con desglose de costos MO y MAT. | **In:** `itemplanMadre`<br>**Out:** JSON `{ error, tablaItemHijos }` |
| `openModalLogOP()` | POST `/openModalLogOP` | Carga el historial de cambios de estado y las firmas digitales de la obra madre. | **In:** `itemplan_m`<br>**Out:** JSON `{ tbLog, tbLogFirma }` |
| `openModalLogOcObraPub()` | POST `/openModalLogOcObraPub` | Carga el log detallado de solicitudes de Orden de Compra asociadas ante SAP ERP. | **In:** `itemplan_m`<br>**Out:** JSON `{ tbLogOc }` |
| `getLogQuiebreData()` | POST `/quiebre/madre/log` | Carga la bitácora de quiebres y detenciones operativas asociadas a la obra. | **In:** `itemplan`, `oc`<br>**Out:** JSON `{ error, html }` |
| `cancelarItemPlanMadre()` | POST `/cancelarIPM` | Cancela el Itemplan Madre, libera solicitudes OC o crea solicitud de anulación (Tipo 4). | **In:** `itemplanMadre`, `idMotivo`, `comentario`<br>**Out:** JSON `{ error, msj, tablaItemMadre }` |
| `updateConPrioridad()` / `updateSinPrioridad()` | POST `/updateCprio` / `/updateSprio` | Actualiza los datos de carta contractual, expediente, costo estimado y prioridad PEP. | **In:** Form Multipart (PDF, cliente, carta, monto, prioridad)<br>**Out:** JSON `{ error, msj }` |
| `getExcelReporte()` | POST `/getExcelReporteIPM` | Genera y exporta el reporte valorizado de partidas de la obra madre en formato Excel (.xls). | **In:** `itemplan_m`<br>**Out:** JSON `{ error, archivo (base64) }` |

### 4.2 Matriz de Transiciones de Estado del Itemplan Madre

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `REGISTRADO (12)` | Registro inicial de expediente | `EN DISEÑO (2)` | Asignación de diseño de ingeniería. |
| `EN DISEÑO (2)` | Aprobación de diseño y cotización | `EN HABILITACIÓN PRESUPUESTAL (8)` | Creación de Solicitud OC de Inversión. |
| `EN HABILITACIÓN PRESUPUESTAL (8)` | Emisión y aprobación de OC en SAP | `EN OBRA (4)` | Asignación de Orden de Compra válida. |
| `EN OBRA (4)` | Finalización de trabajos de obra pública | `TERMINADO (5)` / `CERTIFICADO` | Liquidación técnica y acta de conformidad. |
| `REGISTRADO (12)` / `EN DISEÑO (2)` / `EN HABILITACIÓN PRESUPUESTAL (8)` | Cancelación por Gestor | `CANCELADO (6)` | Requiere no tener solicitudes OC pendientes y que todas las obras hijas estén canceladas. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-691` | Seguridad | *"Su sesión ha expirado, ingrese nuevamente al sistema."* | Pérdida o caducidad del token de sesión en la llamada a la consola o acciones de consulta. | Reautenticarse en el portal de acceso unificado. |
| `MSG-FIJ-692` | Seguridad | *"Acceso denegado: Se requiere Permiso DB 292 para consultar expedientes madre."* | Intento de acceso sin el permiso RBAC `ID_PERMISO_HIJO_CONSULTA_MADRE = 292`. | Asignar el perfil de Obras Públicas correspondiente. |
| `MSG-FIJ-693` | Bloqueante | *"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."* | Intento de cancelar un expediente madre que tiene solicitudes de Orden de Compra en trámite. | Atender o rechazar previamente la solicitud OC en la bandeja de compras. |
| `MSG-FIJ-694` | Bloqueante | *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"* | Intento de cancelar el Itemplan Madre mientras existan obras hijas en estado diferente a CANCELADO. | Tramitar la cancelación individual de cada una de las obras hijas asociadas. |
| `MSG-FIJ-695` | Error | *"No puede cancelar el itemplan madre porque no tiene un estado adecuado!!"* | Intento de cancelación en estados no permitidos (solo se permite en estados 2, 8 o 12). | Verificar el estado de ciclo de vida del expediente. |
| `MSG-FIJ-696` | Éxito | *"El Itemplan Madre fue cancelado con éxito y se tramitó la anulación de OC."* | Ejecución exitosa de `cancelarItemPlanMadre` con actualización a estado 6 y registro de anulación. | Continuar con la consulta en la bandeja principal. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/banIMadreCon` y a sus operaciones exige que el usuario posea el permiso `ID_PERMISO_HIJO_CONSULTA_MADRE = 292` en su perfil activo.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Toda consulta y acción ejecutada registra log de tracking en `m_utils::insertarLogTracking` y bitácora de cambios de estado en `M_log_itemplan_madre`.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Los costos consolidados mostrados en la grilla y modales integran la sumatoria atómica de mano de obra y materiales de todos los Itemplan Hijos vinculados.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** La consulta de obras hijas permite identificar el estado específico de validación tanto en el frente de Diseño (`estado_di`) como de Operaciones (`estado_ope`).
* **RN-FIJ-017 (Aislamiento de Obras Públicas):** Las obras clasificadas como Obra Pública se gestionan bajo la jerarquía de Itemplan Madre e Itemplan Hijos, aislando su presupuesto y seguimiento.
* **RN-FIJ-018 (Gestión Automática de Solicitud de Anulación OC):** Al cancelar un Itemplan Madre con OC aprobada, el sistema genera automáticamente una Solicitud de Anulación de Posición OC (Tipo 4) ante SAP ERP.
* **RN-FIJ-019 (Verificación Presupuestal PEP):** Para actualizar o marcar prioridad alta en un Itemplan Madre, se valida la existencia de saldo presupuestal en la PEP de SAP correspondiente.
* **RN-FIJ-020 (Bloqueo de Cancelación por Trámite Pendiente):** No se permite cancelar un Itemplan Madre si existe una solicitud de creación o edición de OC en estado pendiente, o si existen obras hijas activas sin cancelar.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Itemplans Madre [HU-FIJ-234]
* **Propósito Operativo:** Proveer una consola centralizada de búsqueda y auditoría reactiva de expedientes de Itemplan Madre de obras públicas con soporte para filtros individuales, listas masivas y estados de plan.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Obra Pública / Auditor y Permiso DB 292. Parámetros opcionales de código madre, múltiples códigos y estado de plan.
* **Lógica de Decisión:** Consulta `itemplan_madre` combinando tablas de `subproyecto`, `empresa_colab`, `proyecto` y `estadoplan`. Registra tracking de consulta en `m_utils` y compila la grilla `#data-table` con indicadores de estado de OC, montos estimados y CUI.
* **Resultado y Efecto:** Despliegue de la grilla de expedientes con paginación en servidor y habilitación de botones de acción según el estado del expediente.
* 📌 *Traza Legacy:* Reemplaza `cf_itemplan_madre/C_bandeja_consulta/index`, `consultaTablaItemplanMadre`, `getTbItemsMadre` y la vista principal `v_bandeja_consulta.php`.

#### Capacidad 2: Auditoría 360° de Obras Hijas, Firmas y Trazabilidad OC [HU-FIJ-235]
* **Propósito Operativo:** Permitir la inspección profunda de obras hijas vinculadas con sus totales de MO/MAT, bitácora histórica de transiciones de estado, trazabilidad de solicitudes OC en SAP ERP y control de quiebres operativos.
* **Criterios de Entrada:** Selección del icono de obras hijas, log OC, log de cambios o bitácora de quiebres en una fila de la grilla principal.
* **Lógica de Decisión:** Recupera las obras hijas asociadas desde `planobra` calculando acumulados de MO y MAT con enlace a Análisis Económico. Consulta `itemplan_madre_solicitud_orden_compra` para trazar solicitudes de creación, edición, certificación y anulación de OC, correlacionando eventos de quiebre.
* **Resultado y Efecto:** Apertura de las ventanas modales `#modalItemplanHijos`, `#modalLogOc`, `#modalLog` y `#modalLogQuiebres` con datos consolidados y auditoría en tiempo real.
* 📌 *Traza Legacy:* Reemplaza `hijosItemMadre`, `openModalLogOP`, `openModalLogOcObraPub`, `getLogQuiebreData` y los componentes modales respectivos.

#### Capacidad 3: Cancelación Controlada de Obra Madre y Gestión de Carta Contractual [HU-FIJ-236]
* **Propósito Operativo:** Proveer la funcionalidad de actualización de cartas contractuales en PDF con asignación de prioridad PEP, así como la cancelación controlada del expediente madre orquestando la anulación automática de Órdenes de Compra ante SAP ERP.
* **Criterios de Entrada:** Formulario de edición de carta o confirmación en modal de cancelación con motivo y comentario justificado.
* **Lógica de Decisión:** Inicia transacción BD. Valida que el estado permita cancelación (2, 8 o 12). Comprueba que no existan solicitudes OC pendientes y que el 100% de obras hijas estén canceladas. Si la obra cuenta con OC, genera Solicitud de Anulación Tipo 4 e inserta en log de quiebres. Actualiza el expediente a estado `CANCELADO (6)`.
* **Resultado y Efecto:** Expediente cancelado, Solicitud de Anulación de OC tramitada ante SAP ERP, actualización de la grilla principal y emisión de mensaje de confirmación `MSG-FIJ-696`.
* 📌 *Traza Legacy:* Reemplaza `cancelarItemPlanMadre`, `updateConPrioridad`, `updateSinPrioridad` y los modales `#modalCancelarIPM` y `#modalEditarConPrioridad`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Órdenes de Compra (SAP ERP):** Recibe solicitudes de anulación de posición de OC originadas por la cancelación de la obra madre.
2. **Consola Unificada de Detalle de Obra (`/detalleObra`):** Refleja la cancelación y el cese de imputación en obras hijas.
3. **Bandeja de Validación de Itemplan Madre (`/banIMadreVali`):** Retira de la cola de evaluación los expedientes madre cancelados.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Búsqueda Exitosa de Expediente Madre por Código (Happy Path)**
  * **Dado que** el Gestor de Obra Pública accede con Permiso DB 292 a la consola `/banIMadreCon`,
  * **Cuando** ingresa un código de Itemplan Madre en `#inputItemplanMadre` y presiona "CONSULTAR",
  * **Entonces** el sistema consulta `itemplan_madre`, registra el tracking de auditoría y renderiza en `#data-table` el expediente correspondiente con sus indicadores de avance y botones de acción habilitados.

* **Escenario 2: Inspección de Detalle de Obras Hijas y Acumulados Económicos**
  * **Dado que** el operador visualiza un expediente madre en la grilla principal,
  * **Cuando** pulsa el icono "VER ITEMPLAN HIJOS",
  * **Entonces** el sistema abre el modal `#modalItemplanHijos` desplegando la grilla `#data-table2` con la lista de obras hijas y el cálculo totalizado de mano de obra y materiales.

* **Escenario 3: Bloqueo de Cancelación por Obras Hijas Activas (Excepción)**
  * **Dado que** el gestor intenta cancelar un Itemplan Madre en `#modalCancelarIPM`,
  * **Cuando** el expediente cuenta con obras hijas vinculadas en estado diferente a CANCELADO,
  * **Entonces** el sistema aborta la transacción emitiendo el mensaje `MSG-FIJ-694`: *"No puede cancelar el itemplan madre porque tiene itemplans hijos sin cancelar!!"*, manteniendo el estado original de la obra.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Consulta de Itemplan Madre. |
| `1.1.0` | 2026-10-05 | Equipo de Arquitectura CoE / IA | Auditoría y reestructuración 1:1 con desensamblado completo de controladores, vistas y scripts JS. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, matriz SSOT de excepciones (`MSG-FIJ-691` a `696`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 capacidades (`HU-FIJ-234`, `HU-FIJ-235`, `HU-FIJ-236`). |
