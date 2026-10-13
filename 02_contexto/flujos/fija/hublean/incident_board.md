---
flow_id: FL-FIJ-RT-SUPPORT_CHANNEL
parent_flow: FL-FIJ-PADRE-235
name: "Flujo Atómico - Incident Board"
domain: fija
bounded_context: soporte_hublean
application: HubLean
version: 2.1.0
status: APROBADO
participants:
  - Gestor Integratel / Solicitante
  - Analista (Controller / Gestor de Obra)
  - Soporte TI / Programador
  - HubLean Core / Sistema Orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-SUP-001
  - RN-SUP-002
  - RN-SUP-003
route: "support_channel"
permission_db_id: 220
fg_modulo: 5
---

# Flujo Oficial de Incident Board (`support_channel`)

> **Identificador del Flujo:** `FL-FIJ-RT-SUPPORT_CHANNEL`  
> **Flujo Padre:** `FL-FIJ-PADRE-235` (`Support`)  
> **Dominio:** Red Fija (`fija`)  
> **Subdominio / Bounded Context:** `soporte_hublean`  
> **Sistema Orquestador:** HubLean (Módulo Red Fija / Mesa de Soporte)  
> **Cobertura de Rutas:** `support_channel`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-SUP-001, RN-SUP-002, RN-SUP-003`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Permitir la **creación, consulta, evaluación, atención técnica y seguimiento interactivo de tickets (incidencias o requerimientos)** para solicitar soporte funcional y técnico sobre los diferentes paneles, módulos y procesos operativos del ecosistema HubLean.

El módulo articula el ciclo de vida colaborativo entre tres actores principales:
1. **Gestor Integratel / Solicitante:** Registra el ticket ante un bloqueo o necesidad operativa, colocándolo en el estado inicial **`SOLICITADO`**.
2. **Analista (Controller / Gestor de Obra):** Evalúa la solicitud para aceptarla (**`EN ATENCIÓN`**) o rechazarla (**`CERRADO`**). Si es una solución funcional que no amerita desarrollo, la resuelve directamente (**`ATENDIDO`**). Si amerita cambio de software o corrección técnica especializada, la deriva al equipo de programación (**`SOPORTE`**). Asimismo, es el encargado de auditar y validar la solución entregada por el programador en el estado **`REVISION`**, decidiendo si la aprueba (**`ATENDIDO`**) o si la devuelve con observaciones (**`OBSERVADO`**).
3. **Soporte TI / Programador:** Recibe el ticket en estado **`SOPORTE`** (o reingresado desde **`OBSERVADO`**), implementa la corrección o desarrollo de software y lo traslada a **`REVISION`** para que el analista efectúe las pruebas de control de calidad.

El flujo secuencial de estados de negocio se rige por:
$$\text{SOLICITADO} \longrightarrow \begin{cases} \text{CERRADO} & \text{(Rechazado por Analista)} \\ \text{EN ATENCIÓN} & \text{(Aceptado por Analista)} \longrightarrow \begin{cases} \text{ATENDIDO} & \text{(Solución directa del Analista)} \\ \text{SOPORTE} & \text{(Derivado a Programador)} \longrightarrow \text{REVISION} \longrightarrow \begin{cases} \text{ATENDIDO} & \text{(Aprobado)} \\ \text{OBSERVADO} \longrightarrow \text{REVISION} & \text{(Corregido)} \end{cases} \end{cases} \end{cases}$$

### 1.2 Alcance
Aplica transversalmente a los usuarios de **Gestión de Red de Integratel (TDP)**, **Empresas Colaboradoras (EECC)**, **Gestores de Quiebres**, **Analistas / Controllers**, y **Desarrolladores / Soporte TI** sobre la totalidad de paneles funcionales del sistema (`BUCLE-PEXT`, `BUCLE-PINT`, `+DESPLIEGUE`, `SITE INVENTORY`, `PANGEA`, `VALIDACION DIGITAL`).

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI por Rol Operativo

| Actividad Operativa | Gestor Integratel (Solicitante) | Analista (Controller / Gestor) | Soporte TI / Programador | HubLean Orquestador |
| :--- | :---: | :---: | :---: | :---: |
| **Registrar Ticket (Estado SOLICITADO)** | **R / A** | **I** | **I** | **C (Genera Cód. Obs.)** |
| **Evaluar y Aceptar/Rechazar (EN ATENCIÓN / CERRADO)** | **I** | **R / A** | **I** | **C (Actualiza Estado)** |
| **Atención Directa del Analista (Pase a ATENDIDO)** | **I** | **R / A** | **I** | **C (Cierra Ciclo)** |
| **Derivar a Soporte Técnico (Pase a SOPORTE)** | **I** | **R / A** | **I** | **C (Encola a TI)** |
| **Desarrollo / Fix de TI y Envío a REVISION** | **I** | **I** | **R / A** | **C (Notifica Analista)** |
| **Validar Solución (ATENDIDO u OBSERVADO)** | **I** | **R / A** | **C** | **C (Actualiza Estado)** |
| **Interactuar en Chat "Seguimiento de Ticket!"** | **R** | **R** | **R** | **I (Logs Timestamps)** |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas |
| :--- | :---: | :--- | :--- |
| **Gestor Integratel / Solicitante** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Registrar ticket (`SOLICITADO`), consultar bandeja y participar en chat |
| **Empresa Colaboradora (EECC)** | `ID: 91 - JEFE DE OBRA EECC` | `fija:core:view` | Registrar incidencias de obra y hacer seguimiento |
| **Analista (Controller / Gestor)** | `ID: 41 - ADMINISTRADOR HUBLEAN` | `fija:support:manage` | Aceptar (`EN ATENCIÓN`), rechazar (`CERRADO`), resolver (`ATENDIDO`), derivar (`SOPORTE`) y auditar (`REVISION` / `OBSERVADO`) |
| **Soporte TI / Programador** | `ID: 99 - SOPORTE TI / DEVELOPER`| `fija:support:developer`| Atender ticket técnico (`SOPORTE`), corregir (`OBSERVADO`) y enviar a `REVISION` |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Asignación de código correlativo anual, control de máquina de estados y auditoría inmutable |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y de Negocio (Flowchart TD Mermaid)

```mermaid
flowchart TD
    subgraph sub_console ["1. Bandeja Principal (Incident Board /support_channel)"]
        st_start(["🟢 Inicio: Acceso a Incident Board"]) --> act_ver_bandeja["📋 Cargar Bandeja Principal:<br>Filtros y Tabla de Registros"]
        act_ver_bandeja --> act_filtros["🔍 Filtrar por Estado (SOLICITADO, EN ATENCIÓN, SOPORTE, REVISION, OBSERVADO, ATENDIDO, CERRADO),<br>Panel, Módulo, Tipo Observación, Código Observación"]
        act_filtros --> btn_consultar["🖱️ Clic en Botón 'CONSULTAR' (#btnConsultar)"]
        btn_consultar --> act_render_tbl["📊 Renderizar Tabla de Resultados con 12 Columnas"]
    end

    subgraph sub_registro ["2. Registro de Ticket (Gestor Integratel / Solicitante)"]
        act_render_tbl -->|"Clic en 'REGISTRAR'"| act_open_modal["🪟 Desplegar Modal Progresivo de Registro (#modalRegistrarTicket)"]
        act_open_modal --> inp_datos["📋 Completar Formulario:<br>• Naturaleza: INCIDENCIA / REQUERIMIENTO<br>• Panel y Módulo dependiente<br>• Tipo Observación tipificado<br>• Itemplan / Madre (Opcionales)<br>• COMENTARIO (Obligatorio) y ADJUNTO (PDF Opcional)"]
        inp_datos --> btn_guardar["🖱️ Clic en Botón 'Registrar' (#btnGuardarTicket)"]
        btn_guardar --> act_gen_cod["⚡ HubLean genera Código Observación (ej. 20250102-000073)"]
        act_gen_cod --> st_solicitado["🏷️ Estado: SOLICITADO<br>(Estado Inicial del Ticket)"]
        act_gen_cod --> act_msg_ok["🔔 Notificación: 'Se registró correctamente: 20250102-000073'"]
    end

    subgraph sub_analista ["3. Evaluación y Gestión del Analista"]
        st_solicitado --> gw_eval_analista{"❓ Evaluación del Analista:<br>¿Acepta el Ticket?"}
        gw_eval_analista -->|"Rechaza Ticket"| st_cerrado_rech["🔴 Estado: CERRADO<br>(Ticket Rechazado por Improcedencia)"]
        gw_eval_analista -->|"Acepta Ticket"| st_en_atencion["🏷️ Estado: EN ATENCIÓN<br>(Analista asume la gestión)"]

        st_en_atencion --> gw_tipo_sol{"❓ ¿Requiere Soporte Técnico / Programador?"}
        gw_tipo_sol -->|"No (Solución Funcional Directa)"| st_atendido_directo["🏷️ Estado: ATENDIDO<br>(Solución brindada directamente por el Analista)"]
        gw_tipo_sol -->|"Sí (Requiere Software / Fix)"| st_soporte["🏷️ Estado: SOPORTE<br>(Derivado al Programador de TI)"]
    end

    subgraph sub_programador ["4. Atención Técnica por Soporte Programador"]
        st_soporte --> act_desarrollo["💻 Programador ejecuta desarrollo, script o corrección técnica de software"]
        act_desarrollo --> st_revision["🏷️ Estado: REVISION<br>(Programador envía desarrollo al Analista para revisión)"]
    end

    subgraph sub_calidad ["5. Control de Calidad y Validación del Analista"]
        st_revision --> gw_valida_analista{"❓ ¿Solución Técnica Conforme en Pruebas?"}
        gw_valida_analista -->|"Observado (Presenta Fallas)"| st_observado["🏷️ Estado: OBSERVADO<br>(Se regresa al Programador para corregir)"]
        st_observado --> act_desarrollo
        gw_valida_analista -->|"Aprobado (Satisfactorio)"| st_atendido_final["🏷️ Estado: ATENDIDO<br>(Solución validada conforme por el Analista)"]
        st_atendido_final --> st_cerrado_ok(["🔴 Estado: CERRADO<br>(Ticket Concluido Exitosamente)"])
        st_atendido_directo --> st_cerrado_ok
    end

    subgraph sub_interactivo ["6. Seguimiento y Comunicación Interactiva"]
        act_render_tbl -->|"Clic en enlace 'Código Observación'"| act_open_info["🪟 Desplegar Ventana 'INFORMACION OBSERVACION'<br>(Línea de Tiempo, Solicitante, Responsable, Comentarios y Adjuntos)"]
        act_render_tbl -->|"Clic en ícono Chat (Columna Acción)"| act_open_chat["🪟 Desplegar Panel 'Seguimiento de Ticket!'<br>(Historial continuo, imágenes PNG/JPG, timestamps)"]
    end
