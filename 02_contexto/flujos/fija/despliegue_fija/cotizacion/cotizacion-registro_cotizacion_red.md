---
flow_id: "FL-FIJ-RT-RECOTI"
name: "Registro Cotización RED"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/reCoti"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_registrar_cotizacion"
parent_epic: "HL-133"
child_flows:
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md"
  - "02_contexto/flujos/fija/despliegue_fija/cotizacion/registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md"
child_stories:
  - "HU-FIJ-040-01"
  - "HU-FIJ-040-02"
  - "HU-FIJ-040-03"
  - "HU-FIJ-040-04"
  - "HU-FIJ-040-05"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-COT-01"
  - "RN-COT-02"
  - "RN-COT-03"
  - "RN-COT-04"
  - "RN-COT-05"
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
    - "HU-FIJ-040-01"
    - "HU-FIJ-040-02"
    - "HU-FIJ-040-03"
    - "HU-FIJ-040-04"
    - "HU-FIJ-040-05"
legacy_trace:
  route: "/reCoti"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_registrar_cotizacion"]
---

# Registro de Cotización de Red Fija (`/reCoti`)

> **Identificador del Flujo:** `FL-FIJ-RT-RECOTI`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso ID:** `114` (Padre: `230`, Módulo: `2`) | **Ruta:** `/reCoti`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-040-01`, `HU-FIJ-040-02`, `HU-FIJ-040-03`, `HU-FIJ-040-04`, `HU-FIJ-040-05`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-002`, `RN-COT-01`, `RN-COT-02`, `RN-COT-03`, `RN-COT-04`, `RN-COT-05`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El macro-módulo **Registro de Cotización RED** (`/reCoti`) norma la consola colaborativa entre Telefónica (Integratel TDP) y las Empresas Colaboradoras (EECC) para la formulación presupuestal, carga de sustentos técnicos y despacho formal de cotizaciones de obras de Red Fija en estado de pre-registro (estado Pre-Registro [ID: 1]).

Con el propósito de cumplir rigurosamente el estándar INVEST y desacoplar este proceso complejo en capacidades atómicas y negociables, el flujo orquestador se descompone en cinco (5) subprocesos especializados, alojados en el directorio [`registro_cotizacion_red/`](registro_cotizacion_red/):

| N° Subproceso / Modalidad | Endpoint AJAX / Ruta | Documento Atómico Detallado | Capacidad INVEST |
|:---:|---|---|:---:|
| **Subproceso 1: Búsqueda y Grilla** | `/Cotizacion/buscar` | [`subflujo_01_consulta_grilla_cotizaciones_red.md`](registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md) | `HU-FIJ-040-01` |
| **Subproceso 2: Imputación y Evidencias** | `/insertEviCoti` | [`subflujo_02_imputacion_costos_carga_evidencias.md`](registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md) | `HU-FIJ-040-02` |
| **Subproceso 3: Derivación a Contrata** | `/sendToEC` | [`subflujo_03_derivacion_custodia_contrata.md`](registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md) | `HU-FIJ-040-03` |
| **Subproceso 4: Despacho a Validación** | `/sendCoti` | [`subflujo_04_despacho_bandeja_validacion.md`](registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md) | `HU-FIJ-040-04` |
| **Subproceso 5: Auditoría en Modal** | `/Cotizacion/historico` | [`subflujo_05_auditoria_historial_modal.md`](registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md) | `HU-FIJ-040-05` |

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación con Permiso DB `114` y consulta de obras en formulación económica en `/reCoti`.
- **Fin del Flujo:** Transición del expediente a situación `CON EVIDENCIA`, confirmación del envío formal hacia la bandeja de validación (`/validaCoti`), salida de la bandeja de registro y asiento inmutable en `log_cotizacion`.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | Gestor Integratel TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Búsqueda y Gestión de Cartera en Grilla** | **A / R** | **A / R** | **S** (Aplica filtros RBAC y renderiza grilla) |
| **2. Imputación de Costos y Evidencia Sanitizada** | **A / R** | **A / R** | **S** (Valida regex de nombre y persiste importes) |
| **3. Derivación Manual de Custodia a Contrata** | **A / R** | I | **S** (Aplica diálogo de confirmación y bloquea TDP) |
| **4. Despacho Formal a Validación Gerencial** | **A / R** | **A / R** | **S** (Transiciona a Cotizado y remueve de bandeja) |
| **5. Inspección Forense de Bitácora** | **A / R** | **A / R** | **S** (Recupera historial cronológico inmutable) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas
1. Operador autenticado con Permiso DB `114` activo.
2. Itemplan en estado inicial estado Pre-Registro [ID: 1] (`Pre Registro`).
3. Valores iniciales por defecto: `MONTO MO = 0.00`, `MONTO MAT = 0.00`, `TOTAL = 0.00`, `SITUACIÓN = SIN EVIDENCIA` (`RN-COT-01`).

