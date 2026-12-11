---
flow_id: "FLUJO-MAS-GES-BANDEJA-VALIDACION"
name: "Flujo de Gestión de Obras: Bandeja de Validación Técnica de Obras"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-008"
  antecessor_stories:
    - "HU-MAS-GES-010"
    - "HU-MAS-GES-016"
  successor_stories:
    - "HU-MAS-FIN-001"
legacy_trace:
  route: "bandejaValidacion"
  permission_db_id: 99
  module_parent_id: 54
  controller: "controllers/cf_plantaInterna/C_bandeja_validacion.php"
  view: "views/vf_plantaInterna/V_bandeja_validacion.php"
  module_js:
    - "https://cdn.jsdelivr.net/npm/vue/dist/vue.js"
    - "https://cdnjs.cloudflare.com/ajax/libs/axios/1.6.8/axios.min.js"
    - "public/js/js_planta_interna/jsBandejaValidacion.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-004"
  - "RN-MAS-005"
  - "RN-MAS-006"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Bandeja de Validación Técnica de Obras

> **Identificador:** `FLUJO-MAS-GES-BANDEJA-VALIDACION`  
> **Propósito Operativo:** Consola neurálgica de fiscalización, auditoría técnica y cierre operativo para las obras en estado *Pre-Liquidado* (`idEstadoPlan = 3`) ejecutadas por las Empresas Colaboradoras en Más Despliegue. Este flujo gobierna la inspección obligatoria de evidencias fotográficas alojadas en AWS S3, la validación de montos finales de mano de obra contra órdenes de compra y solicitudes de exceso, y la autorización formal para la transición atómica de la obra al estado oficial de **TERMINADO** (`idEstadoPlan = 4`) o su rechazo fundamentado a revisión.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Bandeja Validación* (`/bandejaValidacion`) | Permiso DB: `99` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar que ninguna obra pase a estado terminado sin una certificación técnica fehaciente de la ejecución en campo:

1. **CONSULTA DE OBRAS PRE-LIQUIDADAS PENDIENTES DE VALIDACIÓN (`/bandejaValidacion`, `/getBandejaValidacion`):**  
   Grilla interactiva que consolida Itemplan, Subproyecto, Central/Estación, EECC, Jefatura, Fechas de Pre-liquidación y Fin Previsto, PTR/PO activa, Costo Inicial y Costo Final.
2. **AUDITORÍA OBLIGATORIA DE EVIDENCIAS FOTOGRÁFICAS EN AWS S3 (`/abrirEvidenciaFotos`):**  
   Visor de imágenes técnicas de campo. Regla poka-yoke: el supervisor técnico está bloqueado de rechazar una obra si no ha abierto y descargado formalmente la evidencia técnica.
3. **VALIDACIÓN TÉCNICA Y PASO A ESTADO TERMINADO (`/ejecValidacion`):**  
   Verificación de no colisión con solicitudes de exceso pendientes ni solicitudes de edición de OC activas. Transición atómica de `planobra` a `idEstadoPlan = 4` (**TERMINADO**).
4. **RECHAZO FUNDAMENTADO DE VALIDACIÓN (`/rechazarItemplanValid`):**  
   Retorno de la obra al estado previo con registro obligatorio de comentarios y observaciones técnicas para que la contrata subsane los trabajos en campo.
5. **GESTIÓN DE SUSTENTO DE INCREMENTO DE OC (`/editarSustentoIncOC`):**  
   Edición de comentarios de justificación para variaciones presupuestales cuando el costo final de liquidación excede el inicial.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Supervisor Técnico (TDP) | Gestor de Despliegue (TDP) | Empresa Colaboradora (EECC) | HubLean / Backend Core | Repositorio AWS S3 |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Búsqueda de Obras Pre-Liquidadas** | **A / R** | C | I | **S** (Filtros Grilla) | - |
