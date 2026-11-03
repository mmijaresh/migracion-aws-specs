---
flow_id: "FL-FIJ-RT-LIQUIDISE"
name: "Flujo Oficial de Liquidación Administrativa"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PADRE-237"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-035"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "liquidise"
  permission_db_id: 84
  controller: "cf_pre_diseno/C_consulta_diseno"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_liquidise.md"
  rag_collection: "code_docs_fija"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-019"
---

# Flujo Oficial de Liquidación Administrativa (`/liquidise`)

> **Identificador del Flujo:** `FL-FIJ-RT-LIQUIDISE`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PADRE-237`](../../maestro_planobra_fija_despliegue.md)  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_pre_diseno/C_consulta_diseno.php`  
> **Permiso DB:** `Permiso DB 84: "Liquidación Administrativa"` (Módulo: `2 - Red Fija`, Menú Padre: `237 - Gestión Integral`). Perfiles SSOT autorizados: `ADMINISTRADOR (4)`, `CAP (45)`, `DISENO (9)`, `GESTOR VIP (10)`, `GESTOR B2B (83)`, `GESTOR DE OBRA (92)`, `SOPORTE (101)`, `PLANACCESOS_TRANSPORTE_GESTOR (146)`, `TI_SOPORTE (149)`  
> **Ruta Endpoint Principal:** `/liquidise` (Rutas hermanas: `/liquidisefil`, `/updatePlanDi`)  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-035`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Establecer la especificación operacional y técnica oficial para la capacidad de negocio de **Liquidación Administrativa de Diseño** (`/liquidise`), gobernando la consulta y filtrado multicriterio de expedientes de obra en etapa de pre-diseño o diseño, la validación obligatoria de modelo paquetizado, la verificación presupuestal de órdenes de pedido de materiales (`PO MAT2` y `PO MAT1`), la eliminación y saneamiento de la Orden de Trabajo Principal en SIROPE, y la transición transaccional forzada del estado del Plan de Obra hacia **En Aprobación** o **En Obra**, saltando el flujo operativo regular para viabilizar la ejecución y certificación.

### 1.2 Matriz RACI
Define la distribución de responsabilidades en cada hito del proceso (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa / Hito | Diseñador EECC (DISENO) | Gestor de Obra (GESTOR DE OBRA) | Validador PQT / Soporte (SOPORTE) | HubLean (Sistema Orquestador) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Consulta y Filtrado de Obras (`/liquidisefil`)** | **A / R** | C | I | **C** (Renderiza DataGrilla de 12 Columnas) |
| **2. Selección de Obra y Solicitud de Liquidación** | C | **A / R** | I | **A** (Validación de Sesión y Perfiles) |
| **3. Confirmación en Diálogo Modal de Advertencia** | I | **A / R** | I | **A** (Captura de Evento de Confirmación) |
| **4. Validación de Modelo Paquetizado y PO Materiales** | I | C | I | **A** (Verificación Presupuestal Inflexible) |
| **5. Saneamiento y Eliminación de OT Principal SIROPE** | I | C | I | **A** (Desvinculación y Registro de Log) |
| **6. Transición Transaccional de Estado de Obra** | C | **A / R** | C | **A / R** (Actualización en BD y Re-renderizado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 84** (`Liquidación Administrativa`), vinculado al menú padre `237` (`Gestión Integral / Pre-Diseño e Ingeniería`), en el Módulo Paquetizado (`2`). Perfiles SSOT autorizados: `ADMINISTRADOR (4)`, `CAP (45)`, `DISENO (9)`, `GESTOR VIP (10)`, `GESTOR B2B (83)`, `GESTOR DE OBRA (92)`, `SOPORTE (101)`, `PLANACCESOS_TRANSPORTE_GESTOR (146)`, `TI_SOPORTE (149)`.
2. **Obras en Modelo Paquetizado:** El expediente de obra (`planobra.itemplan`) debe encontrarse marcado bajo esquema paquetizado (`paquetizado_fg IN (1, 2)`). Los proyectos pertenecientes al esquema legacy no paquetizado son rechazados por regla operativa.
3. **Estados de Obra Aptos para Liquidación Administrativa:**
   - **Diseño (Estado ID: 2):** Requiere obligatoriamente contar con Orden de Pedido de Materiales de tipo MAT2 (`PO MAT2`) registrada y aprobada (salvo obras de proyecto Obra Civil con verificación activa). Su destino operativo es **En Aprobación (Estado ID: 20)**.
   - **En Licencia (Estado ID: 19):** Requiere obligatoriamente contar con `PO MAT2`. Su destino operativo es **En Aprobación (Estado ID: 20)**.
   - **En Aprobación (Estado ID: 20):** Requiere obligatoriamente contar con Orden de Pedido de Materiales de tipo MAT1 (`PO MAT1`) sin anclas registrada y aprobada (salvo excepciones de Obra Civil). Su destino operativo es **En Obra (Estado ID: 3)**.
4. **Catálogo Maestro de 28 Estaciones Técnicas:** La parametrización y validación de órdenes de compra y áreas técnicas se homologa estrictamente contra el catálogo corporativo cerrado de estaciones:

| ID Estación | Descripción de Estación | Indicador Principal | Agrupador Padre | Tipo Estación | Indicador Ruta |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `1` | DISEÑO | No | - | - | No |
| `2` | COAXIAL | Sí | `0` | - | No |
| `3` | OC COAXIAL | Sí | `0` | - | No |
| `4` | FUENTE | No | - | - | No |
| `5` | FO | Sí | `0` | - | No |
| `6` | OC FO | Sí | `0` | - | No |
| `7` | ENERGIA | No | - | - | No |
| `8` | MULTIPAR | No | - | - | No |
| `9` | INST. TROBA | No | - | - | No |
| `10` | INTEGRACION TROBA | No | - | - | No |
| `11` | PIN | No | - | - | No |
| `12` | PART. OPTICA | No | - | - | No |
| `13` | UM | No | - | - | No |
| `14` | AT. CLIENTE | No | - | - | No |
| `15` | FO_ALIM | Sí | `5` | FO | No |
| `16` | FO_DIST | Sí | `5` | FO | No |
| `17` | ODF | No | - | - | No |
| `18` | RETIRO_CABLE | No | - | - | No |
| `19` | RUTA FO | No | - | - | Sí |
| `20` | LICENCIA | No | - | - | No |
| `21` | ADICIONALES_EXTRA | No | - | - | No |
| `22` | MANTENIMIENTO | No | - | - | No |
| `23` | RUTA COAX | No | - | - | Sí |
| `24` | TRANSPORTE | No | - | - | No |
| `25` | POSTE | No | - | - | No |
| `26` | INFRAESTRUCTURA | No | - | - | No |
| `27` | SIN TAPA | No | - | - | No |
| `28` | TAPA DAÑADA | No | - | - | No |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Consola de Búsqueda y Liquidación Administrativa
1. **Paso 1 (Acceso y Carga de Catálogos):** El usuario autorizado ingresa a la ruta `/liquidise`. La consola inicializa los selectores desplegables: Tipo de Planta (`#selectTipoPlanta`), Proyectos (`#selectProy`), Subproyectos (`#selectSubProy`), Nodos/Centrales (`#nodo`), Zonales autorizadas según sesión (`#selectZonal`) y Estados de Plan permitidos (`#estado`).
2. **Paso 2 (Filtrado de Obras):** El operador introduce uno o más filtros multicriterio (Código de Itemplan en `#txtItemPlan`, Nombre de Proyecto en `#nombreproyecto`, Rango de Fechas Previstas en `#fechaInicio` y `#fechaFin`, Zonal, Subproyecto o Estado) y acciona el botón de búsqueda. La petición viaja al endpoint `/liquidisefil`.
3. **Paso 3 (Despliegue y Exploración de Resultados):** El sistema renderiza la grilla `#data-table` dentro de `#contTabla` con 12 columnas estructuradas:
   - **Columna 1 (ITEMPLAN):** Código unívoco del expediente desplegado como enlace interactivo azul.
   - **Columnas 2 a 6:** Subproyecto, Nombre de Proyecto, Central/Nodo, Zonal asignada y Contrata EECC adjudicada.
   - **Columnas 7 a 9:** Fechas de Inicio, Prevista de Ejecución y Real de Ejecución.
   - **Columna 10 (ESTADO):** Descripción del estado operacional actual del plan de obra.
   - **Columna 11 (PAQUETIZADO):** Indicador descriptivo de pertenencia a modelo paquetizado (`SI` / `NO`).
   - **Columna 12 (ADELANTO FEC):** Distintivo visual en color verde que indica si la obra presenta adelanto de fecha (`SI` / `NO`).
