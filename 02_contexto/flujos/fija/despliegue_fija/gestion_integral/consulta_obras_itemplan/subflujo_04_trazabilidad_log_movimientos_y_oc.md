---
flow_id: "FL-FIJ-RT-PQT-MOSTRAR-LOG-IP-CONSULTA"
name: "Sub-Flujo de Trazabilidad Histórica, Auditoría de Movimientos y Órdenes de Compra"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/pqt_mostrarLogIPConsulta"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  controller: "cf_pqt_plan_obra/C_consulta.php"
  view: "vf_pqt_plan_obra/v_consulta.php"
  model: "mf_pqt_plan_obra/m_pqt_consulta.php"
  rag_collection: "code_docs_fija"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan.md"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-007"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
---

# Sub-Flujo de Trazabilidad de Movimientos de Estado y Log de Orden de Compra SAP (`/pqt_mostrarLogIPConsulta`)

> **Identificador del Flujo:** `FL-FIJ-RT-MOSTRAR-LOG-IP-CONSULTA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo: `2`) | **Rutas:** `/pqt_mostrarLogIPConsulta`, `/openModalLogOc`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-011`, `RN-FIJ-012`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar, auditar y gobernar los mecanismos de trazabilidad integral e inspección histórica del expediente de obra desde la consola de Consulta de Obras (`/pqt_consulta`), cubriendo:
1. **Consola Multi-Pestaña de Auditoría del Ciclo de Vida:** Centraliza el historial inmutable de transiciones de estado, expedientes de partidas adicionales, firmas digitales, paralizaciones, situaciones de obra trunca, interacciones con sistemas externos de despacho (SIROPE) y validaciones de cotización.
2. **Consola de Auditoría de Órdenes de Compra y Quiebres SAP:** Monitorea las solicitudes de emisión, ampliación, certificación y anulación de Órdenes de Compra vinculadas a elementos PEP en SAP, alertando quiebres presupuestales por déficit de saldo o firmas pendientes.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Analista de Operaciones / Auditor | Jefe de Despliegue | Analista Financiero / Liquidador | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Solicitud de Auditoría Histórica Multi-Pestaña** | **R** | A | I | **S** (Recopila bitácoras y estructura catálogo de 7 pestañas) |
| **2. Inspección de Firmas Digitales y Certificaciones** | **R** | A | I | **S** (Muestra cronología inmutable de validaciones) |
| **3. Consulta de Solicitudes de Órdenes de Compra** | **R** | A | **R** | **S** (Recupera transacciones contractuales en SAP) |
| **4. Detección y Gestión de Quiebres Presupuestales** | C | A | **R** | **S** (Identifica eventos de quiebre y destaca fila en alerta roja) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Sesión Válida:** Usuario con sesión institucional activa y Permiso DB `201` (`Gestion de Obra`).
2. **Itemplan Válido:** Expediente de obra registrado en el repositorio maestro de proyectos.
3. **Existencia de Historial Operativo:** Proyectos que cuenten con transiciones registradas, expedientes o transacciones comerciales.

### 2.2 Entidades de Negocio y Repositorios de Información
| Entidad / Repositorio | Ámbito de Dominio | Función Operacional en el Proceso |
|---|---|---|
| `control_estado_itemplan` | Trazabilidad del Ciclo de Vida | Bitácora inmutable de transiciones entre estados operativos, usuarios y justificaciones. |
| `paralizacion` | Gestión de Incidencias y Plazos | Registro de eventos de detención temporal, causales imputables y fechas de reactivación. |
| `pqt_solicitud_aprob_partidas_adicionales` | Control de Alcance Físico | Expedientes de evaluación técnica y aprobaciones jerárquicas de partidas adicionales (N1 y N2). |
| `solicitud_certificacion_obra` | Certificación y Cierre | Registro formal de solicitudes de liquidación con cadena de custodia de firmas digitales. |
| `control_trunco_situacion` | Control de Casos Especiales | Bitácora situacional y cambios de condición para obras en estado trunco. |
| `log_tramas_sirope` | Integración con Planta Externa | Registro de envíos y respuestas transaccionales hacia la plataforma externa SIROPE. |
| `log_valida_coti` | Presupuestos y Cotizaciones | Historial de validaciones robotizadas y cotizaciones técnicas asignadas al proyecto. |
| `solicitud_orden_compra` | Gestión Contractual SAP | Expedientes de solicitud de Órdenes de Compra (Capex y Opex) con elementos PEP asociados. |
| `log_bandeja_quiebre` | Control Financiero y Presupuestal | Bitácora de eventos de quiebre presupuestal por insuficiencia de saldo PEP o firmas en SAP. |