```

---

### 2.2 Diagrama de Secuencia de Interacción End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Integratel (Solicitante)
    participant UI as Consola Web Incident Board
    participant Core as HubLean Core (Spring Boot 3)
    actor Analista as Analista (Controller / Gestor)
    actor Dev as Soporte TI / Programador
    participant DB as Base de Datos PostgreSQL

    Note over Gestor,DB: FASE 1: REGISTRO DEL TICKET (ESTADO INICIAL: SOLICITADO)
    Gestor->>UI: 1. Presiona "REGISTRAR", completa modal progresivo y comentario obligatorio
    UI->>Core: 2. POST /api/v1/support/tickets (DTO de registro)
    Core->>Core: 3. Valida RN-SUP-001 y genera código correlativo (ej. 20250102-000073)
    Core->>DB: 4. Inserta ticket con estado 'SOLICITADO' y estampa Fecha Solicitada
    Core-->>UI: 5. Retorna confirmación exitosa con código
    UI-->>Gestor: 6. Muestra mensaje: "Se registró correctamente: 20250102-000073"

    Note over Analista,DB: FASE 2: EVALUACIÓN DEL ANALISTA (EN ATENCIÓN vs CERRADO)
    Analista->>UI: 7. Consulta ticket en bandeja y evalúa solicitud
    alt Ticket Improcedente o Duplicado
        Analista->>UI: 8a. Rechaza ticket con motivo justificado
        UI->>Core: 9a. PATCH /api/v1/support/tickets/{id}/status {estado: 'CERRADO'}
        Core->>DB: 10a. Actualiza estado a 'CERRADO' y registra Fecha Cierre
    else Ticket Procedente y Aprobado
        Analista->>UI: 8b. Acepta ticket para atención funcional
        UI->>Core: 9b. PATCH /api/v1/support/tickets/{id}/status {estado: 'EN ATENCION'}
        Core->>DB: 10b. Actualiza estado a 'EN ATENCION' y estampa Fecha Aprobada
    end

    Note over Analista,Dev: FASE 3: ATENCIÓN DIRECTA vs DERIVACIÓN A SOPORTE TI
    alt Solución Funcional Directa (No requiere TI)
        Analista->>UI: 11a. Aplica solución funcional y registra respuesta
        UI->>Core: 12a. PATCH /api/v1/support/tickets/{id}/status {estado: 'ATENDIDO'}
        Core->>DB: 13a. Actualiza estado a 'ATENDIDO' (Fecha Atención)
    else Requiere Desarrollo o Corrección de Software
        Analista->>UI: 11b. Deriva ticket al equipo de desarrollo
        UI->>Core: 12b. PATCH /api/v1/support/tickets/{id}/status {estado: 'SOPORTE'}
        Core->>DB: 13b. Actualiza estado a 'SOPORTE' y estampa Fecha Envío Soporte
        
        Note over Dev,Analista: FASE 4: DESARROLLO TÉCNICO Y ENVÍO A REVISIÓN
        Dev->>Core: 14. Trabaja corrección/fix y concluye implementación
        Dev->>UI: 15. Envía ticket para revisión del Analista
        UI->>Core: 16. PATCH /api/v1/support/tickets/{id}/status {estado: 'REVISION'}
        Core->>DB: 17. Actualiza estado a 'REVISION' y notifica al Analista

        Note over Analista,Dev: FASE 5: CONTROL DE CALIDAD (OBSERVADO vs ATENDIDO)
        Analista->>UI: 18. Ejecuta pruebas de validación funcional
        alt Solución Presenta Fallas o Inconsistencias
            Analista->>UI: 19a. Devuelve ticket con observaciones técnicas
            UI->>Core: 20a. PATCH /api/v1/support/tickets/{id}/status {estado: 'OBSERVADO'}
            Core->>DB: 21a. Actualiza estado a 'OBSERVADO' (retorna a cola del Programador)
            Dev->>Dev: Subana observaciones y reenvía a REVISION (paso 15)
        else Solución Conforme y Satisfactoria
            Analista->>UI: 19b. Aprueba solución en pruebas
            UI->>Core: 20b. PATCH /api/v1/support/tickets/{id}/status {estado: 'ATENDIDO'}
            Core->>DB: 21b. Actualiza estado a 'ATENDIDO' y cierra ciclo formalmente en 'CERRADO'
        end
    end
```

