---
flow_id: FL-FIJ-RT-SP_BOARD
parent_flow: FL-FIJ-PADRE-235
name: "Flujo Atómico - SP Board (Tablero de Soporte TI)"
domain: fija
bounded_context: soporte_hublean
application: HubLean
version: 2.1.0
status: APROBADO
participants:
  - Soporte TI / Programador (Coder)
  - Analista (Controller / Gestor de Obra)
  - Gestor Integratel / Solicitante
  - HubLean Core / Sistema Orquestador
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-001
  - RN-SUP-001
  - RN-SUP-002
  - RN-SUP-003
  - RN-SUP-004
  - RN-SUP-005
route: "support_channel/sp_board"
legacy_route: "getTeamBoard"
permission_db_id: 392
fg_modulo: 5
child_stories:
  - "HU-FIJ-092"
---

# Flujo Oficial de SP Board (`support_channel/sp_board` - `getTeamBoard`)

> **Identificador del Flujo:** `FL-FIJ-RT-SP_BOARD`  
> **Flujo Padre:** `FL-FIJ-PADRE-235` (`Support Channel`)  
> **Dominio:** Red Fija (`fija`)  
> **Subdominio / Bounded Context:** `soporte_hublean`  
> **Sistema Orquestador:** HubLean (Módulo Red Fija / Mesa de Soporte TI)  
> **Rutas Asociadas:** `support_channel/sp_board` (Legacy: `getTeamBoard`)  
> **Permiso DB:** `392` (SP Board / Mesa Técnica de Soporte TI, Módulo Padre: `Support Channel`)  
> **Historia de Usuario:** `HU-FIJ-092`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001, RN-SUP-001, RN-SUP-002, RN-SUP-003, RN-SUP-004, RN-SUP-005`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo del Proceso
Actuar como la **consola operativa y técnica de uso exclusivo del equipo de Soporte TI y Programadores (Coders)** para la administración, asignación, estimación de esfuerzo, resolución de software y fiscalización de SLAs de todos los tickets generados en el ecosistema HubLean.

A diferencia de [Incident Board](incident_board.md) (consola de cara a los usuarios de negocio y Gestores de Integratel para reporte inicial y seguimiento de sus solicitudes), **SP Board** está especializado en la gestión interna de soporte y desarrollo, ofreciendo:
1. **Gestión Técnica de Tickets:** Asignación nominal de programadores (`Coder Asignado`), control de criticidad (`Nivel Issue`), seguimiento de avances técnicos (`Estado Issue`) y fijación de cronogramas (`Fecha Asignación`, `Fecha Inicio de Atención`, `Fecha Término` y `Tiempo Estimado`).
2. **Registro Proactivo de Tickets (`REGISTRAR`):** Habilita al propio equipo de Soporte TI a registrar incidencias internas de plataforma, refactorizaciones, mantenimientos preventivos o bugs detectados proactivamente sin requerir una solicitud externa previa.
3. **Reportería Integral y Auditoría de Desempeño (`DETALLE`):** Botón de comando para generar y descargar el reporte analítico consolidado con métricas de resolución, cálculo de `Días Hábiles` transcurridos (cumplimiento de SLA) y desvíos frente a las estimaciones pactadas.
4. **Exportación Rápida:** Descarga directa a hoja de cálculo (`Excel`) de la vista tabular activa con sus 19 columnas especializadas.

### 1.2 Diferenciación Funcional: Incident Board vs. SP Board

| Dimensión | Incident Board (`support_channel`) | SP Board (`support_channel/sp_board`) |
| :--- | :--- | :--- |
| **Audiencia / Actor Principal** | Gestor Integratel, Contratista (EECC) y Analista Funcional. | **Equipo de Soporte TI, Programadores (Coders) y Líder Técnico.** |
| **Enfoque Operativo** | Reporte de bloqueos de obra, solicitud de ayuda y seguimiento. | **Asignación de tareas técnicas, desarrollo de software, estimación y SLA.** |
| **Permiso DB Requerido** | Permiso DB `220` (`support_channel`). | **Permiso DB `392` (`getTeamBoard`).** |
| **Botones de Cabecera** | `CONSULTAR`, `REGISTRAR`. | **`CONSULTAR`, `REGISTRAR`, `DETALLE`** (+ `Excel` en grilla). |
| **Filtros Especializados** | Estado, Panel, Módulo, Tipo Obs., Código Obs. | **Coder Asignado, Nivel de Incidencia, Estado Issue, Naturaleza Ticket, Estado Incidente.** |
| **Estructura de Columnas** | 15 columnas (incluye `Itemplan`, `Itemplan Madre`, fechas de negocio). | **19 columnas especializadas (incluye `Estado Issue`, `Nivel Issue`, `Días Hábiles`, `Gestor Asignado`, `Fecha Asignación`, `Fecha Inicio Atención`, `Fecha Término`, `Tiempo Estimado`).** |
| **Reportería Avanzada** | Consulta de bandeja estándar. | **Descarga de base completa ampliada mediante botón `DETALLE`.** |

### 1.3 Perfiles y Permisos (RBAC SSOT)

#### 1.3.1 Matriz RACI por Rol Operativo

| Actividad Operativa en SP Board | Soporte TI / Coder Asignado | Analista (Controller / Gestor) | Gestor Integratel (Solicitante) | HubLean Orquestador |
| :--- | :---: | :---: | :---: | :---: |
| **Acceso a SP Board (Permiso DB 392)** | **R / A** | **C** | I | **S (Valida Scopes)** |
| **Auto-Registro de Tickets Internos (`REGISTRAR`)** | **R / A** | **I** | I | **S (Genera Cód. Obs.)** |
| **Asignación de Coder y Nivel Issue** | **R / A** | **C** | I | **S (Actualiza Metadatos)** |
| **Registro de Tiempo Estimado y Fechas de Atención** | **R / A** | **I** | I | **S (Calcula SLA)** |
| **Desarrollo de Solución y Pase a REVISION** | **R / A** | **I** | I | **S (Notifica Analista)** |
| **Descarga de Reporte Consolidado (`DETALLE`)** | **R / A** | **A** | I | **S (Genera Dataset)** |
| **Exportación Rápida a Excel** | **R** | **R** | I | **S (Exporta Grilla)** |

#### 1.3.2 Mapeo RBAC y Scopes JWT Target

| Rol / Actor | Perfil BD (`perfiles_fija.md`) | Scope JWT Target | Acciones Permitidas en SP Board |
| :--- | :---: | :--- | :--- |
| **Soporte TI / Programador (Coder)** | `ID: 99 - SOPORTE TI / DEVELOPER` | `fija:support:developer` | Gestión de tickets, auto-registro, estimación, atención técnica y exportación `DETALLE` |
| **Líder de Soporte / Administrador** | `ID: 41 - ADMINISTRADOR HUBLEAN` | `fija:support:manage` | Asignación masiva de Coders, reasignación de prioridades, auditoría de SLA y descarga de métricas |
| **Analista (Controller / Gestor)** | `ID: 92 - GESTOR DE OBRA` | `fija:core:manage` | Consulta cruzada de tickets técnicos vinculados a sus áreas funcionales |
| **Orquestador HubLean** | `SYSTEM_ORCHESTRATOR` | `fija:core:orchestrate` | Cálculo automático de Días Hábiles, máquina de estados y log de auditoría |

---

## 2. Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 2.1 Diagrama de Flujo Operativo y Gestión en SP Board (Flowchart TD)

```mermaid
flowchart TD
    subgraph sub_console ["1. Consola SP Board (/support_channel/sp_board)"]
        st_start(["🟢 Inicio: Acceso a SP Board"]) --> act_load_board["📋 Cargar Consola con Filtros Técnicos y Tabla (19 Columnas)"]
        act_load_board --> act_filtros["🔍 Filtrar por Código Obs, Panel, Módulo, Coder Asignado,<br>Nivel de Incidencia, Naturaleza Ticket, Estado Incidente, Estado Issue"]
        act_filtros --> btn_consultar["🖱️ Clic en Botón 'CONSULTAR' (#btnConsultarSP)"]
        btn_consultar --> act_render_tbl["📊 Renderizar Tabla tbSPBoard con 19 Columnas Especializadas"]
    end

    subgraph sub_botones ["2. Botones de Acción Global de Cabecera"]
        act_render_tbl --> btn_registrar["➕ Clic en 'REGISTRAR' (#btnRegistrarSP)"]
        act_render_tbl --> btn_detalle["📥 Clic en 'DETALLE' (#btnDetalleSP)"]
        act_render_tbl --> btn_excel["📊 Clic en 'Excel' (#btnExportExcelSP)"]

        btn_registrar --> act_modal_reg["🪟 Desplegar Modal de Registro Directo de Soporte"]
        act_modal_reg --> act_save_sp_ticket["💾 Guardar Ticket Interno (Estado: SOPORTE o SOLICITADO)"]

        btn_detalle --> act_gen_reporte["📦 Procesar Reporte Integral: Cómputo de Días Hábiles,<br>Tiempos Estimados, Desvíos y Fechas de Ciclo Completo"]
        act_gen_reporte --> act_download_full["📑 Descargar Archivo Excel Consolidado DETALLE"]

        btn_excel --> act_download_grid["📑 Descargar Archivo Excel de Vista Activa"]
    end

    subgraph sub_gestion_tecnica ["3. Gestión Técnica de Tickets por Soporte"]
        act_render_tbl -->|"Clic en Acción / Fila"| act_open_ticket["🛠️ Abrir Panel de Gestión Técnica del Ticket"]
        act_open_ticket --> act_set_metadata["⚙️ Asignar Coder, Nivel Issue (Bajo/Medio/Alto/Crítico)<br>y Estado Issue (Backlog/En Progreso/En Pruebas/Resuelto)"]
        act_set_metadata --> act_set_times["⏱️ Estampar Fecha Inicio de Atención y Tiempo Estimado (Horas)"]
        act_set_times --> act_develop["💻 Coder ejecuta desarrollo / corrección de código"]
        act_develop --> act_set_end_date["📅 Registrar Fecha Término"]
        act_set_end_date --> act_pass_revision["🏷️ Transicionar Estado a 'REVISION'<br>(Pase al Analista para Control de Calidad)"]
    end

    subgraph sub_calidad ["4. Control de Calidad del Analista y Cierre"]
        act_pass_revision --> gw_qa{"❓ ¿Solución Aprobada por el Analista?"}
        gw_qa -->|"No (Observado)"| st_observado["🏷️ Estado: OBSERVADO<br>(Retorna a SP Board para corrección)"]
        st_observado --> act_develop
        gw_qa -->|"Sí (Conforme)"| st_atendido["🏷️ Estado: ATENDIDO<br>(Solución técnica homologada)"]
        st_atendido --> st_cerrado["🔴 Estado: CERRADO<br>(Ticket Concluido Exitosamente)"]
    end

    act_save_sp_ticket --> act_render_tbl
    act_download_full & act_download_grid & st_cerrado --> st_end(["🔴 Fin: Gestión SP Board Actualizada"])
