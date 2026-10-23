---
flow_id: "FLUJO-MAS-ADM-OC-MAS-DEV-OPEX"
name: "Flujo Administrativo: Atención Masiva de Edición de Orden de Compra OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-018"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-OPEX"
  successor_stories: []
legacy_trace:
  route: "getEdicionMasivoOpex"
  permission_db_id: 328
  controller: "controllers/cf_certificacion/C_edicion_solicitud_oc_masivo_opex.php"
  view: "views/vf_certificacion/v_edicion_solicitud_oc_masivo_opex.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Atención Masiva de Edición de Orden de Compra OPEX (`/getEdicionMasivoOpex`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-DEV-OPEX`  
> **Propósito Operativo:** Sub-consola especializada para la importación en lote, conciliación financiera de adendas de costo operativo SAP, actualización masiva de solicitudes de Edición de Orden de Compra OPEX y sincronización automática del circuito de certificación contable en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/getEdicionMasivoOpex` (Permiso DB: `328` - Atención Masiva de Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir al equipo financiero de **GETEC (Gestión Económica / Finanzas)** procesar de manera masiva y concurrente lotes de solicitudes de Edición de Orden de Compra (adendas de variación de gasto operativo) para obras de Más Despliegue.

A través de esta consola, se sincronizan los nuevos importes económicos de órdenes de compra imputadas a centros de costo operativos (CECO) y partidas OPEX, desencadenando los siguientes efectos transaccionales:
1. **Actualización del Expediente Económico:** Actualiza el campo `costo_sap` en el maestro `planobra` y marca la bandera `estado_oc_dev = 'ATENDIDO'`, asociando el código de la solicitud de edición procesada.
2. **Cierre Formal de la Solicitud:** Transita el registro en `itemplan_solicitud_orden_compra` a estado `ATENDIDO` (`estado = 2`), registrando el usuario validador, fecha de atención y el monto definitivo de Costo SAP.
3. **Desbloqueo y Sincronización del Circuito de Certificación (`RN-MAS-008`):** Si la obra OPEX registraba una solicitud de certificación retenida en espera de edición (`tipo_solicitud = 3 AND estado = 4`), el motor evalúa el estado de las firmas digitales del acta (`idEstadoFirma`):
   - Si las firmas jerárquicas ya están completas (`idEstadoFirma = 5`), la solicitud de certificación transita automáticamente a `PENDIENTE` (`estado = 1`) para su posterior imputación del código contable.
   - Si aún restan firmas digitales por suscribir, la certificación transita a `EN ESPERA DE ACTA` (`estado = 5`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/getExcelEdicionMasivoOpex`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 3 col) |
