---
flow_id: "FL-FIJ-RT-GETMANTCONTRATOMARCO"
name: "Flujo Oficial de Mantenimiento de Contrato Marco"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-142"
  epic_key: "HL-142"
  epic_name: "Gestion de Contrato Marco, Preciario y Codigo Materiales"
  priority: "High"
  labels: ["fija", "mantenimiento", "contrato_marco", "eecc"]
  child_stories:
    - "HU-FIJ-CM-01"
    - "HU-FIJ-CM-02"
    - "HU-FIJ-CM-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getMantContratoMarco"
  permission_db_id: 434
  controller: "controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php"
  method: "index"
  tables_read:
    - "contrato"
    - "empresacolab"
    - "log_contrato_marco"
    - "usuario"
  tables_write:
    - "contrato"
    - "log_contrato_marco"
  views:
    - "vf_pqt_mantenimiento/v_mant_contrato_marco"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
---

# Flujo Oficial de Mantenimiento de Contrato Marco (`getMantContratoMarco`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETMANTCONTRATOMARCO`  
> **Flujo Padre:** `FL-FIJ-PADRE-241` (`Nuevo Modelo`)  
> **Dominio:** Red Fija (`fija`)  
> **Sistema Orquestador:** Plan Obra 2.0 / HubLean (Módulo Red Fija)  
> **Controlador Backend:** `controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php`  
> **Permiso ID:** `434` | **Ruta:** `getMantContratoMarco`  
> **Épica Madre:** `HL-142` | **Historias Hijas:** `HU-FIJ-CM-01`, `HU-FIJ-CM-02`, `HU-FIJ-CM-03`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional

Proporcionar a los administradores del sistema y supervisores de gestión contractual una consola unificada de administración y mantenimiento de datos maestros para los **Contratos Marco (`getMantContratoMarco`)** en Red Fija.

Este módulo gestiona los acuerdos marco vigentes suscritos entre Telefónica y las Empresas Colaboradoras (EECC), vinculando formalmente las condiciones contractuales, vigencias temporales en días, tipos de moneda de facturación (`PEN` o `USD`), rangos de fechas (inicio y término), empresa colaboradora adjudicada y el estado operativo del contrato.

Sus objetivos operacionales cardinales son:
1. **Gobernanza de la Relación Contractual con EECC:** Establecer la vinculación única y obligatoria entre una Empresa Colaboradora homologada y su Contrato Marco activo, impidiendo la asignación o creación de múltiples contratos concurrentes a un mismo proveedor.
2. **Habilitador del Circuito de Asignación de Obras e Itemplans:** Actuar como precondición y candado maestro de negocio para la adjudicación de obras en Red Fija, asegurando que un Itemplan solo pueda ser ejecutado por una contrata que disponga de contrato marco activo y vigente.
3. **Auditoría Integral y Registro Histórico de Trazabilidad:** Registrar de forma automática e inmutable cada alta y actualización en la bitácora histórica (`log_contrato_marco`), capturando el detalle exacto de los parámetros contractuales modificados, el usuario responsable y la fecha y hora de la transacción.

### 1.2 Matriz RACI

| Actividad Operativa / Fase | Administrador / Soporte TI | Gestor de Contratos / Obras | Jefe de Obra EECC | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Filtrado de Contratos Marco** | **A / R** | **C** | **I** | **S** |
| **2. Alta y Registro de Nuevo Contrato Marco** | **A / R** | **C** | **I** | **S** |
| **3. Edición y Modificación de Parámetros Contractuales** | **A / R** | **C** | **I** | **S** |
| **4. Consulta de Auditoría y Bitácora Histórica (Log)** | **A / R** | **I** | **I** | **S** |
| **5. Validación de Vigencia y Estado Contractual** | **A** | **R** | **I** | **S** |

*Leyenda RACI: **R** = Responsable de ejecución, **A** = Aprobador final (Accountable), **C** = Consultado, **S** = Soporte del Sistema, **I** = Informado.*

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y Técnicas

