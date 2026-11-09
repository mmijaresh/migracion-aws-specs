---
flow_id: "FL-FIJ-RT-PQT-CONSULTA"
name: "Flujo Maestro de Consulta de Obras e Itemplan"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-022"
legacy_trace:
  route: "/pqt_consulta"
  permission_db_id: 201
  permission_parent_id: 237
  module_id: 2
  legacy_controller: "cf_pqt_plan_obra/C_consulta"
  legacy_view: "vf_pqt_plan_obra/v_consulta"
  legacy_model: "mf_pqt_plan_obra/m_pqt_consulta"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_02_analisis_economico_y_costos.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_03_evidencia_fotografica_aws.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_05_parada_reloj_y_suspension_sla.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_06_clonacion_y_replicacion_itemplan.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_07_gestion_eia_ambiental_y_licencias.md"
  - "02_contexto/flujos/fija/despliegue_fija/gestion_integral/consulta_obras_itemplan/subflujo_08_salvo_conducto_reembolso.md"
participants:
  - "GESTOR DE OBRA / ANALISTA DE OPERACIONES [ID: 92 / 129]"
  - "EMPRESA COLABORADORA / EECC [ID: 91]"
  - "ADMINISTRADOR / SOPORTE TI [ID: 4 / 101]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Maestro de Consulta de Obras e Itemplan (`/pqt_consulta`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQT-CONSULTA`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `201` (`Gestion de Obra`, Padre `237` - `Gestion Integral`, Módulo Paquetizado: `2`) | **Ruta:** `/pqt_consulta`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-022`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-004`, `RN-FIJ-005`, `RN-FIJ-006`, `RN-FIJ-008`, `RN-FIJ-009`, `RN-FIJ-010`, `RN-FIJ-011`, `RN-FIJ-012`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma, audita y gobierna la **Consola Maestra de Consulta y Control Operacional de Obras de Red Fija** en la ruta `/pqt_consulta`. Constituye el centro neurálgico de supervisión para el portafolio integral de infraestructura, permitiendo la búsqueda multicriterio (por Proyecto, Subproyecto, Nodo/MDF, Zonal, Estado de Obra, Fase presupuestal, Tipo de Planta, Itemplan Madre e Itemplan Clon), la renderización de la grilla principal DataTables (`#data-table`) de 14 columnas canónicas, y el desencadenamiento transaccional de **8 subprocesos operativos especializados** mediante el menú de acciones por fila de Itemplan, enlazados directamente con sus documentos técnicos anexos en el repositorio:
1. **Detener, Cancelar y Truncar Obra:** [`subflujo_01_detener_cancelar_truncar_obra.md`](./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md)
2. **Análisis Económico y Costos PO/MO:** [`subflujo_02_analisis_economico_y_costos.md`](./consulta_obras_itemplan/subflujo_02_analisis_economico_y_costos.md)
3. **Inspección de Evidencia Fotográfica en AWS S3:** [`subflujo_03_evidencia_fotografica_aws.md`](./consulta_obras_itemplan/subflujo_03_evidencia_fotografica_aws.md)
4. **Trazabilidad de Movimientos y Log OC SAP:** [`subflujo_04_trazabilidad_log_movimientos_y_oc.md`](./consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md)
5. **Parada de Reloj y Suspensión de SLA:** [`subflujo_05_parada_reloj_y_suspension_sla.md`](./consulta_obras_itemplan/subflujo_05_parada_reloj_y_suspension_sla.md)
6. **Clonación y Replicación Técnica de Itemplan:** [`subflujo_06_clonacion_y_replicacion_itemplan.md`](./consulta_obras_itemplan/subflujo_06_clonacion_y_replicacion_itemplan.md)
7. **Gestión Ambiental EIA y Licencias Municipales:** [`subflujo_07_gestion_eia_ambiental_y_licencias.md`](./consulta_obras_itemplan/subflujo_07_gestion_eia_ambiental_y_licencias.md)
8. **Salvo Conducto y Excepción de Reembolso:** [`subflujo_08_salvo_conducto_reembolso.md`](./consulta_obras_itemplan/subflujo_08_salvo_conducto_reembolso.md)

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra / Analista Operaciones [ID: 92 / 129] | Empresa Colaboradora / EECC [ID: 91] | Administrador / Soporte TI [ID: 4 / 101] | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Consola de Consulta (`/pqt_consulta`)** | **A / R** | C | I | **S** (Valida Permiso DB 201, Padre 237, Módulo 2) |
| **2. Búsqueda y Filtrado Multicriterio de Obras** | **A / R** | C | I | **S** (Filtra en `planobra` por 8 parámetros cruzados) |
| **3. Sincronización Externa de OTs SIROPE** | C | I | I | **S** (Ejecuta `execWsFilter` y consolida estados) |
| **4. Ejecución de Acciones y Despliegue de Subflujos** | **A / R** | C | I | **S** (Abre modales interactivos y bifurca lógica) |
| **5. Operaciones de Gestión de Estado (Cancelación, Clones, EIA, etc.)** | **A / R** | C | **A** | **S** (Persistencia atómica de cambios en base de datos) |
| **6. Exportación Masiva de Datos a Formato CSV** | **A / R** | I | I | **S** (Genera streaming de exportación hasta 10,000 filas) |

---

## 2. Precondiciones, Catálogos y Modelo de Base de Datos

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Sesión válida en el sistema con Permiso DB `201` (`Gestion de Obra`), asignado bajo el módulo de Gestión Integral (Padre `237`, Módulo `2`).
2. **Asignación Territorial:** El usuario debe tener zonas geográficas habilitadas en su perfil (`zonasSession`) para delimitar el alcance de las consultas.
3. **Criterios de Búsqueda:** Al menos un parámetro de filtro seleccionado (Itemplan, Proyecto, Subproyecto, Central/Nodo, Zonal, Estado, Fase o Tipo de Planta).
4. **Validación Paquetizada Previa:** Evaluación de la pertenencia de la obra a contratos paquetizados (`PE/CO Paquetizado`) antes de ejecutar operaciones de detalle.

### 2.2 Inventario Integral de Tablas de Base de Datos (Ecosistema Transaccional)