---

## 3. Desglose de Procesos por Módulo Funcional, Selectores UI y Componentes

### 3.1 Componentes de Interfaz y Filtros de Bandeja Principal

La consola de **Incident Board** presenta un panel de búsqueda avanzada y una tabla estructurada de resultados operacionales:

#### 3.1.1 Panel de Filtros Multicriterio
* **`Estado` (`#cmbEstado`):** Menú desplegable para filtrar por el estado operativo del ticket bajo el catálogo oficial:
  - `TODOS`
  - `SOLICITADO` (Estado inicial al registrar)
  - `EN ATENCIÓN` (Ticket aceptado por el Analista)
  - `SOPORTE` (Derivado al Programador de TI)
  - `REVISION` (Entregado por el Programador para revisión del Analista)
  - `OBSERVADO` (Devuelto al Programador por observaciones detectadas en revisión)
  - `ATENDIDO` (Resuelto satisfactoriamente por Analista o tras validación técnica)
  - `CERRADO` (Ticket rechazado o concluido definitivamente)
* **`Panel` (`#cmbPanel`):** Desplegable para seleccionar el macro-proceso o área del sistema afectada (`BUCLE-PEXT`, `BUCLE-PINT`, `+DESPLIEGUE`, `SITE INVENTORY`, `PANGEA`, `VALIDACION DIGITAL`).
* **`Módulo` (`#cmbModulo`):** Desplegable dinámico filtrado según el Panel seleccionado (ej. `4. DISEÑO`, `8. VALIDACION OBRA`).
* **`Tipo Observación` (`#cmbTipoObservacion`):** Catálogo de causales tipificadas (ej. `01. PROBLEMA CON WORKFLOW`, `03. PROBLEMA CON FUNCIONALIDAD`).
* **`Código Observación` (`#txtCodigoObservacion`):** Campo de texto libre para búsqueda directa por código generado (ej. `20250102-000073`).
* **Botón `CONSULTAR` (`#btnConsultar`):** Ejecuta la consulta asíncrona hacia el backend y refresca la grilla.
* **Botón `REGISTRAR` (`#btnRegistrar`):** Dispara la apertura del modal progresivo de creación de ticket.