* **Autenticación y Permiso RBAC Activo:** El usuario debe contar con sesión activa y poseer asignado el Permiso DB `434` (`Contrato Marco`), restringido exclusivamente a perfiles autorizados (`ADMINISTRADOR`, `SOPORTE`, `TI_SOPORTE`).
* **Catálogo de Empresas Colaboradoras Homologadas:** La base de datos debe contener activas las empresas colaboradoras principales habilitadas en el sistema para la prestación de servicios en Red Fija.
* **Unicidad Contractual por Proveedor:** Cada empresa colaboradora solo puede contar con un único contrato marco activo en el sistema.
* **Unicidad de Código de Contrato Marco:** El identificador del contrato marco debe ser unívoco y no repetirse en ningún registro previo del catálogo.

### 2.2 Catálogos de Dominio y Parámetros Operativos

* **Catálogo de Empresas Colaboradoras Habilitadas (`empresacolab`):**
  - Lista de contratas con estado activo habilitadas para contratos marco: `COBRA`, `LARI`, `CAM PERU S.A.`, `EZENTIS`, `DOMINION`.
* **Catálogo de Tipos de Moneda:**
  - `PEN`: Moneda nacional (Soles).
  - `USD`: Dólares americanos.
* **Catálogo de Estados del Contrato Marco:**
  - `Activo [1]`: Contrato vigente y habilitado para adjudicación operativa de obras e Itemplans.
  - `Inactivo [0]`: Contrato suspendido, caducado o bloqueado para nuevas asignaciones.
* **Rango de Vigencia Temporal:**
  - Plazo expresado en número entero de días calendario, complementado por la fecha de inicio y fecha de término del acuerdo contractual.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

La consola opera mediante tres modalidades de trabajo estructuradas:

### 3.1 Operativa de Búsqueda y Filtrado de Contratos (Modalidad Consulta)
1. **Paso 1 (Acceso a la Consola):** El operador autorizado accede a la pantalla de Mantenimiento de Contrato Marco. El sistema carga la estructura base e invoca la recuperación de empresas colaboradoras habilitadas.
2. **Paso 2 (Selección de Filtro):** El operador puede seleccionar una empresa colaboradora específica en el control desplegable `#cmbEmpresaColab` o dejar la opción por defecto para consultar la totalidad de contratos.
3. **Paso 3 (Ejecución de Consulta):** El operador presiona el botón **Buscar** (`#btnBuscar`). El sistema recupera los registros desde el catálogo y genera la grilla dinámica `#table-cm` con los datos del contrato, proveedor, moneda, vigencia, rango de fechas, estado operativo y botones de acción.
4. **Paso 4 (Visualización de Resultados):** Si la consulta no arroja registros para el proveedor seleccionado, la grilla se inicializa sin filas y notifica al usuario.

### 3.2 Operativa en Modalidad Individual (Pestaña / Acción INDIVIDUAL)
1. **Paso 1 (Invocación de Formulario Modal):**
   - **Alta:** El operador presiona el botón de registro de contrato marco. El sistema abre la ventana modal `#modalContratoMarco` en modo creación (`flgAction = 1`), cargando la lista de empresas colaboradoras en `#proveedor` y limpiando los campos de captura.
   - **Edición:** El operador hace clic en el botón de edición dentro de la fila del contrato en `#table-cm`. El sistema invoca la recuperación de datos (`flgAction = 2`) y abre la ventana modal `#modalContratoMarco` precargando código, nombre, descripción, proveedor, moneda, vigencia en días, fecha de inicio, fecha fin y estado (`#cmbEstado`).
2. **Paso 2 (Captura y Validación de Datos):**
   - El operador completa o actualiza los datos obligatorios del contrato.
   - En el caso de alta, el sistema verifica que el código de contrato marco no exista y que la contrata seleccionada no cuente previamente con otro contrato asignado.
3. **Paso 3 (Confirmación y Persistencia Transaccional):**
   - El operador pulsa el botón **Guardar** (`#btnSave`).
   - El sistema inicia una transacción atómica, valida la no duplicidad, inserta o actualiza la cabecera del contrato en la tabla `contrato` y genera automáticamente el registro de auditoría en `log_contrato_marco`.
   - Al finalizar con éxito, el sistema confirma la transacción, refresca la grilla de contratos y despliega la notificación de éxito al usuario.

### 3.3 Operativa de Auditoría y Trazabilidad Histórica (Modalidad Log)
1. **Paso 1 (Invocación de Bitácora):** En la grilla principal `#table-cm`, el operador pulsa el botón de historial en la fila del contrato seleccionado.
2. **Paso 2 (Recuperación de Auditoría):** El sistema consulta los movimientos registrados en la tabla de bitácora para el identificador del contrato, ordenados de forma descendente por fecha de registro.
3. **Paso 3 (Despliegue de Grilla de Log):** El sistema abre la ventana modal `#modalLogContratoMarco`, desplegando la tabla `#table-log-cm` con el identificador de contrato, usuario responsable, fecha y hora exacta del movimiento y el detalle de los datos registrados o modificados.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart)

