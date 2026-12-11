---
flow_id: "FLUJO-MAS-GES-REG-OBRA"
name: "Flujo de Gestión de Obras: Registro Individual de Obra Planta Interna / Móvil"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-015"
  antecessor_stories:
    - "HU-MAS-MNT-001"
  successor_stories:
    - "HU-MAS-GES-010"
    - "HU-MAS-ADM-001"
legacy_trace:
  route: "regindPI"
  permission_db_id: 92
  module_parent_id: 54
  controller: "controllers/cf_plan_obra/C_planobra_pi.php"
  view: "views/vf_plan_obra/v_registro_individual_pi.php"
  module_js:
    - "https://maps.googleapis.com/maps/api/js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-010"
  - "RN-MAS-011"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Registro Individual de Obra Planta Interna / Móvil

> **Identificador:** `FLUJO-MAS-GES-REG-OBRA`  
> **Propósito Operativo:** Administrar el alta unitaria, parametrización técnica y georreferenciación de proyectos y obras individuales de telecomunicaciones para los segmentos de Planta Interna y Móvil en Más Despliegue. Este flujo permite registrar la información fundacional del expediente (`planobra`), calcular automáticamente el nuevo código de Itemplan (13 dígitos), geolocalizar la estación base o central en mapa interactivo, asociar el subproyecto, contratista (EECC) y contrato marco padre correspondiente, y proyectar las fechas de inicio y culminación de obra para el inicio formal de su ciclo de vida.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Registro Obra* (`/regindPI`) | Permiso DB: `92` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Establecer la estructura oficial y contractual de una nueva obra antes de iniciar trabajos de diseño o despliegue:

1. **FORMULARIO DE ALTA INDIVIDUAL (`/regindPI`):**  
   Captura de metadatos obligatorios: Nombre descriptivo de la obra, Subproyecto, Fase de inversión, Empresa Colaboradora (EECC), Central o Estación técnica y Contrato Marco Padre.
2. **GEOLOCALIZACIÓN Y DIRECCIONAMIENTO:**  
   Asignación de coordenadas geográficas (Latitud y Longitud) de la estación física sobre mapa interactivo, validando su demarcación zonal y territorial.
3. **GENERACIÓN DEL CÓDIGO ITEMPLAN OFICIAL:**  
   Cálculo inmutable del correlativo único de 13 dígitos compuesto por año fiscal, código de proyecto y número secuencial atómico.
4. **CÁLCULO AUTOMÁTICO DE CRONOGRAMA PREVISTO:**  
   Determinación de la Fecha de Fin Previsto en función de los días estándar parametrizados por subproyecto y tipología de despliegue.