| Tipo Operación | Nombre de Tabla MySQL | Descripción Funcional y Relaciones en el Proceso |
|:---:|---|---|
| **SELECT** | `planobra` | Tabla maestra de expedientes de obra. Clave primaria: `itemplan`. Contiene estados, fechas, costos y flags operativos. |
| **SELECT** | `subproyecto` | Catálogo de subproyectos técnicos. Clave: `idSubProyecto`. Relaciona con `proyecto` y define `flg_opex` y `paquetizado_fg`. |
| **SELECT** | `proyecto` | Catálogo de macro-proyectos de inversión (`idProyecto`, `proyectoDesc`). |
| **SELECT** | `zonal` / `pqt_central` | Catálogo geográfico y técnico de centrales/nodos MDF (`idCentral`, `idZonal`, `codigo`). |
| **SELECT** | `empresacolab` | Catálogo oficial de Contratistas / EECC adjudicatarias (`idEmpresaColab`, `empresaColabDesc`). |
| **SELECT** | `estadoplan` | Catálogo cerrado de 13 estados de ciclo de vida (`idEstadoPlan`, `estadoPlanDesc`). |
| **SELECT** | `fase` | Catálogo de años presupuestales de ejecución (`idFase`, `faseDesc`). |
| **SELECT** | `control_estado_itemplan` | Bitácora inmutable de transiciones de estado de la obra (`itemplan`, `idEstadoPlan`, `fecha_reg`, `fecha_upd`, `usu_upd`). |
| **SELECT** | `paralizacion` | Registro histórico de obras detenidas por causas externas (`itemplan`, `idMotivo`, `fechaRegistro`, `fechaReactivacion`). |
| **SELECT** | `pqt_solicitud_aprob_partidas_adicionales`| Auditoría de expedientes y partidas adicionales en sus 3 niveles (`REGISTRO`, `VALIDACION N1`, `VALIDACION N2`). |
| **SELECT** | `control_trunco_situacion` | Historial de obras truncadas y sus estados de retorno (`trunco_situacion_old`, `trunco_situacion_new`). |
| **SELECT** | `log_tramas_sirope` | Historial de transacciones de envío de tramas a SIROPE (`codigo_ot`, `estado`, `fecha_envio`, `mensaje_recibido`). |
| **SELECT** | `log_valida_coti` | Bitácora de aprobaciones y observaciones de cotizaciones por el analista técnico. |
| **SELECT** | `solicitud_orden_compra` / `itemplan_solicitud_orden_compra` | Registro de solicitudes OC CAPEX/OPEX en SAP (`codigo_solicitud`, `tipo_solicitud`, `estado`, `costo_sap`, `num_orden_compra`). |
| **SELECT** | `log_bandeja_quiebre` | Trazabilidad de quiebres presupuestales (sin saldo PEP, falta firmas) y eventos de liberación SAP. |
| **SELECT** | `entidad_instrumento_ambiental` | Registro de licencias y certificaciones ambientales IGA por obra (`idEntidad`, `idInstrumentoAmbiental`). |
| **SELECT** | `comprobante_entidad_ambiental` | Comprobantes y recibos de pago digitalizados de tasas municipales vinculados al expediente. |
| **UPDATE** | `planobra` | Mutaciones de estado (`idEstadoPlan`), costos (`costo_unitario_mo`, `costo_unitario_mat`), flags (`flg_exception_reembolso`, `checkOT`, `checkObraCivil`), suspensión (`estado_ant_suspendido`) y truncado (`trunco_situacion`). |
| **INSERT** | `log_planobra` | Inserción obligatoria de auditoría ante cualquier cambio de estado o actualización de montos en `planobra`. |
| **INSERT** | `log_tdp_consulta` | Registro de auditoría de consultas ejecutadas por usuarios internos de Telefónica (`isTdp`). |
| **INSERT** | `tracking_log` | Auditoría de navegación del usuario en la plataforma (`CONSULTA`, `FIJA`, `GESTION DE OBRA`). |
| **INSERT/UPDATE** | `planobra_po` / `planobra_po_detalle` | Creación de Órdenes de PO al clonar obras o ajuste de partidas al modificar valorizaciones. |
| **INSERT/UPDATE** | `entidad_instrumento_ambiental` / `comprobante_entidad_ambiental` | Alta de compromisos IGA y carga de vouchers digitalizados en `uploads/entidad_ambiental/`. |

### 2.3 Catálogos de Dominio Asociados

#### 2.3.1 Catálogo Maestro de Estados del Plan Evaluados
| ID Estado Plan | Código Estado | Significado en Negocio | Color / Regla en Grilla |
|:---:|---|---|---|
| `1` | `PRE-DISEÑO` | Expediente técnico en fase de relevamiento | Estado inicial de ingeniería |
| `2` | `DISEÑO` | Expediente técnico en dimensionamiento | Permite edición de montos y partidas |
| `3` | `EN OBRA` | Despliegue físico en construcción por la EECC | Si tiene paralización activa, resalta en amarillo (`#FDF96D`) |
| `4` | `TERMINADO` | Obra física culminada por la contratista | Habilita generación de PO Licencias |
| `6` | `SUSPENDIDO / CANCELADO` | Pausa temporal o anulación definitiva | Cierra ciclo de vida o guarda `estado_ant_suspendido` |
| `7` | `DISEÑO EJECUTADO` | Diseño aprobado técnicamente | Previo a conmutación a obra |
| `8` | `PRE-REGISTRO` | Alta preliminar comercial o masiva | Estado de ingreso de expedientes |
| `10` | `TRUNCO` | Detención definitiva por impedimento físico | Guarda estado previo en `trunco_situacion` |
| `12` | `ACTIVO / EN GESTIÓN` | Expediente macro (ItemPlan Madre) | Agrupador jerárquico de torres/bloques |
| `19` | `EN LICENCIA` | Tramitación municipal y ambiental IGA | Habilita gestión de comprobantes y compromisos |
| `20` | `EN APROBACIÓN` | Expediente en cola de validación | Revisión por supervisor TDP |
| `22` | `EN CERTIFICACIÓN` | Proceso de liquidación contable | Auditoría final de metrados |
| `23` | `CERTIFICADO` | Liquidación contable y económica completada | Habilita descarga de Acta Oficial PDF |

