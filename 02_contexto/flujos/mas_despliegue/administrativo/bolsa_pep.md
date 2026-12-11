---
flow_id: "FLUJO-MAS-ADM-PRE-BOLSA-PEP"
name: "Flujo Administrativo: Presupuesto - Gestión de Bolsas PEP"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-049"
    - "HU-MAS-050"
    - "HU-MAS-051"
    - "HU-MAS-052"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "getBoPep"
  permission_db_id: 320
  controller: "controllers/cf_presupuesto/C_bolsa_pep.php"
  view: "views/vf_presupuesto/v_bolsa_pep.php"
  module_js:
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_presupuesto/jsBolsaPep.js"
    - "public/js/js_presupuesto/jsBolsaPepImport.js"
    - "public/js/js_servicios/jsImport.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-010"
  - "RN-MAS-013"
  - "RN-MAS-016"
  - "RN-MAS-022"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Presupuesto - Gestión de Bolsas PEP

> **Identificador:** `FLUJO-MAS-ADM-PRE-BOLSA-PEP`  
> **Propósito Operativo:** Administrar de manera centralizada el ciclo de vida de las Bolsas Presupuestales PEP (PEP 1 y PEP 2) para proyectos CAPEX en Más Despliegue. Este flujo vincula elementos WBS de inversión provenientes de SAP con combinatorias de Proyecto, Subproyecto, Estación técnica y Fase anual, permitiendo el registro unitario interactivo, la importación masiva mediante plantillas Excel estructuradas y la baja lógica (Soft Delete) controlada de bolsas sin compromisos presupuestales activos.  
> **Ruta Legacy de Acceso:** `/getBoPep` (Permiso DB: `320` - *Bolsa PEP*, Módulo Padre DB: `319` - *Presupuesto + Despliegues*) | Rutas Hermana: `/savePepBol`, `/delPepBolsa`, `/filtroPepBolsa`, `/presupuesto/importBolsaPep`  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Presupuesto y Finanzas  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar la asignación de contenedores presupuestales (**Bolsas PEP**) que respaldan las obras de inversión de capital (**CAPEX**) en Más Despliegue (`Plan Obra 2.1 / HubLean`). Cada bolsa presupuestal autoriza la imputación financiera a nivel de subproyecto y estación para una fase anual determinada, garantizando que ninguna orden de compra o cotización proceda sin una bolsa activa y con disponibilidad:

1. **CONSULTA Y FILTRADO MULTICRITERIO (`/getBoPep`, `/filtroPepBolsa`):**
   * Monitoreo de la matriz de bolsas PEP vigentes en la entidad `bolsa_pep`.
   * Filtros dinámicos por Proyecto (`selectProy`), Subproyecto (`selectSubproy`), PEP 1 (`inputP1`) y PEP 2 (`inputP2`).
2. **REGISTRO UNITARIO DE BOLSA PEP (`/savePepBol` - Opción de Menú: *Agregar nueva bolsa PEP*):**
   * Alta interactiva mediante modal `#modalAddPep` de la relación Proyecto + Subproyecto(s) múltiple(s) + Fase(s) + Estación(es) + PEP 1 (`inputP1P`) + Fecha de Programación + Tipo de Área (`1: MAT`, `2: MO`, `3: MAT Y MO`).
   * Validación de duplicidad y cálculo automático de días operativos respecto a la fecha actual.
3. **IMPORTACIÓN MASIVA VÍA EXCEL (`/presupuesto/importBolsaPep`):**
   * Descarga de plantilla estandarizada (`/presupuesto/getExampleFileImportBolsaPep`).
   * Procesamiento estructurado con validación de existencia en catálogos de Subproyecto, Fase, Estación y Tipo de PEP (`MAT`, `MO`, `MAT Y MO`).
