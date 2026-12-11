---
flow_id: "FL-FIJ-RT-CHANGEECMAS"
name: "Consola de Cambio Masivo de EECC y Subproyecto"
domain: "fija"
subdomain: "mantenimiento"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Mantenimiento y Configuracion de Red Fija"
  priority: "Medium"
  labels: ["fija", "mantenimiento", "cambio_eecc", "subproyecto_masivo"]
  child_stories:
    - "HU-FIJ-CECC-01"
    - "HU-FIJ-CECC-02"
    - "HU-FIJ-CECC-03"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "changeecmas"
  permission_db_id: 318
  controller: "controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php"
  method: "index"
  tables_read:
    - "planobra"
    - "subproyecto"
    - "empresacolab"
    - "estadoplan"
    - "solicitud_orden_compra"
  tables_write:
    - "planobra"
    - "log_cambio_eecc_sub_pro_masivo"
  views:
    - "vf_pqt_plan_obra/v_cambiar_eecc_subpro_itemplan_masivo"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-029"
  - "RN-FIJ-030"
  - "RN-FIJ-031"
---

# Flujo Oficial de Cambio Masivo de EECC y Subproyecto (`changeecmas`)

> **Identificador del Flujo:** `FL-FIJ-RT-CHANGEECMAS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `mantenimiento`  
> **Sistema Orquestador:** `Plan Obra 2.0 / HubLean`  
> **Controlador Backend:** `controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Vista de Interfaz:** `views/vf_pqt_plan_obra/v_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Modelo de Datos:** `models/mf_pqt_plan_obra/M_cambiar_eecc_subpro_itemplan_masivo.php`  
> **Permiso DB:** `318` (`Cambiar EECC & Sub Proyecto`, Padre: `241` - `Nuevo Modelo`, Módulo: `4` - Mantenimiento)  
> **Épica Madre:** `HL-133`  
> **Historias Hijas:** `HU-FIJ-CECC-01`, `HU-FIJ-CECC-02`, `HU-FIJ-CECC-03`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-029`, `RN-FIJ-030`, `RN-FIJ-031`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El flujo **Cambio Masivo de EECC y Subproyecto** (`changeecmas`) regula y automatiza la reasignación en lote de Empresas Colaboradoras (EECC) y Subproyectos para obras de Red Fija en etapa inicial de planificación. Su objetivo principal es permitir a las áreas de Planificación, Despliegue y Control Presupuestal reconfigurar de manera ágil y masiva la contrata ejecutora o el subproyecto asignado a un conjunto de proyectos de obra (Itemplans), asegurando un estricto control de consistencia técnica y presupuestal.

La reasignación masiva previene errores operativos manuales mediante un mecanismo estructurado de 3 pasos: (1) Exportación de la plantilla oficial estandarizada, (2) Carga, análisis y validación automática fila a fila con previsualización en grilla diferenciada por colores (filas conformes en verde y filas observadas en rojo), y (3) Persistencia en bloque con registro simultáneo e inmutable en la bitácora de auditoría histórica.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Acceso autenticado a la consola web con Permiso DB `318` bajo el módulo de Mantenimiento (`4`), presentando la pantalla de gestión masiva y la grilla de verificación inicial.
- **Fin del Flujo:** Actualización efectiva en lote de los Itemplans validados, registro transaccional en la tabla de bitácora histórica y actualización de la vista operativa.

### 1.3 Matriz de Gobernanza RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Gestor de Obras Red Fija [GESTOR] | Administrador TDP [ADMINISTRADOR] | Soporte Operativo [SOPORTE] | HubLean Core / Backend |
|---|:---:|:---:|:---:|:---:|
| **1. Exportación de Plantilla Oficial Excel** | **A / R** | **R** | **I** | **S** (Genera Archivo Base) |
| **2. Carga y Validación Masiva Fila a Fila** | **A / R** | **R** | **C** | **R** (Aplica Reglas y Previsualiza) |
| **3. Revisión de Grilla e Inconsistencias** | **A / R** | **R** | **I** | **S** (Muestra Filas Conformes / Error) |
| **4. Confirmación y Persistencia Transaccional** | **A / R** | **R** | **I** | **R** (Actualiza Obra y Audita) |