#### 2.3.2 Catálogo Maestro de Estaciones Operativas
| ID Estación | Denominación Estación | Área Operativa | Tipo de Documentación Asociada |
|:---:|---|:---:|---|
| `1` | TOTAL PLANTA | Global / PEP | Bolsa presupuestal general |
| `2` | COAXIAL | Red HFC / Acceso | Planos de derivación, taps y montantes |
| `3` | FO ALIMENTACIÓN | Transporte Óptico | Fibras troncales y anillos |
| `4` | FO DISTRIBUCIÓN / DISEÑO | Distribución Óptica | Partida estándar `10001-3` / diseño |
| `5` | FIBRA ÓPTICA (FO) | Planta Externa / Riser | Cajas NAP, empalmes y fusión de hilos |
| `6` | LICENCIAS | Gestión Municipal | Autorizaciones de zanja y vías |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Única: Búsqueda Multicriterio, Orquestación de Obras y Desencadenamiento de Subflujos

```mermaid
flowchart TD
    subgraph UI_Fase1["Fase 1: Configuración de Filtros y Búsqueda"]
        A1["Acceso a /pqt_consulta (Permiso 201)"] --> A2["Configurar Filtros: Proyecto, Subproyecto, Nodo, Zonal, Estado, Fase, Planta"]
        A2 --> A3["Clic en Botón [CONSULTAR] (#btnFiltrar)"]
        A3 --> A4["Recuperar y Filtrar Registros de Obras"]
        A4 --> A5["Renderizar Grilla de 14 Columnas (#data-table)"]
    end

    subgraph UI_Fase2["Fase 2: Inspección y Menú de Acciones por Obra"]
        A5 --> B1{"¿Fila registra Paralización Activa?"}
        B1 -- "Sí" --> B2["Resaltar Fila en Amarillo (#FDF96D)"]
        B1 -- "No" --> B3["Renderizar Estilos Estándar"]
        B2 --> B4["Desplegar Botón de Acciones por Fila"]
        B3 --> B4
        B4 --> B5{"Seleccionar Acción Operativa en Menú:"}
    end

    subgraph Subflujos_Fase3["Fase 3: Orquestación Hacia Subflujos Anexos"]
        B5 -- "1. Detener / Cancelar / Truncar" --> SF1["Subflujo 01: Detener / Cancelar / Truncar<br>[Acción Suspender/Cancelar]"]
        B5 -- "2. Análisis Económico" --> SF2["Subflujo 02: Análisis Económico y Costos<br>(`/actualizarCostosObraUnit` [POST]ario)"]
        B5 -- "3. Evidencias Fotos AWS S3" --> SF3["Subflujo 03: Evidencias Fotográficas<br>[Acción Evidencias AWS S3]"]
        B5 -- "4. Log Movimientos y OC SAP" --> SF4["Subflujo 04: Trazabilidad y Log OC<br>[Acción Trazabilidad OC]"]
        B5 -- "5. Parada de Reloj / SLA" --> SF5["Subflujo 05: Parada de Reloj<br>[Navegación Parada Reloj]"]
        B5 -- "6. Replicación / Clones" --> SF6["Subflujo 06: Clonación Itemplan<br>[Acción Replicación Clones]"]
        B5 -- "7. Gestión EIA / Ambiental" --> SF7["Subflujo 07: Licencias y EIA<br>[Acción Gestión EIA]"]
        B5 -- "8. Salvo Conducto Reembolso" --> SF8["Subflujo 08: Salvo Conducto<br>[Acción Salvo Conducto]"]
    end

    SF1 -.-> LNK1["Enlace: ./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md"]
    SF2 -.-> LNK2["Enlace: ./consulta_obras_itemplan/subflujo_02_analisis_economico_y_costos.md"]
    SF3 -.-> LNK3["Enlace: ./consulta_obras_itemplan/subflujo_03_evidencia_fotografica_aws.md"]
    SF4 -.-> LNK4["Enlace: ./consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md"]
    SF5 -.-> LNK5["Enlace: ./consulta_obras_itemplan/subflujo_05_parada_reloj_y_suspension_sla.md"]
    SF6 -.-> LNK6["Enlace: ./consulta_obras_itemplan/subflujo_06_clonacion_y_replicacion_itemplan.md"]
    SF7 -.-> LNK7["Enlace: ./consulta_obras_itemplan/subflujo_07_gestion_eia_ambiental_y_licencias.md"]
    SF8 -.-> LNK8["Enlace: ./consulta_obras_itemplan/subflujo_08_salvo_conducto_reembolso.md"]
```

---

## 4. Diagramas del Proceso

### 4.1 Diagrama de Flujo E2E (Mermaid Nativo)

