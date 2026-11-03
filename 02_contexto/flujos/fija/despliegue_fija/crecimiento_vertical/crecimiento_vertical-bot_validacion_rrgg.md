---
flow_id: "FL-FIJ-RT-GETVALIDACIONREGGRAFCV"
name: "Flujo Oficial de Bandeja de Validación de Registros Gráficos CV (Bot RRGG)"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 374
permission_parent_id: 233
module_id: 2
route: "/getValidacionRegGrafCv"
legacy_controller: "cf_crecimiento_vertical/C_validacion_reg_graf_cv"
legacy_view: "vf_crecimiento_vertical/v_validacion_reg_graf_cv"
legacy_model: "mf_crecimiento_vertical/m_registro_grafico_cv"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-053"
participants:
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR DE OBRA TDP (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-016"
  - "RN-FIJ-019"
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
  route: "/getValidacionRegGrafCv"
  controller: "{'name': 'C_validacion_reg_graf_cv.php', 'controller_path': None, 'doc_md_path': 'controllers/controller_cf_crecimiento_vertical_C_validacion_reg_graf_cv_php.md', 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/controllers/cf_crecimiento_vertical/C_validacion_reg_graf_cv.php', 'encoding': 'UTF-8', 'has_bom': False, 'uses_ci_singleton': False, 'methods': ['filtrarItemRegCv', 'getTablaValidacion', 'index', 'validarRegGraficoCv'], 'post_inputs': ['estadoOt', 'itemplan'], 'get_inputs': [], 'session_vars': ['descPerfilSession', 'idPersonaSession', 'permisosArbol', 'usernameSession'], 'libraries_loaded': ['excel', 'lib_utils'], 'helpers_loaded': ['url'], 'dynamic_html': {'dynamic_tables': ['data-table'], 'dynamic_table_columns': ['ITEMPLAN', 'SUBPROYECTO', 'ESTADO OBRA', 'ESTADO OT', 'ESTADO REG GRAF.', 'SITUACION'], 'dynamic_onclick_events': ['validarRegGraficoCv'], 'dynamic_data_attributes': ['data-itemplan']}, 'in_controller_sql_count': 0, 'updated_at': '2026-10-19 22:38:13'}"
  method: "getValidacionRegGrafCv"
  permission_db_id: 233
  tables_read: ['planobra', 'itemplan_cv']
  views: [{'view_name': 'vf_crecimiento_vertical/v_validacion_reg_graf_cv', 'view_path': None, 'source_path': '/home/carlo/Work/gestion_ia_globalr-main/00_codigo_fuente/obra2.0/application/views/vf_crecimiento_vertical/v_validacion_reg_graf_cv.php', 'encoding': 'UTF-8', 'modals': [], 'forms': [], 'tables': ['data-table'], 'inputs': ['cmbEstadoOt', 'inputItemplan'], 'ajax_endpoints': ['filtrarItemRegCv', 'validarRegGraficoCv'], 'doc_md_path': 'views/view_vf_crecimiento_vertical_v_validacion_reg_graf_cv.md', 'updated_at': '2026-10-19 22:38:15'}]
---

# Flujo Oficial de Bandeja de Validación de Registros Gráficos CV (`/getValidacionRegGrafCv`)

> **Identificador del Flujo:** `FL-FIJ-RT-GETVALIDACIONREGGRAFCV`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_crecimiento_vertical/C_validacion_reg_graf_cv.php`  
> **Permiso ID:** `374` (`Bot Validación RRGG`, Padre: `233`, Módulo: `2`) | **Ruta:** `/getValidacionRegGrafCv`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-053`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-016`, `RN-FIJ-019`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
El presente proceso de negocio norma la auditoría automatizada y validación de consistencia técnica entre los metrados liquidados en las Planillas de Orden (PO) de materiales y el inventario cartográfico registrado en las Órdenes de Trabajo de **SIROPE (Tramos PKP, Cables de Acometida, Cajas CTO y Empalmes)** para obras del proyecto **Cableado de Edificios (Crecimiento Vertical - CV / Modalidad Paquetizada, Proyecto ID: 21)** en estados avanzados de ciclo de vida: **Terminado (`4`), Pre Liquidado (`9`), En Verificación (`21`), En Certificación (`22`) y Certificado (`23`)**.

A través de la consola operativa, el Validador PQT y el Supervisor de Calidad Red ejecutan:
1. **Auditoría de Consistencia Automática (`countValidaCheck`):** Comparación paramétrica 1:1 entre los metrados de materiales instalados en campo (cables de acometida, riser, cajas de derivación, CTOs, microcables y empalmes) y los tramos vectorizados en la plataforma SIROPE.
2. **Determinación de Conformidad Operativa:** Si la evaluación computa cero discrepancias (`count_valida == 0`), la obra se clasifica como **CONFORME**, habilitando el icono interactivo de aprobación (`.zmdi-badge-check`). Si detecta desviaciones (`count_valida > 0`), se clasifica como **NO CONFORME**, bloqueando la aprobación directa y habilitando el botón de auditoría en profundidad (`/banValRGGCV`).
3. **Formalización de Validación Gráfica:** Al accionar la validación conforme, el sistema actualiza de manera transaccional la tabla `planobra` fijando `flg_valida_reg_grafico_cv = 1`, registrando fecha y usuario auditor, y generando la bitácora histórica en `log_valida_reg_grafico_cv`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Validador PQT (ID: 51) | Gestor de Obra TDP (ID: 92) | Jefe de Obra EECC (ID: 91) | HubLean Core (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Acceso a Bandeja de Validación** | **A / R** | C | I | **S** (Valida Permiso DB 374 y renderiza grilla inicial) |
| **2. Búsqueda y Filtrado por Estado OT** | **A / R** | C | I | **S** (Recupera obras y evalúa consistencia paramétrica de metrados) |
| **3. Aprobación de Registro Gráfico** | **A / R** | I | I | **R** (Actualiza bandera en plan de obra y registra bitácora histórica) |
| **4. Derivación de Obra Observada** | **A / R** | **R** | C | **S** (Abre visor de inconsistencias cartográficas en SIROPE) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Precondiciones Operativas y de Sesión
1. **Autenticación y Permiso RBAC (`RN-GLO-001`, `RN-GLO-002`):** El usuario debe poseer una sesión activa y contar con el **Permiso DB ID: 374** (`Bot Validación RRGG`), dependiente del menú `C. Vertical` (**Nodo Padre ID: 233**), dentro del módulo paquetizado.
2. **Restricción de Dominio, Estado y Modalidad (`RN-FIJ-001`, `RN-FIJ-016`):** La obra a auditar debe pertenecer al proyecto **Cableado de Edificios (`idProyecto: 21`)**, encontrarse en estado avanzado (**Terminado [4], Pre Liquidado [9], En Verificación [21], En Certificación [22] o Certificado [23]**), estar configurada bajo modalidad paquetizada (**`paquetizado_fg`: 1 [Paquetizado Directo] o 2 [Paquetizado Bucle]**) y no pertenecer a subproyectos excluidos de esta regla técnica (**283, 693, 702, 703, 707**).
3. **Condición de Conformidad Cartográfica (`RN-FIJ-019`):** Para la aprobación conforme, el algoritmo de auditoría debe certificar paridad total de metrados (`countValidaCheck == 0`).

### 2.2 Catálogos de Negocio Involucrados (SSOT)

#### Catálogo de Proyectos Involucrados
| ID Proyecto | Nombre Oficial del Proyecto | Rol en el Proceso |
|---|---|---|
| **21** | **CABLEADO DE EDIFICIOS (CRECIMIENTO VERTICAL)** | Despliegue de red de fibra óptica vertical en edificios residenciales y comerciales (MDU). |

#### Catálogo de Estados de Itemplan Sujetos a Auditoría Gráfica (`idEstadoPlan IN`)
| ID Estado | Nombre de Estado (`estadoPlan`) | Descripción de Negocio |
|---|---|---|
| **4** | **Terminado** | Obra física concluida en campo; pendiente de cierre cartográfico y documental. |
| **9** | **Pre Liquidado** | Obra valorizada preliminarmente; requiere conformidad cartográfica para cierre contable. |
| **21** | **En Verificación** | En proceso de control de calidad por cuadrillas de supervisión y gabinete. |
| **22** | **En Certificación** | Obra apta para auditoría final de liquidación y emisión de actas. |
| **23** | **Certificado** | Obra liquidada y auditada conforme por calidad técnica. |

#### Catálogo de Subproyectos Excluidos de Auditoría Gráfica (`idSubProyecto NOT IN`)
El motor excluye tipologías de obras que no requieren validación cartográfica paquetizada estándar o que cuentan con flujo independiente de dibujo:
| ID Subproyecto | Nombre Oficial del Subproyecto | Justificación Técnica de Exclusión |
|---|---|---|
| **283** | **RUTAS EDIFICIOS CAPEX** | Obras de infraestructura troncal / rutas de acometida externa bajo modelo de inversión CAPEX. |
| **693** | **CABLEADO DE EDIFICIO CTO EXPRESS** | Despliegue rápido simplificado de CTO única con flujo automatizado abreviado. |
| **702** | **RUTAS EDIFICIOS OPEX** | Mantenimientos y acometidas menores financiadas mediante presupuesto operativo OPEX. |
| **703** | **CABLEADO DE EDIFICIO CTO EXPRESS - 2 CTO** | Despliegue express de dos terminales ópticas con protocolo de cierre diferenciado. |
| **707** | **CABLEADO DE EDIFICIOS - CTO ADICIONAL** | Ampliación de capacidad en predios ya cableados sin impacto en topología base. |

#### Catálogo de Estados de OT SIROPE (`ot_estado`)
* **`STARTED` (`1`)**: Orden técnica iniciada en SIROPE.
* **`UNDER_CONSTRUCTION` (`2`)**: En proceso constructivo y levantamiento de campo.
* **`UPDATING` (`3`)**: Actualización de inventario cartográfico en curso.
* **`WITH_PERMANENT_DATA` (`4 - Con datos permanentes`)**: Inventario cartográfico vectorizado de manera definitiva en el GIS corporativo. Habilita auditoría detallada en `/banValRGGCV`.

#### Entidades Cartográficas de SIROPE y Materiales Auditados
* `ot_info_pkp`: Tramos principales de cable óptico estimados y construidos.
* `ot_cable_acometida`: Tramos de cables drop de 1FO (100m, 150m, 220m, 300m).
* `ot_cto_ubicacion_edificio`: Cajas CTO y terminales ópticos interiores de edificio (`10402520326`).
* `ot_cto_ubicacion_edificio_externo`: Elementos externos, empalmes y divisores ópticos (256F, 128F, 64F, 32F y Divicau).

---

## 3. Operativa Secuencial por Pestañas / Modalidades

### Modalidad 1: Consulta Inicial y Filtrado de Obras
1. **Acceso a la Consola:** El usuario ingresa a la bandeja. El sistema valida el árbol de permisos confirmando la asignación del Permiso DB `374`.
2. **Carga Tabular Inicial:** Se recuperan las obras en Crecimiento Vertical que cumplen con los criterios de elegibilidad y estados avanzados.
3. **Criterios de Búsqueda:** El operador puede refinar la búsqueda combinando:
   - Código específico de Itemplan (`#inputItemplan`).
   - Estado de la Orden de Trabajo SIROPE (`#cmbEstadoOt`).
4. **Ejecución de Búsqueda y Auditoría:** Al presionar *"Buscar"*, el sistema solicita al servidor el listado de obras filtradas. El motor recupera las obras que cumplen con el alcance y ejecuta por cada una el algoritmo de cálculo de discrepancias cartográficas.

### Modalidad 2: Motor de Decisión Automatizado de Consistencia Gráfica (`countValidaCheck`)
1. **Cálculo de Desviaciones:** El motor cruza los metrados registrados en las planillas de orden de materiales (con código de movimiento '281') contra las 4 fuentes vectoriales de SIROPE:
   - Tramos principales de cable (`ot_info_pkp` vs PO).
   - Tramos de cable de acometida (`ot_cable_acometida` vs PO).
   - Terminales y cajas CTO internas (`ot_cto_ubicacion_edificio` vs código de terminal interior).
   - Elementos externos y empalmes (`ot_cto_ubicacion_edificio_externo` vs códigos de empalme 256F, 128F, 64F, 32F y divisores).
2. **Clasificación de Situación:**
   - **Caso Conforme (`countValidaCheck == 0`):** La columna `SITUACION` se marca como `"CONFORME"`. Se inyecta en la primera columna el icono de validación `.zmdi-badge-check` para ejecutar la aprobación directa.
   - **Caso No Conforme (`countValidaCheck > 0`):** La columna `SITUACION` se marca como `"NO CONFORME"`. No se renderiza el botón de aprobación directa.
3. **Enlace a Detalle:** Si el estado en SIROPE es `'4 - Con datos permanentes'`, se inyecta adicionalmente el icono `.zmdi-assignment` enlazando al visor `/banValRGGCV?itemplan={itemplan}` para auditar en profundidad las diferencias detectadas.

### Modalidad 3: Formalización y Validación de Registro Gráfico
1. **Disparo de Aprobación:** El gestor presiona el icono `.zmdi-badge-check` en una obra con situación Conforme.
2. **Confirmación con Ventana Emergente:** Se despliega el cuadro modal de confirmación operativa requiriendo ratificar la aprobación.
3. **Persistencia y Registro de Auditoría:**
   - Se valida la existencia de sesión activa y el código de obra.
   - El sistema actualiza en el maestro de obras (`planobra`) el indicador de validación fijando `flg_valida_reg_grafico_cv = 1`, registrando la fecha y el usuario auditor responsable.
   - Se inserta el evento de auditoría en la bitácora histórica `log_valida_reg_grafico_cv` con la descripción `'VALIDADO'`.
4. **Respuesta en Interfaz:** Se emite mensaje de confirmación *"Ejecución exitosa"*, recargando la bandeja y reflejando la obra con estado de registro gráfico **ATENDIDO**.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación Operativa (Flowchart con Subgrafos)

```mermaid
flowchart TD
    subgraph SUB_CONSULTA["Fase 1: Consulta y Búsqueda de Obras en Consola"]
        A["🟢 Inicio: Acceso a Bandeja de Validación Gráfica"] --> B["Validar Sesión y Permiso RBAC (DB 374 - Bot RRGG)"]
        B --> C["Cargar Filtros: Itemplan (#inputItemplan) y Estado OT (#cmbEstadoOt)"]
        C --> D_op["Operador presiona Buscar (#btnBuscar)"]
        D_op --> E["Recuperar Cartera de Obras Avanzadas:<br>Terminado (4), Pre Liquidado (9), En Verificación (21),<br>En Certificación (22) y Certificado (23)"]
    end

    subgraph SUB_ALGORITMO["Fase 2: Motor de Consistencia Cartográfica (Bot RRGG)"]
        E --> F["Cruzar Metrados de Materiales en PO vs Inventario SIROPE"]
        F --> G{"❓ ¿Existen discrepancias entre PO y SIROPE?<br>(countValidaCheck == 0)"}
        G -- Sí, Cero Discrepancias --> H["🏷️ SITUACION: CONFORME"]
        H --> I["Habilitar Icono de Validación Inmediata (.zmdi-badge-check)"]
        G -- No, Hay Discrepancias --> J["🏷️ SITUACION: NO CONFORME"]
        J --> K["Bloquear Icono de Validación Inmediata"]
        E --> L{"❓ ¿Estado SIROPE es Con Datos Permanentes?"}
        L -- Sí --> M["Habilitar Icono de Auditoría Detallada (.zmdi-assignment)"]
        L -- No --> N["Sin Icono de Detalle"]
    end

    subgraph SUB_APROBACION["Fase 3: Aprobación y Formalización Gráfica"]
        I --> O["Operador hace clic en Validar Registro Gráfico"]
        O --> P["Confirmar Acción en Ventana Emergente"]
        P --> Q["Registrar Aprobación Cartográfica en Base de Datos"]
        Q --> R["Actualizar planobra: flg_valida_reg_grafico_cv = 1, fecha y usuario"]
        R --> S["Registrar bitácora en log_valida_reg_grafico_cv como VALIDADO"]
        S --> T["Notificar Éxito y Recargar Grilla con Estado ATENDIDO"]
    end

    K --> U["🔴 Obra Observada para Regularización de Trazo en SIROPE"]
    M --> U
    T --> V["🔴 Fin del Proceso Conforme"]
```

### 4.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Validador as Validador PQT / Auditor CV
    participant UI as Consola Web (/getValidacionRegGrafCv)
    participant Ctr as Controlador de Validación Gráfica
    participant ModReg as Gestor de Registro Gráfico
    participant Utils as Utilidades del Sistema
    participant DB as Base de Datos

    Validador->>UI: 1. Ingresa a la consola de validación gráfica
    UI->>Ctr: 2. Solicitar carga inicial de la bandeja
    Ctr->>ModReg: 3. Consultar cartera de obras avanzadas de CV
    ModReg->>DB: 4. Recuperar obras en estados avanzados elegibles
    DB-->>ModReg: 5. Retorna listado de obras candidatas
    Ctr->>ModReg: 6. Evaluar consistencia cartográfica por cada obra
    ModReg->>DB: 7. Cruzar metrados de materiales PO con tramos y cajas en SIROPE
    DB-->>ModReg: 8. Retorna conteo de discrepancias detectadas
    ModReg-->>Ctr: 9. Informa balance de consistencia (cero o más discrepancias)
    Ctr-->>UI: 10. Renderiza grilla con clasificación CONFORME / NO CONFORME

    alt Caso Conforme: Validar Registro Gráfico
        Validador->>UI: 11. Clic en icono de validación sobre obra CONFORME
        UI->>Validador: 12. Diálogo de confirmación: "¿Está seguro de Validar?"
        Validador->>UI: 13. Confirma operación ("Sí, validar!")
        UI->>Ctr: 14. Solicitar formalización de validación gráfica para la obra
        Ctr->>Utils: 15. Obtener fecha y hora oficial del sistema
        Utils-->>Ctr: 16. Retorna marca temporal
        Ctr->>ModReg: 17. Asentar aprobación gráfica y registrar log de auditoría
        ModReg->>DB: 18. Actualizar planobra fijando flg_valida_reg_grafico_cv = 1
        ModReg->>DB: 19. Insertar registro histórico en log_valida_reg_grafico_cv
        DB-->>ModReg: 20. Confirmación de persistencia exitosa
        ModReg-->>Ctr: 21. Reporta resultado conforme
        Ctr-->>UI: 22. Notifica confirmación de transacción
        UI-->>Validador: 23. Alerta "Ejecución exitosa" y actualiza estado a ATENDIDO
    else Caso No Conforme: Auditar Inconsistencias
        Validador->>UI: 24. Clic en icono de auditoría documental
        UI->>Validador: 25. Abre en nueva pestaña visor de detalle de discrepancias
    end
```

---

## 5. Catálogo de Insumos y Componentes de Interfaz

| Componente UI | Selector Técnico | Tipo Funcional | Datos / Catálogo / Dependencia | Comportamiento y Validación |
|---|---|---|---|---|
| **Filtro Itemplan** | `#inputItemplan` | Input Texto | Entrada alfanumérica | Filtra la grilla por código correlativo de obra. |
| **Filtro Estado OT** | `#cmbEstadoOt` | Dropdown Select2 | Catálogo `ot_estado` | Filtra por el estado del registro técnico en SIROPE. |
| **Botón Buscar** | `.btn-success` | Botón Acción | `onclick="filtrarItemRegCv()"` | Ejecuta la búsqueda de obras aplicando los filtros seleccionados y actualiza el contenedor de la grilla. |
| **Contenedor de Grilla** | `#contTabla` | Panel Responsivo | Tabla dinámica `#data-table` | Despliega los resultados de auditoría cartográfica con DataTables. |
| **Icono Validar Check** | `a i.zmdi-badge-check` | Botón Acción | `onclick="validarRegGraficoCv($(this))"` | Se renderiza exclusivamente si `countValida == 0` (SITUACION: CONFORME). |
| **Icono Ver Detalle** | `a i.zmdi-assignment` | Hipervínculo | Ruta `/banValRGGCV?itemplan=...` | Se renderiza si `ult_estado_sirope == '4 - Con datos permanentes'`. |
| **Columna Situación** | `#data-table td:nth-child(7)` | Texto / Etiqueta | Computado por algoritmo | Despliega `"CONFORME"` o `"NO CONFORME"`. |
| **Columna Estado Reg Graf**| `#data-table td:nth-child(6)`| Texto / Etiqueta | `flg_valida_reg_grafico_cv` | Despliega `"PENDIENTE"` o `"ATENDIDO"`. |

---

## 6. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Sesión de usuario no detectada o expirada** | `MSG-GLO-002` | `Sesión no válida` | Seguridad / Core RBAC | Bloqueo de validación | `"Sesion caducada, cargar nuevamente la pagina"` |
| **Código de obra no detectado o recibido en blanco** | `MSG-FIJ-001` | `Identificador de obra ausente` | Validación de Negocio / UI | Bloqueo de petición | `"No se encontro el itemplan, verificar"` |
| **Discrepancia detectada en metrados** | `MSG-FIJ-053A` | `Inconsistencia cartográfica` | Calidad de Red / GIS | Bloqueo de icono check | Situación `"NO CONFORME"` sin botón de aprobación directa |
| **Fallo al actualizar registro gráfico**| `MSG-FIJ-053B` | `Fallo en persistencia` | Base de Datos / Transaccional | Retorno de error controlado | Retorna mensaje retornado por el modelo |

---

## 7. Reglas de Negocio Vinculadas (SSOT)

* **`RN-GLO-001` (Control de Acceso y Autorización por Perfil RBAC):** El acceso a la bandeja de validación gráfica y a la formalización del registro requiere contar con el Permiso DB `374` (`Bot Validación RRGG`), dependiente del menú Crecimiento Vertical (**Nodo Padre DB: 233**).
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo):** Toda validación exitosa registra de forma inmutable el identificador de usuario (`id_usuario_valida_reg_grafico_cv`) y la marca temporal de Lima en `planobra` y `log_valida_reg_grafico_cv`.
* **`RN-FIJ-001` (Validación de Ítem Plan y Estado Operativo Avanzado):** Aplica exclusivamente a obras de Cableado de Edificios / Crecimiento Vertical (**Proyecto ID: 21**) en fases avanzadas de ejecución: **Terminado (`4`), Pre Liquidado (`9`), En Verificación (`21`), En Certificación (`22`) y Certificado (`23`)**.
* **`RN-FIJ-016` (Parámetros y Control de Gestión en Cableado de Edificios):** La aprobación del registro gráfico es un requisito mandatorio para la liquidación definitiva y certificación de obras verticales paquetizadas, excluyendo subproyectos troncales o express independientes (**283, 693, 702, 703, 707**).
* **`RN-FIJ-019` (Los 4 Puntos de Control Obligatorios para Liquidar Obra):** Constituye el control de calidad cartográfico donde se audita la consistencia 1:1 entre el metrado final liquidado en PO y la topología física vectorizada en SIROPE.

