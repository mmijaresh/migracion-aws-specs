---
flow_id: "FL-FIJ-RT-REEMBOLSO_MOTIVOS"
name: "Flujo Oficial de Mantenimiento de Motivos Reembolso"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-286"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "Reembolso/Motivos"
  permission_db_id: 429
  controller: "controllers/cf_reembolso/C_reembolso.php"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Motivos de Reembolso (`Reembolso/Motivos`)

> **Identificador del Flujo:** `FL-FIJ-RT-REEMBOLSO_MOTIVOS`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (Nuevo Modelo)  
> **Dominio de Negocio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_reembolso/C_reembolso.php`  
> **Permiso ID:** `429` (Motivos de Reembolso) | **Ruta:** `Reembolso/Motivos`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-286`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proporcionar la consola de administración y mantenimiento de datos maestros para los **Motivos de Reembolso de Licencias y Gastos Operativos (`Reembolso/Motivos`)** en Red Fija. Este módulo gobierna la catalogación oficial de motivos y clasificaciones operativas (Creación, Rechazo, Información, Validación, Atención, Certificación y Liberación) que sustentan los flujos de rendición económica de licencias municipales y gastos gestionados por las Empresas Colaboradoras (EECC) y la supervisión técnica de planta externa.

### 1.2 Alcance
Administración centralizada del catálogo maestro de motivos, control de clasificación funcional según el tipo de intervención (Creación, Rechazo, Información, Validación, Atención, Certificación, Liberación), protección de registros protegidos del sistema, asignación de estado operacional (Activo / Inactivo), edición de parámetros existentes y registro de nuevas tipificaciones requeridas por las áreas liquidadoras.

### 1.3 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor Financiero / Administrador | Gestor de Obra / Supervisor | Auditor de Quiebres | HubLean (Sistema Orquestador) |
|:---|:---:|:---:|:---:|:---:|
| **1. Consulta y Exploración de Motivos Registrados** | **A / R** | C | I | **S** |
| **2. Registro y Alta de Nuevo Motivo** | **A / R** | C | I | **S** |
| **3. Modificación de Parámetros y Estado de Motivo** | **A / R** | C | I | **S** |
| **4. Protección de Motivos Nativos de Sistema** | **A / R** | I | I | **R** |
| **5. Consumo de Motivos en Rendición de Reembolso** | C | **A / R** | I | **R** |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Sesión
* **Autenticación Obligatoria:** El usuario debe contar con sesión activa y el Permiso DB `429` (`Motivos de Reembolso`, asignado bajo el módulo padre `241 - Nuevo Modelo`).
* **Alcance de Perfil:** Rol Administrador o Gestor de Mantenimiento Financiero con atribuciones sobre catálogos transversales de rendición.
* **Sesión Válida:** Presencia de token de autenticación y credenciales de usuario activas en la plataforma.

### 2.2 Catálogos de Dominio Involucrados

#### 2.2.1 Catálogo Maestro de Tipos de Motivo de Reembolso
Clasificación operativa oficial de los motivos en función de la etapa o propósito del trámite de reembolso:

| N° | Identificador / Código | Denominación del Tipo de Motivo | Propósito y Alcance Operativo |
|:---:|:---|:---|:---|
| 01 | `TIPO-01` | **Creación** | Justificación asociada a la generación o apertura de una solicitud de reembolso de licencia. |
| 02 | `TIPO-02` | **Rechazo** | Causal formal para denegar o desestimar una rendición económica ingresada por la contrata. |
| 03 | `TIPO-03` | **Información** | Requerimiento de precisiones, antecedentes o documentación aclaratoria sobre el gasto. |
| 04 | `TIPO-04` | **Validación** | Conformidad técnica otorgada por los niveles de supervisión o jefatura de obra. |
| 05 | `TIPO-05` | **Atención** | Trámite operativo de derivación o gestión administrativa del reembolso. |
| 06 | `TIPO-06` | **Certificación** | Visto bueno formal para la emisión de la orden de compra o comprobante contable. |
| 07 | `TIPO-07` | **Liberación** | Desbloqueo y cierre del circuito económico de reembolso para pago a la contrata. |