```

### 2.2 Diagrama de Secuencia E2E: Gestión y Descarga de Reportería Detalle (SequenceDiagram)

```mermaid
sequenceDiagram
    autonumber
    actor Coder as Soporte TI / Coder
    participant UI as Consola SP Board (Angular 18+)
    participant GATEWAY as API Gateway (OAuth2 / Scopes)
    participant CORE as HubLean Core (Spring Boot 3)
    participant DB as Base de Datos Aurora PostgreSQL
    actor Analista as Analista (QA / Controller)

    Note over Coder,DB: FASE 1: CONSULTA Y GESTIÓN TÉCNICA EN SP BOARD
    Coder->>UI: 1. Accede a SP Board y filtra por Coder Asignado y Estado Issue
    UI->>GATEWAY: 2. GET /api/v1/support/sp-board?coder=jdeveloper&estado=SOPORTE
    GATEWAY->>GATEWAY: 3. Valida Token JWT y Scope 'fija:support:developer' (Permiso DB 392)
    GATEWAY->>CORE: 4. Petición autenticada con contexto de seguridad
    CORE->>DB: 5. SELECT con JOIN a usuarios, métricas de Días Hábiles y estados técnicos
    DB-->>CORE: 6. Retorna dataset de 19 columnas
    CORE-->>UI: 7. DTO consolidado con lista de tickets de soporte
    UI-->>Coder: 8. Renderiza tabla interactiva con indicadores de SLA

    Note over Coder,DB: FASE 2: INICIO DE ATENCIÓN Y REGISTRO DE ESTIMACIÓN
    Coder->>UI: 9. Selecciona ticket, asigna Tiempo Estimado (16h) y marca "Iniciar Atención"
    UI->>CORE: 10. PATCH /api/v1/support/tickets/{id}/technical-progress
    CORE->>DB: 11. UPDATE ticket SET fecha_inicio_atencion = NOW(), tiempo_estimado = 16, estado_issue = 'EN_PROGRESO'
    CORE-->>UI: 12. Confirmación de inicio de atención
    UI-->>Coder: 13. Toast informativo y cálculo reactivo de Días Hábiles

    Note over Coder,Analista: FASE 3: TÉRMINO DE DESARROLLO Y ENVÍO A REVISIÓN
    Coder->>UI: 14. Finaliza fix, ingresa Fecha Término y solicita "Enviar a Revisión"
    UI->>CORE: 15. PATCH /api/v1/support/tickets/{id}/status {estado: 'REVISION', fecha_termino: NOW()}
    CORE->>DB: 16. Actualiza estado a 'REVISION' y registra log de auditoría
    CORE-->>Analista: 17. Notificación de pase a control de calidad

    Note over Coder,DB: FASE 4: DESCARGA DE REPORTERÍA COMPLETA "DETALLE"
    Coder->>UI: 18. Hace clic en botón de cabecera "DETALLE"
    UI->>CORE: 19. POST /api/v1/support/sp-board/export-detail (Filtros aplicados)
    CORE->>DB: 20. Consulta masiva de auditoría, tiempos de ciclo, SLA y reingresos
    DB-->>CORE: 21. Registros históricos completos
    CORE->>CORE: 22. Genera hoja de cálculo Excel optimizada con fórmulas de SLA
    CORE-->>UI: 23. Stream binario del archivo Excel (.xlsx)
    UI-->>Coder: 24. Descarga automática del reporte detallado de tickets
