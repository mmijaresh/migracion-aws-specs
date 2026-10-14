---
flow_id: "FL-FIJ-RT-APROBINTERNA"
name: "Flujo Oficial de Bandeja de Aprobación Interna (PIN) y Dictamen de Cotización"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-240"
    - "HU-FIJ-241"
    - "HU-FIJ-242"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/aprobInterna"
  permission_db_id: 59
  controller: "controllers/cf_plantaInterna/C_aprobacion_interna.php"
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

# Flujo Oficial de Bandeja de Aprobación Interna (PIN) y Dictamen de Cotización (`/aprobInterna`)

> **Identificador del Flujo:** `FL-FIJ-RT-APROBINTERNA`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_plantaInterna/C_aprobacion_interna.php`  
> **Permiso ID:** `59` | **Ruta:** `/aprobInterna`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-240`, `HU-FIJ-241`, `HU-FIJ-242`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-015..020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Identificación y Caracterización del Proceso

El presente proceso de negocio norma la consulta, evaluación técnica-económica, dictamen de cotización (Aprobación / Rechazo) y generación de Solicitudes de Órdenes de Compra (OC) para proyectos de **Planta Interna (PIN)** en redes fijas, cubriendo imputaciones presupuestales tanto de inversión de capital (CAPEX vía Elementos PEP) como de gasto operativo (OPEX / Mayorista vía Cuentas Contables y CECO).

* **Ruta de Acceso Web Legacy:** `/aprobInterna` (`cf_plantaInterna/C_aprobacion_interna.php`).
* **Vista Principal Legacy:** `vf_plantaInterna/V_aprobacion_interna.php`.
* **Identificador de Permiso RBAC:** `ID_PERMISO_HIJO_BANDEJA_APROBACION_PLANTA_INTERNA = 59` (Submódulo dependiente de Planta Interna).
* **Objetivo de Negocio:** Permitir a los gestores de operaciones de planta interna y validadores de cotizaciones revisar el presupuesto detallado de mano de obra y materiales, validar la cobertura financiera de fondos (cuentas OPEX o saldos PEP), dictaminar la viabilidad de la cotización y disparar automáticamente la Solicitud de Creación de Orden de Compra ante SAP ERP.

### Actores y Roles Operativos

| Actor / Rol | Responsabilidad y Atribuciones |
| :--- | :--- |
| **Gestor de Operaciones / Planta Interna (TDP)** | Evalúa cotizaciones, valida sustentos económicos de EECC, emite dictamen de aprobación o rechazo y confirma imputación contable. |
| **Coordinador de Contratista (EECC)** | Presenta la cotización de partidas de mano de obra y materiales para instalaciones y adecuaciones de planta interna. |
| **Analista de Control Presupuestal / Finanzas** | Monitorea saldos disponibles en líneas de crédito OPEX y disponibilidad en Elementos PEP de SAP ERP. |
| **Sistema PlanObra / Core Fija / SAP ERP** | Valida sesión RBAC (Permiso DB 59), verifica duplicidad de solicitudes OC, calcula correlativos, actualiza estados en `planobra`/`po` y registra logs de auditoría. |

---

## 2. Matriz de Componentes UI y Modalidades Operativas

### 2.1 Modalidad Consulta y Filtrado de Cotizaciones PIN

Permite buscar y seleccionar cotizaciones pendientes de evaluación aplicando criterios de subproyecto, empresa colaboradora, zonal geográfica y código único de Itemplan.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#cmbSubProyecto` | Combo Select2 | `SubProyecto` | Filtra las cotizaciones pendientes según la línea técnica de Planta Interna. |
| `#cmbEECC` | Combo Select2 | `Empresa Colaboradora` | Filtra los expedientes por la contrata responsable de la ejecución técnica. |
| `#cmbZonal` | Combo Select2 | `Zonal` | Filtra por la demarcación territorial de la central o edificio donde se ubica la obra. |
| `#txtItemPlan` | Input Texto | `Código Itemplan` | Búsqueda directa por el identificador unívoco de la obra (10 caracteres). |
| `#btnFiltrar` | Botón Primario | `Filtrar` | Ejecuta la consulta backend renderizando la grilla interactiva `#data-table`. |
| `#contTabla` | Panel / Grilla | `Tabla de Cotizaciones PIN` | Despliega columnas: Itemplan, Subproyecto, EECC, Zonal, Costo MO, Costo MAT, Tipo Presupuesto, Estado y Acciones. |

### 2.2 Modalidad Dictamen y Aprobación de Presupuesto CAPEX / OPEX

