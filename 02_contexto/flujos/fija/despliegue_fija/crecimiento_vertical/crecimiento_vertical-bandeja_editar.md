---
flow_id: "FL-FIJ-RT-BANEDITCV"
name: "Bandeja de Gestión y Edición de Obras de Crecimiento Vertical"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 76
permission_parent_id: 233
module_id: 2
route: "/banEditCV"
legacy_controller: "cf_crecimiento_vertical/C_bandeja_edit_cv"
legacy_view: "vf_crecimiento_vertical/v_bandeja_edit_cv"
legacy_model: "mf_crecimiento_vertical/m_bandeja_edit_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-051"
participants:
  - "GESTOR DE CATASTRO CV (ID: 92)"
  - "SUPERVISOR DE CAMPO EECC (ID: 91)"
  - "ADMINISTRADOR [Perfil Administrador]"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-008"
  - "RN-FIJ-010"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Crecimiento Vertical"
  priority: "Major"
  labels: ["fija", "crecimiento_vertical", "backend", "frontend"]
legacy_trace:
  route: "/banEditCV"
  controller: "C_bandeja_edit_cv"
  method: "banEditCV"
  permission_db_id: 76
  tables_read: ["planobra", "itemplan_cv"]
  views: ["v_crecimiento_vertical"]
---

# Bandeja de Gestión y Edición de Obras de Crecimiento Vertical (`/banEditCV`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANEDITCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_bandeja_edit_cv.php`  
> **Permiso ID:** `76` (Padre: `233`, Módulo: `2`) | **Ruta:** `/banEditCV`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-051`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-008`, `RN-FIJ-010`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Objetivo del Proceso y Bounded Context
El módulo **Bandeja de Gestión y Edición de Obras de Crecimiento Vertical** (`/banEditCV`) norma la supervisión general, búsqueda multicriterio, acceso a la edición profunda de datos prediales y la cancelación formal de obras pertenecientes a la tipología de **Cableado de Edificios (Crecimiento Vertical - Proyecto 21)** en sus diferentes subproyectos paquetizados.

Permite al Gestor de Obra y administradores de catastro consultar la cartera de proyectos residenciales y comerciales multifamiliares, filtrar dinámicamente por estado y operador, acceder al formulario de ingeniería y catastro de departamentos (`/editCV2`), y dictaminar la cancelación definitiva de obras inviables mediante un procedimiento transaccional seguro que tipifica motivos, captura sustentos descriptivos, transiciona el Itemplan al estado **Cancelado (`Parámetro de Catálogo`)** y preserva la auditoría histórica del estado operativo previo en `planobra_cancelar`.

### 1.2 Límites y Fronteras Operativas
- **Inicio del Flujo:** Autenticación con Permiso DB 76 y consulta reactiva de obras de crecimiento vertical aplicando filtros de cabecera.
- **Fin del Flujo:** Redirección contextual a la edición técnica del predio (`/editCV2`) o cancelación atómica del Itemplan en `planobra` (`Parámetro de Catálogo`) con registro inmutable en `log_planobra` y `planobra_cancelar`.

### 1.3 Gobernanza y Matriz RACI
| Rol / Actor | R (Responsible) | A (Accountable) | C (Consulted) | I (Informed) | Responsabilidad en el Proceso |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Gestor Catastro CV [ID: 92]** | **X** | **X** | | | Consulta la cartera, evalúa obras y ejecuta la cancelación justificada si procede. |
| **Supervisor de Campo EECC [ID: 91]** | | | **X** | **X** | Proporciona sustentos técnicos sobre la inviabilidad constructiva del predio. |
| **Administrador del Sistema [ID: 4]** | **X** | **X** | | | Monitorea la cartera consolidada y audita motivos de cancelación. |
| **HubLean Core / Orquestador** | | | | **X** | Valida perfiles RBAC, renderiza la grilla y ejecuta transacciones de cancelación. |

