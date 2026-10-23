---
flow_id: "FLUJO-MAS-ADM-OC-MAS-CRE"
name: "Flujo Administrativo: Atención Masiva de Creación de Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-010"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-CAPEX"
  successor_stories: []
legacy_trace:
  route: "upMasiOc"
  permission_db_id: 301
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-016"
  - "RN-MAS-023"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Atención Masiva de Creación de Orden de Compra CAPEX (`/upMasiOc`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-CRE`  
> **Propósito Operativo:** Sub-consola especializada para la importación en lote, validación financiera de tolerancia contable, verificación de unicidad de OC y atención masiva de solicitudes de Creación de Orden de Compra financiadas con presupuesto de capital (CAPEX) en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/upMasiOc` (Permiso DB: `301` - Atención Masiva de Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir a los analistas financieros de **GETEC (Gestión Económica / Finanzas)** procesar de manera masiva y concurrente lotes de solicitudes de Creación de Orden de Compra (OC) emitidas en SAP ERP para obras de Más Despliegue.

El proceso asegura que cada posición de compra importada mediante archivo Excel cumpla con las siguientes condiciones antes de impactar el maestro de obras:
1. **Verificación de Existencia y Estado:** La solicitud debe existir en el sistema y encontrarse estrictamente en estado `PENDIENTE` (`estado = 1`), asociada a un único Itemplan (`cant = 1`).
2. **Validación de Tolerancia Contable (`RN-MAS-023`):** La diferencia absoluta entre el costo unitario de mano de obra registrado en la web y el costo reportado por SAP no debe exceder la tolerancia permitida de S/ 1.00 en moneda nacional (`PEN`). Para solicitudes pactadas en dólares americanos (`USD`), dicha validación queda exenta por fluctuación cambiaria.
3. **Control de Quiebres Presupuestales (`RN-MAS-024`):** Ninguna solicitud con quiebre financiero activo (`flg_presupuesto_oc IN [1, 2, 3]`) puede ser atendida en lote.
4. **Garantía de Unicidad de OC (`RN-MAS-024`):** El número de Orden de Compra no debe estar asignado previamente a ningún otro Itemplan en el maestro de obras.
5. **Transición Operativa del Itemplan:** Al procesar la atención, el Itemplan transita automáticamente a `EN OBRA` (`idEstadoPlan = 3`), se aprueban las PTRs de planta interna si corresponde y se notifican los servicios externos de Sites Inventory cuando aplique desmontaje o baja de sitio.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/exParMOOCMas`)** | **A / R** | I | I | **S** (Genera Archivo .xls) |
| **2. Carga y Validación Previa en Memoria (`/upFiPoMoOCMas`)** | **A / R** | I | I | **R** (Valida Reglas y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/saPoMoOCMas`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Disparo de Integraciones (Sites Inventory)** | I | I | I | **R** (Ejecuta Webhook / API HTTP) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla"]
        start_node(["🟢 Inicio: Acceso a /upMasiOc"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 301?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_registro_oc_solicitud_masivo"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/exParMOOCMas)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 4 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, Cesta, OC, Costo SAP"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/upFiPoMoOCMas)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_exists{"❓ ¿Solicitud existe en BD?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_moneda{"❓ ¿Moneda es USD?"}
        check_moneda -- "Sí" --> skip_costo["✅ Exención de tolerancia (costo_resta = null)"]
        check_moneda -- "No" --> eval_costo["⚙️ Calcular costo_resta = |costo_unitario - Costo SAP|"]
        skip_costo --> check_estado{"❓ ¿estado = 1, cant = 1 y costo_resta <= 1.00?"}
        eval_costo --> check_estado
        check_estado -- "No" --> mark_invalid_status["❌ Error: Diferencia > S/ 1.00 o Estado Inválido"]
        check_estado -- "Sí" --> check_unique_oc{"❓ ¿OC ya existe en otro Itemplan?"}
        check_unique_oc -- "Sí" --> mark_dup_oc["❌ Error: LA OC YA SE ENCUENTRA EN UN ITEMPLAN"]
        check_unique_oc -- "No" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_not_found --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_quiebre --> render_preview
        mark_invalid_status --> render_preview
        mark_dup_oc --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/saPoMoOCMas)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, OC, Cesta, Costo SAP)"]
        update_sol --> update_planobra["📝 Actualizar planobra (estado_sol_oc = ATENDIDO, OC, Cesta, idEstadoPlan = EN OBRA)"]
        update_planobra --> trigger_integrations["🚀 Notificar eventos a Sites Inventory"]
        trigger_integrations --> end_success(["🔴 Fin: Lote Atendido Satisfactoriamente"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant UI as Consola Web (/upMasiOc)
    participant Ctrl as C_registro_oc_solicitud_masivo
    participant Model as M_registro_oc_solicitud_masivo
    participant DB as Base de Datos (PostgreSQL / Aurora)
    participant SitesInv as Sites Inventory (API HTTP)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /exParMOOCMas
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, CESTA, ORDEN COMPRA, COSTO SAP)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de solicitud_oc.xls

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /upFiPoMoOCMas (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Model: 9. getInfoSolicitudOCCreaByCodigo(codigoSolicitud)
        Model->>DB: 10. Consulta solicitud_orden_compra y planobra
        DB-->>Model: 11. Retorna datos de solicitud (costo, estado, quiebre, moneda)
        Model-->>Ctrl: 12. Dataset de solicitud
        Ctrl->>Ctrl: 13. Aplica RN-MAS-023 (Tolerancia <= 1.00 PEN o exención USD)
        Ctrl->>Ctrl: 14. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Model: 15. existeItemplanConOC(ordenCompra)
        Model->>DB: 16. Valida unicidad de OC
        DB-->>Model: 17. Retorna conteo de coincidencias
        Model-->>Ctrl: 18. Resultado de unicidad
    end
    Ctrl-->>UI: 19. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 20. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Persistencia
    GETEC->>UI: 21. Clic en botón "PROCESAR"
    UI->>Ctrl: 22. POST /saPoMoOCMas (jsonDataFile)
    Ctrl->>Model: 23. masiveUpdateAtencionCreateSolOC(itemplanList, solicitudesList, preDisenos, ptrsPI)
    Model->>DB: 24. UPDATE solicitud_orden_compra (estado = 2, cesta, oc, costo_sap, usuario_valida)
    Model->>DB: 25. UPDATE planobra (idEstadoPlan = 3, estado_sol_oc = ATENDIDO, oc, cesta)
    DB-->>Model: 26. Transacción completada con éxito
    Model-->>Ctrl: 27. EXIT_SUCCESS
    opt Notificación a Sites Inventory (si tiene código desmontaje/baja)
        Ctrl->>SitesInv: 28. POST /API_CODIGO_DESMONTAJE o /API_MOVEMENT_SOL_BAJASITIO
        SitesInv-->>Ctrl: 29. HTTP 200 OK
    end
    Ctrl-->>UI: 30. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 31. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Carga Masiva
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/exParMOOCMas` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls`. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/upFiPoMoOCMas` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Cesta, OC, Costo SAP y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/saPoMoOCMas`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000123`) | Debe existir en `solicitud_orden_compra` en estado `PENDIENTE` (`1`). |
| **B (Columna 1)** | `CESTA` | Alfanumérico | Hasta 20 caracteres | Código de Cesta presupuestal asignado en SAP ERP. |
| **C (Columna 2)** | `ORDEN COMPRA` | Numérico / String | 10 a 12 dígitos | Número de OC emitido en SAP. No debe existir en ningún otro Itemplan (`RN-MAS-024`). |
| **D (Columna 3)** | `COSTO SAP` | Decimal | `12,2` (ej. `12500.50`) | Monto total de la OC. Se valida tolerancia $\le 1.00$ PEN respecto al costo de la web (`RN-MAS-023`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Solicitud no encontrada en el sistema | `MSG-MAS-CRE-001` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-CRE-002` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| Discrepancia de costo superior a S/ 1.00 | `MSG-MAS-CRE-003` | `costo_resta > 1` | FINANZAS / GETEC | Rechaza la fila en la grilla previa | "LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO" |
| Orden de Compra duplicada en otro Itemplan | `MSG-MAS-CRE-004` | `existeItemplanConOC() > 0` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "LA OC YA SE ENCUENTRA EN UN ITEMPLAN" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-CRE-005` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-CRE-006` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud previamente atendida | `MSG-MAS-CRE-007` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-CRE-008` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-CRE-009` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-CRE-010` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Todo registro procesado en creación masiva debe aportar los cuatro datos clave: `CODIGO SOLICITUD`, `CESTA`, `ORDEN COMPRA` y `COSTO SAP`.
* **`RN-MAS-016` (Forzado Invariable de Posición de Ítem: PO = 1):** La atención masiva de creación fija invariable la posición en el valor ordinal `1` para el maestro de obra.
* **`RN-MAS-023` (Tolerancia de Costos y Exención de Moneda Extranjera):** La diferencia absoluta entre el costo registrado en web y el costo reportado por SAP no debe superar la tolerancia de S/ 1.00 ($|\text{Costo Web} - \text{Costo SAP}| \le 1.00$ PEN). Las solicitudes expresadas en dólares (`USD`) quedan automáticamente exentas de este control.
* **`RN-MAS-024` (Unicidad de OC y Control de Quiebres en Carga Masiva):** La atención exige que la OC sea estrictamente única, que la solicitud esté en estado `PENDIENTE` y que la obra no registre quiebres presupuestales activos. Al atenderse, el Itemplan transita automáticamente a `EN OBRA` (`idEstadoPlan = 3`).
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva registra usuario validador, fecha y hora de atención, y trazabilidad de los cambios de estado del Itemplan.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles atenciones concurrentes.
* **`RN-GLO-003` (Hitos Documentales y Notificaciones de Integración):** Sincronización asíncrona con Sites Inventory para actualizar el estado operativo de los elementos de red en desmontaje o baja de sitio al transitar la obra a `EN OBRA`.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla Oficial Excel (`/exParMOOCMas`):** Permite obtener un archivo con formato preconfigurado conteniendo las cuatro cabeceras requeridas.
* **Capacidad 2: Carga y Validación Preliminar en Memoria (`/upFiPoMoOCMas`):** Analiza el archivo, valida cada fila contra las reglas `RN-MAS-023` y `RN-MAS-024`, y genera una grilla de pre-visualización discriminando registros válidos y filas con error.
* **Capacidad 3: Persistencia Atómica y Transición a En Obra (`/saPoMoOCMas`):** Impacta en base de datos la atención de las solicitudes válidas, actualiza el Itemplan a `EN OBRA` (`3`) y registra auditoría transaccional.
* **Capacidad 4: Notificación Asíncrona a Sites Inventory:** Notifica los servicios externos de Sites Inventory cuando la obra involucra desmontaje de equipos o baja de sitio al transitar a `EN OBRA`.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Atención Conforme de Solicitud en Moneda Nacional (Happy Path):**
  * **Dado que** el analista de GETEC cuenta con una solicitud de creación en estado `PENDIENTE` con costo web de S/ 5,000.00,
  * **Cuando** carga un archivo Excel con Costo SAP de S/ 5,000.80 y una OC que no existe en el sistema,
  * **Entonces** el sistema valida la diferencia ($\le \text{S/ } 1.00$), marca la fila como `OK`, y al presionar "PROCESAR", actualiza la solicitud a `ATENDIDO` (`2`) y el Itemplan a `EN OBRA` (`3`).

* **Escenario 2: Exención de Tolerancia de Costo para Solicitudes en USD:**
  * **Dado que** una solicitud de creación está formulada en moneda extranjera (`tipo_moneda = 'USD'`) con costo web de $ 1,200.00,
  * **Cuando** el analista carga un Costo SAP de $ 1,250.00 (diferencia de $ 50.00),
  * **Entonces** el sistema aplica la exención por tipo de cambio (`RN-MAS-023`), marca la fila como `OK` y permite su atención exitosa.

* **Escenario 3: Rechazo de Fila por Discrepancia Superior a la Tolerancia:**
  * **Dado que** una solicitud en moneda nacional tiene un costo web de S/ 2,000.00,
  * **Cuando** el analista carga un Costo SAP de S/ 2,005.00 (diferencia de S/ 5.00 > S/ 1.00),
  * **Entonces** el sistema resalta la fila en color rojo `#ffcece` con la observación `"LA DIFERENCIA DEL COSTO SAP SUPERA A 1 AL DE LA WEB PO"` y la excluye del lote a procesar.

* **Escenario 4: Rechazo por Orden de Compra Duplicada en otro Itemplan:**
  * **Dado que** el número de OC `'4500123456'` ya se encuentra asignado a un Itemplan activo en la base de datos,
  * **Cuando** el analista intenta cargar dicha OC para una nueva solicitud,
  * **Entonces** el sistema detecta la duplicidad mediante `existeItemplanConOC()` y muestra la observación `"LA OC YA SE ENCUENTRA EN UN ITEMPLAN"`.

* **Escenario 5: Rechazo por Quiebre Presupuestal Activo:**
  * **Dado que** una solicitud registra bandera de quiebre activo (`flg_presupuesto_oc = 1`),
  * **Cuando** se procesa la fila en el archivo Excel,
  * **Entonces** el sistema rechaza la fila con el mensaje `"Tiene una solicitud en quiebre"`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Creación OC** | `HU-MAS-010` | Atención Masiva de Solicitudes de Creación de Orden de Compra CAPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-010/` (`Draft`) |

