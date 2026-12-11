---
flow_id: "FLUJO-HUB-017"
name: "Flujo Oficial de Negocio: Mantenimiento de Subproyectos y Proyectos"
domain: "fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.3.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-087"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getMantSubProyecto"
  permission_db_id: 427
  controller: "controllers/cf_pqt_mantenimiento/C_mant_subproyecto.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-003"
---

# Flujo Oficial de Mantenimiento de Subproyectos y Proyectos (`getMantSubProyecto`)

> **Identificador del Flujo:** `FLUJO-HUB-017`  
> **Propósito:** Gestión funcional, parametrización y administración consolidada del catálogo maestro de Proyectos y Subproyectos para los dominios de Red Fija y Más Despliegue.  
> **Ruta Principal de Acceso:** `getMantSubProyecto` (Permiso DB: 427 - SubProyecto)  
> **Dominio:** Red Fija / Mantenimiento y Configuración Maestros (`fija`)  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operativo
Gestión funcional, parametrización y administración consolidada del catálogo maestro de Proyectos y Subproyectos para los dominios de **Red Fija (`fija`)** y **Más Despliegue (`mas_despliegue`)**. Gobierna la selección de estaciones operativas (`subproyectoestacion`), gerencias responsables, promotores, banderas de automatización (diseño, atiende robot, OPEX, exención de firma EECC, Sirope, Sisego, adjudicación y aprobación automática), cuotas presupuestales de obras por fase anual (`subproyecto_fases_cant_itemplan`), la matriz de usuarios asignados a la firma digital (`usuario_x_subproyecto_valida_acta`) y la parametrización de elementos PEP SAP para proyectos de transporte.

### 1.2 Alcance
Aplica a la consulta, creación, modificación, inactivación y auditoría delta de Subproyectos tanto en Red Fija (vía modal `#mdlSubProyecto` de 2 pestañas) como en Más Despliegue (vía modal `#mdlSubProyectoMovil` de 3 pestañas: `Datos del Sub-Proyecto`, `Firmas del Sub-Proyecto` y `Opciones Adicionales`) desde la consola unificada `getMantSubProyecto`. Abarca la asociación de estaciones por tipo de planta (`tipoplanta` vs `tipoplanta_transporte`), la asignación de tipos de complejidad, capas de red, factores de medición y el registro inmutable en `log_subproyecto`.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Administrador HubLean / Mantenimiento** | Responsable (R) / Aprobador (A) | Crea y parametriza los subproyectos en los modales Fija y Móvil, asigna estaciones, gerencias, banderas de automatización, cupos por fase, opciones adicionales PEP y firmantes. |
| **Gestor de Proyectos / GETEC** | Consultado (C) | Revisa y convalida la asignación de presupuestos, estaciones operativas y estructuras de planta para Fija y Transporte. |
| **Sistema PlanObra HubLean** | Informado (I) | Ejecuta las validaciones de unicidad de nombre (`RN-FIJ-001`), aplica la vinculación de áreas/estaciones e inscribe la traza de auditoría delta. |

> 🔒 **Control de Acceso (SSOT):** Requiere **Permiso DB 427: SubProyecto** (Roles Autorizados: `ADMINISTRADOR`, `GESTOR DE OBRA`, `GESTOR INTEGRATEL`, `GESTOR GETEC`, `GESTOR PROYECTOS`).

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Datos
* **Autenticación Obligatoria:** El usuario debe poseer una sesión válida y el Permiso DB `427` (SubProyecto) asignado en su rol RBAC.
* **Existencia de Insumos Base:** Existencia de proyectos registrados en el catálogo maestro y catálogo general de tipos de planta.

### 2.2 Catálogos de Dominio
* **Catálogo Maestro de Estaciones Técnicas:**
  - `DISEÑO [1]`
  - `COAXIAL [2]`
  - `FO [3]`
  - `ENERGIA [4]`
  - `TRANSPORTE [5]`
  - `RADIO ENLACE [6]`
  - `CORE IP [7]`
  - `OC [8]`
  - `TI [9]`
  - `28 Estaciones Técnicas Homologadas`
