---
flow_id: "FLUJO-HUB-013"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Incidentes"
title: "Incident Board (Precursor de Ticketera)"
route: "getIncidentBoard"
applicable_business_rules:
  - RN-FIJ-015
  - RN-FIJ-016
  - RN-GLO-002
participants:
  - "Usuario Solicitante (Registrador de Incidencia)"
  - "Gestor / Desarrollador Responsable"
  - "Sistema PlanObra HubLean"
parent_flow: null
child_flows: []

child_stories:
  - "HU-FIJ-083"
---

# Especificación de Flujo de Proceso: Incident Board (Precursor de Ticketera)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Gestión, priorización, seguimiento y trazabilidad física del ciclo de vida de incidencias operativas y fallas de sistema en la consola Incident Board (`C_hublean_cap_team_board.php`), precursora del módulo Ticketera. Permite desde el alta parametrizada de tickets por módulo e Itemplan hasta la resolución, pausa auditada y cierre definitivo con evaluación de tiempos de solución.

### 1.2 Alcance
Aplica a la atención de incidencias en la vista física `v_hublean_cap_team_board.php` y el controlador `C_hublean_cap_team_board.php`. El tablero administra 6 modales especializados de control:
1. **Modal Alta de Incidente (`#modalRegistrarIncidente`)**: Captura la tipificación, severidad, naturaleza, prioridad, Itemplan afectado y asignación.
2. **Modal Atender/Estimar (`#modalAprobarIncidente`)**: Asignación de tiempo estimado de atención.
3. **Modal Pausa (`#modalPausarIncidente`)**: Suspensión temporal auditada por impedimento externo.
4. **Modal Término (`#modalTerminarIncidente`)**: Cierre técnico por el equipo de atención.
5. **Modal Observación (`#modalObservarIncidente`)**: Devolución por pruebas no conformes.
6. **Modal Cierre Operativo (`#modalCerrarIncidente`)**: Conformidad final del solicitante.

### 1.3 Actores y Permisos RACI

| Rol / Perfil Operativo | Responsabilidad RACI | Función y Ámbito de Control |
| :--- | :--- | :--- |
| **Usuario Solicitante** | Responsable (R) | Registra la incidencia desde `#modalRegistrarIncidente`, audita el avance y otorga el cierre definitivo. |
| **Gestor / Desarrollador Responsable** | Responsable (R) / Aprobador (A) | Atiende la incidencia, estima horas de solución, registra avances técnicos y concluye la atención. |
| **Sistema PlanObra HubLean** | Informado (I) | Genera correlativo único de ticket (`obtenerCodigoIncidente`), registra métricas KPI y notifica cambios de estado. |

---

## 2. Diagrama de Flujo del Proceso

