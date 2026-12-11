---
flow_id: "FL-FIJ-RT-VALCOTI"
name: "Flujo Oficial de Validación de Cotización RED"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 115
permission_parent_id: 230
module_id: 2
route: "/valCoti"
legacy_controller: "cf_cotizacion/C_validar_cotizacion"
legacy_view: "vf_cotizacion/v_validar_cotizacion"
legacy_model: "mf_cotizacion/m_validar_cotizacion"
parent_epic: "HL-133"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md"
child_stories:
  - "HU-FIJ-042-01"
  - "HU-FIJ-042-02"
  - "HU-FIJ-042-03"
  - "HU-FIJ-042-04"
  - "HU-FIJ-042-05"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC - INFORMADO)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-VAL-01"
  - "RN-VAL-02"
  - "RN-VAL-03"
  - "RN-VAL-04"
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
    - "HU-FIJ-042-01"
    - "HU-FIJ-042-02"
    - "HU-FIJ-042-03"
    - "HU-FIJ-042-04"
    - "HU-FIJ-042-05"
legacy_trace:
  route: "/valCoti"
  controller: "C_validar_cotizacion"
  method: "index"
  permission_db_id: 115
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_validar_cotizacion"]
---

# Flujo Oficial de Validación de Cotización RED (`/valCoti`)

> **Identificador del Flujo:** `FL-FIJ-RT-VALCOTI`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_validar_cotizacion.php`  
> **Permiso DB:** Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). | **Ruta:** `/valCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-042-01`, `HU-FIJ-042-02`, `HU-FIJ-042-03`, `HU-FIJ-042-04`, `HU-FIJ-042-05`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-VAL-01`, `RN-VAL-02`, `RN-VAL-03`, `RN-VAL-04`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El macro-módulo **Validación de Cotización RED** (`/valCoti`) orquesta la consola de fiscalización técnica, presupuestal y de compras sobre las cotizaciones formuladas y remitidas por las empresas colaboradoras (EECC) desde el módulo de registro (`/reCoti`). Permite al Gestor Integratel de Telefónica auditar la evidencia documental y memorias de cálculo, comprobar la disponibilidad presupuestal en las estructuras financieras (Elementos PEP para CAPEX o Cuentas OPEX con Centro de Costos para OPEX) y emitir un dictamen formal resolutivo mediante tres caminos de decisión mutuamente excluyentes (Devolución para subsanación, Aprobación con emisión de Solicitud de OC en SAP ERP, o Rechazo terminal con cancelación de obra).

Conforme al estándar de desacoplamiento INVEST (`descomponer-flujo-subprocesos`), este proceso complejo se descompone en cinco (5) subprocesos atómicos especializados alojados en [`validar_cotizacion_red/`](validar_cotizacion_red/):