### 1.4 Mapeo de Roles y Permisos RBAC
- **Permiso Específico:** `318` (`Cambiar EECC & Sub Proyecto`).
- **Permiso Agrupador Padre:** `241` (`Nuevo Modelo`).
- **Módulo Funcional:** `4` (`Mantenimiento y Configuración`).
- **Perfiles Autorizados (SSOT):**
  - `ADMINISTRADOR` (Perfil Administrador TDP): Acceso total para exportación, validación y confirmación en bloque.
  - `GESTOR DE OBRAS` / `PLANIFICADOR`: Carga operativa de reasignación de contratas por redistribución de carga de trabajo.
  - `CAP` (Control y Asignación Presupuestal): Supervisión de coherencia entre tipo de obra, subproyecto y contrata asignada.
  - `SOPORTE` / `TI_SOPORTE`: Asistencia técnica y auditoría de incidencias en cargas masivas.

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Acceso y Operación
1. **Autenticación y Permiso RBAC:** El usuario debe contar con sesión activa y tener asignado el Permiso DB `318` bajo el módulo de Mantenimiento (`4`).
2. **Estado de Plan Inicial Requerido:** Toda obra sujeta a reasignación debe encontrarse estrictamente en estado `Pre Registro [1]`. Las obras en estados posteriores (`Diseño [2]`, `En Obra [3]`, `Terminado [4]`, etc.) quedan bloqueadas por diseño.
3. **Incompatibilidad con SISEGO:** Los proyectos pertenecientes al flujo o tipología SISEGO están excluidos de este módulo y no pueden ser modificados masivamente por esta vía.
4. **Sin Solicitud de Orden de Compra (OC):** La obra no debe contar con una solicitud de Orden de Compra generada ni asociada previamente. Si existe una solicitud de OC registrada, la reasignación queda bloqueada preventivamente.

### 2.2 Catálogos de Dominio
El módulo interactúa directamente con los siguientes catálogos maestros del dominio Red Fija:
- **Catálogo de Estados de Plan (`estadoplan`):**
  - `Pre Registro [1]` (Único estado habilitado para cambio masivo de contrata o subproyecto).
  - Estados posteriores (`Diseño [2]`, `En Obra [3]`, etc.) originan rechazo preventivo.
- **Catálogo de Empresas Colaboradoras (`empresacolab`):**
  - Relación oficial de contratas homologadas para ejecución de obras de Red Fija.
  - Subconjunto de contratas integrales (`CAMPERU`, `QUANTA`) con validación de compatibilidad según el tipo de subproyecto.
- **Catálogo de Subproyectos (`subproyecto`):**
  - Clasificación por tipo de subproyecto: `Bucle [1]`, `Integral [2]` u `Obra Convencional / Otros`.
  - Regla de compatibilidad: Los subproyectos de tipo Bucle restringen la asignación de contratas integrales, mientras que los subproyectos de tipo Integral exigen obligatoriamente contratas homologadas para dicha modalidad.

---

## 3. Operativa Secuencial por Pestañas / Modalidades

El módulo funciona bajo una consola operativa estructurada en un flujo secuencial determinista de tres pasos:

### 3.1 Paso 1: Exportación de Plantilla de Datos
1. El usuario autenticado accede a la consola mediante la ruta `changeecmas`.
2. El sistema valida el Permiso DB `318`. De ser conforme, presenta la consola con la botonera de pasos y la grilla inicial vacía `#data-table`.
3. El operador pulsa el botón **1) Exportar Formato** (`#btnExportFormato` / `.btnExportar`).
4. El sistema genera de forma asíncrona la hoja de cálculo con la estructura de columnas requerida (`ITEMPLAN`, `EECC`, `SUBPROYECTO`) y suministra el enlace de descarga del archivo oficial.