### 2.3 Catálogo Maestro de Estaciones Técnicas
| Código Estación | Nombre Oficial | Tipología de Despliegue | Criterio de Control Operativo |
|---|---|---|---|
| `1` | FO (Fibra Óptica) | Red Externa / Transporte | Tendido troncal, distribución y empalmes |
| `2` | COAXIAL | Red de Distribución HFC | Amplificadores, taps y cableado coaxial |
| `3` | OC (Obras Civiles) | Infraestructura Subterránea/Aérea | Canalizaciones, cámaras, postes y zanjas |
| `4` | UM (Última Milla) | Acceso de Abonado | Acometidas domiciliarias y rosetas ópticas |
| `5` | ENLACE | Core / Transmisión | Conectividad entre nodos y centrales |
| `6` | ALIMENTACION | Infraestructura Eléctrica | Tableros, rectificadores y grupos electrógenos |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Auditoría Multi-Pestaña del Ciclo de Vida de la Obra

#### Paso 1 (Contextualización e Invocación)
El auditor o gestor selecciona el icono de movimientos en la fila correspondiente de la grilla de consulta.

#### Paso 2 (Recopilación y Consolidación de Bitácoras)
El sistema extrae el historial del expediente a través de 7 dimensiones de trazabilidad y estructura la información en una vista consolidada:
- **Pestaña 1 (Estados del Itemplan):** Secuencia histórica de estados alcanzados, fechas de cambio, usuarios responsables y motivos.
- **Pestaña 2 (Expediente de Partidas Adicionales):** Bitácora de solicitudes de partidas adicionales con dictámenes de validación Nivel 1 y Nivel 2.
- **Pestaña 3 (Firmas Digitales):** Cadena de certificación de acta con firma digital por rol y fecha.
- **Pestaña 4 (Paralizaciones):** Historial cronológico de suspensiones de obra y reactivaciones con causales.
- **Pestaña 5 (Situación Trunca):** Evolución situacional y decisiones operativas en proyectos declarados truncos.
- **Pestaña 6 (Órdenes de Trabajo SIROPE):** Historial de intercambio de tramas con la plataforma externa de asignación.
- **Pestaña 7 (Cotizaciones y Presupuesto):** Registro de validaciones técnicas y económicas del robot cotizador.

#### Paso 3 (Visualización e Inspección)
Se presenta la consola modal emergente permitiendo la navegación fluida entre las 7 pestañas sin recargar la página.

### 3.2 Modalidad 2: Monitoreo de Solicitudes de Orden de Compra y Quiebres Presupuestales SAP

#### Paso 1 (Invocación de Bitácora Financiera)
El gestor o liquidador pulsa el icono de auditoría de Orden de Compra en la grilla de consulta.

