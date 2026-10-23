---
flow_id: "FLUJO-MAS-ADM-OC-MAS-ANUL"
name: "Flujo Administrativo: Atención Masiva de Anulación de Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-013"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-CAPEX"
  successor_stories: []
legacy_trace:
  route: "upMasiOcAnul"
  permission_db_id: 301
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo_anul.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo_anul.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Atención Masiva de Anulación de Orden de Compra CAPEX (`/upMasiOcAnul`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-ANUL`  
> **Propósito Operativo:** Sub-consola especializada para el procesamiento en lote y atención masiva de solicitudes de Anulación de Posiciones de Orden de Compra (baja y desestimación administrativa de compras) en obras financiadas bajo presupuesto de capital (CAPEX) en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/upMasiOcAnul` (Permiso DB: `301` - Atención Masiva de Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir al equipo financiero de **GETEC (Gestión Económica / Finanzas)** dar por atendidas de manera masiva y estructurada las solicitudes de Anulación de Posición de Orden de Compra (OC) generadas previamente sobre obras de Más Despliegue.

A través de esta consola, se procesan los lotes de confirmación de desestimación de compromisos de compra comunicados por SAP ERP, logrando:
1. **Regularización Contractual de la Obra:** Actualiza en `planobra` la bandera `estado_oc_anula_pos = 'ATENDIDO'` y vincula el código de solicitud en `solicitud_oc_anula_pos`, liberando el expediente administrativo.
2. **Cierre Formal de la Solicitud:** Transita el registro en `solicitud_orden_compra` a estado `ATENDIDO` (`estado = 2`), registrando la auditoría con el usuario validador y la fecha de atención.
3. **Aislamiento Estricto de Dominio (Sin Obra Trunca):** En estricto cumplimiento del modelo de negocio de Más Despliegue, este flujo no evalúa ni transita las obras hacia el estado de "Obra Trunca" (concepto exclusivo del dominio Fija), garantizando una resolución limpia y directa de la anulación en el expediente de despliegue móvil.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/exParMOOCMasAnul`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 2 col) |
| **2. Carga y Validación Previa en Memoria (`/upFiPoMoOCMasAnul`)** | **A / R** | I | I | **R** (Valida Reglas y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/saPoMoOCMasAnul`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla"]
        start_node(["🟢 Inicio: Acceso a /upMasiOcAnul"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 301?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_registro_oc_solicitud_masivo_anul"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/exParMOOCMasAnul)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 2 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, Orden de Compra"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/upFiPoMoOCMasAnul)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_exists{"❓ ¿Solicitud existe en BD?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_estado_sol{"❓ ¿estado = 1 y cant = 1?"}
        check_estado_sol -- "No" --> mark_invalid_status["❌ Error: Solicitud Atendida/Cancelada/Sin Itemplan"]
        check_estado_sol -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_not_found --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_quiebre --> render_preview
        mark_invalid_status --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/saPoMoOCMasAnul)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, usuario_valida)"]
        update_sol --> update_planobra["📝 Actualizar planobra (estado_oc_anula_pos = ATENDIDO, solicitud_oc_anula_pos)"]
        update_planobra --> end_success(["🔴 Fin: Lote de Anulación Atendido Satisfactoriamente"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant UI as Consola Web (/upMasiOcAnul)
    participant Ctrl as C_registro_oc_solicitud_masivo_anul
    participant Model as M_registro_oc_solicitud_masivo_anul
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /exParMOOCMasAnul
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, ORDEN COMPRA)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de solicitud_oc.xls (2 columnas)

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /upFiPoMoOCMasAnul (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Model: 9. getInfoSolicitudOCCreaByCodigo(codigoSolicitud)
        Model->>DB: 10. Consulta solicitud_orden_compra y planobra
        DB-->>Model: 11. Retorna datos de solicitud (estado, cant, quiebre)
        Model-->>Ctrl: 12. Dataset de solicitud
        Ctrl->>Ctrl: 13. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Ctrl: 14. Valida estado = 1 (PENDIENTE) y cant = 1
    end
    Ctrl-->>UI: 15. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 16. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Persistencia
    GETEC->>UI: 17. Clic en botón "PROCESAR"
    UI->>Ctrl: 18. POST /saPoMoOCMasAnul (jsonDataFile)
    Ctrl->>Model: 19. masiveUpdateAtencionCreateSolOC(itemplanList, solicitudesList)
    Model->>DB: 20. UPDATE solicitud_orden_compra (estado = 2, usuario_valida, fecha_valida)
    Model->>DB: 21. UPDATE planobra (estado_oc_anula_pos = ATENDIDO, solicitud_oc_anula_pos)
    DB-->>Model: 22. Transacción completada con éxito
    Model-->>Ctrl: 23. EXIT_SUCCESS
    Ctrl-->>UI: 24. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 25. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Anulación Masiva
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/exParMOOCMasAnul` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 2 columnas. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/upFiPoMoOCMasAnul` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Orden de Compra y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/saPoMoOCMasAnul`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000789`) | Debe existir en `solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Anulación (`tipo_solicitud = 4`). |
| **B (Columna 1)** | `ORDEN COMPRA` | Numérico / String | 10 a 12 dígitos | Número de OC que registra la posición a anular. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Solicitud no encontrada en el sistema | `MSG-MAS-ANL-001` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-ANL-002` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-ANL-003` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-ANL-004` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud de anulación previamente atendida | `MSG-MAS-ANL-005` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-ANL-006` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-ANL-007` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-ANL-008` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-024` (Unicidad y Control de Quiebres en Carga Masiva):** La atención de anulación exige que la solicitud esté en estado `PENDIENTE` (`1`), asociada a un único Itemplan y sin quiebres presupuestales activos.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad en la tabla de solicitudes y obra.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las bajas de posiciones quedan formalizadas para su consolidación en reportes contables downstream.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Anulación (`/exParMOOCMasAnul`):** Genera la plantilla de 2 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`).
* **Capacidad 2: Validación y Grilla Previa en Memoria (`/upFiPoMoOCMasAnul`):** Inspecciona el archivo, evalúa las solicitudes contra la base de datos y presenta la grilla de verificación.
* **Capacidad 3: Persistencia Atómica de Anulación (`/saPoMoOCMasAnul`):** Marca la solicitud como atendida y actualiza el estado de anulación de la obra sin alterar indebidamente el flujo con estados de obra trunca.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Atención Conforme de Anulación de OC (Happy Path):**
  * **Dado que** existe una solicitud de anulación en estado `PENDIENTE` (`estado = 1`) para un Itemplan activo de Más Despliegue,
  * **Cuando** el analista de GETEC carga el archivo Excel con el código de solicitud y OC correctos y pulsa "PROCESAR",
  * **Entonces** el sistema actualiza la solicitud a `ATENDIDO` (`2`), actualiza en `planobra` el campo `estado_oc_anula_pos = 'ATENDIDO'`, y confirma la operación sin transitar a obra trunca.

* **Escenario 2: Rechazo por Solicitud de Anulación ya Atendida:**
  * **Dado que** una solicitud de anulación ya fue procesada previamente (`estado = 2`),
  * **Cuando** el analista intenta cargarla nuevamente en el lote,
  * **Entonces** la fila se resalta en color rojo `#ffcece` con la observación `"SOLICITUD ATENDIDA"` y es excluida de la transacción.

* **Escenario 3: Rechazo por Solicitud con Quiebre Activo:**
  * **Dado que** la solicitud registra un quiebre presupuestal activo (`flg_presupuesto_oc IN [1, 2, 3]`),
  * **Cuando** se procesa la fila en la consola de anulación masiva,
  * **Entonces** el sistema rechaza la fila con el mensaje `"Tiene una solicitud en quiebre"`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Anulación OC** | `HU-MAS-013` | Atención Masiva en Lote de Anulación de Posiciones de Orden de Compra CAPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-013/` (`Draft`) |