### 3.2 Paso 2: Carga de Archivo y Validación Preventiva
1. El operador diligencia el archivo con la relación de Itemplans, la nueva EECC y opcionalmente el nuevo Subproyecto.
2. En la consola web, el operador selecciona el archivo mediante el campo de adjuntos `#fileEvidencia`.
3. El operador acciona el botón **2) Procesar Obras** (`#preLoadFile` / `#btnProcesar`).
4. El sistema carga el archivo en el servidor y procesa fila a fila aplicando las reglas de consistencia de negocio:
   - Existencia del Itemplan en base de datos.
   - Estado de la obra en `Pre Registro [1]`.
   - Exclusión de proyectos SISEGO.
   - Ausencia de solicitudes de Orden de Compra registradas.
   - Existencia y validez de la nueva Empresa Colaboradora solicitada.
   - Existencia y compatibilidad del nuevo Subproyecto con la modalidad de la contrata (Bucle vs. Integral).
5. El sistema construye y responde con la grilla consolidada `#contBodyTable`:
   - Filas conformes: Presentadas en formato estándar con observación `OK` y marcadas internamente para actualización.
   - Filas no conformes: Resaltadas visualmente en color de alerta con la observación específica de la causa de rechazo.
6. Si existen registros conformes, el sistema habilita el botón del paso final.

### 3.3 Paso 3: Confirmación y Persistencia Masiva
1. El operador revisa la grilla previsualizada verificando las observaciones reportadas.
2. El operador pulsa el botón **3) Actualizar** (`#btnActualizar`).
3. El sistema extrae el conjunto de registros validados y ejecuta la persistencia en lote:
   - Actualización de `idEmpresaColab` y `idSubProyecto` (si aplica) en la tabla maestra de obras.
   - Inserción en lote de las trazas de auditoría histórica en la bitácora (`log_cambio_eecc_sub_pro_masivo`) registrando valor anterior, nuevo valor, usuario ejecutor y fecha y hora de la transacción.
4. El sistema notifica la confirmación de la operación y restablece la consola para nuevos procesamientos.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart TD con Subgrafos)