#### Paso 2 (Evaluación de Compromisos y Quiebres)
El sistema recupera la totalidad de solicitudes de Orden de Compra asociadas al expediente (creación, adendas de incremento, certificación y anulaciones) e inspecciona si existe algún evento de quiebre presupuestal activo:
- Si la solicitud no registra anomalías, se presenta con tipología, número de OC, elemento PEP y estado.
- Si la solicitud sufrió un quiebre por insuficiencia presupuestal o retención de firmas, la fila se resalta visualmente en color rojo y se habilita el acceso a la bitácora de liberaciones en SAP.

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    start_node(["🟢 Inicio: Auditor identifica obra en consola de consulta"]) --> opt_sel{"¿Qué dimensión de auditoría selecciona el usuario?"}
    
    opt_sel -- "Opción Bitácora de Movimientos" --> sub_mov_start(["Solicitar bitácora integral del ciclo de vida"])
    opt_sel -- "Opción Solicitudes de Orden de Compra" --> sub_oc_start(["Solicitar historial de compromisos comerciales"])
    
    subgraph Fase1 ["Fase 1: Auditoría Integral del Ciclo de Vida"]
        sub_mov_start --> get_tabs(["Recopilar bitácoras históricas inmutables del proyecto"])
        get_tabs --> tab1(["Dimensión 1: Historial de transiciones de estados"])
        get_tabs --> tab2(["Dimensión 2: Expediente de partidas adicionales N1/N2"])
        get_tabs --> tab3(["Dimensión 3: Firmas digitales de certificación"])
        get_tabs --> tab4(["Dimensión 4: Eventos de paralización y reactivación"])
        get_tabs --> tab5(["Dimensión 5: Gestión situacional de obras truncas"])
        get_tabs --> tab6(["Dimensión 6: Trazas de despacho técnico en SIROPE"])
        get_tabs --> tab7(["Dimensión 7: Validaciones de alcance y cotización"])
        tab1 & tab2 & tab3 & tab4 & tab5 & tab6 & tab7 --> render_expediente(["Desplegar consola modal con las 7 pestañas organizadas"])
    end
    
    subgraph Fase2 ["Fase 2: Control Contractual y Quiebres SAP"]
        sub_oc_start --> get_oc_list(["Recuperar solicitudes de Orden de Compra registradas"])
        get_oc_list --> check_quiebre{"¿Presenta evento de quiebre presupuestal activo?"}
        check_quiebre -- "Sí (Déficit de saldo PEP o firmas)" --> mark_red(["Resaltar solicitud en alerta roja y habilitar bitácora SAP"])
        check_quiebre -- "No (En trámite o atendida conforme)" --> mark_norm(["Presentar solicitud con número de OC, PEP y estado regular"])
        mark_red & mark_norm --> render_log_oc(["Desplegar consola modal de auditoría de compras"])
    end

    render_expediente --> end_ok(["🟢 Fin: Auditoría histórica consultada"])
    render_log_oc --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Auditor as Auditor / Gestor de Obra [92]
    participant Consola as Consola de Gestión Integral
    participant Orquestador as Orquestador de Procesos de Despliegue
    participant Trazabilidad as Repositorio Maestro de Trazabilidad
    participant Financiero as Repositorio Financiero SAP

    alt Dimensión A: Consulta de Bitácora Multi-Pestaña
        Auditor->>Consola: 1. Selecciona opción Ver Movimientos Históricos
        Consola->>Orquestador: 2. Solicita expediente completo de auditoría
        Orquestador->>Trazabilidad: 3. Consulta historial de estados, expedientes, firmas y paralizaciones
        Trazabilidad-->>Orquestador: 4. Entrega registros inmutables por dimensión
        Orquestador-->>Consola: 5. Estructura y entrega las 7 pestañas informativas
        Consola-->>Auditor: 6. Despliega ventana modal interactiva del expediente
    else Dimensión B: Auditoría de Solicitudes de Orden de Compra y Quiebres
        Auditor->>Consola: 7. Selecciona opción Ver Log de Órdenes de Compra
        Consola->>Orquestador: 8. Solicita relación de solicitudes comerciales
        Orquestador->>Financiero: 9. Consulta estado de solicitudes OC y eventos de quiebre PEP
        Financiero-->>Orquestador: 10. Retorna relación de compromisos y alertas presupuestales
        Orquestador-->>Consola: 11. Entrega grilla formateada con resaltado de quiebres
        Consola-->>Auditor: 12. Despliega ventana con alertas financieras visuales
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `[onclick*="mostrarLog"]` | Botón / Icono de Grilla | Código de Itemplan de la obra consultada | Dispara la apertura de la ventana de movimientos; valida la existencia del identificador del proyecto. |
| `[onclick*="openModalLogOc"]` | Botón / Icono de Grilla | Código de Itemplan de la obra consultada | Dispara la consulta de solicitudes de compras; valida la existencia del identificador del proyecto. |
| `#modalExpediente` | Contenedor Modal | Catálogo de 7 bitácoras históricas | Ventana modal multi-pestaña: Estados, Expediente, Firma, Paralizaciones, Trunco, SIROPE y Cotizaciones. |
| `#modalLogOc` | Contenedor Modal | Relación de solicitudes de compras del proyecto | Grilla de solicitudes con detalle de código, tipo de gestión, número de OC, PEP y estado de atención. |
| `.bg-faded.text-danger` | Estilo Visual de Alerta | Evento de quiebre en `log_bandeja_quiebre` | Aplica fondo destacado y texto en rojo sobre solicitudes con quiebre presupuestal o retención de firmas. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Identificador de obra no provisto** | `MSG-FIJ-004A` | `PARAM_ITEMPLAN_MISSING` | Validación de Parámetros | Interrupción controlada | Error interno, verificar itemplan |
| **Ausencia de movimientos previos** | `MSG-FIJ-004B` | `AUDIT_LOG_EMPTY` | Auditoría de Obras | Notificación informativa | No registra movimientos previos para la obra consultada |
| **Quiebre presupuestal en trámite** | `MSG-FIJ-004C` | `SAP_BUDGET_BREAK_ACTIVE` | Gestión Presupuestal SAP | Alerta visual destacada | Solicitud OC bloqueada por Quiebre Presupuestal (Sin Saldo PEP) |
| **Fallo de comunicación con integrador** | `MSG-FIJ-004D` | `SIROPE_CONN_ERROR` | Integración SIROPE | Notificación de error de enlace | ERROR CONEXIÓN SERVIDOR SIROPE |
| **Sesión inactiva o expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo preventivo | Su sesión ha expirado, ingrese nuevamente!! |
| **Permisos de acceso insuficientes** | `MSG-GLO-001` | `AUTH_PERM_DENIED` | Seguridad / Autorización | Restricción de acceso | Redirige automáticamente a la pantalla de login |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las bitácoras reflejan de manera estricta, cronológica e inmutable la totalidad de transiciones de estado del proyecto.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** La consulta de bitácoras y registros contractuales exige sesión activa y perfil autorizado bajo Permiso DB `201`.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Toda la información de auditoría física y financiera se indexa obligatoriamente bajo el código único e inmutable del Itemplan.
* **`RN-FIJ-011` (Trazabilidad Presupuestal y Control de Quiebres PEP):** Cada solicitud de Orden de Compra debe auditar el estado del elemento PEP en SAP, activando alertas ante bloqueos de saldo.
* **`RN-FIJ-012` (Inmutabilidad de la Bitácora Histórica):** Los registros de auditoría y movimientos son de adición estricta (append-only), quedando terminantemente prohibida su eliminación o alteración retroactiva.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente subflujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría Integral del Ciclo de Vida y Trazabilidad OC [HU-FIJ-022]
* **Propósito Operativo:** Proporcionar al equipo de gestión, contraloría y operaciones una consola unificada para la auditoría inmutable del ciclo de vida de la obra a través de 7 dimensiones de trazabilidad y el monitoreo exhaustivo de solicitudes comerciales SAP con alertas de quiebre presupuestal.
* **Criterios de Entrada:** Usuario autenticado con rol Auditor o Gestor de Obra con Permiso DB `201`. Selección de las opciones de movimientos o de compras en la grilla de consulta.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consolidación Multi-Pestaña:** Reconstruye la historia del proyecto en 7 dimensiones (estados, adicionales, firmas, paralizaciones, condición trunca, órdenes SIROPE y cotización técnica).
  - **Eje 2: Auditoría Financiera y Quiebres:** Identifica solicitudes de Orden de Compra y detecta desfinanciamientos en elementos PEP, aplicando formato de alerta visual en pantalla.
  - **Eje 3: Sanitización y Presentación Inmutable:** Presenta la cronología de eventos con usuarios y fechas garantizando que la bitácora no sea alterable.
