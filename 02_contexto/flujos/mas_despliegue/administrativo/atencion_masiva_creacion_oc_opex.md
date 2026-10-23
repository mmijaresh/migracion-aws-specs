---
flow_id: "FLUJO-MAS-ADM-OC-MAS-CRE-OPEX"
name: "Flujo Administrativo: Atención Masiva de Creación de Orden de Compra OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-016"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-OPEX"
  successor_stories: []
legacy_trace:
  route: "getAtencionMasivoOpex"
  permission_db_id: 328
  controller: "controllers/cf_certificacion/C_atencion_solicitud_oc_masivo_opex.php"
  view: "views/vf_certificacion/v_atencion_solicitud_oc_masivo_opex.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-010"
  - "RN-MAS-016"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Atención Masiva de Creación de Orden de Compra OPEX (`/getAtencionMasivoOpex`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-CRE-OPEX`  
> **Propósito Operativo:** Sub-consola especializada para la importación en lote, validación financiera de OCs de 10 dígitos, imputación presupuestaria sobre cuentas de gasto operativo (OPEX/CECO) y atención masiva de solicitudes de Creación de Orden de Compra en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/getAtencionMasivoOpex` (Permiso DB: `328` - Atención Masiva de Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir a los analistas financieros de **GETEC (Gestión Económica / Finanzas)** procesar de manera masiva y concurrente lotes de solicitudes de Creación de Orden de Compra (OC) emitidas bajo financiamiento de gasto operativo (**OPEX**) para proyectos de Más Despliegue.

A diferencia del flujo de capital (CAPEX), las obras OPEX impactan centros de costo operativos (CECO) y líneas presupuestales específicas de mantenimiento o servicios auxiliares. El módulo garantiza:
1. **Verificación de Existencia y Estado:** La solicitud debe existir en `itemplan_solicitud_orden_compra` con `tipo_solicitud = 1` (Creación), encontrarse estrictamente en estado `PENDIENTE` (`estado = 1`) y vinculada a un único Itemplan (`cant = 1`).
2. **Validación Estricta de Orden de Compra:** El número de OC reportado por SAP debe ser exactamente numérico de 10 dígitos (`strlen == 10 && is_numeric`), no estar duplicado dentro del mismo lote de carga ni estar previamente asignado a otro Itemplan en la base de datos (`RN-MAS-024`).
3. **Control de Quiebres Presupuestales (`RN-MAS-024`):** Bloquear la atención de cualquier solicitud que registre bandera de quiebre activo (`flg_presupuesto_oc IN [1, 2, 3]`).
4. **Imputación Contable y Transición Operativa:** Al persistir el lote, el Itemplan transita automáticamente a `EN OBRA` (`idEstadoPlan = 3`), se asocia la Cesta, OC y Costo SAP en `planobra`, se aprueban las PTRs de planta interna si corresponde y se notifican los servicios de Sites Inventory cuando aplique desmontaje de equipos o baja de sitio.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/getExcelMasivoSolOpex`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 4 col) |
| **2. Carga y Validación Previa en Memoria (`/procesarSolOpexMasivo`)** | **A / R** | I | I | **R** (Valida Reglas y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/atencionMasivoSolicitudOcOpex`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Notificación de Eventos (Sites Inventory)** | I | I | I | **R** (Ejecuta Webhook / API HTTP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla OPEX"]
        start_node(["🟢 Inicio: Acceso a /getAtencionMasivoOpex"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 328?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_atencion_solicitud_oc_masivo_opex"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/getExcelMasivoSolOpex)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 4 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, Cesta, OC (10 dígitos), Costo SAP"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/procesarSolOpexMasivo)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_empty{"❓ ¿Campos Solicitud, OC y Costo presentes?"}
        check_empty -- "No" --> mark_incomplete["❌ Error: DEBE INGRESAR CODIGO / OC / COSTO"]
        check_empty -- "Sí" --> check_exists{"❓ ¿Solicitud existe en BD (tipo_solicitud = 1)?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_oc_format{"❓ ¿OC tiene 10 dígitos numéricos?"}
        check_oc_format -- "No" --> mark_invalid_oc["❌ Error: LA OC DEBE TENER 10 DIGITOS NUMERICOS"]
        check_oc_format -- "Sí" --> check_batch_dup{"❓ ¿OC repetida en el mismo archivo?"}
        check_batch_dup -- "Sí" --> mark_batch_dup["❌ Error: ORDEN DE COMPRA REPETIDA!!"]
        check_batch_dup -- "No" --> check_db_dup{"❓ ¿OC ya existe en otro Itemplan en BD?"}
        check_db_dup -- "Sí" --> mark_db_dup["❌ Error: LA OC YA SE ENCUENTRA EN UN ITEMPLAN"]
        check_db_dup -- "No" --> check_status{"❓ ¿estado = 1 (PENDIENTE) y cant = 1?"}
        check_status -- "No" --> mark_invalid_status["❌ Error: Solicitud Atendida/Cancelada/Sin Itemplan"]
        check_status -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_incomplete --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_not_found --> render_preview
        mark_quiebre --> render_preview
        mark_invalid_oc --> render_preview
        mark_batch_dup --> render_preview
        mark_db_dup --> render_preview
        mark_invalid_status --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/atencionMasivoSolicitudOcOpex)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, OC, Cesta, Costo SAP)"]
        update_sol --> update_planobra["📝 Actualizar planobra (estado_sol_oc = ATENDIDO, OC, Cesta, idEstadoPlan = EN OBRA)"]
        update_planobra --> trigger_sites_inv["🚀 Notificar eventos a Sites Inventory (si aplica)"]
        trigger_sites_inv --> end_success(["🔴 Fin: Lote OPEX Atendido Satisfactoriamente"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getAtencionMasivoOpex)
    participant Ctrl as C_atencion_solicitud_oc_masivo_opex
    participant Model as M_atencion_solicitud_oc_masivo_opex
    participant DB as Base de Datos (PostgreSQL / Aurora)
    participant SitesInv as Sites Inventory (API HTTP)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial OPEX
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /getExcelMasivoSolOpex
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, CESTA, ORDEN COMPRA, COSTO SAP)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de formato_carga_sol_opex.xls

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /procesarSolOpexMasivo (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Ctrl: 9. Valida campos obligatorios y formato de OC (10 dígitos numéricos)
        Ctrl->>Model: 10. getInfoSolicitudOCCreaByCodigo(codigoSolicitud, 1)
        Model->>DB: 11. Consulta itemplan_solicitud_orden_compra y planobra
        DB-->>Model: 12. Retorna datos de solicitud (tipo_solicitud = 1, estado, quiebre)
        Model-->>Ctrl: 13. Dataset de solicitud OPEX
        Ctrl->>Ctrl: 14. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Ctrl: 15. Valida no duplicidad en lote ($arrayOC)
        Ctrl->>Model: 16. existeItemplanConOC(ordenCompra)
        Model->>DB: 17. Valida unicidad en maestro de obras
        DB-->>Model: 18. Retorna conteo de coincidencias
        Model-->>Ctrl: 19. Resultado de unicidad
    end
    Ctrl-->>UI: 20. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 21. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Persistencia Atómica
    GETEC->>UI: 22. Clic en botón "PROCESAR"
    UI->>Ctrl: 23. POST /atencionMasivoSolicitudOcOpex (jsonDataFile)
    Ctrl->>Model: 24. masiveUpdateAtencionCreateSolOC(itemplanList, solicitudesList, preDisenos, ptrsPI)
    Model->>DB: 25. UPDATE itemplan_solicitud_orden_compra (estado = 2, cesta, orden_compra, costo_sap, usuario_valida)
    Model->>DB: 26. UPDATE planobra (idEstadoPlan = 3, estado_sol_oc = ATENDIDO, orden_compra, cesta, costo_sap)
    DB-->>Model: 27. Transacción completada con éxito
    Model-->>Ctrl: 28. EXIT_SUCCESS
    opt Notificación a Sites Inventory (si tiene código desmontaje o baja)
        Ctrl->>SitesInv: 29. POST /API_CODIGO_DESMONTAJE o /API_MOVEMENT_SOL_BAJASITIO
        SitesInv-->>Ctrl: 30. HTTP 200 OK
    end
    Ctrl-->>UI: 31. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 32. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Creación Masiva OPEX
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/getExcelMasivoSolOpex` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 4 columnas. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/procesarSolOpexMasivo` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Cesta, Orden de Compra, Costo SAP y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/atencionMasivoSolicitudOcOpex`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000111`) | Debe existir en `itemplan_solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Creación (`tipo_solicitud = 1`). |
| **B (Columna 1)** | `CESTA` | Alfanumérico | Hasta 20 caracteres | Código de Cesta presupuestal asignado en SAP ERP. |
| **C (Columna 2)** | `ORDEN COMPRA` | Numérico | Exactamente 10 dígitos | Número de OC emitido en SAP. Debe ser numérico, no repetirse en el archivo y no existir en otro Itemplan (`RN-MAS-024`). |
| **D (Columna 3)** | `COSTO SAP` | Decimal | `12,2` (ej. `9800.00`) | Monto total de la OC imputado contra centros de costo operativos (CECO). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Celda de código de solicitud vacía | `MSG-MAS-OPX-001` | `empty($A)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR CODIGO" |
| Celda de orden de compra vacía | `MSG-MAS-OPX-002` | `empty($C)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR LA OC" |
| Celda de costo SAP vacía | `MSG-MAS-OPX-003` | `empty($D)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR EL COSTO SAP" |
| Solicitud no encontrada en el sistema | `MSG-MAS-OPX-004` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud sin Itemplan vinculado | `MSG-MAS-OPX-005` | `empty($infoSol['itemplan'])` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA \| IP No encontrado" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-OPX-006` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| OC con longitud diferente a 10 dígitos | `MSG-MAS-OPX-007` | `strlen($C) != 10` | FINANZAS / GETEC | Rechaza la fila en la grilla previa | "LA OC DEBE TENER 10 DÍGITOS" |
| OC con caracteres no numéricos | `MSG-MAS-OPX-008` | `!is_numeric($C)` | FINANZAS / GETEC | Rechaza la fila en la grilla previa | "LA OC DEBE SER NUMERICA" |
| OC duplicada dentro del mismo archivo Excel | `MSG-MAS-OPX-009` | `in_array($C, $arrayOC)` | FINANZAS / GETEC | Rechaza la fila en la grilla previa | "ORDEN DE COMPRA REPETIDA!!" |
| OC ya registrada en otro Itemplan en BD | `MSG-MAS-OPX-010` | `existeItemplanConOC() > 0` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" |
| Solicitud previamente atendida | `MSG-MAS-OPX-011` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-OPX-012` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-OPX-013` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-OPX-014` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Toda carga batch de creación exige estrictamente los cuatro atributos de sincronización con SAP ERP: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`.
* **`RN-MAS-010` (Tratamiento Presupuestario de Líneas OPEX y CECO):** Las órdenes de compra OPEX imputan fondos a bolsas presupuestales de gasto operativo y centros de costo de mantenimiento.
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Carga Masiva):** La atención exige que la OC sea estrictamente única (10 dígitos numéricos), que la solicitud esté en estado `PENDIENTE` y que la obra no registre quiebres presupuestales activos. Al atenderse, el Itemplan transita automáticamente a `EN OBRA` (`idEstadoPlan = 3`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los cambios de estado del Itemplan.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización asíncrona con Sites Inventory para actualizar el estado operativo de los elementos de red en desmontaje o baja de sitio al transitar la obra a `EN OBRA`.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla Oficial OPEX (`/getExcelMasivoSolOpex`):** Genera y descarga el archivo Excel con las 4 cabeceras requeridas.
* **Capacidad 2: Validación Sintáctica y de Negocio en Memoria (`/procesarSolOpexMasivo`):** Inspecciona el archivo, evalúa las reglas de 10 dígitos, no duplicidad en lote y en BD, ausencia de quiebres y estado `PENDIENTE`.
* **Capacidad 3: Persistencia Atómica y Transición a En Obra (`/atencionMasivoSolicitudOcOpex`):** Actualiza `itemplan_solicitud_orden_compra` a `ATENDIDO` (`2`), actualiza `planobra` a `EN OBRA` (`3`) y registra auditoría.
* **Capacidad 4: Notificación Asíncrona a Sites Inventory:** Notifica los servicios externos de Sites Inventory cuando la obra involucra desmontaje o baja de sitio al transitar a `EN OBRA`.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Atención Conforme de Creación Masiva OPEX (Happy Path):**
  * **Dado que** el analista de GETEC cuenta con una solicitud OPEX en estado `PENDIENTE` (`tipo_solicitud = 1`),
  * **Cuando** carga un archivo Excel con una OC numérica de 10 dígitos (`"4500987654"`) no duplicada y pulsa "PROCESAR",
  * **Entonces** el sistema transita la solicitud a `ATENDIDO` (`2`), transita el Itemplan a `EN OBRA` (`3`) y registra la auditoría con `idUsuario`.

* **Escenario 2: Rechazo por OC con Longitud Distinta a 10 Dígitos:**
  * **Dado que** el analista ingresa una OC con 8 dígitos (`"45001234"`),
  * **Cuando** sube el archivo a la sub-consola OPEX,
  * **Entonces** el sistema resalta la fila en rojo `#ffcece` con la observación `"LA OC DEBE TENER 10 DÍGITOS"` y la excluye del lote a persistir.

* **Escenario 3: Rechazo por OC Duplicada en el Mismo Lote de Carga:**
  * **Dado que** dos filas distintas del archivo Excel contienen el mismo número de OC (`"4500112233"`),
  * **Cuando** se valida el archivo en memoria,
  * **Entonces** la segunda fila se marca en rojo `#ffcece` con la observación `"ORDEN DE COMPRA REPETIDA!!"` impidiendo su doble asignación.

* **Escenario 4: Rechazo por Solicitud con Quiebre Activo:**
  * **Dado que** una solicitud registra bandera de quiebre activo (`flg_presupuesto_oc = 1`),
  * **Cuando** se procesa la fila en la consola de creación masiva OPEX,
  * **Entonces** el sistema rechaza la fila con el mensaje `"Tiene una solicitud en quiebre"`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Creación OC OPEX** | `HU-MAS-016` | Atención Masiva en Lote de Creación de Orden de Compra OPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-016/` (`Draft`) |