4. **INACTIVACIÓN Y BAJA LÓGICA (`/delPepBolsa` - Opción de Menú: *Eliminar bolsa PEP*):**
   * Desactivación controlada mediante *Soft Delete* actualizando `estado = 2` (Inactivo / Cancelado), persistiendo fecha de cancelación y usuario responsable para auditoría inmutable (`RN-GLO-001`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Integratel / Móvil (`idPerfil IN [57, 4, 53]`) | HubLean (Sistema Orquestador) | SAP ERP (Módulo PS / WBS) |
|---|:---:|:---:|:---:|:---:|
| **1. Consulta y Monitoreo de Bolsas PEP** | **A / R** | C | **S** (Valida Permiso DB 320) | I |
| **2. Alta Unitaria de Bolsa PEP** | **A / R** | C | **R** (Valida Catálogos y Registra) | I |
| **3. Carga Masiva de Plantilla Excel** | **A / R** | I | **R** (Valida y Persiste Lote) | I |
| **4. Inactivación Lógica (Soft Delete)** | **A / R** | I | **R** (Actualiza estado = 2) | I |
| **5. Imputación Downstream en OC CAPEX** | I | C | **R** (Bloquea si bolsa inactiva) | **R** (Consume WBS PEP1) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Autenticación y Verificación de Permisos (Permiso DB 320)"]
        start_node(["🟢 Inicio: Acceso a Consola Bolsa PEP"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 320?"}
        check_permiso -- "No" --> redirect_denied["🔴 Acceso Denegado / Redirigir a Login"]
        check_permiso -- "Sí" --> load_console["📋 Cargar Consola Principal: Grilla data-table de Bolsas PEP"]
    end

    subgraph S2 ["2. Operaciones en Consola de Bolsas PEP"]
        load_console --> user_action{"❓ ¿Acción Operativa?"}
        
        user_action -- "Filtrar Catálogo" --> apply_filters["🔍 Seleccionar Proyecto, Subproyecto, PEP1 o PEP2"]
        apply_filters --> submit_filter["👆 Disparar filtroPepBolsa"]
        submit_filter --> reload_grid["🔄 Actualizar Grilla data-table con Coincidencias"]

        user_action -- "Agregar Nueva Bolsa PEP" --> open_modal_add["📋 Abrir Modal: Cargar Selectores Dinámicos"]
        open_modal_add --> input_add_data["📝 Ingresar PEP1, Subproyectos, Fases, Estaciones y Tipo Área"]
        input_add_data --> submit_save["👆 Confirmar Registro: Invocar savePepBol"]
        submit_save --> val_add{"❓ ¿Datos Completos y Catálogos Coincidentes?"}
        val_add -- "No" --> alert_add_err["⚠️ Alerta: Error en parámetros o duplicidad"]
        alert_add_err --> open_modal_add
        val_add -- "Sí" --> persist_add["⚙️ Insertar Registro en bolsa_pep (estado = 1)"]

        user_action -- "Carga Masiva Excel" --> open_modal_import["📋 Abrir Modal Importación Masiva"]
        open_modal_import --> download_fmt["📥 Descargar Plantilla Excel Estructurada"]
        download_fmt --> upload_excel["📤 Subir Archivo Excel Diligenciado"]
        upload_excel --> submit_import["👆 Procesar Archivo: Invocar presupuesto/importBolsaPep"]
        submit_import --> val_import{"❓ ¿Filas Válidas contra Catálogos?"}
        val_import -- "No" --> alert_import_err["⚠️ Reportar Inconsistencias en Filas"]
        alert_import_err --> open_modal_import
        val_import -- "Sí" --> persist_import["⚙️ Registrar Lote de Bolsas en Base de Datos"]

        user_action -- "Eliminar / Inactivar Bolsa" --> click_delete["👆 Clic en Icono Eliminar de Fila (deletPepBolsa)"]
        click_delete --> confirm_del{"❓ ¿Confirmar Inactivación de Bolsa?"}
        confirm_del -- "No" --> load_console
        confirm_del -- "Sí" --> persist_del["⚙️ Actualizar estado = 2 (Soft Delete) y Log de Auditoría"]
    end

    reload_grid --> end_node(["🔴 Fin: Operación Concluida"])
    persist_add --> reload_grid
    persist_import --> reload_grid
    persist_del --> reload_grid
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getBoPep)
    participant Core as Backend HubLean (C_bolsa_pep)
    participant Service as BolsaPepService
    participant ModelBolsa as m_bolsa_pep
    participant DB as Aurora PostgreSQL (DB)

    Note over Operador,UI: Fase 1: Carga de Consola y Grilla de Bolsas
    Operador->>UI: 1. Accede a /getBoPep
    UI->>Core: 2. GET /getBoPep
    Core->>Core: 3. Validar sesión activa (usernameSession)
    Core->>ModelBolsa: 4. getPepBolsaList(idProyecto, idSubproy, pep1, pep2, idUsuario)
    ModelBolsa->>DB: 5. SELECT sobre bolsa_pep INNER JOIN subproyecto, fase, estacion, proyecto
    DB-->>ModelBolsa: 6. Dataset de bolsas vigentes
    ModelBolsa-->>Core: 7. Array de objetos estructurados
    Core-->>UI: 8. Renderiza vista v_bolsa_pep con grilla data-table y controles

    Note over Operador,UI: Fase 2: Registro Unitario de Bolsa PEP (savePepBol)
    Operador->>UI: 9. Clic en "Agregar nueva bolsa PEP" (#modalAddPep)
    UI->>Operador: 10. Despliega formulario con selectores múltiples y campos de PEP1
    Operador->>UI: 11. Completa datos y pulsa "Guardar"
    UI->>Core: 12. POST /savePepBol (subproyectos, fases, estaciones, pep1, fecha, tipo_pep)
    Core->>Service: 13. save(payload)
    Service->>DB: 14. BEGIN TRANSACTION
    Service->>ModelBolsa: 15. insertPepSubProyectoBolsa(arrayInsert, pep1, idFase)
    ModelBolsa->>DB: 16. INSERT INTO bolsa_pep (pep1, idSubProyecto, idFase, idEstacion, estado, tipo_pep, ...)
    DB-->>ModelBolsa: 17. Confirmación de inserción
    Service->>DB: 18. COMMIT
    Core-->>UI: 19. JSON { error: 0, msj: "Se registró exitosamente." }
    UI->>UI: 20. Cierra modal y refresca grilla principal

    Note over Operador,UI: Fase 3: Inactivación Lógica (delPepBolsa)
    Operador->>UI: 21. Clic en icono eliminar de fila (deletPepBolsa)
    UI->>Core: 22. POST /delPepBolsa (idPepBolsa)
    Core->>ModelBolsa: 23. deletePepbolsaM(idPepBolsa, arrayData)
    ModelBolsa->>DB: 24. UPDATE bolsa_pep SET estado = 2, fecha_cancela = NOW(), usuario_cancela = ? WHERE id = ?
    DB-->>ModelBolsa: 25. Filas afectadas = 1
    Core-->>UI: 26. JSON { error: 0, msj: "Se eliminó correctamente." }
    UI->>UI: 27. Remueve fila o actualiza estado a INACTIVO
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/getBoPep`)
| Control UI | Selector DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Proyecto** | `#selectProy` | Select Dropdown (Select2) | Catálogo de proyectos CAPEX | Filtra subproyectos dependientes mediante `/getSubProBolsa`. |
| **Selector de Subproyecto** | `#selectSubproy` | Select Dropdown (Select2) | Subproyectos asociados al proyecto | Filtra la grilla principal. |
| **Input PEP 1** | `#inputP1` | Input Texto | Alfanumérico WBS (ej: `P-12345678-01-01`) | Criterio de búsqueda por elemento PEP principal. |
| **Input PEP 2** | `#inputP2` | Input Texto | Alfanumérico WBS secundario | Criterio de búsqueda por posición PEP hija. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Dispara `filtrarTabla()`, invocando `/filtroPepBolsa`. |
| **Botón Agregar Bolsa** | `#btnOpenAddModal` | Botón Modal | Texto: "Agregar Bolsa" | Abre modal `#modalAddPep`. Habilitado por permiso `canAddBolsaPep`. |
| **Botón Importar Masivo** | `#btnOpenImportModal` | Botón Modal | Texto: "Carga Masiva" | Abre modal `#modalImportBolsaPep`. |

### 3.2 Modal de Alta de Bolsa PEP (`#modalAddPep`)
| Campo en Formulario | Selector DOM / ID | Tipo de Control | Regla de Negocio / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Elemento PEP 1** | `#inputP1P` | Input Texto | Formato oficial WBS SAP | Obligatorio. Debe corresponder a estructura CAPEX válida (`RN-MAS-010`). |
| **Subproyecto(s)** | `#selectSubproyMulti` | Multi-select Dropdown | Catálogo de subproyectos CAPEX activos | Obligatorio. Permite selección múltiple separada por comas. |
| **Fase(s)** | `#selectFaseMulti` | Multi-select Dropdown | Fases anuales activas (`tabla fase`) | Obligatorio. |
| **Estación(es)** | `#selectEstacionMulti` | Multi-select Dropdown | Estaciones técnicas (`tabla estacion`) | Obligatorio. |
| **Fecha Programación** | `#inputFecProgramacion` | Datepicker | Formato `YYYY-MM-DD` | Obligatorio. Fecha límite proyectada para vigencia de la bolsa. |
| **Tipo de Área / PEP** | `#selectTipoArea` | Select Dropdown | `1: MAT` (Materiales), `2: MO` (Mano de Obra), `3: MAT Y MO` | Obligatorio. Tipología presupuestaria que restringe la imputación. |

### 3.3 Grilla de Bolsas PEP (`#data-table`)
| Columna en Grilla | Campo de Datos | Formato / Visualización | Comportamiento y Reglas de Negocio |
|---|---|---|---|
| **ACCIÓN** | `null` | Icono Delete (`zmdi-delete`) | Ejecuta `deletPepBolsa(this)`. Requiere permiso `canDelete`. |
| **PROYECTO** | `proyectoDesc` | Texto | Nombre descriptivo del macroproyecto de inversión. |
| **SUBPROYECTO** | `subProyectoDesc` | Texto Resaltado | Subproyecto asignado a la bolsa. |
| **ESTACIÓN** | `estacionDesc` | Texto | Estación técnica vinculada. |
| **FASE** | `faseDesc` | Texto | Año fiscal o fase operativa. |
| **PEP 1** | `pep1` | Código WBS | Código WBS de SAP PS. |
| **FECHA PROGRAMACIÓN**| `fecha_programacion` | Fecha (`YYYY-MM-DD`) | Fecha de vencimiento operativo de la bolsa. |
| **ESTADO** | `estado` | Badge / Texto | `1: ACTIVO`, `2: INACTIVO / CANCELADO`. |
| **DÍAS OPERATIVOS** | `dias_operativos` | Numérico Entero | Días restantes calculados entre fecha actual y fecha de programación. |
| **TIPO PEP** | `tipo_pep` | Etiqueta | `MAT`, `MO` o `MAT Y MO`. |
| **USUARIO REG.** | `usuario` | Username | Usuario responsable del registro. |
| **FECHA REG.** | `fecha_registro` | Timestamp | Fecha y hora exacta de alta. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión expirada al registrar o eliminar | `MSG-MAS-PEP-001` | `$idUsuario == null` / Exception | SEGURIDAD / RBAC | Redirección o bloqueo AJAX | "Su sesión ha caducado, actualizar la página." |
| Usuario sin permiso DB 320 | `MSG-MAS-PEP-002` | `!$result['hasPermiso']` | SEGURIDAD / RBAC | Redirección a login | "Acceso denegado: no cuenta con privilegios para administrar Bolsas PEP." |
| Archivo Excel no adjuntado en importación | `MSG-MAS-PEP-003` | `empty($_FILES['importFile'])` | GESTIÓN GETEC | Bloqueo de importación | "Archivo no recibido." |
| Fecha inválida en fila de archivo Excel | `MSG-MAS-PEP-004` | `!$fecha` en parser | GESTIÓN GETEC | Rechazo de importación batch | "Fecha incorrecta en la fila [n]." |
| Subproyecto no hallado en catálogo | `MSG-MAS-PEP-005` | `empty($infoSubProject)` | GESTIÓN GETEC | Rechazo de fila en importación | "No existe el subproyecto: [nombre] en nuestro catalogo." |
| Fase anual no hallada en catálogo | `MSG-MAS-PEP-006` | `empty($infoFase)` | GESTIÓN GETEC | Rechazo de fila en importación | "No existe la fase: [nombre] en nuestro catalogo." |
| Estación no hallada en catálogo | `MSG-MAS-PEP-007` | `empty($infoEstacion)` | GESTIÓN GETEC | Rechazo de fila en importación | "No existe la estación: [nombre] en nuestro catalogo." |
| Tipo de PEP no reconocido en catálogo | `MSG-MAS-PEP-008` | `empty($infoTipoPep)` | GESTIÓN GETEC | Rechazo de fila en importación | "No existe el tipo de PEP: [tipo] en nuestro catalogo." |
| Duplicidad de Bolsa PEP existente | `MSG-MAS-PEP-009` | Clave única violada | SISTEMA / HUBLEAN | Rollback transaccional | "La combinación de Bolsa PEP, Subproyecto, Fase y Estación ya se encuentra registrada." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La Bolsa PEP aplica exclusivamente para proyectos de inversión de capital (**CAPEX**). La estructura PEP 1 / PEP 2 responde al árbol WBS del módulo SAP PS y no puede ser utilizada para gastos operativos.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales PEP):** Toda orden de compra CAPEX debe imputarse obligatoriamente a una bolsa PEP activa (`estado = 1`), con fecha de programación vigente y cuyo tipo de área coincida con la naturaleza del requerimiento (`MAT` para materiales, `MO` para mano de obra o `MAT Y MO` para ambos).
* **`RN-MAS-016` (Control de Días Operativos y Vencimiento):** Las bolsas cuya fecha de programación haya expirado entran en estado bloqueado para nuevas cotizaciones u órdenes de compra, requiriendo extensión de vigencia por parte del analista de GETEC.
* **`RN-GLO-001` (Auditoría Inmutable):** Todo registro, modificación de estado o baja lógica (*Soft Delete*) debe persistir usuario (`idPersonaSession`) y timestamp exacto sin alteración retroactiva.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Requiere sesión activa y la posesión formal del Permiso DB ID `320` bajo el módulo padre `319`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas del Módulo
* **Capacidad 1: Consulta Multicriterio de Bolsas PEP:** Búsqueda combinada por Proyecto, Subproyecto, PEP 1 y PEP 2 con cálculo dinámico de días operativos restantes.
* **Capacidad 2: Registro Interactivo Unitario de Bolsa PEP:** Creación en modal con validación de catálogo para asignaciones múltiples a nivel de estación y subproyecto.
* **Capacidad 3: Procesamiento Batch Masivo vía Excel:** Parser transaccional que valida fila a fila contra los catálogos maestros antes del commit definitivo.
* **Capacidad 4: Inactivación Lógica (Soft Delete):** Cancelación de vigencia (`estado = 2`) preservando el historial de asignaciones previas.

### 6.2 Criterios de Aceptación (INVEST / BDD)

* **Escenario 1: Alta Exitosa de Bolsa PEP Unitaria (Happy Path):**
  * **Dado que** el analista de GETEC cuenta con permiso DB `320`,
  * **Cuando** accede a `/getBoPep`, abre `#modalAddPep`, ingresa un PEP 1 válido, selecciona subproyecto, fase, estación, fecha futura y tipo `MO`, y confirma el guardado,
  * **Entonces** el backend persiste la asignación en `bolsa_pep` con `estado = 1`, fecha actual y usuario responsable, cerrando el modal y refrescando la grilla.

* **Escenario 2: Rechazo en Importación Masiva por Subproyecto Inexistente:**
  * **Dado que** el usuario sube un archivo Excel con un subproyecto que no existe en el catálogo,
  * **Cuando** se ejecuta `/presupuesto/importBolsaPep`,
  * **Entonces** el sistema aborta la inserción y notifica: `"No existe el subproyecto: [nombre] en nuestro catalogo."` (`MSG-MAS-PEP-005`).

* **Escenario 3: Baja Lógica de Bolsa PEP:**
  * **Dado que** existe una bolsa PEP en estado `ACTIVO`,
  * **Cuando** el usuario pulsa el icono de eliminar fila y confirma la acción,
  * **Entonces** el sistema actualiza `estado = 2`, fecha de cancelación y usuario cancela en la base de datos, impidiendo que dicha bolsa respalde futuras compras.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Capacidad 1: Consulta Multicriterio de Bolsas PEP** | `HU-MAS-049` | Consola de Consulta y Filtrado Multicriterio de Bolsas PEP CAPEX con Cálculo de Días Operativos | `presupuesto` | Consulta y Visualización | `04_borradores/HU-MAS-049/` (`Draft`) |
| **Capacidad 2: Registro Interactivo Unitario** | `HU-MAS-050` | Registro Interactivo Unitario de Bolsa PEP CAPEX con Asignación Múltiple | `presupuesto` | Formulario / Mutación Atómica | `04_borradores/HU-MAS-050/` (`Draft`) |
| **Capacidad 3: Procesamiento Batch Masivo vía Excel** | `HU-MAS-051` | Importación y Procesamiento Batch Masivo de Bolsas PEP CAPEX vía Excel | `presupuesto` | Carga Masiva / Procesamiento Batch | `04_borradores/HU-MAS-051/` (`Draft`) |
| **Capacidad 4: Inactivación Lógica (Soft Delete)** | `HU-MAS-052` | Inactivación y Baja Lógica (Soft Delete) de Bolsa PEP CAPEX con Auditoría Inmutable | `presupuesto` | Mutación / Soft Delete | `04_borradores/HU-MAS-052/` (`Draft`) |