### 2.2 Ciclo de Vida y Transiciones de la Columna SITUACIÓN
```text
┌─────────────────┐       Carga de Archivo + Montos       ┌─────────────────┐
│  SIN EVIDENCIA  │  ─────────────────────────────►   │  CON EVIDENCIA  │
└─────────────────┘                                       └─────────────────┘
         ▲                                                         │
         │                Devolución por Gestor TDP                │  Envío a Validación
         │               (Requiere Subsanar Sustento)              ▼
┌─────────────────┐                                       ┌─────────────────┐
│    DEVUELTO     │  ◄─────────────────────────────   │    EN REVISIÓN  │
└─────────────────┘                                       └─────────────────┘
                                                                   │
                                                          Aprobación TDP
                                                                   ▼
                                                          ┌─────────────────┐
                                                          │    APROBADO     │
                                                          └─────────────────┘
```

---

## 3. Operativa Secuencial de la Consola Orquestadora

### 3.1 Apertura y Distribución de Acciones
1. El usuario accede a la ruta `/reCoti`.
2. El sistema valida los privilegios del perfil (Permiso DB `114`) y renderiza la consola con la grilla de 16 columnas.
3. El operador interactúa con los módulos y controles especializados según la fase de la obra:
   - Para **Búsqueda y Filtrado**, se activa el subflujo normativo [`subflujo_01_consulta_grilla_cotizaciones_red.md`](registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md).
   - Para **Imputación de Costos y Evidencias**, se activa el subflujo normativo [`subflujo_02_imputacion_costos_carga_evidencias.md`](registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md).
   - Para **Derivación a Contrata**, se activa el subflujo normativo [`subflujo_03_derivacion_custodia_contrata.md`](registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md).
   - Para **Despacho a Validación**, se activa el subflujo normativo [`subflujo_04_despacho_bandeja_validacion.md`](registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md).
   - Para **Auditoría Forense en Modal**, se activa el subflujo normativo [`subflujo_05_auditoria_historial_modal.md`](registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md).

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Consola Registro Cotización RED]) --> Auth["Verificar Autenticación y Privilegios del Operador"]
    Auth --> CargarBandeja["Cargar Grilla de Obras en Pre-Registro (Subflujo 01)"]
    
    CargarBandeja --> SeleccionAccion{"¿Qué Acción Específica Ejecuta el Operador?"}
    
    SeleccionAccion -- "Capturar Costos y Evidencias" --> Sub02["Derivar a Subflujo 02: Imputación de Costos y Evidencias"]
    SeleccionAccion -- "Derivar Custodia a EECC" --> Sub03["Derivar a Subflujo 03: Derivación Manual a Contrata"]
    SeleccionAccion -- "Despachar a Validación" --> Sub04["Derivar a Subflujo 04: Despacho Formal a Validación"]
    SeleccionAccion -- "Consultar Historial" --> Sub05["Derivar a Subflujo 05: Auditoría Histórica en Modal"]
    
    Sub02 --> Conmutar["Actualizar Fila a CON EVIDENCIA"]
    Sub03 --> BloquearTDP["Fijar Etiqueta 'EECC' en Columnas para TDP"]
    Sub05 --> CierreModal["Cerrar Diálogo Modal y Volver a Grilla"]
    
    Conmutar --> CargarBandeja
    BloquearTDP --> CargarBandeja
    CierreModal --> CargarBandeja
    
    Sub04 --> Fin([🔴 Fin: Obra Transferida a Bandeja de Validación])