```mermaid
flowchart TD
    subgraph sub_paso1 ["1. Fase de Preparación y Plantilla"]
        st_start(["🟢 Inicio: Consola de Cambio Masivo"]) --> act_verificar_permiso["🔐 Validar Permiso DB 318 y Sesión Activa"]
        act_verificar_permiso --> gw_perm{"❓ ¿Permiso Autorizado?"}
        gw_perm -->|No| st_denied["🔴 Bloqueo: Denegar Acceso y Redirigir a Login"]
        gw_perm -->|Sí| act_load_console["📋 Cargar Consola y Grilla Inicial (#data-table)"]
        act_load_console --> act_click_export["🖱️ Pulsar '1) Exportar Formato' (#btnExportFormato)"]
        act_click_export --> act_gen_excel["📥 Generar y Descargar Plantilla Oficial Excel"]
    end

    subgraph sub_paso2 ["2. Fase de Carga y Validación Masiva"]
        act_gen_excel --> act_attach_file["📎 Adjuntar Hoja de Cálculo (#fileEvidencia)"]
        act_attach_file --> act_click_process["🖱️ Pulsar '2) Procesar Obras' (#preLoadFile)"]
        act_click_process --> act_inspect_rows["🔍 Inspeccionar Filas y Validar Reglas de Negocio"]
        act_inspect_rows --> gw_eval_rules{"❓ ¿Fila Conforme?"}
        gw_eval_rules -->|Inconsistencia| act_row_error["⚠️ Marcar Fila Observada con Motivo de Rechazo"]
        gw_eval_rules -->|Conforme| act_row_ok["✅ Marcar Fila Conforme para Actualización"]
        act_row_error --> act_render_grid["📊 Desplegar Grilla Consolidada con Filas Validadas"]
        act_row_ok --> act_render_grid
    end

    subgraph sub_paso3 ["3. Fase de Persistencia y Auditoría"]
        act_render_grid --> gw_has_valid{"❓ ¿Existen Filas Conformes?"}
        gw_has_valid -->|No| st_no_valid["🔔 Detener: Corregir Inconsistencias en Plantilla"]
        gw_has_valid -->|Sí| act_click_update["🖱️ Pulsar '3) Actualizar' (#btnActualizar)"]
        act_click_update --> act_persist_batch["💾 Actualizar EECC y Subproyecto en Catálogo de Obras"]
        act_persist_batch --> act_audit_batch["📝 Registrar Transacción en Bitácora Histórica"]
        act_audit_batch --> act_notify_success["🎉 Notificar Operación Conforme y Limpiar Consola"]
        act_notify_success --> st_end(["🔴 Fin: Reasignación Masiva Concluida"])
    end

    st_denied --> st_end
    st_no_valid --> act_attach_file
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obras Red Fija
    participant UI as Consola Web (v_cambiar_eecc_subpro_itemplan_masivo)
    participant Core as Orquestador Masivo Plan Obra
    participant Repo as Repositorio Central (planobra / bitacora)

    Gestor->>UI: 1. Accede a la ruta /changeecmas
    UI->>Core: 2. Solicita inicialización de consola con sesión activa
    Core->>Core: 3. Valida Permiso DB 318 en módulo de Mantenimiento
    Core-->>UI: 4. Presenta consola con grilla vacía de 7 columnas
    
    alt Paso 1: Exportación de Plantilla
        Gestor->>UI: 5. Pulsa botón '1) Exportar Formato'
        UI->>Core: 6. Solicita generación de plantilla Excel
        Core->>Core: 7. Construye estructura oficial de columnas
        Core-->>UI: 8. Suministra ruta de descarga del archivo Excel
        UI-->>Gestor: 9. Descarga de plantilla de carga masiva
    end

    alt Paso 2: Carga y Validación Masiva
        Gestor->>UI: 10. Adjunta archivo completado y pulsa '2) Procesar Obras'
        UI->>Core: 11. Carga archivo de datos para inspección
        Core->>Core: 12. Lee archivo y recorre cada fila de datos
        loop Por cada Itemplan en el archivo
            Core->>Repo: 13. Consulta estado, proyecto, subproyecto y solicitudes OC del Itemplan
            Repo-->>Core: 14. Retorna atributos vigentes de la obra
            Core->>Core: 15. Evalúa estado Pre Registro, no SISEGO, sin OC y compatibilidad contrata
        end
        Core-->>UI: 16. Entrega grilla previsualizada con estados y observaciones
        UI-->>Gestor: 17. Despliega grilla con filas conformes y observadas
    end

    alt Paso 3: Confirmación y Actualización Masiva
        Gestor->>UI: 18. Pulsa botón '3) Actualizar'
        UI->>Core: 19. Envía conjunto de datos validados para persistencia
        Core->>Repo: 20. Actualiza en bloque EECC y Subproyecto en obras
        Core->>Repo: 21. Inserta en bloque trazas de auditoría histórica
        Repo-->>Core: 22. Confirma persistencia exitosa
        Core-->>UI: 23. Notifica confirmación y éxito de la operación
        UI-->>Gestor: 24. Cierra proceso y restablece formulario
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

### 5.1 Grilla Principal de Validación (`#data-table`)

| Columna | Etiqueta UI | Tipo de Dato | Origen y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| **Itemplan** | `ITEMPLAN` | Alfanumérico | Código unívoco del proyecto de obra evaluado. |
| **Estado Plan** | `ESTADO PLAN` | Texto | Descripción del estado operativo actual de la obra. |
| **EECC Actual** | `EECC ACTUAL` | Texto | Nombre de la Empresa Colaboradora actualmente asignada. |
| **Subproyecto Actual** | `SUBPROYECTO ACTUAL` | Texto | Subproyecto técnico actualmente asociado a la obra. |
| **EECC Nuevo** | `EECC NUEVO` | Texto | Nombre descriptivo de la nueva Empresa Colaboradora solicitada. |
| **Subproyecto Nuevo** | `SUB PROYECTO NUEVO` | Texto | Nombre descriptivo del nuevo Subproyecto solicitado. |
| **Observación** | `OBSERVACION` | Texto | Resultado de validación: `OK` o causa descriptiva de rechazo. |