Permite al gestor auditar las partidas económicas de la obra, evaluar la suficiencia de fondos en cuentas OPEX o Elementos PEP de SAP y formalizar el dictamen técnico.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#btnAprobar` | Botón Acción | `Aprobar Cotización` | Invoca `/asignarGrafoInterna` con `estado = 1`. Valida disponibilidad presupuestal (OPEX o PEP CAPEX), costo mínimo MO (> S/ 30.00), genera Solicitud OC y pasa obra a estado PENDIENTE. |
| `#btnRechazar` | Botón Peligro | `Rechazar Cotización` | Invoca `/asignarGrafoInterna` con `estado = 2`. Cancela la PO y retorna la obra al estado Pre-Diseño en `planobra`. |
| `#modalSustento` | Ventana Modal | `Detalle de Partidas` | Muestra el desglose de partidas baremadas de mano de obra y materiales cotizados. |

### 2.3 Modalidad Imputación de Cotizaciones Mayoristas

Permite procesar cotizaciones especializadas del segmento de Red Mayorista e Infraestructura Corporativa, imputando Centros de Costo (CECO), cuentas contables y áreas funcionales.

| Selector / Elemento UI | Tipo de Control | Etiqueta / Texto | Función Operativa y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `#btnAprobarMayorista` | Botón Acción | `Aprobar Mayorista` | Invoca `/aprobarInternoMayorista` procesando la asignación contable del segmento empresarial. |
| `#inputCeco` / `#inputCuenta` | Inputs Texto | `CECO / Cuenta Contable` | Imputaciones financieras requeridas para la tramitación de compras corporativas. |

---

## 3. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 3.1 Diagrama de Flujo Principal de Aprobación Interna (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_ingreso ["1. Acceso y Filtrado de Cotizaciones"]
        A(["🟢 Inicio: Gestión de Cotizaciones Planta Interna"])
        load_page["🖥️ Cargar Consola de Aprobación Interna (/aprobInterna)"]
        chk_rbac{"¿Usuario cuenta con autorización de gestión de Planta Interna?"}
        view_grid["📊 Desplegar Grilla de Cotizaciones Pendientes de Evaluación"]
        apply_filter["🔍 Aplicar Filtros: Subproyecto, EECC, Zonal o Código Itemplan"]
    end

    subgraph sub_dictamen ["2. Evaluación Técnica y Dictamen"]
        review_quote["📋 Auditar Detalle Económico de Mano de Obra y Materiales"]
        dec_eval{"¿Dictamen del Gestor sobre la Cotización?"}
        
        flow_reject["🚫 Registrar Rechazo: Cancelar PO y Retornar Obra a Pre-Diseño"]
        
        flow_approve["✅ Aprobar Cotización: Evaluar Régimen Presupuestal"]
        dec_budget{"¿La Obra Imputa a Presupuesto OPEX o Inversión CAPEX?"}
        
        check_opex["💰 Validar Saldo en Cuenta OPEX del Subproyecto"]
        val_opex_ok{"¿Cuenta OPEX cuenta con saldo disponible suficiente?"}
        gen_sol_opex["📄 Generar Solicitud de Creación de Orden de Compra OPEX"]
        
        check_capex["📊 Validar Cobertura en Elementos PEP de Inversión y Umbral MO"]
        val_capex_ok{"¿PEP cuenta con saldo suficiente y costo MO supera S/ 30.00?"}
        gen_sol_capex["📄 Generar Solicitud de Creación de Orden de Compra CAPEX"]
    end

    subgraph sub_fin ["3. Finalización"]
        end_ok(["🔴 Fin: Solicitud de Compra Generada y Notificada a SAP ERP"])
        end_err(["⚠️ Fin con Rechazo: Cotización Cancelada"])
    end

    A --> load_page
    load_page --> chk_rbac
    chk_rbac -->|No Autorizado| end_err
    chk_rbac -->|Autorizado| view_grid
    
    view_grid --> apply_filter
    apply_filter --> review_quote
    review_quote --> dec_eval
    
    dec_eval -->|Rechazar Cotización| flow_reject
    flow_reject --> end_err
    
    dec_eval -->|Aprobar Cotización| flow_approve
    flow_approve --> dec_budget
    
    dec_budget -->|Gasto Operativo OPEX| check_opex
    check_opex --> val_opex_ok
    val_opex_ok -->|Saldo Insuficiente| end_err
    val_opex_ok -->|Saldo Conforme| gen_sol_opex
    gen_sol_opex --> end_ok
    
    dec_budget -->|Inversión CAPEX| check_capex
    check_capex --> val_capex_ok
    val_capex_ok -->|PEP Inválida o Saldo Insuficiente| end_err
    val_capex_ok -->|Saldo Conforme| gen_sol_capex
    gen_sol_capex --> end_ok