#### 3.1.2 Estructura de Columnas de la Tabla de Registros (`#tblIncidentBoard`)
La tabla muestra el listado consolidado de tickets con **12 columnas oficiales**:

| # | Columna en Pantalla | Selector / Campo | Descripción Funcional y Trazabilidad |
| :-: | :--- | :--- | :--- |
| **1** | **Acción** | `#btnSeguimientoChat` | Botón con ícono tipo chat que abre el panel interactivo *"Seguimiento de Ticket!"*. |
| **2** | **Código Observación**| `#lnkCodigoObs` | Enlace hipervínculo con el código único (ej. `20250102-000073`) que abre la ventana *"INFORMACION OBSERVACION"*. |
| **3** | **Itemplan** | `itemplan` | Identificador único de la obra en Red Fija asociada al ticket (opcional). |
| **4** | **Itemplan Madre** | `itemplan_madre` | Identificador de la obra madre o macro-proyecto (opcional). |
| **5** | **Panel** | `panel_desc` | Macro-área del sistema seleccionada (ej. `BUCLE-PEXT`, `+DESPLIEGUE`). |
| **6** | **Tipo** | `tipo_ticket` | Naturaleza del ticket registrada (`INCIDENCIA` o `REQUERIMIENTO`). |
| **7** | **Módulo** | `modulo_desc` | Subproceso o situación/estado del panel afectado (ej. `4. DISEÑO`, `8. VALIDACION OBRA`). |
| **8** | **Tipo Observación** | `tipo_obs_desc` | Problema tipificado de catálogo (ej. `01. PROBLEMA CON WORKFLOW`). |
| **9** | **Estado** | `estado_desc` | Estado de avance operativo del ticket (`SOLICITADO`, `EN ATENCIÓN`, `SOPORTE`, `REVISION`, `OBSERVADO`, `ATENDIDO`, `CERRADO`). |
| **10**| **Fechas Operativas** | `fechas_grupo` | Matriz de 4 hitos temporales auditables: **Fecha Solicitada**, **Fecha Aprobada**, **Fecha Envío Soporte**, **Fecha Cierre**. |
| **11**| **Solicitante** | `usuario_solicita` | Nombre, usuario y empresa del Gestor Integratel o EECC emisor. |
| **12**| **Responsable** | `usuario_responsable`| Analista (Controller) o Programador de Soporte asignado actualmente al caso. |