```

---

## 3. Desglose de Procesos, Filtros y Tabla Comparativa de Columnas

### 3.1 Panel de Filtros Multicriterio de Cabecera

Ubicados en la sección superior de la consola para segmentación precisa de la carga operativa de soporte:

1. **`CODIGO OBSERVACION` (`#txtCodigoObsSP`):** Cuadro de texto para búsqueda directa por código de ticket (ej. `20250102-000073`).
2. **`PANEL` (`#cboPanelSP`):** Menú desplegable para filtrar por área del sistema (`BUCLE-PEXT`, `BUCLE-PINT`, `+DESPLIEGUE`, `SITE INVENTORY`, `PANGEA`, `VALIDACION DIGITAL`).
3. **`MODULO` (`#cboModuloSP`):** Selector dinámico de submódulos o situaciones del panel seleccionado (ej. `4. DISEÑO`, `8. VALIDACION OBRA`).
4. **`CODER ASIGNADO` (`#cboCoderAsignadoSP`):** Menú desplegable poblado con la nómina de desarrolladores y programadores del equipo de soporte de TI.
5. **`NIVEL DE INCIDENCIA` (`#cboNivelIncidenciaSP`):** Filtro por criticidad técnica:
   - `TODOS`
   - `CRÍTICO` (Afectación total de producción o bloqueo masivo de liquidación)
   - `ALTO` (Falla de proceso principal sin alternativa inmediata)
   - `MEDIO` (Anomalía funcional con bypass operativo)
   - `BAJO` (Consulta técnica, cosmética o requerimiento menor)