---

## 8. Desglose Operacional y Desacoplamiento (Base para Jira)

Para la implementación y desacoplamiento en microhistorias de usuario independientes y negociables según el estándar INVEST, el presente flujo se consolida en 1 historia atómica de alcance integral:

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Auditoría Automatizada de Registro Gráfico (Bot RRGG) y Certificación de Consistencia Cartográfica [HU-FIJ-053]
* **Propósito Operativo:** Proveer un motor automatizado y consola interactiva de auditoría cartográfica (Bot RRGG) para proyectos de Cableado de Edificios (Crecimiento Vertical - CV / Modalidad Paquetizada) en fases avanzadas del ciclo de vida (`Terminado`, `Pre Liquidado`, `En Verificación`, `En Certificación`, `Certificado`), auditando matemáticamente la consistencia 1:1 entre los metrados de materiales liquidados en Planillas de Orden (PO) y el inventario vectorizado en SIROPE (tramos PKP, cables drop de acometida, cajas CTO internas y empalmes externos), gobernando la certificación conforme mediante aprobación supervisada, la actualización de `planobra.flg_valida_reg_grafico_cv = 1` y la derivación de expedientes con discrepancias hacia el visor detallado de inconsistencias (`/banValRGGCV`).
* **Criterios de Entrada:** Usuario autenticado con rol de Validador PQT / Auditor CV y Permiso DB `374`. Obras del proyecto Cableado de Edificios (`Parámetro de Catálogo`), modalidad paquetizada (`paquetizado_fg IN (1, 2)`), en estados avanzados (estados operativos de obra: En Obra [3], Pre Liquidado [4], Terminado [9] o Aprobado [11]), exceptuando subproyectos troncales y express (`idSubProyecto NOT IN (283, 693, 702, 703, 707)`).
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Consulta y Filtrado Multicriterio:** Recupera la cartera avanzada aplicando filtros opcionales de Itemplan (`#inputItemplan`) y estado de la orden de trabajo en SIROPE (`#cmbEstadoOt`).
  - **Eje 2: Algoritmo de Consistencia Cartográfica (`countValidaCheck`):** Cruza las fuentes vectoriales de SIROPE (`ot_info_pkp`, `ot_cable_acometida`, `ot_cto_ubicacion_edificio` y `ot_cto_ubicacion_edificio_externo`) contra `planobra_po_detalle` (código de movimiento de materiales '281').
    * Si la sumatoria de diferencias es `0`: clasifica como `SITUACION: CONFORME`, inyecta en la grilla el botón interactivo de validación `.zmdi-badge-check`.
    * Si la sumatoria de diferencias es `> 0`: clasifica como `SITUACION: NO CONFORME`, bloquea y omite el botón de aprobación directa.
    * Si `ult_estado_sirope == '4 - Con datos permanentes'`: inyecta el icono `.zmdi-assignment` permitiendo abrir `/banValRGGCV?itemplan={itemplan}` para auditar elemento por elemento las discrepancias.
  - **Eje 3: Formalización y Validación Conforme:** Al accionar la validación y confirmar en ventana modal, valida sesión activa, actualiza en `planobra`: `flg_valida_reg_grafico_cv = 1`, fecha y usuario auditor, e inserta la bitácora en `log_valida_reg_grafico_cv` con descripción `'VALIDADO'`. Refresca la grilla mostrando la columna `ESTADO REG GRAF` en estado `ATENDIDO`.