5. **PERSISTENCIA Y APERTURA DE EXPEDIENTE:**  
   Inserción en `planobra` con estado inicial `PRE-REGISTRO` o `EN APROBACIÓN`, creando la traza de nacimiento en `log_planobra`.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor de Despliegue (TDP) | Supervisor Técnico (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core | API Mapas (Google Maps) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Ingreso de Datos Maestros** | **A / R** | C | I | **S** (Combos Cascada) | - |
| **2. Georreferenciación en Mapa** | **A / R** | C | I | **S** (Coordenadas) | **S** (Carga Mapa) |
| **3. Generación de Itemplan y Fechas**| **A / R** | I | I | **R** (Genera Código) | - |
| **4. Apertura Oficial de Expediente** | **A / R** | I | I | **R** (Transacción ACID) | - |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Formulario de Alta de Obra Individual"]
        start_node(["🟢 Inicio: Acceso a Registro Obra PI"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_form["📋 Cargar Formulario de Registro Individual"]
        load_form --> fill_basics["📝 Ingresar: Nombre Obra, Subproyecto, Fase, Central/Estación"]
        fill_basics --> set_eecc["📝 Seleccionar: EECC y Contrato Marco Padre"]
    end

    subgraph S2 ["2. Georreferenciación y Validación de Fechas"]
        set_eecc --> pick_map["🗺️ Marcar Ubicación en Mapa: Capturar Latitud / Longitud"]
        pick_map --> set_dates["📅 Ingresar Fecha de Inicio: Calcular Fecha Fin Previsto"]
        set_dates --> validate_all{"❓ ¿Todos los Campos Obligatorios Conformes?"}
        validate_all -- "No" --> alert_missing["⚠️ Error: Completar todos los campos requeridos"]
        alert_missing --> fill_basics
        validate_all -- "Sí" --> confirm_reg["👆 Confirmar Registro de Obra"]
    end

    subgraph S3 ["3. Persistencia Atómica del Itemplan"]
        confirm_reg --> begin_tx["⚙️ Iniciar Transacción ACID"]
        begin_tx --> gen_itemplan["🔢 Generar Correlativo Único Itemplan (13 dígitos)"]
        gen_itemplan --> insert_planobra["📝 INSERT en planobra con idEstadoPlan = 1"]
        insert_planobra --> insert_log["📝 INSERT en log_planobra: Evento 'CREACION_IP'"]
        insert_log --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Itemplan creado exitosamente'"]
        notify_ok --> route_consulta["🔄 Redirigir a Consulta + Despliegues"]
        route_consulta --> end_node(["🔴 Fin: Obra Creada"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Despliegue
    participant UI as Consola Web (/regindPI)
    participant Core as Backend HubLean (C_planobra_pi)
    participant ModelPlan as m_planobra
    participant DB as Aurora PostgreSQL (DB)

    Operador->>UI: 1. Accede a /regindPI
    UI->>Core: 2. GET /regindPI
    Core-->>UI: 3. Carga formulario y catálogo de subproyectos y contratos

    Operador->>UI: 4. Completa formulario, georreferencia en mapa y pulsa Guardar
    UI->>Core: 5. POST /registrarPlanobraPI (payloadObra)
    Core->>Core: 6. Validar integridad de campos y coherencia de fechas
    Core->>DB: 7. BEGIN TRANSACTION
    Core->>ModelPlan: 8. generarCodigoItemplan(idProyecto)
    ModelPlan->>DB: 9. SELECT nextval('seq_itemplan')
    DB-->>ModelPlan: 10. Correlativo generado (ej: 24-0010000001)
    Core->>ModelPlan: 11. insertPlanobra(dataObra)
    ModelPlan->>DB: 12. INSERT INTO planobra VALUES (...)
    Core->>ModelPlan: 13. insertLogPlanobra(logData)
    ModelPlan->>DB: 14. INSERT INTO log_planobra VALUES (...)
    Core->>DB: 15. COMMIT
    Core-->>UI: 16. JSON { error: 0, msj: "Obra registrada con éxito", itemplan: "..." }
    UI->>UI: 17. Notifica y redirige a consulta de obra
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles del Formulario de Registro (`/regindPI`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Nombre de Obra** | `#txtNombreObra` | Input Texto | Alfanumérico | Obligatorio. Descripción física del trabajo. |
| **Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Obligatorio. Tipología técnica. |
| **Fase** | `#selectFase` | Select Dropdown | Catálogo `fase` | Obligatorio. Año de inversión. |
| **Central / Estación** | `#selectCentral` | Select Dropdown | Catálogo `central` | Obligatorio. Nodo de red o EB. |
| **Empresa Colaboradora** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Obligatorio. Contrata adjudicada. |
| **Contrato Marco Padre** | `#selectContratoPadre` | Select Dropdown | Catálogo `contrato_padre` | Obligatorio. Marco legal habilitante. |
| **Mapa Georreferenciación**| `#divMapGoogle` | Componente Mapa | Latitud / Longitud | Captura coordenadas del marcador. |
| **Fecha Inicio Prevista** | `#txtFechaInicio` | Datepicker | Formato `DD/MM/YYYY` | Obligatorio. Fecha de arranque programado. |
| **Botón Registrar Obra** | `#btnGuardarObra` | Botón Primario | Texto: "Registrar Obra" | Dispara el guardado atómico. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-REG-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente." |
| Campos obligatorios vacíos | `MSG-MAS-REG-002` | Validación de formulario | GESTIÓN DE OBRAS | Bloqueo en cliente | "Debe completar todos los campos obligatorios del registro." |
| Central o Estación no seleccionada | `MSG-MAS-REG-003` | `empty($idCentral)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe seleccionar una central o estación técnica válida." |
| Error al generar código Itemplan | `MSG-MAS-REG-004` | Error en correlativo DB | ARQUITECTURA / DB | Rollback transaccional | "Hubo un error al generar el código de la obra, inténtelo de nuevo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad y Campos Obligatorios):** Todo Itemplan exige nombre, subproyecto, EECC, central, contrato y fechas estimadas.
* **`RN-MAS-010` (Tratamiento Presupuestal OPEX vs CAPEX):** El subproyecto determina si el expediente liquidará por bolsa OPEX o proyecto CAPEX.
* **`RN-MAS-022` (Contratos Marco y Presupuesto):** La EECC seleccionada debe contar con contrato marco activo asociado al subproyecto.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro del alta en `log_planobra`.
* **`RN-GLO-002` (RBAC):** Requiere permisos de gestor para creación de obras.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Alta Unitaria de Obras de Planta Interna:** Parametrización completa con cálculo de cronograma.
* **Capacidad 2: Georreferenciación Precisa:** Asignación visual de coordenadas sobre mapas.
* **Capacidad 3: Generación Atómica de Identificador Único:** Código Itemplan oficial de 13 dígitos.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Creación Exitosa de Obra Individual:**
  * **Dado que** un gestor completa todos los datos requeridos y marca la ubicación en `/regindPI`,
  * **Cuando** hace clic en "Registrar Obra",
  * **Entonces** el sistema genera el Itemplan único, persiste `planobra`, registra el log y redirige a la consola de consulta con la nueva obra visible.

* **Escenario 2: Bloqueo por Falta de Estación:**
  * **Dado que** el operador omitió seleccionar la Central/Estación,
  * **Cuando** intenta guardar,
  * **Entonces** el sistema bloquea el envío y resalta el campo faltante en el formulario.