```mermaid
flowchart TD
    subgraph sub_filtros ["1. Consola y Filtrado de Contratos Marco"]
        st_start(["🟢 Inicio: Acceso a Consola de Contrato Marco"]) --> act_cargar["📋 Cargar Consola y Lista de Empresas Colaboradoras"]
        act_cargar --> act_filtros["🏢 Seleccionar Empresa Colaboradora (#cmbEmpresaColab)"]
        act_filtros --> act_buscar["🔍 Presionar Botón Buscar (#btnBuscar)"]
    end

    subgraph sub_evaluacion ["2. Procesamiento de Consulta y Validación RBAC"]
        act_buscar --> gw_rbac{"❓ ¿Usuario posee Permiso RBAC 434?"}
        gw_rbac -->|No| st_denied["🔴 Bloqueo: Acceso Denegado por Seguridad"]
        gw_rbac -->|Sí| act_recuperar["⚡ Consultar Contratos Marco en Base de Datos"]
        
        act_recuperar --> gw_hay_datos{"❓ ¿Existen contratos para el criterio seleccionado?"}
        gw_hay_datos -->|No| act_alerta_vacia["🔔 Notificar Sin Contratos para la Empresa Colaboradora"]
        gw_hay_datos -->|Sí| act_grilla["📊 Desplegar Grilla de Contratos Marco (#table-cm)"]
    end

    subgraph sub_transaccional ["3. Modalidades Operativas Transaccionales"]
        act_grilla --> gw_modalidad{"⚙️ Seleccionar Acción Operativa"}
        
        gw_modalidad -->|Alta de Contrato| act_modal_nuevo["📝 Abrir Formulario de Alta (#modalContratoMarco)"]
        act_modal_nuevo --> val_unicidad{"❓ ¿Código único y Empresa Colaboradora sin contrato previo?"}
        val_unicidad -->|No| err_unicidad["⚠️ Notificar Contrato Marco o Proveedor Duplicado"]
        val_unicidad -->|Sí| act_guardar_nuevo["💾 Registrar Nuevo Contrato Marco con Transacción Atómica"]
        
        gw_modalidad -->|Edición de Contrato| act_modal_edit["✏️ Abrir Formulario de Edición con Datos Precargados"]
        act_modal_edit --> act_guardar_edit["💾 Actualizar Parámetros Contractuales y Estado"]
        
        gw_modalidad -->|Consultar Auditoría| act_modal_log["📜 Abrir Modal de Auditoría (#modalLogContratoMarco)"]
        act_modal_log --> act_ver_log["📋 Desplegar Historial de Movimientos (#table-log-cm)"]
    end

    subgraph sub_cierre ["4. Cierre y Trazabilidad"]
        act_guardar_nuevo --> act_log_audit["📑 Registrar Evento en Bitácora Histórica (log_contrato_marco)"]
        act_guardar_edit --> act_log_audit
        act_log_audit --> act_refresh["🔄 Actualizar Grilla de Contratos Marco y Notificar Éxito"]
        act_refresh --> st_fin(["🟢 Fin: Mantenimiento de Contrato Marco Concluido"])
        act_ver_log --> st_fin
        act_alerta_vacia --> st_fin
    end
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Administrador / Soporte TI (Permiso 434)
    participant UI as Consola Web Contrato Marco
    participant Backend as Controlador Contrato Marco (Genesis)
    participant Modelo as Servicio de Dominio Contrato Marco
    participant DB as Base de Datos Aurora PostgreSQL

    Admin->>UI: 1. Ingresa a la consola de contratos marco
    UI->>Backend: 2. Solicita catálogo de empresas colaboradoras habilitadas
    Backend->>Backend: 3. Valida credenciales de sesión y Permiso RBAC 434
    Backend->>Modelo: 4. Consultar empresas colaboradoras activas
    Modelo->>DB: 5. Recuperar contratas habilitadas
    DB-->>Modelo: 6. Retorna lista de empresas colaboradoras
    Modelo-->>Backend: 7. Entrega catálogo de contratas
    Backend-->>UI: 8. Renderiza consola con selector de empresas colaboradoras (#cmbEmpresaColab)

    alt Modalidad Consulta de Contratos Marco
        Admin->>UI: 9. Selecciona empresa colaboradora y pulsa Buscar (#btnBuscar)
        UI->>Backend: 10. Envía parámetro de empresa colaboradora para filtrado
        Backend->>Modelo: 11. Ejecutar consulta de contratos marco asociados
        Modelo->>DB: 12. Consultar contratos, fechas formateadas y estado operativo
        DB-->>Modelo: 13. Retorna registros de contratos marco
        Modelo-->>Backend: 14. Entrega estructura de datos contractuales
        Backend-->>UI: 15. Despliega grilla (#table-cm) con columnas y botones de acción
    else Modalidad Alta de Contrato Marco
        Admin->>UI: 16. Pulsa botón Nuevo Contrato Marco y completa datos en modal (#modalContratoMarco)
        Admin->>UI: 17. Presiona Guardar (#btnSave)
        UI->>Backend: 18. Envía código, nombre, descripción, contrata, moneda, vigencia y fechas
        Backend->>Backend: 19. Inicia transacción atómica de base de datos
        Backend->>Modelo: 20. Verificar no duplicidad de código de contrato y proveedor
        Modelo->>DB: 21. Consultar existencia de código de contrato y contrata
        DB-->>Modelo: 22. Confirma no duplicidad de registros
        Backend->>Modelo: 23. Insertar contrato marco y registrar bitácora histórica
        Modelo->>DB: 24. Insertar en tabla de contratos y en tabla de auditoría
        DB-->>Modelo: 25. Confirma almacenamiento exitoso
        Backend->>Backend: 26. Confirma transacción atómica (Commit)
        Modelo-->>Backend: 27. Retorna estado de guardado conforme
        Backend-->>UI: 28. Cierra modal, refresca grilla de contratos y despliega confirmación de éxito
    else Modalidad Consulta de Auditoría Histórica
        Admin->>UI: 29. Pulsa botón de historial en fila de grilla
        UI->>Backend: 30. Solicita auditoría del contrato marco seleccionado
        Backend->>Modelo: 31. Consultar bitácora histórica de movimientos por identificador de contrato
        Modelo->>DB: 32. Recuperar registros de auditoría y nombres de usuario
        DB-->>Modelo: 33. Retorna listado cronológico de movimientos
        Modelo-->>Backend: 34. Entrega datos de auditoría histórica
        Backend-->>UI: 35. Abre modal (#modalLogContratoMarco) y despliega grilla (#table-log-cm)
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|
| `#cmbEmpresaColab` | Selector Desplegable | Catálogo de Empresas Colaboradoras (`empresacolab`) | Permite filtrar los contratos marco por la contrata adjudicada. Admite opción global para listar todas las contratas. |
| `#btnBuscar` | Botón Primario | Disparador de Consulta | Ejecuta la búsqueda de contratos marco según el filtro de empresa colaboradora seleccionado. |
| `#table-cm` | Grilla DataTable | Tabla de Contratos Marco | Despliega columnas: Contrato Marco, Nombre, Descripción, Proveedor, Moneda, Vigencia, Fec. Inicio, Fec. Término, Estado y Acciones. |
| `#modalContratoMarco` | Ventana Modal | Formulario de Alta y Edición | Contenedor modal para registrar o modificar datos de contrato marco, proveedor, vigencia y fechas. |
| `#contratoMarco` | Campo de Texto | Entrada Alfanumérica de Contrato | Identificador formal del contrato marco (ej. `CM-2024-SUR-001`). Obligatorio y no duplicado. |
| `#nombreContrato` | Campo de Texto | Entrada de Nombre Descriptivo | Denominación del acuerdo marco (ej. `Mantenimiento Preventivo Red Fija Sur`). Obligatorio. |
| `#descripcionContrato` | Área de Texto | Descripción Detallada | Alcance operativo y especificaciones del acuerdo contractual. |
| `#proveedor` | Selector Desplegable | Catálogo de Empresas Colaboradoras (`empresacolab`) | Selecciona la empresa colaboradora a la cual se adjudica el contrato marco. Obligatorio. |
| `#tipoMoneda` | Selector Desplegable | Catálogo de Monedas (`PEN`, `USD`) | Define la moneda contractual para valorizaciones y liquidaciones. |
| `#vigencia` | Campo Numérico | Entrada Entera de Días | Número entero que representa la vigencia en días calendario del contrato marco. |
| `#fechaInicio` | Selector de Fecha | Entrada de Fecha (Datepicker) | Fecha inicial de entrada en vigencia del acuerdo contractual. |
| `#fechaFin` | Selector de Fecha | Entrada de Fecha (Datepicker) | Fecha límite de término de vigencia del acuerdo contractual. |
| `#cmbEstado` | Selector Desplegable | Catálogo de Estados (`1: Activo`, `0: Inactivo`) | Establece la condición operativa del contrato marco para la adjudicación de obras. |
| `#btnSave` | Botón Primario | Disparador de Persistencia | Valida los campos del formulario modal y envía la transacción atómica de guardado o actualización. |
| `#modalLogContratoMarco` | Ventana Modal | Diálogo de Auditoría Histórica | Contenedor modal que presenta la bitácora inmutable de cambios y altas sobre el contrato seleccionado. |
| `#table-log-cm` | Grilla DataTable | Tabla de Auditoría Histórica | Despliega columnas: Identificador de Contrato, Usuario de Registro, Fecha de Registro y Detalle del Movimiento. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso sin Permiso DB 434 o sesión expirada | `MSG-FIJ-001` | `usernameSession == null` | Control de Accesos / Seguridad | Redirección forzada al login | "Su sesión ha expirado, ingrese nuevamente al sistema" |
| Intento de registro con Código de Contrato Marco ya existente | `MSG-FIJ-002` | `getCountContratoMarco > 0` | Gestión de Contratos / Legal | Bloqueo transaccional de registro | "Ya existe el contrato marco ingresado en el sistema" |
| Intento de registrar más de un contrato para una misma EECC | `MSG-FIJ-003` | `getCountCMByContrata > 0` | Gestión Contractual / Operaciones | Bloqueo transaccional de guardado | "Ya existe un contrato marco asociado al proveedor ingresado" |
| Identificador de transacción inválido o ausente en modal | `MSG-FIJ-004` | `flgAction no válido o vacío` | Soporte Funcional / Sistemas | Bloqueo de apertura de formulario | "Hubo un error al recibir la transacción solicitada" |
| Identificador de contrato no encontrado para edición | `MSG-FIJ-005` | `id vacío o infoContratoMarco == null` | Soporte Funcional / Sistemas | Notificación de alerta en modal | "Hubo un error al traer la información del contrato marco a actualizar" |
| Error al procesar la inserción de nuevo contrato marco | `MSG-FIJ-006` | `insertContratoMarco == false` | Infraestructura / Base de Datos | Reversión de transacción (Rollback) | "Hubo un error al insertar el contrato marco en el sistema" |
| Error al procesar la actualización de contrato marco | `MSG-FIJ-007` | `updateContratoMarco == false` | Infraestructura / Base de Datos | Reversión de transacción (Rollback) | "Hubo un error al actualizar el contrato marco en el sistema" |
| Identificador de contrato ausente para consulta de auditoría | `MSG-FIJ-008` | `id de contrato vacío en log` | Soporte Funcional / Sistemas | Notificación de alerta en pantalla | "Hubo un error al recibir el contrato marco para consultar la auditoría" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **RN-GLO-001 - Autorización y Control de Acceso RBAC:** El acceso a la consola de administración de Contrato Marco (`getMantContratoMarco`) y la ejecución de operaciones de alta, edición y consulta de auditoría está estrictamente restringido a usuarios que cuenten con el Permiso DB `434` (`Contrato Marco`).
* **RN-GLO-002 - Auditoría y Trazabilidad de Cambios Maestros:** Toda creación o modificación efectuada sobre un Contrato Marco genera automáticamente un registro inmutable en la bitácora histórica (`log_contrato_marco`), capturando el identificador del usuario responsable, la fecha y hora exacta y la estructura completa de los datos modificados.
* **RN-FIJ-001 - Vigencia Contractual Activa y Unicidad por Proveedor:** Un Itemplan u obra de Red Fija solo puede ser adjudicado a una Empresa Colaboradora que cuente con un Contrato Marco en estado `Activo [1]`, con fecha de término vigente. Asimismo, una empresa colaboradora no puede mantener simultáneamente más de un contrato marco activo registrado en el sistema.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado de Contratos Marco por Empresa Colaboradora [HU-FIJ-CM-01]
* **Propósito Operativo:** Permitir a los administradores y gestores contractuales consultar y auditar el catálogo general de contratos marco registrados en Red Fija, aplicando filtros por empresa colaboradora adjudicada y visualizando los acuerdos en una grilla interactiva.
* **Criterios de Entrada:** Usuario con sesión activa y Permiso DB `434`. Parámetro opcional de búsqueda: Identificador de Empresa Colaboradora (`#cmbEmpresaColab`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación de credenciales de usuario y comprobación de autorización RBAC sobre Permiso DB `434` (`RN-GLO-001`).
  - Si el usuario no cuenta con privilegios, el sistema interrumpe el acceso y redirige a la pantalla de autenticación con `MSG-FIJ-001`.
  - Al pulsar el botón Buscar (`#btnBuscar`), el sistema consulta los contratos marco asociados a la contrata seleccionada (o todos si no se especificó un filtro) vinculando la tabla `contrato` con `empresacolab`.
  - La grilla interactiva `#table-cm` despliega el listado con código, nombre, descripción, empresa colaboradora, moneda, vigencia en días, fechas de vigencia formateadas, estado operativo (`Activo` o `Inactivo`) y botones de acción para edición e historial.
* **Resultado y Efecto de Negocio:** Visualización clara y estructurada del estado y vigencia de los contratos marco suscritos con las empresas colaboradoras.
* 📌 *Traza Legacy de Verificación:* Métodos `index()`, `getComboEECC()` y `filtrarTabla()` en `controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php`.

#### Capacidad 2: Administración y Mantenimiento Individual de Contratos Marco [HU-FIJ-CM-02]
* **Propósito Operativo:** Proveer la interfaz modal interactiva para la creación de nuevos contratos marco y la actualización de condiciones contractuales, vigencias temporales, fechas, monedas y estado operativo de contratos existentes.
* **Criterios de Entrada:** Formulario modal `#modalContratoMarco` con los campos: Código de Contrato Marco, Nombre del Contrato, Descripción, Empresa Colaboradora adjudicada, Tipo de Moneda (`PEN`, `USD`), Vigencia en días, Rango de Fechas (Inicio y Término) y Estado Operativo (`Activo` o `Inactivo`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Control de modalidad transaccional: evaluación del indicador de acción (`flgAction = 1` para alta; `flgAction = 2` para edición).
  - En alta individual: validación de unicidad de código de contrato mediante conteo previo en el catálogo. Si el código ya existe, se rechaza la operación con `MSG-FIJ-002`.
  - Validación de exclusividad por proveedor: se verifica que la empresa colaboradora seleccionada no cuente previamente con otro contrato marco asignado (`RN-FIJ-001`). Si ya posee uno, se bloquea la transacción emitiendo `MSG-FIJ-003`.
  - En edición: se recupera la información existente mediante el identificador de contrato (`#id`). Si no se localiza, se emite `MSG-FIJ-005`.
  - Ejecución transaccional atómica: se persiste la cabecera en la tabla de contratos y se genera de forma inmediata el registro de auditoría en la bitácora histórica (`RN-GLO-002`). Ante cualquier contingencia operativa, se aplica reversión completa de los cambios.
* **Resultado y Efecto de Negocio:** Alta o actualización del acuerdo marco en base de datos, garantizando la consistencia contractual y refrescando automáticamente la grilla principal.
* 📌 *Traza Legacy de Verificación:* Métodos `getModalContratoMarco()` y `saveContratoMarco()` en `controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php`.

#### Capacidad 3: Auditoría y Trazabilidad Histórica de Cambios Contractuales [HU-FIJ-CM-03]
* **Propósito Operativo:** Permitir la consulta cronológica y detallada de la bitácora inmutable de modificaciones y eventos de creación aplicados sobre cada contrato marco registrado.
* **Criterios de Entrada:** Identificador único de contrato marco seleccionado desde la grilla principal (`#table-cm`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Validación de parámetro: verificación de recepción del identificador de contrato válido (`#id`). En caso de ausencia, se notifica con `MSG-FIJ-008`.
  - Consulta en la tabla de bitácora histórica (`log_contrato_marco`) vinculando con la tabla de usuarios (`usuario`) para resolver el nombre formal del colaborador responsable.
  - Ordenamiento de resultados de forma cronológica descendente por fecha de registro.
  - Despliegue en ventana modal `#modalLogContratoMarco` sobre la grilla `#table-log-cm`, presentando usuario, fecha y hora de la transacción y el detalle estructurado de los campos afectados.
* **Resultado y Efecto de Negocio:** Disponibilidad de evidencia auditable y transparente sobre la gestión del ciclo de vida de los acuerdos marco con empresas colaboradoras.
* 📌 *Traza Legacy de Verificación:* Método `getLogContratoMarco()` en `controllers/cf_pqt_mantenimiento/C_mant_contrato_marco.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los contratos marco gestionados en este módulo impactan directamente en los siguientes procesos de la cadena de valor de Red Fija:
1. **Adjudicación de Obras e Itemplans:** El motor de asignación de contratas verifica que la empresa colaboradora seleccionada para un Itemplan disponga de un contrato marco activo y con fecha vigente, impidiendo la generación de proyectos a contratas no habilitadas.
2. **Generación de Órdenes de Pedido (PO):** La moneda definida en el contrato marco (`PEN` o `USD`) determina la divisa en que se emiten las solicitudes de compra y certificaciones de pago.
3. **Módulo de Mantenimiento de Preciarios:** Establece la base contractual sobre la cual se asocian las tarifas de mano de obra y materiales aplicables a cada proveedor.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario Exitoso 1 (Happy Path - Consulta de Contratos por Proveedor):**
  * **Dado que** el administrador cuenta con sesión activa y Permiso DB `434`,
  * **Cuando** selecciona una Empresa Colaboradora en `#cmbEmpresaColab` y presiona el botón Buscar,
  * **Entonces** el sistema consulta la base de datos y despliega en `#table-cm` la lista de contratos marco asociados con su código, nombre, proveedor, moneda, vigencia, fechas, estado y botones de acción.

* **Escenario Exitoso 2 (Happy Path - Alta Individual de Contrato Marco):**
  * **Dado que** el operador abre el diálogo `#modalContratoMarco` en modo creación,
  * **Cuando** ingresa un código de contrato único, nombre descriptivo, selecciona una empresa colaboradora sin contrato previo, define la moneda, vigencia en días y rango de fechas, presionando Guardar,
  * **Entonces** el sistema ejecuta la transacción atómica, inserta el contrato en base de datos, registra la bitácora en `log_contrato_marco`, actualiza la grilla y muestra el mensaje de registro exitoso.

* **Escenario Exitoso 3 (Happy Path - Consulta de Auditoría Histórica):**
  * **Dado que** el operador selecciona el botón de historial en la fila de un contrato marco en `#table-cm`,
  * **Cuando** el sistema recibe la solicitud con el identificador de contrato válido,
  * **Entonces** recupera los registros de `log_contrato_marco`, abre la ventana modal `#modalLogContratoMarco` y despliega la tabla `#table-log-cm` con los movimientos históricos ordenados cronológicamente.

* **Escenario de Bloqueo 1 (Código de Contrato Duplicado):**
  * **Dado que** el operador intenta registrar un contrato con un código que ya existe en el sistema,
  * **Cuando** confirma el guardado en el formulario modal,
  * **Entonces** el sistema detiene la transacción y despliega la notificación `MSG-FIJ-002`: `"Ya existe el contrato marco ingresado en el sistema"`.

* **Escenario de Bloqueo 2 (Proveedor con Contrato Previo Asignado):**
  * **Dado que** el operador intenta asociar un nuevo contrato marco a una empresa colaboradora que ya cuenta con un contrato registrado,
  * **Cuando** confirma la operación de alta,
  * **Entonces** el sistema interrumpe la transacción y emite la alerta `MSG-FIJ-003`: `"Ya existe un contrato marco asociado al proveedor ingresado"`.

* **Escenario de Bloqueo 3 (Acceso Denegado por Falta de Privilegios):**
  * **Dado que** un usuario intenta ingresar a la ruta `getMantContratoMarco` sin contar con el Permiso DB `434`,
  * **Cuando** el sistema evalúa la sesión y los permisos de usuario,
  * **Entonces** deniega el acceso y redirige a la pantalla de login mostrando la alerta `MSG-FIJ-001`: `"Su sesión ha expirado, ingrese nuevamente al sistema"`.