---

### 3.2 Modales de Interfaz y Paneles de Seguimiento

#### 3.2.1 Modal Progresivo de Generación de Ticket (`#modalRegistrarTicket`)
Se despliega al accionar el botón **`REGISTRAR`** en la cabecera de la consola:
1. **Naturaleza Ticket (`#cmbNaturaleza`):** Desplegable de selección obligatoria entre `INCIDENCIA` o `REQUERIMIENTO`.
2. **Panel (`#cmbModalPanel`):** Selección del área (`BUCLE-PEXT`, `BUCLE-PINT`, `+DESPLIEGUE`, `SITE INVENTORY`, `PANGEA`, `VALIDACION DIGITAL`).
3. **Módulo (`#cmbModalModulo`):** Selección reactiva dependiente del Panel (ej. `4. DISEÑO`, `8. VALIDACION OBRA`).
4. **Tipo Observación (`#cmbModalTipoObs`):** Catálogo tipificado de anomalías (`01. PROBLEMA CON WORKFLOW`, `03. PROBLEMA CON FUNCIONALIDAD`, etc.).
5. **Datos del Problema:**
   - **`Itemplan` e `Itemplan Madre`:** Campos alfanuméricos opcionales.
   - **`COMENTARIO` (`#txtModalComentario`):** Área de texto **obligatoria** para describir detalladamente la situación.
   - **`ADJUNTO` (`#fileModalAdjunto`):** Control opcional para subir evidencia documental (`.pdf`, `.zip`, máx 25 MB).
6. **Validación y Guardado:**
   - Botón de comando **`Registrar`** (`#btnGuardarTicket`).
   - Al hacer clic, el sistema genera de forma automática el **Código de Observación** correlativo anual (ej. `20250102-000073`).
   - El ticket se ingresa a la base de datos en estado inicial **`SOLICITADO`**.
   - Muestra el mensaje informativo de éxito:  
     $$\text{“Se registró correctamente: 20250102-000073”}$$

---

#### 3.2.2 Ventana de Detalle: "INFORMACION OBSERVACION" (`#modalInfoObservacion`)
Se abre al hacer clic sobre el enlace interactivo del **Código Observación** en la tabla:
* **Cabecera de Participantes:** Datos del **Solicitante** y del **Responsable (Analista / Programador)** asignado.
* **Línea de Tiempo Operativa (Timeline):** Visualización cronológica de 4 hitos secuenciales:
  1. *Fecha de Solicitud:* Momento exacto de registro en estado `SOLICITADO`.
  2. *Fecha de Aprobación:* Momento en que el Analista acepta el ticket pasando a `EN ATENCIÓN`.
  3. *Fecha de Envío a Soporte:* Momento en que se escala al equipo de programadores (`SOPORTE`).
  4. *Fecha de Cierre:* Conclusión del caso (`ATENDIDO` / `CERRADO`).