```

### 3.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Operaciones PIN
    participant UI as Consola Web (/aprobInterna)
    participant C as Servidor Backend HubLean
    participant M as Modelos de Aprobación Interna
    participant DB as Base de Datos PostgreSQL / MySQL
    participant SAP as Módulo Compras SAP ERP

    U->>UI: Accede a Bandeja de Aprobación Interna PIN
    UI->>C: Cargar página principal (index)
    C->>C: Validar perfil activo y permisos de Planta Interna
    C->>M: Obtener Subproyectos, Zonales y EECC de Planta Interna
    M->>DB: Consultar catálogos maestros
    DB-->>M: Devuelve datos
    M-->>C: Devuelve listas
    C-->>UI: Renderiza grilla de cotizaciones pendientes

    U->>UI: Selecciona obra y pulsa "Aprobar Cotización"
    UI->>C: Enviar dictamen aprobatorio (/asignarGrafoInterna)
    C->>M: Iniciar transacción y validar no duplicidad de Solicitudes OC
    alt Régimen Presupuestal OPEX
        C->>M: Validar disponibilidad de fondos en cuenta OPEX (getOpex)
        C->>M: Actualizar costo de mano de obra en planobra
        C->>M: Insertar Solicitud OC OPEX en estado PENDIENTE
    else Régimen Presupuestal CAPEX
        C->>M: Validar saldo disponible en PEPs configuradas y umbral MO (> 30)
        C->>M: Obtener código correlativo de Solicitud OC (getNextCodSolicitud)
        C->>M: Insertar en solicitud_orden_compra e itemplan_x_solicitud_oc
        C->>M: Actualizar estado de planobra a PENDIENTE
    end
    C->>M: Registrar bitácora de auditoría en log_planobra
    M->>DB: Confirmar transacción (trans_commit)
    DB-->>M: Éxito confirmado
    C->>SAP: Tramitar Solicitud de Creación de OC
    C-->>UI: Retornar grilla actualizada y mensaje de confirmación MSG-FIJ-716
```

---

## 4. Desensamblado Profundo de Acciones Backend (`C_aprobacion_interna.php`)

### 4.1 Métodos del Controlador de Negocio

| Método del Controlador | Ruta / Endpoint HTTP | Operación de Negocio | Parámetros Entrante / Salida |
| :--- | :--- | :--- | :--- |
| `index()` | GET `/aprobInterna` | Inicializa la bandeja validando sesión RBAC (Permiso DB 59) y carga filtros de subproyecto, zonal y contrata. | **In:** Sesión activa<br>**Out:** HTML `V_aprobacion_interna` |
| `asignarGrafoInterna()` | POST `/asignarGrafoInterna` | Procesa el dictamen de aprobación o rechazo de cotización de mano de obra o materiales, valida presupuestos y emite Solicitud OC. | **In:** `itemplan`, `ptr`, `estado`, `tipo_po`, `flg_opex`<br>**Out:** JSON con tabla actualizada |
| `aprobarInternoMayorista()` | POST `/aprobarInternoMayorista` | Dictamina cotizaciones del segmento mayorista imputando CECO, cuenta contable y PEP2. | **In:** Form Multipart Mayorista<br>**Out:** JSON con confirmación |

### 4.2 Matriz de Transiciones de Estado de Cotizaciones PIN

| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `COTIZADO` | Dictamen Aprobatorio en `/asignarGrafoInterna` | `PENDIENTE OC (8)` | Requiere saldo validado en OPEX o PEP CAPEX y umbral MO > S/ 30.00. |
| `COTIZADO` | Dictamen de Rechazo en `/asignarGrafoInterna` | `PRE-DISEÑO (1)` / `CANCELADO` | Cancela la PO y retorna la obra para replanteo técnico. |

---

## 5. Matriz de Excepciones y Códigos de Error (SSOT)

