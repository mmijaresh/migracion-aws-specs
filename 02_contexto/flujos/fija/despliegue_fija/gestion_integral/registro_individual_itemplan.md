---
flow_id: "FL-FIJ-RT-PQT-REGINDPO"
name: "Flujo Oficial de Registro Individual de Itemplan"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-011"
    - "HU-FIJ-012"
    - "HU-FIJ-013"
    - "HU-FIJ-014"
    - "HU-FIJ-015"
legacy_trace:
  route: "/pqt_regindpo"
  permission_db_id: 200
  permission_parent_id: 237
  module_id: 2
  legacy_controller: "cf_pqt_plan_obra/C_planobra"
  legacy_view: "vf_pqt_plan_obra/v_registro_individual"
  legacy_model: "mf_plan_obra/m_planobra"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-010"
  - "RN-FIJ-018"
  - "RN-FIJ-023"
  - "RN-FIJ-025"
  - "RN-FIJ-034"
  - "RN-FIJ-035"
  - "RN-FIJ-036"
  - "RN-FIJ-037"
  - "RN-FIJ-038"
---

# Flujo Oficial de Registro Individual de Itemplan (`/pqt_regindpo`)

> **Identificador del Flujo:** `FL-FIJ-RT-PQT-REGINDPO`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_planobra.php`  
> **Permiso DB:** `Permiso DB 200: "Registro Itemplan"` (Módulo Paquetizado: `2 - Red Fija`, Menú Padre: `237 - Gestión Integral`). Modalidad Zonal gobernada bajo `Permiso DB 419: "Registro Itemplan (Sin Rest. Zona)"`.  
> **Ruta:** `/pqt_regindpo`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-011`, `HU-FIJ-012`, `HU-FIJ-013`, `HU-FIJ-014`, `HU-FIJ-015`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-010`, `RN-FIJ-018`, `RN-FIJ-023`, `RN-FIJ-025`, `RN-FIJ-034`, `RN-FIJ-035`, `RN-FIJ-036`, `RN-FIJ-037`, `RN-FIJ-038`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma y especifica el flujo integral del **Alta Individual de Itemplan para Planta Externa (PEX) y Proyectos de Red Fija**, cubriendo el ciclo completo desde la validación de acceso y carga del formulario maestro, hasta la creación transaccional del Itemplan, la generación unívoca del código correlativo de 13 dígitos (`AA-NNNNNNNNNN`), la evaluación de factores de medición operativos (Rutas, Líneas DSLAM, Cotizaciones o Estándar), la activación automatizada de Posiciones de Orden (POs de Materiales y Mano de Obra) y Solicitudes de Orden de Compra (OC), y el registro de auditoría dual (bitácora principal de obra y log de clasificación modal de zona).

El flujo abarca las 8 tipologías de obra del dominio Fija (Planta Externa, Planta Interna, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios y Obra Pública), e integra formalmente la **arquitectura de doble modalidad operativa de asignación de contratista**:

- **Modalidad A (Estándar / Con Restricción Zonal - Permiso DB 419 / `HU-FIJ-011` / `HU-FIJ-013`):** Invocada mediante la consola de Registro Zonal (`/pqt_regindpo?zona=true`). El campo Empresa Colaboradora (EECC) queda inmutablemente bloqueado en modo solo lectura, determinado automáticamente por la asignación natural de la Central telefónica (MDF) seleccionada. Registra la bandera de zona activa en la auditoría del sistema.
- **Modalidad B (Flexibilidad / Sin Restricción Zonal - Permiso DB 200 / `HU-FIJ-015`):** Invocada mediante la consola de Registro No Zonal (`/pqt_regindpo`). El campo Empresa Colaboradora se habilita como un selector desplegable editable, mostrando por defecto la contrata natural sugerida pero facultando al gestor para reasignar la obra libremente a cualquier contrata homologada activa para balanceo de carga o proyectos especiales. Registra la bandera de zona inactiva en la auditoría.

### 1.2 Alcance
Aplica a los equipos de **Gestión de Red de Integratel** (Gestores de Obra, Analistas de Despliegue y Administradores de Red Fija) que requieran dar de alta un nuevo expediente técnico de obra individual en la plataforma HubLean bajo cualquiera de las dos modalidades oficiales. Involucra las plataformas **HubLean** (sistema orquestador), **Site Inventory** (catálogo de centrales y coordenadas georreferenciadas), **SAP ERP / RPA** (gestión financiera de POs y Solicitudes de OC) y la herramienta cartográfica interactiva basada en Google Maps para validación de coordenadas WGS84.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta obligatoria en Glosario SSOT: .*

#### 1.3.1 Matriz RACI por Fase Operativa (Gobernanza y Responsabilidad Transversal)
Define la distribución de responsabilidades en cada una de las 8 fases del proceso de registro (**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Fase Operativa del Registro | Gestor Integratel | Jefe Obra EECC | Gestor GETEC | Abogado Legal | Gestor Energía | HubLean (Sistema) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Fase 1: Acceso y Validaciones Previas** | **A / R** | - | - | - | - | **C** (Kill-Switch) |
| **Fase 2: Carga Catálogos Iniciales** | **R** | - | - | - | - | **A** (Auto-Carga) |
| **Fase 3: Interacción Reactiva y Factores** | **A / R** | C | - | - | - | **C** (Cascadas UI) |
| **Fase 4: Validación Cupo Pre-Envío** | **R** | I | - | - | - | **A** (Bloqueo UI) |
| **Fase 5: Validaciones Servidor y Bounding Box** | **R** | - | - | - | - | **A** (Validación Server) |
| **Fase 6: Creación Atómica y Correlativos** | **A / R** | I | - | - | - | **A** (Transacción DB) |
| **Fase 7: Automatizaciones Post-Alta (POs/OC)** | I | I | **A / R** | - | - | **A** (Kafka / SAP) |
| **Fase 8: Auditoría Dual (Log Obra/Zona)** | I | I | I | - | - | **A** (Persistencia Log) |

#### 1.3.2 Mapeo RBAC por Swimlane (Seguridad e Interfaz Target)
Sincroniza los actores de la matriz RACI con los perfiles oficiales de Red Fija:

| Swimlane Mermaid | Actor RACI | Denominación del Perfil | Rol en RACI | Scopes Target | Permiso Menú Sistema |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `sub_gestor` | Gestor Integratel | Gestor de Obra | **A / R** | `fija:itemplan:create`, `read` | `Permiso DB 200` (No Zonal) / `Permiso DB 419` (Zonal) |
| `sub_eecc` | Jefe de Obra EECC | Jefe de Obra EECC | **R / I** | `fija:itemplan:execute` | Sin acceso directo a registro |
| `sub_getec` | Gestor GETEC | Gestor GETEC | **A** | `fija:oc:manage`, `certify` | Revisión Solicitud OC |
| `sub_admin` | Administrador Sistema | Administrador | **A** | `fija:system:maintenance` | Control Kill-Switch Mantenimiento |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Perfil Activo:** Sesión válida en el sistema con perfil habilitado (`Gestor de Obra`, `Gestor de Ingeniería`, `Gestor Territorio PEX`, `Gestor Mayorista` o `Administrador`). Para la modalidad No Zonal se requiere `Permiso DB 200: "Registro Itemplan"`, y para la modalidad Zonal se requiere `Permiso DB 419: "Registro Itemplan (Sin Rest. Zona)"`.
2. **Bandera de Mantenimiento:** El sistema verifica el estado operativo global mediante `RN-FIJ-034`. Si la consola está en mantenimiento, se suspende la recepción de solicitudes.
3. **Cupos de Subproyecto Disponibles:** El subproyecto seleccionado debe contar con cuota planificada disponible en la fase presupuestal anual activa (`RN-FIJ-023`).
4. **Coordenadas Geográficas Conformes:** Las coordenadas WGS84 deben pertenecer al Bounding Box territorial oficial del Perú (`RN-FIJ-035`).

### 2.2 Catálogo Maestro de 28 Estaciones Técnicas Operativas
Conforme al catálogo maestro SSOT de Red Fija, el sistema tipifica y habilita las estaciones técnicas sobre las cuales se estructuran las Posiciones de Orden (POs), presupuestos y entregables técnicos:

| ID Estación | Denominación Oficial de Estación | Área Operativa / Tipología |
|:---:|---|:---:|
| `1` | **DISEÑO** | General / Planta Externa |
| `2` | **COAXIAL** | General / Planta Externa |
| `3` | **OC COAXIAL** | General / Planta Externa |
| `4` | **FUENTE** | General / Planta Externa |
| `5` | **FO** | General / Planta Externa |
| `6` | **OC FO** | General / Planta Externa |
| `7` | **ENERGIA** | General / Planta Externa |
| `8` | **MULTIPAR** | General / Planta Externa |
| `9` | **INST. TROBA** | General / Planta Externa |
| `10` | **INTEGRACION TROBA** | General / Planta Externa |
| `11` | **PIN** | General / Planta Externa |
| `12` | **PART. OPTICA** | General / Planta Externa |
| `13` | **UM** | General / Planta Externa |
| `14` | **AT. CLIENTE** | General / Planta Externa |
| `15` | **FO_ALIM** | FO |
| `16` | **FO_DIST** | FO |
| `17` | **ODF** | General / Planta Externa |
| `18` | **RETIRO_CABLE** | General / Planta Externa |
| `19` | **RUTA FO** | General / Planta Externa |
| `20` | **LICENCIA** | General / Planta Externa |
| `21` | **ADICIONALES_EXTRA** | General / Planta Externa |
| `22` | **MANTENIMIENTO** | General / Planta Externa |
| `23` | **RUTA COAX** | General / Planta Externa |
| `24` | **TRANSPORTE** | General / Planta Externa |
| `25` | **POSTE** | General / Planta Externa |
| `26` | **INFRAESTRUCTURA** | General / Planta Externa |
| `27` | **SIN TAPA** | General / Planta Externa |
| `28` | **TAPA DAÑADA** | General / Planta Externa |

### 2.3 Catálogo de Estados del Plan de Obra
Las obras registradas adoptan su estado inicial según las reglas del subproyecto seleccionado:

| ID Estado | Código Estado | Denominación Operativa | Criterio de Asignación en Alta |
|:---:|---|---|---|
| `1` | `PRE-DISEÑO` | Relevamiento de Ingeniería | Estado inicial para subproyectos de Planta Interna y diseño estándar. |
| `2` | `DISEÑO` | Dimensionamiento Técnico | Estado asignado tras aprobación de cotización o avance superior al 50%. |
| `3` | `EN OBRA` | Despliegue Físico en Campo | Asignado automáticamente en subproyectos de Emergencia o con pase directo activo. |
| `8` | `PRE-REGISTRO` | Ingreso Comercial / Expediente | Estado por defecto para obras que requieren cotización previa o validación económica. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad A: Registro Zonal (Restringido por Central MDF)
Invocada bajo `/pqt_regindpo?zona=true` con Permiso DB 419. Esta modalidad asegura el estricto cumplimiento del contrato marco zonal:
1. El gestor selecciona la Fase presupuestal, Proyecto elegible y Subproyecto paquetizado.
2. Ingresa o selecciona las coordenadas geográficas (Latitud y Longitud) mediante el mapa cartográfico interactivo.
3. Al seleccionar la Central telefónica (MDF), el sistema resuelve automáticamente la Zonal, Jefatura y Contrata Natural asociada.
4. El selector de Empresa Colaboradora (`selectEmpresaColab`) se bloquea inmutablemente en modo solo lectura con la contrata adjudicataria oficial.
5. El sistema calcula automáticamente la Fecha Prevista de Ejecución sumando los días de SLA del subproyecto a la Fecha de Inicio programada.
6. Al confirmar el registro, se persiste la obra y se genera la auditoría modal registrando la condición zonal activa.

### 3.2 Modalidad B: Registro No Zonal (Asignación Flexible de Contratista)
Invocada bajo `/pqt_regindpo` con Permiso DB 200. Habilita flexibilidad operativa para proyectos especiales o redistribución de carga técnica:
1. El gestor completa la selección de Fase, Proyecto, Subproyecto y Coordenadas.
2. Al seleccionar la Central MDF, el sistema propone la contrata natural por defecto pero mantiene el selector `selectEmpresaColab` como desplegable editable.
3. El gestor puede conmutar y reasignar la obra a cualquiera de las empresas colaboradoras homologadas activas a nivel nacional.
4. Al confirmar el registro, se valida el cupo y bounding box, formalizando el Itemplan y registrando la condición zonal inactiva en la bitácora de auditoría.

### 3.3 Descripción de las 8 Fases Operativas del Proceso
- **Fase 1: Acceso y Validaciones Previas:** Validación estricta de sesión y permisos (`RN-GLO-002`). Evaluación del estado de mantenimiento del módulo (`RN-FIJ-034`).
- **Fase 2: Carga del Formulario y Catálogos Iniciales:** Carga de proyectos autorizados, centrales telefónicas, empresas eléctricas y fases activas.
- **Fase 3: Interacción Reactiva y Factores de Medición:** Cascada reactiva Proyecto $
ightarrow$ Subproyecto. Evaluación dinámica del factor de medición (`RN-FIJ-036`: Rutas, Líneas, Cotizaciones o Estándar).
- **Fase 4: Evaluación de Modalidad y Manejo de Contrata:** Determinación de modo Zonal (contrata bloqueada) versus No Zonal (contrata editable).
- **Fase 5: Validación Preventiva de Cupo Pre-Envío:** Consulta de cuota planificada versus registrada para la fase activa (`RN-FIJ-023`).
- **Fase 6: Validaciones del Servidor y Bounding Box:** Verificación de cobertura geográfica dentro del territorio de Perú (`RN-FIJ-035`) y completitud de campos obligatorios.
- **Fase 7: Creación Transaccional Atómica y Generación de Código:** Generación unívoca del código de 13 dígitos (`AA-NNNNNNNNNN`), inserción atómica en base de datos y registro de auditoría dual.
- **Fase 8: Automatizaciones Post-Alta y Condiciones de Generación de Solicitud de OC:**
  - *Obras CAPEX:* Emisión automática de Posiciones de Orden de Materiales (PO MAT) y Mano de Obra (PO MO). Disparo de Solicitud de OC CAPEX únicamente si el costo total supera el umbral mínimo normativo de 30 soles (`costo_total > S/ 30.00`).
  - *Obras OPEX / Cotización:* Sincronización de cotizaciones validadas y emisión de Solicitudes de OC OPEX imputando Centro de Costos, Cuenta Contable y Área Funcional.
  - *Obra Pública:* Para Itemplan Madre se emite Solicitud de OC CAPEX exclusivamente para diseño e ingeniería (`RN-FIJ-018`); para Itemplan Hijo la Solicitud de OC física queda diferida hasta la aprobación formal del expediente técnico por la entidad gubernamental.
  - *Emergencias:* Pase directo a estado `EN OBRA` mediante Vale de Reserva Express con regularización ex-post de OC.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_gestor ["Actor: Gestor Integratel"]
        start_node["🟢 Inicio: Ingresa al Formulario de Registro Individual"]
        act_sel_modo{"❓ Determinar Modalidad de Registro"}
        act_modo_zonal["🏢 Acceso Consola Registro Zonal<br/>Modo Restringido por Central MDF"]
        act_modo_nozonal["🔓 Acceso Consola Registro No Zonal<br/>Modo Asignación Libre Contrata"]
        act_form["📋 Carga del Formulario de Registro de Obra"]
        act_sel_fase["📅 Seleccionar Fase Anual"]
        act_sel_proyecto["🔽 Seleccionar Proyecto Elegible<br/>Excluye gerencias no autorizadas RN-FIJ-034"]
        act_sel_subproy["🔽 Seleccionar Subproyecto Paquetizado<br/>Cascada reactiva desde Proyecto"]
        act_coordenadas["📍 Ingresar Coordenadas Geográficas<br/>Entrada directa o Pin en Mapa Interactivo"]
        act_sel_central["🏢 Seleccionar Central MDF<br/>Por nombre, código o cercanía en Mapa"]
        act_eecc_eval{"❓ Evaluación Asignación Contrata"}
        act_eecc_read["🔒 Contrata Bloqueada en Solo Lectura<br/>Fijada inmutablemente por Central MDF"]
        act_eecc_edit["🔓 Selector Contrata Editable<br/>Permite reasignar libremente contrata homologada"]
        act_fecha["📅 Seleccionar Fecha de Inicio Programada<br/>Cálculo automático de Fecha Prevista SLA"]
        act_datos_comp["📝 Completar Indicador, Nombre de Obra y Distribuidora Eléctrica"]
        act_val_form{"❓ Validaciones de Formulario en Pantalla"}
        act_submit["✅ Confirmar y Enviar Registro de Obra"]
    end

    subgraph sub_hublean ["Actor: HubLean (Sistema Orquestador)"]
        val_rbac{"🔐 Validación de Sesión y Permiso de Registro<br/>RN-GLO-002"}
        val_maint{"❓ Módulo en Modo Mantenimiento?<br/>RN-FIJ-034"}
        blk_maint["🔴 Bloqueo de Pantalla: Notificación Mantenimiento"]
        proc_catalogos["⚙️ Carga de Catálogos Iniciales:
Proyectos Elegibles, Centrales, Fases, Empresas Eléctricas"]
        proc_cascade_sp["⚙️ Filtrado Reactivo: Obtener Subproyectos Activos"]
        proc_factor["⚙️ Evaluación de Factor de Medición (RN-FIJ-036):
Rutas / Líneas / Cotizaciones / Estándar"]
        proc_cascade_cen["⚙️ Resolución Determinística:
Central → Zonal + Contrata Natural + Jefatura Operativa"]
        val_cupo{"❓ Cupo disponible en Fase Anual?<br/>RN-FIJ-023 Preventivo"}
        blk_cupo["🔴 Inhabilitación Preventiva del Botón Guardar<br/>Notificación de Cupo Agotado"]
        val_geo{"❓ Coordenadas dentro del Límite Territorial Perú?<br/>RN-FIJ-035"}
        blk_geo["🔴 Rechazo de Registro:
Coordenadas Fuera de Límite Nacional"]
        proc_correlativo["⚙️ Generación de Código Único Itemplan<br/>Formato Correlativo por Zonal y Proyecto"]
        proc_trans["🔒 Registro Atómico en Base de Datos:
Creación Obra + Detalle Extendido"]
        proc_log_zona["📝 Registrar Auditoría de Modalidad:
Indicador de Zona Activo/Inactivo"]
        proc_po_auto["⚙️ Disparar Automatización Post-Alta:
Generar POs y Solicitud de Orden de Compra"]
        proc_ok["✅ Obra Registrada Exitosamente"]
        end_ok["🔴 Fin: Registro de Itemplan Concluido"]
    end

    start_node --> val_rbac
    val_rbac -->|"Sin Permiso"| end_denied["🔴 Acceso Denegado"]
    val_rbac -->|"Autorizado"| val_maint
    val_maint -->|"Activo"| blk_maint
    val_maint -->|"Inactivo"| act_sel_modo
    act_sel_modo -->|"Parámetro Zonal Activo"| act_modo_zonal
    act_sel_modo -->|"Parámetro Zonal Inactivo"| act_modo_nozonal
    act_modo_zonal --> proc_catalogos
    act_modo_nozonal --> proc_catalogos
    proc_catalogos --> act_form
    act_form --> act_sel_fase
    act_sel_fase --> act_sel_proyecto
    act_sel_proyecto --> proc_cascade_sp
    proc_cascade_sp --> act_sel_subproy
    act_sel_subproy --> proc_factor
    proc_factor --> val_cupo
    val_cupo -->|"Cupo Agotado"| blk_cupo
    val_cupo -->|"Cupo Disponible"| act_coordenadas
    act_coordenadas --> act_sel_central
    act_sel_central --> proc_cascade_cen
    proc_cascade_cen --> act_eecc_eval
    act_eecc_eval -->|"Modalidad Zonal"| act_eecc_read
    act_eecc_eval -->|"Modalidad No Zonal"| act_eecc_edit
    act_eecc_read --> act_fecha
    act_eecc_edit --> act_fecha
    act_fecha --> act_datos_comp
    act_datos_comp --> act_val_form
    act_val_form -->|"Campos Incompletos"| act_form
    act_val_form -->|"Formulario Conforme"| act_submit
    act_submit --> val_geo
    val_geo -->|"Fuera del País"| blk_geo
    val_geo -->|"Ubicación Válida"| proc_correlativo
    proc_correlativo --> proc_trans
    proc_trans --> proc_log_zona
    proc_log_zona --> proc_po_auto
    proc_po_auto --> proc_ok
    proc_ok --> end_ok
```