* **Resultado y Efecto de Negocio:** Transparencia operacional total, reducción drástica de tiempos de diagnóstico de incidentes, cumplimiento de normas de control interno y prevención de demoras en pagos contractuales.
* 📌 **Traza Legacy de Verificación:** Métodos `mostrarLogItemPlanConsulta()` y `openModalLogOc()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, modelos `models/mf_pqt_plan_obra/m_pqt_consulta.php` y `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Auditoría Interna y Contraloría:** Emisión de reportes de fiscalización y trazabilidad legal de compromisos de obra.
2. **Gestión Financiera de Proveedores:** Resolución oportuna de causales de quiebre en Órdenes de Compra para viabilizar liquidaciones a contratistas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Despliegue Exitoso de Bitácora Multi-Pestaña
* **Dado que** un Auditor con Permiso DB `201` consulta un expediente de obra en la consola,
* **Cuando** pulsa el icono de movimientos históricos,
* **Entonces** el sistema abre la ventana modal presentando las 7 pestañas organizadas cronológicamente con usuarios, fechas y justificaciones.

#### Escenario 2: Identificación Visual de Quiebre Presupuestal en Orden de Compra
* **Dado que** una solicitud de Orden de Compra asociada al proyecto registró una causal de quiebre por falta de saldo PEP,
* **Cuando** el usuario solicita ver la bitácora de compras,
* **Entonces** el sistema resalta la fila en color rojo de alerta y habilita el enlace para inspeccionar la bitácora del quiebre.