6. **`NATURALEZA TICKET` (`#cboNaturalezaSP`):** Selector entre `INCIDENCIA` (bug/error) o `REQUERIMIENTO` (mejora/habilitación).
7. **`ESTADO INCIDENTE` (`#cboEstadoIncidenteSP`):** Filtro por estado funcional del flujo: `SOLICITADO`, `EN ATENCIÓN`, `SOPORTE`, `REVISION`, `OBSERVADO`, `ATENDIDO`, `CERRADO`.
8. **`ESTADO ISSUE` (`#cboEstadoIssueSP`):** Filtro por estado del desarrollo técnico:
   - `BACKLOG` (En cola de espera de asignación)
   - `EN PROGRESO` (En desarrollo activo por el programador)
   - `EN PRUEBAS / QA` (En ambiente de pruebas o verificación)
   - `RESUELTO` (Implementación concluida)
   - `DESPLEGADO` (Puesto en producción)

### 3.2 Botones de Acción Global de Cabecera

* **`CONSULTAR` (`#btnConsultarSP`):** Ejecuta la consulta asíncrona hacia el backend con los 8 filtros multicriterio y actualiza la grilla.
* **`REGISTRAR` (`#btnRegistrarSP`):** Abre el modal de creación de tickets para que el equipo de soporte pueda auto-registrar tickets internos sin depender de una solicitud externa de Integratel.
* **`DETALLE` (`#btnDetalleSP`):** Genera y descarga el **Reporte Integral de Soporte** en formato Excel con auditoría de tiempos de atención, cumplimiento de SLA, desvíos y logs históricos completos.

---

### 3.3 Tabla Comparativa Oficial: Columnas de INCIDENT BOARD vs. SP BOARD

La siguiente matriz documenta la correspondencia, presencia y diferencias estructurales entre ambas consolas:

| # | Columna en INCIDENT BOARD (15 Columnas) | Columna en SP BOARD (19 Columnas) | Tipo de Dato | Función y Comportamiento Específico en SP BOARD |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Acción** | **Acción** | Botones de Icono | Permite abrir el chat *"Seguimiento de Ticket!"* y el modal de gestión técnica para asignar coder, fechas y estados técnicos. |
| **2** | **Código Observación** | **Código Observación** | Enlace / Texto | Hipervínculo con código `YYYYMMDD-XXXXXX` que abre el modal informativo con la línea de tiempo. |
| **3** | *Itemplan* *(Exclusivo Incident Board)* | **Estado** | Badge Destacado | Muestra el estado operativo de negocio (`SOLICITADO`, `EN ATENCIÓN`, `SOPORTE`, `REVISION`, `OBSERVADO`, `ATENDIDO`, `CERRADO`). |
| **4** | *Itemplan Madre* *(Exclusivo Incident)* | **Estado Issue** | Badge Técnico | Estado del issue técnico (`BACKLOG`, `EN PROGRESO`, `EN PRUEBAS`, `RESUELTO`, `DESPLEGADO`). |
| **5** | **Panel** | **Nivel Issue** | Badge Severidad | Clasificación de severidad técnica (`CRÍTICO`, `ALTO`, `MEDIO`, `BAJO`). |
| **6** | **Tipo** | **Naturaleza Ticket** | Texto | Tipología de la solicitud: `INCIDENCIA` o `REQUERIMIENTO`. |
| **7** | **Módulo** | **Panel** | Texto | Macro-área del sistema afectada (`BUCLE-PEXT`, `+DESPLIEGUE`, etc.). |
| **8** | **Tipo Observación** | **Días Hábiles** | Numérico / Alerta | **Métrica de SLA:** Días laborables transcurridos desde el envío a soporte, descontando fines de semana y feriados. Resaltado condicional si excede el SLA. |
| **9** | **Estado** | **Solicitante** | Texto | Nombre, usuario y empresa del emisor original que reportó la solicitud. |
| **10**| **Fecha Solicitud** | **Gestor Asignado** | Texto | Analista / Controller responsable de la evaluación funcional y recepción del requerimiento. |
| **11**| **Fecha Aprobación** | **Módulo** | Texto | Submódulo o situación operativa dentro del Panel afectado. |
| **12**| **Fecha Envío Soporte** | **Tipo Observación** | Texto | Causal tipificada de la incidencia (ej. `01. PROBLEMA CON WORKFLOW`). |
| **13**| **Fecha Cierre** | **Fecha de Envío a Soporte** | Timestamp | Fecha y hora exacta en que el Analista derivó el ticket a la cola de programación (`SOPORTE`). |
| **14**| **Solicitante** | **Fecha Asignación** | Timestamp | Fecha y hora en que se asignó nominalmente el Coder responsable. |
| **15**| **Responsable** | **Fecha Cierre** | Timestamp | Marca temporal de conclusión formal del ticket. |
| **16**| *(No presente en Incident Board)* | **Fecha Inicio de Atención** | Timestamp | Timestamp en que el desarrollador comenzó activamente el trabajo de software (`Estado Issue = EN PROGRESO`). |
| **17**| *(No presente en Incident Board)* | **Fecha Término** | Timestamp | Fecha y hora estimada o real en que se concluyó el desarrollo antes de pasar a `REVISION`. |
| **18**| *(No presente en Incident Board)* | **Tiempo Estimado** | Numérico (Horas) | Estimación de esfuerzo técnico acordada para la resolución (ej. `8`, `16`, `40` horas). |
| **19**| *(No presente en Incident Board)* | **Responsable** | Texto | Programador / Coder de Soporte TI actualmente a cargo de resolver el issue. |

> 📌 **Nota Arquitectural:** En SP Board, los campos de obra física `Itemplan` e `Itemplan Madre` no se exponen como columnas directas de la grilla principal para priorizar la visibilidad de las métricas técnicas (`Días Hábiles`, `Estado Issue`, `Tiempo Estimado`), pero permanecen accesibles dentro de la ventana de detalle técnico (`INFORMACION OBSERVACION`).

---

### 3.4 Modales de Interfaz en SP Board