### 4.2 Diagrama de Secuencia Operativa (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Gestor Integratel
    participant UI as Consola de Registro de Obra
    participant CORE as HubLean Core (Orquestador de Negocio)
    participant DB as Registro de Auditoría y Obras

    U->>UI: 1. Ingresa a la Consola de Registro (Zonal / No Zonal)
    UI->>CORE: 2. Consulta Catálogos Iniciales y Estado de Mantenimiento
    CORE-->>UI: 3. Retorna Catálogos de Proyectos, Centrales y Fases
    U->>UI: 4. Selecciona Proyecto y Subproyecto Paquetizado
    UI->>CORE: 5. Consulta Disponibilidad de Cupo y Factor de Medición
    CORE-->>UI: 6. Retorna Confirmación de Cupo y Requisitos de Factor
    U->>UI: 7. Ingrese Coordenadas y Selecciona Central MDF
    UI->>UI: 8. Aplica Regla Zonal (Bloquea o Habilita Selector de Contrata)
    U->>UI: 9. Completa Datos Generales y Confirma Envio
    UI->>UI: 10. Ejecuta Validaciones de Formulario en Pantalla
    UI->>CORE: 11. Solcita Creación Atómica de Itemplan con Datos Completos
    CORE->>CORE: 12. Valida Límite Territorial (Bounding Box Perú)
    CORE->>DB: 13. Persiste Registro Principal de Obra y Log de Auditoría Zonal
    DB-->>CORE: 14. Confirma Inserción Transaccional Exitosa
    CORE->>CORE: 15. Genera POs y Solicitud Inicial de Orden de Compra
    CORE-->>UI: 16. Retorna Código Itemplan Generado y Confirmación
    UI-->>U: 17. Despliega Mensaje de Éxito con Correlativo Asignado
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Componentes UI de la Consola de Registro
| Identificador / Selector UI | Tipo de Componente | Etiqueta / Nombre Visible | Significado y Lógica de Negocio |
|---|---|---|---|
| `#formAddPlanobra` | Formulario Contenedor | Formulario Maestro de Registro | Agrupa los controles y gestiona la validación unificada previa al envío. |
| `#selectFase` | Selector Desplegable | Fase Anual | Permite elegir el año presupuestal y operativo de ejecución de la obra. |
| `#selectProy` | Selector Desplegable | Proyecto de Red | Filtra proyectos de Planta Externa elegibles excluyendo gerencias restringidas (`RN-FIJ-034`). |
| `#selectSubproy` | Selector Desplegable | Subproyecto Paquetizado | Despliega subproyectos activos vinculados al proyecto seleccionado. |
| `#selectCentral` | Selector / Buscador | Central Telefónica (MDF) | Determina la Zonal geográfica, Contrata Natural y Jefatura Operativa (`RN-FIJ-036`). |
| `#selectZonal` | Input / Selector | Zonal Geográfica | Jurisdicción territorial resuelta en cascada desde la central telefónica. |
| `#selectEmpresaColab` | Selector / Modo Fijo | Empresa Colaboradora (EECC) | Bloqueado en solo lectura para modo Zonal; editable para modo No Zonal (`RN-FIJ-037`). |
| `#selectEmpresaEle` | Selector Desplegable | Empresa Eléctrica | Asigna la entidad suministradora de energía eléctrica para permisos de campo. |
| `#inputIndicador` | Input Alfanumérico | Indicador de Obra | Código de requerimiento comercial, cliente o ticket de origen de la obra. |
| `#inputNombrePlan` | Input Alfanumérico | Nombre de la Obra | Descripción formal y normalizada del proyecto de despliegue. |
| `#inputFechaInicio` | Input Fecha | Fecha de Inicio | Fecha programada para el arranque operativo de trabajos. |
| `#inputFechaPrev` | Input Fecha (Cálculo) | Fecha Prevista de Término | Calculada sumando el SLA en días del subproyecto a la fecha de inicio (`MSG-FIJ-038B`). |
| `#inputCoordX` | Input Decimal | Coordenada X (Longitud) | Longitud WGS84 evaluada en el Bounding Box [-81.330000, -68.650000] (`RN-FIJ-035`). |
| `#inputCoordY` | Input Decimal | Coordenada Y (Latitud) | Latitud WGS84 evaluada en el Bounding Box [-18.350000, -0.038000] (`RN-FIJ-035`). |
| `#inputItemMadre` | Input Alfanumérico | Itemplan Madre | Código del expediente macro de obra pública o cluster para vinculación jerárquica. |
| `#inputCantRutas` | Input Entero | Cantidad de Rutas | Requerido para subproyectos con Factor de Medición de Rutas (`RN-FIJ-036`). |
| `#inputCantLineas` | Input Entero | Cantidad de Líneas | Requerido para subproyectos con Factor de Medición de Líneas DSLAM (`RN-FIJ-036`). |
| `#inputCantCotizaciones`| Input Entero | Cantidad de Cotizaciones | Requerido para subproyectos que liquidan por cotizaciones unitarias. |
| `#btnSave` | Botón Acción (Primario) | Confirmar y Guardar Obra | Valida el formulario y dispara la solicitud transaccional de creación del Itemplan. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Módulo en Mantenimiento** | `MSG-FIJ-034` | `isBloqueadoRegistroIp == true` | Administración Plataforma | Bloqueo preventivo de pantalla | El módulo de registro de obras se encuentra temporalmente en mantenimiento. No se pueden procesar solicitudes. |
| **Coordenadas fuera de límites de Perú** | `MSG-FIJ-035` | `cordx fuera [-81.33, -68.65]` | Validación Cartográfica | Rechazo transaccional de guardado | Las coordenadas geográficas se encuentran fuera de los límites del territorio nacional del Perú. Verifique los valores de Latitud y Longitud. |
| **Omisión de Fecha Prevista** | `MSG-FIJ-038D` | `fechaPrevEjec == null` | Integridad de Formulario | Validación de entrada | Debe ingresar la fecha prevista de ejecución. |
| **Omisión de Empresa Colaboradora** | `MSG-FIJ-038E` | `eecc == null` | Validación Operativa | Bloqueo de guardado | Debe ingresar la empresa colaboradora. |
| **Omisión de Cantidad de Rutas** | `MSG-FIJ-038F` | `empty(cantRutas)` | Factor de Medición | Interrupción de formulario | Debe ingresar una cantidad de rutas!! |
| **Omisión de Cantidad de Líneas** | `MSG-FIJ-038G` | `empty(cantLineas)` | Factor de Medición | Interrupción de formulario | Debe ingresar una cantidad de lineas!! |
| **Omisión de Selección de Fase** | `MSG-FIJ-038H` | `fase == null` | Planificación Presupuestal | Validación de cabecera | Debe seleccionar una fase!! |
| **Cupo Presupuestal de Fase Agotado** | `MSG-FIJ-038A` | `cantReg >= cantPlan` | Control Presupuestal | Inhabilitación de confirmación | Cupo preventivo agotado: El subproyecto no cuenta con capacidad planificada disponible en la fase seleccionada. |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** Toda obra nace en un estado inicial coherente (`PRE-REGISTRO`, `PRE-DISEÑO` o `EN OBRA`) y respeta la máquina de estados oficial a lo largo de su ciclo de vida.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Exige sesión activa y verificación de scopes JWT asociados a los Permisos DB 200 y 419 para la autorización del alta.
* **`RN-FIJ-001` (Identificación Única de Obra e Inmutabilidad):** Todo Itemplan se identifica por un código único estructurado de 13 dígitos (`AA-NNNNNNNNNN`), generado de forma inmutable durante la creación atómica.
* **`RN-FIJ-010` (Hitos Secuenciales de Planta Externa):** Prescribe los requerimientos de diseño, licencias y vales de reserva para el avance secuencial de obras PEX.
* **`RN-FIJ-018` (Financiamiento y Jerarquía Madre / Hija en Obra Pública):** Para Obra Pública, el Itemplan Madre financia exclusivamente el diseño e ingeniería; los Itemplans Hijos difieren sus OCs físicas hasta la aprobación del expediente por la entidad pública.
* **`RN-FIJ-023` (Control Presupuestal de Cupos por Fase Anual):** Bloquea la creación de obras en subproyectos que hayan alcanzado el 100% de la cuota anual planificada para la fase activa.
* **`RN-FIJ-025` (Auditoría Delta de Movimientos):** Registra de manera inmutable el usuario, fecha, hora y modalidad (zonal o no zonal) en la que se dio de alta el expediente.
* **`RN-FIJ-034` (Kill-Switch y Exclusión de Gerencias No Autorizadas):** Permite suspender temporalmente el módulo por mantenimiento y restringe la selección de proyectos pertenecientes a gerencias excluidas.
* **`RN-FIJ-035` (Validación de Coordenadas Geográficas WGS84 y Bounding Box Perú):** Restringe las coordenadas de obra a los límites geográficos nacionales (Latitud entre -18.350000 y -0.038000; Longitud entre -81.330000 y -68.650000).
* **`RN-FIJ-036` (Cascada Reactiva Central → Zonal y Factores de Medición):** Resuelve en cascada la zonal y jefatura operativa desde la central telefónica, habilitando los factores de rutas, líneas o cotizaciones según el subproyecto.
* **`RN-FIJ-037` (Gobernanza de Asignación de Contratista):** Regula la restricción modal: en modalidad Zonal la contrata queda inmutable por MDF; en modalidad No Zonal se faculta la reasignación flexible entre contratistas homologadas.
* **`RN-FIJ-038` (Formalización y Disparo de Automatizaciones Post-Alta):** Gobierna el cómputo de SLA para la fecha prevista, la validación de archivos de sustento (máximo 40 MB) y el disparo condicional de POs y Solicitud de OC (umbral mínimo S/ 30.00).

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo oficial se estructura en 5 capacidades funcionales:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Interfaz de Captura, Modo Mantenimiento, Contexto Presupuestal y Cupos Preventivos (`HU-FIJ-011`)
* **Propósito Operativo:** Proveer la consola de captura inicial validando permisos RBAC, estado de mantenimiento del módulo, carga de proyectos elegibles y evaluación preventiva de cupos planificados por fase anual.
* **Criterios de Entrada:** Usuario con perfil Gestor de Obra o Administrador con Permiso DB 200 o 419. Selección de fase presupuestal y proyecto de red fija.
* **Lógica de Decisión y Reglas de Negocio:** Evalúa el Kill-Switch (`RN-FIJ-034`), filtra proyectos excluyendo gerencias no autorizadas y consulta la disponibilidad de cupos en `subproyecto_fases_cant_itemplan` (`RN-FIJ-023`). Si el cupo está agotado, bloquea preventivamente el botón de guardado en cliente emitiendo `MSG-FIJ-038A`.
* **Resultado y Efecto de Negocio:** Prevención de sobregiros presupuestales y aseguramiento del acceso controlado a la consola de alta.
* 📌 **Traza Legacy de Verificación:** Métodos `index()`, `permitirFasesCantItemplan()` en `cf_pqt_plan_obra/C_planobra.php`, vista `vf_pqt_plan_obra/v_registro_individual.php` y modelo `mf_pqt_mantenimiento/m_subproyecto_fases_cant_itemplan.php`.