* **Detalle del Problema (Solicitante):** Comentarios y adjuntos del usuario creador.
* **Respuesta y Resolución:** Comentarios y adjuntos ingresados por el Analista y/o el Programador asignado.

---

#### 3.2.3 Panel Interactivo: "Seguimiento de Ticket!" (`#panelSeguimientoTicket`)
Se activa al hacer clic sobre el botón de acción con **ícono tipo chat** en la primera columna:
* **Historial Cronológico:** Hilo continuo y ordenado de la conversación tripartita (Solicitante, Analista y Programador).
* **Soporte Multimedia:** Visualización embebida y descarga directa de archivos adjuntos (imágenes `.png`, `.jpg`, `.jpeg` y documentos `.pdf`).
* **Estampas de Tiempo (Timestamps):** Fecha y hora exacta de cada intervención para auditoría inmutable.
* **Caja de Respuesta:** Permite ingresar nuevos mensajes y adjuntos para mantener la coordinación viva.

---

### 3.3 Catálogos y Datos Operativos del Módulo

#### 3.3.1 Naturaleza del Ticket
* `INCIDENCIA` (Interrupción operativa o falla del sistema).
* `REQUERIMIENTO` (Petición de configuración, habilitación o cambio de datos).

#### 3.3.2 Catálogo de Estados Oficiales del Ticket (`RN-SUP-003`)
1. **`SOLICITADO`:** Estado inicial generado automáticamente al registrar el ticket por el Gestor de Integratel.
2. **`EN ATENCIÓN`:** El Analista evalúa el ticket y lo acepta formalmente para su atención.
3. **`CERRADO`:** El ticket es rechazado por el Analista en la evaluación inicial, o archivado tras su resolución final.
4. **`SOPORTE`:** El Analista deriva el ticket al equipo de programadores / TI para atención de software o bugfix.
5. **`REVISION`:** El Programador concluye el desarrollo y traslada el ticket al Analista para que revise y pruebe la solución.
6. **`OBSERVADO`:** El Analista detecta que la solución del programador presenta fallas o no cumple el requerimiento, devolviéndolo al programador para que corrija.
7. **`ATENDIDO`:** El ticket queda resuelto satisfactoriamente (ya sea por solución funcional directa del Analista o tras la aprobación conforme de la solución del programador en `REVISION`).

#### 3.3.3 Matriz Oficial de Transiciones de Estados

| # | Estado Origen | Acción / Evento Disparador | Estado Destino | Actor Responsable | Condición / Detalle Operativo |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | *N/A (Inicio)* | Gestor Integratel registra en modal | `SOLICITADO` | Gestor Integratel | Genera código correlativo anual (ej. `20250102-000073`). |
| **2a**| `SOLICITADO` | Analista acepta el ticket | `EN ATENCIÓN` | Analista (Controller) | Admisión formal del requerimiento para gestión. |
| **2b**| `SOLICITADO` | Analista rechaza el ticket | `CERRADO` | Analista (Controller) | Ticket improcedente, incompleto o duplicado. |
| **3a**| `EN ATENCIÓN` | Analista brinda solución funcional directa | `ATENDIDO` | Analista (Controller) | Solución sin intervención de código de software. |
| **3b**| `EN ATENCIÓN` | Analista deriva a programación/TI | `SOPORTE` | Analista (Controller) | Requiere corrección técnica o desarrollo de software. |
| **4** | `SOPORTE` | Programador entrega desarrollo para pruebas | `REVISION` | Soporte TI / Programador | El ticket se envía al Analista para control de calidad. |
| **5a**| `REVISION` | Analista valida conforme en pruebas | `ATENDIDO` | Analista (Controller) | Solución técnica aprobada satisfactoriamente. |
| **5b**| `REVISION` | Analista detecta fallas o inconformidad | `OBSERVADO` | Analista (Controller) | Se devuelve al programador con detalle de observaciones. |
| **6** | `OBSERVADO` | Programador subsana y reenvía solución | `REVISION` | Soporte TI / Programador | Reingreso al Analista para revalidación funcional. |
| **7** | `ATENDIDO` | Cierre administrativo definitivo | `CERRADO` | Analista / Sistema | Cierre formal de la orden de atención. |

---

### 3.4 Matriz de Excepciones Operativas en Interfaz