#### 3.4.1 Modal de Registro Directo de Soporte (`#modalRegistrarSP`)
Permite al equipo de soporte generar tickets sin intermediación externa:
* **Naturaleza del Ticket:** `INCIDENCIA` o `REQUERIMIENTO`.
* **Panel y Módulo:** Catálogos oficiales del sistema.
* **Tipo Observación:** Causal técnica seleccionada.
* **Coder Inicial (Opcional):** Posibilidad de auto-asignarse el ticket directamente.
* **Comentario Técnico (Obligatorio):** Descripción del problema, log de error o requerimiento.
* **Adjunto Técnico (Opcional):** Capturas de pantalla, archivos de log o trazas `.zip`, `.pdf`.

#### 3.4.2 Modal de Asignación y Gestión Técnica (`#modalGestionTecnicaSP`)
Accesible desde la columna **Acción** para actualizar los metadatos técnicos de un ticket:
* **Selector de Coder Asignado:** Asigna o reasigna el programador responsable (`Fecha Asignación = NOW()`).
* **Selector de Nivel Issue:** Tipifica la severidad (`CRÍTICO`, `ALTO`, `MEDIO`, `BAJO`).
* **Selector de Estado Issue:** Conmuta entre `BACKLOG`, `EN PROGRESO`, `EN PRUEBAS`, `RESUELTO`, `DESPLEGADO`.
* **Campo Tiempo Estimado:** Ingreso de horas estimadas de desarrollo.
* **Botón "Iniciar Atención":** Estampa la `Fecha Inicio de Atención` con la fecha/hora actual y pasa el issue a `EN PROGRESO`.
* **Botón "Finalizar y Enviar a Revisión":** Estampa la `Fecha Término`, solicita comentario de solución técnica y conmuta el ticket a estado `REVISION`.

#### 3.4.3 Reportería Avanzada: Funcionalidad del Botón "DETALLE" (`#btnDetalleSP`)
El botón **`DETALLE`** ejecuta un servicio especializado de extracción masiva que genera una planilla Excel consolidada conteniendo:
* Todos los campos de las 19 columnas de la grilla.
* Datos complementarios de filiación: `Itemplan`, `Itemplan Madre`, Jefatura Zonal, Empresa Colaboradora afectada.
* Métricas analíticas de soporte:
  - **Tiempo de Cola:** Horas transcurridas entre `Fecha Solicitud` y `Fecha Envío Soporte`.
  - **Tiempo de Espera de Asignación:** Horas entre `Fecha Envío Soporte` y `Fecha Asignación`.
  - **Tiempo Real de Atención:** Horas entre `Fecha Inicio de Atención` y `Fecha Término`.
  - **Varianza de Estimación:** Comparación matemática: $(\text{Tiempo Real} - \text{Tiempo Estimado})$.
  - **Contador de Reingresos:** Número de veces que el ticket retornó a estado `OBSERVADO` tras fallar la revisión de QA.
  - **Cumplimiento de SLA:** Indicador booleano de si el ticket se cerró dentro del umbral de `Días Hábiles` comprometido según el `Nivel Issue`.

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Acceso sin Permiso DB 392** | `MSG-FIJ-001` | `AUTH-403-SP` | Seguridad / RBAC | Deniega el acceso a SP Board | *"Acceso denegado: requiere privilegios del equipo de Soporte TI (Permiso 392)."* |
| **Intento de Iniciar Atención sin Coder Asignado** | `MSG-SUP-006` | `ERR_NO_CODER` | Soporte TI | Bloquea la acción y resalta combo | *"Debe asignar un programador responsable antes de iniciar la atención del ticket."* |
| **Envío a REVISION sin Tiempo Estimado o Término** | `MSG-SUP-007` | `ERR_NO_ESTIMATE`| Soporte TI | Impide enviar a revisión | *"Debe registrar el tiempo estimado y la fecha de término antes de enviar a revisión."* |
| **Comentario Obligatorio Vacío en Registro Interno** | `MSG-SUP-001` | `ERR_EMPTY_COMMENT`| Soporte TI | Detiene guardado de ticket | *"Debe ingresar un comentario descriptivo para registrar la incidencia/requerimiento."* |
| **Devolución a OBSERVADO sin Motivo de Falla** | `MSG-SUP-005` | `ERR_EMPTY_OBS` | Control de Calidad | Bloquea rechazo de revisión | *"Debe registrar una observación justificada al devolver el ticket a estado OBSERVADO."* |
| **Consulta Vacía sin Registros en SP Board** | `MSG-SUP-004` | `ERR_NO_RESULTS` | Soporte TI | Despliega tabla limpia con aviso | *"No se encontraron tickets con los criterios de búsqueda seleccionados."* |
| **Fallo en Generación de Reporte DETALLE** | `MSG-SUP-008` | `ERR_EXPORT_FAIL`| Backend Core | Reintenta o notifica timeout | *"Ocurrió un error al generar el reporte detallado. Intente refinando los filtros de búsqueda."* |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