### 2.1 Flujo Operativo Completo del Ciclo de Vida en Incident Board
```mermaid
flowchart TD
    A["🟢 Inicio: Consola Incident Board"] --> B["Carga de Grilla de Tickets (selectPanel, selectFModulo, selectEstadoIncidente, selectCoderAsignado)"]
    B --> C{"¿Operación Seleccionada por Operador en Tablero?"}
    
    C -- "Registrar Nueva Incidencia" --> D1["Abrir Modal #modalRegistrarIncidente"]
    C -- "Atender / Estimar Ticket" --> D2["Abrir Modal #modalAprobarIncidente (txtTiempoEstimadoAprob)"]
    C -- "Pausar Incidencia" --> D3["Abrir Modal #modalPausarIncidente (txtMotivoPausa)"]
    C -- "Concluir Atención Técnica" --> D4["Abrir Modal #modalTerminarIncidente (txtTiempoEstimadoTerminado, txtComentarioTermino)"]
    C -- "Devolver / Observar Ticket" --> D5["Abrir Modal #modalObservarIncidente (txtComentarioObservacion)"]
    C -- "Cierre Final por Solicitante" --> D6["Abrir Modal #modalCerrarIncidente (txtComentarioFinal)"]
    
    D1 --> E1["Completar Campos del Formulario:
    - Módulo/Panel: selectPanel2
    - Sub-Módulo: selectModulo2
    - Tipo Incidente: selectTipoIncidente
    - Responsable: selectCoderAsignadoInsert
    - Severidad: selectNivelIssueInsert
    - Naturaleza: selectNaturalezTicketInsert
    - Prioridad: selectNivelPriorizacionInsert
    - Itemplan / Madre: txtItemplan / txtItemplanMadre
    - Detalle: txtComentario"]
    
    E1 --> F1["Clic en Botón Registrar (#btnRegistrarIncidente)"]
    F1 --> G1{"¿Validación de Campos del Formulario Exitosa?"}
    G1 -- "No" --> H1["🔴 Notificación: 'Complete los campos requeridos de Tipo de Incidente, Severidad y Detalle'"]
    G1 -- "Sí" --> H2["Generar Correlativo Único (obtenerCodigoIncidente), Persistir en BD y Notificar al Responsable"]
    H2 --> I1["🟢 Notificación: 'Incidente registrado exitosamente con código correlativo asignado'"]
    
    D2 --> F2["Clic en Botón Atender (#btnAprobarIncidente)"]
    F2 --> H3["Actualizar Estado a EN ATENCIÓN y Guardar Horas Estimadas"]
    H3 --> I2["🟢 Notificación: 'Incidente asumido en atención correctamente'"]
    
    D3 --> F3["Clic en Botón Pausar (#btnPausarIncidente)"]
    F3 --> H4["Actualizar Estado a PAUSADO y Guardar Registro Audit en log_pausa_incidente"]
    H4 --> I3["🟢 Notificación: 'Incidente pausado temporalmente'"]
    
    D4 --> F4["Clic en Botón Terminar (#btnTerminarIncidente)"]
    F4 --> H5["Actualizar Estado a TERMINADO / EN VALIDACIÓN y Notificar a Solicitante para Pruebas"]
    H5 --> I4["🟢 Notificación: 'Atención técnica concluidas. Ticket listo para validación del usuario'"]
    
    D5 --> F5["Clic en Botón Observar (#btnObservarIncidente)"]
    F5 --> H6["Revertir Estado a REABIERTO / EN REVISIÓN e Inscribir Comentario de Observación"]
    H6 --> I5["🟢 Notificación: 'Ticket observado y devuelto al desarrollador responsable'"]
    
    D6 --> F6["Clic en Botón Cerrar (#btnCerrarIncidente)"]
    F6 --> H7["Actualizar Estado a CERRADO DEFINITIVO y Calcular Métrica de Eficiencia KPI"]
    H7 --> I6["🟢 Notificación: 'Conformidad registrada. Ticket cerrado exitosamente'"]
```

---

## 3. Matriz de Componentes UI, Datos y Reglas de Negocio

### 3.1 Componentes de Interfaz y Selectores de Pantalla (Modal `#modalRegistrarIncidente` y Modales de Ciclo)

| Selector / Elemento UI | Tipo de Componente | Etiqueta / Nombre en Pantalla | Uso y Función de Negocio |
| :--- | :--- | :--- | :--- |
| `#modalRegistrarIncidente` | Formulario Modal | Alta de Incidente | Formulario emergente principal para el registro de tickets de falla o mejora. |
| `selectPanel2` | Desplegable (Select2) | Panel / Módulo | Selecciona el módulo de la aplicación afectado por la incidencia. |
| `selectModulo2` | Desplegable (Select2) | Sub-Módulo | Especifica la subfunción o vista donde se detectó el problema. |
| `selectTipoIncidente` | Desplegable (Select2) | Tipo de Incidente | Clasificación del error (Defecto de Código, Datos, Integración, UI). |
| `selectCoderAsignadoInsert` | Desplegable (Select2) | Responsable Asignado | Asigna el desarrollador o analista encargado de la resolución. |
| `selectNivelIssueInsert` | Desplegable (Select2) | Nivel de Severidad | Nivel de impacto (Crítico, Alto, Medio, Bajo). |
| `selectNaturalezTicketInsert` | Desplegable (Select2) | Naturaleza del Ticket | Clasifica en Bug / Error, Solicitud de Cambio o Soporte Operativo. |
| `selectNivelPriorizacionInsert` | Desplegable (Select2) | Prioridad | Nivel de urgencia operacional para atención. |
| `txtItemplan` | Campo de Entrada | Itemplan Afectado | Asocia el código único de obra impactado por el incidente. |
| `txtItemplanMadre` | Campo de Entrada | Itemplan Madre | Asocia el proyecto madre si aplica. |
| `txtComentario` | Área de Texto | Detalle del Incidente | Explicación detallada del comportamiento anómalo o falla reportada. |
| `btnRegistrarIncidente` | Botón Submit | Registrar Incidente | Dispara la función `registrarIncidente` para generar correlativo e inscribir en BD. |
| `#modalAprobarIncidente` | Formulario Modal | Atender e Estimar | Modal para asignar horas estimadas de desarrollo (`txtTiempoEstimadoAprob`). |
| `#modalPausarIncidente` | Formulario Modal | Pausar Incidente | Modal para ingresar motivo de suspensión (`txtMotivoPausa`) y registrar audit log. |
| `#modalTerminarIncidente` | Formulario Modal | Terminar Incidencia | Modal para concluir atención técnica (`txtComentarioTermino`). |
| `#modalCerrarIncidente` | Formulario Modal | Cerrar Incidente | Modal para conformidad final del solicitante (`txtComentarioFinal`). |