#### 2.2.2 Catálogo de Estados Operacionales
* **Activo [1]:** Motivo plenamente disponible y seleccionable en las bandejas operativas de reembolso.
* **Inactivo [0]:** Motivo deshabilitado temporal o definitivamente para nuevas solicitudes, preservando el histórico.

#### 2.2.3 Catálogo de Flag de Sistema
* **No [0]:** Motivo estándar configurable por el administrador (permite modificación de denominación, tipo y estado).
* **Sí [1]:** Motivo estructural nativo de la plataforma; sus atributos de tipo, sistema y estado están protegidos contra alteraciones operativas.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### 3.1 Consulta y Exploración de Motivos Registrados
1. **Acceso a la Consola:** El Gestor Financiero o Administrador accede a la consola de Motivos de Reembolso (`Reembolso/Motivos`).
2. **Evaluación de Autorización:** El sistema comprueba que el usuario cuente con el Permiso DB `429`.
3. **Carga y Despliegue de Datos:** Se recupera la nómina consolidada de motivos registrados en la base de datos y se presenta en la tabla interactiva de datos (`#data-table`).
4. **Búsqueda y Filtro Rápido:** El usuario puede ingresar términos en el campo de búsqueda global (`.inputSearchGlobal`) para filtrar en tiempo real por denominación o tipo de motivo.

### 3.2 Registro y Alta de Nuevo Motivo de Reembolso
1. **Disparo del Formulario:** El usuario pulsa el botón **Nuevo Item** (`#btnNuevoItem` / `showModalNuevoItem`), abriendo la ventana emergente de registro (`#modalMotivo`).
2. **Captura de Parámetros:** El usuario especifica la denominación descriptiva en el campo Nombre (`#inputNombreMotivo`), selecciona el rol funcional en el selector Tipo (`#selectTipoMotivo`) y determina su condición en el selector Estado (`#selectEstadoMotivo`).
3. **Validación de Unicidad:** El sistema verifica que no exista un motivo previo registrado con el mismo nombre. Si se detecta duplicidad, interrumpe el guardado y notifica la inconsistencia.
4. **Persistencia y Actualización:** Tras validar la información, se registra el nuevo motivo catalogándolo con flag de sistema en valor `No [0]`, se refresca la grilla de datos y se notifica el éxito de la operación.