| Código RN | Nombre de la Regla | Descripción Operativa y de Gobernanza |
| :--- | :--- | :--- |
| **`RN-GLO-001`** | **Control RBAC y Scopes JWT** | Verificación mandatoria de token Bearer JWT con scope `fija:support:developer` o `fija:support:manage` para operar en la ruta de SP Board (Permiso DB `392`). |
| **`RN-GLO-002`** | **Auditoría y Log Delta Inmutable** | Toda asignación de coder, modificación de tiempo estimado, estampas de fecha y cambios de estado técnico se auditan de forma append-only en la bitácora del sistema. |
| **`RN-FIJ-001`** | **Invariante Obra ≡ Itemplan** | Si el ticket interno se relaciona a una obra, el código de Itemplan ingresado debe existir y ser válido en el repositorio de Red Fija. |
| **`RN-SUP-001`** | **Obligatoriedad de Comentario y Tipificación** | Todo ticket creado directamente desde SP Board requiere obligatoriamente Naturaleza, Panel, Módulo, Tipo Observación y Comentario no vacío. |
| **`RN-SUP-002`** | **Formato de Código de Observación** | Generación automática correlativa bajo la máscara inmutable `YYYYMMDD-XXXXXX`. |
| **`RN-SUP-003`** | **Secuencia Oficial de Estados de Soporte** | Máquina de estados gobernada estrictamente por la secuencia: `SOLICITADO` $\rightarrow$ (`EN ATENCIÓN` / `CERRADO`) $\rightarrow$ (`SOPORTE` / `ATENDIDO`) $\rightarrow$ `REVISION` $\rightarrow$ (`ATENDIDO` / `OBSERVADO`). |
| **`RN-SUP-004`** | **Asignación de Coder y Control de SLA en Días Hábiles** | El contador `Días Hábiles` calcula los días laborables netos (lunes a viernes, excluyendo feriados nacionales peruanos) transcurridos desde que el ticket pasó a estado `SOPORTE`. Los umbrales de alerta se fijan según el `Nivel Issue` (Crítico: $\le 1$ día; Alto: $\le 3$ días; Medio: $\le 5$ días; Bajo: $\le 10$ días). |
| **`RN-SUP-005`** | **Integridad y Exportación del Reporte DETALLE** | La función `DETALLE` debe computar en tiempo de generación las varianzas de estimación y el historial de reingresos, asegurando consistencia matemática entre las marcas de tiempo y el archivo Excel generado. |

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio y Monitoreo de Tickets en SP Board
* **Propósito Operativo:** Permitir al equipo de soporte filtrar la carga de trabajo por programador asignado, criticidad (`Nivel Issue`), estado técnico (`Estado Issue`), panel y estado funcional.
* **Criterios de Entrada:** Parámetros de los 8 filtros superiores en cabecera.
* **Lógica de Decisión:** Query paginada en Aurora PostgreSQL ordenando por criticidad y días hábiles descendentes.
* **Resultado y Efecto de Negocio:** Despliegue de la tabla interactiva `#tblSPBoard` con sus 19 columnas oficiales y badges de severidad.

#### Capacidad 2: Asignación Nominal, Estimación de Esfuerzo y Cronograma Técnico
* **Propósito Operativo:** Formalizar la asignación del Coder, definir el tiempo estimado en horas y registrar las fechas de inicio de atención y término.
* **Criterios de Entrada:** Formulario modal `#modalGestionTecnicaSP`.
* **Lógica de Decisión:** Actualización de metadatos técnicos en base de datos y cálculo de SLA en días hábiles (`RN-SUP-004`).
* **Resultado y Efecto de Negocio:** Trazabilidad precisa de la capacidad operativa y productividad del equipo de desarrollo.

#### Capacidad 3: Registro Proactivo Directo de Tickets por Soporte TI
* **Propósito Operativo:** Habilitar al equipo de soporte a registrar sus propios tickets mediante el botón `REGISTRAR`.
* **Criterios de Entrada:** Formulario modal `#modalRegistrarSP`.
* **Lógica de Decisión:** Asignación automática de código correlativo anual (`RN-SUP-002`) y creación en estado `SOPORTE` o `SOLICITADO`.
* **Resultado y Efecto de Negocio:** Atención temprana de incidentes técnicos sin depender de la mesa de entrada de operaciones.