### 1.4 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR CV | ADMIN SISTEMA | SUPERVISOR EECC | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso y Filtrado de Cartera (/banEditCV)** | **A / R** | **A** | - | **C** (Valida Permiso DB 76) |
| **2. Redirección a Edición Técnica (/editCV2)** | **A / R** | **A** | **I** | **R** (Transfiere contexto de obra) |
| **3. Cancelación Transaccional Justificada** | **A / R** | **A** | **C** | **A / R** (Ejecuta mutación en BD) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones de Sesión y Negocio
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** Sesión corporativa activa y concesión del `ID_PERMISO_HIJO = 76` (`Bandeja Gestión CV`, dependiente del módulo padre `233 - C. Vertical / Módulo Paquetizado`).
2. **Elegibilidad de Tipología (`RN-FIJ-001`):** La obra debe pertenecer al macroproyecto `21 - CABLEADO DE EDIFICIOS (CV)` y estar asociada a subproyectos paquetizados de Crecimiento Vertical (`idTipoSubProyecto IN (1, 2, 3)`).

### 2.2 Catálogo de Estados del Ciclo de Vida en Bandeja
| ID Estado | Código Nemotécnico | Semáforo UI | Significado Operacional en Crecimiento Vertical |
|:---:|:---|:---:|:---|
| **1** | `Pre-Registro` | Azul | Obra registrada en espera de ingeniería preliminar o agenda. |
| **2** | `Pre-Diseño` | Amarillo | En proceso de diseño y validación de acometida. |
| **3** | `En Aprobación` | Púrpura | Liquidación de cita o diseño pendiente de validación técnica. |
| **4** | `En Licencia` | Naranja | Trámite de permisos municipales en curso. |
| **5** | `Aprobado` | Verde Claro | Expediente técnico y presupuesto validados para ejecución. |
| **6** | `En Obra` | Verde | Despliegue físico de cableado y cajas terminales en predio. |
| **7** | `Pre-Liquidado` | Cian | Obra concluida en campo con pruebas de reflectometría. |
| **9** | `Terminado` | Azul Oscuro | Recepción conforme y pase a certificación. |
| **10** | `CANCELADO` | Rojo | Obra dada de baja definitivamente por desistimiento o inviabilidad. |

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Consulta Inicial y Filtrado de Cartera
1. **Acceso a la Consola:** El usuario navega a `/banEditCV`. El controlador verifica la sesión y resuelve los permisos para el Permiso DB `76`.
2. **Carga de Catálogos de Filtro:** Se precargan los motivos de cancelación y los estados operativos permitidos.
3. **Filtrado Reactivo:** El operador ingresa criterios de búsqueda en los controles superiores:
   - Código de Itemplan (`#txtItemplan`).
   - Nombre del Proyecto o Edificio (`#txtNomPro`).
   - Estado del Plan (`#selectEstadoPlan`).
   - Nombre de Operador (`#txtOperador`).
4. **Ejecución de Búsqueda:** Al presionar *"CONSULTAR"*, la función JS `filtrarTabla()` dispara la consulta reactiva de expedientes según filtros. Si todos los filtros están vacíos, la grilla se inicializa vacía para optimizar rendimiento; de contar con criterios, invoca la consulta de obras y renderiza el HTML de `#data-table` en `#contTabla`.

### Modalidad 2: Redirección a la Consola de Edición Detallada (`/editCV2`)
1. **Identificación de Obra:** En la primera columna de la grilla `#data-table`, cada fila renderiza un enlace hipertexto sobre el icono de edición (`editar.ico`).
2. **Construcción de URL:** El sistema resuelve dinámicamente la ruta destino hacia la consola de detalle técnico.
3. **Traspaso de Control:** Al hacer clic, el navegador redirecciona al usuario al controlador de edición profunda, transfiriendo el Itemplan para la actualización de departamentos, ductos, montantes y facilidades técnicas del predio.