### 3.3 Modificación y Actualización de Parámetros
1. **Selección del Motivo:** En la grilla de datos, el usuario ubica el motivo a actualizar y hace clic en la acción **Editar** (`editItem`).
2. **Carga en Ventana de Edición:** Se abre la ventana emergente (`#modalMotivo`) cargando los valores vigentes de identificador, denominación, tipo y estado.
3. **Control de Protección por Flag de Sistema:** Si el motivo posee flag de sistema en valor `Sí [1]`, el sistema aplica la regla de protección estructural, omitiendo cambios en su estado o clasificación y permitiendo únicamente ajustes en su denominación de presentación.
4. **Confirmación y Actualización:** El usuario confirma la actualización, el sistema persiste las modificaciones en base de datos y retorna la nómina actualizada refrescando la grilla.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola y Consulta de Motivos de Reembolso"]
        st_start(["🟢 Inicio: Acceso a Consola Motivos de Reembolso"]) --> act_perm{"❓ ¿Usuario posee Permiso DB 429?"}
        act_perm -->|No| st_denied["🔴 Bloqueo: Notificar Acceso Restringido por Perfil (MSG-FIJ-001)"]
        act_perm -->|Sí| act_load["📋 Cargar Catálogo Maestro de Motivos de Reembolso"]
        act_load --> act_render["📊 Desplegar Grilla Principal de Motivos (#data-table)"]
        act_render --> act_decision{"❓ ¿Acción Operativa Requerida?"}
    end

    subgraph sub_alta ["2. Registro y Alta de Nuevo Motivo"]
        act_decision -->|Nuevo Motivo| act_btn_new["🖱️ Pulsar Botón Nuevo Item (#btnNuevoItem)"]
        act_btn_new --> act_modal_new["📝 Abrir Formulario Modal de Registro (#modalMotivo)"]
        act_modal_new --> act_input_new["✏️ Ingresar Nombre, Tipo de Motivo y Estado Inicial"]
        act_input_new --> act_val_dup{"❓ ¿Existe otro motivo con el mismo nombre?"}
        act_val_dup -->|Sí| act_err_dup["⚠️ Notificar Motivo Duplicado (MSG-FIJ-003)"]
        act_val_dup -->|No| act_save_new["💾 Guardar Nuevo Motivo con Flag Sistema en No"]
    end

    subgraph sub_edicion ["3. Modificación y Protección de Motivos"]
        act_decision -->|Editar Motivo| act_btn_edit["🖱️ Pulsar Acción Editar en Fila Seleccionada"]
        act_btn_edit --> act_modal_edit["📝 Abrir Formulario Modal con Parámetros Cargados"]
        act_modal_edit --> act_eval_sys{"❓ ¿Es Motivo Protegido de Sistema (Flag Sí)?"}
        act_eval_sys -->|Sí| act_protect["🛡️ Aplicar Protección de Sistema: Bloquear Alteración de Estado y Tipo"]
        act_eval_sys -->|No| act_edit_all["✏️ Modificar Parámetros de Nombre, Tipo y Estado"]
        act_protect --> act_save_edit["💾 Persistir Actualización de Parámetros"]
        act_edit_all --> act_save_edit
    end

    subgraph sub_cierre ["4. Consolidación y Disponibilidad Operativa"]
        act_save_new --> act_refresh["🔄 Actualizar Grilla y Confirmar Operación Exitosa"]
        act_save_edit --> act_refresh
        act_err_dup --> act_modal_new
        act_refresh --> st_end(["🔴 Fin: Catálogo de Motivos Sincronizado y Vigente"])
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Financiero / Administrador
    participant UI as Consola Web Motivos (#data-table)
    participant Backend as Controlador Backend de Reembolsos
    participant Modelo as Modelo de Motivos de Reembolso
    participant DB as Base de Datos Aurora PostgreSQL

    Gestor->>UI: 1. Accede a Consola Motivos de Reembolso (Reembolso/Motivos)
    UI->>Backend: 2. Solicitar consulta y renderizado de motivos registrados
    Backend->>Backend: 3. Evalúa Permiso DB 429 y sesión de usuario
    
    alt Usuario sin Permiso DB 429
        Backend-->>UI: 4. Retorna notificación de restricción de acceso (MSG-FIJ-001)
    else Usuario Autorizado
        Backend->>Modelo: 5. Consultar nómina completa de motivos de reembolso
        Modelo->>DB: 6. Recuperar registros de motivos de reembolso
        DB-->>Modelo: 7. Retorna conjunto de motivos registrados
        Modelo-->>Backend: 8. Entrega listado de entidades
        Backend-->>UI: 9. Retorna interfaz con grilla de datos construida (#data-table)
    end

    opt Registro de Nuevo Motivo de Reembolso
        Gestor->>UI: 10. Pulsa botón Nuevo Item e ingresa datos en modal (#modalMotivo)
        UI->>Backend: 11. Envía parámetros de nuevo motivo (nombre, tipo, estado)
        Backend->>Modelo: 12. Validar existencia previa por nombre
        Modelo->>DB: 13. Consultar coincidencia de nombre registrado
        DB-->>Modelo: 14. Retorna resultado de verificación
        alt Nombre ya registrado
            Backend-->>UI: 15. Notifica advertencia de motivo duplicado (MSG-FIJ-003)
        else Nombre disponible
            Backend->>Modelo: 16. Insertar registro de nuevo motivo con flag sistema en No
            Modelo->>DB: 17. Almacenar registro en base de datos
            DB-->>Modelo: 18. Confirmación de almacenamiento exitoso
            Modelo-->>Backend: 19. Notifica confirmación de persistencia
            Backend-->>UI: 20. Retorna confirmación de éxito y grilla actualizada
        end
    end

    opt Edición de Parámetros de Motivo Existente
        Gestor->>UI: 21. Hace clic en Editar sobre fila de la grilla
        UI->>Backend: 22. Solicita apertura de modal y envía parámetros modificados
        Backend->>Backend: 23. Evalúa flag de sistema (si es Sistema omite cambios en estado y tipo)
        Backend->>Modelo: 24. Actualizar parámetros en registro de motivo por identificador
        Modelo->>DB: 25. Actualizar registro en base de datos
        DB-->>Modelo: 26. Confirmación de actualización
        Modelo-->>Backend: 27. Retorna estado de la operación
        Backend-->>UI: 28. Refresca grilla (#data-table) y confirma guardado
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|:---|:---|:---|:---|
| `#data-table` | Grilla Datatable | Catálogo Maestro de Motivos de Reembolso | Despliega columnas: Nombre, Estado (Activo/Inactivo), Tipo (Creación..Liberación), Sistema (Sí/No) y Acción Editar. |
| `.inputSearchGlobal` | Campo Búsqueda | Búsqueda Reactiva en Frontend | Permite filtrar dinámicamente los registros de la grilla por texto. |
| `#btnNuevoItem` | Botón de Acción | Disparador de Modal de Registro | Abre la ventana emergente `#modalMotivo` para el registro de un nuevo motivo. |
| `#inputNombreMotivo` | Campo Texto | Denominación del Motivo | Obligatorio. Texto descriptivo del motivo (máximo 100 caracteres). |
| `#selectTipoMotivo` | Dropdown Select | Catálogo de Tipos de Motivo (1 al 7) | Obligatorio. Clasifica el motivo entre Creación, Rechazo, Información, Validación, Atención, Certificación o Liberación. |
| `#selectEstadoMotivo` | Dropdown Select | Catálogo de Estados Operacionales | Obligatorio. Define si el motivo queda en estado Activo [1] o Inactivo [0]. |
| `#modalMotivo` | Ventana Modal | Diálogo Emergente de Captura | Contenedor interactivo para el registro y actualización de parámetros de motivos. |
| `.btn-editar-motivo` | Botón de Fila | Disparador de Modal de Edición | Carga los datos de la fila en `#modalMotivo` para su modificación. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|:---|:---|:---|:---|:---|:---|
| Acceso sin Permiso DB 429 | `MSG-FIJ-001` | `Sin Permiso DB 429 / Acceso Denegado` | Seguridad y Control de Accesos | Bloqueo de consola y redirección al portal seguro | "Acceso denegado: El usuario no cuenta con el perfil requerido para administrar motivos de reembolso." |
| Sesión de usuario caducada | `MSG-FIJ-002` | `Token JWT Expirado / Sesión Inválida` | Seguridad y Control de Accesos | Interrupción de operación y redirección a login | "Su sesión ha expirado, por favor inicie sesión nuevamente." |
| Intento de registro con nombre duplicado | `MSG-FIJ-003` | `Motivo duplicado detectado en validación` | Mantenimiento y Liquidaciones | Rechazo de guardado y preservación de datos en formulario | "Se encontró un motivo registrado con el mismo nombre." |
| Intento de actualización sin identificador | `MSG-FIJ-004` | `Identificador no remitido en petición de edición` | Mantenimiento y Liquidaciones | Bloqueo de actualización y notificación de inconsistencia | "Solo se puede editar un registro existente." |
| Falla en almacenamiento de registro | `MSG-FIJ-005` | `Error en transacción de base de datos` | Soporte e Infraestructura | Cancelación de transacción y notificación de error | "Ocurrió un error al procesar el guardado del motivo de reembolso." |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio |
|:---|:---|:---|
| **`RN-GLO-001`** | Control de Acceso y Perfiles RBAC | Verificación mandatoria de Permiso DB `429` (`Motivos de Reembolso`) y alcance de perfil autorizado para acceder a la consola y operar los formularios de registro y edición. |
| **`RN-GLO-002`** | Auditoría Transaccional de Mantenimiento | Todo registro, edición de parámetros o cambio de estado de motivos debe quedar registrado con usuario y fecha para fines de trazabilidad y auditoría. |
| **`RN-FIJ-001`** | Inmutabilidad de Motivos Protegidos de Sistema | Los motivos clasificados con flag de sistema en valor `Sí [1]` son considerados estructurales del flujo operativo; el sistema prohíbe la modificación de su clasificación funcional (tipo), su flag de sistema y su desactivación operativa. |

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consola de Mantenimiento de Motivos de Reembolso [HU-FIJ-286]
* **Propósito Operativo:** Administrar la catalogación, consulta en línea, registro de nuevas tipificaciones, actualización de parámetros y protección de motivos de sistema que sustentan el circuito de rendición de licencias y gastos operativos abonados por las Empresas Colaboradoras (EECC) en Red Fija.
* **Criterios de Entrada:** Sesión válida con Permiso DB `429`. Datos de formulario con Nombre del Motivo (`#inputNombreMotivo`), Tipo de Motivo (`#selectTipoMotivo`: Creación, Rechazo, Información, Validación, Atención, Certificación o Liberación) y Estado (`#selectEstadoMotivo`: Activo o Inactivo).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación mandatoria de Permiso DB `429` (`RN-GLO-001`).
  - Verificación de unicidad de denominación antes de la persistencia de nuevos registros.
  - Asignación obligatoria de clasificación según el catálogo cerrado de tipos de motivo (códigos 1 al 7).
  - Protección de motivos protegidos de sistema (`RN-FIJ-001`), evitando la alteración de estado o tipo en ítems donde `flg_sistema` sea `Sí [1]`.
  - Trazabilidad y auditoría de eventos de actualización (`RN-GLO-002`).
* **Resultado y Efecto de Negocio:** Catálogo maestro sincronizado en base de datos, habilitado inmediatamente para los circuitos de validación y rechazo en la bandeja de liquidación de reembolsos, y grilla de datos refrescada sin recarga completa.
* 📌 *Traza Legacy de Verificación:* `controllers/cf_reembolso/C_reembolso.php` (`index`, `getAll`, `getTablaMotivos`, `newMotivo`, `update`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los motivos catalogados en este módulo son consumidos directamente por los operadores y auditores en la bandeja de gestión de reembolsos de licencias (`v_reembolso`), en las solicitudes de órdenes de compra de reembolso y en los circuitos de certificación financiera con SAP. La adecuada tipificación permite diferenciar aprobaciones gerenciales de denegaciones técnicas o presupuestales.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)
* **Escenario 1 (Happy Path - Registro de Nuevo Motivo de Validación):**
  - *Dado que* el Gestor Financiero cuenta con Permiso DB `429` y se encuentra en la consola `Reembolso/Motivos`.
  - *Cuando* pulsa Nuevo Item, ingresa un nombre no registrado previamente, selecciona el tipo Validación, define el estado en Activo y confirma el guardado.
  - *Entonces* el sistema almacena el motivo con flag de sistema en No, actualiza la grilla `#data-table` y confirma el registro exitoso.
* **Escenario 2 (Validación de Duplicidad):**
  - *Dado que* el usuario se encuentra registrando un nuevo motivo.
  - *Cuando* ingresa una denominación que coincide con un motivo ya existente en el catálogo y pulsa guardar.
  - *Entonces* el sistema detiene la persistencia y notifica la advertencia de nombre duplicado (`MSG-FIJ-003`).
* **Escenario 3 (Protección de Motivo de Sistema en Edición):**
  - *Dado que* el usuario edita un motivo que posee flag de sistema en Sí.
  - *Cuando* envía modificaciones a la consola.
  - *Entonces* el sistema actualiza exclusivamente la denominación visual y preserva inalterados su tipo original y su estado activo (`RN-FIJ-001`).
* **Escenario 4 (Control de Seguridad RBAC):**
  - *Dado que* un usuario sin Permiso DB `429` intenta acceder a la ruta `Reembolso/Motivos`.
  - *Cuando* se evalúa su autorización.
  - *Entonces* el sistema deniega el acceso mostrando el mensaje de restricción (`MSG-FIJ-001`).