#### Capacidad 2: Georreferenciación WGS84, Geocercado Bounding Box Perú y Detección Espacial de Central (`HU-FIJ-012`)
* **Propósito Operativo:** Habilitar el mapa cartográfico interactivo para la captura de coordenadas geográficas de obra y la validación estricta de límites territoriales del Perú.
* **Criterios de Entrada:** Entrada manual de coordenadas o posicionamiento de pin sobre el visor cartográfico interactivo en el formulario.
* **Lógica de Decisión y Reglas de Negocio:** Evalúa que la Longitud (Coord X) esté contenida en el rango [-81.330000, -68.650000] y la Latitud (Coord Y) en [-18.350000, -0.038000] (`RN-FIJ-035`). Identifica la central telefónica más cercana por radio de cobertura y notifica `MSG-FIJ-035` ante coordenadas extraterritoriales.
* **Resultado y Efecto de Negocio:** Cobertura geográfica fidedigna e imputación territorial exacta para el despliegue de infraestructura.
* 📌 **Traza Legacy de Verificación:** Métodos `getCentralPorCoordenadas()`, `obtCentralPorCodigo()` en `cf_pqt_plan_obra/C_planobra.php`, librería `map_utils/coordenadas_utils.php` y script frontend `https://maps.googleapis.com/maps/api/js`.