```mermaid
flowchart TD
    start_node["🟢 Inicio: Gestor accede a /pqt_consulta"] --> chk_auth{"¿Sesión activa y Permiso DB 201?"}
    
    chk_auth -- "No" --> err_auth["🔴 Redirigir a /login"]
    
    chk_auth -- "Sí" --> load_console["Cargar Consola v_consulta.php y poblar combos (m_utils)"]
    load_console --> input_filters["Usuario define filtros: Proyecto, Subproyecto, Nodo, Zonal, Estado, Fase"]
    
    input_filters --> click_search["Clic en [CONSULTAR] (#btnFiltrar)"]
    click_search --> exec_search["Ejecutar Consulta Multicriterio de Obras"]
    
    exec_search --> search_db["Consultar base de obras según filtros aplicados"]
    qry_db --> sync_sirope["Sincronizar Estados de OTs con Sistema SIROPE (execWsFilter)"]
    
    sync_sirope --> build_table["Construir HTML Grilla (#data-table) de 14 columnas canónicas"]
    build_table --> render_grid["Renderizar Grilla DataTables en Pantalla"]
    
    render_grid --> user_choice{"¿Qué operación ejecuta el usuario?"}
    
    user_choice -- "Exportar CSV" --> export_csv["Descargar archivo exportar_itemplan.csv (<= 10,000 filas)"]
    export_csv --> end_ok["🔴 Fin de Operación"]
    
    user_choice -- "Ver Detalle Obra" --> go_detail["Navegar a Consola Detalle de Obra (/pqt_gestionarObra)"]
    go_detail --> end_ok
    
    user_choice -- "Ejecutar Subproceso en Fila" --> dispatch_sub["Bifurcar a Subflujo correspondiente (01 a 08)"]
    dispatch_sub --> modal_action["Desplegar Modal específico de Subproceso"]
    modal_action --> post_action["Ejecutar llamada transaccional backend (C_consulta.php)"]
    post_action --> refresh_row["Refrescar estado de la obra en grilla"]
    refresh_row --> end_ok
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor de Obra / EECC [ID: 92 / 91]
    participant UI as Consola Consulta (v_consulta.php)
    participant CTRL as Controller Backend (C_consulta.php)
    participant MCons as Modelo Consulta (m_pqt_consulta.php)
    participant MSir as Integración SIROPE (M_integracion_sirope.php)
    participant DB as Base de Datos (MySQL)

    U->>UI: 1. Ingresa a /pqt_consulta
    UI->>CTRL: 2. Solicita Acceso a Consola de Consulta (Valida sesión y árbol permisos)
    CTRL->>BD: 3. Obtiene proyectos, subproyectos, zonales y fases activas
    DB-->>CTRL: 4. Retorna opciones para dropdowns
    CTRL-->>UI: 5. Despliega consola con filtros listos

    U->>UI: 6. Selecciona filtros y pulsa [CONSULTAR] (#btnFiltrar)
    UI->>CTRL: 7. Solicita Filtrado de Obras (filtros multicriterio)
    CTRL->>MCons: 8. Consulta obras filtradas (getPtrConsultaPqt)
    MCons->>BD: 9. Consulta registros consolidados de obras según filtros
    DB-->>MCons: 10. Dataset de obras e Itemplans
    CTRL->>MSir: 11. Ejecuta sincronización de OTs (execWsFilter)
    CTRL-->>UI: 12. Responde JSON con HTML de grilla (#data-table, 14 columnas)
    UI-->>U: 13. Muestra tabla interactiva con alertas de paralización y menú de acciones

    opt Ejecución de Subproceso Operativo (ej. Detener Obra)
        U->>UI: 14. Clic en icono de acción (data-accion="cancelar")
        UI->>UI: 15. Abre modal parametrizado (abrirModalDetener)
        U->>UI: 16. Completa motivo, comentario, evidencia y pulsa [Aceptar]
        UI->>CTRL: 17. Solicita Detención/Cancelación de Obra (motivo y sustento)
        CTRL->>BD: 18. Inicia Transacción de Actualización de Estado
        CTRL->>BD: 19. Registra nuevo estado en historial de auditoría
        CTRL->>BD: 20. Confirma Persistencia Transaccional
        CTRL-->>UI: 21. Notifica éxito y refresca grilla
    end
```

---

## 5. Catálogo de Insumos, Grilla y Matriz Maestra de Despacho Técnico

### 5.1 Filtros Multicriterio de Cabecera
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#txtItemplan` | Input Text (Alfanumérico) | `Itemplan` | Búsqueda directa por código inmutable del Itemplan (13 dígitos). |
| `#selectProy` | Dropdown Select2 | `Proyecto` | Filtra por proyecto corporativo (ej. Cableado de Edificios, Opex). |
| `#selectSubProy` | Dropdown Select2 (Cascada) | `Subproyecto` | Filtra en cascada según el proyecto corporativo seleccionado (`RN-FIJ-002`). |
| `#selectNodo` | Dropdown Select2 | `Nodo / MDF` | Acota la búsqueda a la central telefónica o nodo de cobertura técnica. |
| `#selectEstado` | Dropdown Select2 | `Estado de Obra` | Filtra por estado operacional (Diseño, Licencia, Obra, Terminado, etc.). |
| `#selectZonal` | Dropdown Select2 | `Zonal` | Región territorial permitida al usuario según su perfil de sesión. |
| `#selectFase` | Dropdown Select2 | `Fase` | Año o fase presupuestal del plan (por defecto año actual `YEAR(NOW())`). |
| `#selectTipoPlanta` | Dropdown Select2 | `Tipo de Planta` | Selecciona entre Planta Externa (PEX) y Planta Interna (PIN). |
| `#txtItemMadre` | Input Text | `Itemplan Madre` | Consulta jerárquica para listar todas las obras hijas vinculadas. |
| `#txtItemClon` | Input Text | `Itemplan Clon` | Permite identificar obras creadas mediante duplicación técnica. |
| `#btnFiltrar` | Botón Acción (Primario) | `CONSULTAR` | Ejecuta la petición AJAX que valida paquetizado y refresca `#data-table`. |
| `#btnExportar` | Botón Acción (Secundario) | `EXPORTAR CSV` | Dispara la exportación de hasta 10,000 registros al archivo CSV. |

### 5.2 Grilla de Resultados `#data-table` (14 Columnas Canónicas)
| Nro | Columna | Tipo de Control | Regla Operativa y Comportamiento |
|:---:|---|:---:|---|
| **1** | **ACCIÓN** | Menú Desplegable Iconos | Contenedor de disparadores para los 8 subprocesos operativos y navegación. |
| **2** | **ITEM MADRE** | Texto Cadena | Código macro del Itemplan Madre si la obra pertenece a un complejo/cluster. |
| **3** | **ITEMPLAN** | Enlace Interactivo | Código de 13 dígitos. Al pulsar, navega a la consola de detalle (`/pqt_gestionarObra`). |
| **4** | **ESTADO PLAN** | Badge / Texto | Estado operativo actual del planobra. |
| **5** | **AÑO** | Texto Numérico | Año presupuestal o fase de registro de la obra. |
| **6** | **OC** | Texto Cadena | Número de Orden de Compra SAP comprometida. |
| **7** | **NOMBRE** | Texto Cadena | Denominación descriptiva del proyecto inmobiliario o de planta externa. |
| **8** | **PROYECTO** | Texto Cadena | Nombre institucional del macro-proyecto. |
| **9** | **SUBPROYECTO** | Texto Cadena | Subproyecto técnico asignado. |
| **10** | **PROVEEDOR** | Texto Cadena | Empresa Colaboradora (EECC) contratista adjudicada. |
| **11** | **MDF/NODO** | Texto Cadena | Central técnica de cobertura asignada. |
| **12** | **ZONAL** | Texto Cadena | División territorial de operación. |
| **13** | **CLON** | Badge (`SI`/`NO`) | Indica si el expediente fue originado por clonación técnica. |
| **14** | **IP CLON** | Texto Cadena | Código del Itemplan origen del cual fue replicado. |