### 3.2 Campos y Datos de Negocio (Grilla Principal de Control)

| Columna | Nombre de Campo en Pantalla | Tipo de Dato | Significado y Regla de Negocio |
| :--- | :--- | :--- | :--- |
| `codigo_incidente` | CÓDIGO TICKET | Alfanumérico | Correlativo único generado por el sistema (ej. `INC-2026-0042`). |
| `modulo` | MÓDULO | Texto | Módulo afectado reportado en el alta. |
| `tipo_incidente` | TIPO INCIDENCIA | Texto | Tipología del quiebre reportado. |
| `severidad` | SEVERIDAD | Texto | Nivel de criticidad (Crítico, Alto, Medio, Bajo). |
| `itemplan` | ITEMPLAN | Alfanumérico | Obra vinculada a la falla. |
| `responsable` | RESPONSABLE | Texto | Desarrollador o analista asignado a la atención. |
| `estado` | ESTADO | Texto | Estado en el ciclo de vida (`Registrado`, `En Atención`, `Pausado`, `Terminado`, `Cerrado`). |
| `acciones` | ACCIONES | UI Controls | Botones para `Atender`, `Pausar`, `Terminar`, `Observar` y `Cerrar`. |

### 3.3 Estructura de Campos Exportados en Excel (`getExcelDetalleSPBoard`)

| Columna | Descripción del Campo | Origen de Datos BD |
| :--- | :--- | :--- |
| `CODIGO_INCIDENTE` | Código correlativo único del ticket | `incidente.codigo_incidente` |
| `MODULO` | Módulo o sistema afectado | `incidente.modulo` |
| `TIPO_INCIDENCIA` | Clasificación de la falla | `incidente.tipo_incidente` |
| `SEVERIDAD` | Criticidad asignada | `incidente.severidad` |
| `ESTADO` | Estado actual en el ciclo de vida | `incidente.estado` |
| `TIEMPO_ESTIMADO` | Horas de atención estimadas | `incidente.tiempo_estimado` |
| `FECHA_REGISTRO` | Timestamp de alta del incidente | `incidente.fecha_registro` |

---

## 4. Puntos de Integración Asíncrona

- **Generación de Correlativo:** Invocación a `obtenerCodigoIncidente()` para asegurar identificadores secuenciales únicos por año.
- **Trazabilidad de Pausas:** Registro en `log_pausa_incidente` cada vez que se suspende o reanuda un ticket por causas operativas.
- **Métricas KPI de Eficiencia:** Cálculo automático del tiempo transcurrido desde `REGISTRADO` hasta `CERRADO` comparado contra las horas estimadas.

---

## 5. Reglas de Negocio y Transiciones Vinculadas

| Código Regla | Nombre de la Regla | Descripción y Control de Negocio | Estado Origen | Estado Destino |
| :--- | :--- | :--- | :--- | :--- |
| `RN-FIJ-015` | Obligatoriedad de Campos en Alta | Exige completar Módulo, Tipo Incidente, Severidad y Detalle antes de generar ticket. | NULO | REGISTRADO |
| `RN-FIJ-016` | Flujo de Conformidad Dual | Exige que el ticket sea terminado por el desarrollador y validado por el solicitante antes de pasar a `CERRADO`. | TERMINADO | CERRADO |

---

## 6. Desensamblado de Métodos Físicos

### 6.1 Estructura Física del Controlador y Vista
- **Controlador Físico:** `application/controllers/cf_hublean_cap/C_hublean_cap_team_board.php`
- **Vista Físicamente Asociada:** `application/views/vf_hublean_cap/v_hublean_cap_team_board.php`
- **Modelos SQL Asociados:** `M_hublean_cap_team_board.php`

### 6.2 Lista de Métodos Físicos Implementados

#### Método Físico: `registrarIncidente()`
- **Propósito:** Genera el correlativo único de ticket e inscribe el incidente con sus atributos de severidad y asignación.

#### Método Físico: `atenderIncidente()`
- **Propósito:** Asigna la estimación de tiempo e inicie el desarrollo/atención técnica.

#### Método Físico: `pausarIncidente()`
- **Propósito:** Registra el motivo de pausa temporal e inscribe el evento en la bitácora de suspensiones.

#### Método Físico: `cerrarIncidente()`
- **Propósito:** Valida la conformidad final del usuario solicitante y cierra el ticket registrando las métricas KPI.


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-083`**: Tablero de Gestión de Incidentes Operativos HubLean (Estado: Draft)