### 5.2 Botonera de Control, Campos e Interacciones

| Componente UI | Selector / Atributo | Tipo de Control | Regla y Comportamiento |
| :--- | :--- | :--- | :--- |
| **Botón Exportar Formato** | `#btnExportFormato` / `.btnExportar` | Botón Primario | Genera y descarga la plantilla oficial de captura Excel. |
| **Campo Adjuntar Archivo** | `#fileEvidencia` / `#file` | Input File | Selección del archivo de datos Excel diligenciado por el usuario. |
| **Botón Procesar Obras** | `#preLoadFile` / `#btnProcesar` | Botón Primario | Dispara la carga, lectura y validación fila a fila del archivo adjunto. |
| **Buscador General Grilla** | `#data-table_filter` | Campo de Filtro | Permite filtrar dinámicamente las obras y observaciones en la grilla. |
| **Contenedor Filas Grilla** | `#contBodyTable` | Tbody HTML | Contenedor dinámico donde se inyectan las filas validadas. |
| **Ventana Modal Progreso** | `#modalProgreso` | Ventana Modal | Indicador visual de espera mientras se procesa la persistencia en lote. |
| **Botón Confirmar Actualizar** | `#btnActualizar` | Botón Primario | Ejecuta la actualización definitiva en bloque de los registros conformes. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Acceso a módulo sin permiso RBAC 318 | `MSG-FIJ-001` | `ERR_UNAUTHORIZED_ACCESS` | Control de Accesos / Seguridad | Redirección inmediata a pantalla de autenticación | "Su sesion expiro, porfavor vuelva a logearse." |
| Obra con solicitud de Orden de Compra activa | `MSG-FIJ-002` | `ERR_HAS_OC_REQUEST` | Gestión de Obras Red Fija | Bloqueo de reasignación y marca de fila en observación | "La obra cuenta con solicitud OC" |
| Intento de reasignación sobre proyectos SISEGO | `MSG-FIJ-003` | `ERR_SISEGO_NOT_ALLOWED` | Planificación y Despliegue | Bloqueo de reasignación y exclusión de la fila | "No esta permitido cambios para SISEGO" |
| Obra en estado operativo distinto a Pre Registro | `MSG-FIJ-004` | `ERR_INVALID_PLAN_STATUS` | Control de Obras Red Fija | Rechazo preventivo por avance operativo de la obra | "Itemplan en estado no valido, debe estar en Pre Registro" |
| Empresa Colaboradora no encontrada en catálogo | `MSG-FIJ-005` | `ERR_EECC_NOT_FOUND` | Gestión de Contratas | Observación de dato incorrecto en nombre de contrata | "Dato incorrecto en campo eecc nuevo" |
| Subproyecto solicitado no identificado en catálogo | `MSG-FIJ-006` | `ERR_SUBPROJECT_NOT_FOUND` | Configuración de Red Fija | Observación de subproyecto inexistente o erróneo | "Nuevo Subproyecto no reconocido" |
| Incompatibilidad entre tipo de subproyecto y contrata | `MSG-FIJ-007` | `ERR_EECC_SUBPROJECT_MISMATCH` | Planificación Técnica | Rechazo de asignación por restricción de modalidad | "EECC No permitida para el subproyecto seleccionado" |
| Itemplan ingresado inexistente en la plataforma | `MSG-FIJ-008` | `ERR_ITEMPLAN_NOT_FOUND` | Gestión de Datos Maestros | Fila observada indicando que el código no existe | "Itemplan No reconocido o no existe." |
| Falla al cargar o mover el archivo en el servidor | `MSG-FIJ-009` | `ERR_UPLOAD_FILE` | Soporte e Infraestructura | Interrupción de proceso y notificación de error | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Inconsistencia o ausencia de datos en lote a procesar | `MSG-FIJ-010` | `ERR_DATA_CORRUPT` | Calidad de Datos | Cancelación de transacción y alerta preventiva | "Se detectaron datos corruptos, comuniquese con CAP" |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