### 5.3 Matriz Maestra de Despacho Técnico de Acciones, Endpoints, Modelos y Base de Datos

Esta matriz documenta de forma exhaustiva qué hace, dónde consulta, qué tablas afecta y a qué subflujo anexo se transfiere el contexto operativo desde cada botón o modal de `/pqt_consulta`:

| Disparador UI / Función JS | Ruta HTTP (`routes.php`) | Método Controlador (`C_consulta.php`) | Parámetros POST / Inputs | Modelos Invocados | Tablas BD Afectadas y Operación SQL | Subflujo Anexo Vinculado |
|---|---|---|---|---|---|---|
| `#btnFiltrar` / `filtrarTabla()` | `/pqt_getDataTableItem` [POST]` | `filtrarTabla()` | `itemplan`, `nombreproyecto`, `proy`, `subProy`, `tipoPlanta`, `idFase`, `itemMadre`, `itemCopiado` | `m_pqt_consulta`, `m_utils`, `M_integracion_sirope` | **SELECT:** `planobra`, `subproyecto`, `proyecto`, `zonal`, `pqt_central`, `empresacolab`, `estadoplan`.<br>**INSERT:** `tracking_log`, `log_tdp_consulta`.<br>**UPDATE:** `planobra` (si auto-pasa a TERMINADO). | Consola Principal (`/pqt_consulta`) |
| `[data-accion="cancelar/truncar/suspender"]` / `abrirModalDetener($(this))` | `/pqt_detenerItemplan` [POST]` | `detenerItemplan()` | `hfItemPlan`, `hfAccionDeDetener`, `selectMotivo`, `txtComentario`, `fEvidenciaDetener (archivo binario adjunto)` | `m_pqt_consulta`, `m_pqt_planobra`, `m_utils`, `M_solicitud_oc_capex` | **SELECT:** `planobra`, `subproyecto`, `solicitud_orden_compra`.<br>**UPDATE:** `planobra` (`idEstadoPlan`, `idMotivo`, `descripcion`, `ruta_archivo`).<br>**INSERT:** `log_planobra`, `log_bandeja_quiebre`.<br>**CANCEL:** `planobra_po`. | [`subflujo_01_detener_cancelar_truncar_obra.md`](./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md) |
| `[title="Reanudar Obra"]` / `abrirModalReanudar($(this))` | `/pqt_reanudarItemplan` [POST]` | `reanudarItemplan()` | `itemplan`, `comentario` | `m_pqt_planobra`, `m_utils` | **SELECT:** `planobra`.<br>**UPDATE:** `planobra` (`idEstadoPlan = estado_ant_suspendido`).<br>**INSERT:** `log_planobra`. | [`subflujo_01_detener_cancelar_truncar_obra.md`](./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md) |
| `[title="Revertir Trunco"]` / `openModalRevertirTrunco($(this))` | ``/revertirTruncoObra` [POST]` | `revertirTruncoObra()` | `itemplan`, `comentario` | `m_pqt_consulta`, `m_utils` | **SELECT:** `planobra`, `control_trunco_situacion`.<br>**UPDATE:** `planobra` (`idEstadoPlan = trunco_situacion_old`).<br>**INSERT:** `log_planobra`, `control_trunco_situacion`. | [`subflujo_01_detener_cancelar_truncar_obra.md`](./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md) |
| `onclick="getAnalisisEconomico($(this))"` / `openModalMontosEdit()` | ``/actualizarCostosObraUnit` [POST]ario` | `actualizarCostosObraUnitario()` | `itemplan`, `costoMoActual`, `costoMoNuevo`, `costoMatActual`, `costoMatNuevo` | `m_utils`, `m_pqt_consulta`, `m_pqt_planobra` | **SELECT:** `planobra`, `subproyecto`, `planobra_po`, `cotizacion_alcance_robot`, `pqt_baremo_x_subpro_x_partida_mo`.<br>**UPDATE:** `planobra` (`costo_unitario_mo`, `costo_unitario_mat`), `planobra_po`.<br>**INSERT:** `log_planobra`. | [`subflujo_02_analisis_economico_y_costos.md`](./consulta_obras_itemplan/subflujo_02_analisis_economico_y_costos.md) |
| `onclick="abrirEvidenciaFotos($(this))"` | ``/abrirEvidenciaFotos` [POST]` | `abrirEvidenciaFotos()` / `tablaEvidenciaAws()` | `itemplan`, `origen` | `m_pqt_consulta`, `lib_utils` (AWS S3 SDK) | **SELECT:** `planobra`, `evidencia_itemplan`. Genera presigned URLs en buckets S3 de evidencias de despliegue. | [`subflujo_03_evidencia_fotografica_aws.md`](./consulta_obras_itemplan/subflujo_03_evidencia_fotografica_aws.md) |
| `onclick="mostrarLog(this)"` | `/pqt_mostrarLogIPConsulta` [POST]` | `mostrarLogItemPlanConsulta()` | `itemplan` | `m_pqt_consulta` | **SELECT (7 pestañas):** `control_estado_itemplan`, `estadoplan`, `paralizacion`, `pqt_solicitud_aprob_partidas_adicionales`, `control_trunco_situacion`, `log_tramas_sirope`, `log_valida_coti`, `solicitud_certificacion_obra`, `usuario`. | [`subflujo_04_trazabilidad_log_movimientos_y_oc.md`](./consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md) |
| `onclick="openModalLogOc($(this))"` | ``/openModalLogOc` [POST]` | `openModalLogOc()` / `getTablaLogOc()` | `itemplan` | `m_utils`, `m_administrativo`, `m_pqt_consulta` | **SELECT:** `solicitud_orden_compra`, `itemplan_solicitud_orden_compra`, `log_bandeja_quiebre`. Resalta filas en rojo `.bg-faded.text-danger` ante quiebres de saldo/firmas. | [`subflujo_04_trazabilidad_log_movimientos_y_oc.md`](./consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md) |
| `href="pqt_paradaReloj?item=..."` | `/pqt_paradaReloj` [GET]` | `pqt_paradaReloj` (Consola Parada de Reloj) | `item` | `m_parada_reloj`, `m_utils` | **SELECT:** `parada_reloj`, `motivo_parada_reloj`. Administra el congelamiento y reanudación del SLA operativo. | [`subflujo_05_parada_reloj_y_suspension_sla.md`](./consulta_obras_itemplan/subflujo_05_parada_reloj_y_suspension_sla.md) |
| `onclick="openModalCrearClones()"` | ``/crearClonesByIP` [POST]` | `crearClonesByItemplan()` | `itemplan`, `nroClones`, `checkOT`, `checkObraCivil`, `arrayCodPO` | `m_pqt_consulta`, `m_pqt_planobra`, `M_integracion_sirope` | **SELECT:** `planobra`, `planobra_po`.<br>**INSERT:** nuevos registros en `planobra` con `flg_clon = 1`, `itemplan_origen = ?`, duplicación de POs en `planobra_po` y `planobra_po_detalle`. | [`subflujo_06_clonacion_y_replicacion_itemplan.md`](./consulta_obras_itemplan/subflujo_06_clonacion_y_replicacion_itemplan.md) |
| `onclick="openModalEntidadAmbiental(this)"` | ``/registrarEntidadInstrumentoAmbiental` [POST]` | `registrarEntidadInstrumentoAmbiental()` / `registrarComproEntidadAmbiental()` | `itemplan`, `idEntidad`, `idInstrumento`, `listaCompromisos`, `monto`, `fileComprobante` | `m_pqt_instrumento_ambiental`, `m_utils` | **SELECT:** `entidad_instrumento_ambiental`, `tipo_instrumento_ambiental`.<br>**INSERT:** `entidad_instrumento_ambiental`, `compromiso_entidad_ambiental`, `comprobante_entidad_ambiental`. | [`subflujo_07_gestion_eia_ambiental_y_licencias.md`](./consulta_obras_itemplan/subflujo_07_gestion_eia_ambiental_y_licencias.md) |
| `onclick="exceptionReembolso(this)"` | ``/salvoConductoReembolso` [POST]` | `salvoConductoReembolso()` | `itemplan`, `flg_exception_reembolso` | `m_pqt_planobra`, `m_pqt_consulta` | **UPDATE:** `planobra SET flg_exception_reembolso = ? WHERE itemplan = ?`. Re-consulta fila con `getPtrConsultaPqt` y devuelve `tablaAsigGrafo` actualizada. | [`subflujo_08_salvo_conducto_reembolso.md`](./consulta_obras_itemplan/subflujo_08_salvo_conducto_reembolso.md) |
| `href="pqt_gestionarObra?item=..."` | Navegación Directa | Consola Detalle de Obra | `item` | `C_gestionar_obra` | Permite inspeccionar el desglose de estaciones técnicas (`FO`, `COAXIAL`, `DC`, `UM`, `LICENCIA`) y tarjetas de PO. | Consola Detalle de Obra (`/pqt_gestionarObra`) |
| `href="gestionOP?item=..."` | Navegación Directa | Consola Obra Pública | `item` | `C_gestion_obra_publica` | Redirecciona a la consola especializada para proyectos de interferencia y obra vial del Estado. | Consola de Obra Pública (`/gestionOP`) |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `idUsuarioSession == null` | Seguridad / Core RBAC | Bloqueo transaccional | Su sesión a caducado, actualizar la página |
| **Permiso RBAC insuficiente** | `MSG-GLO-001` | `hasPermiso == false` | Seguridad / Autorización | Bloqueo de acceso | Redirige automáticamente a la pantalla de login |
| **Fallo en paquetizado de obra** | `MSG-FIJ-022A` | `isContratoPaquetizado == false` | Control Contractual | Advertencia en pantalla | No se pudo validar la condición de contrato paquetizado para el Itemplan ingresado. Intente nuevamente. |
| **Búsqueda sin coincidencias** | `MSG-FIJ-022B` | `count(rows) == 0` | Consulta de Datos | Notificación en grilla | No se encontraron obras o Itemplans que coincidan con los criterios de búsqueda especificados. |
| **Exceso de registros en descarga** | `MSG-FIJ-022C` | `count(rows) > 10000` | Gestión de Datos / Exportación | Advertencia preventiva | La búsqueda superó los 10,000 registros. Use filtros más específicos para la descarga en CSV. |
| **OC pendiente bloquea cancelación** | `MSG-FIJ-022D` | `countSolPdt > 0` | Control Presupuestal / SAP | Bloqueo transaccional | No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención. |
| **Falta evidencia en detención** | `MSG-FIJ-022E` | `Archivo adjunto ausente o no cargado` | Integridad Documental | Bloqueo de formulario | Debe cargar la evidencia. |
| **Itemplan no detectado** | `MSG-FIJ-022F` | `itemplan == null` | Validación de Parámetros | Excepción en servidor | ERROR ITEMPLAN NO DETECTADO |
| **Falta compromiso ambiental** | `MSG-FIJ-022G` | `count(compromisos) == 0` | Gestión Ambiental IGA | Bloqueo en servidor | Debe ingresar por lo menos un compromiso. |
| **Falla en actualización de costos** | `MSG-FIJ-022H` | `costoMat < sumPoMat` | Valorización de Obra | Rechazo de actualización | El monto MAT ingresado no puede ser menor al monto de las PO MAT |
| **Falta flag en salvoconducto** | `MSG-FIJ-022I` | `flg_exception == null` | Control Contractual | Rechazo en servidor | Hubo un error al recibir el flag de salvoconducto!! |
| **MO menor a baremo paquetizado** | `MSG-FIJ-022J` | `costoMo < total_mo_pqt` | Valorización de Obra | Rechazo de actualización | Verificar el costo MO, no puede ser menor al monto paquetizado. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Las obras consultadas respetan la máquina de estados oficial, mostrando transiciones válidas según su fase (Pre-Diseño, Diseño, En Obra, Terminado, Suspendido, Trunco, Certificado).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** El acceso a la consola y a todos sus servicios AJAX exige sesión activa y Permiso DB `201` (Padre `237`, Módulo `2`).
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo registro se referencia mediante su código único de Itemplan (formato `AA-NNNNNNNNNN`), inmutable a lo largo de todo el ciclo de vida.
* **`RN-FIJ-002` (Filtro en Cascada Proyecto-Subproyecto):** La lista de subproyectos en cabecera se filtra dinámicamente según el proyecto seleccionado, garantizando integridad presupuestal.
* **`RN-FIJ-004` (Excepción de Reembolso Preferencial - Salvo Conducto):** Permite a jefaturas autorizadas activar una dispensa temporal (`flg_exception_reembolso = 1`) en `planobra` para agilizar liquidaciones de gastos sin bloqueo de comprobantes.
* **`RN-FIJ-005` (Validación de Contrato Paquetizado):** Antes de permitir operaciones de gestión profunda, el sistema valida la pertenencia de la obra a contratos paquetizados (`isContratoPaquetizadoItemPlan`).
* **`RN-FIJ-006` (Sincronización de Tramas SIROPE):** La consulta sincroniza en segundo plano las tramas técnicas (`AC`, `COAX`, `FO`) con el orquestador externo antes de computar el estado operativo final.
* **`RN-FIJ-008` (Consolidación Jerárquica Itemplan Madre - Hijos):** Al filtrar por un Itemplan Madre, la grilla despliega y consolida todas las obras hijas vinculadas a dicho cluster.
* **`RN-FIJ-009` (Herencia y Trazabilidad de Clonación):** Toda obra clonada exhibe la bandera `CLON = SI` y su vínculo inmutable al `IP CLON` original.
* **`RN-FIJ-010` (Hitos Secuenciales de Planta Externa y Liquidación):** Evalúa el pase a `TERMINADO` al verificar la liquidación técnica de licencias y diseño ejecutado.
* **`RN-FIJ-011` (Restricción de Cancelación por Órdenes de Compra Activas):** No se permite solicitar la cancelación ni el truncado de una obra si registra solicitudes de OC de creación o edición pendientes de atención en SAP (`countSolPdt > 0`).
* **`RN-FIJ-012` (Regla de Parada de Reloj y Congelamiento de SLA):** La activación de paradas de reloj suspende temporalmente el cómputo de días del SLA operativo.
* **`RN-FIJ-020` (Emisión y Descarga de Acta de Certificación):** Únicamente las obras con Orden de Compra en estado atendido y certificación completada habilitan la descarga del Acta Oficial en PDF.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo maestro se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio, Auditoría de Itemplans y Orquestación Operativa de Obras [HU-FIJ-022]
* **Propósito Operativo:** Proveer una plataforma unificada para la búsqueda multicriterio, inspección integral y gobierno operacional de expedientes de obra de Red Fija (Planta Externa e Interna), renderizando la grilla interactiva de 14 columnas canónicas, alertando visualmente obras paralizadas y canalizando el desencadenamiento transaccional hacia los 8 subprocesos operativos anexos mediante el menú de acciones por fila.
* **Criterios de Entrada:** Usuario autenticado con rol Gestor de Obra o Analista de Operaciones con Permiso DB `201`. Selección de parámetros de filtro en cabecera (Itemplan, Proyecto, Subproyecto, Central/Nodo, Zonal, Estado de Obra, Fase presupuestal, Tipo de Planta, Itemplan Madre e Itemplan Clon).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Filtrado Multicriterio, Validación Paquetizada y Grilla Canónica (`/pqt_getDataTableItem` [POST]`):** Aplica filtros cruzados sobre la tabla `planobra`. Valida contrato paquetizado (`isContratoPaquetizadoItemPlan`). Cruza con `Servicio de Integración SIROPE (consulta de filtros WS)` para sincronizar estados de órdenes de trabajo. Construye la grilla `#data-table` de 14 columnas canónicas, resaltando en amarillo (`#FDF96D`) aquellas obras que registren paralizaciones activas (`flg_paralizado = 1`). Provee exportación a CSV limitada a 10,000 registros (`MSG-FIJ-022C`).
  - **Eje 2: Orquestación de Subprocesos Operativos y Enlace de Subflujos:** Desde la columna `ACCIÓN` de la grilla, orquesta y transfiere el contexto operativo hacia los siguientes 8 subprocesos detallados en la carpeta anexa:
    1. **Detener, Cancelar y Truncar Obra:** Despliega modal adaptativo (`abrirModalDetener`) para suspender (pausa temporal con `estado_ant_suspendido`), cancelar (anulación definitiva previa validación de no existencia de OC pendiente `MSG-FIJ-022D`) o truncar (cierre por impedimento insuperable con `trunco_situacion`). Especificación completa en: [`subflujo_01_detener_cancelar_truncar_obra.md`](./consulta_obras_itemplan/subflujo_01_detener_cancelar_truncar_obra.md).
    2. **Análisis Económico y Costos PO/MO:** Despliega modal de inspección (`openModalMontosEdit`) para auditar y ajustar valorizaciones de Mano de Obra y Materiales, verificando paradas de reloj o solicitudes de exceso activas. Especificación completa en: [`subflujo_02_analisis_economico_y_costos.md`](./consulta_obras_itemplan/subflujo_02_analisis_economico_y_costos.md).
    3. **Evidencias Fotográficas en AWS S3:** Inspecciona y descarga paquetes ZIP de fotografías de despliegue cargadas en buckets de almacenamiento AWS S3 mediante URL firmadas seguras. Especificación completa en: [`subflujo_03_evidencia_fotografica_aws.md`](./consulta_obras_itemplan/subflujo_03_evidencia_fotografica_aws.md).
    4. **Trazabilidad de Movimientos y Log OC SAP:** Despliega historial completo de transiciones de estado de obra (`mostrarLog` -> 7 pestañas HTML) y bitácora de solicitudes de Orden de Compra (`openModalLogOc` con alertas de quiebre en rojo). Especificación completa en: [`subflujo_04_trazabilidad_log_movimientos_y_oc.md`](./consulta_obras_itemplan/subflujo_04_trazabilidad_log_movimientos_y_oc.md).
    5. **Parada de Reloj y Suspensión de SLA:** Parametriza causales de congelamiento de plazos de atención y reanudación operativa de tiempos contractuales. Especificación completa en: [`subflujo_05_parada_reloj_y_suspension_sla.md`](./consulta_obras_itemplan/subflujo_05_parada_reloj_y_suspension_sla.md).
    6. **Clonación y Replicación Técnica:** Permite la duplicación de obras certificadas generando nuevos expedientes hijos vinculados inmutablemente al Itemplan origen (`IP CLON`). Especificación completa en: [`subflujo_06_clonacion_y_replicacion_itemplan.md`](./consulta_obras_itemplan/subflujo_06_clonacion_y_replicacion_itemplan.md).
    7. **Gestión Ambiental EIA y Licencias:** Registra compromisos ambientales IGA, resoluciones y comprobantes de pago de licencias municipales. Especificación completa en: [`subflujo_07_gestion_eia_ambiental_y_licencias.md`](./consulta_obras_itemplan/subflujo_07_gestion_eia_ambiental_y_licencias.md).
    8. **Salvo Conducto y Reembolso:** Emite autorizaciones excepcionales para la tramitación de reembolsos preferenciales persistiendo `flg_exception_reembolso = 1` en `planobra`. Especificación completa en: [`subflujo_08_salvo_conducto_reembolso.md`](./consulta_obras_itemplan/subflujo_08_salvo_conducto_reembolso.md).
  - **Eje 3: Navegación Profunda y Gestión Centralizada de Obra:** Provee navegación directa mediante el clic en el Itemplan hacia la Consola Unificada de Detalle de Obra (`/pqt_gestionarObra`), permitiendo inspeccionar estaciones técnicas (`FO`, `COAXIAL`, `DC`, `UM`, `LICENCIA`), tarjetas `MAT_*` y `MO_*`, y submodales de información de PO (Detalle PO, Log PO, Vale Reserva, Partidas y Presupuesto).