* **Catálogo de Estados Operacionales:**
  - `ACTIVO [1]`
  - `INACTIVO [0]`

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Parametrización en Modalidades Fija y Más Despliegue
1. **Acceso a la Consola Unificada:** El operador ingresa a través de la ruta `getMantSubProyecto` con Permiso DB `427`.
2. **Selección de Modalidad Operativa:** El usuario conmuta entre las pestañas de dominio Red Fija o Más Despliegue según el tipo de red a gestionar.
3. **Formulación en Red Fija (2 Pestañas):** Al abrir `#mdlSubProyecto`, configura en la Pestaña 1 los atributos técnicos (Tipo de Planta, Complejidad, Capa, Factor de Medición, Estaciones y Banderas de Automatización) y en la Pestaña 2 la matriz de firmas digitales y firmantes de contratistas.
4. **Formulación en Más Despliegue (3 Pestañas):** En `#mdlSubProyectoMovil`, parametriza la Pestaña 1 (Datos y cupos por fase), Pestaña 2 (Firmas digitales) y Pestaña 3 (Opciones adicionales PEP2 SAP).
5. **Validación y Persistencia Transaccional:** El sistema valida la unicidad del nombre (`RN-FIJ-001`), registra los cambios y almacena la traza de auditoría delta inmutable en `log_subproyecto` (`RN-GLO-002`).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola Unificada (getMantSubProyecto)"]
        st_start(["🟢 Inicio: Acceso a Consola de Subproyectos"]) --> act_check_auth{"¿Sesión Activa y Permiso DB 427?"}
        act_check_auth -- "No" --> st_auth_err["🔴 Bloqueo Acceso (MSG-FIJ-001)"]
        act_check_auth -- "Sí" --> act_select_tab["📋 Seleccionar Pestaña de Dominio (#formFiltrar / #formFiltrarMovil)"]
        act_select_tab --> act_search["🔍 Filtrar por Proyecto o Subproyecto (#cmbProyecto / #cmbProyectoMovil)"]
        act_search --> act_render_grid["📊 Desplegar Grilla (#_tbSubproyecto o #_tbSubproyectoMovil)"]
    end

    subgraph sub_modals ["2. Formulación y Parametrización en Modales"]
        act_render_grid --> gw_domain{"❓ ¿Qué Dominio se está Parametrizando?"}

        gw_domain -- "Red Fija (2 Pestañas)" --> act_modal_fija["📦 Abrir Modal Fija (#mdlSubProyecto)<br>- Pestaña 1: Datos (TipoPlanta, Complejidad, Capa, FactorMedicion, Estación, 6 Banderas)<br>- Pestaña 2: Firmas (Roles TDP + Datatable EECC)"]

        gw_domain -- "Más Despliegue (3 Pestañas)" --> act_modal_movil["📱 Abrir Modal Móvil (#mdlSubProyectoMovil)<br>- Pestaña 1: Datos (Estación, Flags Sitio, SISEGO, Cupos Fase)<br>- Pestaña 2: Firmas Digitales<br>- Pestaña 3: Opciones PEP2 SAP"]

        act_modal_fija --> act_submit_fija["💾 Guardar Configuración Fija (#btnSave)"]
        act_modal_movil --> act_submit_movil["💾 Guardar Configuración Móvil (#btnSaveMovil)"]
    end

    subgraph sub_backend ["3. Validaciones de Negocio y Persistencia"]
        act_submit_fija & act_submit_movil --> val_nombre{"❓ ¿Nombre de Subproyecto Único?"}
        val_nombre -- "Duplicado" --> err_dup["🔴 Error: Subproyecto ya existe en el proyecto (MSG-FIJ-002)"]
        val_nombre -- "Único" --> proc_save["💾 Procesar Transacción y Persistir Parámetros"]
        proc_save --> proc_audit["📝 Generar Traza de Auditoría Delta en Log"]
        proc_audit --> ok_msg["🟢 Confirmar Registro Exitoso y Refrescar Consola"]
    end

    ok_msg --> st_end(["🔴 Fin de Transacción"])
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor U as Administrador HubLean
    participant UI as Consola Web (v_mant_subproyecto)
    participant C as Controlador C_mant_subproyecto
    participant M as Modelo M_mant_subproyecto
    participant DB as Base de Datos Aurora

    U->>UI: 1. Ingresa a getMantSubProyecto
    UI->>C: 2. Carga inicial de datos de consola
    C->>C: 3. Valida Permiso DB 427 asignado
    alt Sin Permiso RBAC 427
        C-->>UI: Bloqueo y redirección a login
    else Con Permiso RBAC 427
        C->>M: Consultar catálogo de proyectos Fija y Móvil
        M->>DB: Consulta de proyectos activos
        DB-->>M: Retorno de registros
        M-->>C: Catálogo de proyectos
        C-->>UI: Renderiza vista consolidada
    end

    alt Operación en Red Fija
        U->>UI: Abre modal de Red Fija (#mdlSubProyecto)
        UI->>C: Solicitar detalle de configuración de subproyecto Fija
        C->>M: Consultar estaciones, banderas y cupos por fase
        M-->>C: Estructura técnica Fija
        C-->>UI: Poblar modal con pestañas Datos y Firmas
        U->>UI: Modifica parámetros y pulsa Guardar (#btnSave)
        UI->>C: Enviar formulario de guardado para Red Fija
        C->>M: Validar unicidad y persistir subproyecto
    else Operación en Más Despliegue
        U->>UI: Abre modal de Más Despliegue (#mdlSubProyectoMovil)
        UI->>C: Solicitar detalle de configuración de subproyecto Móvil
        C->>M: Consultar estaciones Móvil, banderas y opciones PEP2
        M-->>C: Estructura técnica Móvil
        C-->>UI: Poblar modal con 3 pestañas
        U->>UI: Modifica parámetros y pulsa Guardar (#btnSaveMovil)
        UI->>C: Enviar formulario de guardado para Más Despliegue
        C->>M: Validar unicidad y persistir subproyecto
    end

    C->>M: Inscribir registro inmutable de auditoría delta
    M->>DB: Confirmar cambios en tablas maestras
    DB-->>M: Transacción completada con éxito
    M-->>C: Confirmación transaccional
    C-->>UI: Confirmación de registro guardado
    UI-->>U: Notifica éxito en pantalla y recarga grilla
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Estructura de Pestañas por Dominio en Modal de Gestión

| Dominio | Pestaña Modal | Nombre Visible | Contenido y Controles Principales |
|:---|:---|:---|:---|
| **Red Fija (`FIJA`)** | Pestaña 1 | `Datos del Sub-Proyecto` | Proyecto, Subproyecto, Tipo Planta, Tiempo, Promotor, Realiza Diseño?, Complejidad, Capa, Factor Medición, Estación y 6 Banderas Operativas. |
| **Red Fija (`FIJA`)** | Pestaña 2 | `Firmas del Sub-Proyecto` | Checkbox `Permite firma de jefe EECC`, Tabla `FIRMA DIGITAL` (Gerente/Jefe/Supervisor) y Grilla `Firmantes como Jefe Empresa Colaboradora`. |
| **Más Despliegue (`MOVIL`)** | Pestaña 1 | `Datos del Sub-Proyecto` | Proyecto, Subproyecto, Tipo Planta, Tiempo, Promotor, Estación, Checkboxes (`CÓDIGO DE SITIO`, `OPEX`, `SISEGO`, `OC BOLSA`) y Grilla de Cupos por Fase. |
| **Más Despliegue (`MOVIL`)** | Pestaña 2 | `Firmas del Sub-Proyecto` | Checkbox `Permite firma de jefe EECC`, Tabla `FIRMA DIGITAL` (Roles TDP) y Grilla de Firmantes EECC. |
| **Más Despliegue (`MOVIL`)** | Pestaña 3 | `Opciones Adicionales` | Correlativo especial para PEP2 SAP, Establecer posición 1 y Sin Contrata. |

### 5.2 Desglose de Desplegables y Opciones Seleccionables

| Control UI | Dominio | Selector HTML / ID | Opciones Catalogadas Seleccionables |
|:---|:---|:---|:---|
| `TIPO PLANTA` | Red Fija | `#cmbTipoPlantaFija` | `PLANTA EXTERNA`, `PLANTA INTERNA` |
| `TIPO PLANTA` | Más Despliegue | `#cmbTipoPlantaMovil` | `MOVIL`, `ENERGIA`, `TRANSPORTE`, `REDES IP`, `CORE IP`, `FIJA` |
| `TIPO DE COMPLEJIDAD` | Red Fija | `#cmbTipoComplejidadFija` | `BAJA`, `MEDIA`, `ALTA`, `SIN DISEÑO`, `GENÉRICO` |
| `CAPA` | Red Fija | `#cmbCapaFija` | `CALIDAD Y ACCESO FIJO`, `FIJA`, `MOVIL`, `OBRA PUBLICA`, `PLANTA EXTERNA`, `REDES IP` |
| `TIPO FACTOR DE MEDICIÓN` | Red Fija | `#cmbTipoFacMedFija` | `UIP`, `TROBA`, `CTO`, `OBRA`, `DEPARTAMENTO`, `SIN FACTOR DE MEDICION` |
| `REALIZA DISEÑO?` | Red Fija | `#checkSinDiseno` | `SÍ`, `NO` |
| `TIEMPO` | Ambos | `#cmbTiempoFija` / `#cmbTiempoMovil` | `30 days`, `60 days`, `90 days`, `120 days`, `180 days` |

### 5.3 Matriz de Banderas Operativas (Checkboxes en Modal Datos)

| Checkbox / Banderas | Dominio | Selector ID | Significado Operativo de Negocio |
|:---:|:---:|:---|:---|
| `APROBACIÓN VR AUTOMÁTICA` | Fija | `#checkAprobAuto` | Habilita la aprobación automática de Vales de Reserva. |
| `PAQUETIZADO?` | Fija | `#checkPaquetizado` | Define la liquidación por paquete cerrado de partidas. |
| `ROBOT OC?` | Fija | `#checkFlgRobot` | Habilita la emisión automatizada de Órdenes de Compra por Bot RPA. |
| `ADJUDICACIÓN AUTOMÁTICA` | Fija | `#checkAdjAutomatica` | Habilita la adjudicación directa de contratista. |
| `OPEX?` | Ambos | `#checkOpex` / `#checkOpexMovil` | Define si opera con presupuesto de Gasto Operativo (OPEX) o CAPEX. |
| `SIROPE?` | Fija | `#checkSirope` | Habilita validación operativa con el sistema Sirope. |
| `CÓDIGO DE SITIO?` | Móvil | `#checkSCodigoSitio` | Exige la vinculación del código único de estación/torre móvil. |
| `SISEGO?` | Móvil | `#checkSisegoMovil` | Habilita la sincronización automática de tramas desde SISEGO. |
| `OC BOLSA?` | Móvil | `#checkOCBolsa` | Habilita la emisión de Orden de Compra por bolsa de subproyecto. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso no autorizado sin Permiso DB 427 | `MSG-FIJ-001` | `hasPermiso == 0` | Control de Accesos / Seguridad | Redirección forzada a inicio de sesión | Redirección automática a Login (`redirect('login')`) |
| Nombre de subproyecto duplicado | `MSG-FIJ-002` | `Duplicate SubProject Description` | Mantenimiento / Proyectos | Bloqueo preventivo y cancelación de persistencia | "El subproyecto ya se encuentra registrado para el proyecto seleccionado" |
| Parámetros requeridos incompletos | `MSG-FIJ-003` | `Validation Form Incomplete` | Mantenimiento / Proyectos | Bloqueo en interfaz con validación de obligatoriedad | "Debe completar todos los campos obligatorios del subproyecto" |
| Superación de cupo en fase presupuestal | `MSG-FIJ-004` | `Quota Exceeded` | Gestión Presupuestal / Obras | Bloqueo de ajuste presupuestal | "La cantidad planificada no puede ser menor a las obras ya registradas en la fase" |
| Sesión de usuario expirada | `MSG-FIJ-005` | `Session Expired` | Autenticación / Seguridad | Interrupción de operación y recarga | "Se cerró la sesión, vuelva a cargar la página" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
|---|---|---|---|---|
| `RN-GLO-001` | Control de Acceso y Perfiles RBAC | Acceso restringido exclusivamente a roles con Permiso DB 427 asignado. | NO AUTORIZADO | AUTORIZADO |
| `RN-GLO-002` | Auditoría Delta de Parámetros | Todo cambio de subproyecto genera un registro inmutable en el historial de auditoría. | EN GESTIÓN | REGISTRADO |
| `RN-FIJ-001` | Unicidad de Nombre por Proyecto | No se permite duplicar la descripción de un subproyecto dentro del mismo proyecto. | REGISTRO NUEVO | ASIGNADO |
| `RN-FIJ-002` | Gobernanza de Estaciones y Banderas | La selección de estaciones y flags de automatización condiciona el flujo de las obras hijas. | FORMULANDO | VALIDADO |
| `RN-FIJ-003` | Control de Tipos de Planta | El tipo de planta asignado restringe la disponibilidad de actividades operativas. | PARAMETRIZANDO | CONFIGURADO |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Administración de SubProyectos y Parámetros HubLean [HU-FIJ-087]
* **Propósito Operativo:** Administrar de manera centralizada la parametrización de subproyectos tanto para Red Fija como para Más Despliegue, configurando estaciones, tipos de planta, banderas de automatización (robot, OPEX, Sirope, Sisego), control de cupos por fase anual, matriz de firmantes digitales y trazabilidad de auditoría delta.
* **Criterios de Entrada (Filtros / Datos):** Sesión autenticada con Permiso DB `427`. Parámetros ingresados en modales `#mdlSubProyecto` o `#mdlSubProyectoMovil` según corresponda.
* **Lógica de Decisión y Reglas de Negocio:**
  - Verificación del Permiso DB `427` para acceso y parametrización (`RN-GLO-001`).
  - Validación de unicidad de nombre de subproyecto por proyecto (`RN-FIJ-001`).
  - Parametrización en cascada de estaciones y banderas operativas de automatización (`RN-FIJ-002`).
  - Control de consistencia de cupos planificados contra obras registradas por fase anual.
  - Registro inmutable de la traza de auditoría delta con usuario y fecha (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Subproyectos parametrizados y homologados en el catálogo maestro, habilitando la creación y gestión controlada de obras en PlanObra / HubLean.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_pqt_mantenimiento/C_mant_subproyecto.php` (`index`, `getDetalleMantSubProy`, `saveMantSubProyecto`, `saveMantSubProyectoMovil`, `inactivarSubProyectoFija`, `reactivarSubProyecto`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
La configuración de subproyectos gobierna directamente la creación de Itemplan en obras de Fija y Más Despliegue, el control de presupuestos anuales, la asignación de firmas en actas Capex/Opex y el enrutamiento de automatizaciones RPA.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario Exitoso (Happy Path):** *Dado que* el administrador cuenta con Permiso DB `427`, *cuando* ingresa la parametrización del subproyecto con nombre único, selecciona estaciones y banderas y pulsa Guardar, *entonces* el sistema persiste la configuración, inscribe la auditoría y actualiza la consola.
* **Escenario de Excepción / Nombre Duplicado:** *Dado que* el usuario intenta registrar un subproyecto con una descripción existente en el mismo proyecto, *cuando* presiona Guardar, *entonces* el sistema bloquea la persistencia y emite la alerta catalogada sin alterar la BD.