* **Resultado y Efecto de Negocio:** Inventario físico de red en SIROPE certificado al 100% contra liquidaciones contables en SAP/PO, evitando discrepancias de inventario de planta externa y habilitando el cierre formal para certificación de obra.
* 📌 **Traza Legacy de Verificación:** Endpoints `GET /getValidacionRegGrafCv`, `POST /filtrarItemRegCv` y `POST /validarRegGraficoCv` en `controllers/cf_crecimiento_vertical/C_validacion_reg_graf_cv.php`, vista `views/vf_crecimiento_vertical/v_validacion_reg_graf_cv.php` y modelo `models/mf_crecimiento_vertical/m_registro_grafico_cv.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Consola de Validación Detallada (`/banValRGGCV`):** Recibe las obras no conformes para auditar elemento por elemento las diferencias cartográficas.
2. **Bandeja de Pre-Liquidación y Certificación (`/certificacion`):** La validación conforme del registro gráfico (`flg_valida_reg_grafico_cv = 1`) es requisito bloqueante para transicionar a certificación final.
3. **Plataforma SIROPE:** Asegura que los inventarios físicos de Telefónica coincidan exactamente con los materiales valorizados en SAP.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

* **Escenario 1: Validación Exitosa de Obra con Metrados Conformes (Happy Path)**
  * **Dado que** una obra de Crecimiento Vertical se encuentra en estado `Terminado (4)` o `Pre Liquidado (9)` y el algoritmo `countValidaCheck` arroja `0` discrepancias,
  * **Cuando** el Validador PQT accede a la consola, visualiza la fila con Situación `CONFORME`, presiona el icono `.zmdi-badge-check` y confirma en la ventana emergente,
  * **Entonces** el sistema actualiza `planobra` asignando `flg_valida_reg_grafico_cv = 1`, inserta la bitácora en `log_valida_reg_grafico_cv`, notifica *"Ejecución exitosa"* y refresca la fila mostrando Estado Reg Graf. `ATENDIDO`.

* **Escenario 2: Detección de Discrepancia y Bloqueo de Aprobación Directa**
  * **Dado que** una obra registra metrados de cable drop en su PO superiores a los tramos vectorizados en `ot_cable_acometida` (`countValidaCheck > 0`),
  * **Cuando** el usuario consulta la bandeja de validación,
  * **Entonces** el sistema clasifica la obra como `NO CONFORME`, omite la renderización del icono `.zmdi-badge-check` e imposibilita la validación directa hasta que la contratista regularice el dibujo en SIROPE.

* **Escenario 3: Acceso a Consola Detallada para Obras con Datos Permanentes**
  * **Dado que** una obra presenta estado en SIROPE `'4 - Con datos permanentes'`,
  * **Cuando** se despliega la tabla `#data-table`,
  * **Entonces** la primera columna de la fila muestra el icono `.zmdi-assignment`, permitiendo al validador abrir en nueva pestaña el visor de inconsistencias para revisar las diferencias específicas.

* **Escenario 4: Filtrado por Estado de OT SIROPE**
  * **Dado que** el operador requiere auditar exclusivamente obras en estado de construcción en SIROPE,
  * **Cuando** selecciona en `#cmbEstadoOt` la opción correspondiente y presiona *"Buscar"*,
  * **Entonces** el sistema ejecuta la consulta filtrada y recarga `#data-table` desplegando únicamente los expedientes cuyo estado de orden técnica coincida con el criterio seleccionado.

---
