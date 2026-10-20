---
flow_id: "FLUJO-MAS-MNT-CAMBIO-EECC-SUBPROY"
name: "Flujo de Mantenimiento: Cambio Masivo de EECC y Subproyecto por Itemplan"
domain: "mas_despliegue"
subdomain: "mantenimiento"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-MNT-004"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-ADM-001"
legacy_trace:
  route: "changeecmas"
  permission_db_id: 318
  controller: "controllers/cf_pqt_plan_obra/C_cambiar_eecc_subpro_itemplan_masivo.php"
  view: "views/vf_pqt_plan_obra/v_cambiar_eecc_subpro_itemplan_masivo.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Mantenimiento: Cambio Masivo de EECC y Subproyecto por Itemplan

> **Identificador:** `FLUJO-MAS-MNT-CAMBIO-EECC-SUBPROY`  
> **Propósito Operativo:** Administrar la reasignación masiva de Empresa Colaboradora (EECC / Contrata) y Subproyecto sobre obras (Itemplans) en ejecución o planificación dentro de Más Despliegue. Este flujo permite descargar una plantilla Excel estandarizada, pre-procesar y validar el lote de cambios contra las reglas de elegibilidad del estado de obra y solicitudes de compra, y aplicar de forma atómica las actualizaciones en `planobra`, garantizando una bitácora inmutable en `log_cambio_eecc_sub_pro_masivo`.  
> **Ruta Legacy de Acceso:** `/changeecmas` (Permiso DB: `318`, Módulo Padre: `241` - *Mantenimiento / Nuevo Modelo*) | Rutas Hermanas: `/exChangeEecc`, `/upChangueEecc`, `/saChangueEecc`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Mantenimiento  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Proveer al equipo de gestión y despliegue un mecanismo batch controlado para redistribuir la carga operativa o corregir asignaciones contractuales de Itemplans en Más Despliegue (`Plan Obra 2.1 / HubLean`):

1. **DESCARGA DE PLANTILLA EXCEL ESTRUCTURADA (`/exChangeEecc`):**
   * Generación y descarga de archivo estándar con 3 columnas mandatorias: `ITEMPLAN`, `EECC_NUEVO`, `SUBPROYECTO_NUEVO`.
2. **PRE-PROCESAMIENTO Y VALIDACIÓN DE LOTE (`/upChangueEecc`):**
   * Lectura de archivo multipart `.xlsx` / `.xls` y auditoría fila a fila:
     - Verificación de existencia del Itemplan en `planobra`.
     - Consulta de estado actual de la obra y validación de existencia de Orden de Compra atendida (`solicitud_oc`).
     - Validación de existencia en catálogo maestro de la nueva Empresa Colaboradora (`empresacolab`) y del nuevo Subproyecto (`subproyecto`).
   * Renderizado de la grilla de previsualización `#data-table` clasificando registros aptos e inconsistencias observadas.
3. **APLICACIÓN TRANSACCIONAL Y AUDITORÍA INMUTABLE (`/saChangueEecc`):**
   * Ejecución atómica en base de datos (`updatePlanObraMasivo`) actualizando `idEmpresaColab` e `idSubProyecto` en `planobra`.
   * Registro obligatorio de cada modificación en la tabla de auditoría `log_cambio_eecc_sub_pro_masivo` con usuario responsable (`idPersonaSession`) y timestamp exacto.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Gestor Integratel (Despliegue) | Analista GETEC (Finanzas) | Empresa Colaboradora (EECC) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Excel** | **A / R** | I | - | **S** (Genera Formato) |