### Modalidad 3: Cancelación Justificada de Itemplan
1. **Apertura del Modal:** En la última columna de la grilla, para toda obra cuyo estado sea diferente de `CANCELADO (10)`, se renderiza el botón de anulación con icono de aspa (`cancelar_equis.png`). Al pulsar, la función inicializa el modal `#modalCancelPlan`, resetea el combo de motivo a `0` y vacía el comentario.
2. **Validación de Entradas:** El gestor selecciona obligatoriamente un motivo en `#motivoCancelar` y redacta la justificación en `#comentCancelar`. Si alguno de estos campos falta, se emite una alerta bloqueante antes del envío.
3. **Confirmación con SweetAlert:** Al hacer clic en *"Confirmar"*, se despliega un diálogo de confirmación: *"¿Está seguro de CANCELAR el Itemplan X? Asegúrese de validar la información seleccionada"*.
4. **Transacción Atómica Backend:**
   - Se inicia la transacción atómica de anulación.
   - Se actualiza `planobra` fijando `Parámetro de Catálogo (CANCELADO)` y `fechaCancelacion = NOW()`.
   - Se inserta la bitácora en `log_planobra` indicando `actividad = 'update'`, `itemplan_default = 'Parámetro de Catálogo'` y el usuario en sesión.
   - Se inserta el registro histórico en `planobra_cancelar` almacenando `id_itemplan`, `motivo`, `comentario`, `fecha`, `usuario` y el `estado` previo de la obra.
   - Si no hay errores, se consolidan los cambios de forma definitiva.