```

### 4.2 Diagrama de Secuencia E2E del Orquestador
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor TDP / Contrata EECC
    participant UI as Consola Web (/reCoti)
    participant Core as HubLean Core Orquestador
    participant Subflows as Subflujos Especializados (01 al 05)
    participant DB as Repositorio Base de Datos Transaccional

    Operador->>UI: Accede a /reCoti y ejecuta búsqueda
    UI->>Subflows: Inicia Subflujo 01 (/Cotizacion/buscar)
    Subflows->>DB: Consulta obras en pre-registro (estado = 1)
    DB-->>Subflows: Retorna expedientes de obra
    Subflows-->>UI: Renderiza grilla de 16 columnas DataTables
    
    alt Captura de Propuesta Económica
        Operador->>UI: Clic en lápiz de columna ACCIÓN
        UI->>Subflows: Inicia Subflujo 02 (/insertEviCoti)
        Subflows-->>UI: Conmuta situación a CON EVIDENCIA y activa ENVIAR
    end
    
    alt Derivación Manual a Contrata
        Operador->>UI: Clic en ENVIAR EECC
        UI->>Subflows: Inicia Subflujo 03 (/sendToEC)
        Subflows-->>UI: Transfiere custodia y fija etiqueta 'EECC' para TDP
    end
    
    alt Despacho Formal a Validación
        Operador->>UI: Clic en botón de avión (columna ENVIAR)
        UI->>Subflows: Inicia Subflujo 04 (/sendCoti)
        Subflows-->>UI: Transiciona a Cotizado y remueve obra de la bandeja
    end
    
    alt Inspección Forense en Modal
        Operador->>UI: Clic en icono de historial
        UI->>Subflows: Inicia Subflujo 05 (/Cotizacion/historico)
        Subflows-->>UI: Despliega bitácora en #modalLogCotizacion
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Cotizaciones y Selectores de Filtrado
- `#txtItemplan`: Campo de texto libre para búsqueda por código de obra.
- `#eecc`: Selector desplegable de Empresa Colaboradora.
- `#proyecto`: Selector maestro de macroproyecto.
- `#subProyecto`: Selector en cascada de subproyecto dependiente.
- `#btnBuscar`: Disparador de consulta asíncrona.
- `#contTabla`: Contenedor principal de la grilla de 16 columnas DataTables.

### 5.2 Diálogos Modales y Componentes de Formulario
- `REGISTRAR COTIZACIÓN`: Modal interactivo para imputación de montos MO/MAT.
  - `#inputMonto`: Campo de texto numérico para Mano de Obra.
  - `#inputMontoMat`: Campo de texto numérico para Materiales.
  - `edi-evidencias`: Componente Dropzone para subida de expediente técnico.