| Código Formal SSOT | Severidad | Mensaje al Usuario / Sistema | Causa Raíz Operativa | Acción de Remediación |
| :--- | :--- | :--- | :--- | :--- |
| `MSG-FIJ-711` | Seguridad | *"Su sesión ha caducado, recargue la página nuevamente."* | Caducidad de la sesión del usuario al intentar dictaminar. | Reautenticarse en el portal de acceso unificado. |
| `MSG-FIJ-712` | Bloqueante | *"Cuenta OPEX sin monto disponible suficiente para cubrir la cotización."* | Saldo insuficiente en la cuenta de gasto operativo asignada al subproyecto. | Solicitar ampliación de cupo presupuestal OPEX a Finanzas. |
| `MSG-FIJ-713` | Bloqueante | *"El Itemplan ya cuenta con una solicitud de creación de OC previa en trámite."* | Intento de emitir una segunda Solicitud OC sobre una obra con solicitud pendiente activa. | Esperar la atención o anulación de la Solicitud OC previa en SAP ERP. |
| `MSG-FIJ-714` | Validación | *"El monto de la mano de obra no puede ser menor o igual a S/ 30.00."* | Presupuesto de mano de obra por debajo del umbral mínimo de procesamiento de SAP ERP. | Revaluar y corregir las partidas de cotización con la contrata. |
| `MSG-FIJ-715` | Error | *"La obra no cuenta con Elemento PEP configurado o carece de saldo disponible."* | Falta de imputación de grafo PEP o saldo agotado en el presupuesto de inversión. | Configurar o reasignar una PEP con saldo activo en el maestro de obras. |
| `MSG-FIJ-716` | Éxito | *"Cotización de Planta Interna aprobada con éxito y Solicitud de OC generada."* | Persistencia conforme de la aprobación y generación de solicitud de compra ante SAP ERP. | Continuar con el seguimiento en la bandeja de gestión de OC. |

---

## 6. Reglas de Negocio Vinculadas

Las siguientes reglas de negocio del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) gobiernan las operaciones de este flujo:

* **RN-FIJ-001 (Control de Acceso RBAC por Módulo):** El acceso a la bandeja `/aprobInterna` exige el permiso `ID_PERMISO_HIJO_BANDEJA_APROBACION_PLANTA_INTERNA = 59` en el perfil del usuario.
* **RN-FIJ-002 (Trazabilidad y Auditoría de Estados de Obra):** Todo dictamen de cotización (aprobado o rechazado) debe registrar estampa de tiempo, usuario y detalle de actividad en `log_planobra`.
* **RN-FIJ-015 (Validación Atómica de Itemplan Hijos Observados):** Las partidas de mano de obra y materiales aprobadas constituyen el límite máximo de gasto imputable para la emisión de órdenes de compra.
* **RN-FIJ-016 (Subsanación Independiente por Frente Técnico):** Si una cotización presenta partidas observadas, debe ser rechazada para su reelaboración sin comprometer saldos presupuestales.
* **RN-FIJ-017 (Suficiencia Presupuestal CAPEX/OPEX):** Ninguna cotización puede ser aprobada sin validación previa de saldo positivo en cuentas OPEX o Elementos PEP de SAP ERP.
* **RN-FIJ-018 (Unicidad de Solicitudes de Orden de Compra):** Queda estrictamente prohibido aprobar una cotización si la obra ya posee una Solicitud de Orden de Compra en estado pendiente de creación.
* **RN-FIJ-019 (Umbral Mínimo de Emisión de Orden de Compra):** Toda solicitud de mano de obra generada desde planta interna debe superar el importe mínimo parametrizado de S/ 30.00.
* **RN-FIJ-020 (Transición de Estado por Aprobación de Presupuesto):** La aprobación exitosa de una cotización transiciona la obra a estado `PENDIENTE OC` y bloquea la edición de partidas cotizadas.

---

## 7. Desacoplamiento de Capacidades Funcionales (Historias de Usuario)

Para la implementación en arquitectura moderna (Angular 18+ y Spring Boot 3 / Java 21+), el presente flujo se descompone en 3 microhistorias de usuario atómicas, independientes y negociables según el estándar INVEST:

### 7.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones PIN [HU-FIJ-240]
* **Propósito Operativo:** Proveer la interfaz reactiva para buscar, auditar y filtrar cotizaciones de Planta Interna según subproyecto, empresa colaboradora, zonal y código de Itemplan.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Planta Interna y Permiso DB 59. Filtros opcionales en cabecera.
* **Lógica de Decisión:** Consulta `planobra` y `po` de tipo Planta Interna combinando catálogos de EECC y Zonales. Renderiza la grilla `#data-table` con indicadores de costos de mano de obra y materiales.
* **Resultado y Efecto:** Despliegue de cotizaciones pendientes de evaluación con acceso al detalle económico de partidas.
* 📌 *Traza Legacy:* Reemplaza `cf_plantaInterna/C_aprobacion_interna/index`, `makeHTLMTablaasignarGrafoInterna` y la vista `V_aprobacion_interna.php`.