#### Capacidad 4: Extracción y Descarga del Reporte Consolidado "DETALLE"
* **Propósito Operativo:** Generar la auditoría completa de soporte y rendimiento técnico mediante el botón `DETALLE`.
* **Criterios de Entrada:** Clic en botón `#btnDetalleSP` con los filtros aplicados.
* **Lógica de Decisión:** Generación asíncrona de archivo Excel con fórmulas de varianza de esfuerzo, cómputo de SLA y detalle de reingresos por `OBSERVADO` (`RN-SUP-005`).
* **Resultado y Efecto de Negocio:** Reporte ejecutivo y operativo para comités de servicio y gobernanza TI.

---

### 6.2 Impacto en Procesos Consumidores Downstream
Las soluciones y tickets atendidos a través de SP Board impactan directamente en:
1. **Desbloqueo Operativo de Obras:** Corrección de inconsistencias en expedientes de Planta Externa, Planta Interna y Despliegue Móvil.
2. **Estabilidad de Integraciones:** Solución de fallas en colas de tramas de interfaces con SIROPE, SMART y SAP ERP.
3. **Métricas de Gobernanza TI:** Insumos para dashboards gerenciales de SLA, deuda técnica y eficiencia de desarrollo de la plataforma HubLean.

---

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST)

```gherkin
# language: es
@HU-FIJ-092 @smoke @happy_path
Escenario: Consulta y visualización exitosa de la bandeja SP Board con 19 columnas
  Dado que el usuario autenticado posee el rol "Soporte TI / Programador" y el scope "fija:support:developer" (Permiso DB 392)
  Cuando ingresa a la consola SP Board en "support_channel/sp_board"
  Y aplica filtros por Coder Asignado y Estado Issue "EN PROGRESO"
  Y presiona el botón "CONSULTAR"
  Entonces el sistema ejecuta la consulta y despliega la tabla con las 19 columnas oficiales
  Y muestra el cálculo de "Días Hábiles" transcurridos para cada ticket conforme a su SLA

@HU-FIJ-092 @happy_path @technical_assignment
Escenario: Asignación técnica, registro de tiempo estimado e inicio de atención
  Dado que un ticket se encuentra en estado "SOPORTE" en la grilla de SP Board
  Cuando el Líder Técnico abre el modal de gestión técnica en la columna Acción
  Y selecciona el Coder "jdeveloper", define el Nivel Issue como "ALTO" e ingresa "24" horas en Tiempo Estimado
  Y hace clic en el botón "Iniciar Atención"
  Entonces el sistema estampa la Fecha de Asignación y la Fecha Inicio de Atención con el timestamp actual
  Y actualiza el Estado Issue a "EN PROGRESO"
  Y registra el evento en la bitácora de auditoría inmutable

@HU-FIJ-092 @happy_path @export_detail
Escenario: Generación y descarga exitosa del reporte integral mediante botón "DETALLE"
  Dado que el usuario de Soporte TI se encuentra en la consola SP Board
  Cuando presiona el botón "DETALLE" en la cabecera de la pantalla
  Entonces el sistema procesa la extracción completa de tickets de soporte
  Y genera un archivo Excel (.xlsx) conteniendo las métricas de varianza de esfuerzo, reingresos y cumplimiento de SLA
  Y dispara la descarga directa del archivo en el navegador del operador

@HU-FIJ-092 @happy_path @self_registration
Escenario: Registro directo de ticket interno por el equipo de soporte
  Dado que un programador de soporte detecta una anomalía técnica en el Panel "BUCLE-PEXT"
  Cuando hace clic en el botón "REGISTRAR" de la consola SP Board
  Y completa la naturaleza como "INCIDENCIA", selecciona el módulo y redacta el comentario técnico
  Y presiona "Registrar"
  Entonces el sistema genera el código correlativo anual bajo el formato "YYYYMMDD-XXXXXX"
  Y crea el ticket directamente en la cola técnica de soporte
  Y muestra el mensaje de confirmación "Se registró correctamente: {codigo}"

@HU-FIJ-092 @negative @security_block
Escenario: Bloqueo de acceso por carecer de Permiso DB 392
  Dado que un usuario con perfil estándar de operaciones intenta acceder a la URL "support_channel/sp_board"
  Cuando el sistema evalúa los permisos RBAC
  Entonces deniega el acceso con código HTTP 403 Forbidden
  Y despliega la alerta "Acceso denegado: requiere privilegios del equipo de Soporte TI (Permiso 392)."
```