4. **Paso 4 (Disparo de Confirmación Modal SweetAlert):** Al hacer clic sobre el enlace azul del Itemplan, la interfaz captura el identificador, el estado actual y el flag paquetizado, abriendo un cuadro de diálogo modal emergente de confirmación: *"¿Desea liquidar administrativamente el Itemplan? Esta acción salta el flujo normal de ejecución."*
5. **Paso 5 (Ejecución Transaccional de Salto de Estado):**
   - Si el operador cancela la acción, la ventana modal se cierra sin realizar modificaciones.
   - Si el operador pulsa *"Sí, confirmar!"*, la consola remite la solicitud transaccional al endpoint `/updatePlanDi`.
6. **Paso 6 (Validación Presupuestal y Pase de Estado):**
   - El sistema comprueba que el Itemplan corresponda al modelo paquetizado. Si es legacy, bloquea la acción.
   - Si el estado de origen es **Diseño (2)** o **En Licencia (19)**: verifica existencia de `PO MAT2`. De existir, elimina la OT Principal en SIROPE, registra la auditoría y promueve el expediente al estado **En Aprobación (20)**.
   - Si el estado de origen es **En Aprobación (20)**: verifica existencia de `PO MAT1`. De existir, promueve el expediente directamente al estado **En Obra (3)** y ejecuta la evaluación automática de pases de obra.