- `#modalSelectEECC`: Modal de confirmación para derivación manual a contrata.
- `#modalLogCotizacion`: Diálogo modal para visualización del historial inmutable de eventos.

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión Activa** | `MSG-FIJ-001` | Sesión inactiva o expirada en el sistema | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita controles y restringe visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Nombre de Archivo Inválido** | `MSG-FIJ-087` | Caracteres especiales, tildes o espacios en el nombre | Validación Funcional | Bloquea la subida en el componente Dropzone | `"Por favor, asegúrese de que el nombre del archivo no contenga caracteres especiales o tildes."` |
| **Intento de Envío Sin Sustento** | `MSG-FIJ-096` | Situación operativa diferente de CON EVIDENCIA | Validación Funcional | Mantiene botón deshabilitado y bloquea envío | `"La cotización debe encontrarse en estado CON EVIDENCIA y con montos válidos para poder ser enviada."` |
| **Error en Operación Transaccional** | `MSG-FIJ-097` | Error de base de datos en derivación o despacho | Soporte Técnico / Base de Datos | Revierte la operación y emite alerta de error | `"Error Interno"` |
| **Despacho Exitoso** | `MSG-FIJ-098` | Expediente derivado formalmente a validación | Gestión de Operaciones | Notifica éxito y retira la obra de la bandeja | `"La cotización fue enviada exitosamente a la bandeja de validación de Integratel."` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso a la consola exige autenticación activa y asignación del Permiso DB 114 bajo el agrupador 230.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Toda modificación de montos, subida de evidencias o despacho queda registrada inmutablemente en `log_cotizacion`.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El Itemplan debe encontrarse en estado inicial estado Pre-Registro [ID: 1] (`Pre Registro`) para admitir cotización.
- **`RN-FIJ-002` (Control de Presupuesto y Validación TDP):** Ninguna obra puede avanzar a la creación de Orden de Compra en SAP sin validación previa por Integratel TDP.
- **`RN-COT-01` (Inicialización y Valores por Defecto):** Toda obra nace con `MONTO MO = 0.00`, `MONTO MAT = 0.00`, `TOTAL = 0.00` y situación `SIN EVIDENCIA`.
- **`RN-COT-02` (Casuísticas de Derivación por Subproyecto):** Subproyectos con auto-derivación se asignan automáticamente a EECC (TDP ve `EECC`); otros admiten cotización directa o envío manual con confirmación modal.
- **`RN-COT-03` (Modalidades de Imputación Económica):** Permite ingreso numérico manual o consolidación por partidas PO según parametrización del subproyecto.
- **`RN-COT-04` (Sanitización Estricta de Nombre de Archivo):** Valida regex `^[a-zA-Z0-9._-]+$`; cualquier tilde, eñe o símbolo especial interrumpe el guardado.
- **`RN-COT-05` (Despacho Mandatorio a Validación):** La acción `ENVIAR` exige situación `CON EVIDENCIA` y `TOTAL > 0.00`, transicionando la obra a `/validaCoti`.

---

## 8. Criterios de Aceptación y Modelo INVEST

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente macro-flujo se descompone en cinco (5) capacidades operativas atómicas:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de Obras en Pre-Registro [`HU-FIJ-040-01`]
* **Propósito Operativo:** Brindar una grilla consolidada de 16 columnas para monitorear las obras de Red Fija que requieren costeo económico y sustento técnico.
* **Criterios de Entrada:** Usuario con Permiso DB `114`. Criterios de búsqueda opcionales.
* **Lógica de Decisión y Reglas de Negocio:** Aplica segregación RBAC por contrata, detecta reglas de auto-derivación y calcula sumatorias exactas en 16 columnas.
* **Resultado y Efecto de Negocio:** Supervisión transparente de obras en etapa de formulación presupuestal.
* 📌 **Traza Legacy de Verificación:** [`subflujo_01_consulta_grilla_cotizaciones_red.md`](registro_cotizacion_red/subflujo_01_consulta_grilla_cotizaciones_red.md) (Ruta `/Cotizacion/buscar`).

#### Capacidad 2: Imputación de Costos MO/MAT y Gestión de Evidencias Técnicas [`HU-FIJ-040-02`]
* **Propósito Operativo:** Capturar y respaldar la propuesta económica mediante el registro de costos de mano de obra, materiales y la carga de su evidencia técnica sanitizada.
* **Criterios de Entrada:** Obra en pre-registro seleccionada en el diálogo modal `REGISTRAR COTIZACIÓN`.
* **Lógica de Decisión y Reglas de Negocio:** Valida regex estricta de nombres `^[a-zA-Z0-9._-]+$`, persiste importes y conmuta situación a `CON EVIDENCIA`.
* **Resultado y Efecto de Negocio:** Expediente de cotización respaldado numérico y documentalmente.
* 📌 **Traza Legacy de Verificación:** [`subflujo_02_imputacion_costos_carga_evidencias.md`](registro_cotizacion_red/subflujo_02_imputacion_costos_carga_evidencias.md) (Ruta `/insertEviCoti`).