5. **Actualización de Pantalla:** Se emite notificación flotante de éxito, se refresca la grilla `#data-table` manteniendo los filtros aplicados y se cierra el modal emergente.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_CONSULTA["Fase 1: Consulta y Filtrado de Cartera (/banEditCV)"]
        A["🟢 Inicio: Acceso a Bandeja (/banEditCV)"] --> B["Validar Sesión y Permiso RBAC (DB 76 / Padre 233)"]
        B --> C["Cargar Combos: Motivos Cancelación y Estados Plan"]
        C --> D["Operador define filtros: Itemplan, Proyecto, Estado, Operador"]
        D --> E["Clic en CONSULTAR -> Consultar expedientes con filtros"]
        E --> F["Consultar obras en base de datos y renderizar #data-table"]
    end

    subgraph SUB_ACCIONES["Fase 2: Decisión de Acción por Fila"]
        F --> G{"❓ ¿Qué operación requiere el Gestor?"}
        G -- "Editar Detalle de Predio" --> H["Clic en Icono Editar (.editar.ico)"]
        G -- "Cancelar Obra Inviable" --> I{"❓ ¿Obra en estado CANCELADO (10)?"}
        I -- Sí --> J["Bloqueo: Ocultar Botón Cancelar en Grilla"]
        I -- No --> K["Clic en Icono Cancelar (.cancelar_equis.png)"]
    end

    subgraph SUB_EDICION["Fase 3: Derivación a Edición Técnica"]
        H --> L["Redireccionar Navegador a Consola de Edición Predial"]
        L --> M["🔴 Gestión Técnica Transferida a Edición Detallada"]
    end

    subgraph SUB_CANCELACION["Fase 4: Cancelación Transaccional"]
        K --> N["Abrir Modal #modalCancelPlan"]
        N --> O["Ingresar Motivo (#motivoCancelar) y Comentario (#comentCancelar)"]
        O --> P["Confirmar Acción en SweetAlert"]
        P --> Q["Transmitir cancelación justificada con motivo y sustento"]
        Q --> R["Actualizar planobra a CANCELADO (10) con fecha"]
        R --> S["Registrar auditoría en log_planobra"]
        S --> T["Asentar registro histórico en planobra_cancelar con estado previo"]
        T --> U["Consolidar cambios en base de datos y refrescar grilla"]
        U --> V["🔴 Obra Cancelada Exitosamente"]
    end

    J --> W["🔴 Fin del Flujo"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor Catastro CV / Administrador
    participant UI as Consola Web (/banEditCV)
    participant Ctr as Servidor de Aplicaciones HubLean
    participant DB as Repositorio Base de Datos MySQL

    Gestor->>UI: 1. Ingresa a la ruta /banEditCV
    UI->>Ctr: 2. Solicitar carga de bandeja y filtros
    Ctr->>DB: 3. Consultar catálogos de motivos de cancelación
    DB-->>Ctr: 4. Retornar catálogo de motivos
    Ctr->>DB: 5. Consultar estados operativos de plan
    DB-->>Ctr: 6. Retornar estados operativos
    Ctr-->>UI: 7. Renderizar vista con filtros activos

    Gestor->>UI: 8. Ingresa filtros y hace clic en "CONSULTAR"
    UI->>Ctr: 9. Enviar parámetros de búsqueda y filtrado
    Ctr->>DB: 10. Consultar obras y detalle predial en base de datos
    DB-->>Ctr: 11. Retornar dataset de obras
    Ctr-->>UI: 12. Renderizar grilla interactiva #data-table en pantalla

    alt Opción A: Navegar a Edición Técnica de Edificio
        Gestor->>UI: 13. Hace clic en icono editar de la fila
        UI->>Gestor: 14. Redirecciona a consola de detalle predial
    else Opción B: Cancelar Obra Justificada
        Gestor->>UI: 15. Hace clic en icono cancelar (aspa)
        UI->>Gestor: 16. Abre modal #modalCancelPlan
        Gestor->>UI: 17. Selecciona motivo, redacta comentario y confirma en SweetAlert
        UI->>Ctr: 18. Transmitir cancelación con motivo y justificación
        Ctr->>DB: 19. Consultar estado actual del plan
        DB-->>Ctr: 20. Retornar estado actual de la obra
        Ctr->>DB: 21. Actualizar planobra fijando Parámetro de Catálogo (CANCELADO)
        Ctr->>DB: 22. Insertar auditoría en log_planobra
        Ctr->>DB: 23. Insertar registro en planobra_cancelar con estado previo
        DB-->>Ctr: 24. Consolidar anulación y registro de auditoría
        Ctr-->>UI: 25. Retornar confirmación de cancelación exitosa
        UI-->>Gestor: 26. Notifica éxito, refresca grilla y cierra modal
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro Código Itemplan** | `#txtItemplan` | Input Texto | Entrada alfanumérica | Filtra la grilla por coincidencia exacta de código de obra. |
| **Filtro Nombre Proyecto** | `#txtNomPro` | Input Texto | Búsqueda por coincidencia | Coincidencia parcial por denominación del edificio o predio. |
| **Filtro Estado Plan** | `#selectEstadoPlan` | Dropdown Select2 | Catálogo de estados de obra | Filtra por estado del ciclo de vida (`Pre-Registro`, `Diseño`, etc.). |
| **Filtro Operador** | `#txtOperador` | Input Texto | Búsqueda por coincidencia | Filtra por operador de telecomunicaciones registrado. |
| **Botón Consultar** | `.btn-success` | Botón Acción | Evento de búsqueda | Dispara la búsqueda de obras y recarga la grilla. |
| **Contenedor de Tabla** | `#contTabla` | Panel Responsivo | Tabla dinámica `#data-table` | Despliega los resultados tabulares con DataTables. |
| **Icono Enlace Editar** | `.editar.ico` / `<a>` | Hipervínculo | Enlace de navegación | Redirige al módulo especializado de catastro y montantes `/editCV2`. |
| **Icono Botón Cancelar** | `.cancelar_equis.png` | Botón Acción | Atributo identificador | Abre `#modalCancelPlan`; se oculta si `idEstadoPlan == 10 (CANCELADO)`. |
| **Modal Cancelar Plan** | `#modalCancelPlan` | Modal Dialog | Contenedor emergente | Formulario de captura obligatoria de causal de desistimiento. |
| **Selector Motivo Cancelar**| `#motivoCancelar` | Dropdown Select2 | Catálogo `motivo` (`flg_origen = 0`) | Obligatorio; exige seleccionar una opción distinta de `0`. |
| **Área Comentario Cancelar**| `#comentCancelar` | Textarea | Entrada de texto libre | Obligatorio; justificación descriptiva requerida para la anulación. |
| **Botón Confirmar Cancelar**| `#botonContinuar` | Botón Acción | Evento de confirmación | Valida obligatoriedad, lanza SweetAlert y envía la cancelación justificada. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario expirada** | `MSG-GLO-002` | `AUTH_SESSION_EXPIRED` | Seguridad / Core RBAC | Redirección forzada a `/login` | N/A (Redirección automática a pantalla de login) |
| **Falta seleccionar motivo o llenar comentario** | `MSG-FIJ-051A` | `VAL_MOTIVO_COMENTARIO_EMPTY` | Validación Frontend / Gestor | Bloqueo en cliente mediante alert | `"Debe Seleccionar un Motivo y Llenar un comentario para poder cancelar el Itemplan Seleccionado."` |
| **Fallo al actualizar estado en planobra** | `MSG-FIJ-051B` | `ERR_DB_UPDATE_ESTADO` | Base de Datos / Transaccional | Reversión transaccional | `"Hubo un error al actualizar el estadoplan."` |
| **Fallo al insertar auditoría en log_planobra** | `MSG-FIJ-051C` | `ERR_DB_LOG_PLANOBRA` | Base de Datos / Auditoría | Reversión transaccional | `"Hubo un error al actualizar el estadoplan."` |
| **Fallo al registrar traza en planobra_cancelar** | `MSG-FIJ-051D` | `ERR_DB_CANCELAR_PLAN` | Base de Datos / Trazabilidad | Reversión transaccional | `"Hubo un error al actualizar el estadoplan."` |
| **Fallo general al procesar filtros** | `MSG-FIJ-051E` | `ERR_FILTER_PROCESSING` | Frontend / UI Handler | Notificación flotante de error | `"Hubo problemas al filtrar los datos!"` |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja `/banEditCV` y a las acciones de consulta y cancelación exige contar con el Permiso DB `76` (`Bandeja Gestión CV`), subordinado a Crecimiento Vertical (`Padre 233`).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda transacción de cancelación vincula de forma inmutable el ID de usuario autenticado en las entidades `log_planobra` y `planobra_cancelar`.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo):** Las obras administradas deben pertenecer a la tipología de Crecimiento Vertical (`Parámetro de Catálogo`).
* **`RN-FIJ-008` (Consolidación y Jerarquía de Predios MDU en Crecimiento Vertical):** La bandeja gestiona las obras paquetizadas de verticalización que vinculan la información predial en `planobra_detalle_cv`.
* **`RN-FIJ-010` (Cancelación de Itemplan y Auditoría de Motivos):**
  1. La cancelación de una obra en Crecimiento Vertical transiciona de manera irreversible el Itemplan al estado **CANCELADO (`Parámetro de Catálogo`)** y registra la marca temporal en `fechaCancelacion`.
  2. La acción exige la captura obligatoria y simultánea del motivo tipificado (`motivo`) y del comentario de sustento (`comentario`).
  3. El sistema respalda el estado previo que tenía la obra antes de ser cancelada dentro de `planobra_cancelar.estado` para fines de trazabilidad y auditoría de proyectos.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Consulta Multicriterio de Cartera CV, Derivación a Edición Predial y Cancelación Justificada [HU-FIJ-051]