7. **Paso 7 (Notificación y Actualización Dinámica):** El sistema despliega una notificación flotante de confirmación exitosa, re-consulta los registros coincidentes con los filtros activos y re-renderiza la grilla en pantalla con los nuevos estados consolidados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor Integratel / Diseñador EECC"]
        node_start["🟢 Inicio: Ingreso a Consola Liquidación Administrativa (/liquidise)"] --> node_filter["Ingresar Filtros: Tipo Planta, Proyecto, Subproyecto, Itemplan, Nombre, Nodo, Zonal, Estado, Rango Fechas"]
        node_filter --> node_fetch["Ejecutar Búsqueda de Obras (/liquidisefil)"]
        node_fetch --> node_grid["Visualizar Tabla de Consulta (12 Columnas)"]
        node_grid --> node_click["Accionar Enlace de Itemplan (Texto Azul)"]
    end

    subgraph sub_gestor ["2. Confirmación Modal Operativa"]
        node_click --> node_modal["Desplegar Alerta Modal SweetAlert: Desea Liquidar Administrativamente el Itemplan?"]
        node_modal --> node_modal_decision{"¿Confirmar Salto de Flujo Normal?"}
        node_modal_decision -- "Cancelar" --> node_grid
        node_modal_decision -- "Si, confirmar!" --> node_submit["Enviar Solicitud de Liquidación (/updatePlanDi)"]
    end

    subgraph sub_orquestador ["3. HubLean Orquestador y Validaciones Presupuestales"]
        node_submit --> node_val_pqt{"¿Obra Pertenece al Modelo Paquetizado?"}
        node_val_pqt -- "No (Antiguo Modelo)" --> node_err_pqt["Desplegar Alerta: No permite liquidar administrativamente, ya que es del antiguo modelo."]
        node_val_pqt -- "Sí (Paquetizado)" --> node_eval_state{"¿Estado Origen de Itemplan?"}
        
        node_eval_state -- "Diseño (2) / Licencia (19)" --> node_val_po2{"¿Cuenta con PO MAT2 Registrada?"}
        node_val_po2 -- "No (PO MAT2 = 0)" --> node_err_po2["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT2"]
        node_val_po2 -- "Sí (PO MAT2 > 0)" --> node_del_ot["Eliminar OT Principal SIROPE y Fijar Estado Destino EN APROBACIÓN"]

        node_eval_state -- "En Aprobación (3)" --> node_val_po1{"¿Cuenta con PO MAT1 Registrada?"}
        node_val_po1 -- "No (PO MAT1 = 0)" --> node_err_po1["Desplegar Alerta Notificación: Hizo algo indebido! No tiene PO MAT1"]
        node_val_po1 -- "Sí (PO MAT1 > 0)" --> node_set_obra["Fijar Estado Destino EN OBRA"]

        node_del_ot --> node_update_db["Actualizar Estado de Plan de Obra en Base de Datos"]
        node_set_obra --> node_update_db
        node_update_db --> node_render["Re-renderizar Tabla HTML y Notificar Éxito Operativo"]
        node_render --> node_end["🔴 Fin: Liquidación Administrativa Procesada Exitosamente"]
        node_err_pqt --> node_end
        node_err_po2 --> node_end
        node_err_po1 --> node_end
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel / Diseñador EECC
    participant UI as Consola Web (LIQUIDACIÓN ADMINISTRATIVA)
    participant MODAL as Alerta Modal SweetAlert
    participant CORE as Sistema Orquestador HubLean Presupuestal
    participant SIROPE as Sistema SIROPE (OT Principal)

    U->>UI: 1. Accede a la pantalla /liquidise
    UI->>CORE: 2. Carga inicial de catálogos (Proyectos, Nodos, Zonales, Estados)
    CORE-->>UI: 3. Retorna interfaz vacía / inicial
    U->>UI: 4. Ingresa criterios de búsqueda y acciona "Buscar" (/liquidisefil)
    UI->>CORE: 5. Envía parámetros de filtrado (Itemplan, Nombre, Nodo, Zonal, Rango Fechas)
    CORE-->>UI: 6. Renderiza contenedor HTML de la DataGrilla (12 columnas)
    U->>UI: 7. Selecciona enlace azul de Itemplan (changeEstadoPlan)
    UI->>MODAL: 8. Muestra modal: Desea Liquidar Administrativamente el Itemplan?
    U->>MODAL: 9. Pulsa "Si, confirmar!"
    MODAL->>CORE: 10. Envía solicitud de actualización (/updatePlanDi)
    CORE->>CORE: 11. Valida flag paquetizado y verifica existencia de PO MAT2 / PO MAT1
    ALT Falta PO Materiales
        CORE-->>UI: 12a. Retorna error: Hizo algo indebido! No tiene PO MAT2 / MAT1
        UI-->>U: 13a. Despliega alerta flotante emergente de error
    ELSE PO Materiales Validada
        OPT Estado Inicial es Diseño (2)
            CORE->>SIROPE: 12b. Cancela/Elimina OT Principal en SIROPE (delOtPrincipal)
            SIROPE-->>CORE: 13b. Confirma eliminación de trama OT
        END
        CORE->>CORE: 14. Actualiza estado de plan en BD a EN APROBACIÓN o EN OBRA
        CORE-->>UI: 15. Retorna respuesta exitosa y estructura de tabla re-renderizada
        UI-->>U: 16. Muestra notificación Toast de éxito y actualiza la grilla
    END
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#selectTipoPlanta` | Selector Dropdown Select2 | Catálogo `tipoplanta` | Filtra subproyectos por planta interna o externa. |
| `#selectProy` | Selector Dropdown Select2 | Catálogo `proyecto` | Permite seleccionar el proyecto corporativo asignado. |
| `#selectSubProy` | Selector Dropdown Select2 | Catálogo `subproyecto` | Acota la consulta al subproyecto específico de red. |
| `#txtItemPlan` | Campo de Texto con Validación | Código alfanumérico (13 chars) | Búsqueda por identificador unívoco de obra. |
| `#nombreproyecto` | Campo de Texto Libre | Descripción de la obra | Búsqueda por coincidencia parcial en nombre de obra. |
| `#nodo` | Selector Dropdown Select2 | Catálogo `central` | Filtrado por nodo técnico o central de telecomunicaciones. |
| `#selectZonal` | Selector Dropdown Select2 Múltiple | Catálogo `zonal` | Restringido a las zonas geográficas asignadas al usuario. |
| `#estado` | Selector Dropdown Select2 | Catálogo `estadoplan` | Filtra por estados de diseño permitidos (`2`, `19`, `20`). |
| `#fechaInicio` | Campo Formato Fecha (Datepicker) | Formato YYYY-MM-DD | Límite inicial de fecha prevista de ejecución. |
| `#fechaFin` | Campo Formato Fecha (Datepicker) | Formato YYYY-MM-DD | Límite final de fecha prevista de ejecución. |
| `#contTabla` | Contenedor Dinámico HTML | Grilla de resultados | Contenedor donde se inyecta la tabla interactiva `#data-table`. |
| `#data-table` | DataGrilla Tabular Operativa | Consulta de obras filtradas | Despliega 12 columnas de información técnica y presupuestal. |
| `a[onclick="changeEstadoPlan(this)"]` | Enlace de Acción en Grilla | Atributos `data-itmpl`, `data-estado` | Dispara el modal de confirmación de salto de flujo. |
| `#modalExpediente` | Ventana Modal Dinámica | Vista previa de expediente | Ventana modal de detalle complementario de la obra. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario caducada o nula** | `MSG-GLO-001` | `SESSION_EXPIRED` | Seguridad / Core RBAC | Bloqueo transaccional y redirección | SU SESION A EXPIRADO, CARGUE NUEVAMENTE |
| **Identificador de Itemplan no detectado** | `MSG-FIJ-001` | `ITEMPLAN_NOT_FOUND` | Integridad de Parámetros | Rechazo de solicitud | ERROR ITEMPLAN NO DETECTADO |
| **Obra no pertenece a modelo paquetizado** | `MSG-FIJ-019A` | `LEGACY_MODEL_BLOCKED` | Control de Procesos y Modelos | Bloqueo de salto de flujo | No permite liquidar administrativamente, ya que es del antiguo modelo. |
| **Falta de Orden de Pedido MAT2 en Diseño/Licencia** | `MSG-FIJ-019B` | `MISSING_PO_MAT2` | Gestión Presupuestal y Materiales | Bloqueo de pase a Aprobación | No tiene PO MAT2 |
| **Falta de Orden de Pedido MAT1 en Aprobación** | `MSG-FIJ-019C` | `MISSING_PO_MAT1` | Gestión Presupuestal y Materiales | Bloqueo de pase a Obra | No tiene PO MAT1 |
| **Error en desvinculación de OT SIROPE** | `MSG-FIJ-019D` | `SIROPE_DISCONNECT_ERROR` | Integración Externa SIROPE | Interrupción de transición | Error al eliminar la OT principal en SIROPE |
| **Acceso no autorizado sin permiso DB 84** | `MSG-GLO-002` | `PERMISSION_DENIED` | Seguridad / Autorización | Redirección forzada | Acceso denegado: no cuenta con el permiso requerido |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código RN | Nombre de la Regla | Descripción Operativa y Gobernanza |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a usuarios con Permiso DB ID: 84 en el árbol de permisos de Gestión Integral. |
| **`RN-GLO-002`** | Trazabilidad y Registro de Auditoría Inmutable | Toda operación de liquidación administrativa y saneamiento de OT principal registra traza obligatoria en `log_planobra` y `control_estado_itemplan`. |
| **`RN-FIJ-001`** | Invariante de Negocio Obra ≡ Itemplan | El código de Itemplan constituye la clave primaria funcional inmutable de toda la gestión técnica y financiera de la red fija. |
| **`RN-FIJ-019`** | Requisito Mandatorio de PO de Materiales para Salto de Flujo | Ninguna obra paquetizada puede promoverse administrativamente sin contar previamente con sus órdenes de pedido de materiales correspondientes registradas y validadas. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio y Liquidación Administrativa de Diseño (`HU-FIJ-035`)
* **Propósito Operativo:** Proveer una consola centralizada para la búsqueda técnica de expedientes de obra en etapa de pre-diseño o diseño y la ejecución gobernada del salto de flujo administrativo hacia En Aprobación o En Obra, validando el esquema paquetizado y garantizando el respaldo de órdenes de pedido de materiales antes de transicionar el estado del plan.
* **Criterios de Entrada:** Usuario autenticado con sesión activa y Permiso DB `84` asignado (`ADMINISTRADOR`, `CAP`, `DISENO`, `GESTOR VIP`, `GESTOR B2B`, `GESTOR DE OBRA`, `SOPORTE`, `PLANACCESOS_TRANSPORTE_GESTOR`, `TI_SOPORTE`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado y Carga de Expedientes en Consola:** Permite seleccionar Tipo de Planta, Proyecto, Subproyecto, Central/Nodo, Zonales autorizadas, Estados de Diseño y Rangos de Fechas Previstas de Ejecución. Consulta y renderiza la DataGrilla `#data-table` con 12 columnas técnicas y de gestión.
  - **Eje 2: Confirmación Modal de Salto de Flujo:** Al accionar el enlace del Itemplan, despliega una alerta modal de confirmación SweetAlert advirtiendo que la operación elude las compuertas habituales del flujo de ingeniería y certificaciones.
  - **Eje 3: Validación Presupuestal Inflexible:** Comprueba que la obra sea paquetizada (`paquetizado_fg IN (1, 2)`). Si el estado de origen es Diseño (2) o Licencia (19), verifica la existencia de `PO MAT2`; si es En Aprobación (20), verifica la existencia de `PO MAT1` sin anclas. Bloquea la acción si no existe la orden presupuestal respectiva.
  - **Eje 4: Saneamiento de OT Principal SIROPE:** Si el expediente proviene de Diseño, desvincula y elimina automáticamente la OT Principal en SIROPE (`delOtPrincipal`), limpiando los campos de trama y registrando la actividad de auditoría en los logs del sistema.
  - **Eje 5: Transición Transaccional de Estado y Notificación:** Actualiza el estado de la obra en base de datos (`planobra`, `control_estado_itemplan`), evalúa los pases automáticos a obra mediante stored procedure de integración y re-renderiza la grilla de resultados con mensaje Toast de éxito.
* **Resultado y Efecto de Negocio:** Agilización inmediata del ciclo de despliegue para obras de alta prioridad o proyectos paquetizados especiales, habilitando el pase a aprobación u obra con respaldo documental y presupuestal verificado.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `filtrarTabla()`, `updateEstadoPlanDisenio()`, `delOtPrincipal()` y `makeHTLMTablaConsulta()` en `controllers/cf_pre_diseno/C_consulta_diseno.php`, modelos `m_consulta.php` y `m_utils.php`, y vista `views/vf_prediseno/v_consulta_diseno.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
- **Módulo de Aprobación de Obras:** Los expedientes transicionados al estado En Aprobación quedan disponibles para la revisión y validación de las áreas de supervisión técnica.
- **Módulo de Asignación y Ejecución de Obra:** Las obras transicionadas directamente a En Obra ingresan a la bandeja de trabajo de las contratas (EECC) para inicio físico de tendido y conectorización.
- **Trazabilidad SIROPE:** La desvinculación de la OT Principal evita duplicidades o discrepancias entre la plataforma corporativa de planta externa y el inventario técnico de red.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
1. **Dado** un usuario con Permiso DB 84 en la consola `/liquidise`, **Cuando** ingrese filtros válidos y presione buscar, **Entonces** el sistema desplegará la grilla de 12 columnas con los enlaces de Itemplan interactivos.
2. **Dado** un Itemplan en estado Diseño (2), **Cuando** el usuario confirme la liquidación administrativa y la obra posea PO MAT2 registrada, **Entonces** el sistema eliminará la OT Principal en SIROPE, actualizará el estado a En Aprobación (20) y registrará el log de auditoría.
3. **Dado** un Itemplan en estado En Aprobación (20), **Cuando** el usuario confirme la liquidación administrativa y la obra cuente con PO MAT1, **Entonces** el sistema actualizará el estado directamente a En Obra (3).
4. **Dado** un Itemplan sin la PO de materiales correspondiente o que no pertenezca al modelo paquetizado, **Cuando** se solicite la liquidación, **Entonces** el sistema bloqueará la transacción y desplegará la alerta correspondiente sin alterar la base de datos.