#### Capacidad 3: Cascada Reactiva Territorial, Gobernanza de EECC y Nomenclatura del Plan (`HU-FIJ-013`)
* **Propósito Operativo:** Administrar la resolución determinística Central $
ightarrow$ Zonal $
ightarrow$ EECC $
ightarrow$ Jefatura y normalizar la nomenclatura técnica del plan de obra.
* **Criterios de Entrada:** Selección de Central MDF en el formulario de registro.
* **Lógica de Decisión y Reglas de Negocio:** Resuelve la Zonal geográfica y Jefatura Operativa (`RN-FIJ-036`). Asigna la Contrata Natural inmutable en modalidad Zonal (`RN-FIJ-037`). Computa la Fecha Prevista de Ejecución sumando los días de SLA del subproyecto a la fecha de inicio (`MSG-FIJ-038B`). Limpia caracteres especiales en el nombre de la obra.
* **Resultado y Efecto de Negocio:** Asignación contractual inmediata y establecimiento de compromisos de tiempo auditables.
* 📌 **Traza Legacy de Verificación:** Métodos `getHTMLChoiceSubProy()`, `getHTMLChoiceZonal()`, `getHTMLChoiceEECC()`, `getFechaPreEjecuCalculo()` en `cf_pqt_plan_obra/C_planobra.php`.