* **Resultado y Efecto de Negocio:** Visibilidad de 360 grados del estado de despliegue de infraestructura, reducción de cuellos de botella en OCs y expedientes, y orquestación controlada de todas las acciones operativas del ciclo de vida de la obra.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `filtrarTabla()`, `detenerItemplan()`, `reanudarItemplan()`, `openModalMontosEdit()`, `actualizarCostosObraUnitario()`, `abrirEvidenciaFotos()`, `mostrarLogItemPlanConsulta()`, `openModalLogOc()`, `crearClonesByItemplan()`, `registrarEntidadInstrumentoAmbiental()`, `registrarComproEntidadAmbiental()` y `salvoConductoReembolso()` en `controllers/cf_pqt_plan_obra/C_consulta.php`, vista `views/vf_pqt_plan_obra/v_consulta.php`, y modelos `models/mf_pqt_plan_obra/m_pqt_consulta.php`, `models/mf_pqt_plan_obra/m_pqt_planobra.php`, `models/mf_pqt_plan_obra/m_pqt_instrumento_ambiental.php` y `models/mf_utils/m_utils.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola Unificada Detalle de Obra (`/pqt_gestionarObra`):** Consume la selección del Itemplan para abrir el desglose de estaciones y POs.
2. **Liquidación y Certificación de Obra (`/liquiMasivaPqt`):** Valida que la obra no registre paralizaciones ni paradas de reloj activas antes de certificar.
3. **Módulo de Gestión de Obra Pública (`/gestionOP`):** Redirecciona expedientes con afectación municipal a la bandeja especializada de obra pública.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Consulta Exitosa con Filtros Multicriterio y Obra Paralizada
* **Dado que** un Gestor de Obra con Permiso DB `201` accede a `/pqt_consulta` y selecciona el Proyecto `"OPEX DESPLIEGUE"` y Subproyecto `"RUTA APAGADO COBRE - 26"`,
* **Cuando** hace clic en el botón `"CONSULTAR"`,
* **Entonces** el sistema consulta la base de datos, valida la condición de paquetizado, sincroniza tramas SIROPE, renderiza la grilla de 14 columnas canónicas, y si una de las obras registra paralización activa, resalta la fila en color amarillo (`#FDF96D`) habilitando el menú de acciones.