* **Propósito Operativo:** Proveer una consola centralizada interactiva de supervisión de cartera de obras de Crecimiento Vertical (Cableado de Edificios), permitiendo la búsqueda reactiva multicriterio por Itemplan, proyecto, estado y operador, la derivación contextual hacia la consola especializada de detalle técnico de finca (`/editCV2?item=...`), y la cancelación formal de obras inviables mediante transacción ACID gobernada con tipificación de motivos (`motivo`), comentarios descriptivos (`comentario`), transición a estado Cancelado (`Parámetro de Catálogo`), bitácora inmutable en `log_planobra` y resguardo histórico del estado previo en `planobra_cancelar`.
* **Criterios de Entrada:** Usuario autenticado con rol de Gestor de Catastro CV / Administrador y Permiso DB `76`. Obra vinculada al proyecto Cableado de Edificios (`Parámetro de Catálogo`) y subproyectos paquetizados de Crecimiento Vertical (`idTipoSubProyecto IN (1, 2, 3)`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Filtrado Multicriterio:** Evalúa parámetros de búsqueda; si todos están vacíos, devuelve grilla vacía para optimizar rendimiento; al ingresar criterios, ejecuta consulta relacional entre `planobra`, `planobra_detalle_cv`, `subproyecto` y `estadoplan` restringiendo a subproyectos paquetizados de CV. Renderiza la tabla `#data-table` con columnas de estado, operador y acciones dinámicas.
  - **Eje 2: Derivación Contextual a Edición Predial (`/editCV2`):** Resuelve el hipervínculo sobre el icono `.editar.ico` transfiriendo el Itemplan como query param (`?item={itemplan}`) hacia la consola de edición para la actualización de departamentos, pisos, ductos y facilidades de fibra.
  - **Eje 3: Cancelación Justificada y Auditoría Transaccional:**
    - Evalúa en grilla: si `idEstadoPlan == 10 (CANCELADO)`, oculta el botón de acción `.cancelar_equis.png` impidiendo re-cancelaciones.
    - Al abrir `#modalCancelPlan`, valida en cliente que `#motivoCancelar != '0'` y `#comentCancelar != ''`.
    - Recupera el estado actual de la obra en base de datos.
    - Ejecuta transacción atómica de anulación:
      * Actualiza `planobra`: `Parámetro de Catálogo` y `fechaCancelacion = NOW()`.
      * Inserta auditoría en `log_planobra`: `actividad = 'update'`, `itemplan_default = 'Parámetro de Catálogo'`.
      * Inserta registro en `planobra_cancelar`: `id_itemplan`, `motivo`, `comentario`, `fecha = NOW()`, `usuario` y el `estado` previo resguardado.
    - Consolida los cambios en base de datos y refresca la grilla preservando los filtros aplicados.
* **Resultado y Efecto de Negocio:** Cartera de edificios monitoreada en tiempo real, acceso expedito a ingeniería predial y obras inviables dadas de baja con respaldo documental y auditoría inmutable.
* 📌 **Traza Legacy de Verificación:** Endpoints de consulta y cancelación en `controllers/cf_crecimiento_vertical/C_bandeja_edit_cv.php`, vista `views/vf_crecimiento_vertical/v_bandeja_edit_cv.php` y modelo `models/mf_crecimiento_vertical/m_bandeja_edit_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Edición Detallada (`/editCV2`):** Recibe las obras seleccionadas para la gestión de facilidades técnicas y constructivas.
2. **Bandejas de Gestión de Presupuesto y Materiales (VR / PO):** Al pasar la obra a estado `CANCELADO (10)`, se bloquea la emisión de nuevos Vales de Reserva y se anulan los trámites de compra pendientes.
3. **Módulo de Auditoría y Trazabilidad (`log_planobra`):** La transacción deja registro inmutable del usuario y causal que determinó la baja de la obra.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Filtrado Exitoso de Obras por Criterio Combinado (Happy Path)**
  * **Dado que** un Gestor de Catastro CV con Permiso DB `76` accede a `/banEditCV`,\
  * **Cuando** ingresa en `#txtNomPro` el valor *"RESIDENCIAL SAN MARTIN"* y presiona *"CONSULTAR"*,\
  * **Entonces** el sistema ejecuta la consulta de expedientes filtrados y despliega en `#data-table` las obras coincidentes con sus enlaces de edición y botones de cancelación activos.

* **Escenario 2: Cancelación Exitosa de Obra con Sustento Completo**
  * **Dado que** una obra en estado `Pre-Diseño (2)` figura en la grilla y resulta inviable,\
  * **Cuando** el gestor hace clic en el botón de cancelar, selecciona el motivo *"Desistimiento del Propietario"*, ingresa el comentario justificado y confirma en SweetAlert,\
  * **Entonces** el sistema actualiza `planobra` a estado `10 (CANCELADO)`, registra la auditoría en `log_planobra` y `planobra_cancelar` preservando el estado previo `2`, notifica *"Operación exitosa"* y refresca la tabla mostrando la obra cancelada sin el botón de cancelación.

* **Escenario 3: Bloqueo Preventivo por Falta de Motivo o Comentario (Flujo de Excepción)**
  * **Dado que** el operador abre el modal `#modalCancelPlan`,\
  * **Cuando** presiona *"Confirmar"* manteniendo el selector de motivo en `"0"` o dejando el textarea de comentario en blanco,\
  * **Entonces** el sistema detiene el proceso en el cliente, muestra el mensaje `"Debe Seleccionar un Motivo y Llenar un comentario para poder cancelar el Itemplan Seleccionado."` y no realiza peticiones al servidor.

* **Escenario 4: Ocultamiento de Acción de Cancelar para Obras ya Canceladas**
  * **Dado que** la grilla despliega una lista de obras donde una de ellas ya se encuentra en estado `CANCELADO`,\
  * **Cuando** se renderiza la fila correspondiente en `#data-table`,\
  * **Entonces** la última columna de acción se genera vacía sin el icono `cancelar_equis.png`, impidiendo que el usuario intente re-cancelar un registro ya dado de baja.

---