#### Capacidad 3: Derivación Manual y Transferencia de Custodia a la Contrata [`HU-FIJ-040-03`]
* **Propósito Operativo:** Transferir la responsabilidad de formulación presupuestal de una obra a la empresa colaboradora asignada con control poka-yoke de confirmación.
* **Criterios de Entrada:** Gestor TDP autenticado en `/reCoti`. Obra en pre-registro no auto-derivada.
* **Lógica de Decisión y Reglas de Negocio:** Cuadro de diálogo modal `#modalSelectEECC` con advertencia de bloqueo, transferencia de potestad a EECC y bloqueo de captura para TDP.
* **Resultado y Efecto de Negocio:** Delegación contractual formal y activación de compromisos de servicio (SLA).
* 📌 **Traza Legacy de Verificación:** [`subflujo_03_derivacion_custodia_contrata.md`](registro_cotizacion_red/subflujo_03_derivacion_custodia_contrata.md) (Ruta `/sendToEC`).

#### Capacidad 4: Despacho Formal a la Bandeja de Validación [`HU-FIJ-040-04`]
* **Propósito Operativo:** Formalizar la remisión vinculante de la cotización completa hacia la bandeja de validación gerencial de Integratel TDP.
* **Criterios de Entrada:** Cotización en situación `CON EVIDENCIA` y total presupuestal mayor a cero.
* **Lógica de Decisión y Reglas de Negocio:** Valida situación previa, transiciona a `Cotizado` (situación `EN REVISIÓN`), retira obra de `/reCoti` y la transfiere a `/validaCoti`.
* **Resultado y Efecto de Negocio:** Cierre de etapa de captura y pase formal a fiscalización técnica.
* 📌 **Traza Legacy de Verificación:** [`subflujo_04_despacho_bandeja_validacion.md`](registro_cotizacion_red/subflujo_04_despacho_bandeja_validacion.md) (Ruta `/sendCoti`).

#### Capacidad 5: Auditoría Forense y Trazabilidad en Diálogo Modal [`HU-FIJ-040-05`]
* **Propósito Operativo:** Brindar visibilidad completa y cronológica de todas las transiciones, modificaciones de importes y comentarios registrados sobre la obra.
* **Criterios de Entrada:** Selección de una cotización mediante el botón de historial en la grilla `/reCoti`.
* **Lógica de Decisión y Reglas de Negocio:** Recupera eventos de `log_cotizacion` ordenados descendentemente y los despliega en `#modalLogCotizacion`.
* **Resultado y Efecto de Negocio:** Supervisión transparente y resolución ágil de discrepancias operativas.
* 📌 **Traza Legacy de Verificación:** [`subflujo_05_auditoria_historial_modal.md`](registro_cotizacion_red/subflujo_05_auditoria_historial_modal.md) (Ruta `/Cotizacion/historico`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bandeja de Validación de Cotización RED (`/validaCoti`):** Recibe el expediente en situación `EN REVISIÓN` para auditoría técnica por el Gestor TDP.
2. **Módulo de Gestión de Evidencias:** Almacena y custodia los archivos técnicos de sustento asociados a la cotización.
3. **Módulo de Creación de OC SAP:** Requiere la aprobación final de esta cotización para habilitar la generación de órdenes de compra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Flujo Completo de Formulación y Despacho
* **Dado que** la contrata asignada accede a `/reCoti` con Permiso DB `114`,
* **Cuando** abre el modal de registro, ingresa montos MO/MAT válidos, adjunta evidencia sanitizada y presiona Guardar,
* **Entonces** la obra conmuta a `CON EVIDENCIA`, habilita el botón `ENVIAR`, y al pulsarlo, transiciona a estado `Cotizado`, despachando el expediente a `/validaCoti`.

#### Escenario 2: Transferencia y Bloqueo Operativo para Gestor TDP
* **Dado que** un Gestor TDP visualiza una obra en pre-registro y acciona `ENVIAR EECC`,
* **Cuando** confirma la operación en el diálogo modal de advertencia,
* **Entonces** el sistema transfiere la custodia a la contrata, muestra la etiqueta `EECC` en las columnas de acción para TDP y asienta el log de auditoría.