#### Capacidad 4: Formalización de Obra, Sustentos, Código Itemplan y Bifurcacion de Estados Iniciales (`HU-FIJ-014`)
* **Propósito Operativo:** Ejecutar la persistencia atómica de la obra, generar el correlativo de 13 dígitos, bifurcar el estado inicial y disparar las automatizaciones post-alta (POs/OC).
* **Criterios de Entrada:** Formulario con datos completos y sustento técnico adjunto conforme (máximo 40 MB).
* **Lógica de Decisión y Reglas de Negocio:** Genera el código correlativo de 13 dígitos (`AA-NNNNNNNNNN`) invocando la secuencia oficial (`RN-FIJ-001`). Asigna el estado inicial (`PRE-REGISTRO`, `PRE-DISEÑO` o `EN OBRA`). Dispara la generación de POs de MO y MAT y Solicitud de OC CAPEX/OPEX evaluando el umbral de 30 soles (`costo_total > S/ 30.00`). Registra la bitácora principal y log zonal.
* **Resultado y Efecto de Negocio:** Expediente formalizado en el portafolio de red fija y sincronización financiera iniciada con SAP ERP.
* 📌 **Traza Legacy de Verificación:** Método `createPlanobra()` en `cf_pqt_plan_obra/C_planobra.php`, modelos `mf_plan_obra/m_planobra.php`, `mf_certificacion/M_solicitud_oc_capex.php` y `mf_log_zona_planobra/M_log_zona_planobra.php`.