- **RN-GLO-001 (Control de Acceso RBAC por Módulo):** El acceso a la consola de cambio masivo de contratas y subproyectos requiere autenticación activa y asignación del Permiso DB `318` bajo el módulo de Mantenimiento (`4`).
- **RN-GLO-002 (Trazabilidad y Auditoría Transaccional):** Toda actualización masiva de obras debe registrar en la bitácora histórica (`log_cambio_eecc_sub_pro_masivo`) el Itemplan intervenido, la EECC anterior y nueva, el subproyecto anterior y nuevo, el usuario ejecutor y la marca de tiempo de la transacción.
- **RN-FIJ-001 (Integridad Territorial y Contractual):** La Empresa Colaboradora y el Subproyecto definen la responsabilidad de ejecución técnica, el régimen tarifario de mano de obra y la asignación contractual de las actividades de Red Fija.
- **RN-FIJ-029 (Restricción de Estado Inicial de Plan):** La modificación masiva de contrata o subproyecto únicamente está autorizada para obras en estado `Pre Registro [1]`. Cualquier obra que haya avanzado a diseño, licencias o ejecución física debe gestionarse mediante los canales de cambio formal individual.
- **RN-FIJ-030 (Incompatibilidad con Proyectos SISEGO):** Prohibida la alteración de EECC o subproyecto a través de esta consola para obras pertenecientes al proyecto SISEGO, debido a que su adjudicación contractual obedece a reglas de cotización específicas.
- **RN-FIJ-031 (Bloqueo por Solicitud de Orden de Compra Previa):** Toda obra que presente una solicitud de Orden de Compra (OC) registrada queda automáticamente bloqueada para cambios de contrata o subproyecto, preservando la consistencia presupuestal con SAP.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Exportación de Plantilla Oficial de Carga Masiva [HU-FIJ-CECC-01]
* **Propósito Operativo:** Suministrar al gestor de obras el archivo de hoja de cálculo estructurado y estandarizado con los encabezados requeridos para el ingreso en lote de Itemplans, Empresas Colaboradoras y Subproyectos destino.
* **Criterios de Entrada:** Usuario autenticado con Permiso DB `318`. Accionamiento del botón de exportación en la consola principal.
* **Lógica de Decisión y Reglas de Negocio:** Construye de forma automatizada el libro de cálculo con las columnas `ITEMPLAN`, `EECC` y `SUBPROYECTO`, aplicando estilos corporativos en cabeceras y suministrando la descarga directa al navegador.
* **Resultado y Efecto de Negocio:** Disposición de la plantilla homologada que asegura el formato correcto para evitar rechazos en el proceso de lectura masiva.
* 📌 *Traza Legacy de Verificación:* Endpoint `exChangeEecc` en `controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php` (`getExcelPartidasMO()`).

#### Capacidad 2: Carga, Inspección y Validación Preventiva de Obras [HU-FIJ-CECC-02]
* **Propósito Operativo:** Procesar la hoja de cálculo cargada por el usuario inspeccionando fila a fila la consistencia de cada Itemplan contra las reglas de negocio de estado, tipo de proyecto, ausencia de OC y compatibilidad de contrata, visualizando los resultados en grilla interactiva.
* **Criterios de Entrada:** Archivo de datos adjunto (`.xls` o `.xlsx`) mediante el campo `#fileEvidencia` y pulsación del comando procesar.
* **Lógica de Decisión y Reglas de Negocio:**
  - Lee fila a fila extrayendo Itemplan, EECC y Subproyecto.
  - Verifica existencia del Itemplan (`getInfoItemplanToEditEECC`).
  - Valida que el estado sea estrictamente `Pre Registro [1]` (`RN-FIJ-029`).
  - Bloquea obras de proyectos SISEGO (`RN-FIJ-030`).
  - Bloquea obras con solicitudes de OC registradas (`RN-FIJ-031`).
  - Valida existencia de nueva EECC y compatibilidad con el subproyecto destino (Bucle vs. Integral).
  - Clasifica las filas en conformes (`getHtmlOk`) o con error (`getHtmlError`) y genera la grilla consolidada `#contBodyTable`.