| **2. Carga y Validación Previa en Memoria (`/procesarEdicionOpexMasivo`)** | **A / R** | I | I | **R** (Valida Reglas y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/atencionEdicionOpexMasivo`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Sincronización de Certificación Vinculada (`RN-MAS-008`)** | I | I | I | **R** (Actualiza Estado 1 ó 5) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla OPEX"]
        start_node(["🟢 Inicio: Acceso a /getEdicionMasivoOpex"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 328?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_edicion_solicitud_oc_masivo_opex"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/getExcelEdicionMasivoOpex)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 3 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, OC, Costo SAP"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/procesarEdicionOpexMasivo)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_empty{"❓ ¿Campos Solicitud, OC y Costo presentes?"}
        check_empty -- "No" --> mark_incomplete["❌ Error: DEBE INGRESAR CODIGO / OC / COSTO"]
        check_empty -- "Sí" --> check_exists{"❓ ¿Solicitud existe en BD (tipo_solicitud = 2)?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_status{"❓ ¿estado = 1 (PENDIENTE) y cant = 1?"}
        check_status -- "No" --> mark_invalid_status["❌ Error: Solicitud Atendida/Cancelada/Sin Itemplan"]
        check_status -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_incomplete --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_not_found --> render_preview
        mark_quiebre --> render_preview
        mark_invalid_status --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/atencionEdicionOpexMasivo)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOCEdit"]
        execute_batch --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, Costo SAP, usuario)"]
        update_sol --> update_planobra["📝 Actualizar planobra (estado_oc_dev = ATENDIDO, Costo SAP)"]
        update_planobra --> check_cert_pending{"❓ ¿Existe solicitud de certificación en estado 4?"}
        check_cert_pending -- "Sí" --> eval_firmas{"❓ ¿idEstadoFirma = 5 (Firmas Completas)?"}
        eval_firmas -- "Sí" --> set_cert_pndte["🔄 Transitar certificación a PENDIENTE (estado = 1)"]
        eval_firmas -- "No" --> set_cert_espera["🔄 Transitar certificación a EN ESPERA DE ACTA (estado = 5)"]
        check_cert_pending -- "No" --> end_success(["🔴 Fin: Lote de Edición OPEX Atendido Satisfactoriamente"])
        set_cert_pndte --> end_success
        set_cert_espera --> end_success
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Web (/getEdicionMasivoOpex)
    participant Ctrl as C_edicion_solicitud_oc_masivo_opex
    participant Model as M_atencion_solicitud_oc_masivo_opex
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /getExcelEdicionMasivoOpex
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, ORDEN COMPRA, COSTO SAP)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de formato_carga_sol_opex_dev.xls (3 columnas)

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /procesarEdicionOpexMasivo (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Ctrl: 9. Valida que los campos no estén vacíos
        Ctrl->>Model: 10. getInfoSolicitudOCCreaByCodigo(codigoSolicitud, 2)
        Model->>DB: 11. Consulta itemplan_solicitud_orden_compra y planobra
        DB-->>Model: 12. Retorna datos de solicitud (tipo_solicitud = 2, estado, quiebre)
        Model-->>Ctrl: 13. Dataset de solicitud OPEX
        Ctrl->>Ctrl: 14. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Ctrl: 15. Valida estado = 1 (PENDIENTE) y cant = 1
    end
    Ctrl-->>UI: 16. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 17. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Sincronización RN-MAS-008
    GETEC->>UI: 18. Clic en botón "PROCESAR"
    UI->>Ctrl: 19. POST /atencionEdicionOpexMasivo (jsonDataFile)
    loop Por cada registro válido
        Ctrl->>Model: 20. getSolCertPndEdicion(codigoSolicitud)
        Model->>DB: 21. Consulta si existe certificación tipo 3 en estado 4 vinculada al Itemplan
        DB-->>Model: 22. Retorna datos de certificación y estado_certi (1 si firmas completas, 5 si faltan)
        Model-->>Ctrl: 23. Dataset de certificación vinculada
    end
    Ctrl->>Model: 24. masiveUpdateAtencionCreateSolOCEdit(itemplanList, solicitudesList, solCertis)
    Model->>DB: 25. UPDATE itemplan_solicitud_orden_compra (estado = 2, costo_sap, usuario_valida)
    Model->>DB: 26. UPDATE planobra (estado_oc_dev = ATENDIDO, costo_sap, solicitud_oc_dev)
    opt Si existía certificación vinculada en espera de edición
        Model->>DB: 27. UPDATE itemplan_solicitud_orden_compra cert (estado = estado_certi)
    end
    DB-->>Model: 28. Transacción completada con éxito
    Model-->>Ctrl: 29. EXIT_SUCCESS
    Ctrl-->>UI: 30. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 31. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Edición Masiva OPEX
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/getExcelEdicionMasivoOpex` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 3 columnas. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/procesarEdicionOpexMasivo` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Orden de Compra, Costo SAP y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/atencionEdicionOpexMasivo`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000444`) | Debe existir en `itemplan_solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Edición (`tipo_solicitud = 2`). |
| **B (Columna 1)** | `ORDEN COMPRA` | Numérico / String | 10 a 12 dígitos | Número de OC registrado previamente en la obra. |
| **C (Columna 2)** | `COSTO SAP` | Decimal | `12,2` (ej. `14250.00`) | Nuevo monto contractual de la OC conciliado con SAP ERP en el CECO operativo. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Celda de código de solicitud vacía | `MSG-MAS-OPX-DEV-001` | `empty($A)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR CODIGO" |
| Celda de orden de compra vacía | `MSG-MAS-OPX-DEV-002` | `empty($B)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR LA OC" |
| Celda de costo SAP vacía | `MSG-MAS-OPX-DEV-003` | `empty($C)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "DEBE INGRESAR EL COSTO SAP" |
| Solicitud no encontrada en el sistema | `MSG-MAS-OPX-DEV-004` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud sin Itemplan vinculado | `MSG-MAS-OPX-DEV-005` | `empty($infoSol['itemplan'])` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA \| IP No encontrado" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-OPX-DEV-006` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-OPX-DEV-007` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-OPX-DEV-008` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud de edición previamente atendida | `MSG-MAS-OPX-DEV-009` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-OPX-DEV-010` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-OPX-DEV-011` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-OPX-DEV-012` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Toda variación económica que afecte el monto de la orden de compra operativa original requiere una solicitud de edición aprobada antes de modificar el costo en el maestro de obra.
* **`RN-MAS-008` (Sincronización Obligatoria entre Edición de OC y Firmas para Certificar):** Cuando una obra cuenta con una solicitud de certificación contable retenida por adenda en trámite (`tipo_solicitud = 3 AND estado = 4`), la atención de la edición desbloquea la certificación: si el acta cuenta con todas sus firmas digitales (`idEstadoFirma = 5`), transita a `PENDIENTE` (`1`); en caso contrario, transita a `EN ESPERA DE ACTA` (`5`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los costos actualizados.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización de costos conciliados disponible para tableros de control y liquidación presupuestaria OPEX.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Edición OPEX (`/getExcelEdicionMasivoOpex`):** Genera la plantilla de 3 columnas (`CODIGO SOLICITUD`, `ORDEN COMPRA`, `COSTO SAP`).
* **Capacidad 2: Validación y Grilla Previa en Memoria (`/procesarEdicionOpexMasivo`):** Analiza el archivo batch, valida estados, ausencia de quiebres y campos obligatorios, y presenta la pre-visualización operativa.
* **Capacidad 3: Persistencia de Edición y Actualización de Maestro (`/atencionEdicionOpexMasivo`):** Actualiza el costo SAP en la solicitud y en la obra, registrando auditoría con `idUsuario`.
* **Capacidad 4: Sincronización Automática de Certificación Retenida (`RN-MAS-008`):** Desbloquea solicitudes de certificación en espera de adenda y las transita a `PENDIENTE` (`1`) o `EN ESPERA DE ACTA` (`5`) según el estado de las firmas digitales del acta.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Atención Conforme de Edición OPEX con Desbloqueo de Certificación Completa (Happy Path):**
  * **Dado que** existe una solicitud de edición OPEX en estado `PENDIENTE` (`estado = 1`),
  * **Y que** el Itemplan tiene asociada una solicitud de certificación retenida en estado `EN ESPERA DE EDICION` (`estado = 4`) con acta suscrita al 100% (`idEstadoFirma = 5`),
  * **Cuando** el analista de GETEC procesa el archivo mediante `/atencionEdicionOpexMasivo`,
  * **Entonces** el sistema actualiza la edición a `ATENDIDO` (`2`), actualiza el costo en `planobra`, y transita la certificación automáticamente a `PENDIENTE` (`1`) lista para recibir su código contable.

* **Escenario 2: Atención de Edición OPEX con Certificación Pendiente de Firmas:**
  * **Dado que** la solicitud de edición se encuentra en estado `PENDIENTE`,
  * **Y que** la solicitud de certificación asociada se encuentra en estado `4`, pero aún carece de firmas jerárquicas completas (`idEstadoFirma != 5`),
  * **Cuando** se procesa la edición masiva,
  * **Entonces** la solicitud de edición pasa a `ATENDIDO` (`2`) y la certificación se transita al estado `EN ESPERA DE ACTA` (`estado = 5`).

* **Escenario 3: Rechazo por Solicitud con Quiebre Activo:**
  * **Dado que** una solicitud de edición registra bandera de quiebre presupuestal (`flg_presupuesto_oc = 2`),
  * **Cuando** el analista sube el archivo Excel,
  * **Entonces** la fila se resalta en color rojo `#ffcece` con la observación `"Tiene una solicitud en quiebre"` y no se incluye en el lote a persistir.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Edición OC OPEX** | `HU-MAS-018` | Atención Masiva en Lote de Edición de Orden de Compra OPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-018/` (`Draft`) |

