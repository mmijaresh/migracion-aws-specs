---
flow_id: "FL-FIJ-RT-GETREGISTRARITEMOIM"
name: "Flujo Oficial de Registro Individual de Itemplan O&M (OIM) y No Zonal"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
parent_flow: "FL-FIJ-PQT-GESTIONAR-OBRA"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-016"
    - "HU-FIJ-017"
    - "HU-FIJ-018"
    - "HU-FIJ-019"
    - "HU-FIJ-020"
    - "HU-FIJ-021"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/getRegistrarItemOim"
  permission_db_id: 405
  controller: "cf_plan_obra/C_registro_oim"
  trace_file: "00_codigo_fuente/docs/code_docs/fija/traces/trace_getRegistrarItemOim.md"
  rag_collection: "code_docs_fija"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-006"
  - "RN-FIJ-001"
  - "RN-FIJ-034"
  - "RN-FIJ-035"
  - "RN-FIJ-039"
  - "RN-FIJ-040"
  - "RN-FIJ-041"
  - "RN-FIJ-042"
  - "RN-FIJ-043"
  - "RN-FIJ-044"
  - "RN-FIJ-045"
---

# Flujo Oficial de Registro Individual de Itemplan O&M (OIM) y No Zonal (`/getRegistrarItemOim`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETREGISTRARITEMOIM`  
> **Flujo Orquestador Padre:** [`FL-FIJ-PQT-GESTIONAR-OBRA`](./pqt_gestionar_obra.md)  
> **Dominio de Negocio:** `fija` (Red Fija - Operaciones y Mantenimiento) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend Resuelto:** `cf_plan_obra/C_registro_oim.php`  
> **Permiso DB:** `Permiso DB 405: "Registro Itemplan O&M"` (Módulo: `2 - Red Fija`, Menú Padre: `237 - Gestion Integral`). Perfiles autorizados: `GESTOR DE OBRA`, `JEFE DE OBRA EECC`, `VALIDADOR PQT`, `GESTOR VR`, `OYM_CENTROLIMA_GESTOR`, `OYM_NORORIENTE_GESTOR`, `PLANACCESOS_TRANSPORTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `ADMINISTRADOR`  
> **Ruta Endpoint:** `/getRegistrarItemOim`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-016`, `HU-FIJ-017`, `HU-FIJ-018`, `HU-FIJ-019`, `HU-FIJ-020`, `HU-FIJ-021`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-GLO-006`, `RN-FIJ-001`, `RN-FIJ-034`, `RN-FIJ-035`, `RN-FIJ-039`, `RN-FIJ-040`, `RN-FIJ-041`, `RN-FIJ-042`, `RN-FIJ-043`, `RN-FIJ-044`, `RN-FIJ-045`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y gobierna el alta operativa e inyección transaccional de expedientes de obra bajo la modalidad de **Operaciones y Mantenimiento (O&M / OIM)** y **No Zonal**, permitiendo a los gestores de planta externa registrar incidencias, reposiciones de emergencia, canalizaciones por daño de terceros y mantenimientos rutinarios de infraestructura de red fija en la consola `/getRegistrarItemOim`.

El flujo orquesta de forma desatendida la validación del Kill-Switch de mantenimiento (`RN-FIJ-034`), el control de acceso estricto mediante Permiso DB 405 (`RN-FIJ-039`), la restricción institucional a Gerencias autorizadas de mantenimiento (Planta Externa PEX, STC Lima y Mantenimiento de Acceso), la doble modalidad de asignación de contratistas (restringida a jurisdicción territorial o liberada a nivel nacional en modalidad No Zonal, `RN-FIJ-040` / `RN-FIJ-045`), la geolocalización dentro del territorio nacional (`RN-FIJ-035`), la clasificación por tipología de proyecto con exigencia de expediente PDF para Proyectos Especiales (`RN-FIJ-041` / `RN-GLO-006`), el salto inmediato a estado `EN OBRA` ante emergencias con pase automático (`RN-FIJ-042`), la verificación del umbral financiero de emisión de órdenes de compra (> S/ 30.00, `RN-FIJ-043`) y la tolerancia a quiebres presupuestales en SAP sin abortar la creación de la obra (`RN-FIJ-044`).

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor O&M / Averías (GESTOR DE OBRA) | Validador O&M / PQT (VALIDADOR PQT) | Jefe Contratista (JEFE DE OBRA EECC) | Administrador / Célula Quiebres (ADMINISTRADOR) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Acceso y Verificación de Permiso 405** | **A / R** | C | I | I | **S** (Valida Permiso DB 405 y Kill-Switch) |
| **2. Definición Territorial y Modalidad (Territorial / No Zonal)** | **A / R** | C | C | I | **S** (Resuelve catálogo EECC y Zonal) |
| **3. Tipificación, Coordenadas y Adjunto de Cotización** | **A / R** | C | I | I | **S** (Valida Bounding Box y PDF de Cotización) |
| **4. Evaluación de Estado y Salto a EN OBRA** | C | **A** | I | I | **S** (Ejecuta pase automático si aplica) |
| **5. Transacción de Creación e Inserción de Obra** | I | C | I | **A** | **S** (Genera correlativo Itemplan O&M) |
| **6. Umbral Presupuestal y Gestión de Quiebres SAP** | I | I | I | **A** | **S** (Aplica umbral > S/ 30 y marca quiebre si falta saldo) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** El usuario debe poseer una sesión válida y un perfil con **Permiso DB ID: 405** (`Registro Itemplan O&M`), vinculado al menú padre `237` (`Gestion Integral`), en el Módulo Paquetizado (`2`). Perfiles autorizados: `GESTOR DE OBRA`, `JEFE DE OBRA EECC`, `VALIDADOR PQT`, `GESTOR VR`, `OYM_CENTROLIMA_GESTOR`, `OYM_NORORIENTE_GESTOR`, `PLANACCESOS_TRANSPORTE_GESTOR`, `DESPLIEGUE_SOPORTE`, `ADMINISTRADOR`.
2. **Disponibilidad Operativa:** El módulo no debe encontrarse bajo bloqueo administrativo o modo de mantenimiento global (`RN-FIJ-034`).
3. **Gerencias Institucionales Habilitadas:** La selección de proyecto debe restringirse estrictamente a las gerencias autorizadas de O&M (`RN-FIJ-039`): Planta Externa (PEX), Red STC Lima y Operación de Accesos.
4. **Geocercado Nacional Válido:** Las coordenadas geográficas capturadas deben posicionarse dentro del Bounding Box de la República del Perú (`RN-FIJ-035`).

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas (SSOT Red Fija)
El flujo opera e interactúa con el Catálogo Maestro de **28 Estaciones Técnicas** del dominio Fija para la categorización técnica y asignación de partidas de obra:

| ID Estación | Denominación Oficial | Ámbito Operativo / Tipo |
|:---:|:---|:---|
| 01 | `DISEÑO` | Ingeniería y expediente de diseño técnico |
| 02 | `COAXIAL` | Red Coaxial HFC (Parámetro Amplificadores) |
| 03 | `OC COAXIAL` | Solicitud / Orden de Compra Coaxial |
| 04 | `FUENTE` | Alimentación de energía en campo |
| 05 | `FO` | Fibra Óptica (Tendido, empalmes y Trobas HFC) |
| 06 | `OC FO` | Solicitud / Orden de Compra Fibra Óptica |
| 07 | `ENERGIA` | Sistemas de fuerza y tableros de energía |
| 08 | `MULTIPAR` | Red de Cobre / Pares de abonado |
| 09 | `INST. TROBA` | Instalación de Trobadas HFC |
| 10 | `INTEGRACION TROBA` | Integración y comisión de Trobas |
| 11 | `PIN` | Planta Interna (Salas MDF / Core) |
| 12 | `PART. OPTICA` | Partidas de empalme y medición óptica |
| 13 | `UM` | Última Milla de cliente final |
| 14 | `AT. CLIENTE` | Atención técnica y acometida |
| 15 | `FO_ALIM` | Fibra Óptica Alimentadora |
| 16 | `FO_DIST` | Fibra Óptica Distribuidora |
| 17 | `ODF` | Distribuidor de Fibra Óptica (Optical Distribution Frame) |
| 18 | `RETIRO_CABLE` | Desmontaje y retiro de infraestructura en desuso |
| 19 | `RUTA FO` | Canalización y troncales de fibra óptica |
| 20 | `LICENCIA` | Gestiones municipales y permisos viales |
| 21 | `ADICIONALES_EXTRA` | Obras complementarias no estandarizadas |
| 22 | `MANTENIMIENTO` | Mantenimiento preventivo y correctivo |
| 23 | `RUTA COAX` | Canalización y tendido coaxial |
| 24 | `TRANSPORTE` | Enlaces de alta capacidad / Backhaul |
| 25 | `POSTE` | Izado y mantenimiento de posteado |
| 26 | `INFRAESTRUCTURA` | Obras civiles, cámaras y canalizaciones |
| 27 | `SIN TAPA` | Regularización de buzones sin tapa |
| 28 | `TAPA DAÑADA` | Sustitución de tapas de buzón deterioradas |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad Territorial: Registro Estándar O&M con Asignación por Jurisdicción
1. **Paso 1 (Acceso y Verificación):** El gestor accede a la ruta `/getRegistrarItemOim`. El sistema valida la sesión, el Permiso DB 405 y el estado operativo del módulo (`RN-FIJ-034`, `RN-FIJ-039`).
2. **Paso 2 (Selección de Gerencia y Territorio):** El usuario selecciona la Gerencia de mantenimiento autorizada y el Territorio macro (`#cmbTerritorio`). El sistema resuelve y restringe el combo `#selectEmpresaColab` exclusivamente a las contratistas que poseen contrato de mantenimiento vigente en dicha jurisdicción (`RN-FIJ-040`).
3. **Paso 3 (Tipificación de Obra y Geocercado):** El usuario selecciona el Proyecto (`#selectProy`), Subproyecto (`#selectSubproy`) y Central (`#selectCentral`). Ingresa las coordenadas geográficas (`#inputCoordX`, `#inputCoordY`) verificando el geocercado nacional (`RN-FIJ-035`).
4. **Paso 4 (Ingreso de Datos Operativos según Tipología):**
   - **Proyectos Especiales (Siniestros / Cortes):** Requiere adjuntar el presupuesto digitalizado en formato PDF (`#fileuploadOP`) y registrar el importe económico de mano de obra (`RN-FIJ-041`, `RN-GLO-006`).
   - **Rutas Ordinarias:** Requiere ingresar el metrado de rutas planificadas (`#inputCantRutas`).
   - **Ordinarios OPEX:** Permite registro directo de la ficha de intervención.