| **2. Carga y Pre-procesamiento Batch** | **A / R** | C | - | **R** (Audita Reglas y Estados) |
| **3. Aprobación de Reasignación Masiva**| **A / R** | C | I | **R** (Aplica Update y Log) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Verificación RBAC (Permiso 318)"]
        start_node(["🟢 Inicio: Acceso a Cambiar EECC & Subproyecto"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 318?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola: Zona de Carga de Archivo y Grilla de Pre-validación"]
    end

    subgraph S2 ["2. Descarga y Carga de Archivo Excel"]
        load_console --> click_download["📥 Descargar Formato Excel (exChangeEecc)"]
        click_download --> fill_excel["📝 Diligenciar Itemplans, Nueva EECC y Nuevo Subproyecto"]
        fill_excel --> select_file["📤 Seleccionar y Subir Archivo Excel"]
        select_file --> submit_upload["👆 Procesar Archivo: Invocar upChangueEecc"]
        submit_upload --> parse_rows["⚙️ Parser Fila a Fila contra Catálogos y Estado de Obra"]
    end

    subgraph S3 ["3. Validación y Confirmación Transaccional"]
        parse_rows --> display_preview["📋 Desplegar Grilla data-table con Observaciones"]
        display_preview --> user_decision{"❓ ¿Registros Válidos Listos para Confirmar?"}
        user_decision -- "No / Errores Críticos" --> generate_err_excel["📥 Descargar Excel de Errores (generarExcelErrores)"]
        generate_err_excel --> load_console
        user_decision -- "Sí / Confirmar" --> submit_save["👆 Clic en Guardar: Invocar saChangueEecc"]
        submit_save --> persist_changes["⚙️ Actualizar planobra e Insertar en log_cambio_eecc_sub_pro_masivo"]
        persist_changes --> notify_success["✅ Notificación: Cambio Masivo Exitoso"]
    end

    notify_success --> end_node(["🔴 Fin: Proceso Concluido"])
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Gestor de Despliegue
    participant UI as Consola Web (/changeecmas)
    participant Core as Backend HubLean (C_cambiar_eecc_subpro_itemplan_masivo)
    participant ModelChange as M_cambiar_eecc_subpro_itemplan_masivo
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Fase 1: Carga y Procesamiento de Plantilla
    Operador->>UI: 1. Sube archivo Excel diligenciado y pulsa "Procesar"
    UI->>Core: 2. POST /upChangueEecc (FILE:file)
    Core->>Core: 3. Validar sesión y formato Excel
    loop Por cada fila del archivo
        Core->>ModelChange: 4. getInfoItemplanToEditEECC(itemplan)
        ModelChange->>DB: 5. SELECT datos actuales de planobra, subproyecto, empresacolab, solicitud_oc
        DB-->>ModelChange: 6. Información del Itemplan
        Core->>ModelChange: 7. getEECCByDescripcion(eeccDesc), getSubProyectoByDescripcion(subProyectoDesc)
        ModelChange->>DB: 8. Validar existencia en catálogos maestros
        DB-->>ModelChange: 9. IDs correspondientes
        Core->>Core: 10. Evaluar reglas de negocio y restricciones
    end
    Core-->>UI: 11. Renderiza grilla data-table con observaciones fila a fila

    Note over Operador,UI: Fase 2: Aplicación Atómica de Cambios
    Operador->>UI: 12. Pulsa botón "Guardar Cambios"
    UI->>Core: 13. POST /saChangueEecc (jsonDataFile)
    Core->>DB: 14. BEGIN TRANSACTION
    Core->>ModelChange: 15. updatePlanObraMasivo(dataItemplan, arrayLogEdiPO)
    ModelChange->>DB: 16. UPDATE planobra SET idEmpresaColab = ?, idSubProyecto = ? WHERE itemplan = ?
    ModelChange->>DB: 17. INSERT INTO log_cambio_eecc_sub_pro_masivo (...)
    DB-->>ModelChange: 18. Filas actualizadas con éxito
    Core->>DB: 19. COMMIT
    Core-->>UI: 20. JSON { error: 0, msj: "Se actualizaron correctamente las obras." }
    UI->>UI: 21. Notificación de éxito y limpieza de consola
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/changeecmas`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | Texto: "Descargar Formato" | Descarga plantilla `.xlsx` vía `/exChangeEecc`. |
| **Control de Carga Archivo** | `#fileUpload` | Input File Multipart | Archivos `.xlsx`, `.xls` | Selección de archivo estructurado. |
| **Botón Procesar Archivo** | `#btnProcesar` | Botón Acción | Texto: "Procesar Archivo" | Ejecuta `/upChangueEecc` y despliega la grilla. |
| **Botón Guardar Cambios** | `#btnGuardar` | Botón Acción | Texto: "Guardar Cambios" | Ejecuta `/saChangueEecc` para persistir los cambios válidos. |

### 3.2 Grilla de Pre-validación (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ITEMPLAN** | `itemplan` | Alfanumérico (13 caracteres)| Código de la obra evaluada. |
| **ESTADO PLAN** | `estadoPlanDesc` | Badge / Texto | Estado operativo actual en `planobra`. |
| **EECC ACTUAL** | `empresaColabDesc` | Texto | Razón social de la contratista asignada. |
| **SUBPROYECTO ACTUAL** | `subProyectoDesc` | Texto | Subproyecto actual de la obra. |
| **EECC NUEVO** | `eeccNuevoDesc` | Texto Resaltado | Nueva contratista propuesta en archivo. |
| **SUBPROYECTO NUEVO** | `subProyectoNuevoDesc`| Texto Resaltado | Nuevo subproyecto propuesto. |
| **OBSERVACIÓN** | `comentario` | Etiqueta / Texto Rojo/Verde | Dictamen: `"OK"` o causa del rechazo (ej: Contrata inexistente, OC atendida). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al procesar | `MSG-MAS-CHG-001` | `$logedUser == null` / Exception | SEGURIDAD / RBAC | Bloqueo transaccional | "Su sesión expiró, por favor vuelva a logearse." |
| Usuario sin permiso DB 318 | `MSG-MAS-CHG-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para el cambio masivo de EECC/Subproyecto." |
| Error en subida de archivo | `MSG-MAS-CHG-003` | `uploadPOMO() error` | GESTIÓN DESPLIEGUE | Bloqueo de procesamiento | "Hubo un problema con la carga del archivo al servidor, comuníquese con el administrador." |
| Datos corruptos en JSON | `MSG-MAS-CHG-004` | `regMasiveOcSol() payload error`| SISTEMA / HUBLEAN | Rollback y alerta | "Se detectaron datos corruptos, comuníquese con CAP." |
| Fallo al persistir lote masivo | `MSG-MAS-CHG-005` | Error SQL en `updatePlanObraMasivo`| SISTEMA / HUBLEAN | Rollback transaccional | "No se pudo procesar el archivo, refresque la página y vuelva a intentarlo." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad del Subproyecto y EECC):** El cambio de contrata o subproyecto exige que las entidades de destino se encuentren activas en los catálogos `empresacolab` y `subproyecto`.
* **`RN-MAS-022` (Vigencia de Contrato Marco):** La nueva Empresa Colaboradora debe contar con un Contrato Marco vigente y activo que ampare la tipología del subproyecto asignado.
* **`RN-GLO-001` (Auditoría Inmutable):** Toda reasignación masiva debe persistir obligatoriamente en `log_cambio_eecc_sub_pro_masivo` los valores anteriores y nuevos junto con el usuario ejecutor.
* **`RN-GLO-002` (RBAC):** Requiere sesión activa y posesión del permiso DB `318`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Descarga y Procesamiento de Plantilla Batch:** Carga masiva mediante Excel estructurado con previsualización.
* **Capacidad 2: Validación Condicional por Estado de Obra:** Auditoría de compatibilidad de Itemplans antes de autorizar la reasignación.
* **Capacidad 3: Actualización Masiva Atómica con Trazabilidad:** Commit por lotes en `planobra` y registro inmutable en auditoría.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Reasignación Masiva Exitosa:**
  * **Dado que** un gestor de despliegue sube un archivo Excel con Itemplans válidos y contratas homologadas activas,
  * **Cuando** confirma la ejecución en `/saChangueEecc`,
  * **Entonces** el sistema actualiza de forma transaccional `planobra`, inserta los registros en `log_cambio_eecc_sub_pro_masivo` y notifica el éxito de la operación.