| **2. Inspección y Descarga de Fotos** | **A / R** | C | **R** (Acredita Fotos) | **S** (Visor Fotos) | **S** (URL Firmadas S3) |
| **3. Aprobación Técnica (TERMINADO)** | **A / R** | C | I | **R** (Transición ACID) | - |
| **4. Rechazo con Observaciones** | **A / R** | C | **R** (Recibe Feedback) | **R** (Rollback Estado) | - |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Filtrado de Obras Pre-Liquidadas"]
        start_node(["🟢 Inicio: Acceso a Bandeja de Validación"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_bandeja["📋 Cargar Bandeja de Validación (idEstadoPlan = PreLiquidado)"]
        load_bandeja --> filter_data["🔍 Filtrar por Subproyecto, EECC, Itemplan o Jefatura"]
        filter_data --> render_grid["📊 Desplegar Grilla: Itemplan, PTR, Costo Ini, Costo Fin, Evidencias"]
    end

    subgraph S2 ["2. Auditoría Documental y Poka-Yoke de Evidencias"]
        render_grid --> inspect_action{"❓ ¿Acción del Supervisor Técnico?"}
        
        inspect_action -- "Revisar Fotos" --> view_photos["📸 Abrir Visor de Evidencias Fotográficas en AWS S3"]
        view_photos --> register_view["⚙️ Registrar log de descarga de evidencia (m_utils)"]
        register_view --> decide_verdict{"❓ ¿Trabajo Conforme en Campo?"}

        decide_verdict -- "No Conforme" --> check_downloaded{"❓ ¿Descargó Previamente la Evidencia?"}
        check_downloaded -- "No" --> alert_download["⚠️ Bloqueo: Debe descargar la evidencia para proceder con la acción"]
        alert_download --> view_photos
        check_downloaded -- "Sí" --> open_reject_modal["📋 Modal Rechazo: Ingresar Observaciones Técnicas"]
        open_reject_modal --> submit_reject["👆 Confirmar Rechazo: Invocar rechazarItemplanValid"]

        decide_verdict -- "Conforme" --> check_exceso{"❓ ¿Tiene Solicitud de Exceso u OC Edición Pendiente?"}
        check_exceso -- "Sí" --> alert_exceso["⚠️ Error: Obra tiene solicitud de exceso o edición OC pendiente"]
        alert_exceso --> render_grid
        check_exceso -- "No" --> confirm_valid["👆 Confirmar Validación: Invocar ejecValidacion"]
    end

    subgraph S3 ["3. Persistencia y Cierre Operativo"]
        submit_reject --> rollback_plan["📝 UPDATE planobra: Regresar a En Obra / Observado"]
        rollback_plan --> log_reject["📝 Inserción en log_movimiento_trazabilidad"]
        log_reject --> notify_reject["🔔 Notificar: 'Itemplan rechazado a revisión'"]

        confirm_valid --> begin_tx["⚙️ Iniciar Transacción ACID"]
        begin_tx --> update_terminado["📝 UPDATE planobra: SET idEstadoPlan = 4 (TERMINADO)"]
        update_terminado --> update_po["📝 UPDATE planobra_po: Conciliar Costo Final"]
        update_po --> log_valid["📝 Inserción en log_movimiento_trazabilidad"]
        log_valid --> commit_tx["✅ Commit Transacción"]
        commit_tx --> notify_ok["🔔 Notificar: 'Validación ejecutada con éxito: Obra TERMINADA'"]
        
        notify_reject --> reload_grid["🔄 Refrescar Grilla"]
        notify_ok --> reload_grid
        reload_grid --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Supervisor as Supervisor Técnico (TDP)
    participant UI as Consola Web (/bandejaValidacion)
    participant Core as Backend HubLean (C_bandeja_validacion)
    participant S3Service as Servicio AWS S3
    participant ModelValid as m_pqt_terminado
    participant ModelUtils as m_utils
    participant DB as Aurora PostgreSQL (DB)

    Supervisor->>UI: 1. Accede a /bandejaValidacion
    UI->>Core: 2. GET /bandejaValidacion
    Core-->>UI: 3. Carga interfaz y grilla de obras pendientes de validación

    Supervisor->>UI: 4. Clic en "Ver Fotos Evidencia"
    UI->>Core: 5. POST /abrirEvidenciaFotos (itemplan)
    Core->>S3Service: 6. Generar signed URLs temporales para fotos de obra
    S3Service-->>Core: 7. URLs firmadas
    Core->>ModelUtils: 8. insertMovimientoTrazabilidad(itemplan, 'DESCARGA_EVIDENCIA')
    ModelUtils->>DB: 9. INSERT INTO log_movimiento_trazabilidad VALUES (...)
    Core-->>UI: 10. Galería fotográfica de campo

    alt Escenario Aprobación (Paso a TERMINADO)
        Supervisor->>UI: 11. Clic en "Validar Obra"
        UI->>Core: 12. POST /ejecValidacion (itemplan)
        Core->>ModelUtils: 13. verificarBloqueosPresupuestales(itemplan)
        ModelUtils->>DB: 14. SELECT COUNT(1) FROM solicitud_exceso_obra WHERE itemplan = ? AND estado_valida IS NULL
        DB-->>ModelUtils: 15. Conteo = 0 (Sin excesos pendientes)
        Core->>DB: 16. BEGIN TRANSACTION
        Core->>ModelValid: 17. ejectutarValidacion(itemplan, idUsuario)
        ModelValid->>DB: 18. UPDATE planobra SET idEstadoPlan = 4, fechaPreLiquidacion = NOW() WHERE itemplan = ?
        ModelValid->>DB: 19. UPDATE planobra_po SET idEstadoPo = 4 WHERE itemplan = ?
        Core->>DB: 20. COMMIT
        Core-->>UI: 21. JSON { error: 0, msj: "Obra validada correctamente a TERMINADO" }
    else Escenario Rechazo
        Supervisor->>UI: 22. Clic en "Rechazar Obra" e ingresa motivo
        UI->>Core: 23. POST /rechazarItemplanValid (itemplan, comentario)
        Core->>ModelUtils: 24. getCountDescargaEvidencia(itemplan, idUsuario)
        ModelUtils->>DB: 25. SELECT COUNT(1) FROM log_movimiento_trazabilidad WHERE accion = 'DESCARGA_EVIDENCIA'
        DB-->>ModelUtils: 26. Retorna conteo >= 1
        Core->>ModelUtils: 27. simpleUpdatePlanObra(itemplan, dataRechazo)
        ModelUtils->>DB: 28. UPDATE planobra SET idEstadoPlan = 2 WHERE itemplan = ?
        Core-->>UI: 29. JSON { error: 0, msj: "Obra rechazada a la EECC" }
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/bandejaValidacion`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Filtro Subproyecto** | `#selectSubProyecto` | Select Dropdown | Catálogo `subproyecto` | Opcional. Tipología de obra. |
| **Filtro EECC** | `#selectEECC` | Select Dropdown | Catálogo `empresacolab` | Opcional. Contrata liquidadora. |
| **Filtro Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Opcional. Búsqueda puntual. |
| **Botón Filtrar** | `#btnFiltrar` | Botón Acción | Texto: "Filtrar" | Invoca `/filtrarTablaValid`. |
| **Grilla de Validación** | `#data-table` | Grilla Tabular | Obras con `idEstadoPlan = 3` | Columnas: `Acción`, `ItemPlan`, `Subproyecto`, `Indicador`, `Estado`, `Central`, `F. PreLiquidación`, `F. Validacion`, `EECC`, `Jefatura`, `PTR`, `Total Inicial`, `Total Final`. |
| **Botón Validar Obra** | `.btnValidarObra` | Botón Éxito en Fila | Atributo `data-itemplan` | Dispara `/ejecValidacion`. |
| **Botón Rechazar Obra** | `.btnRechazarObra` | Botón Peligro en Fila | Atributo `data-itemplan` | Abre modal de rechazo. |
| **Botón Ver Fotos** | `.btnFotosEvidencia` | Botón Icono Cámara | Atributo `data-itemplan` | Abre galería y registra descarga. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-VAL-001` | `$idPersonaSession == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesion a finalizado, cargar la pagina." |
| Intento de rechazo sin descargar evidencias | `MSG-MAS-VAL-002` | `countDescarga == 0` | SUPERVISIÓN TÉCNICA | Bloqueo preventivo (Poka-Yoke) | "Debe descargar la evidencia para proceder con la accion." |
| Solicitud de exceso pendiente | `MSG-MAS-VAL-003` | `countValida > 0` en `solicitud_exceso_obra` | CONTROL PRESUPUESTAL | Bloqueo de validación | "Esta obra tiene una solicitud de exceso pendiente." |
| Solicitud de edición OC pendiente | `MSG-MAS-VAL-004` | `countPendiente > 0` en `solicitud_orden_compra` | CONTROL PRESUPUESTAL | Bloqueo de validación | "tiene una solicitud OC de edicion pendiente." |
| Error al registrar comentario | `MSG-MAS-VAL-005` | Error en `editarSustentoIncOC` | GESTIÓN DE OBRAS | Notificación de error | "Hubo un error al actualizar el comentario." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Ninguna obra pasa a `TERMINADO` sin registrar fechas de inicio y fin real.
* **`RN-MAS-004` (Custodia de Evidencias en Liquidación):** La certificación requiere fotografías completas georreferenciadas en AWS S3.
* **`RN-MAS-005` (Rechazo de Liquidación):** Exige auditoría previa del archivo de evidencias y justificación documental.
* **`RN-MAS-006` (Edición de Orden de Compra):** Si el costo final excede el costo inicial, se requiere justificación y trámite de edición de OC antes del cierre.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en `log_movimiento_trazabilidad`.
* **`RN-GLO-002` (RBAC):** Función reservada para supervisores y gestores acreditados.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Fiscalización de Obras Pre-Liquidadas:** Visibilidad de costos iniciales vs finales y fechas de liquidación.
* **Capacidad 2: Auditoría Poka-Yoke de Evidencias:** Garantía de inspección de pruebas fotográficas antes de rechazos.
* **Capacidad 3: Transición Segura a Estado Terminado:** Cierre operacional y habilitación para certificación contable.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Validación Exitosa a Estado TERMINADO:**
  * **Dado que** un supervisor técnico inspecciona una obra en `/bandejaValidacion` sin excesos pendientes,
  * **Cuando** pulsa "Validar Obra" y confirma la acción,
  * **Entonces** el sistema actualiza `planobra` a `idEstadoPlan = 4` (**TERMINADO**), actualiza la PO asociada, registra el log y retira la obra de la bandeja de pendientes.

* **Escenario 2: Bloqueo de Rechazo sin Inspección de Fotos (Poka-Yoke):**
  * **Dado que** el evaluador intenta pulsar "Rechazar Obra" sin haber abierto la galería de fotos de la obra,
  * **Cuando** confirma el intento de rechazo,
  * **Entonces** el sistema bloquea la transacción y emite el mensaje: `"Debe descargar la evidencia para proceder con la accion."` (`MSG-MAS-VAL-002`).