* `MSG-SUP-001`: *"Debe ingresar un comentario descriptivo para registrar la incidencia/requerimiento."* (Disparado si el campo `COMENTARIO` está vacío).
* `MSG-SUP-002`: *"El formato del archivo adjunto no es válido. Solo se admiten archivos PDF y ZIP."* (Disparado ante extensiones no autorizadas).
* `MSG-SUP-003`: *"El tamaño del archivo adjunto excede el límite permitido de 25 MB."* (Disparado ante sobrepeso de archivo).
* `MSG-SUP-004`: *"No se encontraron tickets con los criterios de búsqueda seleccionados."* (Disparado en consulta vacía).
* `MSG-SUP-005`: *"Debe registrar una observación justificada al devolver el ticket a estado OBSERVADO."* (Disparado si el Analista no especifica la falla al observar).

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Retorno | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Acceso sin Permiso DB 220** | `MSG-FIJ-001` | `hasPermiso == 0` | Seguridad / Accesos | Bloqueo preventivo de consola | *"Acceso denegado: no cuenta con privilegios para Incident Board."* |
| **Comentario Obligatorio Vacío** | `MSG-SUP-001` | `ERR_EMPTY_COMMENT` | Mesa de Ayuda / Soporte | Impide guardar el modal y resalta campo | *"Debe ingresar un comentario descriptivo para registrar la incidencia/requerimiento."* |
| **Observación de Rechazo/Devolución Vacía** | `MSG-SUP-005` | `ERR_EMPTY_OBSERVATION`| Mesa de Ayuda / Soporte | Impide pasar a `OBSERVADO` o `CERRADO` | *"Debe registrar una observación justificada al devolver o rechazar el ticket."* |
| **Formato de Archivo Inválido** | `MSG-SUP-002` | `ERR_INVALID_FILE_TYPE`| Mesa de Ayuda / Soporte | Rechaza archivo antes de subida multipart | *"El formato del archivo adjunto no es válido. Solo se admiten archivos PDF y ZIP."* |
| **Sobrepeso de Archivo (> 25MB)** | `MSG-SUP-003` | `ERR_MAX_FILE_SIZE` | Mesa de Ayuda / Soporte | Cancela streaming hacia S3 | *"El tamaño del archivo adjunto excede el límite permitido de 25 MB."* |
| **Ticket No Encontrado por Código** | `MSG-SUP-004` | `ERR_TICKET_NOT_FOUND` | Mesa de Ayuda / Soporte | Mantiene tabla limpia y alerta | *"No se encontraron tickets con los criterios de búsqueda seleccionados."* |

---

## 5. Reglas de Negocio Vinculadas

| Código RN | Nombre de la Regla | Descripción Operativa y de Gobierno |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | Control RBAC y Scopes JWT | Verificación mandatoria de scopes JWT (`fija:core:manage`, `fija:support:manage` o `fija:support:developer`) para acceder a la ruta `support_channel`. |
| **`RN-GLO-002`** | Auditoría y Log Delta Inmutable | Registro inmutable de cada cambio de estado, transición de responsabilidades y mensajes en el chat de seguimiento. |
| **`RN-FIJ-001`** | Invariante Obra ≡ Itemplan | Si el ticket se asocia a un Itemplan, este debe existir y ser válido en la base de datos de Red Fija. |
| **`RN-SUP-001`** | Obligatoriedad de Comentario y Tipificación | Un ticket no puede crearse sin seleccionar Naturaleza, Panel, Módulo, Tipo Observación y un Comentario descriptivo no vacío. |
| **`RN-SUP-002`** | Formato de Código de Observación | El identificador de observación se genera correlativamente bajo la máscara estricta `YYYYMMDD-XXXXXX`. |
| **`RN-SUP-003`** | Secuencia de Estados Oficial de Soporte | Máquina de estados gobernada estrictamente por la secuencia: `SOLICITADO` $\rightarrow$ (`EN ATENCIÓN` / `CERRADO`) $\rightarrow$ (`SOPORTE` / `ATENDIDO`) $\rightarrow$ `REVISION` $\rightarrow$ (`ATENDIDO` / `OBSERVADO`). |

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio en Incident Board
* **Propósito Operativo:** Permitir la búsqueda y visualización de tickets filtrados por el ciclo de estados completo (`SOLICITADO`, `EN ATENCIÓN`, `SOPORTE`, `REVISION`, `OBSERVADO`, `ATENDIDO`, `CERRADO`), panel, módulo o código.
* **Criterios de Entrada:** Parámetros en `#cmbEstado`, `#cmbPanel`, `#cmbModulo`, `#cmbTipoObservacion` o `#txtCodigoObservacion`.
* **Lógica de Decisión:** Query optimizada con paginación en PostgreSQL y orden descendente por fecha solicitada.
* **Resultado y Efecto de Negocio:** Tabla `#tblIncidentBoard` renderizada con 12 columnas oficiales.