#### Escenario 2: Bloqueo de Cancelación por Solicitud de Orden de Compra Pendiente
* **Dado que** el operador selecciona la acción `"Cancelar"` para un Itemplan que registra una solicitud de creación o edición de OC pendiente en SAP (`countSolPdt > 0`),
* **Cuando** intenta confirmar la cancelación en el modal `#modalDetenerPlanObra`,
* **Entonces** el sistema cancela la operación, ejecuta un ROLLBACK y emite el mensaje literal: `"No se puede Solicitar la Cancelación del IP. Actualmente se tiene una solicitud de OC Pendiente de Atención."`.

#### Escenario 3: Exportación Masiva a Formato CSV Conforme
* **Dado que** la consulta retorna un lote de 450 obras filtradas,
* **Cuando** el usuario pulsa en `"EXPORTAR CSV"`,
* **Entonces** el sistema genera y descarga de inmediato el archivo `exportar_itemplan.csv` con la estructura completa de campos y notifica `"La exportación del reporte de Itemplan se ha generado correctamente."`.

#### Escenario 4: Desencadenamiento Correcto de Subflujo Anexo (Análisis Económico)
* **Dado que** el usuario hace clic en el icono de `"Análisis Económico"` para una obra en estado `"En Obra"`,
* **Cuando** se valida que no registra solicitudes de exceso ni paradas de reloj activas,
* **Entonces** el sistema abre el modal `#modalMontosEdit` cargando el desglose de partidas de Mano de Obra y Materiales para su ajuste según lo establecido en `subflujo_02_analisis_economico_y_costos.md`.

#### Escenario 5: Otorgamiento de Salvo Conducto de Reembolso
* **Dado que** el usuario pulsa el icono de salvo conducto (`exceptionReembolso`) para una obra que requiere liquidación preferencial,
* **Cuando** confirma la operación en el diálogo SweetAlert y el backend valida la sesión,
* **Entonces** el sistema ejecuta una transacción que actualiza `planobra.flg_exception_reembolso = 1`, confirma el mensaje `"Se actualizó el itemplan correctamente!!"` y refresca la fila en la grilla sin recargar la pantalla.