#### Capacidad 5: Registro Individual Sin Restricción de Zona y Asignación Flexible de Contratista (`HU-FIJ-015`)
* **Propósito Operativo:** Proveer la variante operativa de registro flexible (Permiso DB 200) permitiendo reasignar contratistas homologadas sin restricción de central MDF.
* **Criterios de Entrada:** Acceso a través de `/pqt_regindpo` con Permiso DB 200 y selección de central telefónica.
* **Lógica de Decisión y Reglas de Negocio:** Habilita el control desplegable `selectEmpresaColab` en modo editable, cargando el padrón nacional de contratistas activas. Permite sobreescribir la contrata natural y persiste la transacción registrando `isZona = 0` en `log_zona_planobra` (`RN-FIJ-025`, `RN-FIJ-037`).
* **Resultado y Efecto de Negocio:** Flexibilidad operativa para balanceo de carga de trabajo y atención de proyectos especiales sin vulnerar la trazabilidad de auditoría.
* 📌 **Traza Legacy de Verificación:** Evaluación de parámetro `zona = false` en `C_planobra::__construct()` e `index()`, método `getHTMLChoiceSubProyNoZona()` en `cf_pqt_plan_obra/C_planobra.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola Maestra de Consulta y Control de Obras (`/pqt_consulta`):** Consume de inmediato los Itemplans generados para seguimiento de despliegue y reportería.
2. **Consola Unificada Detalle de Obra (`/pqt_gestionarObra`):** Carga las estaciones técnicas, partidas y Posiciones de Orden asociadas al nuevo expediente.
3. **Bandeja de Gestión de Solicitudes de OC (`/solicitudOc`):** Procesa la emisión, validación de saldo presupuestal PEP y liberación SAP de las órdenes de compra derivadas.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Registro Exitoso en Modalidad Zonal con Generación Correlativa
* **Dado que** un Gestor de Obra con Permiso DB 419 accede a la consola de registro zonal `/pqt_regindpo?zona=true`,
* **Cuando** selecciona la Fase `"2026"`, Proyecto `"FTTH"`, Subproyecto paquetizado, ubica coordenadas válidas en Lima y selecciona una Central MDF,
* **Entonces** el sistema bloquea el selector de contrata con la contratista natural asignada, computa la fecha prevista según el SLA, genera el código correlativo de 13 dígitos (`26-XXXXXXXXXX`), persiste la obra con `isZona = 1` y notifica `"Obra Registrada Exitosamente"`.

#### Escenario 2: Bloqueo Preventivo por Coordenadas Fuera de Límite Nacional
* **Dado que** el usuario ingresa coordenadas extraterritoriales (Longitud `-65.000000` o Latitud `5.000000`),
* **Cuando** pulsa en `"Confirmar y Guardar Obra"`,
* **Entonces** el sistema detiene la transacción en servidor y muestra el mensaje literal: `"Las coordenadas geográficas se encuentran fuera de los límites del territorio nacional del Perú. Verifique los valores de Latitud y Longitud."`.

#### Escenario 3: Inhabilitación Preventiva por Cupo de Fase Agotado
* **Dado que** el subproyecto seleccionado ha alcanzado el 100% de obras planificadas para la fase anual activa,
* **Cuando** el gestor carga el subproyecto en el formulario,
* **Entonces** el sistema inhabilita preventivamente el botón `"Confirmar y Guardar Obra"` y despliega la notificación de alerta: `"Cupo preventivo agotado: El subproyecto no cuenta con capacidad planificada disponible en la fase seleccionada."`.

#### Escenario 4: Asignación Flexible de Contratista en Modalidad No Zonal
* **Dado que** un Gestor con Permiso DB 200 accede a `/pqt_regindpo`,
* **Cuando** selecciona la Central MDF y decide reasignar la obra a una contrata distinta a la sugerida por balanceo de carga,
* **Entonces** el sistema permite seleccionar libremente cualquier contrata homologada activa, guarda la obra persistiendo `isZona = 0` en `log_zona_planobra` y emite las Posiciones de Orden correspondientes.

#### Escenario 5: Disparo Condicional de Solicitud de OC según Umbral Económico
* **Dado que** se crea un Itemplan CAPEX cuyo costo total acumulado supera el umbral de S/ 30.00,
* **Cuando** culmina la persistencia atómica en base de datos,
* **Entonces** el sistema genera de forma automática la Solicitud de OC CAPEX en SAP y coloca la obra en estado de atención presupuestal sin errores.
