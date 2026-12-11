---
flow_id: "FLUJO-MAS-ADM-OC-MAS-TOPENCERT-OPEX"
name: "Flujo Administrativo: Transición Masiva de Solicitudes de Certificación a Pendiente OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-020"
  antecessor_stories:
    - "FLUJO-MAS-ADM-OC-MAS-OPEX"
  successor_stories: []
legacy_trace:
  route: "getRegCertiMasivoPdtOpex"
  permission_db_id: 328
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

# Flujo Administrativo: Transición Masiva de Solicitudes de Certificación a Pendiente OPEX (`/getRegCertiMasivoPdtOpex`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-TOPENCERT-OPEX`  
> **Propósito Operativo:** Sub-consola especializada para la regularización y transición masiva en lote de solicitudes de Certificación de Orden de Compra OPEX desde el estado EN ESPERA DE ACTA (`estado = 5`) hacia estado PENDIENTE (`estado = 1`), habilitando su procesamiento en la sub-consola de certificación.  
> **Ruta Legacy de Acceso:** `/getRegCertiMasivoPdtOpex` (Permiso DB: `328` - Atención Masiva de Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  
> **Código Fuente Legacy:** `ml-0004-plandeobras/obra2.1`

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Permitir a los administradores de certificación y analistas financieros de **GETEC (Gestión Económica / Finanzas)** regularizar en bloque aquellas solicitudes de Certificación de Orden de Compra (OC) OPEX que se encuentran retenidas en estado `EN ESPERA DE ACTA` (`estado = 5`).

En el sistema legacy, esta operación requería una habilitación especial codificada de forma estática para el usuario `'hub lean soporte 2'`. En la arquitectura target moderna (Genesis / Spring Boot 3 + Angular 18+), este comportamiento se desacopla como una capacidad administrativa gobernada mediante el rol de **Soporte N2 / Administrador de Certificación** y el claim RBAC `SCOPE_ADMIN_OC_ACTAS`.

El flujo garantiza:
1. **Validación de Estado Inicial Requerido:** La solicitud debe existir en `itemplan_solicitud_orden_compra` con financiamiento OPEX, encontrarse estrictamente en estado `EN ESPERA DE ACTA` (`estado = 5`) y asociada a un único Itemplan (`cant = 1`). Cualquier solicitud que ya esté en estado `PENDIENTE` (`1`), `ATENDIDO` (`2`), `CANCELADO` (`3`) o `PDT DE EDICIÓN` (`4`) es rechazada con un mensaje tipificado en la grilla previa.
2. **Transición Atómica a Estado Pendiente:** Al confirmar el lote, la solicitud transita atómicamente a `PENDIENTE` (`estado = 1`), registrando en auditoría el usuario ejecutor (`usuario_to_pndte`) y la marca temporal de actualización (`fecha_to_pndte`).
3. **Habilitación para la Sub-Consola de Certificación OPEX:** Una vez transitada a estado `1`, la solicitud queda inmediatamente visible y disponible para recibir su Código Oficial de Certificación contable de 10 dígitos en la sub-consola `/getCertificacionMasivoOpex` o en la bandeja individual de atención.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Administrador OC / Despliegue | Soporte N2 (Administrador) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|:---:|
| **1. Descarga de Formato Oficial Excel (`/getExcelPartidasMO`)** | **A / R** | I | I | **S** (Genera Archivo .xls de 1 col) |
| **2. Carga y Validación Previa en Memoria (`/uploadPOMO`)** | **A / R** | I | **A / R** | **R** (Valida Estado 5 y Renderiza Grilla) |
| **3. Corrección de Inconsistencias / Filtro de Filas** | **A / R** | C | **A / R** | **S** (Marca Filas en Rojo con Mensaje) |
| **4. Confirmación y Transición Masiva (`/regMasiveOcSol`)** | **A / R** | **A / R** | **A / R** | **R** (Ejecuta Transacción Atómica) |
| **5. Habilitación de Solicitud en Cola de Certificación OPEX** | I | I | I | **S** (Disponible para /getCertificacionMasivoOpex) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación y Procesamiento Operativo (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Obtención de Plantilla"]
        start_node(["🟢 Inicio: Acceso a /getRegCertiMasivoPdtOpex"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 328?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_scope{"❓ ¿Posee Scope SCOPE_ADMIN_OC_ACTAS?"}
        check_scope -- "No" --> redirect_denied["🔴 Acceso Denegado (403 Forbidden)"]
        check_scope -- "Sí" --> load_view["📋 Cargar Consola v_registro_oc_solicitud_masivo_cert_to_pndte"]
        load_view --> click_download["👆 Clic en 'Descargar Formato'"]
        click_download --> get_template["📥 Descargar plantilla Excel de 1 columna (CODIGO SOLICITUD)"]
    end

    subgraph S2 ["2. Carga e Inspección de Archivo"]
        get_template --> fill_file["📝 Completar datos: Códigos de Solicitud"]
        fill_file --> select_file["📂 Seleccionar archivo .xls en input #file"]
        select_file --> upload_file["👆 Clic en 'Subir Archivo' (/uploadPOMO)"]
        upload_file --> parse_excel["⚙️ Parsear celdas en memoria"]
    end

    subgraph S3 ["3. Matriz de Validaciones por Fila"]
        parse_excel --> for_each_row{"❓ Para cada fila del archivo"}
        for_each_row --> check_empty{"❓ ¿Celda Código Solicitud con valor?"}
        check_empty -- "No" --> skip_row["⏭️ Omitir celda vacía"]
        check_empty -- "Sí" --> check_exists{"❓ ¿Solicitud existe en BD?"}
        check_exists -- "No" --> mark_not_found["❌ Error: SOLICITUD NO RECONOCIDA"]
        check_exists -- "Sí" --> check_estado_sol{"❓ ¿estado = 5 (EN ESPERA DE ACTA) y cant = 1?"}
        check_estado_sol -- "No (estado = 1)" --> mark_pndte["❌ Error: SOLICITUD PENDIENTE"]
        check_estado_sol -- "No (estado = 2)" --> mark_atendida["❌ Error: SOLICITUD ATENDIDA"]
        check_estado_sol -- "No (estado = 3)" --> mark_cancel["❌ Error: SOLICITUD CANCELADA"]
        check_estado_sol -- "No (estado = 4)" --> mark_edi["❌ Error: SOLICITUD SE ENCUENTRA PDT DE EDICION"]
        check_estado_sol -- "No (cant == 0)" --> mark_no_ip["❌ Error: SOLICITUD SIN ITMEPLAN ASOCIADO"]
        check_estado_sol -- "No (cant > 1)" --> mark_multi_ip["❌ Error: SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO"]
        check_estado_sol -- "Sí" --> mark_row_ok["✅ Fila Aprobada (OK en verde)"]
    end

    subgraph S4 ["4. Confirmación y Transición Atómica"]
        mark_not_found --> render_preview["📊 Desplegar Grilla Previa (#data-table)"]
        mark_pndte --> render_preview
        mark_atendida --> render_preview
        mark_cancel --> render_preview
        mark_edi --> render_preview
        mark_no_ip --> render_preview
        mark_multi_ip --> render_preview
        mark_row_ok --> render_preview
        render_preview --> click_save["👆 Clic en 'PROCESAR' (/regMasiveOcSol)"]
        click_save --> check_valid_records{"❓ ¿Existen registros válidos en lote?"}
        check_valid_records -- "No" --> alert_empty["⚠️ Alerta: No hay registros válidos para procesar"]
        check_valid_records -- "Sí" --> execute_batch["💾 Ejecutar masiveUpdateAtencionCreateSolOC"]
        execute_batch --> update_sol["📝 Actualizar itemplan_solicitud_orden_compra (estado = 1, usuario_to_pndte, fecha_to_pndte)"]
        update_sol --> end_success(["🔴 Fin: Solicitudes OPEX Transitadas a PENDIENTE"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Soporte as Administrador / Soporte N2
    participant UI as Consola Web (/getRegCertiMasivoPdtOpex)
    participant Ctrl as C_registro_oc_solicitud_masivo_cert_to_pndte
    participant Model as M_registro_oc_solicitud_masivo_cert_to_pndte
    participant DB as Base de Datos (PostgreSQL / Aurora)

    Note over Soporte,UI: Fase 1: Descarga de Plantilla Oficial
    Soporte->>UI: 1. Clic en botón "Descargar Formato"
    UI->>Ctrl: 2. GET /getExcelPartidasMO
    Ctrl->>Ctrl: 3. Construye archivo Excel con cabecera (CODIGO SOLICITUD)
    Ctrl-->>UI: 4. Retorna ruta de archivo generado (solicitud_oc.xls)
    UI-->>Soporte: 5. Descarga de solicitud_oc.xls (1 columna)

    Note over Soporte,UI: Fase 2: Carga y Validación Preliminar en Memoria
    Soporte->>UI: 6. Selecciona archivo completado y pulsa "Subir Archivo"
    UI->>Ctrl: 7. POST /uploadPOMO (multipart/form-data)
    Ctrl->>Ctrl: 8. Carga archivo en memoria y recorre filas
    loop Por cada fila del Excel
        Ctrl->>Model: 9. getInfoSolicitudOCCreaByCodigo(codigoSolicitud)
        Model->>DB: 10. Consulta itemplan_solicitud_orden_compra y planobra
        DB-->>Model: 11. Retorna estado, cant y datos de obra
        Model-->>Ctrl: 12. Dataset de solicitud
        Ctrl->>Ctrl: 13. Valida estado = 5 (EN ESPERA DE ACTA) y cant = 1
    end
    Ctrl-->>UI: 14. Retorna HTML de grilla (#data-table) y JSON de filas conformes
    UI-->>Soporte: 15. Despliega grilla previa con filas OK y filas con observaciones

    Note over Soporte,UI: Fase 3: Transición Atómica a PENDIENTE
    Soporte->>UI: 16. Clic en botón "PROCESAR"
    UI->>Ctrl: 17. POST /regMasiveOcSol (jsonDataFile)
    Ctrl->>Model: 18. masiveUpdateAtencionCreateSolOC(solicitudesList)
    Model->>DB: 19. UPDATE itemplan_solicitud_orden_compra SET estado = 1, usuario_to_pndte = :idUsuario, fecha_to_pndte = NOW()
    DB-->>Model: 20. Transacción completada con éxito
    Model-->>Ctrl: 21. EXIT_SUCCESS
    Ctrl-->>UI: 22. { error: 0, msj: "Operación exitosa" }
    UI-->>Soporte: 23. Confirmación de regularización y recarga de vista
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola de Regularización de Actas OPEX
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Botón Descargar Formato** | `#btnDescargarFormato` | Botón Acción | URL: `/getExcelPartidasMO` | Genera y descarga el archivo Excel modelo `solicitud_oc.xls` de 1 columna (`CODIGO SOLICITUD`). |
| **Selector de Archivo** | `#file` / `name="file"` | Input File | Archivos `.xls`, `.xlsx` | Campo obligatorio para la carga masiva del archivo. |
| **Botón Subir Archivo** | `#btnSubirArchivo` | Botón Acción | Disparador Ajax | Invoca la ruta `/uploadPOMO` mediante `FormData`. |
| **Grilla de Pre-visualización** | `#data-table` | Data Table | Grilla dinámica | Muestra las filas cargadas: Código Solicitud y Observación (OK o mensaje de error en fondo rojo `#ffcece`). |
| **Botón Procesar Lote** | `#btnProcesar` | Botón Acción | Disparador Transaccional | Envía el array serializado de registros conformes (`jsonDataFile`) a `/regMasiveOcSol`. |

### 3.2 Estructura del Archivo Excel de Carga (`solicitud_oc.xls`)
| Posición de Columna | Encabezado Oficial | Tipo de Dato | Longitud / Formato | Regla de Validación de Negocio |
|:---:|---|---|---|---|
| **A (Columna 0)** | `CODIGO SOLICITUD` | Alfanumérico | 15 caracteres (ej. `SOC-2026-000888`) | Debe existir en `itemplan_solicitud_orden_compra` en estado `EN ESPERA DE ACTA` (`estado = 5`) de tipo Certificación OPEX (`tipo_solicitud = 3`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Solicitud no encontrada en base de datos | `MSG-MAS-TOP-001` | `empty($infoSol)` | GETEC / OPERACIONES | Rechaza la fila en la grilla previa | "SOLICITUD NO RECONOCIDA" |
| Solicitud sin obra vinculada | `MSG-MAS-TOP-002` | `cant == 0 \|\| cant == null` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD SIN ITMEPLAN ASOCIADO" |
| Solicitud con múltiples Itemplans vinculados | `MSG-MAS-TOP-003` | `cant > 1` | SOPORTE FUNCIONAL | Rechaza la fila en la grilla previa | "SOLICITUD CON MAS DE 1 ITEMPLAN ASOCIADO" |
| Solicitud ya en estado pendiente | `MSG-MAS-TOP-004` | `estado == 1` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD PENDIENTE" |
| Solicitud de certificación previamente atendida | `MSG-MAS-TOP-005` | `estado == 2` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD ATENDIDA" |
| Solicitud cancelada administrativamente | `MSG-MAS-TOP-006` | `estado == 3` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD CANCELADA" |
| Solicitud retenida en edición | `MSG-MAS-TOP-007` | `estado == 4` | OPERACIONES / CONTROL | Rechaza la fila en la grilla previa | "SOLICITUD SE ENCUENTRA PDT DE EDICION" |
| Falla al mover archivo temporal al servidor | `MSG-MAS-TOP-008` | `move_uploaded_file() == false` | INFRAESTRUCTURA / TI | Detiene el procesamiento del archivo | "Hubo un problema con la carga del archivo al servidor, comuniquese con el administrador." |
| Expiración de sesión durante el proceso | `MSG-MAS-TOP-009` | `$idUsuario == null` | SEGURIDAD / RBAC | Interrumpe la operación y exige login | "Su sesion expiro, porfavor vuelva a logearse." |
| Usuario sin permisos administrativos | `MSG-MAS-TOP-010` | `!hasRole(SCOPE_ADMIN_OC_ACTAS)` | SEGURIDAD / RBAC | Deniega el acceso a la sub-consola | "Acceso denegado: se requiere rol de administrador de actas" |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-008` (Sincronización Obligatoria entre Firmas y Certificación):** Las solicitudes en estado `5` (`EN ESPERA DE ACTA`) solo deben ser transitadas a `PENDIENTE` (`1`) cuando se ha constatado administrativa o digitalmente que el acta cuenta con el soporte de firmas requerido. Una vez en estado `1`, la solicitud queda expedita para ser certificada en `/getCertificacionMasivoOpex`.
* **`RN-GLO-001` (Registro Inmutable de Auditoría Transaccional):** Toda regularización masiva a estado pendiente registra el usuario ejecutor (`usuario_to_pndte`) y la fecha y hora de la transición (`fecha_to_pndte`).
* **`RN-GLO-002` (Control de Concurrencia y Bloqueo Optimista):** La actualización por lote bloquea atómicamente los registros de `itemplan_solicitud_orden_compra` para impedir conflictos concurrentes.
* **`RN-GLO-003` (Trazabilidad E2E de Eventos de Integración):** El cambio a estado `1` queda registrado para su sincronización con la bandeja general de órdenes de compra.

---

## 6. Desglose Operacional y Criterios BDD (INVEST)

### 6.1 Catálogo de Capacidades Operativas
* **Capacidad 1: Generación y Descarga de Plantilla de Regularización (`/getExcelPartidasMO`):** Genera la plantilla Excel de 1 columna (`CODIGO SOLICITUD`).
* **Capacidad 2: Validación Sintáctica y de Negocio en Memoria (`/uploadPOMO`):** Evalúa la existencia de la solicitud y verifica que su estado sea estrictamente `EN ESPERA DE ACTA` (`estado = 5`).
* **Capacidad 3: Transición Atómica a PENDIENTE (`/regMasiveOcSol`):** Actualiza el estado de las solicitudes válidas a `PENDIENTE` (`estado = 1`), estampando traza de auditoría.

### 6.2 Criterios de Aceptación para Historias de Usuario (BDD)

* **Escenario 1: Transición Masiva Conforme a Pendiente (Happy Path):**
  * **Dado que** existen solicitudes de certificación OPEX retenidas en estado `EN ESPERA DE ACTA` (`estado = 5`),
  * **Cuando** el usuario administrador con scope `SCOPE_ADMIN_OC_ACTAS` sube el archivo Excel con sus códigos y pulsa "PROCESAR",
  * **Entonces** el sistema actualiza su estado a `PENDIENTE` (`estado = 1`), guarda el ID del usuario en `usuario_to_pndte`, la fecha en `fecha_to_pndte` y las habilita inmediatamente en la sub-consola `/getCertificacionMasivoOpex`.

* **Escenario 2: Rechazo por Solicitud que ya se encuentra Pendiente:**
  * **Dado que** una de las solicitudes cargadas ya se encuentra en estado `PENDIENTE` (`estado = 1`),
  * **Cuando** el sistema procesa el archivo Excel,
  * **Entonces** marca la fila en fondo rojo `#ffcece` con la observación `"SOLICITUD PENDIENTE"` y no aplica cambios sobre ella.

* **Escenario 3: Rechazo por Solicitud Previamente Atendida o Cancelada:**
  * **Dado que** una solicitud cargada se encuentra en estado `ATENDIDO` (`estado = 2`) o `CANCELADO` (`estado = 3`),
  * **Cuando** el archivo es evaluado por el sistema,
  * **Entonces** la fila se resalta en rojo indicando `"SOLICITUD ATENDIDA"` o `"SOLICITUD CANCELADA"`, excluyéndola del lote transaccional.

* **Escenario 4: Control de Acceso por Scope RBAC:**
  * **Dado que** un usuario no cuenta con el claim `SCOPE_ADMIN_OC_ACTAS` ni rol de Soporte N2,
  * **Cuando** intenta acceder a la sub-consola de regularización de actas OPEX,
  * **Entonces** el sistema deniega el acceso con código HTTP 403 Forbidden y redirige a la consola principal de órdenes de compra.

### 6.3 Matriz de Trazabilidad a Historias de Usuario (INVEST)

| Subflujo / Capacidad Origen | Código de Historia | Título Oficial de la Historia | Bounded Context | Tipo de Historia | Entregable / Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Transición Masiva Actas OPEX** | `HU-MAS-020` | Transición Masiva en Lote de Solicitudes de Certificación a Pendiente OPEX | `atencion_orden_compra` | Acción Masiva o por Lote | `04_borradores/HU-MAS-020/` (`Draft`) |