* **Resultado y Efecto de Negocio:** Visibilidad inmediata de los registros aptos para migración y detección temprana de inconsistencias antes de alterar la base de datos de obras.
* 📌 *Traza Legacy de Verificación:* Endpoint `upChangueEecc` en `controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php` (`uploadPOMO()`, `makeHTMLBodyTable()`).

#### Capacidad 3: Persistencia Transaccional en Bloque y Registro en Bitácora [HU-FIJ-CECC-03]
* **Propósito Operativo:** Confirmar y persistir la reasignación de Empresa Colaboradora y Subproyecto para todas las obras validadas satisfactoriamente, registrando simultáneamente la traza completa de auditoría.
* **Criterios de Entrada:** Grilla con registros conformes validados y accionamiento del comando de actualización (`#btnActualizar`).
* **Lógica de Decisión y Reglas de Negocio:**
  - Deserializa el paquete de registros validados.
  - Actualiza en lote (`update_batch`) los campos de contrata y subproyecto en la tabla maestra de obras.
  - Inserta en lote (`insert_batch`) los registros de auditoría en `log_cambio_eecc_sub_pro_masivo` con usuario ejecutor y fecha y hora de la transacción (`RN-GLO-002`).
  - Notifica el resultado final de la actualización.
* **Resultado y Efecto de Negocio:** Reasignación efectiva de contratas consolidada en la plataforma y trazabilidad histórica completa para comités de control de obras.
* 📌 *Traza Legacy de Verificación:* Endpoint `saChangueEecc` en `controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php` (`regMasiveOcSol()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Asignación de Diseños y Cotizaciones:** Las obras reasignadas derivan automáticamente los requerimientos de diseño y cotización hacia la nueva contrata adjudicada.
2. **Emisión de Solicitudes de Orden de Compra:** Al avanzar a etapas posteriores, las órdenes de compra se emitirán a favor del nuevo proveedor o contrata configurada.
3. **Control y Liquidación de Obras:** La imputación de costos de mano de obra y materiales se conciliará con las tarifas y contratos de la nueva EECC.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Exportación Satisfactoria de Plantilla Oficial (Happy Path)**
  * **Dado que** el Gestor de Obras cuenta con sesión activa y Permiso DB `318`,
  * **Cuando** pulsa el botón '1) Exportar Formato',
  * **Entonces** el sistema genera y descarga el archivo Excel con las columnas `ITEMPLAN`, `EECC` y `SUBPROYECTO`.

* **Escenario 2: Validación Conforme de Lote de Obras en Pre Registro**
  * **Dado que** el operador adjunta un archivo con Itemplans válidos en estado `Pre Registro [1]`, sin solicitudes de OC y no pertenecientes a SISEGO,
  * **Cuando** pulsa el botón '2) Procesar Obras',
  * **Entonces** el sistema despliega las filas en la grilla `#data-table` con la observación `OK` y habilita el botón de confirmación.

* **Escenario 3: Bloqueo Preventivo ante Obra con Solicitud de OC o Proyecto SISEGO**
  * **Dado que** el archivo contiene un Itemplan con solicitud de OC activa o perteneciente al proyecto SISEGO,
  * **Cuando** el sistema procesa el archivo,
  * **Entonces** la fila se resalta en color de alerta mostrando la observación `La obra cuenta con solicitud OC` o `No esta permitido cambios para SISEGO`, impidiendo su persistencia errónea.

* **Escenario 4: Persistencia y Auditoría Exitosa de Reasignación en Bloque**
  * **Dado que** la grilla presenta filas conformes validadas,
  * **Cuando** el operador presiona el botón '3) Actualizar',
  * **Entonces** el sistema actualiza la contrata y subproyecto de las obras en la base de datos, inserta las trazas en la bitácora de auditoría histórica y notifica la confirmación de la operación.