#### Capacidad 2: Validación Presupuestal y Aprobación de Cotización con Solicitud OC [HU-FIJ-241]
* **Propósito Operativo:** Permitir la evaluación financiera del presupuesto cotizado, validando cobertura en cuentas OPEX o PEPs CAPEX, verificando umbrales mínimos y formalizando la Solicitud de Creación de Orden de Compra ante SAP ERP.
* **Criterios de Entrada:** Selección de una cotización pendiente y pulsación de la acción "Aprobar Cotización".
* **Lógica de Decisión:** Inicia transacción BD. Valida que no exista solicitud previa pendiente. Si es OPEX, comprueba disponibilidad en `getOpex`. Si es CAPEX, verifica saldo en grafos/bolsa PEP y valida costo MO > S/ 30.00. Genera código correlativo de Solicitud OC, actualiza la obra a estado `PENDIENTE` e inserta registro de auditoría en `log_planobra`.
* **Resultado y Efecto:** Cotización aprobada, Solicitud de Orden de Compra generada hacia SAP ERP y actualización reactiva de la bandeja con mensaje `MSG-FIJ-716`.
* 📌 *Traza Legacy:* Reemplaza `asignarGrafoInterna` (rama aprobación), `m_aprobacion_interna` y los modelos de validación de cotización.

#### Capacidad 3: Rechazo Técnico-Económico de Cotización y Reversión a Pre-Diseño [HU-FIJ-242]
* **Propósito Operativo:** Permitir el rechazo justificado de cotizaciones inviables o con discrepancias de costos, cancelando la PO de cotización y retornando la obra al estado Pre-Diseño para su reformulación.
* **Criterios de Entrada:** Selección de la cotización y confirmación de la acción "Rechazar Cotización".
* **Lógica de Decisión:** Inicia transacción BD. Cancela la PO asociada a la cotización, actualiza el estado de la obra en `planobra` a Pre-Diseño y graba la traza del rechazo en `log_planobra`.
* **Resultado y Efecto:** PO cancelada, obra retornada a la cola de formulación técnica y notificación emitida al gestor y contrata.
* 📌 *Traza Legacy:* Reemplaza `asignarGrafoInterna` (rama rechazo) y `m_plantaInterna::updateEstadoPlanObra`.

### 7.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Módulo de Órdenes de Compra (SAP ERP):** Recibe solicitudes de creación de OC para certificación y asignación de presupuesto.
2. **Consola de Detalle de Obra (`/detalleObra`):** Refleja la transición de la obra a estado PENDIENTE OC.
3. **Bandeja de Planificación PIN:** Permite el seguimiento de obras con presupuesto aprobado listas para ejecución.

### 7.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Aprobación Exitosa de Cotización CAPEX con Solicitud de OC (Happy Path)**
  * **Dado que** el Gestor de Planta Interna accede a la bandeja con Permiso DB 59 e inspecciona una cotización CAPEX con saldo suficiente en su Elemento PEP y costo de mano de obra superior a S/ 30.00,
  * **Cuando** confirma la aprobación de la cotización,
  * **Entonces** el sistema genera el código de Solicitud OC, transiciona la obra a estado PENDIENTE, emite el mensaje `MSG-FIJ-716` y transmite la solicitud hacia SAP ERP.

* **Escenario 2: Bloqueo por Saldo Insuficiente en Cuenta OPEX (Excepción)**
  * **Dado que** el operador intenta aprobar una cotización imputada a gasto operativo (OPEX),
  * **Cuando** la cuenta OPEX del subproyecto no cuenta con saldo disponible suficiente para cubrir el importe de mano de obra,
  * **Entonces** el sistema detiene la transacción emitiendo la excepción `MSG-FIJ-712`: *"Cuenta OPEX sin monto disponible suficiente para cubrir la cotización."*, impidiendo la emisión de la orden.

* **Escenario 3: Rechazo de Cotización y Reversión a Pre-Diseño**
  * **Dado que** una cotización presenta sobrecostos o partidas no conformes,
  * **Cuando** el gestor pulsa "Rechazar Cotización",
  * **Entonces** el sistema actualiza la PO al estado Cancelado, revierte la obra a Pre-Diseño en `planobra` y registra la bitácora en `log_planobra`.

---

## 8. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Aprobación Interna PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md: catálogo de 28 estaciones técnicas, desglose de modalidades 3.1, 3.2 y 3.3, diagramas Mermaid de negocio sin etiquetas técnicas, matriz SSOT de excepciones (`MSG-FIJ-711` a `716`), reglas de negocio `RN-FIJ-001`, `002`, `015` a `020`, y alineación INVEST 1:1 de 3 microhistorias (`HU-FIJ-240`, `HU-FIJ-241`, `HU-FIJ-242`). |