5. **Paso 5 (Evaluación de Estado y Transacción):** El usuario confirma el registro mediante `#btnSave`. El orquestador evalúa si el subproyecto posee pase automático (`RN-FIJ-042`). Si aplica, la obra nace en estado `PRE-DISEÑO` y transiciona de inmediato a `EN OBRA`.
6. **Paso 6 (Evaluación Financiera y Cierre):** El sistema evalúa el umbral financiero de mano de obra (`RN-FIJ-043`): si supera S/ 30.00 tramita la solicitud de orden de compra en SAP; si no hay saldo disponible, persiste la obra marcando quiebre presupuestal (`RN-FIJ-044`). Finalmente asienta la auditoría zonal y entrega el correlativo generado.

### 3.2 Modalidad No Zonal: Registro O&M con Liberación Nacional de Contratistas
1. **Paso 1 (Acceso a Modalidad No Zonal):** El gestor ingresa mediante la modalidad No Zonal (`/getRegistrarItemOim?zona=true`). El sistema despliega la vista especializada con banner informativo de asignación libre territorial (`RN-FIJ-045`).
2. **Paso 2 (Liberación de Contratistas a Nivel Nacional):** A diferencia de la modalidad territorial, el selector `#selectEmpresaColab` despliega el catálogo nacional consolidado de empresas colaboradoras homologadas, permitiendo adjudicar la obra a cualquier contratista independientemente del Territorio geográfico de la avería.
3. **Paso 3 (Validación de Parámetros y Expediente):** El usuario diligencia los datos de tipificación, coordenadas geocercadas y expediente digitalizado PDF para Proyectos Especiales bajo las mismas reglas de control.
4. **Paso 4 (Persistencia y Trazabilidad Geográfica):** Tras pulsar `#btnSave`, el sistema efectúa la creación del Itemplan, asienta la transición operativa de estados y registra en la bitácora de auditoría zonal (`M_log_zona_planobra`) la marca de obra no zonal con adjudicación libre.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor O&M / Registrador Averías"]
        start_node["🟢 Inicio: Accede a Registro Itemplan O&M"]
        act_sel_gerencia["🔽 Selección de Gerencia O&M<br/>Restringido a PEX STC Lima Planta Externa RN-FIJ-039"]
        act_sel_territorio["🗺️ Selección de Territorio Macro<br/>Resuelve EECC Mantenedora RN-FIJ-040"]
        act_tipif["📋 Selección de Proyecto y Subproyecto<br/>Determina Tipología O&M RN-FIJ-041"]
        act_adjunto_pdf["📎 Carga de Cotización PDF<br/>Obligatorio para Proyectos Especiales"]
        act_rutas["🛣️ Ingreso Cantidad de Rutas<br/>Obligatorio para Rutas Ordinarias"]
        act_submit["✅ Confirmar y Guardar Itemplan O&M"]
    end

    subgraph sub_hublean ["Actor: HubLean Core Orquestador"]
        val_permiso{"🔐 ¿Permiso 405 activo?<br/>RN-FIJ-039"}
        blk_permiso["🔴 Acceso denegado: MSG-FIJ-039"]
        val_maint{"❓ ¿Módulo en Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo Módulo: MSG-FIJ-034"]
        val_modo_no_zona{"❓ ¿Modalidad No Zonal O&M?<br/>RN-FIJ-045 / HU-FIJ-021"}
        proc_eecc_noz_full["🔓 Carga Catálogo Nacional Completo EECC<br/>Asignación Libre Territorial"]
        proc_eecc_terr["⚙️ Consulta EECC por Territorio<br/>Asignación Territorial Estricta"]
        val_tech{"❓ ¿Validación Tecnológica Coax/FO?<br/>RN-FIJ-040"}
        val_tipif_type{"❓ ¿Evalúa Tipología de Proyecto?<br/>RN-FIJ-041"}
        val_pdf_check{"❓ ¿Cotización PDF adjunta<br/>y costo MO > 0?"}
        blk_pdf["🔴 Bloqueo: MSG-FIJ-041<br/>Exige PDF y Tarifa MO"]
        val_rutas_check{"❓ ¿Cantidad Rutas > 0?"}
        blk_rutas["🔴 Bloqueo: Requiere Cantidad Rutas"]
        proc_estado_init["⚙️ Evalúa Estado Inicial RN-FIJ-042:<br/>PRE-REGISTRO o PRE-DISEÑO"]
        val_pase_auto{"❓ ¿Subproyecto con Pase Automático?"}
        proc_salto_obra["⚡ Transición Inmediata a EN OBRA<br/>Registro Log de Auditoría"]
        proc_autoadj["⚙️ Auto-adjudicación por SLA"]
        proc_commit_db["🔒 Registro de Obra en Repositorio:<br/>Correlativo YY-XXXXXXXXXX"]
        val_umbral{"❓ ¿Costo MO > S/ 30.00?<br/>RN-FIJ-043"}
        proc_skip_oc["ℹ️ Omite Emisión OC en SAP<br/>MSG-FIJ-043: Importe <= S/ 30"]
        val_saldo_sap{"❓ ¿Disponibilidad Presupuestal SAP?"}
        proc_oc_ok["✅ Solicitud OC emitida en SAP"]
        proc_quiebre_sap["⚠️ Marca Quiebre Presupuestal SAP<br/>Motivo Falta Saldo / RN-FIJ-044"]
        proc_audit_zona["📝 Registra Bitácora de Zona<br/>Auditoría de Asignación Territorial"]
        proc_ok["✅ Itemplan O&M Creado Exitosamente"]
    end

    start_node --> val_permiso
    val_permiso -->|"No"| blk_permiso
    val_permiso -->|"Sí"| val_maint
    val_maint -->|"Sí"| blk_maint
    val_maint -->|"No"| act_sel_gerencia
    act_sel_gerencia --> act_sel_territorio
    act_sel_territorio --> val_modo_no_zona
    val_modo_no_zona -->|"SÍ Modalidad No Zonal"| proc_eecc_noz_full
    val_modo_no_zona -->|"NO Asignación Territorial"| proc_eecc_terr
    proc_eecc_noz_full --> act_tipif
    proc_eecc_terr --> act_tipif
    act_tipif --> val_tech
    val_tech --> val_tipif_type
    val_tipif_type -->|"Especiales por Daños o Robos"| act_adjunto_pdf
    val_tipif_type -->|"Rutas Capex u Opex"| act_rutas
    val_tipif_type -->|"Ordinarios OPEX"| act_submit
    act_adjunto_pdf --> val_pdf_check
    val_pdf_check -->|"No"| blk_pdf
    val_pdf_check -->|"Sí"| act_submit
    act_rutas --> val_rutas_check
    val_rutas_check -->|"No"| blk_rutas
    val_rutas_check -->|"Sí"| act_submit
    act_submit --> proc_estado_init
    proc_estado_init --> val_pase_auto
    val_pase_auto -->|"Sí Pase Automático"| proc_salto_obra
    val_pase_auto -->|"No Flujo Ordinario"| proc_autoadj
    proc_salto_obra --> proc_commit_db
    proc_autoadj --> proc_commit_db
    proc_commit_db --> val_umbral
    val_umbral -->|"No Importe menor o igual a 30"| proc_skip_oc
    val_umbral -->|"Sí Supera 30 Soles"| val_saldo_sap
    val_saldo_sap -->|"Saldo Conforme"| proc_oc_ok
    val_saldo_sap -->|"Sin Saldo SAP"| proc_quiebre_sap
    proc_skip_oc --> proc_audit_zona
    proc_oc_ok --> proc_audit_zona
    proc_quiebre_sap --> proc_audit_zona
    proc_audit_zona --> proc_ok
    proc_ok --> end_ok(["🔴 Fin: Alta O&M Concluida"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor G as Gestor O&M / Registrador Averías
    participant UI as Consola Web (/getRegistrarItemOim)
    participant BE as Orquestador Backend O&M
    participant GPO as Gestor Plan Obra
    participant MUt as Gestor Utilidades y Presupuesto
    participant DB as Base de Datos Transaccional
    participant SAP as Sistema Externo SAP ERP

    G->>UI: 1. Selecciona Gerencia, Territorio y Subproyecto O&M
    UI->>BE: 2. Consulta contratistas disponibles por Territorio o Modo No Zonal
    BE->>MUt: 3. Recuperar catálogo de EECCs homologadas
    MUt->>DB: 4. Consultar empresacolab según jurisdicción
    DB-->>MUt: 5. Retorna contratistas habilitadas
    MUt-->>BE: 6. Lista de contratistas autorizadas
    BE-->>UI: 7. Carga selector de contratistas en pantalla

    G->>UI: 8. Diligencia formulario, coordenadas y adjunto PDF (#fileuploadOP)
    G->>UI: 9. Pulsa botón Guardar Itemplan (#btnSave)
    UI->>BE: 10. Transmite solicitud de creación de obra O&M
    BE->>BE: 11. Valida Permiso 405, Kill-Switch y Bounding Box Perú
    BE->>GPO: 12. Insertar nuevo expediente de obra
    GPO->>DB: 13. Persistir registro en planobra y correlativo
    DB-->>GPO: 14. Confirmación de inserción y código Itemplan
    
    alt Subproyecto con Pase Automático a EN OBRA
        BE->>GPO: 15. Ejecutar transición inmediata a EN OBRA
        GPO->>DB: 16. Actualizar estado y registrar bitácora de auditoría
    end

    alt Costo Mano de Obra supera S/ 30.00
        BE->>SAP: 17. Solicitar emisión de Orden de Compra en SAP
        alt Sin Saldo Presupuestal en SAP
            SAP-->>BE: 18. Respuesta de saldo insuficiente
            BE->>GPO: 19. Marcar obra con Quiebre Presupuestal (idMotivoQuiebre=85)
            GPO->>DB: 20. Actualizar registro sin revertir la obra
        else Saldo Presupuestal Disponible
            SAP-->>BE: 21. Confirmación de reserva de compra
            BE->>GPO: 22. Asentar solicitud de OC emitida exitosamente
        end
    else Importe Mano de Obra menor o igual a S/ 30.00
        BE->>BE: 23. Omitir trámite de OC en SAP por umbral micro-financiero
    end

    BE->>DB: 24. Registrar trazabilidad geográfica en log_zona_planobra
    BE-->>UI: 25. Responder confirmación con Itemplan generado (MSG-FIJ-001)
    UI-->>G: 26. Desplegar modal de éxito con número de obra
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#formAddPlanobra` | Formulario Contenedor | Consola de Registro | Contenedor principal que encapsula los campos de entrada y controles de validación. |
| `#cmbTerritorio` | Selector Desplegable | Catálogo de Territorios | Determina la jurisdicción geográfica y filtra las EECCs habilitadas en modalidad territorial. |
| `#selectProy` | Selector Desplegable | Catálogo de Proyectos O&M | Restringe los proyectos a las gerencias autorizadas de mantenimiento (`RN-FIJ-039`). |
| `#selectSubproy` | Selector Desplegable | Catálogo de Subproyectos | Define la tipología constructiva (Especiales, Rutas, Ordinarios) y el pase automático. |
| `#selectCentral` | Selector Desplegable | Catálogo de Centrales MDF | Asocia la central técnica o nodo de referencia para la infraestructura intervenida. |
| `#selectEmpresaColab` | Selector Desplegable | `empresacolab` | Contratista ejecutante: filtrada por Territorio en estándar o libre a nivel nacional en No Zonal. |
| `#inputCoordX` | Campo Numérico / Coordenada | Longitud Decimal WGS84 | Longitud del punto de intervención; validado dentro del geocercado del Perú (`RN-FIJ-035`). |
| `#inputCoordY` | Campo Numérico / Coordenada | Latitud Decimal WGS84 | Latitud del punto de intervención; validado dentro del geocercado del Perú (`RN-FIJ-035`). |
| `#fileuploadOP` | File Input (`.pdf`) | Expediente Digitalizado | Adjunto de cotización económica obligatorio para Proyectos Especiales (`RN-FIJ-041`). |
| `#inputCantRutas` | Campo Numérico | Metrado Entero | Cantidad de rutas o tramos intervenidos; obligatorio en tipología Rutas Ordinarias. |
| `#btnSave` | Botón Acción (Submit) | Endpoint `/pqt_addPlanobraOYM` | Dispara el análisis, validaciones de negocio, persistencia de obra y gestión de OC en SAP. |
| `#textMensaje` | Alert / Notificación | Mensajería de Interfaz | Despliega avisos de advertencia, bloqueo por mantenimiento o errores de formulario. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Módulo en mantenimiento** | `MSG-FIJ-034` | `MODULE_MAINTENANCE_LOCKED` | Administración / Operaciones | Bloqueo preventivo de consola | Módulo en Mantenimiento temporal por actualización de sistema |
| **Permiso RBAC insuficiente** | `MSG-FIJ-039` | `PERMISSION_DENIED_405` | Seguridad / Autorización | Denegación de acceso | Acceso denegado: no cuenta con el Permiso 405 para Registro Itemplan O&M |
| **Territorio sin contrata activa** | `MSG-FIJ-040` | `NO_EECC_FOR_TERRITORY` | Gestión Territorial de Contratistas | Advertencia en formulario | No existen contratistas con contrato vigente para el territorio seleccionado |
| **Falta cotización PDF en Especiales** | `MSG-FIJ-041` | `MISSING_QUOTE_PDF` | Control Operativo O&M | Bloqueo de confirmación | Debe adjuntar el documento de cotización en formato PDF para proyectos especiales |
| **Coordenadas fuera de geocerca** | `MSG-FIJ-035` | `COORDINATES_OUT_OF_BOUNDS` | Calidad de Datos Geográficos | Rechazo de validación | Las coordenadas ingresadas se encuentran fuera del territorio nacional de Perú |
| **Omisión de OC por micro-umbral** | `MSG-FIJ-043` | `SKIPPED_OC_UNDER_THRESHOLD` | Finanzas / Presupuesto | Informativo sin aborto | El costo de mano de obra es menor o igual a S/ 30.00; se omite generación de OC en SAP |
| **Insuficiencia de saldo SAP** | `MSG-FIJ-044` | `SAP_BUDGET_EXHAUSTED` | Control Presupuestal SAP | Marca de quiebre presupuestal | Falta de presupuesto en SAP; obra registrada exitosamente con marca de quiebre |
| **Registro de obra exitoso** | `MSG-FIJ-001` | `ITEMPLAN_REGISTERED_OK` | Operaciones Fija | Confirmación en modal | Se ha registrado satisfactoriamente el Itemplan O&M en el sistema |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Auditoría Transaccional Obligatoria):** Todo proceso de mutación y creación de obras debe registrar traza inmutable en bitácora de auditoría.
* **`RN-GLO-002` (Control de Sesión y Autenticación Activa):** Requiere sesión activa y comprobación de permisos RBAC en token de acceso.
* **`RN-GLO-006` (Gestión Obligatoria de Archivos Adjuntos):** Exige almacenamiento y verificación de integridad de expedientes digitalizados en PDF.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Consistencia del código correlativo y reglas de no colisión en `planobra`.
* **`RN-FIJ-034` (Modo Mantenimiento Transaccional del Módulo de Registro):** Interceptor de bloqueo preventivo por mantenimiento de base de datos o corte de servicios.
* **`RN-FIJ-035` (Geocercado Bounding Box Perú para Coordenadas Geográficas):** Coordenadas geográficas dentro de latitud `-18.350000` a `-0.038000`.
* **`RN-FIJ-039` (Restricción Exclusiva de Gerencias Institucionales O&M y Permiso 405):** Permiso DB 405 y restricción de selector a Gerencias de mantenimiento autorizadas.
* **`RN-FIJ-040` (Asignación y Adjudicación de Contratista por Territorio Macro):** Resuelve y filtra la contratista a partir de los contratos marco vigentes en el Territorio macro.
* **`RN-FIJ-041` (Motor de Tipificación Operativa O&M y Reglas de Cotización):** Clasificación en Especiales, Rutas y Ordinarios OPEX con reglas específicas de cotización y PDF.
* **`RN-FIJ-042` (Máquina de Estados O&M y Pase Automático Desatendido a EN OBRA):** Salto inmediato a estado `EN OBRA` ante emergencias sin paradas administrativas.
* **`RN-FIJ-043` (Umbral Mínimo Financiero de Emisión de Orden de Compra > S/ 30.00):** Tramitación de solicitud de compra en SAP únicamente si el importe supera S/ 30.00.
* **`RN-FIJ-044` (Control de Quiebre Presupuestal SAP sin Aborto Transaccional):** Resiliencia transaccional con asignación de marca de quiebre (`idMotivoQuiebre = 85`) si SAP no dispone de saldo.
* **`RN-FIJ-045` (Asignación Territorial de EECC y Excepción Libre en Modalidad No Zonal):** Desbloqueo del catálogo nacional completo de EECCs en modalidad No Zonal.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Control de Acceso RBAC, Filtro de Gerencias y Verificación de Mantenimiento (`HU-FIJ-016`)
* **Propósito Operativo:** Garantizar la seguridad perimetral de la consola `/getRegistrarItemOim`, verificando la autenticación del usuario, la vigencia del Permiso DB 405, el estado del Kill-Switch de mantenimiento (`RN-FIJ-034`) y restringiendo la selección de proyectos exclusivamente a las gerencias institucionales autorizadas de Planta Externa y Mantenimiento (`RN-FIJ-039`).
* **Criterios de Entrada:** Solicitud HTTP de ingreso a la consola con credenciales activas del usuario (`GESTOR DE OBRA`, `VALIDADOR PQT`, `ADMINISTRADOR`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Sesión y Permiso DB 405:** Evalúa la sesión activa y comprueba que el perfil contenga el Permiso 405; de lo contrario aborta con `MSG-FIJ-039`.
  - **Eje 2: Evaluación de Kill-Switch de Mantenimiento:** Consulta la bandera de mantenimiento operativo del módulo; si está encendida bloquea el acceso con `MSG-FIJ-034`.
  - **Eje 3: Restricción Institucional de Gerencias:** Filtra el catálogo de proyectos desplegando únicamente los asociados a Planta Externa (PEX), Red STC Lima y Operación de Accesos.
* **Resultado y Efecto de Negocio:** Protección de la integridad del sistema impidiendo accesos indebidos o registros de proyectos ajenos al ámbito de mantenimiento.
* 📌 *Traza Legacy de Verificación:* Métodos `isBloqueadoRegistroIp()` y `getRouteMaint()` en `M_MaintMode.php`, `getProyectoByGerencia()` en `M_proyecto.php` y `index()` en `C_registro_oim.php`.

#### Capacidad 2: Selección Territorial y Resolución de Contratistas por Jurisdicción (`HU-FIJ-017`)
* **Propósito Operativo:** Administrar la resolución geográfica del Territorio macro (`#cmbTerritorio`) para filtrar y asignar automáticamente las Empresas Colaboradoras (EECC) que cuentan con contrato marco de mantenimiento activo en dicha jurisdicción (`RN-FIJ-040`), validando la tecnología de red aplicable (Coaxial HFC o Fibra Óptica).
* **Criterios de Entrada:** Selección interactiva del combo de Territorio en la consola de registro territorial.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta de Contratistas por Territorio:** Invoca la recuperación de contratistas asociadas al identificador territorial seleccionado.
  - **Eje 2: Homologación Tecnológica:** Verifica la presencia de estaciones Coax/FO en el subproyecto para limitar las actividades asignables.
  - **Eje 3: Carga Dinámica de Opciones:** Actualiza el control `#selectEmpresaColab` con la nómina de empresas autorizadas; si no existen arroja advertencia `MSG-FIJ-040`.
* **Resultado y Efecto de Negocio:** Eliminación de errores en asignación de contratistas garantizando el cumplimiento de contratos marco territoriales.
* 📌 *Traza Legacy de Verificación:* Método `getEmpresaColabByTerritorio()` en `C_registro_oim.php` y consultas en `m_utils.php`.

#### Capacidad 3: Motor de Tipificación O&M, Geocercado y Carga de Cotización PDF (`HU-FIJ-018`)
* **Propósito Operativo:** Categorizar la intervención de obra en sus tres tipologías de negocio (Proyectos Especiales, Rutas Ordinarias y Ordinarios OPEX, `RN-FIJ-041`), validando que las coordenadas ingresadas cumplan el geocercado de Perú (`RN-FIJ-035`) y exigiendo la carga de la cotización digitalizada PDF para intervenciones de emergencia por daño o siniestro (`RN-GLO-006`).
* **Criterios de Entrada:** Formulario con datos de proyecto, subproyecto, coordenadas (`#inputCoordX`, `#inputCoordY`) y archivo adjunto (`#fileuploadOP`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Geocercado Nacional:** Comprueba que la latitud y longitud se sitúen dentro del Bounding Box de Perú; si no cumple genera `MSG-FIJ-035`.
  - **Eje 2: Clasificación por Tipología Operativa:** Evalúa si el subproyecto corresponde a Especiales (siniestros/cortes), Rutas (metrado de tramos) u Ordinarios OPEX.
  - **Eje 3: Validación Estricta de PDF:** Si es Proyecto Especial, verifica que se adjunte archivo PDF con costo de mano de obra mayor a cero; ante ausencia bloquea con `MSG-FIJ-041`.
* **Resultado y Efecto de Negocio:** Captura fidedigna de información técnica y financiera del siniestro, respaldando legalmente la inversión de reparación.
* 📌 *Traza Legacy de Verificación:* Validación en frontend y método `registroItemplanOiM()` en `C_registro_oim.php`.

#### Capacidad 4: Máquina de Estados O&M con Salto Desatendido a EN OBRA (`HU-FIJ-019`)
* **Propósito Operativo:** Automatizar el ciclo de vida del Itemplan para obras de mantenimiento urgente, evaluando la bandera de pase automático del subproyecto (`RN-FIJ-042`) para ejecutar una transición desatendida e inmediata desde `PRE-DISEÑO` hacia `EN OBRA` dentro de la misma transacción atómica.
* **Criterios de Entrada:** Solicitud de confirmación de registro de obra validada técnicamente.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Creación Inicial de Obra:** Genera el correlativo anual de Itemplan y persiste los datos generales en `planobra`.
  - **Eje 2: Evaluación de Bandera de Pase Automático:** Comprueba la configuración del subproyecto para determinar si califica para salto directo a ejecución.
  - **Eje 3: Transición Inmediata y Auditoría:** Actualiza el estado a `EN OBRA`, genera la estación técnica inicial y escribe la bitácora transaccional inmutable.
* **Resultado y Efecto de Negocio:** Habilitación inmediata de trabajos de campo para restituir averías masivas sin esperar aprobaciones burocráticas en escritorio.
* 📌 *Traza Legacy de Verificación:* Métodos `hasAutoPlanEnObra()` y `crearOCByMontoPqt()` en `C_registro_oim.php` y `m_utils.php`.

#### Capacidad 5: Validación de Umbral Financiero, Gestión de Quiebres SAP y Auditoría Zonal (`HU-FIJ-020`)
* **Propósito Operativo:** Gobernar la emisión de solicitudes de compra en el ERP SAP aplicando la regla del umbral mínimo económico (> S/ 30.00, `RN-FIJ-043`), gestionando de forma resiliente la indisponibilidad de saldo presupuestal mediante marcas de quiebre (`RN-FIJ-044`) y registrando la auditoría de asignación territorial en bitácora.
* **Criterios de Entrada:** Obra O&M registrada con importe de Mano de Obra liquidado.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Evaluación de Umbral Micro-financiero:** Si el monto de Mano de Obra es menor o igual a S/ 30.00, omite la llamada a SAP y notifica `MSG-FIJ-043`.
  - **Eje 2: Integración SAP y Detección de Quiebres:** Si supera S/ 30.00, tramita la solicitud de compra; si SAP reporta falta de saldo, persiste la obra asignando `idMotivoQuiebre = 85` sin abortar (`MSG-FIJ-044`).
  - **Eje 3: Registro de Auditoría Zonal:** Asienta la traza inmutable de asignación territorial en `M_log_zona_planobra`.
* **Resultado y Efecto de Negocio:** Evita la saturación del ERP corporativo con compras ínfimas y garantiza que la reparación no se paralice por falta temporal de saldo contable.
* 📌 *Traza Legacy de Verificación:* Bloque transaccional de creación de OC en `C_registro_oim.php` y modelo `M_log_zona_planobra.php`.

#### Capacidad 6: Registro de Itemplan O&M en Modalidad No Zonal con Asignación Libre Nacional (`HU-FIJ-021`)
* **Propósito Operativo:** Proveer la consola flexible `/getRegistrarItemOim?zona=true` para liberar el selector de contratistas a nivel nacional (`RN-FIJ-045`), permitiendo a los administradores adjudicar intervenciones O&M a cualquier empresa colaboradora homologada del país ante emergencias regionales o saturación operativa de la contrata zonal.
* **Criterios de Entrada:** Acceso a la ruta No Zonal con parámetro de modo libre activo.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Liberación de Catálogo de Contratistas:** Carga el catálogo nacional consolidado de empresas colaboradoras sin filtro territorial restrictivo.
  - **Eje 2: Homologación de Parámetros Operativos:** Aplica estrictamente las validaciones de Permiso 405, tipificación, PDF y pase automático.
  - **Eje 3: Bitácora de Excepción No Zonal:** Registra en la bitácora de auditoría zonal la marca de asignación territorial libre (`isZona = 1`).
* **Resultado y Efecto de Negocio:** Máxima flexibilidad operacional ante desastres o saturación de contratas locales, preservando la trazabilidad de auditoría.
* 📌 *Traza Legacy de Verificación:* Método `indexIpNoZona()` en `C_registro_oim.php`, vista `v_registro_no_zona.php` y registro en `M_log_zona_planobra.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Gestión de Órdenes de Trabajo SIOM (`/bandejaValidadosSiom`):** Las obras en estado `EN OBRA` generan inmediatamente tareas de campo para las cuadrillas de la EECC.
2. **Célula de Gestión de Quiebres (`/bandejaQuiebres`):** Los expedientes marcados con motivo de quiebre 85 ingresan a la bandeja de reasignación presupuestal.
3. **Módulo de Liquidación y Certificación (`/preliquidacion`):** Al concluir las labores de reparación, las partidas liquidadas se cruzan contra el presupuesto inicial.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso de Obra Ordinaria O&M con Salto a EN OBRA (Happy Path)
* **Dado que** un Gestor O&M (`GESTOR DE OBRA`) con Permiso DB `405` accede a `/getRegistrarItemOim`,
* **Cuando** selecciona la Gerencia PEX, el Territorio Centro, una EECC habilitada y un subproyecto con bandera de pase automático y costo de Mano de Obra de S/ 1,500.00 con saldo en SAP,
* **Entonces** el sistema valida las coordenadas en Perú, genera el código Itemplan, transiciona desatendidamente la obra a `EN OBRA`, genera la solicitud de OC en SAP y despliega el mensaje de confirmación `MSG-FIJ-001`.

#### Escenario 2: Bloqueo por Ausencia de Cotización PDF en Proyectos Especiales
* **Dado que** el gestor selecciona un subproyecto tipificado como Proyecto Especial (Siniestro o Rotura de Cable),
* **Cuando** intenta guardar la obra sin adjuntar el expediente de cotización digitalizado en formato PDF (`#fileuploadOP`),
* **Entonces** el sistema interrumpe el registro, resalta el campo de adjunto y notifica en pantalla la advertencia `MSG-FIJ-041`.

#### Escenario 3: Resiliencia ante Quiebre Presupuestal en SAP
* **Dado que** una obra O&M con costo superior a S/ 30.00 se intenta crear pero la bolsa PEP en SAP no cuenta con disponibilidad presupuestal,
* **Cuando** el orquestador backend procesa la respuesta del ERP externo,
* **Entonces** el sistema persiste exitosamente el Itemplan en base de datos, asigna la marca de Quiebre Presupuestal (`idMotivoQuiebre = 85`), registra la bitácora de auditoría y notifica al usuario `MSG-FIJ-044` informando que la obra fue creada pero requiere destrabe de presupuesto.

#### Escenario 4: Adjudicación Libre en Modalidad No Zonal
* **Dado que** un gestor requiere adjudicar una reparación urgente en Lima a una contratista de otra región por saturación operativa local,
* **Cuando** accede a `/getRegistrarItemOim?zona=true`,
* **Entonces** el selector de contratistas despliega la nómina nacional completa de EECCs homologadas, permitiendo confirmar el registro con asignación territorial libre y registrando la excepción en la bitácora de auditoría.