#### Capacidad 2: Registro de Ticket y Generación de Estado Inicial SOLICITADO
* **Propósito Operativo:** Permitir al Gestor de Integratel o contratista registrar una incidencia o requerimiento.
* **Criterios de Entrada:** Formulario `#modalRegistrarTicket` completo.
* **Lógica de Decisión:** Generación de código correlativo anual y asignación automática del estado `SOLICITADO`.
* **Resultado y Efecto de Negocio:** Notificación de éxito y disponibilidad en bandeja para evaluación del Analista.

#### Capacidad 3: Evaluación y Derivación por el Analista
* **Propósito Operativo:** Permitir al Analista aceptar (`EN ATENCIÓN`), rechazar (`CERRADO`), resolver directamente (`ATENDIDO`) o derivar a TI (`SOPORTE`).
* **Criterios de Entrada:** Selección de acción y registro de comentarios técnicos en ficha o grilla.
* **Lógica de Decisión:** Transición de estados gobernada por `RN-SUP-003` y actualización de fecha aprobada o de envío a soporte.
* **Resultado y Efecto de Negocio:** Encauzamiento del ticket al responsable operativo adecuado.

#### Capacidad 4: Gestión de Desarrollo, Envío a REVISION y Validación de Calidad
* **Propósito Operativo:** Permitir al Programador enviar su solución a `REVISION` y al Analista aprobar a `ATENDIDO` o devolver a `OBSERVADO`.
* **Criterios de Entrada:** Acciones de pase a `REVISION`, aprobación a `ATENDIDO` o rechazo fundamentado a `OBSERVADO`.
* **Lógica de Decisión:** Control de ciclo cerrado: si es observado, el programador debe corregir y volver a enviar a revisión antes de poder alcanzar el estado atendido.
* **Resultado y Efecto de Negocio:** Garantía de que ninguna solución técnica se cierre sin validación conforme del Analista.

---

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Los tickets resueltos en Incident Board desbloquean expedientes retenidos en:
- Validación de Obras de Planta Externa y Planta Interna.
- Transiciones de estado bloqueadas por quiebres o inconsistencias en SAP ERP.
- Aprobación de diseños y emisión de Vales de Reserva.

---

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Flujo de Atención Directa por el Analista (Happy Path Funcional)
* **Dado que** un Gestor de Integratel registra un ticket con código `20250102-000073` en estado *"SOLICITADO"*,
* **cuando** el Analista ingresa a la bandeja, revisa la solicitud y la acepta,
* **entonces** el ticket transiciona al estado *"EN ATENCIÓN"*,
* **y cuando** el Analista determina que es una solución funcional y aplica la resolución directa,
* **entonces** el ticket pasa al estado *"ATENDIDO"*, concluyendo el ciclo satisfactoriamente sin derivar a soporte programador.

#### Escenario 2: Flujo Escalado a Soporte Programador con Validación Conforme (Happy Path Técnico)
* **Dado que** un ticket se encuentra en estado *"EN ATENCIÓN"*,
* **cuando** el Analista determina que requiere desarrollo o corrección de software y presiona derivar a soporte,
* **entonces** el ticket transiciona a estado *"SOPORTE"*,
* **y cuando** el Programador implementa la solución y la envía a revisión,
* **entonces** el ticket transiciona a estado *"REVISION"*,
* **y cuando** el Analista ejecuta las pruebas de validación y aprueba la solución,
* **entonces** el ticket transiciona al estado *"ATENDIDO"*, registrando la fecha de atención y cierre.

#### Escenario 3: Ciclo de Observación y Corrección Técnica
* **Dado que** un ticket se encuentra en estado *"REVISION"*,
* **cuando** el Analista ejecuta las pruebas y detecta que la solución del programador presenta fallas o no resuelve el problema,
* **entonces** el Analista registra el motivo de la falla y devuelve el ticket, transicionando al estado *"OBSERVADO"*,
* **y** el ticket retorna a la bandeja del Programador para que corrija la incidencia y vuelva a enviarlo a *"REVISION"*, hasta que el Analista otorgue la conformidad en *"ATENDIDO"*.

#### Escenario 4: Rechazo Inicial por Improcedencia
* **Dado que** un ticket se encuentra en estado *"SOLICITADO"*,
* **cuando** el Analista evalúa el caso y determina que es un duplicado o carece de fundamento,
* **entonces** rechaza la solicitud registrando la justificación, transicionando directamente el ticket al estado *"CERRADO"*.