| N° Subproceso / Modalidad | Endpoint AJAX / Ruta | Documento Atómico Detallado | Capacidad INVEST |
|:---:|---|---|:---:|
| **Subproceso 1: Búsqueda y Grilla** | `/valCoti` (`filtrarTabla`) | [`subflujo_01_consulta_filtrado_bandeja_validacion.md`](validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md) | `HU-FIJ-042-01` |
| **Subproceso 2: Auditoría de Evidencias** | `/valCoti/evidencias` | [`subflujo_02_auditoria_descarga_expediente_evidencias.md`](validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md) | `HU-FIJ-042-02` |
| **Subproceso 3: Aprobación y OC SAP** | `/validarCotizacion` (`accion = 1`) | [`subflujo_03_aprobacion_cotizacion_emision_oc_sap.md`](validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md) | `HU-FIJ-042-03` |
| **Subproceso 4: Devolución a Contrata** | `/validarCotizacion` (`accion = 3`) | [`subflujo_04_devolucion_cotizacion_subsanacion_eecc.md`](validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md) | `HU-FIJ-042-04` |
| **Subproceso 5: Rechazo y Cancelación** | `/validarCotizacion` (`accion = 2`) | [`subflujo_05_rechazo_definitivo_cancelacion_obra.md`](validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md) | `HU-FIJ-042-05` |

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación con Permiso DB 115 y consulta de obras cotizadas en `/valCoti`.
- **Fin del Flujo:** Salida del expediente de la bandeja tras dictamen resolutivo (Devuelto a `/reCoti`, Aprobado y derivado a compras SAP, o Cancelado definitivamente) con asiento inmutable en `log_cotizacion` y `log_validacion_cotizacion`.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | Gestor Integratel TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core (Sistema Orquestador) | Módulo SAP ERP / Compras |
|---|:---:|:---:|:---:|:---:|
| **1. Búsqueda y Grilla de Validación** | **A / R** | - | **S** (Aplica filtros y renderiza 14 columnas) | - |
| **2. Auditoría Documental de Evidencias** | **A / R** | I (Sustentante) | **S** (Transmite archivo técnico seguro) | - |
| **3. Dictamen de Aprobación y OC SAP** | **A / R** | I (Notificado) | **S** (Valida PEP/OPEX, persiste costos y log 8) | **I / R** (Recibe Solicitud OC) |
| **4. Dictamen de Devolución a Contrata** | **A / R** | **I** (Recibe para subsanar) | **S** (Conmuta a DEVUELTO y log 7) | - |
| **5. Dictamen de Rechazo Definitivo** | **A / R** | I (Notificado) | **S** (Conmuta a CANCELADO y log 6) | - |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado y con asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92).
2. Itemplan en estado inicial `Pre Registro` (estado Pendiente de Validación [ID: 8] según catálogo maestro oficial SSOT `catalogo_maestro_fija.json`) con cotización enviada por la contrata (`planobra_cotizacion.estado = '3'`: enviado para revisión).
3. Existencia de archivo técnico de evidencia en almacenamiento seguro (`RN-VAL-04`).
4. Para aprobación: importe de Mano de Obra `monto_mo > 0` (`MSG-FIJ-843`), ausencia de solicitud de compra previa (`MSG-FIJ-844`) y disponibilidad presupuestal comprobada: saldo PEP suficiente o quiebre presupuestal (`flg_red_quiebre = 1`) para obras CAPEX (`flg_opex = 1`), o saldo en Cuenta OPEX asignada para obras OPEX (`flg_opex = 2`).

### 2.2 Ciclo de Vida y Transiciones de la Validación
```text
┌─────────────────────────────────────────────────────────────┐
│          BANDEJA DE VALIDACIÓN COTIZACIÓN RED               │
│                (/valCoti - Gestor TDP)                      │
└──────────────────────────────┬──────────────────────────────┘
                               │
       ┌───────────────────────┼───────────────────────┐
       │                       │                       │
       ▼                       ▼                       ▼
┌──────────────┐        ┌──────────────┐        ┌──────────────┐
│  OPCIÓN 1:   │        │  OPCIÓN 2:   │        │  OPCIÓN 3:   │
│   DEVOLVER   │        │   APROBAR    │        │   RECHAZAR   │
└──────┬───────┘        └──────┬───────┘        └──────┬───────┘
       │                       │                       │
       ▼                       ▼                       ▼
Modal SweetAlert        Modal SweetAlert        Modal SweetAlert
Motivo Obligatorio      Confirmación Irrev.     Justificación Oblig.
(Máx. 500 car.)                                 (Máx. 500 car.)
       │                       │                       │
       ▼                       ▼                       ▼
Retorna a /reCoti       Genera Solicitud OC     planobra.idEstadoPlan
para subsanación        Automática en SAP       transmuta a CANCELADO
por la EECC             y pasa a compras        (6) (Cierre de ciclo)
```

---

## 3. Operativa Secuencial de la Consola Orquestadora

