---
flow_id: "FLUJO-MAS-ADM-OC-MAS-CERT"
name: "Flujo Administrativo: Atención Masiva de Certificación de Orden de Compra CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-014"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-CAPEX"
  successor_stories: []
legacy_trace:
  route: "upMasiOcCert"
  permission_db_id: 301
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo_cert.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo_cert.php"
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

# Flujo Administrativo: Atención Masiva de Certificación de Orden de Compra CAPEX (`/upMasiOcCert`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-CERT`  
> **Propósito Operativo:** Sub-consola especializada para la importación en lote, validación formal del Código Oficial de Certificación contable de 10 dígitos, atención masiva de solicitudes de Certificación de OC y transición de obras a estado CERTIFICADO en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/upMasiOcCert` (Permiso DB: `301` - Atención Masiva de Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir al equipo financiero de **GETEC (Gestión Económica / Finanzas)** ingresar de manera masiva y concurrente los Códigos Oficiales de Certificación contable emitidos por SAP ERP para las solicitudes de certificación de Más Despliegue.

El flujo gobierna la etapa de cierre económico del ciclo de vida de la obra, garantizando:
1. **Validación Sintáctica y Formal del Código Contable:** El código ingresado debe contener estrictamente 10 dígitos numéricos (`Cobra::isNDigits` y `__validation_codigo_certificacion`). Cualquier formato con caracteres alfabéticos o longitud distinta es rechazado de inmediato.
2. **Garantía de Sustento de Acta y Firmas Digitales (`RN-MAS-008`):** Solo pueden certificarse solicitudes en estado `PENDIENTE` (`estado = 1`), lo cual certifica que el Acta de Certificación cuenta con el 100% de las firmas digitales aprobadas (`idEstadoFirma = 5`). Si la solicitud se encuentra en espera de firmas (`estado = 5`), la carga la rechaza preventivamente.
3. **Ausencia de Quiebres Financieros:** La obra no debe registrar quiebres activos (`flg_presupuesto_oc IN [1, 2, 3]`).
4. **Transición Definitiva de la Obra a Certificado:** Al persistir el lote, el maestro `planobra` transita al estado final `CERTIFICADO` (`idEstadoPlan = 23`), se asocia el código contable de certificación, la marca de tiempo de certificación y la solicitud queda formalmente en estado `ATENDIDO` (`estado = 2`).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/exParMOOCMasCert`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 2 col) |
| **2. Carga y Validación Previa en Memoria (`/upFiPoMoOCMasCert`)** | **A / R** | I | I | **R** (Valida 10 Dígitos y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Persistencia Masiva (`/saPoMoOCMasCert`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Transición del Itemplan a CERTIFICADO (`idEstadoPlan = 23`)** | I | I | I | **R** (Actualiza Obra y Registra Log) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla"]
        start_node(["🟢 Inicio: Acceso a /upMasiOcCert"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 301?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_registro_oc_solicitud_masivo_cert"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/exParMOOCMasCert)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 2 columnas"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Solicitud, Código Certificación (10 dígitos)"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/upFiPoMoOCMasCert)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> validate_format{"❓ ¿Código es numérico de 10 dígitos?"}
        validate_format -- "No" --> mark_invalid_code["❌ Error: CODIGO INVALIDO, DEBE SER DE 10 DIGITOS"]
        validate_format -- "Sí" --> check_exists{"❓ ¿Solicitud existe en BD?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_quiebre{"❓ ¿flg_presupuesto_oc en 1, 2 ó 3?"}
        check_quiebre -- "Sí" --> mark_quiebre["❌ Error: Tiene una solicitud en quiebre"]
        check_quiebre -- "No" --> check_estado_sol{"❓ ¿estado = 1 (PENDIENTE) y cant = 1?"}
        check_estado_sol -- "No (estado = 5)" --> mark_espera_acta["❌ Error: SOLICITUD EN ESPERA DE ACTA"]
        check_estado_sol -- "No (otro)" --> mark_invalid_status["❌ Error: Solicitud Atendida / Cancelada / Sin Itemplan"]
        check_estado_sol -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Persistencia Atómica"]
        mark_invalid_code --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_not_found --> render_preview
        mark_quiebre --> render_preview
        mark_espera_acta --> render_preview
        mark_invalid_status --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/saPoMoOCMasCert)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 2, codigo_certificacion, usuario_valida)"]
        update_sol --> update_planobra["📝 Actualizar planobra (idEstadoPlan = 23 CERTIFICADO, codigo_certificacion, fecha_certifica)"]
        update_planobra --> end_success(["🔴 Fin: Lote de Certificación Atendido Satisfactoriamente"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant UI as Consola Web (/upMasiOcCert)
    participant Ctrl as C_registro_oc_solicitud_masivo_cert
    participant Model as M_registro_oc_solicitud_masivo_cert
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /exParMOOCMasCert
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabeceras (CODIGO SOLICITUD, CODIGO DE CERTIFICACION)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de solicitud_oc.xls (2 columnas)

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /upFiPoMoOCMasCert (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Ctrl: 9. Valida formato de 10 dígitos (isNDigits)
        Ctrl->>Model: 10. getInfoSolicitudOCCreaByCodigo(codigoSolicitud)
        Model->>DB: 11. Consulta solicitud_orden_compra y planobra
        DB-->>Model: 12. Retorna datos de solicitud (estado, cant, quiebre)
        Model-->>Ctrl: 13. Dataset de solicitud
        Ctrl->>Ctrl: 14. Valida ausencia de quiebres (flg_presupuesto_oc not in [1,2,3])
        Ctrl->>Ctrl: 15. Valida estado = 1 (PENDIENTE) y cant = 1
    end
    Ctrl-->>UI: 16. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 17. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Transición a Certificado
    GETEC->>UI: 18. Clic en botón "PROCESAR"
    UI->>Ctrl: 19. POST /saPoMoOCMasCert (jsonDataFile)
    Ctrl->>Model: 20. masiveUpdateAtencionCreateSolOC(itemplanList, solicitudesList)
    Model->>DB: 21. UPDATE solicitud_orden_compra (estado = 2, codigo_certificacion, usuario_valida)
    Model->>DB: 22. UPDATE planobra (idEstadoPlan = 23, codigo_certificacion, estado_oc_certi = ATENDIDO)
    DB-->>Model: 23. Transacción completada con éxito
    Model-->>Ctrl: 24. EXIT_SUCCESS
    Ctrl-->>UI: 25. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 26. Mensaje de confirmación y actualización de interfaz
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Certificación Masiva
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/exParMOOCMasCert` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 2 columnas. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/upFiPoMoOCMasCert` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud, Código de Certificación y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/saPoMoOCMasCert`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000999`) | Debe existir en `solicitud_orden_compra` en estado `PENDIENTE` (`1`) de tipo Certificación (`tipo_solicitud = 3`). |
| **B (Columna 1)** | `CODIGO DE CERTIFICACION` | Numérico | Exactamente 10 dígitos (ej. `1000123456`) | Código de certificación contable oficial emitido por SAP ERP. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Código de certificación con formato inválido | `MSG-MAS-CRT-001` | `!Cobra::isNDigits($tblCodigoCertificacion)` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS" |
| Solicitud no encontrada en el sistema | `MSG-MAS-CRT-002` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud con quiebre presupuestal activo | `MSG-MAS-CRT-003` | `flg_presupuesto_oc IN [1, 2, 3]` | GESTOR PRESUPUESTAL | Rechaza la fila en la grilla previa | "Tiene una solicitud en quiebre" |
| Solicitud retenida por falta de firmas de acta | `MSG-MAS-CRT-004` | `estado == 5` | INTEGRATEL / GESTIÓN RED | Rechaza la fila en la grilla previa | "SOLICITUD EN ESPERA DE ACTA" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-CRT-005` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-CRT-006` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud de certificación previamente atendida | `MSG-MAS-CRT-007` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-CRT-008` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-CRT-009` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-CRT-010` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización Obligatoria entre Firmas y Certificación):** Para certificar una obra en lote se requiere que la solicitud de certificación esté en estado `PENDIENTE` (`1`), lo que garantiza que el acta de certificación cuenta con el 100% de firmas digitales suscritas (`idEstadoFirma = 5`). Si el acta estuviera pendiente de firmas, la solicitud se encontraría en estado `5` y es rechazada por el sistema.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda atención de certificación registra usuario validador, fecha y hora de certificación, código asignado y traza del cambio a `CERTIFICADO`.
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles certificaciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** El cambio a estado `CERTIFICADO` queda registrado para su consumo en los tableros de control de obra y liquidación financiera.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Certificación (`/exParMOOCMasCert`):** Genera la plantilla de 2 columnas (`CODIGO SOLICITUD`, `CODIGO DE CERTIFICACION`).
* **Capacidad 2: Validación Sintáctica y de Negocio en Memoria (`/upFiPoMoOCMasCert`):** Evalúa la longitud de 10 dígitos, la existencia de la solicitud, la ausencia de quiebres y el estado `PENDIENTE`.
* **Capacidad 3: Persistencia Atómica y Transición a CERTIFICADO (`/saPoMoOCMasCert`):** Imputa el código contable en la solicitud y transita el Itemplan al estado final `CERTIFICADO` (`idEstadoPlan = 23`).

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Certificación Masiva Conforme con Código de 10 Dígitos (Happy Path):**
  * **Dado que** existe una solicitud de certificación en estado `PENDIENTE` (`estado = 1`) con acta firmada al 100%,
  * **Cuando** el analista de GETEC carga un código de certificación numérico de 10 dígitos (`"1000456789"`) y pulsa "PROCESAR",
  * **Entonces** el sistema transita la solicitud a `ATENDIDO` (`2`), actualiza el Itemplan al estado `CERTIFICADO` (`23`) y registra la fecha de certificación actual.

* **Escenario 2: Rechazo por Código de Certificación de Longitud Distinta a 10 Dígitos:**
  * **Dado que** el analista ingresa un código de 8 dígitos (`"12345678"`),
  * **Cuando** sube el archivo a la consola masiva,
  * **Entonces** la fila se marca en rojo `#ffcece` con la observación `"CODIGO DE CERTIFICACION INVALIDO, DEBE SER DE 10 DIGITOS"` y no se procesa.

* **Escenario 3: Rechazo por Solicitud en Espera de Firmas Digitales de Acta:**
  * **Dado que** la solicitud de certificación se encuentra retenida en espera de acta (`estado = 5`),
  * **Cuando** se procesa la fila en el archivo Excel,
  * **Entonces** el sistema detecta que faltan firmas jerárquicas y muestra la observación `"SOLICITUD EN ESPERA DE ACTA"`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atención Masiva Certificación OC** | `HU-MAS-014` | Atención Masiva en Lote de Certificación de Orden de Compra CAPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-014/` (`Draft`) |

