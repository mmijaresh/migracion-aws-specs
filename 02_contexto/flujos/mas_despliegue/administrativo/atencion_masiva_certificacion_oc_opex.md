---
flow_id: "FLUJO-MAS-ADM-OC-MAS-CERT-OPEX"
name: "Flujo Administrativo: Atención Masiva de Certificación de Orden de Compra OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-015"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-OPEX"
  successor_stories: []
legacy_trace:
  route: "getCertificacionMasivoOpex"
  permission_db_id: 328
  controller: "controllers/cf_certificacion/C_certificacion_solicitud_oc_masivo_opex.php"
  view: "views/vf_certificacion/v_certificacion_solicitud_oc_masivo_opex.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-008"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-003"
---

# Flujo Administrativo: Atención Masiva de Certificación de Orden de Compra OPEX (`/getCertificacionMasivoOpex`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-CERT-OPEX`  
> **Propósito Operativo:** Sub-consola especializada para la importación en lote, validación formal del Código Oficial de Certificación contable de 10 dígitos, atención masiva de solicitudes de Certificación de OC imputadas a gasto operativo (OPEX) y transición definitiva de obras hacia estado CERTIFICADO en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/getCertificacionMasivoOpex` (Permiso DB: `328` - Atención Masiva de Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir al equipo financiero de **GETEC (Gestión Económica / Finanzas)** ingresar de manera masiva y concurrente los Códigos Oficiales de Certificación contable emitidos por SAP ERP para las solicitudes de certificación de obras financiadas bajo la modalidad de gasto operativo (**OPEX**) en Más Despliegue.

A diferencia del flujo CAPEX (inversión de capital), las órdenes OPEX afectan centros de costos (CECO) y líneas presupuestarias de operación y mantenimiento. El flujo garantiza:
1. **Validación Sintáctica y Formal del Código Contable:** El código ingresado debe contener estrictamente 10 dígitos numéricos (`Cobra::isNDigits` y `__validation_codigo_certificacion`). Formatos alfanuméricos o longitudes distintas son rechazados en la grilla preliminar.
2. **Garantía de Sustento de Acta y Firmas Digitales (`RN-MAS-008`):** Solo pueden certificarse solicitudes en estado `PENDIENTE` (`estado = 1`), asegurando que el Acta de Certificación cuenta con el 100% de las firmas digitales aprobadas (`idEstadoFirma = 5`). Si la solicitud se encuentra retenida en espera de firmas (`estado = 5`), la carga batch la rechaza preventivamente.
3. **Ausencia de Quiebres Financieros:** La obra no debe registrar quiebres presupuestales activos (`flg_presupuesto_oc IN [1, 2, 3]`).
4. **Transición Definitiva de la Obra a Certificado:** Al confirmar la transacción atómica, el maestro `planobra` transita al estado `CERTIFICADO` (`idEstadoPlan = 23`), se asocia el código contable de certificación, la marca temporal de certificación y la solicitud queda formalmente en estado `ATENDIDO` (`estado = 2`).
5. **Sincronización de Obras Bolsa (si aplica):** Si la obra es una obra hija de una obra bolsa (`itemplan_bolsa` con `flg_hijo = 1`), el orquestador actualiza la bolsa matriz (`PlanobraBolsa_model`) transitando su estado a Pre-Liquidado (`ID_ESTADO_PRE_LIQUIDADO`) y registrando la traza correspondiente en `itemplan_bolsa_log`.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/getExcelCertificacionMasivoOpex`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 2 col) |
| **2. Carga y Validación Previa en Memoria (`/uploadPOMO`)** | **A / R** | I | I | **R** (Valida 10 Dígitos y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/atencionMasivoSolicitudOcOpexCerti`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Transición del Itemplan a CERTIFICADO (`idEstadoPlan = 23`)** | I | I | I | **R** (Actualiza Obra y Traza en Log) |
| **6. Actualización de Bolsa Matriz (si `flg_hijo = 1`)** | I | I | I | **R** (Sincroniza PlanobraBolsa a Pre-Liquidado) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla OPEX"]
        start_node(["🟢 Inicio: Acceso a /getCertificacionMasivoOpex"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 328?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_certificacion_solicitud_oc_masivo_opex"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/getExcelCertificacionMasivoOpex)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 2 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, Código Certificación (10 dígitos)"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/uploadPOMO)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_empty_sol{"❓ ¿Campo Solicitud presente?"}
        check_empty_sol -- "No" --> mark_no_sol["❌ Error: DEBE INGRESAR CODIGO"]
        check_empty_sol -- "Sí" --> check_empty_cert{"❓ ¿Campo Certificación presente?"}
        check_empty_cert -- "No" --> mark_no_cert["❌ Error: DEBE INGRESAR CODIGO DE CERTIFICACION"]
        check_empty_cert -- "Sí" --> validate_format{"❓ ¿Código es numérico de 10 dígitos?"}
        validate_format -- "No" --> mark_invalid_code["❌ Error: CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"]
        validate_format -- "Sí" --> check_exists{"❓ ¿Solicitud existe en BD (itemplan_solicitud_orden_compra)?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_itemplan{"❓ ¿Tiene Itemplan asociado?"}
        check_itemplan -- "No" --> mark_no_ip["❌ Error: SOLICITUD NO RECONOCIDA | IP No encontrado"]
        check_itemplan -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_estado_sol{"❓ ¿estado = 1 (PENDIENTE) y cant = 1?"}
        check_estado_sol -- "No (estado = 5)" --> mark_espera_acta["❌ Error: SOLICITUD EN ESPERA DE ACTA"]
        check_estado_sol -- "No (estado = 2)" --> mark_atendida["❌ Error: SOLICITUD ATENDIDA"]
        check_estado_sol -- "No (estado = 3)" --> mark_cancel["❌ Error: SOLICITUD CANCELADA"]
        check_estado_sol -- "No (cant != 1)" --> mark_cant_err["❌ Error: SOLICITUD CON MAS DE 1 ITEMPLAN / SIN ASOCIAR"]
        check_estado_sol -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_no_sol --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_no_cert --> render_preview
        mark_invalid_code --> render_preview
        mark_not_found --> render_preview
        mark_no_ip --> render_preview
        mark_quiebre --> render_preview
        mark_espera_acta --> render_preview
        mark_atendida --> render_preview
        mark_cancel --> render_preview
        mark_cant_err --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/atencionMasivoSolicitudOcOpexCerti)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOCOpex"]
        execute_batch --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 2, codigo_certificacion, usuario_valida)"]
        update_sol --> update_planobra["📝 Actualizar planobra (idEstadoPlan = 23 CERTIFICADO, codigo_certificacion, fecha_certifica)"]
        update_planobra --> check_bolsa{"❓ ¿flg_hijo = 1 (Obra Bolsa)?"}
        check_bolsa -- "Sí" --> update_bolsa_model["📝 Actualizar PlanobraBolsa_model a Pre-Liquidado y registrar log"]
        check_bolsa -- "No" --> end_success(["🔴 Fin: Lote OPEX Certificado Satisfactoriamente"])
        update_bolsa_model --> end_success
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant UI as Consola Web (/getCertificacionMasivoOpex)
    participant Ctrl as C_certificacion_solicitud_oc_masivo_opex
    participant Model as M_registro_oc_solicitud_masivo_cert
    participant BolsaModel as PlanobraBolsa_model
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial OPEX
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /getExcelCertificacionMasivoOpex
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, CODIGO DE CERTIFICACION)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado (solicitud_oc.xls)
    UI-->>GETEC: 5. Descarga de solicitud_oc.xls (2 columnas)

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar en Memoria
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /uploadPOMO (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Ctrl: 9. Valida campos no vacíos y formato numérico de 10 dígitos (isNDigits)
        Ctrl->>Model: 10. getInfoSolicitudOCCreaByCodigoOpex(codigoSolicitud)
        Model->>DB: 11. Consulta itemplan_solicitud_orden_compra y planobra (tipo_solicitud = 3)
        DB-->>Model: 12. Retorna estado, cant, quiebre y datos de obra
        Model-->>Ctrl: 13. Dataset de solicitud
        Ctrl->>Ctrl: 14. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Ctrl: 15. Valida estado = 1 (PENDIENTE) y cant = 1
    end
    Ctrl-->>UI: 16. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 17. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Transición Definitiva
    GETEC->>UI: 18. Clic en botón "PROCESAR"
    UI->>Ctrl: 19. POST /atencionMasivoSolicitudOcOpexCerti (jsonDataFile)
    Ctrl->>Model: 20. masiveUpdateAtencionCreateSolOCOpex(itemplanList, solicitudesList, bolsaList, bolsaLogList)
    Model->>DB: 21. UPDATE itemplan_solicitud_orden_compra (estado = 2, codigo_certificacion, usuario_valida)
    Model->>DB: 22. UPDATE planobra (idEstadoPlan = 23 CERTIFICADO, codigo_certificacion, fecha_certifica, estado_oc_certi = ATENDIDO)
    alt Si la obra es hija de una obra bolsa (itemplan_bolsa con flg_hijo = 1)
        Model->>BolsaModel: 23. Actualizar bolsa a Pre-Liquidado y registrar traza en itemplan_bolsa_log
        BolsaModel->>DB: 24. UPDATE planobra_bolsa e INSERT itemplan_bolsa_log
    end
    DB-->>Model: 25. Transacción confirmada exitosamente
    Model-->>Ctrl: 26. EXIT_SUCCESS
    Ctrl-->>UI: 27. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 28. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Certificación Masiva OPEX
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/getExcelCertificacionMasivoOpex` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 2 columnas. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote batch. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/uploadPOMO` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Código de Certificación y Observación (OK o mensaje de error en fondo rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/atencionMasivoSolicitudOcOpexCerti`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000999`) | Debe existir en `itemplan_solicitud_orden_compra` en estado `PENDIENTE` (`1`) y corresponder a Certificación OPEX (`tipo_solicitud = 3`). |
| **B (Columna 1)** | `CODIGO DE CERTIFICACION` | Numérico | Exactamente 10 dígitos (ej. `1000123456`) | Código oficial de certificación contable emitido por SAP ERP para liquidación de gasto OPEX. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Celda de código de solicitud vacía | `MSG-MAS-COP-001` | `empty($A)` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "DEBE INGRESAR CODIGO" |
| Celda de código de certificación vacía | `MSG-MAS-COP-002` | `empty($B)` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "DEBE INGRESAR CODIGO DE CERTIFICACION" |
| Código de certificación con formato inválido | `MSG-MAS-COP-003` | `!Cobra::isNDigits($B)` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" |
| Falla en validación formal de certificación | `MSG-MAS-COP-004` | `!$validation_cc['is_valid']` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | Mensaje tipificado retornado por validador |
| Solicitud no encontrada en base de datos | `MSG-MAS-COP-005` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud sin obra vinculada | `MSG-MAS-COP-006` | `empty($infoSol['itemplan'])` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA \| IP No encontrado" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-COP-007` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| Solicitud retenida por falta de firmas de acta | `MSG-MAS-COP-008` | `estado == 5` | INTEGRATEL / GESTIÓN RED | Rechaza la fila en la grilla previa | "SOLICITUD EN ESPERA DE ACTA" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-COP-009` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-COP-010` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud de certificación previamente atendida | `MSG-MAS-COP-011` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-COP-012` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Error al cargar archivo temporal en servidor | `MSG-MAS-COP-013` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-COP-014` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización Obligatoria entre Firmas y Certificación):** Para certificar una obra OPEX en lote se requiere que la solicitud de certificación esté en estado `PENDIENTE` (`1`), lo que garantiza que el acta de certificación cuenta con el 100% de firmas digitales aprobadas (`idEstadoFirma = 5`). Si el acta estuviera retenida en espera de firmas, la solicitud permanece en estado `5` y es rechazada por el sistema.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención masiva de certificación OPEX registra el usuario validador, fecha y hora de certificación, código asignado y traza del cambio a `CERTIFICADO`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles certificaciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** La transición hacia el estado `CERTIFICADO` queda registrada para su consumo por los tableros de control de obra y liquidación financiera.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Certificación OPEX (`/getExcelCertificacionMasivoOpex`):** Genera la plantilla de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`).
* **Capacidad 2: Validación Sintáctica y de Negocio en Memoria (`/uploadPOMO`):** Evalúa la longitud de 10 dígitos, la existencia de la solicitud, la ausencia de quiebres y el estado `PENDIENTE`.
* **Capacidad 3: Persistencia Atómica y Transición a CERTIFICADO (`/atencionMasivoSolicitudOcOpexCerti`):** Imputa el código contable en la solicitud y transita el Itemplan al estado final `CERTIFICADO` (`idEstadoPlan = 23`), sincronizando obras bolsa si aplica.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Certificación Masiva Conforme con Código de 10 Dígitos (Happy Path):**
  * **Dado que** existe una solicitud de certificación OPEX en estado `PENDIENTE` (`estado = 1`) con acta firmada al 100%,
  * **Cuando** el analista de GETEC carga un código de certificación numérico de 10 dígitos (`"1000987654"`) y pulsa "PROCESAR",
  * **Entonces** el sistema transita la solicitud a `ATENDIDO` (`2`), actualiza el Itemplan al estado `CERTIFICADO` (`23`) y registra la fecha de certificación actual.

* **Escenario 2: Rechazo por Código de Certificación de Longitud Distinta a 10 Dígitos:**
  * **Dado que** el analista ingresa un código alfanumérico o de longitud distinta a 10 dígitos (`"98765"`),
  * **Cuando** sube el archivo a la consola masiva,
  * **Entonces** la fila se marca en fondo rojo `#ffcece` con la observación `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"` y no se procesa.

* **Escenario 3: Rechazo por Solicitud en Espera de Firmas Digitales de Acta:**
  * **Dado que** la solicitud de certificación OPEX se encuentra retenida en espera de firmas de acta (`estado = 5`),
  * **Cuando** se procesa la fila en el archivo Excel,
  * **Entonces** el sistema detecta que no cuenta con la suscripción completa y muestra la observación `"SOLICITUD EN ESPERA DE ACTA"`.

* **Escenario 4: Sincronización Automática de Obra Bolsa Matriz:**
  * **Dado que** la obra certificada es una obra hija (`flg_hijo = 1`) asociada a una obra bolsa (`itemplan_bolsa`),
  * **Cuando** se confirma la persistencia del lote de certificación,
  * **Entonces** el sistema actualiza la bolsa matriz a estado `ID_ESTADO_PRE_LIQUIDADO` y genera la traza correspondiente en `itemplan_bolsa_log`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Certificación OPEX** | `HU-MAS-015` | Atención Masiva en Lote de Certificación de Orden de Compra OPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-015/` (`Draft`) |