### 3.1 Apertura y Distribución de Acciones
1. El usuario accede a la ruta `/valCoti`.
2. El sistema valida los privilegios del perfil (Permiso DB 115) y renderiza la consola con los filtros paramétricos y la grilla DataTables de 14 columnas.
3. El operador interactúa con los módulos y controles especializados según la fase de evaluación:
   - Para **Búsqueda y Filtrado Paramétrico**, se activa el subflujo normativo [`subflujo_01_consulta_filtrado_bandeja_validacion.md`](validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md).
   - Para **Auditoría Documental de Metrados**, se activa el subflujo normativo [`subflujo_02_auditoria_descarga_expediente_evidencias.md`](validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md).
   - Para **Dictamen de Aprobación y Solicitud de OC**, se activa el subflujo normativo [`subflujo_03_aprobacion_cotizacion_emision_oc_sap.md`](validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md).
   - Para **Dictamen de Devolución a Contrata**, se activa el subflujo normativo [`subflujo_04_devolucion_cotizacion_subsanacion_eecc.md`](validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md).
   - Para **Dictamen de Rechazo Definitivo**, se activa el subflujo normativo [`subflujo_05_rechazo_definitivo_cancelacion_obra.md`](validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Consola de Validación RED"]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarBandeja["Cargar Grilla de Cotizaciones por Validar (Subflujo 01)"]
    
    CargarBandeja --> SeleccionAccion{"¿Qué Acción Ejecuta el Gestor TDP?"}
    
    SeleccionAccion -- "Auditar Evidencias" --> Sub02["Derivar a Subflujo 02: Descarga y Auditoría Documental"]
    SeleccionAccion -- "Aprobar Cotización" --> Sub03["Derivar a Subflujo 03: Aprobación y Solicitud OC SAP"]
    SeleccionAccion -- "Devolver a Contrata" --> Sub04["Derivar a Subflujo 04: Devolución para Subsanación"]
    SeleccionAccion -- "Rechazar Obra" --> Sub05["Derivar a Subflujo 05: Rechazo y Cancelación Terminal"]
    
    Sub02 --> CargarBandeja
    Sub04 --> RetornoReCoti["Expediente Retorna a Bandeja /reCoti"]
    Sub05 --> FinCancelado(["🔴 Fin: Obra Cancelada Terminalmente"])
    Sub03 --> FinAprobado(["🔴 Fin: Obra Pasa a Gestión de Compras SAP"])
    RetornoReCoti --> FinDevuelto(["🔴 Fin: Obra en Espera de Subsanación por EECC"])
```

### 4.2 Diagrama de Secuencia E2E del Orquestador
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel TDP Perfil Gestor de Cotizaciones / TDP [92]
    participant UI as Consola Web (/valCoti)
    participant Core as HubLean Core Orquestador
    participant Subflows as Subflujos Especializados (01 al 05)
    participant DB as Base de Datos Transaccional
    participant SAP as Módulo Solicitudes OC / SAP ERP

    Gestor->>UI: Accede a /valCoti y aplica filtros
    UI->>Subflows: Inicia Subflujo 01 (/valCoti)
    Subflows->>DB: Consulta cotizaciones en pre-registro (estado Pendiente de Validación [ID: 8])
    DB-->>Subflows: Retorna expedientes pendientes
    Subflows-->>UI: Renderiza grilla de 14 columnas DataTables
    
    opt Auditoría Documental Previa
        Gestor->>UI: Clic en ícono de archivo (columna 1)
        UI->>Subflows: Inicia Subflujo 02 (/valCoti/evidencias)
        Subflows-->>Gestor: Descarga archivo de evidencia y sustento
    end
    
    alt Dictamen Opción 1: Aprobación
        Gestor->>UI: Clic en check y confirma modal irreversible
        UI->>Subflows: Inicia Subflujo 03 (/validarCotizacion accion=1)
        Subflows->>DB: Valida presupuesto (PEP o Cuenta OPEX) y costos
        Subflows->>SAP: Genera Solicitud de Creación de OC
        Subflows-->>UI: Retira obra de bandeja y confirma aprobación
    else Dictamen Opción 2: Devolución
        Gestor->>UI: Clic en flecha curva e inserta motivo (máx. 500 car.)
        UI->>Subflows: Inicia Subflujo 04 (/validarCotizacion accion=3)
        Subflows->>DB: Actualiza planobra_cotizacion a DEVUELTO y asienta log 7
        Subflows-->>UI: Retira obra de /valCoti y la deriva a /reCoti
    else Dictamen Opción 3: Rechazo
        Gestor->>UI: Clic en equis e inserta justificación (máx. 500 car.)
        UI->>Subflows: Inicia Subflujo 05 (/validarCotizacion accion=2)
        Subflows->>DB: Conmuta planobra a CANCELADO (estado Rechazado/Cancelado [ID: 6]) y asienta log 6
        Subflows-->>UI: Retira obra de bandeja y culmina ciclo
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Validación y Filtros
- `#txtItemPlan`: Campo de texto libre para búsqueda por código de obra.
- `#cboEmpresaColab`: Selector de Empresa Colaboradora.
- `#cboProyecto`: Selector maestro de proyectos de Red Fija.
- `#cboSubProyecto`: Selector en cascada de subproyecto dependiente.
- `#btnBuscar`: Disparador de consulta asíncrona.
- `#data-table`: Contenedor principal de la grilla canónica de 14 columnas DataTables.

### 5.2 Diálogos Modales SweetAlert de Resolución
- `Motivo de devolucion`: Modal con requerimiento de ingresar motivo de devolución de máximo 500 caracteres obligatorio (`[ Si, devolver! ]`).
- `Está seguro de Aprobar la Cotizacion?`: Modal de advertencia irreversible (`[ Si, aceptar! ]`).
- `Motivo de rechazo`: Modal con requerimiento de ingresar motivo de rechazo de máximo 500 caracteres obligatorio (`[ Si, rechazar! ]`).

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión Activa** | `MSG-FIJ-841` | Sesión inactiva o expirada en el sistema | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de login | `"Su sesión ha expirado, ingrese nuevamente!!"` |
| **Permisos Insuficientes** | `MSG-FIJ-842` | Usuario sin rol autorizado ni Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92) | Seguridad y Accesos TI | Inhabilita controles y restringe renderizado | `"Acceso denegado: Se requiere Permiso DB 115: \"Validar Cotizacion RED\" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92) para validar cotización RED."` |
| **Mano de Obra en Cero** | `MSG-FIJ-843` | Importe de Mano de Obra igual a 0.00 | Validación Financiera | Interrumpe la aprobación y emite alerta | `"El monto de la Mano de Obra no puede Ser 0."` |
| **Solicitud de OC Previa** | `MSG-FIJ-844` | El Itemplan ya cuenta con trámite de compra | Control Presupuestal | Bloquea la duplicidad de solicitudes de compra | `"ya cuenta con una solicitud de creacion."` |
| **Motivo Vacío en Modal** | `MSG-FIJ-845` | Campo de devolución o rechazo en blanco | Control Operativo | SweetAlert bloquea confirmación | `"Debe ingresar un motivo."` |
| **Falta de Presupuesto PEP** | `MSG-FIJ-846` | Saldo temporal insuficiente sin quiebre | Control Presupuestal / Finanzas | Detiene la aprobación y lista PEPs sin saldo | `"No tiene presupuesto, verificar."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Requiere sesión activa y asignación obligatoria del Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra Perfil Gestor de Cotizaciones / TDP [92].
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo dictamen resolutivo (Devolver, Aprobar, Rechazar) queda registrado inmutablemente en `log_cotizacion` y `log_validacion_cotizacion`.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El Itemplan debe encontrarse en estado inicial `Pre Registro` (estado Pendiente de Validación [ID: 8] según `catalogo_maestro_fija.json`) para admitir validación.
- **`RN-FIJ-002` (Aprobación Obligatoria de Cotización por Integratel):** Ningún Itemplan de Red Fija puede avanzar a la creación de Solicitud de OC en SAP sin la aprobación formal del Gestor TDP.
- **`RN-VAL-01` (Protocolo de Devolución a la Contrata):** Exige motivo obligatorio de máximo 500 caracteres, conmuta `planobra_cotizacion` a estado devuelto (`estado = '5'`) y retorna la obra a `/reCoti`.
- **`RN-VAL-02` (Aprobación Irreversible y Disparo de Solicitud de OC):** Actualiza `planobra_cotizacion` a aprobado (`estado = '4'`), consolida costos en `planobra`, genera automáticamente la Solicitud de Creación de OC en SAP y conmuta la obra a pendiente de compras.
- **`RN-VAL-03` (Rechazo Definitivo y Cancelación de Obra):** Exige justificación técnica obligatoria (máx. 500 caracteres), transmuta el Itemplan a `Cancelado` (estado Rechazado/Cancelado [ID: 6] según catálogo maestro) y actualiza `planobra_cotizacion` a estado rechazada (`estado = '6'`), cerrando de forma terminal el ciclo de vida del proyecto.
- **`RN-VAL-04` (Auditoría Previa Mandatoria de Evidencias):** El sistema garantiza la descarga y fiscalización del archivo de sustento adjunto antes de emitir la decisión resolutiva.

---

## 8. Criterios de Aceptación y Modelo INVEST

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente macro-flujo se descompone en cinco (5) capacidades operativas atómicas:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Cotizaciones por Validar [`HU-FIJ-042-01`]
* **Propósito Operativo:** Proveer al Gestor de Telefónica una grilla consolidada de 14 columnas DataTables con filtros en cascada para auditar y priorizar expedientes pendientes de validación.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB 115: "Validar Cotizacion RED" (Módulo: 2 - Red Fija, Menú Padre: 230 - Cotización). Perfiles autorizados: Gestor de Obra (92). Criterios de filtrado opcionales.
* **Lógica de Decisión y Reglas de Negocio:** Verifica privilegios RBAC, consulta obras en `Pre Registro` (estado Pendiente de Validación [ID: 8]) con cotización enviada (`planobra_cotizacion.estado = '3'`) y calcula sumatoria total exacta (`MO + MAT`).
* **Resultado y Efecto de Negocio:** Supervisión transparente de la cartera sujeta a dictamen resolutivo.
* 📌 **Traza Legacy de Verificación:** [`subflujo_01_consulta_filtrado_bandeja_validacion.md`](validar_cotizacion_red/subflujo_01_consulta_filtrado_bandeja_validacion.md) (Ruta `/valCoti`).

#### Capacidad 2: Auditoría Documental y Descarga de Expediente de Evidencias [`HU-FIJ-042-02`]
* **Propósito Operativo:** Permitir la descarga y fiscalización forense de archivos técnicos de sustento (PDF/ZIP) y costos por UIP para verificar concordancia física con los importes cotizados.
* **Criterios de Entrada:** Expediente en grilla `/valCoti`. Clic en ícono de descarga de la primera columna.
* **Lógica de Decisión y Reglas de Negocio:** Recupera binarios desde almacenamiento seguro y expone visor de Costo por UIP si la obra es de Emergencias (`idProyecto == 21`).
* **Resultado y Efecto de Negocio:** Respaldo documental mandatorio y mitigación de riesgos de sobrecosto.
* 📌 **Traza Legacy de Verificación:** [`subflujo_02_auditoria_descarga_expediente_evidencias.md`](validar_cotizacion_red/subflujo_02_auditoria_descarga_expediente_evidencias.md) (Ruta `/valCoti/evidencias`).

#### Capacidad 3: Dictamen de Aprobación y Emisión de Solicitud OC SAP [`HU-FIJ-042-03`]
* **Propósito Operativo:** Aprobar formalmente la propuesta económica, validando suficiencia presupuestal (PEP para CAPEX o Cuenta OPEX para OPEX) y disparando automáticamente la Solicitud de Creación de OC en SAP ERP.
* **Criterios de Entrada:** Clic en check y confirmación en modal SweetAlert irreversible (`[ Si, aceptar! ]`).
* **Lógica de Decisión y Reglas de Negocio:** Valida `monto_mo > 0`, ausencia de compras duplicadas, saldo temporal en PEP (o bifurcación de quiebre financiero 91) o en Cuenta OPEX, genera correlativo de Solicitud OC en SAP, actualiza `planobra_cotizacion` a aprobado (`estado = '4'`) y actualiza costos en `planobra`.
* **Resultado y Efecto de Negocio:** Compromiso formal de compras y pase a tramitación en SAP ERP.
* 📌 **Traza Legacy de Verificación:** [`subflujo_03_aprobacion_cotizacion_emision_oc_sap.md`](validar_cotizacion_red/subflujo_03_aprobacion_cotizacion_emision_oc_sap.md) (Ruta `/validarCotizacion` acción 1).

#### Capacidad 4: Devolución de Cotización a la Contrata para Subsanación [`HU-FIJ-042-04`]
* **Propósito Operativo:** Retornar expedientes con inconsistencias o sobrecostos hacia la empresa colaboradora con captura obligatoria de motivo en modal SweetAlert.
* **Criterios de Entrada:** Clic en ícono de retorno e inserción de motivo de devolución de máximo 500 caracteres.
* **Lógica de Decisión y Reglas de Negocio:** Validación preventiva de motivo obligatorio, actualización de `planobra_cotizacion` a estado devuelta (`estado = '5'`), asiento inmutable en log con acción 7 y transferencia de custodia hacia `/reCoti`.
* **Resultado y Efecto de Negocio:** Retroalimentación operativa estructurada y ciclo ágil de corrección.
* 📌 **Traza Legacy de Verificación:** [`subflujo_04_devolucion_cotizacion_subsanacion_eecc.md`](validar_cotizacion_red/subflujo_04_devolucion_cotizacion_subsanacion_eecc.md) (Ruta `/validarCotizacion` acción 3).

#### Capacidad 5: Rechazo Definitivo y Cancelación Terminal de Obra [`HU-FIJ-042-05`]
* **Propósito Operativo:** Desestimar y cancelar definitivamente proyectos técnica o financieramente inviables con justificación mandatoria en modal SweetAlert.
* **Criterios de Entrada:** Clic en ícono de rechazo e inserción de motivo de rechazo de máximo 500 caracteres.
* **Lógica de Decisión y Reglas de Negocio:** Validación de texto obligatorio, conmutación del estado general en `planobra.idEstadoPlan` a `6` (`Cancelado` según catálogo maestro oficial), actualización de `planobra_cotizacion` a estado `6` (`rechazada`), asiento en log con acción 6 y purga de bandejas activas.
* **Resultado y Efecto de Negocio:** Saneamiento de cartera y cierre terminal definitivo de obras no viables.
* 📌 **Traza Legacy de Verificación:** [`subflujo_05_rechazo_definitivo_cancelacion_obra.md`](validar_cotizacion_red/subflujo_05_rechazo_definitivo_cancelacion_obra.md) (Ruta `/validarCotizacion` acción 2).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Registro de Cotización RED (`/reCoti`):** Recibe las obras devueltas en situación `DEVUELTO` para subsanación.
2. **Módulo de Solicitudes OC SAP (`solicitud_orden_compra`):** Consume las solicitudes de compra generadas tras la aprobación.
3. **Módulo de Gestión de Quiebres:** Recibe expedientes aprobados bajo condición de quiebre financiero (`flg_red_quiebre = 1`, `idMotivo = 91`).

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Flujo Completo de Aprobación con Emisión de OC en SAP
* **Dado que** el Gestor TDP audita una cotización con presupuesto disponible en `/valCoti` (Elemento PEP o Cuenta OPEX),
* **Cuando** confirma el modal irreversible de aprobación (`[ Si, aceptar! ]`),
* **Entonces** el sistema actualiza `planobra_cotizacion` a aprobado (`estado = '4'`), genera automáticamente la Solicitud de Creación de OC en SAP ERP, actualiza costos en `planobra` y retira la obra de la bandeja.

#### Escenario 2: Devolución a la Contrata por Observaciones en Metrados
* **Dado que** el Gestor TDP detecta discrepancias en los sustentos técnicos de la obra,
* **Cuando** acciona el botón de devolución, inserta el motivo de devolución de máximo 500 caracteres y pulsa `[ Si, devolver! ]`,
* **Entonces** el sistema actualiza `planobra_cotizacion` a estado devuelta (`estado = '5'`), registra la bitácora con acción 7, retira la obra de `/valCoti` y la transfiere a `/reCoti`.

#### Escenario 3: Cancelación Terminal de Obra Inviable
* **Dado que** un requerimiento es dictaminado como inviable por Telefónica,
* **Cuando** el Gestor TDP pulsa rechazar, inserta el motivo de rechazo de máximo 500 caracteres y pulsa `[ Si, rechazar! ]`,
* **Entonces** el sistema conmuta el Itemplan a estado `Cancelado` (`planobra.estado Rechazado/Cancelado [ID: 6]`), actualiza `planobra_cotizacion` a estado `6` (rechazada), asienta el log con acción 6 y cierra definitivamente el ciclo de vida de la obra.
