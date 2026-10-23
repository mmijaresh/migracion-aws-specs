---
flow_id: "FLUJO-MAS-ADM-OC-MAS-TOPENCERT"
name: "Flujo Administrativo: Transición Masiva de Solicitudes de Certificación a Pendiente CAPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-019"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-CAPEX"
  successor_stories: []
legacy_trace:
  route: "upMasiOcToPenCert"
  permission_db_id: 301
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo_cert_to_pndte.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo_cert_to_pndte.php"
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

# Flujo Administrativo: Transición Masiva de Solicitudes de Certificación a Pendiente CAPEX (`/upMasiOcToPenCert`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-TOPENCERT`  
> **Propósito Operativo:** Sub-consola especializada para la regularización y transición masiva en lote de solicitudes de Certificación de Orden de Compra desde el estado EN ESPERA DE ACTA (`estado = 5`) hacia estado PENDIENTE (`estado = 1`), habilitando su procesamiento final por GETEC.  
> **Ruta Legacy de Acceso:** `/upMasiOcToPenCert` (Permiso DB: `301` - Atención Masiva de Orden Compra CAPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir a los administradores de certificación y analistas financieros de **GETEC (Gestión Económica / Finanzas)** regularizar en bloque aquellas solicitudes de Certificación de Orden de Compra (OC) retenidas en estado `EN ESPERA DE ACTA` (`estado = 5`).

Este proceso opera como el mecanismo de desbloqueo administrativo tras la confirmación de la suscripción completa del Acta de Certificación Digital o subsanación de firmas:
1. **Validación de Estado Inicial Requerido:** La solicitud debe encontrarse estrictamente en estado `EN ESPERA DE ACTA` (`estado = 5`) y asociada a un único Itemplan (`cant = 1`). Cualquier solicitud que ya esté en estado `PENDIENTE` (`1`), `ATENDIDO` (`2`), `CANCELADO` (`3`) o `PDT DE EDICIÓN` (`4`) es rechazada con un mensaje tipificado.
2. **Transición a Estado Pendiente:** Al procesar el archivo, la solicitud transita atómicamente a `PENDIENTE` (`estado = 1`), registrando en auditoría el usuario ejecutor (`usuario_to_pndte`) y la marca temporal (`fecha_to_pndte`).
3. **Habilitación para la Sub-Consola de Certificación:** Una vez transitada a estado `1`, la solicitud queda inmediatamente visible y disponible para recibir su Código Oficial de Certificación contable en la sub-consola `/upMasiOcCert` o en la bandeja individual `/createOC`.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/exParMOOCMasToPenCert`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 1 col) |
| **2. Carga y Validación Previa en Memoria (`/upFiPoMoOCMasToPenCert`)** | **A / R** | I | I | **R** (Valida Estado 5 y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | I | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Transición Masiva (`/saPoMoOCMasToPenCert`)** | **A / R** | **A / R** | I | **R** (Ejecuta Transacción Atómica) |
| **5. Habilitación de Solicitud en Cola de Certificación** | I | I | I | **S** (Disponible para /upMasiOcCert) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla"]
        start_node(["🟢 Inicio: Acceso a /upMasiOcToPenCert"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 301?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola v_registro_oc_solicitud_masivo_cert_to_pndte"]
        load_view --> click_download["👆 Clic en 'Descargar Formato' (/exParMOOCMasToPenCert)"]
        click_download --> get_template["📥 Descargar plantilla Excel de 1 columna"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Código de Solicitud"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/upFiPoMoOCMasToPenCert)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_exists{"❓ ¿Solicitud existe en BD?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_estado_sol{"❓ ¿estado = 5 (EN ESPERA DE ACTA) y cant = 1?"}
        check_estado_sol -- "No (estado = 1)" --> mark_pndte["❌ Error: SOLICITUD PENDIENTE"]
        check_estado_sol -- "No (estado = 2)" --> mark_atendida["❌ Error: SOLICITUD ATENDIDA"]
        check_estado_sol -- "No (estado = 3)" --> mark_cancel["❌ Error: SOLICITUD CANCELADA"]
        check_estado_sol -- "No (estado = 4)" --> mark_edi["❌ Error: SOLICITUD SE ENCUENTRA PDT DE EDICION"]
        check_estado_sol -- "No (cant != 1)" --> mark_cant["❌ Error: Solicitud sin o con más de 1 Itemplan"]
        check_estado_sol -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Transición Atómica"]
        mark_not_found --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_pndte --> render_preview
        mark_atendida --> render_preview
        mark_cancel --> render_preview
        mark_edi --> render_preview
        mark_cant --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/saPoMoOCMasToPenCert)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar solicitud_orden_compra (estado = 1, usuario_to_pndte, fecha_to_pndte)"]
        update_sol --> end_success(["🔴 Fin: Solicitudes Transitadas a PENDIENTE"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC / Finanzas
    participant UI as Consola Web (/upMasiOcToPenCert)
    participant Ctrl as C_registro_oc_solicitud_masivo_cert_to_pndte
    participant Model as M_registro_oc_solicitud_masivo_cert_to_pndte
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over GETEC,UI: Fase 1: Descarga de Plantilla Oficial
    GETEC->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /exParMOOCMasToPenCert
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabecera (CODIGO SOLICITUD)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado
    UI-->>GETEC: 5. Descarga de solicitud_oc.xls (1 columna)

    Note over GETEC,UI: Fase 2: Carga y Validación Preliminar
    GETEC->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /upFiPoMoOCMasToPenCert (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Model: 9. getInfoSolicitudOCCreaByCodigo(codigoSolicitud)
        Model->>DB: 10. Consulta solicitud_orden_compra
        DB-->>Model: 11. Retorna datos de solicitud (estado, cant)
        Model-->>Ctrl: 12. Dataset de solicitud
        Ctrl->>Ctrl: 13. Valida estado = 5 (EN ESPERA DE ACTA) y cant = 1
    end
    Ctrl-->>UI: 14. Retorna HTML de grilla (#data-table) y JSON de filas válidas
    UI-->>GETEC: 15. Despliega grilla previa con filas OK y filas con observaciones

    Note over GETEC,UI: Fase 3: Procesamiento y Transición
    GETEC->>UI: 16. Clic en botón "PROCESAR"
    UI->>Ctrl: 17. POST /saPoMoOCMasToPenCert (jsonDataFile)
    Ctrl->>Model: 18. masiveUpdateAtencionCreateSolOC(solicitudesList)
    Model->>DB: 19. UPDATE solicitud_orden_compra (estado = 1, usuario_to_pndte, fecha_to_pndte)
    DB-->>Model: 20. Transacción completada con éxito
    Model-->>Ctrl: 21. EXIT_SUCCESS
    Ctrl-->>UI: 22. { error: 0, msj: "Operación exitosa" }
    UI-->>GETEC: 23. Mensaje de confirmación y habilitación en cola de certificación
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Transición de Actas
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/exParMOOCMasToPenCert` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 1 columna. |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga del lote. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/upFiPoMoOCMasToPenCert` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud y Observación (OK o mensaje de error en rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/saPoMoOCMasToPenCert`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000333`) | Debe existir en `solicitud_orden_compra` en estado `EN ESPERA DE ACTA` (`5`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Solicitud no encontrada en el sistema | `MSG-MAS-TPC-001` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud ya se encuentra en estado Pendiente | `MSG-MAS-TPC-002` | `estado == 1` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD PENDIENTE" |
| Solicitud ya fue atendida previamente | `MSG-MAS-TPC-003` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-TPC-004` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Solicitud en espera de adenda de edición | `MSG-MAS-TPC-005` | `estado == 4` | GETEC / FINANZAS | Rechaza la fila en la grilla previa | "SOLICITUD SE ENCUENTRA PDT DE EDICION" |
| Solicitud no asociada a ningún Itemplan | `MSG-MAS-TPC-006` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-TPC-007` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-TPC-008` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-TPC-009` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización de Actas y Certificación):** Toda solicitud en espera de acta (`estado = 5`) requiere la confirmación formal de sus firmas digitales para transitar a `PENDIENTE` (`1`) y ser apta para la imputación del código de certificación contable.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda transición masiva registra el usuario que promovió la solicitud (`usuario_to_pndte`) y la fecha exacta del movimiento (`fecha_to_pndte`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La transacción por lote bloquea atómicamente los registros de la solicitud para impedir dobles transiciones concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** Las solicitudes transitadas quedan disponibles en tiempo real en los filtros de estado `PENDIENTE` de la consola de certificación.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Transición (`/exParMOOCMasToPenCert`):** Genera la plantilla de 1 columna (`CODIGO SOLICITUD`).
* **Capacidad 2: Validación de Estado Inicial `5` en Memoria (`/upFiPoMoOCMasToPenCert`):** Verifica que cada solicitud cargada esté en `estado = 5` y tenga un único Itemplan asociado.
* **Capacidad 3: Transición Atómica a PENDIENTE (`/saPoMoOCMasToPenCert`):** Actualiza el estado a `1` y registra la traza de auditoría de desbloqueo de acta.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Transición Conforme de Solicitud en Espera de Acta a Pendiente (Happy Path):**
  * **Dado que** una solicitud de certificación se encuentra en estado `EN ESPERA DE ACTA` (`estado = 5`),
  * **Cuando** el analista carga el archivo con su código de solicitud y pulsa "PROCESAR",
  * **Entonces** el sistema actualiza la solicitud a estado `PENDIENTE` (`estado = 1`), registra la auditoría con `usuario_to_pndte` y la deja lista para ser certificada en `/upMasiOcCert`.

* **Escenario 2: Rechazo por Solicitud que ya está en Estado Pendiente:**
  * **Dado que** la solicitud ya se encuentra en estado `PENDIENTE` (`estado = 1`),
  * **Cuando** el analista la incluye en el archivo de transición,
  * **Entonces** el sistema resalta la fila en color rojo `#ffcece` con la observación `"SOLICITUD PENDIENTE"` y no realiza cambios sobre el registro.

* **Escenario 3: Rechazo por Solicitud en Espera de Edición de OC:**
  * **Dado que** la solicitud se encuentra retenida por adenda económica en trámite (`estado = 4`),
  * **Cuando** se procesa la fila en esta consola,
  * **Entonces** el sistema rechaza la fila con la observación `"SOLICITUD SE ENCUENTRA PDT DE EDICION"`.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Transición Masiva Actas CAPEX** | `HU-MAS-019` | Transición Masiva en Lote de Solicitudes de Certificación a Pendiente CAPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-019/` (`Draft`) |

