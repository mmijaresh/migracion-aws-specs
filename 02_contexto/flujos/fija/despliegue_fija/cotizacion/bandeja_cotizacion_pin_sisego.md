---
flow_id: "FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL"
name: "Bandeja de Cotización Individual de Sisegos"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/getBandejaCotizacionIndividual"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
child_flows:
  - "bandeja_cotizacion_pin_sisego/subflujo_01_consulta_filtrado_cotizaciones_sisego.md"
  - "bandeja_cotizacion_pin_sisego/subflujo_02_reasignacion_territorial_central_mdf.md"
  - "bandeja_cotizacion_pin_sisego/subflujo_03_dictamen_rechazo_sincronizacion_sisego.md"
  - "bandeja_cotizacion_pin_sisego/subflujo_04_gestion_bandera_robot_auditoria_tramas.md"
child_stories:
  - "HU-FIJ-033-01"
  - "HU-FIJ-033-02"
  - "HU-FIJ-033-03"
  - "HU-FIJ-033-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "GESTOR B2B Perfil Supervisor Planta Interna [83]"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
  - "API SMART SISEGO"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-013"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
  - "RN-FIJ-026"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-033-01"
    - "HU-FIJ-033-02"
    - "HU-FIJ-033-03"
    - "HU-FIJ-033-04"
legacy_trace:
  route: "/getBandejaCotizacionIndividual"
  controller: "C_bandeja_cotizacion_individual"
  method: "index"
  permission_db_id: 182
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_bandeja_cotizacion_individual"]
---

# Bandeja de Cotización Individual de Sisegos (`/getBandejaCotizacionIndividual`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETBANDEJACOTIZACIONINDIVIDUAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso DB:** `182` (`Bandeja Cotización Sisegos`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/getBandejaCotizacionIndividual`  
> **Épica Madre:** `HL-133` | **Subflujos Hijos:** 4 subflujos especializados en [`bandeja_cotizacion_pin_sisego/`](bandeja_cotizacion_pin_sisego/)  
> **Historias Hijas:** `HU-FIJ-033-01`, `HU-FIJ-033-02`, `HU-FIJ-033-03`, `HU-FIJ-033-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-FIJ-013`, `RN-FIJ-015`, `RN-FIJ-016`, `RN-FIJ-017`, `RN-FIJ-018`, `RN-FIJ-019`, `RN-FIJ-020`, `RN-FIJ-026`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El macro-flujo **Bandeja de Cotización Individual de Sisegos** (`/getBandejaCotizacionIndividual`) actúa como consola orquestadora responsable de la gobernanza, fiscalización presupuestal, reasignación territorial y dictamen de cotizaciones de obras de Red Fija originadas desde requerimientos comerciales en el sistema **SMART / Sisego**.

Permite a los gestores de obra de Telefónica, analistas B2B y contratistas (EECC) supervisar el universo de cotizaciones individuales, analizar los costos de Mano de Obra y Materiales declarados, coordinar cambios de central telefónica (MDF) con recálculo automático de contrata, procesar rechazos formales con sincronización bidireccional síncrona hacia la API Sisego y gobernar la atención automatizada por robots RPA.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `182` y carga de la cartera de cotizaciones vivas.
- **Fin del Flujo:** Persistencia de la reasignación territorial de MDF/EECC, alternancia del indicador Robot o notificación exitosa de rechazo con respuesta conforme (`EXIT_SUCCESS`) desde SMART Sisego y asentamiento de bitácoras de auditoría.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor de Obra (TDP) [ID: 92]** | **X** | **X** | | | Monitorea la cartera, evalúa montos y autoriza reasignaciones de contratista o rechazos formales. |
| **Empresa Colaboradora (EECC)** | **X** | | **X** | | Formula propuestas técnico-económicas, suministra el presupuesto detallado y atiende observaciones. |
| **Gestor B2B [ID: 83]** | | | **X** | **X** | Verifica consistencia de partidas valorizadas e impacto en clientes corporativos. |
| **API Externa SMART Sisego** | | | | **X** | Sistema comercial receptor de confirmaciones y causales de rechazo de los estudios técnicos. |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `ID: 182` (`Bandeja Cotización Sisegos`).
- **Permiso Agrupador Padre:** `ID: 230` (`Cotización`).
- **Módulo Funcional:** `ID: 2` (Plan de Obra / Red Fija).
- **Perfiles Autorizados (SSOT):** `ADMINISTRADOR` (Perfil Administrador TDP [4]), `DISENO` (Perfil Diseño [9]), `EECC DISENO` / `GESTOR EECC PEXT` (Perfiles 19, 86), `GESTOR B2B` (Perfil Supervisor Planta Interna [83]), `IMPLANTACION_SISEGOS_GESTOR` (Perfil Ingeniero de Red Sisego [111]) y `TERRITORIO_INGENIERIA_GESTOR` (Perfil Auditor Financiero [145]).

### 1.5 Arquitectura de Descomposición en Subflujos Atómicos
Para evitar monolitos funcionales y habilitar el desarrollo desacoplado según el estándar INVEST, las operaciones de este macro-flujo se dividen en 4 subflujos especializados:

| Subflujo Especializado | Identificador | Archivo de Especificación | Endpoint / Recurso | Microhistoria INVEST |
|---|---|---|---|---|
| **1. Consulta y Filtrado Multicriterio** | `FL-FIJ-SUB-033-01` | [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_01_consulta_filtrado_cotizaciones_sisego.md) | `/filtrarCotizacionInd` | `HU-FIJ-033-01` |
| **2. Reasignación Territorial Central MDF** | `FL-FIJ-SUB-033-02` | [`subflujo_02_reasignacion_territorial_central_mdf.md`](bandeja_cotizacion_pin_sisego/subflujo_02_reasignacion_territorial_central_mdf.md) | `/updateEmpresaColab` | `HU-FIJ-033-02` |
| **3. Dictamen de Rechazo y Sync Sisego** | `FL-FIJ-SUB-033-03` | [`subflujo_03_dictamen_rechazo_sincronizacion_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_03_dictamen_rechazo_sincronizacion_sisego.md) | `/rechazarCotizacionSisego` | `HU-FIJ-033-03` |
| **4. Gobernanza Robot RPA y Tramas** | `FL-FIJ-SUB-033-04` | [`subflujo_04_gestion_bandera_robot_auditoria_tramas.md`](bandeja_cotizacion_pin_sisego/subflujo_04_gestion_bandera_robot_auditoria_tramas.md) | `/cambiarFlgRobotCoti` | `HU-FIJ-033-04` |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Usuario autenticado en el portal corporativo con asignación activa del Permiso DB `182`.
2. Existencia de expedientes de cotización en base de datos (`cotizacion_analisis`, `planobra`) en estados operativos `PDT COTIZACION` o `COTIZADO`.
3. Conectividad síncrona disponible con el servicio web `rechazarEstudios` de la API SMART Sisego.

### 2.2 Catálogo de Dominio y Zonificación
- **Catálogo de Centrales Telefónicas (MDF) y EECC:** Mapeo territorial de centrales técnicas y contratas autorizadas para atención de planta externa.
- **Catálogo de Causales de Rechazo:** Parámetros normativos bajo la tabla `FLG_MOTIVO_RECHAZO_COTIZACION` homologados con el catálogo comercial de Sisego.

### 2.3 Matriz de Transición de Estados
| Estado Origen | Evento / Acción | Estado Destino | Condición / Regla de Validación |
| :--- | :--- | :--- | :--- |
| `PDT COTIZACION` | Envío de presupuesto por EECC | `COTIZADO / EN REVISION` | Registro de costos MO y MAT mayores a cero. |
| `PDT COTIZACION` | Reasignación de Central MDF | `PDT COTIZACION` | Actualización de MDF y EECC; conserva el estado. |
| `PDT COTIZACION` | Rechazo técnico confirmado | `CANCELADO / RECHAZADO [3]` | Aprobación exitosa del WS `rechazarEstudios` de Sisego. |
| `COTIZADO` | Aprobación de cotización | `APROBADO / EN DISENIO` | Habilitación para emisión de solicitud de Orden de Compra. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Modalidad 1: Consulta y Filtrado Multicriterio de Cotizaciones Individuales
Detallada en el [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_01_consulta_filtrado_cotizaciones_sisego.md). El usuario autorizado accede a `/getBandejaCotizacionIndividual` y ejecuta consultas sobre 7 dimensiones (Subproyecto, Situación, EECC, Sisego, Cotización, Fechas desde/hasta), desplegando la grilla reactiva `#data-table` con 18 columnas valorizadas con desglose de MO, MAT y totales.

### 3.2 Modalidad 2: Reasignación de Central Telefónica (MDF) y Empresa Colaboradora
Detallada en el [`subflujo_02_reasignacion_territorial_central_mdf.md`](bandeja_cotizacion_pin_sisego/subflujo_02_reasignacion_territorial_central_mdf.md). Permite ajustar la adjudicación operativa abriendo el modal `#modalEditarEmpresaColab`, seleccionando la nueva central MDF en `#cmbMdf`, determinando desasistidamente la nueva contratista asignada y persistiendo atómicamente el cambio territorial.

### 3.3 Modalidad 3: Dictamen de Rechazo Formal con Sincronización a API Sisego
Detallada en el [`subflujo_03_dictamen_rechazo_sincronizacion_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_03_dictamen_rechazo_sincronizacion_sisego.md). Permite desestimar requerimientos inviables abriendo `#modalRechazo`, seleccionando causal normativa y comentario obligatorio, y disparando una transacción distribuida protegida con la API Sisego (`rechazarEstudios`) con confirmación local o reversión mandatoria.

### 3.4 Modalidad 4: Gobernanza de Bandera Robot RPA y Auditoría Forense de Tramas
Detallada en el [`subflujo_04_gestion_bandera_robot_auditoria_tramas.md`](bandeja_cotizacion_pin_sisego/subflujo_04_gestion_bandera_robot_auditoria_tramas.md). Permite conmutar la bandera `flg_robot` para habilitar o suspender la atención automatizada por bots RPA, examinar la justificación histórica de rechazos en `#modalobsRechazo` e inspeccionar payloads de integración en `#modalTrama`.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Consola de Cotización Sisego"]) --> VerificarAcceso["Verificar Autenticación y Permiso DB 182"]
    VerificarAcceso --> DesplegarConsola["Desplegar Consola y Formulario de Búsqueda Multicriterio"]
    
    DesplegarConsola --> SeleccionarAccion{"¿Operación Solicitada por el Gestor?"}
    
    SeleccionarAccion -- "Filtrar Cartera" --> Flujo01["Subflujo 01: Consulta y Filtrado Multicriterio"]
    SeleccionarAccion -- "Reasignar MDF / EECC" --> Flujo02["Subflujo 02: Reasignación Territorial Central MDF"]
    SeleccionarAccion -- "Rechazar Cotización" --> Flujo03["Subflujo 03: Dictamen de Rechazo y Sync Sisego"]
    SeleccionarAccion -- "Gestión Robot / Tramas" --> Flujo04["Subflujo 04: Gobernanza Robot RPA y Auditoría"]
    
    Flujo01 --> FinConsola(["🔴 Fin: Cartera Visualizada"])
    Flujo02 --> FinConsola
    Flujo03 --> FinConsola
    Flujo04 --> FinConsola
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP
    participant UI as Consola Web (/getBandejaCotizacionIndividual)
    participant Backend as Controlador C_bandeja_cotizacion_individual
    participant Repositorio as Repositorio Base de Datos
    participant API as API SMART Sisego (rechazarEstudios)

    Gestor->>UI: Acceso a consola con Permiso DB 182
    UI->>Backend: Inicializar catálogos y grilla
    Backend->>Repositorio: Consultar subproyectos, centrales y estados
    Repositorio-->>Backend: Retorna datos maestros
    Backend-->>UI: Despliega consola interactiva y grilla con 18 columnas
    
    alt Operación: Reasignar Central MDF
        Gestor->>UI: Modifica central MDF en modal
        UI->>Backend: Transmite /updateEmpresaColab
        Backend->>Repositorio: Actualiza central y contrata zonificada
        Backend-->>UI: Retorna grilla actualizada
    else Operación: Rechazar Cotización
        Gestor->>UI: Confirma rechazo con motivo y comentario
        UI->>Backend: Transmite /rechazarCotizacionSisego
        Backend->>API: Invoca servicio rechazarEstudios
        API-->>Backend: Confirma recepción exitosa
        Backend->>Repositorio: Confirma cancelación atómica y bitácoras
        Backend-->>UI: Notifica devolución conforme a Sisego
    else Operación: Conmutar Robot RPA
        Gestor->>UI: Clic en control de robot
        UI->>Backend: Transmite /cambiarFlgRobotCoti
        Backend->>Repositorio: Alterna bandera flg_robot
        Backend-->>UI: Actualiza estado robot en pantalla
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Cotizaciones y Selectores de Filtrado
- `#selectSubProyecto`: Selector desplegable de subproyectos de red fija.
- `#selectSituacion`: Filtro por estado operativo del expediente.
- `#selectEECC`: Selector de empresa colaboradora asignada.
- `#inputSisego`: Campo de búsqueda directa por identificador Sisego.
- `#data-table`: Grilla reactiva con 18 columnas valorizadas (Itemplan, Sisego, Costo MO, Costo MAT, Total, Central, Estado, Acciones).

### 5.2 Diálogos Modales y Disparadores UI
- `#modalEditarEmpresaColab`: Modal de reasignación territorial con selector `#cmbMdf`.
- `#modalRechazo`: Modal de dictamen de rechazo con selector de motivo normativo y área de texto para sustento técnico.
- `#modalobsRechazo`: Modal de solo lectura para consulta de motivo y justificación de rechazo histórico.
- `#modalTrama`: Modal de auditoría forense con grilla `#dtTrama` para inspección de payloads Sisego/SigoPlus.

### 5.3 Controladores, Vistas y Modelos Backend
- **Controlador Legacy:** `cf_cotizacion/C_bandeja_cotizacion_individual.php`
- **Vista Legacy:** `vf_cotizacion/v_bandeja_cotizacion_individual.php`
- **Modelo SQL Legacy:** `mf_cotizacion/m_bandeja_cotizacion_individual.php`
- **Operaciones:**
  - `index()`: Valida permiso DB 182 (Padre 230), inicializa catálogos y carga grilla inicial.
  - `filtrarCotizacionInd()`: Ejecuta consulta SQL relacional filtrada por 7 dimensiones y devuelve JSON para `#data-table`.
  - `getMotivoRechazoCotizacion()`: Recupera combo de causales de rechazo parametrizadas.
  - `rechazarCotizacionSisego()`: Orquesta la transacción local en `planobra` y la invocación a la API externa de Sisego.
  - `updateEmpresaColab()`: Actualiza la central MDF y reasigna la EECC del cluster.
  - `cambiarFlgRobotCoti()`: Alterna la bandera de automatización RPA del expediente.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Caducidad de la sesión activa del usuario en portal | `MSG-FIJ-761` | `Sesión de usuario expirada` | Seguridad y Accesos | Redirige al login bloqueando operaciones transaccionales | "Su sesión ha caducado. Recargue la página y vuelva a iniciar sesión." |
| Perfil sin permiso asignado para cotización de Sisegos | `MSG-FIJ-762` | `Perfil sin autorización para bandeja PIN Sisego` | Seguridad y Accesos | Deniega la carga de la vista y emite alerta de seguridad | "Acceso denegado: Se requiere Permiso DB 182 para gestionar cotizaciones individuales de Sisegos." |
| Búsqueda sin registros coincidentes en base de datos | `MSG-FIJ-763` | `DATA_NOT_FOUND` | Gestión de Operaciones | Limpia la grilla desplegando mensaje informativo | "No se encontraron cotizaciones individuales que coincidan con los filtros ingresados." |
| Intento de rechazo sin completar causal o comentario | `MSG-FIJ-764` | `VAL_REQUIRED_RECHAZO` | Validación Funcional | Bloquea el envío y resalta campos obligatorios en modal | "Debe seleccionar un motivo normativo y redactar un comentario para rechazar la cotización." |
| API SMART no responde o reporta fallo de hosting Sisego | `MSG-FIJ-765` | `API_SMART_TIMEOUT_500` | Integraciones Externas | Ejecuta reversión local y asienta incidente en log_sigoplus | "Error de comunicación con el servicio externo de Sisego. No se pudo registrar el rechazo." |
| Confirmación transaccional local y remota exitosa | `MSG-FIJ-766` | `EXIT_SUCCESS` | Gestión de Operaciones | Confirma estado cancelado en base de datos y refresca grilla | "La cotización ha sido rechazada exitosamente y devuelta al sistema comercial Sisego." |
| Persistencia exitosa del nuevo centro operativo MDF | `MSG-FIJ-767` | `UPDATE_MDF_SUCCESS` | Gestión de Operaciones | Actualiza central y contrata, emitiendo notificación | "La asignación de central MDF y empresa colaboradora fue actualizada correctamente." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso al módulo exige autenticación activa y asignación del Permiso DB `182` bajo el permiso padre `230`.
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda modificación de estado, reasignación o rechazo debe registrar usuario, marca de tiempo y estado previo en bitácoras.
- **RN-FIJ-001 (Invariante de Estados de Itemplan):** Las cotizaciones se rigen por la máquina de estados de Red Fija, impidiendo transiciones inválidas desde estados terminales.
- **RN-FIJ-002 (Control de Presupuesto y Partidas):** La evaluación técnica debe contrastar precios unitarios de partidas paquetizadas contra los baremos aprobados.
- **RN-FIJ-013 (Sincronización Bidireccional con SMART Sisego):** Ninguna cotización Sisego puede darse por rechazada o cancelada localmente sin la confirmación síncrona positiva del servicio web comercial.
- **RN-FIJ-015 (Validación de Evidencias Técnicas):** Toda cotización debe adjuntar archivos de sustentación y planimetría para sustentar los metrados de mano de obra y materiales.
- **RN-FIJ-016 (Auditoría de Reasignaciones Territoriales):** El cambio de central telefónica MDF actualiza de forma obligatoria y consistente la EECC responsable del expediente.
- **RN-FIJ-017 (Inmutabilidad de Expedientes Cancelados):** Un expediente rechazado y notificado a Sisego no admite modificaciones posteriores en sus montos o partidas.
- **RN-FIJ-018 (Transaccionalidad Distribuida Two-Phase Commit):** Ante cualquier fallo en la comunicación con la API externa, la transacción de base de datos local ejecuta reversión mandatoria.
- **RN-FIJ-019 (Integridad de Costos Totales):** El costo total de la cotización debe equivaler exactamente a la suma del costo de materiales (`costo_materiales`) más el costo de mano de obra (`costoTotalMo`).
- **RN-FIJ-020 (Gobernanza de Indicador Robot):** La activación o desactivación de la bandera Robot restringe o autoriza el procesamiento automático de la cotización por bots RPA.
- **RN-FIJ-026 (Causal Normativa de Devolución Sisego):** El rechazo requiere asociar un código de motivo homologado entre el catálogo de PlanObra y el catálogo comercial de Sisego.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones Individuales [HU-FIJ-033-01]
* **Propósito Operativo:** Proveer una consola interactiva para consultar, filtrar y monitorear la cartera de cotizaciones individuales derivadas de requerimientos Sisego, visualizando costos MO/MAT, central MDF y estado operativo.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `182`. Criterios de búsqueda opcionales por subproyecto, EECC, jefatura, Sisego, cluster y fechas.
* **Lógica de Decisión y Reglas de Negocio:** Consulta relacional uniendo cotización, obra y central. Calcula totales presupuestales consolidando MO y MAT. Renderiza grilla reactiva con paginación y exportación de datos.
* **Resultado y Efecto de Negocio:** Despliegue de la cartera de cotizaciones y visualización consolidada de importes económicos.
* 📌 **Traza Legacy:** Detallado en [`subflujo_01_consulta_filtrado_cotizaciones_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_01_consulta_filtrado_cotizaciones_sisego.md).

#### Capacidad 2: Reasignación Territorial de Central Telefónica MDF y Contratista [HU-FIJ-033-02]
* **Propósito Operativo:** Permitir la modificación de central telefónica (MDF) y la adjudicación desasistida de la contratista responsable para optimizar la cobertura técnica.
* **Criterios de Entrada:** Selección de una cotización en grilla `/getBandejaCotizacionIndividual`.
* **Lógica de Decisión y Reglas de Negocio:** Captura la nueva central MDF, determina la contrata zonificada según matriz de cobertura y persiste atómicamente la actualización en `planobra` y `cotizacion_analisis`.
* **Resultado y Efecto de Negocio:** Expediente reasignado territorialmente y visible para la nueva contrata asignada.
* 📌 **Traza Legacy:** Detallado en [`subflujo_02_reasignacion_territorial_central_mdf.md`](bandeja_cotizacion_pin_sisego/subflujo_02_reasignacion_territorial_central_mdf.md).

#### Capacidad 3: Dictamen de Rechazo Formal y Sincronización con API Sisego [HU-FIJ-033-03]
* **Propósito Operativo:** Devolver formalmente cotizaciones inviables hacia el sistema comercial SMART / Sisego bajo una transacción distribuida protegida con confirmación atómica o reversión local.
* **Criterios de Entrada:** Selección de cotización en grilla, captura de causal normativa y justificación técnica.
* **Lógica de Decisión y Reglas de Negocio:** Invoca síncronamente al WS `rechazarEstudios` de Sisego. Si la API confirma con éxito, consolida el estado cancelado (estado Cancelado [ID: 3]) y bitácoras; si falla, ejecuta reversión atómica preservando el estado original.
* **Resultado y Efecto de Negocio:** Devolución vinculante a Sisego y liberación de la cartera operativa sin riesgo de inconsistencia entre plataformas.
* 📌 **Traza Legacy:** Detallado en [`subflujo_03_dictamen_rechazo_sincronizacion_sisego.md`](bandeja_cotizacion_pin_sisego/subflujo_03_dictamen_rechazo_sincronizacion_sisego.md).

#### Capacidad 4: Gobernanza de Bandera Robot RPA y Auditoría Forense de Tramas [HU-FIJ-033-04]
* **Propósito Operativo:** Conmutar el indicador de atención robótica por bots RPA y proveer inspección forense de motivos históricos de rechazo y tramas de integración.
* **Criterios de Entrada:** Selección de una cotización para alternar robot, consultar observación de rechazo o inspeccionar tramas en grilla.
* **Lógica de Decisión y Reglas de Negocio:** Alterna la bandera `flg_robot` en base de datos; despliega en ventanas modales los datos de rechazo y el payload de comunicación registrado en `log_tramas_sigoplus`.
* **Resultado y Efecto de Negocio:** Control fino sobre la automatización de procesos y respaldo probatorio técnico ante auditorías de integración.
* 📌 **Traza Legacy:** Detallado en [`subflujo_04_gestion_bandera_robot_auditoria_tramas.md`](bandeja_cotizacion_pin_sisego/subflujo_04_gestion_bandera_robot_auditoria_tramas.md).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Sistema Comercial SMART Sisego:** Recibe las notificaciones de rechazo para actualizar la orden de servicio comercial ante el cliente.
2. **Consola de Detalle de Obra (`/detallePI`):** Recibe los expedientes aprobados para la formalización del diseño y apertura de Itemplan.
3. **Módulo de Gestión de Contratistas:** Recibe las reasignaciones de cartera entre empresas colaboradoras.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Multicriterio de Cotizaciones por Subproyecto (Happy Path)**
  * **Dado que** el Gestor de Obra accede con Permiso DB `182` a `/getBandejaCotizacionIndividual`,
  * **Cuando** selecciona un subproyecto en `#selectSubProyecto` y pulsa *"Buscar"*,
  * **Entonces** el sistema consulta los registros coincidentes y despliega en la grilla `#data-table` las cotizaciones con sus costos valorizados MO/MAT y estado actual.

* **Escenario 2: Reasignación Territorial Exitosa de Central MDF**
  * **Dado que** un expediente requiere ajuste de cobertura técnica,
  * **Cuando** el gestor selecciona una nueva central en `#cmbMdf` y pulsa Guardar,
  * **Entonces** el sistema actualiza la central y contrata en base de datos, refresca la grilla y emite `MSG-FIJ-767`.

* **Escenario 3: Rechazo Exitoso de Cotización con Sincronización a Sisego**
  * **Dado que** el gestor evalúa una cotización técnicamente inviable,
  * **Cuando** selecciona la causal de rechazo, ingresa el comentario sustentatorio y confirma la acción,
  * **Entonces** el sistema invoca la API SMART Sisego, recibe respuesta conforme, actualiza el estado a cancelado en base de datos emitiendo `MSG-FIJ-766` y refresca la bandeja.

* **Escenario 4: Conmutación de Bandera Robot RPA**
  * **Dado que** el operador visualiza un expediente en la grilla,
  * **Cuando** acciona el control de robot en la fila de la cotización,
  * **Entonces** el sistema alterna la bandera `flg_robot`, actualiza el indicador visual y autoriza o suspende el procesamiento automatizado por bots.
